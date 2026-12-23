The software wrapped around an AI model that turns it into a working agent: the loop that runs it, the tools it can call, its system instructions, how its context and memory are managed, and its permission and safety rules. This topic covers what a harness is, how much it changes results for the same model, the term harness engineering, and what harnesses mean for vendor lock-in and for comparing models.

## Key points

- "Harness" is used both for finished agent apps and for the kits used to build them. LangChain's docs call its Deep Agents and Anthropic's Claude Agent SDK "harnesses for building custom agents", and Cursor and Anthropic use the word for their own product scaffolding. This is vendor usage, not an agreed definition. ([Dec 2026 report](Agent-Harnesses-Report-Dec-2026.md))
- OpenAI uses "harness engineering" for a shift in the engineer's job from writing code to designing the environments, feedback loops and control systems around an agent. Anthropic places context engineering, curating the tokens in the model's context, as "the natural progression of prompt engineering". Both are one vendor's framing, and OpenAI's example figures are self-reported. ([Dec 2026 report](Agent-Harnesses-Report-Dec-2026.md))
- How much the harness changes results for the same model is contested. A May 2026 position paper relays gaps of about 7 to 15 points from other sources and measured 8.5 to 13.0 points itself, on 100 tasks with its own research harnesses. The one study that reran every setup, on three production harnesses, found no harness led consistently and that a harness swap changed about as many task outcomes as a rerun; where it could bound the difference, the bound was 2 to 5 points. ([Dec 2026 report](Agent-Harnesses-Report-Dec-2026.md))
- In that rerun study, real effects showed up only in specific pairings and flipped by model: one harness trailed by 8 to 9 points on one model and led by 14 on another, the lead measured on only 45 tasks. Reruns of an unchanged setup on SWE-bench Verified spread by up to 6 points, so a single-run gap smaller than that should not be read as a harness effect. ([Dec 2026 report](Agent-Harnesses-Report-Dec-2026.md))
- Builders report specific choices that matter, all self-reported: Manus calls KV-cache hit rate the most important metric for a production agent, and Cursor tunes instructions and tools per model and says dropping reasoning traces cut GPT-5-Codex performance by 30% on its internal benchmark. ([Dec 2026 report](Agent-Harnesses-Report-Dec-2026.md))
- Public leaderboards mix harnesses, so model rankings are confounded with harness choice. A December 2026 audit found no single-model top-20 entry on Terminal-Bench 2.0 or SWE-bench Verified with a two-models-by-two-harnesses set of submissions within 30 days and matching recorded harness versions. A proposed "Harness Card" would disclose the harness with each submission; nothing shows it has been adopted. ([Dec 2026 report](Agent-Harnesses-Report-Dec-2026.md))
- On whether better models make harnesses unnecessary, the checked evidence is one Anthropic engineer's post: each harness component encodes an assumption about what the model can't do, so components should be re-tested and dropped as models improve. In its example, moving from Opus 4.5 to Opus 4.6 removed one part of a three-agent harness and kept the rest. ([Dec 2026 report](Agent-Harnesses-Report-Dec-2026.md))
- Vendor coupling varies by kit: the Claude Agent SDK runs only Claude models, while Deep Agents accepts any provider, according to LangChain's own comparison. That a harness tuned for one model won't perform the same on another is an inference from per-model tuning and the rerun study, not something a source measured. ([Dec 2026 report](Agent-Harnesses-Report-Dec-2026.md))

## Open questions

- Which harnesses and building kits make up the 2026 state of practice, from the labs and from independent and open-source projects, and how do their loops, tools and memory differ? The Dec 2026 report asked this and none of its checked claims covers it.
- How do permission and safety rules differ between harnesses? Also asked and not covered.
- Why do single-run studies show 10 to 30 point harness gaps while the rerun-controlled study bounds them at 2 to 5? Research scaffolds against production harnesses, the benchmark, or noise?
- Which specific harness components drive the effects that are real? No study isolates them across models.
- As models improve, does the harness's share of performance shrink in measured terms, and what does switching a tuned harness to another vendor's model actually cost?

## Reports

Newest first.

| Date | Report | Tool | Model | Status |
|---|---|---|---|---|
| 2026-12-22 | [Agent Harnesses Report Dec 2026](Agent-Harnesses-Report-Dec-2026.md) | Claude Code /deep-research | `claude-fable-5-2` | Unreviewed |
