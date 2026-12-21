| Field | Value |
|---|---|
| **Topic** | [Context Engineering](Context-Engineering.md) |
| **Date** | 2026-12-21 |
| **Tool** | Claude Code /deep-research |
| **Model** | `claude-opus-5-5` |
| **Status** | Unreviewed |
| **Reviewed by** | None yet |

## Prompt

> Research context engineering: the practice of choosing what goes into an AI model's context window, including instructions, retrieved documents, tool results, memory and conversation history. Explain in plain language what a context window is, why a model's accuracy can drop as the window fills up, and how context engineering differs from prompt engineering. Document the techniques used as of 2026 to keep long-running agents accurate: summarizing or compacting old history, notes and memory kept outside the window, retrieving information only when it is needed, trimming tool results, and splitting work across sub-agents with separate contexts. Document the evidence for each: measured effects of context length on accuracy, what model providers and agent builders publish about their methods, and the trade-offs in cost and speed. Cover the open questions: whether larger context windows make these techniques unnecessary, how memory across sessions should work, and what gets lost when context is compressed.

## Summary

Benchmarks of 2023–2025 models (Chroma, RULER, NoLiMa, Liu et al.) agree that accuracy falls as input grows, even on simple tasks, and that the length a model uses well is often far below its advertised window: RULER puts GPT-4 at 64K of a claimed 128K, and NoLiMa puts GPT-4o at about 8K. For the fixes, the main measurement is one SWE-bench Verified study where hiding old tool output halved cost against an unmanaged agent and solved about as many tasks as LLM summarization, which cost about the same; Anthropic's compaction figures come from a single demo run. The run checked no claim on sub-agents, memory across sessions or fetching information only when needed; the leads it fetched but didn't check do cover these, mostly with vendor posts and 2026 preprints. Its 0–3 rejection of Chroma's LongMemEval result was over the conclusion drawn from it: Chroma does report that focused ~300-token prompts beat ~113K-token full prompts across all models. Treat the checked figures as dated: the only 2026 measurement among them is one four-model workshop paper.

## Report

### Context engineering

**Bottom line:** The evidence that accuracy falls as context grows is strong. It comes from peer-reviewed benchmarks across many models, and the real limit a model can use is often far below the advertised window. Evidence for the fixes is thinner. For trimming old tool results and for compaction there are measurements; one coding-agent study found trimming cost about half as much as summarizing while solving as many tasks. No claim about sub-agents, memory across sessions, or fetching information only when needed held up.

The run used 104 agents. It fetched 22 sources and pulled 108 claims from them. It checked 25 of those claims: 23 held up and 2 were rejected.

#### What it is
- **The context window** is everything a model sees in one request, counted in tokens: instructions, retrieved documents, tool results, memory and earlier conversation. This definition is background knowledge; the run didn't check it.
- **Context engineering** is deciding what goes into that window. Anthropic calls the aim "the smallest set of high-signal tokens" most likely to produce the result you want ([cookbook, Mar 2026](https://platform.claude.com/cookbook/tool-use-context-engineering-context-engineering-tools)).
- **Prompt engineering** is wording the instructions. That distinction rests only on Anthropic's framing.
- **"Context rot"** is Chroma's name for the drop in recall as the window fills. Anthropic borrowed it.

#### Why accuracy drops as the window fills
- **Longer input means lower accuracy, even on simple tasks:**
  - **Chroma (July 2025)** tested 18 models and found performance "consistently degrades with increasing input length", even for finding one fact or copying repeated words ([Context Rot](https://trychroma.com/research/context-rot)).
  - **RULER (NVIDIA, 2024)** found that only about half of 17 models stayed acceptable at 32K tokens ([paper](https://arxiv.org/html/2404.06654v3)).
  - **NoLiMa (ICML 2025)** asks questions that share almost no words with the answer text. 11 of 13 models claiming 128K+ fell below half their short-input score by 32K, and GPT-4o went from 99.3% to 69.7% ([paper](https://arxiv.org/html/2502.05167v3)).
- **The advertised window overstates what a model can use:**
  - RULER found GPT-4 claims 128K but holds up only to 64K, and Yi-34B claims 200K but holds up only to 32K.
  - NoLiMa puts GPT-4o's usable length at about 8K.
  - A January 2026 preprint found Gemini 2.5 Flash and DeepSeek v3.2 held up, while Claude 4.5 Haiku and GPT-5-mini dropped sharply past about 100K tokens. It isn't peer-reviewed, tested only small models, and used GPT-5-mini to grade its own answers ([paper](https://arxiv.org/pdf/2601.02023)).
- **Position matters ("lost in the middle"):**
  - Accuracy is often best when the fact sits at the start or end of the input.
  - With the answer in the middle of 20–30 documents, GPT-3.5 scored 50–54%, below its 56% with no documents at all ([Liu et al.](https://aclanthology.org/2024.tacl-1.9/)).
  - Some 2025 studies find a weaker effect in newer models.
- **Causes:**
  - Even a single similar-looking distractor lowers accuracy, and four make it worse. GPT models tended to make things up, while Claude models tended to decline to answer.
  - One study found accuracy fell by 13.9–85% even when the model retrieved every relevant fact. It still fell when the extra tokens were blank space or masked out entirely. The masking test used two small open models only. ([Du et al.](https://www.arxiv.org/pdf/2510.05381))
  - NoLiMa's authors suspect attention struggles when the question and the answer share no words, but that is their hypothesis.

#### Techniques and their evidence
- **Compaction (summarizing old history):**
  - Google's ADK summarizes older events when a threshold is reached ([Google](https://developers.googleblog.com/architecting-efficient-context-aware-multi-agent-framework-for-production/)).
  - In Anthropic's cookbook, an unmanaged agent peaked at 335K tokens and was cut off after 3 turns on a simulated 200K window. With compaction it peaked at 169K. That's one demo run, not a benchmark.
- **Trimming old tool results:**
  - On SWE-bench Verified, hiding old tool output cut cost by 51–57% in 4 of 5 setups and matched the solve rate of LLM summarization ([Lindenbauer et al.](https://arxiv.org/abs/2508.21433)).
  - The exceptions: one model with short runs saved only 10%, and Gemini Flash solved fewer tasks than with no trimming (40.4% to 36.4%).
  - Combining trimming with summaries saved a further 7–11%.
- **Summaries can make runs longer.** In the same study, summaries kept agents going for more turns. Gemini Flash averaged 52 turns with summaries against 44 with trimming. That held for 2 of 3 model families, and why it happens is the authors' guess.
- **Large data kept outside the prompt:**
  - ADK keeps big files in an artifact store, shows the agent only a name and a summary, and loads the full file on request.
  - This describes a design. No measured effect on accuracy or cost was found.
- **Repeating the evidence before answering:**
  - Having the model first restate the relevant facts helped: Mistral-7B went from 35.5 to 66.7 on one task, and GPT-4o from 68.4 to 72.4 on another.
  - The gains vary widely, and the step costs an extra prompt.

#### Open questions
- **Bigger windows don't remove the need.**
  - Google's ADK team says cost and time-to-first-token rise with context size, and stale tool output still adds noise. That's a vendor's view.
  - The benchmarks back it up: usable length falls short of the advertised window, and models with longer windows weren't better at using them.
- **Compression loses detail.**
  - In Anthropic's demo, a summary kept 3 of 3 high-level facts and 0 of 3 exact figures.
  - Anthropic also says the order of earlier actions and their exact wording "won't be preserved". It adds that this depends on the compaction prompt.
- **No checked evidence on** memory across sessions, sub-agents with separate contexts, or retrieving only what's needed.

#### What the run didn't cover
- **Rejected:**
  - Chroma's claim that every model scored "much higher" with a 300-token relevant excerpt than with the full 113K history (rejected 0–3). The wiki's [Retrieval-Augmented Generation report](Retrieval-Augmented-Generation-Report-Dec-2026.md) cites this same Chroma test for its long-context section.
  - An ADK claim about searchable memory and limiting what a called agent sees (rejected 1–2).
- **Dated models:** most measurements are of 2023–2025 models. The only 2026 data is the one preprint above.
- **Unchecked leads.** These were fetched, but none of their claims were checked:
  - **Anthropic:** [context management](https://www.anthropic.com/news/context-management), [effective context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) and its [multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system).
  - **Agent builders:** [Manus's lessons](https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus) and [LangChain on multi-agent systems](https://blog.langchain.com/how-and-when-to-build-multi-agent-systems).
  - **Papers:** arXiv [2510.00615](https://arxiv.org/abs/2510.00615), [2609.05441](https://arxiv.org/pdf/2609.05441), [2601.07978](https://arxiv.org/pdf/2601.07978), [2606.06448](https://arxiv.org/pdf/2606.06448), [2407.16833](https://arxiv.org/abs/2407.16833), [2610.31778](https://arxiv.org/pdf/2610.31778) and [2608.06503](https://arxiv.org/pdf/2608.06503).

## Sources

| Source | Checked | Notes |
|---|---|---|
| [cookbook, Mar 2026](https://platform.claude.com/cookbook/tool-use-context-engineering-context-engineering-tools) | Yes | Published 20 Mar 2026: "the smallest set of high-signal tokens that maximize the likelihood of your desired outcome"; links "context rot" to Chroma's report; unmanaged baseline peak 335,279 tokens, and on a simulated 200K window (clipped from the same trajectory) 3 turns before the next request was rejected; compaction triggered at 180K peaked at 169,164; probe "high-level 3/3 preserved, obscure 0/3 preserved"; "exact wording from earlier turns won't be preserved", and what the summary keeps "depends on your compaction prompt". See Review notes on prompt versus context engineering. |
| [Context Rot](https://trychroma.com/research/context-rot) | Yes | Chroma, 14 Jul 2025: 18 models from Anthropic, OpenAI, Google and Alibaba, though "Not all 18 models" ran every experiment; "model performance consistently degrades with increasing input length", including needle retrieval and repeated-word copying; "Even a single distractor reduces performance" and four make it worse; GPT models hallucinate most, Claude Sonnet 4 and Opus 4 tend to abstain; LongMemEval, 306 prompts, "Across all models, we see significantly higher performance on focused prompts" (~300 tokens) than full prompts (~113k). See Review notes on the rejected claim. |
| [paper](https://arxiv.org/html/2404.06654v3) | Yes | RULER, NVIDIA, COLM 2024, v3 6 Aug 2024: 17 long-context models on 13 tasks; abstract says "only half of them can maintain satisfactory performance at the length of 32K"; Table 3 effective length (above Llama2-7B's 85.6% at 4K): GPT-4 claimed 128K, effective 64K; Yi-34B claimed 200K, effective 32K. See Review notes on "about half". Read as text from the PDF of the same version. |
| [paper](https://arxiv.org/html/2502.05167v3) | Yes | NoLiMa, ICML 2025 (Proceedings of the 42nd ICML), v3 9 Jul 2025: 13 models claiming at least 128K; "At 32K, for instance, 11 models drop below 50% of their strong short-length baselines"; GPT-4o "99.3% to 69.7%"; Table 3 gives GPT-4o an effective length of 8K; the attention explanation is what "Our analysis suggests". Read as text from the PDF of the same version. |
| [paper](https://arxiv.org/pdf/2601.02023) | Yes | "Not All Needles Are Found", University of Michigan, v1 5 Jan 2026, v2 14 Jul 2026, "Accepted at the FAGEN Workshop @ ICML 2026": Gemini-2.5-flash and Deepseek-v3.2-chat stay near-perfect up to their limits; ChatGPT-5-mini has a "performance cliff" beyond 100k tokens; "Nominal context window size is a poor proxy"; answers graded by GPT-5-mini. See Review notes on peer review, model size and Claude 4.5 Haiku. Read as text from the PDF. |
| [Liu et al.](https://aclanthology.org/2024.tacl-1.9/) | Yes | "Lost in the Middle", TACL 2024: performance is highest when relevant information is at the beginning or end; GPT-3.5-Turbo closed-book 56.1%; with the answer in the middle, 53.8% at 20 documents and 50.5% (16K variant) at 30; extended-context models "not necessarily better" at using their input. Read as text from the TACL PDF. |
| [Du et al.](https://www.arxiv.org/pdf/2510.05381) | Yes | "Context Length Alone Hurts LLM Performance Despite Perfect Retrieval", UIUC and Amazon, v1 6 Oct 2025: 5 models on math, QA and code; drop of "13.9%–85%" with perfect retrieval, within claimed lengths; persists with whitespace and with all distraction tokens masked (Table 3, Llama-3 and Mistral only); recite-then-solve took Mistral from 35.5 to 66.7 at ~26K (Table 4) and GPT-4o on RULER QA2 at 32K from 68.4 to 72.4 (Table 5). Read as text from the PDF. |
| [Google](https://developers.googleblog.com/architecting-efficient-context-aware-multi-agent-framework-for-production/) | Yes | Google Developers Blog, Hangfei Lin (ADK tech lead), 4 Dec 2025: "Model cost and time-to-first-token grow quickly with context size"; "A large context window will help context-related problems but won't address all"; stale tool outputs distract the model; compaction summarizes older events with an LLM over a sliding window when a threshold is reached; "Large data lives in the artifact store, not the prompt", agents see a name and summary and load the full artifact with LoadArtifactsTool. No measurements. See Review notes on the rejected ADK claim. |
| [Lindenbauer et al.](https://arxiv.org/abs/2508.21433) | Yes | "The Complexity Trap", JetBrains Research and TU Munich, NeurIPS 2025 DL4C workshop, v3 27 Oct 2025: SWE-agent on SWE-bench Verified, five configurations; masking cut cost by 50.9–57.1% in four and 9.8% for Qwen3-32B (thinking); Gemini 2.5 Flash (thinking) solve rate fell from 40.4% to 36.4%; Gemini 2.5 Flash averaged 52 turns with summaries, 44 with masking and 50 raw; hybrid "reduces costs by 7% and 11%" against masking and summary. See Review notes on the bottom line and the hybrid. Read as text from the PDF. |
| [context management](https://www.anthropic.com/news/context-management) | Yes | Redirects to claude.com/blog/context-management. 29 Sep 2025: context editing clears stale tool calls and results near the token limit; the memory tool stores files outside the window that persist across conversations; internal agentic-search eval up 39% with both and 29% with editing alone; 84% fewer tokens in a 100-turn web search eval. Vendor's own eval. Lead only. |
| [effective context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) | Yes | Anthropic, 29 Sep 2025: context engineering as "the natural progression of prompt engineering"; "just in time" loading of file paths, queries and links through tools; compaction, structured note-taking and sub-agents that return summaries of "1,000-2,000 tokens"; no benchmark numbers. Lead only. |
| [multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system) | Yes | Anthropic, 13 Jun 2025: Opus 4 lead with Sonnet 4 sub-agents, each with its own context window, beat single-agent Opus 4 by 90.2% on an internal research eval; token use explains "80% of the variance"; about 15× the tokens of chat; less suited to most coding. Lead only. |
| [Manus's lessons](https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus) | Yes | Yichao "Peak" Ji, 18 Jul 2025: KV-cache hit rate as the key metric; masking tools at decode time instead of removing them; the file system as restorable external memory; rewriting a todo list to keep goals in recent context; keeping errors in context. Experience, no controlled measurements. Lead only. |
| [LangChain on multi-agent systems](https://blog.langchain.com/how-and-when-to-build-multi-agent-systems) | Yes | Redirects to langchain.com/blog. Harrison Chase, 16 Jun 2025: reconciles Cognition's "Don't Build Multi-Agents" with Anthropic's post; multi-agent fits read-heavy, parallel work better than writing; no measurements. Lead only. |
| [2510.00615](https://arxiv.org/abs/2510.00615) | Yes | ACON, Microsoft, v3 1 Jun 2026: optimizes compression guidelines from failure analysis; cuts peak tokens 26–54% while improving task success over compression baselines on AppWorld, OfficeBench and multi-objective QA. Lead only. Read as text from the PDF. |
| [2609.05441](https://arxiv.org/pdf/2609.05441) | Yes | MERIT, two independent researchers, preprint 26 Jul 2026: memory across episodes lifts dependent-task success from 0.00 to 0.55–1.00; embedding retrieval is unreliable on updated facts (0.30–0.95); update-on-write stores hold 0.70–1.00; full replay is never the most economical. Lead only. Read as text from the PDF. |
| [2601.07978](https://arxiv.org/pdf/2601.07978) | Yes | KTH, v5 3 Sep 2026: long-term memory backends for distributed multi-agent systems on LoCoMo; mem0, RAG and full context 77–81%, Graphiti and cognee 55–56%; RAG matches the top group at 8.4× lower total cost than mem0. Lead only. Read as text from the PDF. |
| [2606.06448](https://arxiv.org/pdf/2606.06448) | Yes | Stanford and others, v2 22 Sep 2026: a systems characterization of ten agent memory systems, with a taxonomy, cost profiling of write and read paths, and 10 system recommendations. Lead only. Read as text from the PDF. |
| [2407.16833](https://arxiv.org/abs/2407.16833) | Yes | Google DeepMind and Michigan, v2 17 Oct 2024: "when resourced sufficiently, LC consistently outperforms RAG" on average, but RAG costs much less; Self-Route sends each query to one or the other. Lead only. Read as text from the PDF. |
| [2610.31778](https://arxiv.org/pdf/2610.31778) | Yes | "Benchmarks Are Surprisingly Compaction-Friendly", Tübingen, v2 20 Nov 2026: three frontier models on three long-horizon benchmarks; no compaction method beats default self-summarization; the first summary drops about a third of ProgramBench's anti-cheating rules; on SWE-chat, instructions on how to work are dropped about 6 times more than specifications. Lead only. Read as text from the PDF. |
| [2608.06503](https://arxiv.org/pdf/2608.06503) | Yes | TRACE, Nokia and University of Virginia, v2 14 Oct 2026, "preliminary": repeated compression weakens recent interactions and raises blocked actions and run-to-run instability; an optimized compression prompt improves AppWorld results. Lead only. Read as text from the PDF. |

## Review notes

Every source in the table was opened. The arXiv papers and the TACL paper were downloaded as PDFs and searched as text; the web pages were read with WebFetch, and the quotes from the cookbook, Chroma, Google and Anthropic pages were checked against the raw HTML. The checked sources support what the report uses them for, with the differences below.

**Wording that doesn't match a source:**

- **Bottom line, "trimming cost about half as much as summarizing":** Lindenbauer et al. halve cost against the unmanaged agent, not against summarizing. Masking and summary cost about the same ($0.55 against $0.50, $0.61 against $0.64, $0.24 against $0.25). The Techniques bullet states it correctly.
- **"Combining trimming with summaries saved a further 7–11%":** it is 7% against masking and 11% against summary, measured on one model (Qwen3-Coder 480B) on a 50-task subset with tuned settings. With the untuned settings the hybrid cost more.
- **Gemini Flash, two runs:** the 40.4% to 36.4% drop is Gemini 2.5 Flash with thinking; the 52 against 44 turns is without thinking. "2 of 3 model families" is really 2 of 3 models (Qwen3-Coder 480B and Gemini 2.5 Flash, not Qwen3-32B), and two of the three are Qwen.
- **"It isn't peer-reviewed" (arXiv 2601.02023):** v2 says "Accepted at the FAGEN Workshop @ ICML 2026", so it passed workshop review. It isn't a main-conference paper. The report's "the one preprint above" has the same problem.
- **"Tested only small models":** the paper calls them "production-scale models". Gemini 2.5 Flash, GPT-5-mini and Claude 4.5 Haiku are smaller tiers, but DeepSeek v3.2 chat is a full model.
- **"Claude 4.5 Haiku and GPT-5-mini dropped sharply past about 100K tokens":** the cliff past 100K is GPT-5-mini's. Claude 4.5 Haiku's literal extraction "degrades notably at its 175k limit", and its reasoning scores are low at every length.
- **"About half of 17 models" (RULER):** the abstract says "only half". In the v3 Table 3, 10 of the 17 pass the threshold at 32K.
- **Effective length, RULER against NoLiMa:** RULER's threshold is Llama2-7B's 85.6% at 4K; NoLiMa's is 85% of each model's own short-input score. The two "usable length" figures aren't on the same scale.
- **"50–54%" (Liu et al.):** 53.8% is GPT-3.5-Turbo with 20 documents; 50.5% is the 16K variant with 30.
- **Prompt versus context engineering:** the cookbook doesn't draw this distinction. Anthropic's "effective context engineering" post does ("the natural progression of prompt engineering"), and it is listed only as a lead.
- **"Some 2025 studies find a weaker effect in newer models":** no linked source.
- **Cut off after 3 turns:** the cookbook produced the 200K case by clipping the 335K run, not by running it again.
- **Source count:** the 22 fetched sources include Chroma's report twice, under trychroma.com and research.trychroma.com.

**Rejected claims that match the pages:**

- **Chroma's LongMemEval result (0–3):** Chroma does report it: "Across all models, we see significantly higher performance on focused prompts compared to full prompts". It says "significantly higher", not "much higher" as the report quotes. All three verifiers accept the measurement. They reject the second half of the workflow's claim, "direct evidence that retrieving only the relevant context beats loading everything". The focused prompts were built from the dataset's labels and manual adjustments, not retrieved. So the measurement is sound, and it is the inference that was rejected.
- **The RAG report's line on this test:** [Retrieval-Augmented Generation report](Retrieval-Augmented-Generation-Report-Dec-2026.md) says every model "did much better" on the ~300-token prompt than the ~113,000-token prompt, adds that the short prompts "were picked by hand, so this is the best case for retrieval", and its own Review notes say not every model ran every test. That matches what Chroma reports. Its gloss "Picking out the relevant text, which is retrieval's job, still helps" leans toward the inference the verifiers rejected, but its caveat covers it. The line holds and needs no correction.
- **The ADK claim (1–2):** both parts are on the page word for word: "memory must be searchable (not permanently pinned)", with retrieval directed by the agent, and "The callee sees only the specific instructions and necessary artifacts—no history". The verifiers' reasons are cut off in the workflow output; one says it would "keep half of this claim and reword the other half". Read it as a design the post describes, unmeasured, not as wrong.

**Leads that weren't checked by the run.** Each one was opened for this review:

- **Anthropic context management:** context editing plus a memory tool whose files persist across conversations; Anthropic's internal eval reports +39% with both, +29% with editing alone and 84% fewer tokens. That is vendor evidence on memory across sessions.
- **Anthropic effective context engineering:** describes "just in time" retrieval through lightweight references, note-taking and sub-agents returning 1,000–2,000-token summaries; no measurements.
- **Anthropic multi-agent research system:** sub-agents with their own context windows beat a single agent by 90.2% on an internal eval, at about 15× the tokens of chat. That is vendor evidence on sub-agents.
- **Manus:** production lessons such as file-system memory, restorable compression and todo-list recitation; no controlled measurements.
- **LangChain:** multi-agent setups suit read-heavy, parallel work more than writing; no measurements.
- **arXiv 2510.00615 (ACON):** optimized compression guidelines cut peak tokens 26–54% while improving task success.
- **arXiv 2609.05441 (MERIT):** measured memory across episodes for tool-using agents. Memory lifts dependent-task success from 0 to 0.55–1.00, embedding retrieval breaks on updated facts, and replaying the full history is never the most economical.
- **arXiv 2601.07978:** on LoCoMo, plain RAG matches the best memory framework at 8.4× lower cost, and forwarding the full context does worse than mem0.
- **arXiv 2606.06448:** a systems and cost study of ten agent memory designs, not an accuracy comparison.
- **arXiv 2407.16833:** on fetching only what's needed, long context beat RAG on average when fully resourced, while RAG was far cheaper.
- **arXiv 2610.31778:** compaction rarely hurt frontier models on benchmarks, but summaries silently dropped constraints, about a third of anti-cheating rules after the first compaction.
- **arXiv 2608.06503 (TRACE):** a preliminary study in which repeated compression made agents less stable; an optimized prompt helped.

So the benchmark figures in the body hold against their papers. The bottom line overstates trimming's saving against summarizing, the 2026 preprint passed workshop review and its Claude result is mislabelled, and both rejected claims are what their pages say. The gaps on sub-agents, memory across sessions and just-in-time retrieval have evidence in the leads, though most of it is vendor-run or from 2026 preprints.
