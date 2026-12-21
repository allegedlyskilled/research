This topic covers what it costs to use language models: token pricing, caching and batch discounts, the cost of agents that make many calls, and ways to measure and cut spend.

## Key points

- On December 21, 2026, list prices on the main current models from OpenAI, Anthropic, Google, xAI and DeepSeek ran from $0.10 to $8 per million input tokens and $0.40 to $40 per million output tokens. Output cost five times as much as input on 11 of the 15 models listed, and three or four times on the rest. ([Dec 2026 report](LLM-Costs-Report-Dec-2026.md))
- Per-token prices don't compare cleanly, because models split text differently. Anthropic says its models from Claude 4.7 on turn the same text into about 30% more tokens than its older ones. ([Dec 2026 report](LLM-Costs-Report-Dec-2026.md))
- In December 2026, text read back from a prompt cache cost 75–98% less than normal input at all five providers. OpenAI and Anthropic charge 1.25 to 2.5 times the input price to save it on their current models, so it pays off only when the text is reused. ([Dec 2026 report](LLM-Costs-Report-Dec-2026.md))
- Work that can wait was 20–50% cheaper in December 2026: 50% off in batches at OpenAI and Anthropic, 20% at xAI, and 30–40% off for OpenAI's background requests. Google's page also lists batch and flex at half price. The run rejected a claim about those prices, but they match the page and are in the report's Review notes. ([Dec 2026 report](LLM-Costs-Report-Dec-2026.md))
- A very long prompt can raise the price of the whole request, not just the part over the limit. In December 2026 the limits were 272,000 input tokens on OpenAI's GPT-6 models, 200,000 on Grok and 100,000 on Claude Haiku 5.5. ([Dec 2026 report](LLM-Costs-Report-Dec-2026.md))
- Agents cost more than chat because each step is billed for the earlier conversation again, at the cheaper cached rate when caching works. In the report's own example, with assumed token counts, at $2 input and $10 output, a 20-call agent costs about $2.50 without caching and $0.57 with it, against about $0.01 for one chat turn. ([Dec 2026 report](LLM-Costs-Report-Dec-2026.md))
- Subscriptions buy a limited allowance, not unlimited use. In December 2026 ChatGPT Plus cost $20 a month and gave an estimated 17–180 Codex messages every five hours on GPT-6.2 Sol. ([Dec 2026 report](LLM-Costs-Report-Dec-2026.md))
- The run fact-checked nothing on what teams spend, how much routing or running your own model saves, whether cheaper tokens lower bills, or whether prices can last. The report lists unchecked leads on each, and its Review notes correct several of them. ([Dec 2026 report](LLM-Costs-Report-Dec-2026.md))

## Open questions

- How much do caching and batching save on typical agent workloads? The report has list prices and one unchecked test of four older models.
- How do you budget for an agent whose number of calls varies by task?
- What do real agent tasks cost per successful result, once retries, failures and human review are counted?
- Do falling token prices lower total bills, or does use grow to match?
- Are API prices and flat-rate plans profitable for providers, and how long can flat-rate plans last?
- At what volume does running your own model beat the cheapest APIs, with staff time included?

## Reports

Newest first.

| Date | Report | Tool | Model | Status |
|---|---|---|---|---|
| 2026-12-21 | [LLM Costs Report Dec 2026](LLM-Costs-Report-Dec-2026.md) | Claude Code /deep-research | `claude-opus-5-5` | Unreviewed |
