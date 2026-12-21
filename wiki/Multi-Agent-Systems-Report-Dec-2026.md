| Field | Value |
|---|---|
| **Topic** | [Multi-Agent Systems](Multi-Agent-Systems.md) |
| **Date** | 2026-12-21 |
| **Tool** | Claude Code /deep-research |
| **Model** | `claude-opus-5-5` |
| **Status** | Unreviewed |
| **Reviewed by** | None yet |

## Prompt

> Research multi-agent systems in AI: setups that split work between several model instances, such as an orchestrator that hands tasks to subagents running in parallel. Explain in plain language why anyone would use several agents and not one, and describe the main patterns: an orchestrator with workers, parallel fan-out over independent subtasks, pipelines where one agent hands off to the next, and agents that review or debate each other's work. Document the state of practice as of 2026: the products and frameworks that ship these patterns, and the standards for agents from different vendors to talk to each other. Document what they cost next to a single agent in tokens, time and engineering effort, and the measured results: the kinds of task where several agents beat one and the kinds where they do worse. Cover how they fail: errors passed from agent to agent, context lost in handoffs, duplicated or conflicting work, and the difficulty of testing and debugging them.

## Summary

Several agents beat one on some kinds of task and lose on others: in the controlled study the report leans on most, results ranged from 81% better on financial analysis to 70% worse on step-by-step planning, with an average near zero. Anthropic reports that several agents typically use 3 to 10 times the tokens of one, and OpenAI and Anthropic both advise starting with a single agent. Much of the evidence is vendor guidance or single papers on models from 2025 or earlier, and in one audit 53 of 123 reported wins vanished once the single model could try several times. The sections on products, standards, error spread and debugging rest on unchecked leads, which the run read in a source but didn't fact-check.

## Report

### Multi-agent systems

**Bottom line:** Whether several agents beat one depends on the task. In the largest study checked, results ranged from 81% better to 70% worse than a single agent, and averaged about zero. Anthropic says several agents typically use 3–10 times the tokens. Anthropic, OpenAI and LangChain all advise getting the most out of one agent first. The run confirmed nothing on standards for agents from different vendors, and little on 2026 products, so those parts rest on unchecked leads.

The run used 105 agents. It fetched 23 sources and pulled 115 claims from them. It checked 25 of those claims: 23 held up and 2 were rejected. The 23 come from seven sources, three of them vendor pages. Points marked as leads were read in a source but not fact-checked.

#### Why use several agents
Anthropic names three situations where several agents consistently beat one, and says that elsewhere coordination usually costs more than it gains ([Anthropic, Jan 2026](https://claude.com/blog/building-multi-agent-systems-when-and-how-to-use-them)):

- **Keeping clutter out:** a subagent reads a lot of material and returns only what matters, so the main agent's context stays clean.
- **Working in parallel:** independent parts of a task run at the same time. Anthropic says the main gain is more thorough coverage, not speed.
- **Specializing:** each agent gets fewer tools and a narrower job. LangChain agrees this helps when one agent has too many tools and picks badly among them ([LangChain](https://docs.langchain.com/oss/python/langchain/multi-agent)).

#### The main patterns

| Pattern | How it works | What the evidence says |
|---|---|---|
| Orchestrator with workers | One agent splits the task, calls specialists and combines their results | Best result in the 260-setup study, on financial analysis |
| Parallel fan-out | Independent subtasks run side by side | More coverage; speed gains vary |
| Handoff or pipeline | One agent passes control and the conversation to the next | Detail can be lost at each handoff |
| Review or debate | Agents check or argue over each other's answers | Reviewers seem to help; debate did no better than voting in one test |

OpenAI's guide documents the first and third as the "manager" and "handoff" patterns ([OpenAI](https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/)). No confirmed claim describes a pipeline with fixed stages.

#### What it costs
- **Tokens:** Anthropic reports 3–10 times as many as one agent on equivalent tasks. It gives no task list or sample size.
- **It varies by pattern:** in LangChain's worked example, parallel patterns take about 9,000 tokens, handoffs more than 14,000, and one agent that loads extra instructions about 15,000. The order changes for simpler requests.
- **Time:** Anthropic says parallel runs often take longer in total than one agent.
- **Engineering effort:** Anthropic has seen teams spend months on a multi-agent design, then match it by prompting one agent better. That is an anecdote with no numbers.
- **Lead: a measured range.** The 260-setup study put token budgets at 1.6 to 6.2 times a single agent's ([paper](https://arxiv.org/abs/2512.08296)).
- **Lead: time can also fall.** Anthropic said in 2025 that running subagents and tools in parallel cut research time by up to 90% on complex questions, compared with its own earlier step-by-step agents ([Anthropic](https://www.anthropic.com/engineering/multi-agent-research-system)).

#### Where several agents do better, and worse

| Task | Result against one agent | Source |
|---|---|---|
| Financial analysis, central orchestrator | 81% better | [260 setups](https://arxiv.org/abs/2512.08296) |
| Step-by-step planning (PlanCraft) | 39–70% worse, in every design | Same study |
| Two coding agents building features that may conflict | About 25% success, roughly half the single-agent rate | [CooperBench](https://arxiv.org/abs/2601.13295) |
| Debate among copies of a small model | 56.7%, against 58.1% for voting over repeated answers (not a significant gap) | [Audit and tests, Nov 2026](https://arxiv.org/abs/2611.17610) |

- **The percentages are relative.** The 81% gain took the score from 0.349 to 0.631.
- **Fair comparisons shrink the gains.** An audit of nine studies looked at 123 cases where several agents beat one attempt by a single model. In 53 of them, the advantage vanished once the single model could try several times. It is a preprint by one author, mostly about debate systems.
- **Splitting one question's evidence is costly.** In a test built to be hard, debating agents that each held part of the evidence got 18% right. One agent with all of it got 93%, using about a thirtieth of the tokens.
- **These tests have limits.** The debate tests used one small model. CooperBench had no orchestrator, so it says little about orchestrator setups.
- **Lead: research suits several agents.** Anthropic's 2025 research system beat its single agent by 90% on the company's own test, mainly on broad questions with independent parts ([Anthropic](https://www.anthropic.com/engineering/multi-agent-research-system)).
- **Lead: strong single agents gain less.** In the 260-setup study, adding agents tended to hurt once one agent already scored above about 45%.

#### How they fail
- **Lost detail:** Anthropic describes a "telephone game" when work is split by role, such as planner, coder and tester. In one experiment, the subagents spent more tokens coordinating than working.
- **Duplicated and conflicting work:** in CooperBench, the biggest cause of failure was misjudging what the partner was doing (42% of 50 failures studied). Letting agents message each other reduced merge conflicts for most models, but didn't significantly raise success.
- **Repetition and stopping problems:** a UC Berkeley study sorted failures into 14 types. The most common were repeating steps (15.7%), acting differently from the stated reasoning (13.2%) and not noticing the task was done (12.4%). Forgetting the conversation was rarer, at 2.8% ([MAST](https://arxiv.org/abs/2503.13657)).
- **High failure rates:** open-source frameworks in that study failed 41–87% of tasks. The tests differed and there was no single-agent comparison. The models date from 2025 or earlier.
- **Shallow checking:** systems with a reviewer agent generally failed less, but many reviewers checked only basics, such as whether code compiles.
- **Agreeing on a wrong answer:** debate ended unanimous and wrong on 16.4% of questions, against 2.4% for five separate answers.

**Leads: errors that spread, and debugging**
- **One false claim can reach everyone.** Researchers planted one in six frameworks, and in five of them it reached every agent. Planted in an orchestrator it spread to all; planted in a worker it reached 10–16% ([paper, 2026](https://arxiv.org/pdf/2603.04474)). This shows how errors spread, not how often they start.
- **Finding the cause is hard.** The best automated method named the responsible agent 54% of the time, and the exact step 14% of the time ([Who&When, 2025](https://arxiv.org/abs/2505.00212)).

#### Products and standards in 2026
Everything in this section is a lead.

- **Claude Code:** its agent teams feature, where separate sessions work together, is experimental and off by default. The docs suggest starting with 3–5 teammates ([docs](https://code.claude.com/docs/en/agent-teams.md)).
- **OpenAI Agents SDK:** supports handoffs and a manager that calls other agents as tools ([docs](https://developers.openai.com/api/docs/guides/agents/orchestration)).
- **Microsoft Agent Framework:** reached version 1.0 in April 2026 with five patterns: sequential, concurrent, handoff, group chat and Magentic-One ([Microsoft](https://devblogs.microsoft.com/agent-framework/microsoft-agent-framework-version-1-0/)).
- **Devin:** a manager agent can start child agents. Its maker, Cognition, says the setups that work keep one agent doing the writing while others advise or review ([Cognition, Apr 2026](https://cognition.com/blog/multi-agents-working)).
- **Agent2Agent (A2A):** the main cross-vendor standard this run found.
  - It lets agents find each other, hand over tasks and return results. MCP covers a different layer: connecting an agent to tools and data.
  - Google launched it in April 2025, and version 1.0 shipped in March 2026. It joined the Agentic AI Foundation in August 2026 ([AAIF](https://aaif.io/blog/a2a-joins-aaif)).
  - Its backers count over 150 supporting organizations. The April announcement appears to name no production customers ([Linux Foundation](https://www.linuxfoundation.org/press/a2a-protocol-surpasses-150-organizations-lands-in-major-cloud-platforms-and-sees-enterprise-production-use-in-first-year?hsLang=en)).

#### Rejected claims
- That LangChain's subagents use 67% fewer tokens because of context isolation (1–2). The page's own totals suggest about 40%.
- That pairs of coding agents average about 30% lower success at every difficulty level (0–3).

#### Open questions
- How do orchestrator setups on current frontier models compare with one agent given the same token budget?
- How often does one agent's mistake reach the final result, and which checks catch it?
- How much is A2A used in production, as opposed to supported?
- Which testing and debugging practices work, and how much engineering time do they take?

## Sources

| Source | Checked | Notes |
|---|---|---|
| [Anthropic, Jan 2026](https://claude.com/blog/building-multi-agent-systems-when-and-how-to-use-them) | Yes | Anthropic, 23 Jan 2026 (the link redirects to claude.com/resources/articles): the three situations; "3-10x more tokens than single-agent approaches for equivalent tasks"; "The primary benefit of parallelization is thoroughness, not speed"; "often take longer overall"; the months-long builds matched by better prompting; the "telephone game" and the software-role experiment. No task list, sample size or timings. See Review notes on time. |
| [LangChain](https://docs.langchain.com/oss/python/langchain/multi-agent) | Yes | Living docs, multi-domain example: subagents and router about 9K tokens, handoffs 14K+, skills 15K; several agents help when one "has too many tools and makes poor decisions about which to use". Illustrative counts, not a benchmark. See Review notes on what the 15K figure is. |
| [OpenAI](https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/) | Yes | Dated 15 Jan 2026: "maximize a single agent's capabilities first"; a "manager" that calls other agents as tools, and a "decentralized" pattern in which agents hand off to each other along with "the latest conversation state". |
| [paper](https://arxiv.org/abs/2512.08296) | Yes | v3, Apr 2026: 260 setups on six tests, OpenAI, Google and Anthropic models; Finance Agent 0.349 to 0.631 (+80.8%) with a central orchestrator; PlanCraft -39.1% to -70.0% across all four multi-agent designs; overall mean -0.3% (95% CI -58.7% to +77.2%). See Review notes on the 1.6 to 6.2 range, the 45% threshold and the average. Read as text from the PDF. |
| [Anthropic](https://www.anthropic.com/engineering/multi-agent-research-system) | Yes | Lead only. Anthropic, 13 Jun 2025: Claude Opus 4 leading Sonnet 4 subagents "outperformed single-agent Claude Opus 4 by 90.2% on our internal research eval"; parallel subagents and tool calls "cut research time by up to 90% for complex queries" against its own early sequential agents. See Review notes on both. |
| [CooperBench](https://arxiv.org/abs/2601.13295) | Yes | v2, Jan 2026, 652 tasks: GPT-5 and Claude Sonnet 4.5 pairs "achieve only 25%", "around 50% lower" than one agent; 42% of 50 hand-reviewed failures put down to wrong expectations about the partner; messaging cut merge conflicts for four of five models, with no significant change in success. See Review notes on the detailed counts. Read as text from the PDF. |
| [Audit and tests, Nov 2026](https://arxiv.org/abs/2611.17610) | Yes | v2, 22 Nov 2026, one author: 53 of 123 wins over a single attempt vanish against repeated sampling; debate 0.567 against 0.581 for voting (gap -0.015, 95% interval -0.065 to +0.035); split evidence 0.182 at 23,604 tokens against 0.925 at 777; unanimous and wrong on 16.4% against 2.4%. See Review notes on noise and on how the split test is built. Read as text from the PDF. |
| [MAST](https://arxiv.org/abs/2503.13657) | Yes | v3, Oct 2025, NeurIPS 2025 datasets track: 14 failure types; 15.7% step repetition, 13.2% reasoning-action mismatch, 12.4% unaware of when to stop, 2.8% lost history; "41% to 86.7% failure rate"; many verifiers "perform only superficial checks". See Review notes on the number of systems and on "failed less". Read as text from the PDF. |
| [paper, 2026](https://arxiv.org/pdf/2603.04474) | Yes | Lead only. v2, May 2026: five of six frameworks "reach 100% final infection"; planted in the orchestrator, 100%; planted in a worker, 9.7% (LangGraph) and 15.9% (CrewAI). See Review notes on which frameworks and how the claim was planted. Read as text from the PDF. |
| [Who&When, 2025](https://arxiv.org/abs/2505.00212) | Yes | Lead only. v3, Jun 2025, logs from 127 systems: "53.5% accuracy in identifying failure-responsible agents but only 14.2% in pinpointing failure steps". See Review notes: these come from different methods. Read as text from the PDF. |
| [docs](https://code.claude.com/docs/en/agent-teams.md) | Yes | Lead only. Living docs: "Agent teams are experimental and disabled by default"; "Start with 3-5 teammates for most workflows". Also says teams use "significantly more tokens than a single session", with no figure. |
| [docs](https://developers.openai.com/api/docs/guides/agents/orchestration) | Yes | Lead only. Living docs: handoffs, where "control moves to the specialist agent", and agents as tools, where "the manager keeps ownership of the reply". Also says "Start with one agent whenever you can". |
| [Microsoft](https://devblogs.microsoft.com/agent-framework/microsoft-agent-framework-version-1-0/) | Yes | Lead only. Microsoft, 3 Apr 2026: version 1.0 for .NET and Python, with stable support for "sequential, concurrent, handoff, group chat, and Magentic-One". A2A 1.0 support was "coming soon" at the time. |
| [Cognition, Apr 2026](https://cognition.com/blog/multi-agents-working) | Yes | Lead only. Cognition, 22 Apr 2026: "A manager Devin can break a larger task into pieces, spawn child Devins"; systems "work best today when writes stay single-threaded and the additional agents contribute intelligence rather than actions". The maker's own account, with no comparison against one agent. |
| [AAIF](https://aaif.io/blog/a2a-joins-aaif) | Yes | Lead only. AAIF, 17 Aug 2026: launched by Google in April 2025, version 1.0 in March 2026, now joining AAIF; "backed by over 150 organizations"; MCP covers agent-to-tool connections. See Review notes on earlier governance and on named users. |
| [Linux Foundation](https://www.linuxfoundation.org/press/a2a-protocol-surpasses-150-organizations-lands-in-major-cloud-platforms-and-sees-enterprise-production-use-in-first-year?hsLang=en) | Yes | Lead only. Linux Foundation, 9 Apr 2026: "more than 150 organizations supporting the standard" and "active production deployments across multiple industries". It names supporters but no organization running A2A in production. See Review notes: a later page does. |

## Review notes

Every source in the table was opened. The six arXiv papers were downloaded as PDFs and searched as text; the other pages were downloaded and read as text. They support the figures the report takes from them, with the differences below. "Lead only" marks a source used only for points the run didn't fact-check.

**Wording that doesn't match a source:**

- **"Token budgets at 1.6 to 6.2 times a single agent's":** these are turns, not tokens.
  - The paper does write "1.6–6.2× token budgets" in one sentence. But it defines this overhead as extra turns, and the figures match its turn counts: 7.2 for one agent, 11.4 to 44.3 for several.
  - It also says all systems were "matched for total reasoning-token budget". So the range doesn't back up Anthropic's 3–10 times.
- **"Tended to hurt once one agent already scored above about 45%":** the cutoff is softer than this sounds.
  - The paper calls the effect its most robust finding, but in places says "diminishing returns" and in others "negative returns".
  - The 45% is calculated from two terms in a statistical model. One isn't significant (p = 0.487). The other weakens to p = 0.084 and p = 0.105 under the paper's two stricter checks, and the paper calls it only suggestive.
  - There is an exception in the same study: on an office-work test where one agent scored 63%, one multi-agent design did 5.6% better.
- **"Largest study checked" (bottom line):** the run didn't establish this. The Nov 2026 audit covers 516 multi-agent setups across nine studies, one of which is this study. "Largest controlled experiment checked, by number of setups" is safer.
- **"Averaged about zero" (bottom line):** this is -0.3% over four multi-agent designs and six tests. The 95% interval runs from -58.7% to +77.2%, so it means large gains and losses cancel out, not that several agents make no difference.
- **"Best result in the 260-setup study" (patterns table):** true of the financial test only, and by a small margin.
  - There, agents working as peers gained 74.5% and a hybrid design 73.1%, against 80.8% for the orchestrator.
  - Over all six tests the orchestrator averaged 0.463, against 0.466 for one agent and 0.477 for the peer design. On command-line tasks it did 19.2% worse than one agent.
- **"Systems with a reviewer agent generally failed less":** the MAST paper says they "show fewer total failures", which counts the failures labelled in the logs, not failed tasks. The two systems it names, MetaGPT and ChatDev, still failed 60% and 67% of their tasks. Better support is an experiment in the same paper: adding a check against the overall goal raised ChatDev's success by 15.6%.
- **"The best automated method named the responsible agent 54% of the time, and the exact step 14%":** no single method did both.
  - Reading the whole log at once was best at naming the agent, and found the exact step in only 4–14% of cases.
  - Going through the log step by step was best at finding the step, and named the agent in 26–35% of cases.
- **"Anthropic, OpenAI and LangChain all advise" one agent first:** Anthropic and OpenAI do. LangChain's page says only that one agent "can often achieve similar results".
- **"Mostly about debate systems" (the audit):** debate between equal agents makes up half of its main comparisons (237 of 474). Orchestrator and role-based systems make up about a fifth (101).

**Context for figures that are right:**

- **"Roughly half the single-agent rate" (CooperBench):** the paper's own words, but slightly overstated. Its counts give 28% against 48% for GPT-5 and 26% against 47% for Claude Sonnet 4.5, so pairs succeeded 42% and 45% less often. MiniMax-M2 fell furthest, by 61%.
- **"Reduced merge conflicts for most models":** matches the paper's text, which names four of the five. A figure caption in the same paper says "all models".
- **"39–70% worse, in every design":** correct. PlanCraft is a set of Minecraft crafting tasks, so it is one narrow kind of planning.
- **53 of 123 wins that vanished:** the other 70 stayed ahead. The 123 come from the five studies that report both comparisons. By the author's estimate only 15 of the 53 were clear of statistical noise to begin with (11 to 25, depending on assumptions), so most of the 53 could have been chance from the start.
- **56.7% against 58.1% (debate and voting):** voting also used fewer tokens, 13,982 against 19,571 per question. A [May 2026 paper](https://arxiv.org/abs/2605.01566) that the run read but the report left out points slightly the other way: on the same benchmark with a larger model (Llama 3.1 70B), debate scored 70.0% against 68.7% for voting. Its margins of error are about 3 points, so neither paper shows a clear gap.
- **"Built to be hard" (the split-evidence test):** more exactly, each agent's share of the evidence was built to point to the same wrong answer, and only the pooled evidence gives the right one.
  - The 18% is below the 25% expected from guessing. Debate still beat voting among agents holding the same shares, which scored 8%, or 11% as estimated for the same number of tokens.
  - The 93% agent saw everything, so the gap measures the cost of dividing the evidence. The author says the results "do not transfer to natural tasks". The thirtieth is right: 777 tokens against 23,604.
- **LangChain's token counts:** the 15,000-token "one agent that loads extra instructions" is LangChain's "skills" pattern, which it lists among its multi-agent patterns. The example has no plain single agent, so it can't show what several agents cost next to one. For the simpler requests the page counts model calls, not tokens.
- **Time:** the two Anthropic statements don't conflict.
  - The 90% cut compares parallel agents with its own earlier agents that worked in sequence, not with a single agent. It is "up to", for complex questions, and part of it comes from running tools in parallel.
  - "Often take longer" compares several agents with one. The same article also says parallel subagents "can provide substantial speedups" when a task splits naturally.
- **The 90% score gain:** a relative gain on an unpublished internal test. The post gives no scores or number of questions, and doesn't say the two had equal token budgets. It says multi-agent systems used about 15 times the tokens of a chat, against 4 times for single agents, and that token use alone explained 80% of the variation in results on a separate browsing test.
- **41–87% failure (MAST):** the paper's text says seven systems, but its chart shows six, each on one test. The lowest, 41%, is AG2 on math problems and the highest, 87%, is AppWorld. The chart's caption gives the models as GPT-4o and Claude 3.7 Sonnet.
- **MAST's percentages:** these are shares of the failures found, not of tasks. Another AI model did the labelling, after being checked against human experts.
- **One planted claim in six frameworks:** the sixth, LangChain, averaged 89%. The orchestrator and worker comparison covers only LangGraph and CrewAI. Each setup had three or four agents, and the claim was planted as a fixed instruction in an agent's system prompt, which isn't the same as an agent making a mistake.
- **Claude Code:** the same docs describe subagents, which do a task and report back to the main agent, as the cheaper option. The experimental label applies to agent teams, where agents message each other.
- **A2A's governance:** it has been under the [Linux Foundation since June 2025](https://www.linuxfoundation.org/press/linux-foundation-launches-the-agent2agent-protocol-project-to-enable-secure-intelligent-communication-between-ai-agents). The Agentic AI Foundation is itself hosted there, so the August 2026 move was within the Linux Foundation.
- **A2A's users:** the April announcement claims production use but names no organization doing it, as the report says. It does say Google, Microsoft and AWS have built A2A into their platforms. The report leaves out that its other A2A source, the August post, does give names. It says Huawei has standardized on A2A between its Celia assistant and in-app agents on HarmonyOS, and that Tencent's WeChat is among the first major apps integrating with phone assistants over it. These are the backers' own claims. Both pages give the same count of supporters, over 150.
- **23 sources fetched:** two are listed under two addresses each, so there are 21 different ones.

**Rejected claims that match the page:**

- **67% fewer tokens:** LangChain's page does say subagents process "67% fewer tokens overall due to context isolation". Its own totals, 9K against 15K, give 40%.
- **30% lower success at every difficulty level:** CooperBench's abstract says nearly this. Its detailed counts, pooled over five models, show 46% fewer successes, and the gap is larger for tasks of middle difficulty than for very easy or very hard ones.

So the numbers hold against their sources, apart from the 1.6 to 6.2 range, which counts turns. The main things to correct are that range, how firm the 45% cutoff is, and the orchestrator's "best result", which comes from one test out of six.
