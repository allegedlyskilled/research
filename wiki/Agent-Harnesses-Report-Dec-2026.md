| Field | Value |
|---|---|
| **Topic** | [Agent Harnesses](Agent-Harnesses.md) |
| **Date** | 2026-12-22 |
| **Tool** | Claude Code /deep-research |
| **Model** | `claude-fable-5-2` |
| **Status** | Unreviewed |
| **Reviewed by** | None yet |

## Prompt

> Research AI harnesses, also called agent harnesses: the software wrapped around an AI model that turns it into a working agent, including the loop that runs it, the tools it can call, its system instructions, how its context and memory are managed, and its permission and safety rules. Explain in plain language the difference between a model and a harness, and why the same model can perform very differently in different harnesses. Document the state of practice as of 2026: the main harnesses for coding and for general work from the AI labs and from independent and open-source projects, the software kits for building custom harnesses, and how they differ in design. Document the evidence on how much the harness matters: benchmark results for the same model in different harnesses, and what builders publish about which design choices help. Cover the term harness engineering and how it relates to prompt engineering and context engineering. Cover the open questions: whether better models make elaborate harnesses unnecessary, whether harnesses lock customers into one vendor, and how harness differences distort comparisons between models.

## Summary

A harness is the software around a model (the loop, tools, instructions, context handling and permission rules) that turns it into a working agent, and the checked evidence shows it can change results for the same model. How much is contested: single-run and leaderboard studies report gaps of about 7 to 30 points, while the one study that reran every setup found 2 to 5 points, about the size of rerun noise, with larger effects only in specific model and harness pairings. Builders describe the work as moving from prompt engineering to context engineering to harness engineering, and Anthropic says scaffolding should shrink as models improve but does not say it disappears. Most builder evidence is self-reported by vendors and most benchmark evidence is from preprints, and public leaderboards mix harnesses, so model rankings are confounded with harness choice. The report does not cover the requested survey of the main 2026 harnesses and building kits, or how permission and safety rules differ between them.

## Report

### Agent harnesses

A model is the trained network that predicts text; a harness is the software around it (the loop, tools, system instructions, context and memory handling, permission rules) that turns it into a working agent. The verified evidence shows the harness can change results for the same model, but by how much is contested: single-run and leaderboard studies report gaps of roughly 7 to 30 percentage points, while the one study that reran every setup found typical differences of 2 to 5 points, about the size of rerun noise, with larger effects only in specific model-harness pairings whose direction flips by model. Builders (OpenAI, Anthropic, Manus, Cursor) describe the work as moving from prompt engineering to context engineering to "harness engineering", meaning designing the environment, feedback loops and controls around the agent, and they report that specific choices such as cache-friendly context, keeping reasoning traces and per-model tool tuning matter. On the open questions, Anthropic says smarter models need less prescriptive scaffolding and that harness parts should be re-tested and removed as models improve, but not that harnesses disappear; lock-in is real at the kit level (Claude Agent SDK runs only Claude models, Deep Agents runs any); and public leaderboards mix harnesses so model rankings are confounded with harness choice. The surviving claims do not cover the requested survey of the main 2026 harnesses and kits or permission and safety design, so that part of the question is unanswered here.

The run used 107 agent calls over 5 angles. It fetched 25 sources and extracted 120 claims from them. It verified 25 of those claims and all 25 were confirmed, none killed. They were merged into the 9 findings below. Each finding gives the run's confidence and the vote of its three verifiers.

#### Findings

##### 1. "Harness" covers both finished apps and building kits

"Harness" is used for both finished agent apps and the software kits used to build them. LangChain's docs describe both its Deep Agents and Anthropic's Claude Agent SDK as "harnesses for building custom agents", and Cursor and Anthropic use the word for their own product scaffolding.

- **Confidence:** medium
- **Vote:** 3-0
- **Sources:** [LangChain docs](https://docs.langchain.com/oss/python/deepagents/comparison), [Cursor](https://cursor.com/blog/codex-model-harness), [Anthropic, harness design](https://anthropic.com/engineering/harness-design-long-running-apps)
- **Evidence:** Claim 3 (3-0). The LangChain page, drafted 16 April 2026, opens: "Both are harnesses for building custom agents, but they make different tradeoffs around execution environments, deployment, and vendor coupling." This shows how vendors use the term, not an industry-agreed definition. The cited /index.html URL returns 404; the extensionless or .md URL works.

##### 2. What OpenAI means by "harness engineering"

OpenAI uses "harness engineering" to mean a shift in the engineer's job from writing code to building the environment around the agent: designing environments, feedback loops and control systems. Its example is an internal product built over about five months (first commit late August 2025) that reached roughly a million lines of code and about 1,500 merged pull requests with three engineers at first, no human-written code, and an average of 3.5 PRs per engineer per day.

- **Confidence:** medium
- **Vote:** 3-0
- **Sources:** [OpenAI](https://openai.com/index/harness-engineering/)
- **Evidence:** Claims 0, 1, 2 (all 3-0), from the OpenAI post by Ryan Lopopolo dated 11 February 2026. Quotes: "humans never directly contributed any code"; "The primary job of our engineering team became enabling the agents to do useful work"; "Our most difficult challenges now center on designing environments, feedback loops, and control systems." All figures are self-reported by the vendor of Codex with no independent audit. The product is an unnamed internal beta with internal daily users and external alpha testers, not a public launch. Line count includes tooling, docs and infrastructure. The team later grew to seven and throughput rose.

##### 3. Context engineering sits between prompt engineering and harness engineering

Context engineering sits between prompt engineering and harness engineering. Anthropic defines prompt engineering as writing and organizing instructions, and context engineering as curating and maintaining the best set of tokens in the model's context, calling it "the natural progression of prompt engineering". Its reasoning is that recall degrades as context grows, so context is a finite resource with diminishing marginal returns (an "attention budget"). Claude Code applies this with a hybrid design: CLAUDE.md files loaded up front, and glob and grep for fetching files just in time.

- **Confidence:** high
- **Vote:** 3-0
- **Sources:** [Anthropic, context engineering](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents)
- **Evidence:** Claims 15, 16, 17 (all 3-0), from Anthropic's engineering post of 29 September 2025. Quotes: "we view context engineering as the natural progression of prompt engineering"; "Context, therefore, must be treated as a finite resource with diminishing marginal returns"; "CLAUDE.md files are naively dropped into context up front, while primitives like glob and grep allow it to navigate its environment and retrieve files just-in-time." This is one vendor's framing. Qualifier: CLAUDE.md files in subdirectories load on demand, so "up front" is exact only for the working directory and its ancestors. The recall-degradation point is drawn from needle-in-a-haystack studies, not new Anthropic data.

##### 4. Design choices builders say change cost and results

Builders report specific harness and context choices that change cost and results. Manus says KV-cache hit rate is the single most important metric for a production agent because it drives latency and cost (cached Claude Sonnet input was 0.30 USD per million tokens against 3 USD uncached in July 2025), and that it rebuilt its agent framework four times while betting on context engineering over training its own model. Cursor tunes instructions and tools per model inside one shared harness, and reports that dropping reasoning traces from history cut GPT-5-Codex performance by 30% on its internal benchmark.

- **Confidence:** medium
- **Vote:** 3-0
- **Sources:** [Manus](https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus), [Cursor](https://cursor.com/blog/codex-model-harness)
- **Evidence:** Claims 19, 20, 21, 22 (all 3-0). Manus post by Yichao "Peak" Ji, 18 July 2025: "the KV-cache hit rate is the single most important metric for a production-stage AI agent"; "we've rebuilt our agent framework four times." Cursor post, 4 December 2025: "Every model in Cursor's agent harness has specific instructions and tools"; "removing reasoning traces from GPT-5-Codex caused a 30% performance drop." All are first-party, self-reported. Cursor Bench is internal and unpublished, with no task count or confidence interval, and the post does not say whether 30% is relative or absolute. The 3% figure Cursor quotes from OpenAI is for a different model (GPT-5) and benchmark (SWE-bench), so 30 versus 3 is not a controlled comparison. Manus prices are July 2025 list prices and omit the 1.25x cache-write cost.

##### 5. Studies reporting large gaps for the same model

Several studies report large score gaps for the same model in different harnesses, in the range of about 7 to 30 percentage points. Examples: an automatically evolved harness raised Terminal-Bench 2 pass@1 from 69.7% to 77.0% with the model fixed; a 3x3 grid on SWE-bench Verified moved GLM-5.1 by 13.0 points and GPT-5.4 and Kimi K2.6 by 8.5 points each; Epoch AI reported up to 11 points (GPT-5) and 15 points (Kimi K2 Thinking) from switching scaffold on SWE-bench Verified; a third-party leaderboard listed Claude Opus 4.5 at 45.9% under Scale's SEAL scaffold and 55.4% under Claude Code on SWE-bench Pro; other studies report spreads of 23.8 and 27.4 points.

- **Confidence:** medium
- **Vote:** 3-0 on five claims, 2-1 on one
- **Sources:** [Zhang et al.](https://arxiv.org/abs/2605.23950), [Tan et al.](https://arxiv.org/pdf/2612.00693), [Liu and Han](https://arxiv.org/pdf/2610.04433)
- **Evidence:** Claims 5, 6, 7, 8, 11 (3-0) and 14 (2-1). Most numbers are relayed by a position-paper preprint (Zhang et al., May 2026), not measured by it. The 69.7 to 77.0 result belongs to Lin et al., Agentic Harness Engineering (arXiv 2604.25850) and compares a seed harness with an evolved one, not two shipping products. The 13.0 and 8.5 figures are the paper's own experiment but on a 100-task subset, two runs per cell, no confidence intervals, using the authors' research harnesses (minimal versus full). The 55.4% Claude Code figure could not be re-confirmed: the source page may now tie it to Opus 4.6, so "from the harness alone" should be dropped. The 27.4-point spread is partly an integration artifact (one harness scored 19.1% with a minimal adapter and 73.4% with the full one), and the 52.1 versus 57.8 example is inside rerun noise.

##### 6. The rerun-controlled study found much smaller effects

The one study that reran every setup found much smaller typical effects. Across seven models and three production harnesses (Claude Code, mini-SWE-agent, OpenCode) on SWE-bench Verified, no harness led consistently, bounded differences were 2 to 5 points, and swapping the harness changed about as many task outcomes as rerunning the same harness. Real effects appeared only in specific pairings and flipped direction by model: OpenCode trailed by 8 to 9 points on Qwen3.8-27B and led mini-SWE-agent by 14 points on DeepSeek-V4.1-Flash. Cost gaps between harnesses ranged from under 10% to 3 to 4 times.

- **Confidence:** medium
- **Vote:** 3-0
- **Sources:** [Liu and Han](https://arxiv.org/pdf/2610.04433)
- **Evidence:** Claims 12, 13 (3-0) and the qualifying half of 14. Liu and Han, "What Does a Harness Buy? Tokens, Mostly", v3 dated 21 December 2026, marked accepted at ICLR 2027. Quote: "Which harness is better therefore has no answer apart from the model, and a harness difference should be reported next to a rerun." The paper notes ten reruns of one unchanged SWE-bench Verified setup spread by up to 6 points, and cites another benchmark where five harnesses span 4.9 points with the model fixed while twelve models span 16.8 with the harness fixed. Limits: single study, three general-purpose harnesses, mostly lower-cost models. The 8 to 9 point deficit is on 447 tasks and traced to a specific bug-like behaviour (OpenCode not continuing responses cut off at the output cap); the 14-point lead is on only 45 tasks with a wide interval, and on the larger set the same pairing is under 2 points apart. The paper changed materially between versions.

##### 7. Harness differences distort model comparisons on leaderboards

Harness differences distort model comparisons on public leaderboards, and the public records are too thin to untangle the two. An audit of Terminal-Bench 2.0 and SWE-bench Verified found that no top-20 entry has a two-models-by-two-harnesses square of submissions within 30 days with matching recorded harness versions. On the Holistic Agent Leaderboard, 66 of 304 qualifying model pairs reversed order across scaffolds. One proposal is a "Harness Card" disclosed with every benchmark submission; its authors ask for disclosure, not a single uniform harness.

- **Confidence:** medium
- **Vote:** 3-0
- **Sources:** [Tan et al.](https://arxiv.org/pdf/2612.00693), [Zhang et al.](https://arxiv.org/abs/2605.23950), [Liu and Han](https://arxiv.org/pdf/2610.04433)
- **Evidence:** Claims 9, 10, 11 (all 3-0) and the leaderboard point in 14. Tan et al. (1 December 2026): 9 of 17 single-model top-20 entries on Terminal-Bench 2.0 and 8 of 13 on SWE-bench Verified sit in a complete square; 6 of 17 and 3 of 13 have one within 30 days; 0 and 0 also have consistent harness versions. These are frozen snapshots (August and October 2026), the SWE-bench count has a sensitivity range of 4 to 8, and the 30-day-plus-version screen is the authors' own. The 66 of 304 figure counts only pairs with a gap of at least five points on two or more shared scaffolds, about 22% of those. Zhang et al.: "Every agent benchmark submission should include a Harness Card"; they also describe a locked-harness protocol as a complementary mode. Both are preprints, and there is no evidence the Harness Card has been adopted.

##### 8. Better models shrink scaffolding but do not remove it

On whether better models make elaborate harnesses unnecessary, the verified evidence says scaffolding shrinks but does not vanish. Anthropic says smarter models need less prescriptive engineering, and that every harness component encodes an assumption about what the model cannot do, so components should be stress-tested and dropped as models improve. In its own example, a three-agent harness (planner, generator, evaluator) on Opus 4.5 cost about $200 and 6 hours against $9 and 20 minutes for a solo run, with output the author judged clearly better; on Opus 4.6 the sprint decomposition was removed and a simplified run cost $124.70 over 3 hours 50 minutes, with planner and evaluator kept.

- **Confidence:** medium
- **Vote:** 3-0
- **Sources:** [Anthropic, context engineering](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents), [Anthropic, harness design](https://anthropic.com/engineering/harness-design-long-running-apps)
- **Evidence:** Claims 18, 23, 24 (all 3-0). Quotes: "smarter models require less prescriptive engineering, allowing agents to operate with more autonomy", followed directly by "even as capabilities scale, treating context as a precious, finite resource will remain central"; "every component in a harness encodes an assumption about what the model can't do on its own"; "The harness was over 20x more expensive, but the difference in output quality was immediately apparent." The cost comparison is one prompt, one run per condition, judged by hand by the author with no rubric or blind review, and the two harness runs built different apps, so the $200 and $124.70 figures are not directly comparable. The principle comes from one engineer's blog post (24 March 2026), not formal company policy.

##### 9. Vendor lock-in exists at the harness level and varies by product

Vendor lock-in exists at the harness level and varies by product. The Claude Agent SDK runs only Claude models (via Anthropic, Bedrock, Vertex or Azure), while LangChain's Deep Agents accepts any provider. Per-model tuning, as Cursor does, and the finding that harness effects do not transfer between models both imply that a harness tuned for one model will not perform the same with another.

- **Confidence:** medium
- **Vote:** 3-0
- **Sources:** [LangChain docs](https://docs.langchain.com/oss/python/deepagents/comparison), [Cursor](https://cursor.com/blog/codex-model-harness), [Liu and Han](https://arxiv.org/pdf/2610.04433)
- **Evidence:** Claims 4, 21, 13 (all 3-0). LangChain table: Deep Agents "Any (Anthropic, OpenAI, Google, 100+ others)"; Claude Agent SDK "Claude (Anthropic, Bedrock, Vertex, Azure)". Anthropic's own SDK docs confirm only Claude routes. "Lock-in" is this report's gloss; the page says "vendor coupling" and "flexibility in your choice of model and infrastructure". The source is LangChain comparing its own product, so the framing is self-interested though the facts checked out. Unofficial gateway workarounds were not checked. The link from per-model tuning to switching cost is an inference, not something any source measured.

#### Caveats

**Coverage gap:** none of the 25 surviving claims covers the requested survey of the main 2026 harnesses for coding and general work, the range of building kits beyond Deep Agents and the Claude Agent SDK, or how permission and safety rules differ between harnesses. The plain-language model-versus-harness explanation in the summary is framing taken from the question, not a separately verified claim. A report built on this synthesis needs more research for those sections.

**Source quality:** the builder evidence (OpenAI, Anthropic, Manus, Cursor) is first-party and self-reported by vendors describing their own products, with no independent audit; several numbers come from single runs or unpublished internal benchmarks. Most of the benchmark evidence is from arXiv preprints, two of which are position papers arguing for the conclusion; only Liu and Han is marked as accepted at a conference (ICLR 2027). Several widely quoted gaps are second-hand: the 69.7 to 77.0 Terminal-Bench figure belongs to Lin et al. (arXiv 2604.25850), the 15-point figure to Epoch AI, and the Opus 4.5 45.9 versus 55.4 pair to a third-party leaderboard page that could not be re-fetched and may have changed. The cited studies behind the 23.8 and 27.4 point spreads were not opened.

**Conflict in the evidence:** large single-run gaps and the 2 to 5 point rerun-controlled result are not reconciled. They differ in harness type (research minimal-versus-full scaffolds against production harnesses), benchmark, models and number of runs, so both can be true. Rerun noise on SWE-bench Verified is itself several points, so any single-run gap under about 6 points should not be read as a harness effect.

**Time sensitivity:** checked on 22 December 2026. Model names, prices and leaderboard positions date quickly; Manus prices are from July 2025, Cursor's data from December 2025 on an older model, and the leaderboard audit uses snapshots from August and October 2026. The Liu and Han paper was revised the day before this check and changed between versions. The LangChain URL ending /index.html returns 404; use https://docs.langchain.com/oss/python/deepagents/comparison.

**Not done in this step:** no new fetching or searching; this is a merge of already-verified claims only.

#### Open questions

- Which harnesses and building kits make up the 2026 state of practice (lab products, independent and open-source projects), and how do their loops, tools, memory and permission models differ? No verified claim covers this.
- Why do single-run studies show 10 to 30 point harness gaps while the rerun-controlled study shows 2 to 5? Is the difference explained by research scaffolds versus production harnesses, by benchmark (Terminal-Bench versus SWE-bench Verified), or by noise?
- Which specific harness components drive the effects that are real? The evidence names a few (reasoning-trace retention, output-cap continuation, cache-friendly context, evaluator agents) but no study isolates them across models.
- As models improve, does the harness's share of performance shrink in measured terms, and what does switching a tuned harness to another vendor's model actually cost? Both rest on vendor statements and inference so far.

## Sources

| Source | Checked | Notes |
|---|---|---|
| [LangChain docs](https://docs.langchain.com/oss/python/deepagents/comparison) | Yes | LangChain's page comparing Deep Agents with the Claude Agent SDK, "drafted ... on April 16th, 2026": "Both are harnesses for building custom agents", with tradeoffs "around execution environments, deployment, and vendor coupling". Model support row: Deep Agents "Any (Anthropic, OpenAI, Google, 100+ others)", Claude Agent SDK "Claude (Anthropic, Bedrock, Vertex, Azure)". Also "flexibility in your choice of model and infrastructure". A vendor comparing its own product. |
| [Cursor](https://cursor.com/blog/codex-model-harness) | Yes | Cursor, 4 Dec 2025, "Improving Cursor's agent for OpenAI Codex models": "Every model in Cursor's agent harness has specific instructions and tools made available"; "In our Cursor Bench experiments, removing reasoning traces from GPT-5-Codex caused a 30% performance drop". Cursor Bench is "our internal suite of evals"; the post doesn't say whether 30% is relative or absolute. OpenAI's 3% is for GPT-5 on SWE-bench. |
| [Anthropic, harness design](https://anthropic.com/engineering/harness-design-long-running-apps) | Yes | Anthropic, Prithvi Rajasekaran, 24 Mar 2026, "Harness design for long-running application development": "every component in a harness encodes an assumption about what the model can't do on its own"; solo run 20 minutes and $9, full harness 6 hours and $200 on Opus 4.5; "over 20x more expensive"; on Opus 4.6 the sprint construct was removed, planner and evaluator kept, 3 hr 50 min and $124.70. The two harness runs built different apps. See Review notes on how quality was judged. |
| [OpenAI](https://openai.com/index/harness-engineering/) | Yes | OpenAI, Ryan Lopopolo, 11 Feb 2026, "Harness engineering: leveraging Codex in an agent-first world": "humans never directly contributed any code"; first commit late August 2025, about five months, on the order of a million lines, roughly 1,500 merged pull requests, three engineers at first and later seven, 3.5 PRs per engineer per day; an internal beta with internal daily users and external alpha testers; the line count includes tests, CI, docs and internal tooling. "Our most difficult challenges now center on designing environments, feedback loops, and control systems." |
| [Anthropic, context engineering](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents) | Yes | Anthropic, 29 Sep 2025, "Effective context engineering for AI agents": "we view context engineering as the natural progression of prompt engineering"; context "must be treated as a finite resource with diminishing marginal returns"; an "attention budget"; CLAUDE.md files "naively dropped into context up front" with glob and grep for just-in-time retrieval; "smarter models require less prescriptive engineering", followed by the point that context stays a finite resource. The recall point cites needle-in-a-haystack studies. |
| [Manus](https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus) | Yes | Manus, Yichao "Peak" Ji, 18 Jul 2025: "the KV-cache hit rate is the single most important metric for a production-stage AI agent"; with Claude Sonnet "cached input tokens cost 0.30 USD/MTok, while uncached ones cost 3 USD/MTok"; "we've rebuilt our agent framework four times"; "Manus would bet on context engineering". No mention of cache-write cost. |
| [Zhang et al.](https://arxiv.org/abs/2605.23950) | Yes | "Stop Comparing LLM Agents Without Disclosing the Harness", v1, 7 May 2026, marked "Preprint"; "This position paper argues". Read as text from the PDF. Relays 69.7% to 77.0% on Terminal-Bench 2 (GPT-5.4 with an evolved harness), Epoch AI's 11 points for GPT-5 and 15 for Kimi K2 Thinking, and Opus 4.5 at 45.9% under SEAL against 55.4% under Claude Code, which it takes from the Morph leaderboard. Its own 3x3 grid on a "difficulty-stratified 100-task subset of SWE-bench Verified", two runs per cell: GLM-5.1 moves 13.0 points, GPT-5.4 and Kimi K2.6 8.5 each. "Every agent benchmark submission should include a Harness Card". See Review notes. |
| [Tan et al.](https://arxiv.org/pdf/2612.00693) | Yes | "Can Coding-Agent Leaderboards Tell Whether a Harness Advantage Is Model-Specific?", v1, 1 Dec 2026, marked "Preprint". Read as text from the PDF. Table 1: single-model top-20 entries in a square 9 of 17 (Terminal-Bench 2.0) and 8 of 13 (SWE-bench Verified, sensitivity 4 to 8); within 30 days 6 of 17 and 3 of 13; with consistent recorded harness versions 0 and 0. Boards frozen on 2026-08-26 and 2026-10-13. "66 of 304 qualifying within-benchmark model pairs reversed order across scaffolds" on the Holistic Agent Leaderboard, for pairs with a gap of five points on at least two shared scaffolds. See Review notes on its use in finding 5. |
| [Liu and Han](https://arxiv.org/pdf/2610.04433) | Yes | "What Does a Harness Buy? Tokens, Mostly", v3, 21 Dec 2026, headed "Accepted as a conference paper at ICLR 2027". Read as text from the PDF. Seven models in Claude Code, mini-SWE-agent and OpenCode; "No harness leads consistently across models"; "the bound is 2 to 5 points, and a harness swap changes about as many task outcomes as a rerun"; OpenCode trails by 7.9 and 9.2 points on Qwen3.8-27B over 447 tasks, tied to the output cap, and leads mini-SWE-agent by 14 points (90% interval 7 to 23) on DeepSeek-V4.1-Flash over 45 tasks, under 2 points on the larger set; cost "from under 10% to 3 to 4 times". Its introduction relays the 52.1 against 57.8, 23.8, 27.4 and 19.1 against 73.4 figures from other studies. See Review notes. |

## Review notes

Every source in the table was opened on 22 December 2026. The six web pages were read with the fetch tool. The three arXiv papers were downloaded as PDFs and searched as text; for Zhang et al. the abstract page was opened too. The sources support the figures and quotes the report takes from them, with the differences below. Only the nine sources the findings cite are listed; the run fetched 25, and the other 16 back no claim in this report.

**Wording that doesn't match a source:**

- **"Typical differences of 2 to 5 points" (summary) and "bounded differences were 2 to 5 points" (finding 6):** Liu and Han write that "where the data can bound the difference between two harnesses, the bound is 2 to 5 points". That is a limit on how large the difference could be, not a measured typical gap. On the 447-task set, eight of the twelve single-model differences are bounded within 5 points; the 45-task set is too small to give a bound.
- **"Across seven models ... on SWE-bench Verified" (finding 6):** all seven models ran on the 45 hardest tasks. Only four of them also ran on the 447-task set, where the bounds come from. One of the seven is Claude Opus 5.5, so "mostly lower-cost models" holds but not "only".
- **"Tan et al." as a source for finding 5:** none of the examples in finding 5 comes from this paper. It says only that "crossed studies report swings of 10–30 points from the harness alone". The examples are in Zhang et al. (69.7 to 77.0, the 3x3 grid, Epoch AI, 45.9 against 55.4) and in Liu and Han's introduction (23.8, 27.4).
- **"A locked-harness protocol as a complementary mode" (finding 7):** Zhang et al. call locked-harness protocols "one of two valid evaluation regimes", the other being a factorial design that varies the harness as a controlled factor. "Complementary" is the run's word.
- **"No top-20 entry" (finding 7):** Tan et al. count single-model entries only, 17 of the top 20 on Terminal-Bench 2.0 and 13 on SWE-bench Verified. Entries that list several models can't be placed in a square at all.
- **"Judged by hand by the author with no rubric" (finding 8):** inside the harness, an evaluator agent graded each sprint against set criteria with hard thresholds. The comparison between the solo run and the harness run was the author's own judgment from using the apps, which is the part the report means.

**Context for figures that are right:**

- **The 3x3 grid (finding 5):** the three harnesses are the authors' own configurations, H1 minimal, H2 improved and H3 full, not shipping products. The paper says "We do not claim that the 7.80× ratio is universal". This review didn't check the appendix for confidence intervals.
- **69.7% to 77.0%:** Zhang et al.'s table gives the model as GPT-5.4 (high) and the change as harness evolution, cited to the Agentic Harness Engineering paper, which wasn't opened.
- **Ten reruns spreading by up to 6 points:** Liu and Han cite this from another study (Bjarnason et al.), which found spreads of 2.2 to 6.0 points. It isn't their own measurement.
- **The 8 to 9 point deficit:** the paper's table gives 7.9 points behind Claude Code and 9.2 behind mini-SWE-agent.
- **66 of 304:** about 22% of qualifying pairs, as the report says.

**Not checked in this review:**

- The Epoch AI post, the Morph leaderboard page behind the 45.9 against 55.4 pair, and the studies behind the 23.8 and 27.4 spreads were not opened. Those figures are confirmed only as relayed by Zhang et al. and by Liu and Han.
- "The paper changed materially between versions" (finding 6): only v3 of Liu and Han was opened.
- "Anthropic's own SDK docs confirm only Claude routes" (finding 9): those docs are not a listed source and were not opened. The LangChain table says the same.
- "CLAUDE.md files in subdirectories load on demand" (finding 3) and the 1.25x cache-write cost (finding 4) are the run's qualifiers; neither is in the cited posts.
- Whether the Harness Card has been adopted anywhere.
- The count of agents, sources and claims in the report's second paragraph comes from the run's own statistics.

So the quotes and numbers hold against their sources. The main thing to read carefully is the 2 to 5 points, which is a bound from one study on four models, not a typical measured gap. The report also leaves out the survey of 2026 harnesses and building kits and the comparison of permission and safety rules that the prompt asked for.
