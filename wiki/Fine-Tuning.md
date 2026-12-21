Fine-tuning further trains an existing model on your own examples to change its behaviour or teach it a narrow task. This topic covers methods such as full fine-tuning and adapters, when it beats prompting or retrieval, and what data it needs.

## Key points

- Retrieval beat fine-tuning at adding facts in a 2023 Microsoft study of three 7B models. On questions about recent events, Mistral-7B scored 48% untouched, 50% after regular fine-tuning on the raw text, 59% after training on reworded copies of it and 88% with retrieval. The questions were written from the same text retrieval searched, which favors it. ([Dec 2026 report](Fine-Tuning-Report-Dec-2026.md))
- With a full training set, fine-tuning can far outscore a short prompt: fine-tuned GPT-3 scored 89.5% on a language test, against 40.6% with six examples in the prompt. That is a 2020 model, so the gap may be smaller today. ([Dec 2026 report](Fine-Tuning-Report-Dec-2026.md))
- LoRA, a low-cost method, freezes the model and trains a small add-on called an adapter. On GPT-3 it cut training memory from 1.2TB to 350GB, and one server can hold many adapters over a single base model. ([Dec 2026 report](Fine-Tuning-Report-Dec-2026.md))
- LoRA can match full fine-tuning on small and medium datasets, but not at every size. On a coding test, a large adapter (rank 256) peaked at 0.498 against 0.497 for full fine-tuning, while a common small size (rank 16) reached 0.358. It also trailed when training on billions of tokens. ([Dec 2026 report](Fine-Tuning-Report-Dec-2026.md))
- Fine-tuning can make a model worse. Regular fine-tuning on new facts cut Llama2-7B's accuracy from 35% to 22%, and on code and math full fine-tuning generally lost more of the model's general ability than LoRA did. ([Dec 2026 report](Fine-Tuning-Report-Dec-2026.md))
- OpenAI closed its self-serve fine-tuning on December 15, 2026. Existing tuned models work only until the base model under them shuts down. ([Dec 2026 report](Fine-Tuning-Report-Dec-2026.md))
- In December 2026 Google sells supervised tuning for seven Gemini models at $1.50 to $25 per million training tokens, and for Gemma, MedGemma, Llama and Qwen models at $0.28 to $8.46. Running some tuned Gemini models costs 1.5 times the base price outside its global region. ([Dec 2026 report](Fine-Tuning-Report-Dec-2026.md))
- Amazon Bedrock's fine-tuning page lists 15 models, but Amazon's lifecycle page shows nine of them are shut down or closed to new tuning jobs, including the only Claude model and all the Llama models. This was found when the report's sources were checked and is in its Review notes. ([Dec 2026 report](Fine-Tuning-Report-Dec-2026.md))
- The run checked no claim on who fine-tunes open-weight models, where it pays off or how it weakens safety protections. The report lists unchecked leads on each. ([Dec 2026 report](Fine-Tuning-Report-Dec-2026.md))

## Open questions

- When is fine-tuning worth it compared with better prompts or retrieval on current models, and who has measured the gain?
- How many examples does a useful fine-tune need?
- What does a project cost in full, including data, testing, hosting and redoing it when the base model is retired?
- How easily does fine-tuning weaken the safety protections of current models, and which defenses work?
- Who fine-tunes open-weight models, and for which tasks?
- What do Amazon Bedrock, Microsoft Azure and specialist hosts offer now, and at what price?

## Reports

Newest first.

| Date | Report | Tool | Model | Status |
|---|---|---|---|---|
| 2026-12-21 | [Fine Tuning Report Dec 2026](Fine-Tuning-Report-Dec-2026.md) | Claude Code /deep-research | `claude-opus-5-5` | Unreviewed |
