| Field | Value |
|---|---|
| **Topic** | [Retrieval-Augmented Generation](Retrieval-Augmented-Generation.md) |
| **Date** | 2026-12-17 |
| **Tool** | Claude Code /deep-research |
| **Model** | `claude-opus-5-5` |
| **Status** | Unreviewed |
| **Reviewed by** | None yet |

## Prompt

> Research retrieval-augmented generation (RAG): giving an AI model relevant documents fetched at the moment of the question, so it answers from them and not only from its training. Explain in plain language how it works (splitting documents into chunks, embeddings, vector search, reranking, then generation), where it came from, and why companies use it for private and fast-changing information. Document how it is used in products as of 2026, how much it reduces made-up answers and where it still fails, and how its quality is measured. Cover the debate over whether very large context windows, agents that search on their own, and tool connections such as MCP replace classic RAG or absorb it, and the variants that have emerged, such as hybrid search, knowledge-graph RAG and agentic RAG. Cover the risks: poisoned or outdated sources, prompt injection through retrieved text, and leaks of data a user should not see.

## Summary

Retrieval cuts made-up answers sharply but doesn't stop them: in a 2021 study, human reviewers found a model without retrieval made things up in 68% of replies, against 8–10% for the two best retrieval setups, and on HaluEval 2.0 retrieval lowered the macro hallucination rate for every model and subject tested. A Stanford study of 2024 legal research tools built on RAG still found made-up answers on about 17% to 34% of questions, against 43% for GPT-4 on the same questions, mostly from weak retrieval, sources that don't apply and faulty reasoning. Chroma's 2025 tests found models did worse as input grew and much better on a short excerpt of the relevant text than on a full prompt of about 113,000 tokens, but Chroma sells a vector database and this is the only checked evidence on long context versus retrieval. Ragas defines model-judged quality metrics such as faithfulness, and NVIDIA's NeMo uses them, but their agreement with people is self-reported on a 50-page set. All the numbers are from 2021–2025, the run checked nothing on chunking, reranking, product use in 2026, agents and MCP, newer variants or security, and both claims it rejected partly match what their papers say.

## Report

### Retrieval-augmented generation (RAG)

**Bottom line:** RAG cuts made-up answers sharply but doesn't stop them, and the evidence says retrieval still matters even with very long context windows. All of the checked numbers are from 2021–2025, though. The run checked no claims on how RAG is used in products in 2026, its variants, agents and MCP, or its security risks.

The run used 107 agents. It fetched 25 sources and pulled 112 claims from them. It checked 25 of those claims: 23 held up and 2 were rejected.

#### What it is and where it came from
- **Where the name comes from:** Lewis et al. named RAG in 2020 (Facebook AI, UCL and NYU, NeurIPS 2020). Their system paired a text generator with a searchable vector index of Wikipedia. ([RAG paper](https://arxiv.org/abs/2005.11401))
- **Why it was built:** knowledge stored in a model's weights is hard to look up precisely. Covering more facts needs ever-larger models, and the model can't say where a fact came from or be updated easily.
- **REALM:** Google's REALM came about three months earlier and retrieved Wikipedia documents in a similar way. Earlier "retrieve, then read" systems existed too, but Lewis et al. coined the term. ([REALM](https://arxiv.org/abs/2002.08909))
- **Why companies use it for private and fast-changing information:** you update the document index instead of retraining the model.
- **Embeddings and vector search:** this step comes from Dense Passage Retrieval (2020). A model trained on fairly few question–passage pairs beat keyword search (BM25) by 9 to 19 points on four of five question-answering datasets. Keyword search stayed ahead where questions share many words with the answer text. ([DPR](https://arxiv.org/abs/2004.04906))
- **Chunking and reranking:** no claim on either was checked.

#### How much it reduces made-up answers
- **In research settings:**
  - Human reviewers found that a model without retrieval made things up in 68% of replies. With 5 retrieved documents, that fell to about 8–10%. ([Shuster et al. 2021](https://arxiv.org/abs/2104.07567))
  - On HaluEval 2.0, adding web search snippets lowered the rate for every model and subject area tested. For example, ChatGPT on biomedicine fell from 49% to 24%. ([HaluEval 2.0](https://arxiv.org/abs/2401.03205))
- **In real products:**
  - A Stanford study of more than 200 legal questions tested 2024 versions of Lexis+ AI, Westlaw AI-Assisted Research and Ask Practical Law AI.
  - They made things up on about 17% to 34% of questions, even though their makers said RAG avoids that. General chatbots such as GPT-4 did so on 58–82%.
  - The comparison isn't exact: the 58–82% came from a different study with different questions. The study also counts a correct statement attached to a source that doesn't support it as made up. Thomson Reuters disputed the method.
  - Sources: [the paper](https://arxiv.org/abs/2405.20362) and [Stanford HAI](https://hai.stanford.edu/news/ai-trial-legal-models-hallucinate-1-out-6-or-more-benchmarking-queries)
- **Where it still fails:**
  1. **The search misses the right source.**
  2. **It finds text that looks relevant but doesn't apply,** because it's from the wrong place or time, or has been overturned. Lexis+ AI presented the "undue burden" abortion standard as current law after Dobbs had overturned it. This is the outdated-source risk in practice.
  3. **The model reasons wrongly over correct sources.**
  4. **The model goes along with a user's false premise.**
  5. **More documents can make it worse.** Going from 5 to 25 retrieved documents raised made-up answers from 7.9% to 19.8% in one setup.

#### Long context windows versus retrieval
- **Chroma's tests:** Chroma's "Context Rot" tests (July 2025) covered 18 models, including GPT-4.1, Claude Opus 4 and Gemini 2.5. Every model got worse as its input grew longer, even on simple tasks.
- **Short versus full prompts:** every model did much better on a ~300-token prompt holding only the relevant text than on the full ~113,000-token prompt. Picking out the relevant text, which is retrieval's job, still helps.
- **Caveats:** this is the only checked evidence on the debate, and Chroma sells a vector database. The short prompts were picked by hand, so this is the best case for retrieval.
- **Agents and MCP:** no claim was checked on whether agents that search on their own or MCP tool connections replace RAG.
- Source: [Context Rot](https://research.trychroma.com/context-rot)

#### How quality is measured
- **Ragas (2023)** is the usual framework. A judge model scores answers, with no human labels needed:
  - **faithfulness:** whether the retrieved text supports the answer's claims, scored 0–1;
  - **answer relevance:** whether the answer addresses the question;
  - **context relevance:** whether the retrieved text is on point.

  NVIDIA's NeMo uses these metrics directly. ([Ragas](https://arxiv.org/abs/2309.15217), [NVIDIA NeMo metrics](https://docs.nvidia.com/nemo-platform/latest/documentation/evaluate-models/metrics/rag-metrics))
- **Retrieval is scored separately:**
  - context recall: how much of the relevant material was found;
  - context precision: how much of what was found is relevant.
- **Agreement with people:** on the authors' own 50-page test set, Ragas agreed with human judgments 95% of the time on faithfulness, but only 78% on answer relevance and 70% on context relevance.

#### What the run didn't cover
- **No claim was checked on:**
  - chunking and reranking;
  - product use in 2026;
  - agents and MCP;
  - hybrid search, knowledge-graph RAG (GraphRAG) and agentic RAG;
  - poisoned sources, prompt injection through retrieved text, and leaks of data a user shouldn't see.
- **Rejected claims:**
  - that retrieval cut made-up answers by more than 60% in both automatic and human tests (rejected 0-3);
  - that finance gained least and two retrieved documents worked best (rejected 0-3).
- **Unchecked leads:**
  - **Security:** [PoisonedRAG](https://www.usenix.org/conference/usenixsecurity25/presentation/zou-poisonedrag) (USENIX Security 2025) on poisoning the documents, [Greshake et al.](https://arxiv.org/abs/2302.12173) on prompt injection hidden in retrieved content, and [arXiv 2509.14608](https://arxiv.org/abs/2509.14608).
  - **Variants:** Microsoft's [GraphRAG paper](https://arxiv.org/abs/2404.16130), and [arXiv 2501.09136](https://arxiv.org/abs/2501.09136), which appears to be a survey of agentic RAG.
  - **The debate:** [Algolia's "RAG is not dead"](https://www.algolia.com/blog/ai/rag-is-not-dead), [a "RAG obituary" post](https://app.daily.dev/posts/the-rag-obituary-killed-by-agents-buried-by-context-windows-ygwpkbdwj) and [a post on how coding agents search code in 2026](https://dev.to/nimay_04/rag-is-not-always-the-answer-anymore-how-ai-agents-search-code-in-2026-43m3).
  - **Enterprise use:** [VentureBeat on hybrid retrieval](https://venturebeat.com/ai/the-retrieval-rebuild-why-hybrid-retrieval-intent-tripled-as-enterprise-rag-programs-hit-the-scale-wall), [a DBTA survey](https://dbta.com/Editorial/Trends-and-Applications/RESEARCH-at-DBTA-Survey-RAG-Emerges-as-the-Connective-Tissue-of-Enterprise-AI-167699.aspx), Glean's [2026 use cases](https://www.glean.com/perspectives/top-10-enterprise-use-cases-for-rag-models-in-2026) and [support post](https://www.glean.com/blog/glean-support-enterprise-ai), and [NVIDIA's explainer](https://blogs.nvidia.com/blog/what-is-retrieval-augmented-generation/).

## Sources

| Source | Checked | Notes |
|---|---|---|
| [RAG paper](https://arxiv.org/abs/2005.11401) | Yes | v1 22 May 2020, "Accepted at NeurIPS 2020"; Facebook AI Research, UCL and NYU; "a dense vector index of Wikipedia, accessed with a pre-trained neural retriever"; ability to "access and precisely manipulate knowledge is still limited", and "providing provenance for their decisions and updating their world knowledge remain open research problems"; "Index hot-swapping": knowledge updated "by simply replacing its non-parametric memory". Read as text from the PDF. |
| [REALM](https://arxiv.org/abs/2002.08909) | Yes | v1 10 Feb 2020, Google Research, about three months before the RAG paper; knowledge "stored implicitly in the parameters of a neural network, requiring ever-larger networks to cover more facts"; a learned retriever over Wikipedia used in pre-training, fine-tuning and inference; compares with earlier open-domain QA systems such as DrQA. See Review notes on who coined the term. Read as text from the PDF. |
| [DPR](https://arxiv.org/abs/2004.04906) | Yes | Embeddings "learned from a small number of questions and passages by a simple dual-encoder framework"; beats Lucene-BM25 "by 9%-19% absolute" in top-20 retrieval accuracy; Table 2 shows DPR ahead on NQ, TriviaQA, WQ and TREC and behind on SQuAD, which the paper puts down to "high lexical overlap between passages and questions". Read as text from the PDF. |
| [Shuster et al. 2021](https://arxiv.org/abs/2104.07567) | Yes | Table 3, human evaluation by expert annotators on Wizard of Wikipedia (unseen): BART-Large without retrieval 68.2% hallucination; FiD-RAG 5 docs 7.9% and RAG-Sequence 5 docs 9.6%; FiD-RAG 25 docs 19.8%. See Review notes on the other 5-document models and the rejected ">60%" claim. Read as text from the PDF. |
| [HaluEval 2.0](https://arxiv.org/abs/2401.03205) | Yes | Table 11: top-2 Bing search snippets lower the macro hallucination rate (MaHR) for all 5 models in all 5 domains; ChatGPT biomedicine 48.75 to 23.98; retrieval "can significantly mitigate the hallucinations". See Review notes on the rejected claim. Read as text from the PDF. |
| [the paper](https://arxiv.org/abs/2405.20362) | Yes | v1 30 May 2024 (only version): preregistered set of "over 200 legal queries"; Lexis+ AI, Westlaw AI-Assisted Research and Ask Practical Law AI "each hallucinate between 17% and 33% of the time"; vendors described RAG as "eliminating" or "avoid[ing]" hallucinations; prior work found general LLMs hallucinate "between 58% and 82%" (Dahl et al., 2024); misgrounded answers count as hallucinations; Casey/Dobbs example in Figure 2; Table 6 causes: naive retrieval, inapplicable authority, reasoning error, sycophancy. See Review notes on GPT-4 and Thomson Reuters. Read as text from the PDF. |
| [Stanford HAI](https://hai.stanford.edu/news/ai-trial-legal-models-hallucinate-1-out-6-or-more-benchmarking-queries) | Yes | 23 May 2024: Lexis+ AI and Ask Practical Law AI wrong "more than 17% of the time", Westlaw AI-Assisted Research "more than 34% of the time"; "over 200 open-ended legal queries"; general chatbots 58% to 82%; "the system's retrieval mechanism fails"; "even RAG systems are not hallucination-free"; defines misgrounded answers. |
| [Context Rot](https://research.trychroma.com/context-rot) | Yes | Redirects to trychroma.com/research/context-rot. 14 Jul 2025: 18 LLMs including GPT-4.1, Claude Opus 4 and Gemini 2.5; performance varies "even on simple tasks"; "model performance consistently degrades with increasing input length"; LongMemEval "significantly higher performance on focused prompts" (~300 tokens) than full prompts (~113k tokens) "across all models". See Review notes on model coverage and how the focused prompts were made. |
| [Ragas](https://arxiv.org/abs/2309.15217) | Yes | "Reference-free evaluation" without "ground truth human annotations"; faithfulness, answer relevance and context relevance; WikiEval built from 50 Wikipedia pages; Table 1 agreement with human annotators 0.95, 0.78 and 0.70. Read as text from the PDF. |
| [NVIDIA NeMo metrics](https://docs.nvidia.com/nemo-platform/latest/documentation/evaluate-models/metrics/rag-metrics) | Yes | "RAGAS metrics evaluate RAG components"; faithfulness "factual consistency of the response with the retrieved context", 0 to 1; response relevancy and context relevance; context_recall "fraction of relevant content retrieved" and context_precision "proportion of relevant chunks" (precision@k), both needing a reference; all scored by a judge LLM. |
| [PoisonedRAG](https://www.usenix.org/conference/usenixsecurity25/presentation/zou-poisonedrag) | Yes | USENIX Security 2025, Zou, Geng, Wang and Jia: injecting a few malicious texts into the knowledge database makes the model give an attacker-chosen answer; about 90% success with five texts per target question in a database of millions; tested defenses fall short. Lead only. |
| [Greshake et al.](https://arxiv.org/abs/2302.12173) | Yes | "Not what you've signed up for", v2 5 May 2023: indirect prompt injection "into data likely to be retrieved", shown against Bing's GPT-4 chat and code-completion engines; data theft and other impacts. Lead only. Read as text from the PDF. |
| [arXiv 2509.14608](https://arxiv.org/abs/2509.14608) | Yes | Microsoft position paper, 18 Sep 2025, "Enterprise AI Must Enforce Participant-Aware Access Control": data exfiltration through fine-tuning and RAG without access control; prompt sanitization and output filtering "fail to offer robust protection". Lead only. Read as text from the PDF. |
| [GraphRAG paper](https://arxiv.org/abs/2404.16130) | Yes | Microsoft Research, "From Local to Global", v2 19 Feb 2025: an LLM builds an entity knowledge graph and community summaries; on global questions over ~1M-token datasets it wins 72-83% on comprehensiveness against vector RAG, judged by an LLM. Lead only. Read as text from the PDF. |
| [arXiv 2501.09136](https://arxiv.org/abs/2501.09136) | Yes | "Agentic Retrieval-Augmented Generation: A Survey on Agentic RAG", v4 1 Apr 2026: taxonomy of agentic RAG architectures, applications and open challenges; no new experiments. Lead only. Read as text from the PDF. |
| [Algolia's "RAG is not dead"](https://www.algolia.com/blog/ai/rag-is-not-dead) | Yes | 15 Jan 2026, Alex Webb of Algolia: critiques hit poor implementations, agents that search documents are still doing RAG; promotes Algolia's hybrid search; no independent data. Lead only. |
| [a "RAG obituary" post](https://app.daily.dev/posts/the-rag-obituary-killed-by-agents-buried-by-context-windows-ygwpkbdwj) | Yes | Redirects to daily.dev; an aggregator card dated 2 Oct 2025 linking an essay on nicolasbustamante.com: agents using grep and file navigation over long context make chunk-embed-rerank pipelines unnecessary. Opinion, no data. Lead only. |
| [a post on how coding agents search code in 2026](https://dev.to/nimay_04/rag-is-not-always-the-answer-anymore-how-ai-agents-search-code-in-2026-43m3) | Yes | DEV Community post by Nimesh Kulkarni (May 26, year not shown): coding agents search with globs, grep, symbols and file reads; "RAG is not dead. It is just not the automatic first move for every code problem." Lead only. |
| [VentureBeat on hybrid retrieval](https://venturebeat.com/ai/the-retrieval-rebuild-why-hybrid-retrieval-intent-tripled-as-enterprise-rag-programs-hit-the-scale-wall) | Yes | 29 Apr 2026: VentureBeat Pulse survey, Jan-Mar 2026, 45-58 respondents a month, called directional; hybrid retrieval intent 10.3% to 33.3%; long context as main architecture fell from 15.5% to 3.5%, then 6.7%. Lead only. |
| [a DBTA survey](https://dbta.com/Editorial/Trends-and-Applications/RESEARCH-at-DBTA-Survey-RAG-Emerges-as-the-Connective-Tissue-of-Enterprise-AI-167699.aspx) | Yes | 9 Jan 2025: Unisphere Research with Semantic Web Company, 382 executives at firms over $500M revenue; 29% of AI sites have RAG in place or underway. Lead only. |
| [2026 use cases](https://www.glean.com/perspectives/top-10-enterprise-use-cases-for-rag-models-in-2026) | Yes | Glean, updated 7 Aug 2026: ten enterprise RAG uses such as search, support and internal Q&A, with permission controls; vendor marketing. Lead only. |
| [support post](https://www.glean.com/blog/glean-support-enterprise-ai) | Yes | Glean, updated 20 Aug 2024: Glean for support teams; vendor marketing with no figures. Lead only. |
| [NVIDIA's explainer](https://blogs.nvidia.com/blog/what-is-retrieval-augmented-generation/) | Yes | 15 Nov 2023, updated 31 Jan 2025: plain explainer of RAG; credits Patrick Lewis's 2020 paper with coining the term. Lead only. |

## Review notes

Every source in the table was opened. The eleven arXiv papers were downloaded as PDFs and searched as text; the rest were read with WebFetch. Each supports what the report uses it for, with the differences below.

**Wording that doesn't match a source:**

- **"With 5 retrieved documents, that fell to about 8–10%":** only the two best models reach that (FiD-RAG 7.9%, RAG-Sequence 9.6%). The other 5-document models in Table 3 range from 15.6% to 21.0%. The paper says it annotated "100 model responses".
- **Legal chatbot baseline:** the paper also ran GPT-4 on the same questions, and it hallucinated on 43% of them (Figure 4). The report uses only the 58–82% from the earlier study, so a matched comparison exists that it doesn't mention.
- **17% to 34%:** the paper says 17% to 33%; the 34% for Westlaw is from the HAI article.
- **Thomson Reuters disputed the method:** not on either linked page. The workflow states it with no source, and nobody opened one.
- **Casey example:** the paper ran it as a test before building the benchmark, so it isn't counted in the results. It still shows the error happened.
- **Lewis et al. coined the term:** the RAG and REALM papers don't say so. The NVIDIA explainer does, and it is listed only as a lead.
- **Chroma:** the page says not every model ran in every experiment, so "every model" is only stated for some tests. The focused prompts come from "the originally labeled dataset and manual adjustments", which the report calls "picked by hand".
- **"Ragas is the usual framework":** neither the Ragas paper nor the NVIDIA page says that; it is the report's own wording. The context recall and precision definitions were checked against the NVIDIA page.

**Rejected claims that partly match the papers:**

- **">60%" (Shuster et al.):** the abstract says "We show through automatic and human evaluations that" models without retrieval hallucinate, "whereas our best models … reducing hallucinated responses by over 60%". The hallucination rates are in Table 3, a human evaluation on Wizard of Wikipedia, where 68.2% to 7.9% is a cut of nearly 90%; the automatic metrics the paper reports are overlap scores such as Knowledge F1 and Rare F1. The paper does say what the rejected claim says; the 0-3 vote may rest on "both automatic and human", but the workflow gives no reason.
- **Finance and top-2 (HaluEval 2.0):** finance had the smallest MaHR drop for only 2 of 5 models (both Llama 2-Chat); ChatGPT's smallest was science and both Vicuna models' was education. ChatGPT's finance MiHR did rise from 13.55 to 15.25. The paper says ChatGPT and Llama 2-Chat "mostly produce less hallucinations in top-2 retrieval", but Figure 6 covers only those two models. So part of the claim is in the paper and the "most models" parts aren't.

**Leads that weren't checked by the run.** Each one was opened for this review:

- **PoisonedRAG:** USENIX Security 2025; a few planted texts per question steer answers about 90% of the time, and the tested defenses fall short.
- **arXiv 2302.12173:** Greshake et al., 2023, the indirect prompt injection paper; instructions hidden in retrieved content took over Bing's GPT-4 chat and other apps.
- **arXiv 2509.14608:** a Microsoft position paper (Sep 2025) on leaks to users who shouldn't see data; it shows exfiltration through RAG and fine-tuning and argues only strict access control on everything retrieved stops it.
- **arXiv 2404.16130:** Microsoft's GraphRAG paper; graph-plus-summaries beat vector RAG on broad "whole corpus" questions in LLM-judged comprehensiveness and diversity, not on specific fact lookups.
- **arXiv 2501.09136:** is a survey of agentic RAG, as the report guessed (v4, Apr 2026); it classifies designs and lists open problems but has no new measurements.
- **Algolia:** a vendor post arguing agents that search are still doing RAG; no independent data.
- **RAG obituary:** daily.dev is only an aggregator card for an essay on another site; it argues agents with grep and long context replace chunked retrieval, with no data.
- **dev.to post:** coding agents search code with grep, globs and file reads, and RAG stays useful for unstructured text.
- **VentureBeat:** a small, self-described directional survey (45-58 respondents a month) showing hybrid retrieval intent rising from 10.3% to 33.3% in early 2026.
- **DBTA:** a January 2025 survey, not 2026; 29% of AI sites had RAG in place or underway.
- **Glean use cases:** a 2026 vendor overview, not independent evidence.
- **Glean support post:** from August 2024, not 2026, with no figures.
- **NVIDIA explainer:** a general explainer, and the only linked page that says Lewis coined the term.

So the primary sources hold for the report's main figures, but the 8–10% figure applies only to the two best models, the matched GPT-4 baseline (43%) is left out, the Thomson Reuters dispute has no linked source, and both rejected-claim bullets partly match what the papers say.
