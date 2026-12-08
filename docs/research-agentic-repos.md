# Open repos with agentic workflows and multi-agent systems

Research date: 2026-12-08. Focus: coding, system analysis (requirements/specs, plus ops analytics), QA.
Lens: what waku-agent can learn about Harness, Loop, Memory, Eval. Star counts left out on purpose: sources disagreed.

## Start here (top 5 to read)

| Repo | Why |
|---|---|
| [SWE-agent/mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent) | ~100-line agent class, bash as the only tool. Closest in spirit to waku's "loop you can read". |
| [anthropics/claude-cookbooks](https://github.com/anthropics/claude-cookbooks) (`patterns/agents`) | Reference notebooks for orchestrator-workers and evaluator-optimizer, from [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents). Path may have moved after the repo rename. |
| [bmad-code-org/BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD) | Role-based multi-agent SDLC: Analyst, PM, Architect, then SM, Dev, QA through story files. Best match for "system analyst + coding + QA" in one pipeline. MIT. |
| [Playwright Test Agents](https://playwright.dev/docs/test-agents) | Planner, Generator, Healer: a clean three-agent QA loop. Ships as `.claude/agents/` definitions + MCP config. |
| [HolmesGPT/holmesgpt](https://github.com/HolmesGPT/holmesgpt) | CNCF Sandbox SRE agent: ReAct loop over logs, metrics, traces to find root cause. |

## Coding

- **[mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent)**: minimal single agent, v2, recommended by its maintainers over full SWE-agent. Pattern: one loop + shell.
- **OpenHands** ([All-Hands-AI/OpenHands](https://github.com/All-Hands-AI/OpenHands)): full platform for an autonomous software engineer, sandboxed runtime, multi-agent delegation.
- **MetaGPT** ([FoundationAgents/MetaGPT](https://github.com/FoundationAgents/MetaGPT)): "software company" of roles (PM, architect, engineer) passing SOP documents. [Paper](https://arxiv.org/abs/2308.00352).
- **ChatDev** ([OpenBMB/ChatDev](https://github.com/OpenBMB/ChatDev)): roles chat in phases (design, code, test). Now branded ChatDev 2.0.
- **[github/spec-kit](https://github.com/github/spec-kit)**: spec-driven development; spec -> plan -> tasks -> implement with Claude Code, Copilot, Gemini CLI.
- **Claude Code subagent libraries**: [VoltAgent/awesome-claude-code-subagents](https://github.com/VoltAgent/awesome-claude-code-subagents), [wshobson/agents](https://github.com/wshobson/agents), [0xfurai/claude-code-subagents](https://github.com/0xfurai/claude-code-subagents). Prompt collections, not architecture; review before installing.
- **Orchestrators for parallel coding agents**: [multica-ai/multica](https://github.com/multica-ai/multica) (issues assigned to agents), [RISE-X-Lab/OpenCollab](https://github.com/RISE-X-Lab/OpenCollab) (per-agent token budgets, JSONL tracing; same tracing idea as `waku/ops`).

## Multi-agent patterns, side by side

- **[martimfasantos/ai-agents-frameworks](https://github.com/martimfasantos/ai-agents-frameworks)**: one folder per framework (LangGraph, AutoGen, CrewAI, OpenAI Agents SDK...) with runnable examples. Best for comparing.
- Pattern map: **supervisor** (LangGraph `langgraph-supervisor`), **handoff/swarm** (OpenAI Agents SDK triage, `langgraph-swarm`), **group chat** (AutoGen; AutoGen is in maintenance, AG2 fork is active). Source: [comparison](https://ryanalberts.github.io/best-of-Agent-Harnesses/compare/multi-agent-orchestration/).

## System analysis (requirements, specs)

- **BMAD-METHOD**: Analyst + PM + Architect agents produce PRD and architecture docs before any code. Most practical.
- **spec-kit**: the spec as the central artifact; constitution, spec, plan, tasks.
- **[GPT-Laboratory/multiagent-story-generation](https://github.com/GPT-Laboratory/multiagent-story-generation)**: research code (Tampere Univ.): Product Owner, QA, Developer, Manager agents generate, score and prioritise user stories. [Paper](https://arxiv.org/abs/2409.00038). Licence and maintenance not checked.
- Research only, no code found: [iReDev](https://arxiv.org/html/2507.13081v1) (interviewer, end-user, analyst, archivist, reviewer agents), ReqLens (SRS from mixed documents).

## System analytics (ops, incidents)

- **[HolmesGPT](https://github.com/HolmesGPT/holmesgpt)**: single agentic loop with many read-only tools (Prometheus, logs, K8s); also a 24/7 operator mode. Good model for safe tool design.
- **[k8sgpt-ai/k8sgpt](https://github.com/k8sgpt-ai/k8sgpt)**: rule-based scanner, LLM only explains findings. Useful contrast: deterministic first, LLM second (like waku's deterministic vs judge evals).

## QA

- **Playwright Test Agents**: Planner explores app -> Markdown plan; Generator -> tests; Healer runs and repairs. Since Playwright 1.56.
- **[qodo-ai/qodo-cover](https://github.com/qodo-ai/qodo-cover)** (ex cover-agent): generate unit tests, keep only those that compile, pass and raise coverage. Generator + verifier loop. AGPL-3.0.
- **[proffesor-for-testing/agentic-qe](https://github.com/proffesor-for-testing/agentic-qe)**: MCP server with a fleet of QE agents (test gen, coverage gaps, flaky detection).
- **QuAIA** ([SourceForge](https://sourceforge.net/projects/quaia/)): agents for requirements review, test design, UI/API execution, bug filing; vision-based, no locators. AGPL-3.0, parts still prototype.
- **[furudo-erika/ai-testing-agent](https://github.com/furudo-erika/ai-testing-agent)**: small LangChain example: plan API tests -> pytest -> run -> feedback. Readable teaching size.

## What fits waku-agent

1. **Evaluator-optimizer for tools**: qodo-cover's "keep only verified output" maps onto the release gate.
2. **Planner/Generator/Healer** is a ready teaching example of multi-agent with clear roles; could live as an opt-in example, not core.
3. **Deterministic first, LLM second** (k8sgpt) mirrors `evals/deterministic` vs `evals/judge`.
4. **Per-agent budgets + JSONL traces** (OpenCollab) extend `waku/ops/tracing` naturally if subagents are added.
