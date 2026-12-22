Prompt injection is when text an AI system reads, such as a web page, email or file, contains instructions that take over its behaviour. This topic covers attacks, defences and how agents with tools change the risk.

## Key points

- A language model reads its instructions and the content it works on as one stream of text, so planted text can be followed as an order. The UK's NCSC wrote in December 2025 that prompt injection "may never be totally mitigated" the way SQL injection was, and should be treated as a residual risk to reduce. ([Dec 2026 report](Prompt-Injection-Report-Dec-2026.md))
- In an ICLR 2025 study of nine models from 2023 and 2024, none separated instructions from data well by default. Better prompts helped some models; fine-tuning raised separation but made the models less useful. ([Dec 2026 report](Prompt-Injection-Report-Dec-2026.md))
- EchoLeak (CVE-2025-32711) let one crafted email make Microsoft 365 Copilot send internal data out through an image link, with no click, past an injection classifier, a link filter and the browser's content security policy. Microsoft fixed it in May 2025 and reported no evidence of exploitation in the wild. ([Dec 2026 report](Prompt-Injection-Report-Dec-2026.md))
- In May 2025 Invariant Labs showed a planted issue in a public repository making an agent using GitHub's MCP server and Claude 4 Opus copy private repository data into a public pull request. Invariant said GitHub couldn't fix this with a server patch. ([Dec 2026 report](Prompt-Injection-Report-Dec-2026.md))
- OWASP's roundup for April to June 2026 lists injection flaws in coding agents, such as Comment and Control (disclosed April 2026) and fake Sentry error reports (June 2026, with a self-reported 85% success rate). It calls them research demonstrations or controlled tests, not confirmed criminal breaches. ([Dec 2026 report](Prompt-Injection-Report-Dec-2026.md))
- The NCSC, Microsoft, Invariant and the EchoLeak authors advise limiting what an agent can do, with fewer permissions and controls that don't depend on a model's judgement, over trying to catch every attack. No source checked measures how well these controls work. ([Dec 2026 report](Prompt-Injection-Report-Dec-2026.md))
- Published defences have failed against attacks written for them. In an October 2025 preprint with authors from OpenAI, Anthropic and Google DeepMind, adaptive attacks beat 12 defences against jailbreaks and injection, most with over 90% success. The report gives this as an unchecked lead; the paper was checked in review. ([Dec 2026 report](Prompt-Injection-Report-Dec-2026.md))
- The run confirmed almost nothing on liability or regulation. ([Dec 2026 report](Prompt-Injection-Report-Dec-2026.md))

## Open questions

- Which defences hold up against attacks written for them?
- How should permission systems for agents account for injected instructions?
- Who is liable when an injection succeeds: the model maker, the agent or tool vendor, the company that deployed it, or the user who approved the action?
- How well do human approval and sandboxing work, given how often users approve automatically?
- Can designs that keep untrusted data away from the planner stay useful across real tasks?
- Has an injection against an agent caused confirmed theft or financial loss in the wild?

## Reports

Newest first.

| Date | Report | Tool | Model | Status |
|---|---|---|---|---|
| 2026-12-21 | [Prompt Injection Report Dec 2026](Prompt-Injection-Report-Dec-2026.md) | Claude Code /deep-research | `claude-opus-5-5` | Unreviewed |
