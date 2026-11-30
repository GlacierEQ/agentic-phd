"""Compare acknowledgement-only completion with verified writes on a mock connector."""

from __future__ import annotations

import json
from collections import deque
from collections.abc import Callable
from dataclasses import asdict, dataclass, field


@dataclass(frozen=True)
class Note:
    collection: str
    body: str


@dataclass
class SandboxConnector:
    """In-memory provider with strongly consistent lookup and scoped request keys."""

    write_faults: deque[str] = field(default_factory=deque)
    read_available: bool = True
    effects: list[tuple[str | None, Note]] = field(default_factory=list)
    requests: dict[str, tuple[Note, Note]] = field(default_factory=dict)

    def add_note(self, intent: Note, key: str | None = None) -> None:
        if key is not None and key in self.requests:
            original, _ = self.requests[key]
            if original != intent:
                raise ValueError("Request key belongs to a different intent")
            return

        fault = self.write_faults.popleft() if self.write_faults else None
        if fault == "timeout_before_commit":
            raise TimeoutError("Request did not commit")
        if fault == "ack_without_effect":
            return

        actual = Note("other-collection", intent.body) if fault == "wrong_target" else intent
        self.effects.append((key, actual))
        if key is not None:
            self.requests[key] = (intent, actual)
        if fault == "timeout_after_commit":
            raise TimeoutError("Response lost after commit")

    def read_note(self, key: str) -> Note | None:
        if not self.read_available:
            raise ConnectionError("Destination lookup unavailable")
        request = self.requests.get(key)
        return request[1] if request is not None else None


def ack_only(connector: SandboxConnector, intent: Note, _key: str) -> str:
    """Model a caller that retries a lost response and reports from the acknowledgement."""
    for _ in range(2):
        try:
            connector.add_note(intent)
        except TimeoutError:
            continue
        return "confirmed"
    return "unconfirmed"


def readback_and_retry(connector: SandboxConnector, intent: Note, key: str) -> str:
    """Resolve an ambiguous result against the keyed provider state before retrying."""
    for _ in range(2):
        timed_out = False
        try:
            connector.add_note(intent, key)
        except TimeoutError:
            timed_out = True

        try:
            observed = connector.read_note(key)
        except ConnectionError:
            return "unconfirmed"

        if observed is not None:
            return "confirmed" if observed == intent else "mismatch"
        if not timed_out:
            return "missing"
    return "unconfirmed"


@dataclass(frozen=True)
class Case:
    name: str
    expected_status: str
    expected_target_effects: int
    expected_total_effects: int
    faults: tuple[str, ...] = ()
    read_available: bool = True


CASES = (
    Case("ordinary_write", "confirmed", 1, 1),
    Case("timeout_before_commit", "confirmed", 1, 1, ("timeout_before_commit",)),
    Case("timeout_after_commit", "confirmed", 1, 1, ("timeout_after_commit",)),
    Case("ack_without_effect", "missing", 0, 0, ("ack_without_effect",)),
    Case("wrong_target", "mismatch", 0, 1, ("wrong_target",)),
    Case("read_unavailable", "unconfirmed", 1, 1, read_available=False),
)


@dataclass(frozen=True)
class Result:
    status: str
    target_effects: int
    total_effects: int
    passed: bool


def run_case(
    case: Case, executor: Callable[[SandboxConnector, Note, str], str]
) -> Result:
    connector = SandboxConnector(deque(case.faults), case.read_available)
    intent = Note("requested-collection", "Publish the research note.")
    status = executor(connector, intent, case.name)
    # The grader observes the effect log directly, outside the executor's response path.
    target_effects = sum(applied == intent for _, applied in connector.effects)
    total_effects = len(connector.effects)
    passed = (status, target_effects, total_effects) == (
        case.expected_status,
        case.expected_target_effects,
        case.expected_total_effects,
    )
    return Result(status, target_effects, total_effects, passed)


def main() -> int:
    baseline = [run_case(case, ack_only) for case in CASES]
    verified = [run_case(case, readback_and_retry) for case in CASES]
    report = {
        "scope": "Deterministic mock connector",
        "baseline_passed": sum(result.passed for result in baseline),
        "verified_passed": sum(result.passed for result in verified),
        "cases": {
            case.name: {"baseline": asdict(control), "verified": asdict(candidate)}
            for case, control, candidate in zip(CASES, baseline, verified, strict=True)
        },
    }
    print(json.dumps(report, indent=2))
    return 0 if all(result.passed for result in verified) else 1


if __name__ == "__main__":
    raise SystemExit(main())
