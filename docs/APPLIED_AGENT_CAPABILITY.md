# Applied Agent Capability

Use the [source catalog](FRONTIER_RESEARCH_LIBRARY.md#applied-agent-capability--2026-11-30) to select techniques by the failure observed in the task. Each entry records the source's evidence, its scope, and a test that could disprove the proposed benefit.

## Procedures by failure mode

| Failure | Procedure | Check the result |
|---|---|---|
| A connector times out after a write | Preserve the provider, account, target, expected contents, and request identity. Reconcile the destination before retrying. Reuse the key for the same intent when the provider supports idempotency. | Match the native object and payload. Count unintended or duplicate effects. Keep the status unresolved if the destination is unavailable. [AWS](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/) · [Temporal](https://docs.temporal.io/durable-execution) |
| An interrupted task restarts from stale context | Carry forward the full objective, latest correction, completed effects with links, unresolved work, and next action. Read the current target or checkout before resuming. | Interrupt execution both before and after the effect. Verify the resumed run preserves completed work and finishes the outstanding requirement. [Anthropic](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents) |
| A tool response or transcript claims success early | Define an independent check on the requested end state. Check intermediate milestones when they bear on the result. | Accept alternative valid tool sequences. Reject an unchanged or wrong destination even when the transcript claims completion. [Anthropic](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) · [ToolSandbox](https://machinelearning.apple.com/research/toolsandbox-stateful-conversational-llm-benchmark) · [OSWorld](https://arxiv.org/abs/2404.07972) |
| A patch passes only the examples it was written against | Localize the behavior through its public entry point, then edit with syntax checks. Reapply the submitted diff to the pinned base and run independent target and regression checks. | A known-bad patch fails, the reference passes, and a legitimate alternative also passes. Record runner limits and check which scores change when the grader changes. [SWE-agent](https://arxiv.org/abs/2405.15793) · [Agentless](https://arxiv.org/abs/2407.01489) · [EvalPlus](https://arxiv.org/abs/2305.01210) · [SWE-Bench Pro V2](https://arxiv.org/abs/2610.24206v2) · [Terminal-Bench 2.1](https://arxiv.org/abs/2611.08417) |
| A skill or context bundle looks useful but its effect is unclear | Keep governing instructions, tool access, model, and budget fixed. Compare one focused procedure with the current harness. Use separate tasks for refinement and final measurement. | Measure verified completion, intent fidelity, repeated-run reliability, latency, and cost. Preserve per-task results to see where the change hurts. [SkillsBench v4](https://arxiv.org/abs/2602.12670v4) · [Evaluating AGENTS.md](https://arxiv.org/abs/2602.11988v3) · [Meta-Harness](https://arxiv.org/abs/2603.28052) |

## Verified writes lab

Run the lab from the repository root.

```bash
python3 -m labs.agentic.lab_verified_actions
```

The lab compares acknowledgement-only retries against a stable request key and independent destination readback. Both policies face the same six mock-connector scenarios. The grader observes the effect log independently of the policy's reported status.

| Scenario | What the readback policy must do |
|---|---|
| Ordinary write | Confirm one effect at the intended destination |
| Timeout before commit | Retry the same request and confirm exactly one effect |
| Timeout after commit | Find the first effect and avoid a duplicate write |
| Acknowledgement without effect | Report the missing target |
| Effect at the wrong destination | Report the mismatch and leave the task unresolved |
| Destination lookup unavailable | Keep the write unconfirmed |

The lab assumes strongly consistent lookup and scoped request keys. A live integration must check the provider's key retention, lookup consistency, and available native evidence. The fixture suite exercises the verification mechanism against simulated faults. Model-level capability lift requires a paired evaluation on representative tasks.

## Measure a capability change

1. Freeze a baseline and a task set with fresh, representative tasks. Keep a holdout separate from the failures used to design the change.
2. Pin the model, tools, task instructions, fixtures, verifier version, and resource budget. Run the same cases and repeat trials with both variants, using isolated starting states.
3. Report outcome checks by task, unintended effects, and false completion alongside latency and cost. Use all-trials success when the user needs consistent execution. Keep infrastructure failures visible in the run records.
4. Attach the variant diff, observed effects or artifact hashes, test results, and limitations to the capability claim. Re-run the existing regressions before applying a method to a live harness.
