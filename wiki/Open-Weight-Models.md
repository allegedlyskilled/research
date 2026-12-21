Open-weight models are language models whose weights anyone can download and run. This topic covers which ones exist, their licenses, how they compare with hosted models, and what it takes to run them.

## Key points

- Open-weight is not the same as open source. The Open Source Initiative also asks for the training code and detailed information about the training data. That is the group's own definition, not a legal one. ([Dec 2026 report](Open-Weight-Models-Report-Dec-2026.md))
- Kimi K3.1 Pro, from Moonshot AI in China, was the top open-weight model on Artificial Analysis in December 2026. It has 2.8 trillion parameters, 104 billion of them active at a time, and is a free download of about 1.56 TB. ([Dec 2026 report](Open-Weight-Models-Report-Dec-2026.md))
- In April 2026 all ten of the top open-weight models on that index came from labs based in China. By December, models from Mistral and Amazon were in the top four; the scores are in the report's Review notes. ([Dec 2026 report](Open-Weight-Models-Report-Dec-2026.md))
- DeepSeek V4 Pro and MiMo V2.5 Pro use the MIT license, which allows commercial use if the copyright notice is kept. ([Dec 2026 report](Open-Weight-Models-Report-Dec-2026.md))
- Kimi K3 and K3.1 Pro allow commercial use, but a company that sells access to models needs a separate deal once its group's revenue passes $20 million in 12 months. Products with over 100 million monthly users or $20 million in monthly revenue must show the model's name. Purely internal use is exempt from both. ([Dec 2026 report](Open-Weight-Models-Report-Dec-2026.md))
- Llama 4 needs Meta's permission for companies that had over 700 million monthly users at its release. Meta's use policy also withholds its multimodal Llama 4 models from people and companies based in the EU, except as end users of products built on them. The EU limit was confirmed when the report's sources were checked and is in its Review notes. ([Dec 2026 report](Open-Weight-Models-Report-Dec-2026.md))
- From January to May 2026 the best open-weight models trailed the best hosted ones by about four months on Epoch AI's index, or six on a stricter test. In May 2026 CAISI, a US government body, put DeepSeek V4 Pro about eight months behind. ([Dec 2026 report](Open-Weight-Models-Report-Dec-2026.md))
- The gap depends on the task. In CAISI's May 2026 tests DeepSeek V4 Pro scored 97% against GPT-5.5's 100% on math, but 46% against 79% on abstract reasoning and an estimated 32% against 71% on cybersecurity. ([Dec 2026 report](Open-Weight-Models-Report-Dec-2026.md))
- Whether the gap is closing is not settled. On Artificial Analysis's index it was 6 points in April 2026 and 19 in December, but the index changed in between, so the two can't be compared directly. ([Dec 2026 report](Open-Weight-Models-Report-Dec-2026.md))
- In April 2026 the top three open-weight models cost between a half and a sixth as much through APIs as leading hosted models, which scored higher. In December the hosted GPT-6.2 Sol scored higher than Kimi K3.1 Pro at a lower cost per task, which is a different measure from April's prices. The December figures are in the report's Review notes. ([Dec 2026 report](Open-Weight-Models-Report-Dec-2026.md))
- The run confirmed nothing on the hardware needed, quantization, self-hosting costs, removed safety protections or government policy. The report lists unchecked leads on each. ([Dec 2026 report](Open-Weight-Models-Report-Dec-2026.md))

## Open questions

- Which licenses called open actually allow commercial use, beyond those of DeepSeek, MiMo, Kimi and Llama 4? The run didn't check Qwen, Gemma, Mistral, Nemotron, GLM, gpt-oss or Meta's Muse models.
- How large is the gap to the best hosted models on one consistent measure, on which tasks, and is it growing or shrinking?
- When does running your own model beat paying for an API, with staff time included?
- How much quality does quantization cost on today's largest models?
- How easily can safety protections be removed from current open-weight models, and what do export controls and other rules say about them?
- Why do companies and governments that use open-weight models choose them?

## Reports

Newest first.

| Date | Report | Tool | Model | Status |
|---|---|---|---|---|
| 2026-12-21 | [Open Weight Models Report Dec 2026](Open-Weight-Models-Report-Dec-2026.md) | Claude Code /deep-research | `claude-opus-5-5` | Unreviewed |
