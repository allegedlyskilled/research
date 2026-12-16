Model distillation trains a smaller student model on the outputs of a larger teacher model, so it can be served more cheaply. This topic covers how distillation works, which companies use it and for which products, how much quality is traded for lower serving cost, the limits of the technique, and the dispute over distilling a competitor's model without permission.

## Key points

- Google (Gemini 1.5 Flash), Meta (Llama 3.2 1B and 3B), DeepSeek (R1-Distill) and Hugging Face (DistilBERT) document distilling their smaller models from larger ones. ([Model Distillation Report Dec 2026](Model-Distillation-Report-Dec-2026.md))
- Quality lost grows as the student shrinks: DeepSeek's 32B student keeps 83 to 97% of R1's benchmark scores, while its 1.5B student falls much further. Nearly all such figures are the vendors' own. ([Model Distillation Report Dec 2026](Model-Distillation-Report-Dec-2026.md))
- Imitation copies a teacher's style more readily than its accuracy, and students can inherit the teacher's hallucinations with more confidence. ([Model Distillation Report Dec 2026](Model-Distillation-Report-Dec-2026.md))
- Anthropic alleged in February 2026 that DeepSeek, Moonshot AI and MiniMax made over 16 million exchanges with Claude through about 24,000 fraudulent accounts to distill it. ([Model Distillation Report Dec 2026](Model-Distillation-Report-Dec-2026.md))
- Legal commentary finds copyright gives little protection against distillation, leaving terms of service as the main tool, with uncertain remedies. ([Model Distillation Report Dec 2026](Model-Distillation-Report-Dec-2026.md))

## Open questions

- What do major providers' terms of service prohibit about training on their outputs, and has any court ruled on distilling a competitor's model through its API?
- How well do detection methods such as traffic fingerprinting, account-cluster detection and reasoning summarisation work against operators running thousands of accounts?
- How much does distillation cut serving cost per token for production pairs such as Gemini Pro to Flash, measured independently rather than by the vendor?
- Why do some studies find small students can't learn from long reasoning traces while DeepSeek's 1.5B student gained a lot from them?

## Reports

Newest first.

| Date | Report | Tool | Model | Status |
|---|---|---|---|---|
| 2026-12-16 | [Model Distillation Report Dec 2026](Model-Distillation-Report-Dec-2026.md) | Claude Code /deep-research | `claude-opus-5-5` | Unreviewed |
