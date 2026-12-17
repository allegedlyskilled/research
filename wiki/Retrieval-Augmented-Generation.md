Retrieval-augmented generation (RAG) gives a model relevant documents at answer time instead of relying on what it learned in training. This topic covers retrieval methods, chunking, vector and keyword search, and how to measure answer quality.

## Key points

- Lewis et al. named RAG in 2020, pairing a text generator with a vector index of Wikipedia so knowledge could be updated by swapping the index instead of retraining. Dense Passage Retrieval, the same year, beat BM25 keyword search on four of five question-answering datasets. ([Dec 2026 report](Retrieval-Augmented-Generation-Report-Dec-2026.md))
- Retrieval cuts made-up answers but doesn't stop them: in a 2021 study the best retrieval models fell to 8–10% from 68% without retrieval, and 2024 legal RAG tools still made things up on about 17% to 34% of questions, against 43% for GPT-4 on the same questions. ([Dec 2026 report](Retrieval-Augmented-Generation-Report-Dec-2026.md))
- Known failures: retrieval misses the right source, finds sources that don't apply or are outdated, the model reasons wrongly over good sources or accepts a false premise, and more retrieved documents can raise errors. ([Dec 2026 report](Retrieval-Augmented-Generation-Report-Dec-2026.md))
- Chroma's 2025 tests found models did worse as input grew and much better on a short excerpt of the relevant text than on a ~113,000-token prompt. It is the only checked evidence on long context versus retrieval, and Chroma sells a vector database. ([Dec 2026 report](Retrieval-Augmented-Generation-Report-Dec-2026.md))
- Ragas defines model-judged quality metrics (faithfulness, answer relevance, context relevance), and NVIDIA's NeMo uses them alongside context recall and precision for retrieval; Ragas's agreement with people is self-reported on a 50-page set. ([Dec 2026 report](Retrieval-Augmented-Generation-Report-Dec-2026.md))

## Open questions

- When does a long context window make retrieval unnecessary?
- Which retrieval mistakes cause most wrong answers?
- What are current (2025-2026) hallucination or groundedness rates for production RAG systems such as enterprise assistants and the newer legal tools (Lexis+ AI Protégé, CoCounsel), measured independently instead of by vendors?
- Measured on the same tasks, do agentic search loops and MCP-connected tools beat a classic retrieve-rerank-generate pipeline on accuracy, cost and latency, or do they just wrap the same retrieval step?
- How large are the proven gains from hybrid BM25-plus-vector search, rerankers and GraphRAG over plain dense retrieval on out-of-domain enterprise data?
- How often do prompt injection through retrieved documents, poisoning of the corpus, and retrieval that ignores user permissions cause real incidents, and which defenses (permission-aware indexes, content isolation) have been shown to work?

## Reports

Newest first.

| Date | Report | Tool | Model | Status |
|---|---|---|---|---|
| 2026-12-17 | [Retrieval Augmented Generation Report Dec 2026](Retrieval-Augmented-Generation-Report-Dec-2026.md) | Claude Code /deep-research | `claude-opus-5-5` | Unreviewed |
