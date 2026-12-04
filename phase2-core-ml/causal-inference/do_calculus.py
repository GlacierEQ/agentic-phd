"""Causal inference: DAG d-separation (Bayes-Ball), backdoor adjustment, IV/2SLS, and AIPW."""

from __future__ import annotations

from collections import deque
from collections.abc import Mapping, Sequence


class CausalDAG:
    """Directed acyclic graph with exact Bayes-Ball d-separation checking."""

    def __init__(self, adjacency: Mapping[str, Sequence[str]]) -> None:
        self.children: dict[str, set[str]] = {n: set(ch) for n, ch in adjacency.items()}
        for ch_set in list(self.children.values()):
            for node in ch_set:
                self.children.setdefault(node, set())
        self.parents: dict[str, set[str]] = {n: set() for n in self.children}
        for u, ch_set in self.children.items():
            for v in ch_set:
                self.parents[v].add(u)

    def _ancestors_of(self, nodes: set[str]) -> set[str]:
        anc = set(nodes)
        queue: deque[str] = deque(nodes)
        while queue:
            curr = queue.popleft()
            for p in self.parents.get(curr, ()):
                if p not in anc:
                    anc.add(p)
                    queue.append(p)
        return anc

    def is_d_separated(self, source: str, target: str, conditioning: set[str]) -> bool:
        """Return True iff source _||_ target | conditioning via Bayes-Ball reachability."""
        if source in conditioning or target in conditioning:
            return True
        if source == target:
            return False
        anc = self._ancestors_of(conditioning)
        visited: set[tuple[str, str]] = set()
        queue: deque[tuple[str, str]] = deque([(source, "up"), (source, "down")])
        while queue:
            node, direction = queue.popleft()
            if (node, direction) in visited:
                continue
            visited.add((node, direction))
            if node == target and node != source:
                return False
            if direction == "up" and node not in conditioning:
                for p in self.parents.get(node, ()):
                    queue.append((p, "up"))
                for c in self.children.get(node, ()):
                    queue.append((c, "down"))
            elif direction == "down":
                if node not in conditioning:
                    for c in self.children.get(node, ()):
                        queue.append((c, "down"))
                if node in anc:
                    for p in self.parents.get(node, ()):
                        queue.append((p, "up"))
        return True


def ate(y_treated: Sequence[float], y_control: Sequence[float]) -> float:
    """Difference-in-means Average Treatment Effect estimator."""
    if not y_treated or not y_control:
        raise ValueError("treated and control groups must be non-empty")
    return sum(y_treated) / len(y_treated) - sum(y_control) / len(y_control)


def backdoor_adjustment_discrete(
    p_y_given_x_z: Mapping[int, float],
    p_z: Mapping[int, float],
) -> float:
    """Exact discrete backdoor adjustment E[Y | do(X=x)] = sum_z E[Y | X=x, Z=z] P(Z=z)."""
    total_p = sum(p_z.values())
    if abs(total_p - 1.0) > 1e-6:
        raise ValueError("confounder probabilities P(Z) must sum to 1")
    return sum(p_y_given_x_z[z] * pz for z, pz in p_z.items())


def instrumental_variable_estimate(
    outcome: Sequence[float],
    treatment: Sequence[float],
    instrument: Sequence[float],
) -> float:
    """Consistent Wald / 2SLS Instrumental Variable estimator Cov(Y, Z) / Cov(T, Z)."""
    n = len(outcome)
    if n < 2 or len(treatment) != n or len(instrument) != n:
        raise ValueError("outcome, treatment, and instrument must share equal length >= 2")
    mean_y = sum(outcome) / n
    mean_t = sum(treatment) / n
    mean_z = sum(instrument) / n
    cov_yz = sum((outcome[i] - mean_y) * (instrument[i] - mean_z) for i in range(n))
    cov_tz = sum((treatment[i] - mean_t) * (instrument[i] - mean_z) for i in range(n))
    if abs(cov_tz) < 1e-12:
        raise ValueError("weak or irrelevant instrument: Cov(T, Z) is near zero")
    return cov_yz / cov_tz


def ipw_ate(
    outcomes: Sequence[float],
    treatments: Sequence[int],
    propensities: Sequence[float],
) -> float:
    """Horvitz-Thompson Inverse Probability Weighted ATE estimator."""
    n = len(outcomes)
    if n == 0 or len(treatments) != n or len(propensities) != n:
        raise ValueError("inputs must have matching non-zero length")
    total = 0.0
    for y, t, e in zip(outcomes, treatments, propensities, strict=True):
        if not 0.0 < e < 1.0:
            raise ValueError("propensity scores must satisfy 0 < e < 1 (positivity)")
        total += (t * y / e) - ((1 - t) * y / (1.0 - e))
    return total / n
