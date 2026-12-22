How much people and organisations should rely on what AI systems say and do, and how they check it. This topic covers why AI output can read well and still be wrong, over- and under-reliance, how output is verified and what that costs, assurance and testing standards, and proving where content came from and who an agent acts for.

## Key points

- Grading models on accuracy alone rewards guessing. In OpenAI's own SimpleQA example (September 2025), o4-mini was right slightly more often than gpt-5-thinking-mini (24% against 22%) but wrong almost three times as often (75% against 26%), because it almost never declined to answer. ([Dec 2026 report](AI-Trust-and-Verification-Report-Dec-2026.md))
- Explanations can make people trust answers more than they should. In a study published in 2025 using GPT-3.5, PaLM2 and gpt-4o-mini, people overestimated how often answers were right when shown the model's default explanations, and longer explanations raised confidence without raising accuracy. ([Dec 2026 report](AI-Trust-and-Verification-Report-Dec-2026.md))
- A person reviewing AI output is not automatically a safeguard. Microsoft's 2022 review of about 60 papers, mostly from before today's chatbots, warns that calls for human oversight "can provide a false sense of security" because people who over-rely can't catch the AI's mistakes. ([Dec 2026 report](AI-Trust-and-Verification-Report-Dec-2026.md))
- Steps that make people think before accepting an answer cut overreliance more than simple explanations did in one 2021 study, but people found them more demanding and liked them less. ([Dec 2026 report](AI-Trust-and-Verification-Report-Dec-2026.md))
- People misjudge how much AI helps them. In METR's 2025 trial, 16 experienced developers took 19% longer with early-2025 AI tools while believing they were 20% faster. METR now calls the result out of date and, in February 2026, said developers were likely sped up more by then, though its new data was only very weak evidence. ([Dec 2026 report](AI-Trust-and-Verification-Report-Dec-2026.md))
- Made-up AI output in court filings is common. A public tracker counted 1,058 US cases by the start of June 2026, about 60% of them involving people representing themselves rather than lawyers, and Florida changed its court rules in May 2026 to require that cited authorities be checked. These come from unchecked leads in the report, confirmed in review. ([Dec 2026 report](AI-Trust-and-Verification-Report-Dec-2026.md))
- Testing standards for generative AI were at an early stage in 2026. Singapore put forward ISO/IEC 42119-8, a method for benchmarking and red teaming built on its AI Verify work, in April 2026; ISO lists it as an approved work item for a technical specification. ([Dec 2026 report](AI-Trust-and-Verification-Report-Dec-2026.md))
- A valid content credential shows that the attached metadata hasn't changed since signing, not that it's true. A 2026 preprint showed an AI-generated image carrying a valid credential that claimed a person had edited it. ([Dec 2026 report](AI-Trust-and-Verification-Report-Dec-2026.md))
- The run checked no claims on AI checking AI, laws and audits, agent identity or accountability. The report lists unchecked leads on each. ([Dec 2026 report](AI-Trust-and-Verification-Report-Dec-2026.md))

## Open questions

- Can AI checking AI be trusted when similar models make similar mistakes?
- Who is accountable when unchecked AI output causes harm?
- Can people keep up with checking as the amount of AI output grows, and what does careful review actually cost?
- How well do watermarks and content credentials survive editing, and what about content from generators that don't use them?

## Reports

Newest first.

| Date | Report | Tool | Model | Status |
|---|---|---|---|---|
| 2026-12-21 | [AI Trust and Verification Report Dec 2026](AI-Trust-and-Verification-Report-Dec-2026.md) | Claude Code /deep-research | `claude-opus-5-5` | Unreviewed |
