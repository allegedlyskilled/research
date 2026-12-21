Multi-agent systems split work between several model instances, such as an orchestrator that hands tasks to subagents running in parallel. This topic covers the patterns, what they cost, and when they beat a single agent.

## Key points

- Whether several agents beat one depends on the task. In a study of 260 setups on six tests, a central orchestrator scored 81% better than one agent on financial analysis (0.631 against 0.349), while every multi-agent design did 39–70% worse on step-by-step planning in Minecraft. The average was near zero because large gains and losses cancelled out. ([Dec 2026 report](Multi-Agent-Systems-Report-Dec-2026.md))
- Anthropic names three cases where several agents consistently beat one: keeping irrelevant material out of the main agent's context, running independent parts in parallel, and giving each agent fewer tools and a narrower job. Elsewhere, it says, coordination usually costs more than it gains. This is vendor guidance, not a measurement. ([Dec 2026 report](Multi-Agent-Systems-Report-Dec-2026.md))
- Anthropic says several agents typically use 3–10 times the tokens of one on equivalent tasks and often take longer in total, and that the main gain from working in parallel is thoroughness, not speed. It gives no task list or sample size. ([Dec 2026 report](Multi-Agent-Systems-Report-Dec-2026.md))
- Two coding agents working as peers on features that could conflict succeeded far less often than one agent doing both: 28% against 48% for GPT-5, and 26% against 47% for Claude Sonnet 4.5. Messaging cut merge conflicts for most models but didn't significantly raise success. The test had no orchestrator. ([Dec 2026 report](Multi-Agent-Systems-Report-Dec-2026.md))
- Some reported gains vanish in a fairer comparison. In an audit of nine studies, 53 of 123 cases where several agents beat a single attempt vanished once the single model could try several times; the other 70 stayed ahead. The audit is a preprint by one author. ([Dec 2026 report](Multi-Agent-Systems-Report-Dec-2026.md))
- Debate among copies of one small model did no better than voting over repeated answers (56.7% against 58.1%, not a significant gap). It ended unanimous and wrong on 16.4% of questions, against 2.4% for five separate answers. ([Dec 2026 report](Multi-Agent-Systems-Report-Dec-2026.md))
- In a UC Berkeley study of open-source multi-agent systems, the most common failures were repeating steps (15.7%), acting differently from the stated reasoning (13.2%) and not noticing the task was done (12.4%). Many reviewer agents made only superficial checks. The models date from 2025 or earlier. ([Dec 2026 report](Multi-Agent-Systems-Report-Dec-2026.md))
- The run confirmed nothing on standards between vendors, on how errors spread or on debugging, and little on 2026 products. The report lists unchecked leads on each. ([Dec 2026 report](Multi-Agent-Systems-Report-Dec-2026.md))

## Open questions

- When does splitting work across agents improve results rather than just cost more, on current models and with the same token budget for the single agent?
- How do agents share what they've learned without losing detail?
- How often does one agent's mistake reach the final result, and which checks catch it?
- Which testing and debugging practices work, and how much engineering time do they take?
- How much is Agent2Agent (A2A), a standard for agents from different vendors to work together, used in production, as opposed to supported?

## Reports

Newest first.

| Date | Report | Tool | Model | Status |
|---|---|---|---|---|
| 2026-12-21 | [Multi Agent Systems Report Dec 2026](Multi-Agent-Systems-Report-Dec-2026.md) | Claude Code /deep-research | `claude-opus-5-5` | Unreviewed |
