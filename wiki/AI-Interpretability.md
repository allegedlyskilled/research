AI interpretability tries to work out what happens inside a trained model and how it reaches its answers. This topic covers why models can be built without being understood, the main methods for looking inside them, such as sparse autoencoders and circuit tracing, what those methods have found and what they still miss, the critics of the approach, and how interpretability is used in safety testing, audits and regulation.

## Key points

- Training sets the goal and the procedure, not how the model works inside, and a 2025 review by 29 researchers says understanding those mechanisms is not needed to build capable models. ([AI Interpretability Report Dec 2026](AI-Interpretability-Report-Dec-2026.md))
- Sparse autoencoders trained on Claude 3 Sonnet found millions of abstract features, many of them multilingual and multimodal, including safety-related ones for deception, power-seeking and sycophancy. A feature existing doesn't mean the model acts on it. ([AI Interpretability Report Dec 2026](AI-Interpretability-Report-Dec-2026.md))
- Circuit tracing showed Claude 3.5 Haiku taking internal steps and planning rhymes ahead, and showed that its own account of its reasoning can be false. ([AI Interpretability Report Dec 2026](AI-Interpretability-Report-Dec-2026.md))
- The methods give satisfying insight on about a quarter of prompts, and a prompt of a few dozen words takes a few hours of expert work. Their authors say they could miss safety-relevant computation in an audit. ([AI Interpretability Report Dec 2026](AI-Interpretability-Report-Dec-2026.md))
- Critics found that simple baselines match sparse autoencoders at probing, and that random baselines score about as well as trained ones on standard metrics. ([AI Interpretability Report Dec 2026](AI-Interpretability-Report-Dec-2026.md))
- Anthropic reports pre-release white-box audits of its own models since Claude Sonnet 4.5 in 2025. These rest on the lab's own pages and were checked only in review. ([AI Interpretability Report Dec 2026](AI-Interpretability-Report-Dec-2026.md))

## Open questions

- Do regulators or labs require interpretability evidence before a model is released or used for high-stakes decisions?
- Has interpretability caught real deception or hidden goals in a model, beyond cases planted for an experiment?
- Has automation in 2026 closed the gaps in coverage, faithfulness and expert effort that the 2024 and 2025 methods had?
- Is there a better alternative to sparse autoencoders for finding what a model represents?

## Reports

Newest first.

| Date | Report | Tool | Model | Status |
|---|---|---|---|---|
| 2026-12-16 | [AI Interpretability Report Dec 2026](AI-Interpretability-Report-Dec-2026.md) | Claude Code /deep-research | `claude-opus-5-5` | Unreviewed |
