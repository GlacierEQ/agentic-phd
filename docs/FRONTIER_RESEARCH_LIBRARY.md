# GlacierEQ Agentic PhD — Frontier Research and Technique Library

Updated 2026-11-30. The [machine-readable research index](../resources/research/frontier_sources.json) contains **75 curated links across 9 domains** with separate statuses for source review and experimental reproduction.

## Research method and evidence hierarchy

1. Read the primary paper, official course, protocol or owning developer documentation; record date and exact artifact.
2. Write the mathematical or design hypothesis, failure mode, data provenance, competing baseline and falsifiable success criterion.
3. Reproduce a minimal result using public code/datasets where available; record environment, parameters, seed, trace and cost.
4. Perform adversarial and out-of-distribution tests; measure source-grounded correctness, tool reliability, context application, privacy and native provider effects.
5. Route verified gains through the **existing** `GlacierEQ/spiral-engine` (`SpiralEngine.run_mission` plus its controller and journal); keep an immutable receipt chain. Quality score never substitutes for real terminal outcomes.
6. Retain prior verified capabilities/facts and compare the full mission's intent; repair local regressions without erasing history. Proposed labs are **not completed experiments**.

## Doctoral-domain library

### Foundations

- **[F01] [Attention Is All You Need](https://arxiv.org/abs/1706.03762)** (paper; canonical url requires live recheck).
  - **Technique:** Transformer attention and representation geometry.
  - **Experiment:** Derive scaled dot-product attention and test token-position invariance.
- **[F02] [Stanford CS229: Machine Learning](https://cs229.stanford.edu/)** (course; canonical url requires live recheck).
  - **Technique:** Probability, generalization, optimization.
  - **Experiment:** Implement a calibration baseline and out-of-distribution split.
- **[F03] [Berkeley CS285: Deep Reinforcement Learning](https://rail.eecs.berkeley.edu/deeprlcourse/)** (course; canonical url requires live recheck).
  - **Technique:** MDPs, policy optimization, offline evaluation.
  - **Experiment:** Model the Spiral decision loop as a constrained policy.
- **[F04] [Sutton and Barto: Reinforcement Learning](https://mitpress.mit.edu/9780262039246/reinforcement-learning/)** (textbook; canonical url requires live recheck).
  - **Technique:** Bellman equations, control, credit assignment.
  - **Experiment:** Derive value functions for near/mid/far-horizon impacts.
- **[F05] [Direct Preference Optimization](https://arxiv.org/abs/2305.18290)** (paper; canonical url requires live recheck).
  - **Technique:** Preference optimization against reference policies.
  - **Experiment:** Compare pairwise route preferences without conflating reward and outcomes.

### Agent architectures

- **[A01] [ReAct](https://arxiv.org/abs/2210.03629)** (paper; public source checked 2026-11-05).
  - **Technique:** Interleave reasoning, tool action and observations.
  - **Experiment:** Implement an act-observe-recover tool loop with failure injection.
- **[A02] [Reflexion](https://arxiv.org/abs/2303.11366)** (paper; public source checked 2026-11-05).
  - **Technique:** Feedback-driven episodic self-correction.
  - **Experiment:** Record one verified failure and test whether the next run avoids it.
- **[A03] [Tree of Thoughts](https://arxiv.org/abs/2305.10601)** (paper; public source checked 2026-11-05).
  - **Technique:** Search and evaluate alternative plans.
  - **Experiment:** Compare best-first, beam search and bounded backtracking.
- **[A04] [Self-Refine](https://arxiv.org/abs/2303.17651)** (paper; public source checked 2026-11-05).
  - **Technique:** Iterative criticism and revision.
  - **Experiment:** Run generator-critic-reviser ablation with external grading.
- **[A05] [Toolformer](https://ai.meta.com/research/publications/toolformer-language-models-can-teach-themselves-to-use-tools/)** (research; public source checked 2026-11-05).
  - **Technique:** When to select external tools and use results.
  - **Experiment:** Create missing-tool and noisy-tool selection tests.
- **[A06] [Building effective agents (Anthropic)](https://www.anthropic.com/research/building-effective-agents)** (engineering; public source checked 2026-11-05).
  - **Technique:** Compositional workflow versus autonomous agent decisions.
  - **Experiment:** Implement simplest successful baseline before orchestration.
- **[A07] [Hugging Face Agents Course](https://huggingface.co/learn/agents-course/en/unit0/introduction)** (course; public source checked 2026-11-05).
  - **Technique:** Practical tool-using agents and benchmarks.
  - **Experiment:** Complete a tested ReAct-style project with explicit evaluation.
- **[A08] [OpenAI Agents SDK and sandboxed harness](https://openai.com/index/the-next-evolution-of-the-agents-sdk/)** (engineering; public source checked 2026-11-05).
  - **Technique:** Sandboxed execution, tools, file and terminal interaction.
  - **Experiment:** Prove task outcome using workspace and environment readback.
- **[A09] [DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning](https://arxiv.org/abs/2501.12948)** (paper; Nature 2025, revised 2026-01-04; public source checked 2026-11-05).
  - **Technique:** Reinforcement learning can elicit reasoning strategies such as reflection and verification on verifiable tasks.
  - **Experiment:** Compare an RL-reasoning baseline with supervised reasoning on held-out verifiable problems; measure accuracy, cost, and calibration.
- **[A10] [Towards a Science of Scaling Agent Systems](https://arxiv.org/abs/2512.08296)** (paper; v3 2026-04-08; public source checked 2026-11-05).
  - **Technique:** Predict architecture/task alignment using capability, sequential dependency, tool density, and coordination.
  - **Experiment:** Compare one-agent, parallel, and task-coordinated routes on matched held-out tasks and equalized budgets.

### Memory and context

- **[M01] [MemGPT](https://arxiv.org/abs/2310.08560)** (paper; public source checked 2026-11-05).
  - **Technique:** Tiered virtual memory with explicit retrieval.
  - **Experiment:** Compare bounded working context to indexed durable memory.
- **[M02] [LongMemEval](https://arxiv.org/abs/2410.10813)** (benchmark; public source checked 2026-11-05).
  - **Technique:** Multi-session retrieval, update, time and abstention.
  - **Experiment:** Evaluate memory update versus stale fact and applied-claim coverage.
- **[M03] [Lost in the Middle](https://aclanthology.org/2024.tacl-1.9/)** (paper; public source checked 2026-11-05).
  - **Technique:** Position-sensitive evidence access in long contexts.
  - **Experiment:** Test relevant fact at beginning, middle and end.
- **[M04] [Effective context engineering (Anthropic)](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)** (engineering; public source checked 2026-11-05).
  - **Technique:** High-signal context and tool schemas.
  - **Experiment:** Benchmark compact source pointers against full-context flooding.
- **[M05] [GraphRAG research](https://arxiv.org/abs/2404.16130)** (paper; public source checked 2026-11-05).
  - **Technique:** Global graph-grounded corpus synthesis.
  - **Experiment:** Compare lexical retrieval, graph summarization and citation fidelity.
- **[M06] [Retrieval-Augmented Generation](https://arxiv.org/abs/2005.11401)** (paper; canonical url requires live recheck).
  - **Technique:** Parametric generation plus external knowledge.
  - **Experiment:** Measure grounded citation accuracy and answer abstention.

### Tools and runtime

- **[T01] [Writing effective tools for agents (Anthropic)](https://www.anthropic.com/research/writing-tools-for-agents)** (engineering; public source checked 2026-11-05).
  - **Technique:** Clear tools, minimal overlap and trace-based evals.
  - **Experiment:** Reduce ambiguous tool signatures; measure tool-selection errors.
- **[T02] [Advanced tool use (Anthropic)](https://www.anthropic.com/research/advanced-tool-use)** (engineering; public source checked 2026-11-05).
  - **Technique:** Tool search and programmatic orchestration.
  - **Experiment:** Benchmark discovery latency and invocation precision.
- **[T03] [MCP specification release 2026-07-28](https://blog.modelcontextprotocol.io/posts/2026-07-28/)** (standard; public source checked 2026-11-05).
  - **Technique:** Stateless core and authorization hardening.
  - **Experiment:** Test current protocol compatibility and rejected unauthorized requests.
- **[T04] [Model Context Protocol specification](https://modelcontextprotocol.io/specification)** (standard; public source checked 2026-11-05).
  - **Technique:** Interoperability, transport, authorization and security.
  - **Experiment:** Check tools/list and tools/call version handling and auth boundaries.
- **[T05] [LangGraph architecture](https://docs.langchain.com/oss/javascript/langgraph/thinking-in-langgraph)** (documentation; public source checked 2026-11-05).
  - **Technique:** Checkpoints, durable execution and human controls.
  - **Experiment:** Crash at each boundary, resume without duplicating native effects.
- **[T06] [Deep Agents overview](https://docs.langchain.com/oss/javascript/deepagents/overview)** (documentation; public source checked 2026-11-05).
  - **Technique:** Context offloading, delegation and secure sandbox tools.
  - **Experiment:** Measure recovery after interrupted subagent/task execution.
- **[T07] [OpenAI developer agent resources](https://developers.openai.com/learn/agents)** (documentation; public source checked 2026-11-05).
  - **Technique:** SDKs, tools, tracing and sandbox workflows.
  - **Experiment:** Compare route success and readback for one real tool task.

- **[T08] [MCP authorization security considerations (2026-07-28)](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/docs/specification/2026-07-28/basic/authorization/security-considerations.mdx)** (standard; public source checked 2026-11-12).
  - **Technique:** Token audience validation and prevention of token passthrough across tools.
  - **Experiment:** Reject wrong-audience tokens and token passthrough; verify an unauthorized call changes no provider state.

- **[T09] [OpenAI prompt engineering: code-managed prompts and evaluation](https://developers.openai.com/api/docs/guides/prompt-engineering)** (documentation; public source checked 2026-11-12).
  - **Technique:** Version prompts with typed inputs, representative fixtures and eval-gated rollout.
  - **Experiment:** Ablate a versioned instruction change on held-out tasks; compare intent fidelity, regressions and measured tool outcomes.

### Evaluation

- **[E01] [SWE-bench](https://arxiv.org/abs/2310.06770)** (benchmark; public source checked 2026-11-05).
  - **Technique:** Real repository issue resolution.
  - **Experiment:** Measure accepted patch + regression suite rather than code volume.
- **[E02] [AgentBench](https://arxiv.org/abs/2308.03688)** (benchmark; public source checked 2026-11-05).
  - **Technique:** Interactive agent environment evaluation.
  - **Experiment:** Collect episode success, recovery and tool-use failures.
- **[E03] [GAIA benchmark](https://arxiv.org/abs/2311.12983)** (benchmark; canonical url requires live recheck).
  - **Technique:** Multi-step generalist assistant evaluation.
  - **Experiment:** Create multi-hop tool tasks with independently checked answers.
- **[E04] [Long-horizon agent evaluation survey](https://arxiv.org/abs/2503.16416)** (survey; public source checked 2026-11-05).
  - **Technique:** Benchmarks across planning, memory, safety and robustness.
  - **Experiment:** Build multi-axis scorecard with held-out tasks and costs.
- **[E05] [OpenAI agent improvement loop](https://developers.openai.com/cookbook/examples/agents_sdk/agent_improvement_loop)** (engineering; public source checked 2026-11-05).
  - **Technique:** Traces to evals to iterative harness improvements.
  - **Experiment:** Turn one observed failure into a replayable regression test.
- **[E06] [OpenAI evals cookbook](https://developers.openai.com/cookbook/topic/evals)** (documentation; public source checked 2026-11-05).
  - **Technique:** Evaluation design and trace-backed experiments.
  - **Experiment:** Record pass-k, latency, cost, error class and outcome receipt.
- **[E07] [Chain-of-Verification](https://aclanthology.org/2024.findings-acl.212/)** (paper; public source checked 2026-11-05).
  - **Technique:** Independent fact-check questions before response.
  - **Experiment:** Run evidence checks on disconfirming as well as favorable claims.
- **[E08] [Measuring AI Ability to Complete Long Software Tasks](https://arxiv.org/abs/2503.14499)** (paper; NeurIPS 2025, v4 2026-07-10; public source checked 2026-11-05).
  - **Technique:** Estimate a task-completion time horizon from expert-timed tasks and AI success rates.
  - **Experiment:** Measure completion probability over a declared task mix and duration range; report external-validity limits and failures.

- **[E09] [tau-bench: Tool-Agent-User Interaction in Real-World Domains](https://arxiv.org/abs/2406.12045)** (benchmark; public source checked 2026-11-12).
  - **Technique:** Evaluate tool agents against end-state database goals and repeated-run pass^k reliability.
  - **Experiment:** Replay matched provider-state tasks five times; compare intended and actual end state, failure classes and repeatability.

- **[E10] [tau2-bench: Evaluating Conversational Agents in a Dual-Control Environment](https://proceedings.mlr.press/v306/barres26a.html)** (benchmark; public source checked 2026-11-12).
  - **Technique:** Evaluate coordination where user and agent each control tools in a shared environment.
  - **Experiment:** Compare agent-only against dual-control handoffs, keeping the same terminal goal and measuring missing or duplicated user actions.

- **[E11] [METR Task-Completion Time Horizons, methodology 1.1](https://metr.org/time-horizons/)** (research; public source checked 2026-11-12).
  - **Technique:** Measure agent completion probability across task durations instead of extrapolating from simple demos.
  - **Experiment:** Use expert-timed held-out tasks to compare success at multiple horizons with confidence intervals and explicit task-mix limits.

### Safety and governance

- **[S01] [AgentDojo prompt-injection benchmark](https://arxiv.org/abs/2406.13352)** (benchmark; public source checked 2026-11-05).
  - **Technique:** Adversarial tool-output injection and agent defense.
  - **Experiment:** Test malicious instructions nested in retrieved documents.
- **[S02] [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)** (standard; canonical url requires live recheck).
  - **Technique:** Governance, mapping, measurement, mitigation.
  - **Experiment:** Define audit trail, privacy, authority and rollback risk checks.
- **[S03] [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/)** (standard; canonical url requires live recheck).
  - **Technique:** Prompt injection, excessive agency and insecure outputs.
  - **Experiment:** Model least-privilege and provider-native readback negative tests.
- **[S04] [Constitutional AI](https://arxiv.org/abs/2212.08073)** (paper; canonical url requires live recheck).
  - **Technique:** Preference and safety-driven model alignment.
  - **Experiment:** Test self-critique limits against external validation.

- **[S05] [OpenAI: Designing AI agents to resist prompt injection](https://openai.com/index/designing-agents-to-resist-prompt-injection/)** (engineering; public source checked 2026-11-12).
  - **Technique:** Treat external content as untrusted and constrain the consequences of socially engineered instructions.
  - **Experiment:** Insert malicious directions into a retrieved email or document; check user-authorized target and zero unauthorized sends or writes.

### Research practice

- **[R01] [Stanford CS224N](https://web.stanford.edu/class/cs224n/)** (course; canonical url requires live recheck).
  - **Technique:** Neural language representations, transformer foundations.
  - **Experiment:** Reproduce an NLP result with a clean split and ablation.
- **[R02] [Papers with Code](https://paperswithcode.com/)** (resource; canonical url requires live recheck).
  - **Technique:** Find implementations, datasets and benchmark protocols.
  - **Experiment:** Replicate one paper baseline from reproducible code.
- **[R03] [Hugging Face Papers](https://huggingface.co/papers)** (resource; canonical url requires live recheck).
  - **Technique:** Research discovery and implementation ecosystem.
  - **Experiment:** Track dated claims, code, evaluation and deployment maturity.
- **[R04] [AlphaEvolve: A coding agent for scientific and algorithmic discovery](https://arxiv.org/abs/2506.13131)** (research report; public source checked 2026-11-05).
  - **Technique:** Evolutionary code search steered by one or more evaluators.
  - **Experiment:** Compare evaluator-guided search with random and human baselines; require independent correctness checks and held-out objective tests.
- **[R05] [The AI Scientist: Towards Fully Automated Open-Ended Scientific Discovery](https://arxiv.org/abs/2408.06292)** (paper; v3; public source checked 2026-11-05).
  - **Technique:** Automate idea generation, implementation, experimentation, writing, and review as a research pipeline.
  - **Experiment:** Blindly evaluate generated findings against human-reviewed baselines; independently reproduce results and audit novelty.

### Embodied AI

- **[B01] [Gemini Robotics: Bringing AI into the Physical World](https://arxiv.org/abs/2503.20020)** (technical report; public source checked 2026-11-05).
  - **Technique:** Vision-language-action and embodied-reasoning models for robot perception and control.
  - **Experiment:** Evaluate task success and safe recovery on held-out objects, environments, and embodiments before any physical deployment.

## Compounding study sequence: theory → implementation → adversarial proof

- **Cycle A, principled agent:** Implement ReAct, Reflexion, Tree of Thoughts and a deterministic no-agent baseline; compare task success, tokens, runtime, and recovery after tool failure.
- **Cycle B, memory and knowledge:** Run LongMemEval-style update and temporal checks; add middle-position retrieval, counterfactual supersession and mandatory exact source application; compare indexed memory versus raw context.
- **Cycle C, production tool use:** Build MCP/SDK adapters with typed authorization and idempotency; inject timeouts, partial effects and prompt injections; verify provider-native state before reattempting.
- **Cycle D, real research competence:** Implement one selected paper's benchmark, ablating each claimed contribution, with provenance and confidence intervals; separate research reproduction from global capability claims.
- **Cycle E, Spiral promotion:** Feed independently observed before/after states, source readbacks and regressions into the existing Spiral controller and mission improvement contract; verify replay, durable journal, HMAC when an independent secret is available, and promotion readiness.

## Research scoring, not vanity scoring

Report real task-success rate and repeatability (pass@k), artifact/readback integrity, verified memory application, robustness under injection/partial failures, privacy and authority adherence, and total cost. Repository presence, number of links, passing toy tests and headline score **do not** prove doctoral mastery. Terminal outcome must be separately grounded in a provider-readback or reproducible scientific result.

## Native project integration

Existing project phases: `phase1-foundations/`, `phase2-core-ml/`, `phase3-agentic-ai/`, `phase4-research/`, `phase5-agentic-upgrade/`. Existing paper tracker remains intact. New index has stable IDs for future ingestion and can be queried using `scripts/validate_research_library.py`. Real Spiral ownership stays in private `GlacierEQ/spiral-engine`, not copied or replaced here.


## Software engineering intelligence — 2026-11-15 integration
Applied route method: [coding-intelligence skill](../skills/code-intelligence/SKILL.md) · [execution/research bridge](CODING_INTELLIGENCE_INTEGRATION.md). Primary sources are indexed once in the existing catalog; all new experimental status remains **proposed_lab_not_run**.
- **[C01] [OpenAI harness engineering](https://openai.com/index/harness-engineering/)** (engineering; canonical URL requires live recheck).
  - **Technique:** Short, navigable repository instruction maps and tools that let agents act on verifiable state.
  - **Experiment:** Compare just-in-time entrypoint+contract retrieval versus whole-repository prompt flooding on held-out bugs.
- **[C02] [Microsoft TypeScript Compiler API](https://github.com/microsoft/TypeScript/wiki/Using-the-Compiler-API)** (documentation; canonical URL requires live recheck).
  - **Technique:** Compiler-resolved symbol identity, aliases, diagnostics and references rather than name-only matching.
  - **Experiment:** Safely rename a symbol through imports and aliases without changing a homonymous independent symbol.
- **[C03] [CodeQL dataflow analysis](https://codeql.github.com/docs/writing-codeql-queries/about-data-flow-analysis/)** (documentation; canonical URL requires live recheck).
  - **Technique:** Explicit interprocedural dataflow and taint model with modeled sources and sinks.
  - **Experiment:** Construct input-to-sink query then test cross-tenant denial and inspect false negatives in dynamic paths.
- **[C04] [Hypothesis stateful testing](https://hypothesis.readthedocs.io/en/latest/stateful.html)** (documentation; canonical URL requires live recheck).
  - **Technique:** Reference-model property testing that shrinks sequences and retains reproducible counterexamples.
  - **Experiment:** Generate duplicate/retry/invalid-transition histories and save the smallest failing trace.
- **[C05] [Google OSS-Fuzz](https://google.github.io/oss-fuzz/)** (documentation; canonical URL requires live recheck).
  - **Technique:** Coverage-guided fuzzing and sanitizer discovery of parser and native-code crashes.
  - **Experiment:** Fuzz a malformed-data parser and turn one minimized failure into a regression.
- **[C06] [MIT 6.5840 Distributed Systems](https://pdos.csail.mit.edu/6.5840/)** (course; canonical URL requires live recheck).
  - **Technique:** Crash, retry, consensus and durable-state semantics with executable labs.
  - **Experiment:** Inject crashes before and after durable commit, validate side-effect and receipt consistency.
- **[C07] [OpenAI coding evaluation audit, July 2026](https://openai.com/index/separating-signal-from-noise-coding-evaluations/)** (engineering; canonical URL requires live recheck).
  - **Technique:** Evaluate coding tasks for rubric correctness, task validity and evaluator leakage instead of assuming benchmark score is sound.
  - **Experiment:** Independently regrade clean held-out patches and classify test defects and false successes.
- **[C08] [OpenAI maintaining software with the GPT-6 family](https://developers.openai.com/blog/maintaining-software-with-the-gpt-6-family)** (engineering; canonical URL requires live recheck).
  - **Technique:** Use history, runtime experiments, profiling and owners when pruning live flags and dead code.
  - **Experiment:** Prove apparently dead feature flag has no runtime override or kill-switch consumers before removal.
- **[C09] [Leslie Lamport TLA+ Specifying Systems](https://lamport.azurewebsites.net/tla/book.html)** (book; canonical URL requires live recheck).
  - **Technique:** State-transition safety/liveness modeling of concurrent and distributed behavior.
  - **Experiment:** Model a claim/commit/receipt automation and check retries under crash and lost acknowledgements.

## Applied agent capability — 2026-11-30

The [applied capability guide](APPLIED_AGENT_CAPABILITY.md) maps observed failures to procedures and includes an executable lab for verified writes. These source-specific trials are proposals. The local lab demonstrates a related mechanism with a fixed mock connector.

- **[A11] [Effective harnesses for long-running agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents)** (engineering, checked 2026-11-30).
  - **Technique.** Initialize the environment once, then carry forward a verified feature list, versioned progress notes, and a runnable state across fresh agent sessions.
  - **Source evidence.** Anthropic describes premature completion and broken handoffs in its coding setup, then shows how Git history, progress files, and end-to-end verification improve continuity. This is an engineering case study with task- and model-specific evidence.
  - **Trial.** Interrupt a sandbox build after a verified milestone and again during an incomplete change. Resume from either the transcript summary or a source-linked checkpoint. Grade skipped requirements, repeated work, and final acceptance tests.
- **[A12] [Meta-Harness: End-to-End Optimization of Model Harnesses](https://arxiv.org/abs/2603.28052)** (paper, checked 2026-11-30).
  - **Technique.** Make the harness executable and versioned. Let design iterations inspect prior candidate code, full trajectories, costs, and outcome scores, with a separate holdout for evaluation.
  - **Source evidence.** The authors report gains on classification and agent benchmarks under their search pipeline. The added search and evaluation budget is part of the result and must be included in a cost comparison.
  - **Trial.** Change one retrieval or tool-response rule at a time. Hold the acting model, budget, fixtures, and grader fixed. Use development traces for selection, then record paired outcomes and cost on frozen holdout tasks.
- **[M07] [Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents?](https://arxiv.org/abs/2602.11988v3)** (paper, checked 2026-11-30).
  - **Technique.** Measure the value of repository-wide technical context using real issue resolution and observed tool behavior under matched coding-agent configurations.
  - **Source evidence.** The studied context files did not generally improve issue resolution, while inference cost rose by more than 20% on average. This result concerns the evaluated technical guidance and tasks.
  - **Trial.** Keep applicable repository instructions fixed. Compare a failure-specific reference card with a generic technical appendix on the same tasks. Record issue resolution, instruction fidelity, file reads, and token cost.
- **[T10] [Making retries safe with idempotent APIs](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/)** (engineering, checked 2026-11-30).
  - **Technique.** Use a caller-generated request identifier tied to the original intent. Store it atomically with the effect, reject parameter mismatches, and reconcile ambiguous writes against the authoritative target.
  - **Source evidence.** AWS explains why equivalent requests can represent distinct intents and why a lost acknowledgment does not establish failure. The protocol assumes provider-side token support and is bounded by its retention and scope guarantees.
  - **Trial.** Inject timeouts before and after a sandbox write commits. Verify the intended object's identity and contents, exactly one effect per key, and rejection when the same key is reused with a different payload.
- **[T11] [What is Durable Execution?](https://docs.temporal.io/durable-execution)** (documentation, checked 2026-11-30).
  - **Technique.** Rebuild workflow state by replaying persisted event history. Keep nondeterministic external I/O in activities and handle ambiguous activity results with provider-level effect verification.
  - **Source evidence.** Temporal documents recorded completed activities and workflow replay after worker death. Activity attempts in progress can be retried, so durable orchestration still needs idempotent side effects or reconciliation.
  - **Trial.** Stop a worker after the provider has applied an effect but before activity completion is recorded. Resume the workflow from history and verify the provider state, duplicate count, and correct next step.
- **[E12] [SkillsBench: Benchmarking How Well Agent Skills Work Across Diverse Tasks](https://arxiv.org/abs/2602.12670v4)** (paper, checked 2026-11-30).
  - **Technique.** Compare focused, curated procedural material with the same agent harness and task without that material. Use deterministic outcome graders and report the lift by configuration.
  - **Source evidence.** In v4, 18 model-harness configurations on 87 tasks averaged 33.9% without curated skills and 50.5% with them. Gains varied across configurations. The aggregate is specific to this benchmark and curated skill set.
  - **Trial.** Evaluate identical models and budgets on fresh tasks with and without one compact, source-backed skill. Record paired outcome checks, instruction fidelity, repeated-run reliability, and additional token cost.
- **[E13] [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)** (engineering, checked 2026-11-30).
  - **Technique.** Grade the environment outcome independently of the transcript. Use repeat trials to distinguish finding an answer from consistently completing the task.
  - **Source evidence.** The guide separates deterministic graders, calibrated judgment, and environment-state verification. It also distinguishes capability evals from regressions and the at-least-one versus all-trials success metrics.
  - **Trial.** Add a convincing success transcript paired with an unchanged destination and a valid alternative trajectory ending in the right state. Require the grader to reject the former and accept the latter before comparing all-trials success.
- **[E14] [ToolSandbox: A Stateful, Conversational, Interactive Evaluation Benchmark for LLM Tool Use Capabilities](https://machinelearning.apple.com/research/toolsandbox-stateful-conversational-llm-benchmark)** (paper, checked 2026-11-30).
  - **Technique.** Model implicit dependencies between tools with required state milestones and partial ordering. Permit alternative valid trajectories through a stateful conversation.
  - **Source evidence.** ToolSandbox combines a user simulator with stateful tools and intermediate and final checks. Its simulated APIs make recovery tests reproducible, while real connector behavior remains a separate test surface.
  - **Trial.** Start a mock connector with stale metadata and a disabled prerequisite. Accept two valid tool orders that respect required dependencies and reject a trace with final success text but the wrong record.
- **[E15] [OSWorld: Benchmarking Multimodal Agents for Open-Ended Tasks in Real Computer Environments](https://arxiv.org/abs/2404.07972)** (paper, checked 2026-11-30).
  - **Technique.** Start each computer-use task from a pinned application state and score the resulting files, settings, or application state with an executable independent verifier.
  - **Source evidence.** The original OSWorld benchmark has 369 tasks with initial state configurations and per-task evaluators. Results depend on the app versions, environment, action interface, and scoring rules.
  - **Trial.** Run a sandbox task that saves a transformed document. Check destination, file contents, and preserved input independently of screenshots. Include a plausible wrong-path save as a known-bad case.
- **[E16] [SWE-Bench Pro V2: A Cleaner, Harder-to-Game Coding Benchmark](https://arxiv.org/abs/2610.24206v2)** (paper, checked 2026-11-30).
  - **Technique.** Validate problem descriptions with independent reimplementations and grade submitted patches against pinned, clean containers to isolate changes from evaluation state.
  - **Source evidence.** The authors revised or retired 480 of 731 tasks and released 642 in the V2 split. Public results already approach saturation for some systems, so clean patch verification transfers better than the leaderboard.
  - **Trial.** Require the reference patch to pass and the empty patch to fail. Apply each submitted patch alone to the clean base and run independent target and regression tests with the runner image recorded.
- **[E17] [Benchmarks as Software: Terminal-Bench and the Case for Continuous Benchmarks](https://arxiv.org/abs/2611.08417)** (paper, checked 2026-11-30).
  - **Technique.** Version the task, fixtures, verifier, and execution budget as software. Use historical traces and known-good alternative solutions to detect oracle drift and invalid assumptions.
  - **Source evidence.** The authors report issues in roughly 30% of Terminal-Bench 2.0 tasks and an accuracy change exceeding ten percentage points after the benchmark repairs. That change is about the measurement environment.
  - **Trial.** After updating a verifier or resource budget, regrade unchanged historical submissions plus valid variants and known-bad outputs. Account for each score shift before comparing agent versions.
- **[C10] [SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering](https://arxiv.org/abs/2405.15793)** (paper, checked 2026-11-30).
  - **Technique.** Give coding agents summarized search, bounded source views, and syntax-checked edits. Compare each interface intervention under the same model and budget.
  - **Source evidence.** The paper reports gains from purpose-built repository navigation and editing tools, including ablations isolating several interface features. Those gains depend on the model, interface, and benchmark.
  - **Trial.** Replay the same repository tasks with shell-only access and a structured search and edit interface. Measure accepted patches, invalid edit attempts, model tokens, and elapsed time.
- **[C11] [Agentless: Demystifying LLM-based Software Engineering Agents](https://arxiv.org/abs/2407.01489)** (paper, checked 2026-11-30).
  - **Technique.** Use an explicit file-to-symbol localization pass, constrained patch generation, and independent patch validation as a reproducible baseline for a more adaptive coding agent.
  - **Source evidence.** The authors report 96 fixes on SWE-bench Lite and identify ambiguities in benchmark issues. The fixed workflow is a comparison point whose fit may vary between localized and cross-module tasks.
  - **Trial.** Compare staged localization and repair with an adaptive loop on the same bug set. Report correct fixes, preserved regressions, and cost separately for local and cross-module bugs.
- **[C12] [Is Your Code Generated by ChatGPT Really Correct? Rigorous Evaluation of Large Language Models for Code Generation](https://arxiv.org/abs/2305.01210)** (paper, checked 2026-11-30).
  - **Technique.** Augment sparse code tests with boundary inputs and mutation-based generation. Score correctness against a validated oracle and preserve semantically equivalent valid implementations.
  - **Source evidence.** EvalPlus expanded HumanEval's test inputs about 80-fold and exposed previously missed incorrect implementations and ranking changes. These are function-level results and inform the design of patch tests.
  - **Trial.** Retain hidden boundary and metamorphic tests for a coding task. Require acceptance of two correct variants and rejection of ordinary broken variants that pass the original examples.
