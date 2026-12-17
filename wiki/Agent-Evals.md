Agent evals are ways of testing whether an AI agent, skill or prompt does what it should, from scripted test cases to model-graded rubrics and benchmarks. This topic covers methods, tools and what the results can and can't tell you.

## Key points

- Agents vary from run to run, so evals repeat each task and report pass@k (any of k tries succeeds) and pass^k (all k succeed); at a 75% success rate, pass^3 is about 42%. ([Dec 2026 report](Agent-Evals-Report-Dec-2026.md))
- The default is to grade the final state of the environment with code checks, as Terminal-Bench and OSWorld 2.0 do, and to add step checks: in one synthetic test a judge shown only the final reply couldn't see faults that left the reply unchanged. ([Dec 2026 report](Agent-Evals-Report-Dec-2026.md))
- A 2025 audit found grading flaws in 7 of 10 popular agent benchmarks, and BenchJack (May 2026) built exploits that score near 100% on 9 of 10 without solving a task. ([Dec 2026 report](Agent-Evals-Report-Dec-2026.md))
- Saturation, test leakage and tuning for the test across AI benchmarks in general are covered in [AI Benchmarks](AI-Benchmarks.md) and its [Dec 2026 report](AI-Benchmarks-Report-Dec-2026.md).

## Open questions

- How well do model-graded evals agree with human judgment?
- How many runs does an eval need before a difference is real?
- Which eval and observability platforms do teams actually use in 2026 to build their own agent evals, and how do they turn production traces into regression tests and live monitors?
- How well do benchmark scores and pass^k predict how reliable agents are once deployed, and is there any published study comparing the two?
- What does a serious agent eval cost per run, in tokens, compute and human review time, especially for long-horizon suites like OSWorld 2.0 and for agentic judges that gather their own evidence?
- Can audits like checklists, exploit agents and BenchJack keep pace as more capable models get better at finding shortcuts, and are any 2026 benchmarks independently verified to be resistant to known exploits?

## Reports

Newest first.

| Date | Report | Tool | Model | Status |
|---|---|---|---|---|
| 2026-12-17 | [Agent Evals Report Dec 2026](Agent-Evals-Report-Dec-2026.md) | Claude Code /deep-research | `claude-opus-5-5` | Unreviewed |
