| Field | Value |
|---|---|
| **Topic** | [Model Distillation](Model-Distillation.md) |
| **Date** | 2026-12-16 |
| **Tool** | Claude Code /deep-research |
| **Model** | `claude-opus-5-5` |
| **Status** | Unreviewed |
| **Reviewed by** | None yet |

## Prompt

> Research model distillation in AI: training a smaller student model on the predictions and responses of a larger teacher model. Explain how it works in plain language and why it makes models cheaper to run. Document which companies use it and for which products, how much quality is lost against how much cost is saved, and the limits of the technique. Cover the controversy over distilling a competitor's model without permission: the allegations made, what terms of service and the law say, and how model providers try to detect or block it.

## Summary

Distillation trains a small model to copy a large one so it is cheaper to serve, and Google, Meta, DeepSeek and Hugging Face all document using it in shipped models. How much quality is lost depends on student size: DistilBERT keeps 97% of BERT's score at 40% fewer parameters, and DeepSeek's 32B student keeps 83 to 97% of R1's benchmark scores, but its 1.5B student falls much further. Students tend to copy style more than accuracy, and they can inherit the teacher's hallucinations. On distilling competitors, only Anthropic's February 2026 allegation against three Chinese labs passed the full check; claims about terms of service, the law and detection were taken from sources without the three-agent check. Almost all quality and cost figures come from the vendors themselves.

## Report

### Model distillation: research report

The research searched 6 angles and fetched 24 sources, which produced 106 claims. The 25 most important claims were each checked by three independent agents: 23 held up and 2 were rejected. The other 81 were not put through that check, and that includes nearly everything on terms of service, law and detection. Read the last two sections before relying on the competitor part.

#### How it works, in plain language

A large "teacher" model answers a lot of questions. A small "student" model is trained to give the same answers. In the original 2015 method ([Hinton, Vinyals and Dean](https://arxiv.org/abs/1503.02531)), the student learns more than the teacher's top answer: it learns how likely the teacher thought every answer was, including the wrong ones. Those near-misses carry a lot of information. Modern LLM recipes do the same thing one token at a time. [PyTorch's torchtune](https://pytorch.org/blog/llama-into-torchtune/), for example, mixes ordinary training with a loss that pulls the student's word probabilities toward the teacher's, and this needs both models to share a tokenizer.

A lot of LLM distillation never sees the teacher's probabilities at all. It just fine-tunes the student on text the teacher wrote. That is the only kind you can do through someone else's API, which is why it sits at the centre of the competitor dispute.

**Why it's cheaper:** you pay to run the big model once, to produce training data. After that, every user request runs on the small model. Saving serving cost was the stated reason from the start. In Google's 2015 voice-search test, one distilled model nearly matched a 10-model ensemble: 60.8% against 61.1% frame accuracy, with the same 10.7% word error rate, at about a tenth of the compute ([Hinton et al.](https://arxiv.org/abs/1503.02531)).

#### Who uses it, and for what

| Company | Product | What's documented |
|---|---|---|
| Google | Gemini 1.5 Flash | Distilled from 1.5 Pro and pitched as "more cost-efficient to serve." Google published no figures ([Google I/O 2024](https://blog.google/technology/ai/google-gemini-update-flash-ai-assistant-io-2024/)). |
| Meta | Llama 3.2 1B and 3B | Pruned from Llama 3.1 8B, then trained on the outputs of the 8B and 70B models to win back the quality lost in pruning ([Meta](https://ai.meta.com/blog/llama-3-2-connect-2024-vision-edge-mobile-devices/)). |
| DeepSeek | R1-Distill, 1.5B to 70B | Qwen and Llama base models fine-tuned on about 800k samples made with R1 (671B parameters, 37B active). No RL stage ([DeepSeek-R1 model card](https://huggingface.co/deepseek-ai/DeepSeek-R1)). |
| Hugging Face | DistilBERT | BERT distilled during pre-training ([DistilBERT paper](https://arxiv.org/abs/1910.01108)). |

#### How much quality you lose for how much you save

- **DistilBERT:** 40% smaller (66M parameters against 110M) and about 60% faster. It keeps 97% of BERT's average GLUE score (about 77.0 against 79.5) ([DistilBERT paper](https://arxiv.org/abs/1910.01108)).
- **DeepSeek, 32B student:** keeps roughly 83 to 97% of R1's scores. AIME is 72.6 against 79.8, MATH-500 94.3 against 97.3, and Codeforces 1691 against 2029.
- **DeepSeek, 1.5B student:** drops much further. AIME falls to 28.9 and Codeforces to 954, though MATH-500 holds at 83.9.
- **Size isn't the only factor.** The 70B Llama-based student scores below the 32B Qwen-based one on AIME and Codeforces.
- **Distilling can beat training the small model directly.** On the same 32B base, distilling from R1 beat more than 10,000 steps of RL on every benchmark reported, for example AIME 72.6 against 47.0. DeepSeek notes this needed a strong teacher to exist first ([DeepSeek-R1 paper](https://arxiv.org/abs/2501.12948)).
- **The gains can also be marginal.** In [PyTorch's test](https://pytorch.org/blog/llama-into-torchtune/), distilling Llama 3.1 8B into the 1B model raised hellaswag from 0.606 to only 0.616, against the teacher's 0.795.
- **Cost:** no verified source gives a real price comparison, such as dollars per million tokens for Flash against Pro. The cost side of this report rests on parameter counts and on what the vendors themselves say.

#### Limits of the technique

- **It copies style more than substance.** In a 2023 Berkeley study, models trained on ChatGPT's answers looked competitive to human raters. On targeted tests, they closed "little to none" of the gap to ChatGPT. Later distillation of reasoning traces at large scale, as with R1, transfers much more ([The False Promise of Imitating Proprietary LLMs](https://arxiv.org/abs/2305.15717)).
- **Very small students struggle with long reasoning.** Students of about 3B parameters or fewer often learn better from short reasoning chains than from long ones. The paper's authors call this the "learnability gap" ([Small Models Struggle to Learn from Strong Reasoners](https://arxiv.org/abs/2502.12143)). This is hard to square with DeepSeek's 1.5B result, and the research doesn't resolve it.
- **Students inherit the teacher's hallucinations.** They reproduce the teacher's wrong answers and grow more confident in them as training goes on. This is low confidence: the only source is a [NeurIPS 2026 workshop abstract](https://neurips.cc/virtual/2026/172370). A stronger version of the claim, that hallucination detection falls to near chance, was voted down 1-2.

#### The competitor controversy

**Verified:** On 23 February 2026, Anthropic alleged that DeepSeek, Moonshot AI and MiniMax made more than 16 million exchanges with Claude through about 24,000 fraudulent accounts. By lab, that is MiniMax over 13M, Moonshot over 3.4M and DeepSeek over 150k. These are Anthropic's own numbers. No response from the three labs was found ([Anthropic, "Detecting and preventing distillation attacks"](https://anthropic.com/news/detecting-and-preventing-distillation-attacks)).

**Pulled from sources but not put through the three-agent check** **[unverified]**: each source below was opened when this page was published; see Sources and Review notes.

- **OpenAI on DeepSeek:** in January 2025, OpenAI said it was "reviewing indications" that DeepSeek may have distilled its models ([NBC News](https://www.nbcnews.com/tech/tech-news/openai-says-deepseek-may-inapproriately-used-data-rcna189872)).
- **Google:** its Threat Intelligence Group said it detected and blocked a campaign of more than 100,000 prompts aimed at copying Gemini's reasoning ([The Register](https://www.theregister.com/2026/02/14/ai_risk_distillation_attacks/), [CSO Online](https://www.csoonline.com/article/4132098/google-fears-massive-attempt-to-clone-gemini-ai-through-model-extraction.html), February 2026).
- **A larger Anthropic allegation:** Anthropic tied a campaign to an actor linked to Alibaba, at 151M exchanges between May and July 2026 from more than 3,500 accounts ([The Hacker News](https://thehackernews.com/2026/09/anthropic-says-seven-china-based-ai.html), September 2026).
- **Anthropic's defences:** Anthropic says its measures cut the data distillers harvested by about 90 to 99%. The measures it names are summarising the model's reasoning, classifiers, rate limits, access restrictions and bans ([Anthropic, distillation defenses](https://anthropic.com/research/distillation-defenses), October 2026).
- **The law:** one law firm's analysis says US copyright likely gives little or no protection against distillation, because AI output generally can't be copyrighted. That would leave contracts, meaning terms of service, as the main tool ([Fenwick, 2025](https://www.fenwick.com/insights/publications/deepseek-model-distillation-and-the-future-of-ai-ip-protection); [Monash Lens, 2026](https://lens.monash.edu/ai-distillation-and-the-law-why-learning-from-claude-or-gpt-may-not-be-copyright-infringement/)).

#### What's missing

- **Terms of service, law and detection:** no claims about what the terms actually say, the legal position, or how providers detect or block distillation were verified. Those three parts of the question are unanswered, not weakly answered.
- **Vendor-run results:** most of the quality numbers come from the companies that built the models, on a small number of benchmarks, and nobody has reproduced them independently.
- **Age of the examples:** the DistilBERT, voice-search and imitation results are from 2015 to 2023. They show the principle, but they aren't typical of distilling frontier models today.

## Sources

| Source | Checked | Notes |
|---|---|---|
| [Hinton, Vinyals and Dean](https://arxiv.org/abs/1503.02531) | Yes | Soft targets at high temperature, temperature 1 after training, adding a true-label loss helps, ensembles "too computationally expensive" to deploy; Table 1: 58.9%/10.9%, 61.1%/10.7%, 60.8%/10.7%. |
| [PyTorch's torchtune](https://pytorch.org/blog/llama-into-torchtune/) | Yes | Cross-entropy plus forward KL, KD ratio 0.5 by default, shared tokenizer required; the Llama 3.2 logits sentence; Table 2: hellaswag 0.6064 to 0.6157, teacher 0.7951. |
| [Google I/O 2024](https://blog.google/technology/ai/google-gemini-update-flash-ai-assistant-io-2024/) | Yes | Flash "trained by 1.5 Pro through a process called distillation", "more cost-efficient to serve"; no figures. |
| [Meta](https://ai.meta.com/blog/llama-3-2-connect-2024-vision-edge-mobile-devices/) | Yes | Structured pruning from Llama 3.1 8B, then 8B and 70B logits used as token-level targets in pre-training to recover performance. |
| [DeepSeek-R1 model card](https://huggingface.co/deepseek-ai/DeepSeek-R1) | Yes | 671B total / 37B active; distill sizes and bases; R1 79.8/97.3/71.5/65.9/2029, Distill-Qwen-32B 72.6/94.3/62.1/57.2/1691, Distill-Qwen-1.5B 28.9/83.9/33.8/16.9/954; Distill-Llama-70B AIME 70.0 and Codeforces 1633, both below Qwen-32B. |
| [DistilBERT paper](https://arxiv.org/abs/1910.01108) | Yes | 40% smaller, 97% retained, "60% faster"; 66M vs 110M parameters; GLUE 77.0 vs 79.5; 71% faster on iPhone 7 Plus. |
| [DeepSeek-R1 paper](https://arxiv.org/abs/2501.12948) | Yes | Checked in v1 (Sections 2.4 and 4.1): distills fine-tuned on "800k samples curated with DeepSeek-R1", SFT only; RL on Qwen-32B "over 10K steps"; Table 6 R1-Zero-Qwen-32B 47.0/91.6/55.0/40.2 vs distill 72.6/94.3/62.1/57.2; "economical and effective". |
| [The False Promise of Imitating Proprietary LLMs](https://arxiv.org/abs/2305.15717) | Yes | Crowd workers rate outputs "competitive with ChatGPT"; "little to none of the gap"; "style but not its factuality". |
| [Small Models Struggle to Learn from Strong Reasoners](https://arxiv.org/abs/2502.12143) | Yes | Models of 3B parameters or fewer don't consistently benefit from long chain-of-thought; better on shorter chains; "Small Model Learnability Gap"; Mix Distillation. |
| [NeurIPS 2026 workshop abstract](https://neurips.cc/virtual/2026/172370) | Yes | Workshop poster abstract: students "reproduce hallucinated teacher targets while becoming more certain of them"; four teacher-student pairs on SimpleQA. |
| [Anthropic, "Detecting and preventing distillation attacks"](https://anthropic.com/news/detecting-and-preventing-distillation-attacks) | Yes | Feb 23, 2026: DeepSeek, Moonshot and MiniMax; over 16 million exchanges through about 24,000 fraudulent accounts; over 13M, 3.4M and 150,000 by lab; says the campaigns broke its terms of service and regional access restrictions. |
| [NBC News](https://www.nbcnews.com/tech/tech-news/openai-says-deepseek-may-inapproriately-used-data-rcna189872) | Yes | Jan 29, 2025: OpenAI "reviewing indications that DeepSeek may have inappropriately distilled our models"; not accusing DeepSeek of a security breach. |
| [The Register](https://www.theregister.com/2026/02/14/ai_risk_distillation_attacks/) | No | Redirects to a different host (tollbit.theregister.com); not read. CSO Online covers the same claim. |
| [CSO Online](https://www.csoonline.com/article/4132098/google-fears-massive-attempt-to-clone-gemini-ai-through-model-extraction.html) | Yes | Feb 13, 2026: Google "detected and blocked a campaign involving more than 100,000 prompts" aimed at Gemini's reasoning; caught "in real time"; protected internal reasoning traces. |
| [The Hacker News](https://thehackernews.com/2026/09/anthropic-says-seven-china-based-ai.html) | Yes | Sep 11, 2026: GTG-16005, Alibaba-affiliated operators, 151 million exchanges May to July 2026, more than 3,500 fraudulent accounts, peak about 3 million a day, "largest distillation attack we have ever measured". |
| [Anthropic, distillation defenses](https://anthropic.com/research/distillation-defenses) | Yes | Oct 12, 2026: data harvested cut by "around 90 to 99%" on early evidence; reasoning summaries, limits on where reasoning can go, a two-stage classifier, stricter usage limits, account bans. |
| [Fenwick, 2025](https://www.fenwick.com/insights/publications/deepseek-model-distillation-and-the-future-of-ai-ip-protection) | Yes | Feb 3, 2025: copyright "unlikely to offer meaningful protection—if any"; distillation "would likely be a breach of Terms of Service" but remedies are an open question. |
| [Monash Lens, 2026](https://lens.monash.edu/ai-distillation-and-the-law-why-learning-from-claude-or-gpt-may-not-be-copyright-infringement/) | Yes | Mar 16, 2026: training on outputs "does not infringe copyright, at least under traditional doctrine"; contract is "the real battleground" but "a contingent shield". |

## Review notes

Every source was opened except The Register, which redirects to another host. Some wording in the report doesn't match its source:

- **Hinton et al., compute:** the paper never states "about a tenth of the compute". It is implied by one model replacing ten of the same size. The Table 1 frame accuracies are on the development set.
- **DistilBERT, speed:** "60% faster" is the paper's own phrasing. Its Table 3 (668 s to 410 s) works out to about 39% less inference time.
- **torchtune:** the teacher in Table 2 is a LoRA fine-tuned 8B, and the dataset is alpaca_cleaned.
- **DeepSeek:** the 1.5B and 7B distills are built on Qwen2.5-Math, not plain Qwen2.5. The paper's caveat is that going "beyond the boundaries of intelligence" may need more powerful base models and larger-scale RL, not "beyond the teacher".
- **The Hacker News:** the article says "Alibaba-affiliated operators", not one actor. Its headline says seven China-based labs, but the body lists seven campaigns since February 2026, one of them a purchase of transcripts.
- **Anthropic defenses:** the post says "stricter usage limits", not rate limits, and describes controls on where reasoning transcripts can go rather than general access restrictions. The February post does not mention bans.
- **Terms of service:** NBC's line that distillation "is often prohibited in LLMs' terms of service" is the reporters' own, not OpenAI's. Anthropic's February post does say the campaigns broke its terms.
- **Fenwick:** it says a terms-of-service breach is likely but that remedies are uncertain. It also covers the CFAA (Van Buren limits it), trespass to chattels and patents, which it calls a possible "silver bullet". It does not discuss trade secrets.
- **Rejected claims:** the research process rejected two claims 1-2: that the 7B R1 distill beat QwQ-32B-Preview on AIME, and that hallucination detection falls to near chance after distillation. The report uses neither.
