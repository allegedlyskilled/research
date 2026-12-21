Context engineering is the practice of choosing what goes into a model's context window: instructions, retrieved documents, tool results, memory and conversation history. This topic covers techniques for keeping long-running agents accurate as their context fills up.

## Key points

- Accuracy falls as input grows, even on simple retrieval and copying tasks, across many models (Chroma 2025, RULER, NoLiMa). It falls further when the answer sits mid-input or near similar-looking distractors, and one study found it falls even with perfect retrieval and the extra tokens masked out. ([Dec 2026 report](Context-Engineering-Report-Dec-2026.md))
- The advertised window overstates what a model can use: RULER puts GPT-4 at 64K of a claimed 128K, and NoLiMa puts GPT-4o at about 8K. Most of these measurements are of 2023–2025 models. ([Dec 2026 report](Context-Engineering-Report-Dec-2026.md))
- On SWE-bench Verified, hiding old tool output roughly halved cost against an unmanaged agent and solved about as many tasks as LLM summarization, at about the same cost; summaries also made some runs longer. ([Dec 2026 report](Context-Engineering-Report-Dec-2026.md))
- Compaction keeps peak context bounded, but in Anthropic's one demo run the summary kept 3 of 3 high-level facts and 0 of 3 exact figures. ([Dec 2026 report](Context-Engineering-Report-Dec-2026.md))
- Chroma does report that every model it ran on LongMemEval did better with a ~300-token relevant excerpt than with the ~113K-token history. The Dec 2026 run rejected only the conclusion that this proves retrieval beats loading everything, since the excerpts were hand-built from labels. The [RAG report](Retrieval-Augmented-Generation-Report-Dec-2026.md) cites the same test with that caveat. ([Dec 2026 report](Context-Engineering-Report-Dec-2026.md))
- The run checked no claim on sub-agents, memory across sessions or just-in-time retrieval. The leads it fetched have vendor and preprint evidence on all three, listed in the report's Review notes. ([Dec 2026 report](Context-Engineering-Report-Dec-2026.md))

## Open questions

- When does summarising old context cost more accuracy than it saves? Can compaction prompts or hybrid strategies keep exact figures and decision history, and should triggers adapt to the task instead of firing at fixed thresholds?
- How should an agent decide what to remember between sessions, and how should stale or conflicting memories be handled and evaluated?
- Do 2026 frontier models with 1M-token windows still show the same length, position and distractor effects at the sizes agents actually use, or has usable length caught up with advertised length?
- Does splitting work across sub-agents with separate contexts measurably beat a single compacted agent on accuracy or cost, and what is lost when results are handed back?

## Reports

Newest first.

| Date | Report | Tool | Model | Status |
|---|---|---|---|---|
| 2026-12-21 | [Context Engineering Report Dec 2026](Context-Engineering-Report-Dec-2026.md) | Claude Code /deep-research | `claude-opus-5-5` | Unreviewed |
