AI Benchmarks covers the standardized tests used to measure and compare AI models: what they test, the organizations that run them and publish rankings, and what a score can and can't tell you about a model.

## Key points

- In an ICML 2026 study of 60 widely used benchmarks, 29 were highly saturated and 14 very highly, and older ones more so. The 4 private benchmarks saturated about as fast as the 56 public ones. ([Dec 2026 report](AI-Benchmarks-Report-Dec-2026.md))
- Test questions leak into training data: some 2024 models scored up to 8 points lower on GSM1k, a fresh copy of GSM8k, and word-matching filters miss reworded duplicates of test questions. ([Dec 2026 report](AI-Benchmarks-Report-Dec-2026.md))
- The Leaderboard Illusion found that some labs privately tested many variants on Chatbot Arena before release, 27 for Meta's Llama 4. Some authors work at Cohere, and LMArena disputes the framing. ([Dec 2026 report](AI-Benchmarks-Report-Dec-2026.md))
- In METR's 2025 trial experienced developers took 19% longer with AI tools; METR marks it out of date, and its 2026 follow-up, a speedup of about 4% to 18% with intervals that include zero, is "only very weak evidence". ([Dec 2026 report](AI-Benchmarks-Report-Dec-2026.md))
- Artificial Analysis runs its own tests with fixed settings, and its Intelligence Index v5.0.2 weights nine evaluations across knowledge work, coding, science and general. It changes the index often, and AA says several components aren't comparable across their own versions, so treat scores from different index versions as separate measures. ([Dec 2026 report](AI-Benchmarks-Report-Dec-2026.md))

## Open questions

- How are the other main independent trackers (Epoch AI, LMArena, Scale SEAL, HELM, Vals, METR) funded, and how do their test methods differ from Artificial Analysis's?
- Do frontier labs' current decontamination pipelines (embedding- or LLM-based) actually catch semantic duplicates, and does the 'bigger models gain more from contamination' result hold for heavily overtrained frontier-scale models?
- How much of Artificial Analysis's revenue comes from the model labs it ranks (private benchmarking and launch support), and is that revenue disclosed or audited?
- Has LMArena changed its private-testing and data-sharing policies since the Leaderboard Illusion paper, and do the variant-selection effects still show up in current rankings?

## Reports

Newest first.

| Date | Report | Tool | Model | Status |
|---|---|---|---|---|
| 2026-12-17 | [AI Benchmarks Report Dec 2026](AI-Benchmarks-Report-Dec-2026.md) | Claude Code /deep-research | `claude-opus-5-5` | Unreviewed |
