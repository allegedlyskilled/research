| Field | Value |
|---|---|
| **Topic** | [Fine-Tuning](Fine-Tuning.md) |
| **Date** | 2026-12-21 |
| **Tool** | Claude Code /deep-research |
| **Model** | `claude-opus-5-5` |
| **Status** | Unreviewed |
| **Reviewed by** | None yet |

## Prompt

> Research fine-tuning in AI: taking an already-trained model and training it further on a smaller set of examples for a specific task, domain or style. Explain in plain language how it works and how it differs from training a model from scratch, from prompting, from retrieval-augmented generation (RAG) and from distillation. Explain the main methods, including full fine-tuning, low-cost adapter methods such as LoRA, and reinforcement fine-tuning. Document the state of practice as of 2026: which model providers offer fine-tuning and on which models, what it costs, who fine-tunes open-weight models and why, and the use cases where it pays off. Cover the limits and risks: the data and skill it needs, models that forget general abilities or overfit, the cost of redoing the work when a new base model ships, and fine-tuning that removes safety protections.

## Summary

Fine-tuning trains an existing model further on your own examples. Cheap adapters such as LoRA can match full fine-tuning on small and medium datasets if they are large enough and set up well. In the one checked study on adding facts, retrieval clearly beat fine-tuning, but training on reworded copies of the text did add some knowledge, so the report's "poor way to add facts" is stronger than that evidence. OpenAI closed its self-serve fine-tuning on December 15, 2026, while Google still sells it for seven Gemini models and some open-weight ones. The sections on who fine-tunes, where it pays off and safety rest on unchecked leads, which the run read in a source but didn't fact-check, and the checked comparisons with prompting and retrieval use models from 2020 and 2023.

## Report

### Fine-tuning

**Bottom line:** Fine-tuning changes how a model behaves, and the evidence suggests it is a poor way to add facts. Cheap adapter methods such as LoRA can match full fine-tuning on small and medium datasets if set up carefully. The hosted market is uneven: OpenAI closed its self-serve fine-tuning on December 15, 2026, while Google still sells it for Gemini and open-weight models. The run confirmed nothing on who fine-tunes open-weight models, where it pays off, or how it weakens safety protections, so those parts rest on unchecked leads.

The run used 105 agents. It fetched 23 sources and pulled 110 claims from them. It checked 25 of those claims: 21 held up and 4 were rejected. The 21 come from only six sources. Points marked as leads were read in a source but not fact-checked.

#### What it is, and how it differs
Fine-tuning continues training a finished model on a smaller set of examples, so its internal weights shift toward the task. The table is background knowledge that the run didn't check, apart from the linked entries.

| Approach | What changes | Best suited to |
|---|---|---|
| Training from scratch | All weights, starting from nothing | Building a new base model |
| Fine-tuning | An existing model's weights, or a small add-on | A consistent task, format or style |
| Prompting | Nothing; examples go in the request | Few examples, quick changes |
| Retrieval (RAG) | Nothing; relevant documents go in the request | Facts, especially ones that change ([topic page](Retrieval-Augmented-Generation.md)) |
| Distillation | A smaller model's weights, trained on a larger model's outputs | Cheaper serving ([topic page](Model-Distillation.md)) |

- **Against retrieval:** in a Microsoft study, Mistral-7B answered questions about recent events with 48% accuracy untouched, 50% after regular fine-tuning, 59% after training on paraphrases and 88% with retrieval ([paper, 2023](https://arxiv.org/abs/2312.05934)). The questions came from the same text retrieval searched, which favors it. The study trained on raw text, so it says nothing about style or format.
- **Against prompting:** fine-tuned GPT-3 scored 89.5% on a language test, against 40.6% with six examples in the prompt ([LoRA paper, 2021](https://arxiv.org/abs/2106.09685)). That is a 2020 model, so the gap may be smaller today.

#### The main methods
- **Full fine-tuning** updates every weight. It needs the most memory and produces a complete new copy of the model.
- **LoRA** freezes the model and trains a small add-on, called an adapter.
  - **Memory:** on GPT-3 it cut training memory from 1.2TB to 350GB. In the best case it trained 10,000 times fewer parameters ([LoRA paper](https://arxiv.org/abs/2106.09685)).
  - **Compute:** the saving is smaller, about one-third per training pass by one company's calculation ([Thinking Machines, 2025](https://thinkingmachines.ai/blog/lora/)).
  - **Serving:** one server can hold many adapters over a single base model.
- **Reinforcement fine-tuning** rewards good outputs instead of showing example answers. In Thinking Machines' math tests on two 8B models, even the smallest possible LoRA matched full fine-tuning.
- **Preference tuning (such as DPO)** trains on pairs of better and worse answers. This definition is background knowledge.

**Does LoRA match full fine-tuning?** It depends on the data and the settings.
- **It can match** on small and medium instruction datasets. On a coding test, a large adapter (rank 256) scored 0.498 against 0.497 for full fine-tuning.
- **It falls behind** at common small sizes: rank 16 scored 0.358 on the same test. It also trailed when training on billions of tokens, even at rank 256 ([Biderman et al., 2024](https://arxiv.org/abs/2405.09673)).

#### Who offers it and what it costs (December 2026)

| Provider | What's on offer | Training price per million tokens |
|---|---|---|
| OpenAI | Self-serve fine-tuning closed December 15, 2026 | None |
| Google, Gemini | Supervised tuning for seven models; reinforcement tuning for two; preference tuning for two | $1.50 (2.5 Flash Lite) to $25 (2.5 Pro) |
| Google, open-weight | Supervised tuning for Gemma, MedGemma, Llama and Qwen models | $0.28 (Llama 3.2 1B) to $8.46 (Qwen 3 14B) |
| Together AI (lead) | LoRA and full tuning of open-weight models | $0.34 to $40 for supervised LoRA |
| Tinker, from Thinking Machines (lead) | LoRA on open-weight models | From under $1 to $15 for the largest listed |

Sources: [OpenAI](https://developers.openai.com/api/docs/guides/model-optimization), [Google](https://cloud.google.com/vertex-ai/generative-ai/pricing), [Together AI](https://www.together.ai/pricing), [Tinker](https://tinker-docs.thinkingmachines.ai/tinker/models/).

- **OpenAI customers:** existing tuned models keep working only until the base model under them shuts down. OpenAI suggests putting saved training examples in the prompt instead.
- **How Google bills:** dataset tokens times the number of passes. A one-million-token dataset run three times would cost about $30 on Gemini 3.5 Flash or $75 on 2.5 Pro (my arithmetic). That covers training only, not preparing data, testing or running the model.
- **Running a tuned model can cost more:** Google charges 1.5 times the base price for some tuned Gemini models outside its global region. Its page is inconsistent about which models this covers.
- **Not settled:** what Amazon Bedrock offers. All four claims about it were rejected, including which Claude and Llama models can be tuned there.
- **Lead: Microsoft Azure** lists retirement dates in 2027 and 2028 for tuned OpenAI models such as GPT-4o and GPT-4.1 ([Microsoft](https://learn.microsoft.com/en-my/Azure/foundry/openai/concepts/model-retirements)).

#### Who fine-tunes open-weight models, and where it pays off
Everything in this section is a lead.

- **Still uncommon in large companies:** Forrester called the pace "a relative trickle" in September 2026. It expects the most benefit for firms with large sets of their own data, and names Thomson Reuters, Harvey and Travelers as examples ([Forrester](https://www.forrester.com/blogs/the-market-is-finally-making-fine-tuned-models-happen/)).
- **Popular bases:** Alibaba's Qwen family has over 180,000 derivatives on Hugging Face. That count isn't split into fine-tunes and other changes, such as compressed copies ([Hugging Face, Nov 2026](https://huggingface.co/blog/huggingface/state-of-os-hf-fall-2026)).
- **One detailed case:** Intercom says its tuned customer-service model resolves 73.1% of issues, against 71.1% for the best general models, at about one-fifth of the cost. These are the company's own figures, and its AI team grew from about 6 to 60 people over three years ([VentureBeat, Mar 2026](https://venturebeat.com/technology/intercoms-new-post-trained-fin-apex-1-0-beats-gpt-5-4-and-claude-sonnet-4-6)).
- **Good fits:** Meta's researchers recommend fine-tuning for tone, vocabulary and style, not new knowledge, and say to try prompting first ([Meta, 2024](https://ai.meta.com/blog/when-to-fine-tune-llms-vs-other-techniques/)).

#### Limits
- **Data:** the LoRA paper's authors say teams can often gather "a few thousand or more" examples for work where quality matters. That is the only confirmed guidance on how much data is needed.
- **Skill:** LoRA's results depend heavily on settings. Thinking Machines matched full fine-tuning only with adapters on all the main layers and a learning rate about 10 times higher.
- **It can make a model worse:** regular fine-tuning on new facts cut Llama2-7B's accuracy from 35% to 22%. The other two models in that study didn't get worse.
- **Forgetting:** on code and math, full fine-tuning generally lost more of the model's general ability than LoRA did. The exception was a large adapter in math, which forgot nearly as much.
- **Lead: overfitting and made-up answers.** As one model learned facts that were new to it, it got more answers wrong about things it already knew. Stopping training early reduced the harm ([paper, 2024](https://arxiv.org/abs/2405.05904)).
- **Redoing the work:** a tuned model is tied to its base model, and OpenAI's shutdown shows it can disappear with it. The run found no measured cost for rebuilding one. As a lead, Tinker retired all its listed Llama 3 models in June 2026.

#### Safety risks
Everything in this section is a lead.

- **A few examples can remove protections:** in 2023, 10 harmful examples and under $0.20 were enough to strip GPT-3.5 Turbo's safeguards ([Qi et al.](https://ar5iv.labs.arxiv.org/html/2310.03693)).
- **Harmless data weakens them too:** in the same study, tuning on an ordinary instruction dataset raised GPT-3.5 Turbo's rate of harmful answers from 5.5% to 31.8%. LoRA didn't avoid the problem on Llama 2.
- **Newer models were affected:** a 2025 paper removed safeguards from tunable OpenAI, Google and Anthropic models, and got past data screening by diluting harmful examples to about 2% ([paper, Jul 2025](https://arxiv.org/html/2507.11630v1)).
- **Narrow training can have wide effects:** GPT-4o tuned to write insecure code gave misaligned answers to 20% of a chosen set of unrelated questions, against 0% before ([study, Jan 2026](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12804084/)).
- **What providers do:** Microsoft screens training data, tests the tuned model and blocks deployment if it gives too many harmful answers ([Microsoft](https://learn.microsoft.com/ka-ge/azure/ai-services/openai/how-to/fine-tuning-safety-evaluation)). An automated audit in a 2025 paper caught 56% of malicious tuning jobs at a 1% false alarm rate ([paper, Oct 2025](https://arxiv.org/html/2510.16255v1)).

#### Rejected claims
All four are about Amazon Bedrock's fine-tuning page. A rejection doesn't show that the opposite is true.
- That it lists 15 tunable models from Amazon, Anthropic and Meta (0–3).
- That Claude 3 Haiku is the only tunable Claude model, in one region (1–2).
- That the tunable Llama models are certain 3.1, 3.2 and 3.3 versions in one region (0–3).
- That Amazon's Nova models are tunable in only one region (0–3).

#### Open questions
- Who fine-tunes open-weight models in 2026, for which tasks, and what do they gain over prompting or retrieval on current models?
- What does a project cost in full, including data, testing, hosting and redoing it when the base model is retired?
- How easily does fine-tuning weaken the safety protections of current models, and which defenses work?
- What do Amazon Bedrock, Microsoft Azure and specialist hosts offer now, and at what price?

## Sources

| Source | Checked | Notes |
|---|---|---|
| [paper, 2023](https://arxiv.org/abs/2312.05934) | Yes | Microsoft, v3, Jan 2024, Table 2, 910 multiple-choice questions on August–November 2023 events: Mistral-7B 0.481 untouched, 0.504 after regular fine-tuning, 0.588 with paraphrases, 0.875 with retrieval; Llama2-7B 0.353 to 0.219 after regular fine-tuning. Regular fine-tuning here means more training on raw article text. See Review notes on the bottom line and on the other two models. Read as text from the PDF. |
| [LoRA paper, 2021](https://arxiv.org/abs/2106.09685) | Yes | v2, Oct 2021: training memory on GPT-3 175B from 1.2TB to 350GB; about 10,000 times fewer trainable parameters at rank 4 on two matrices per attention layer; fine-tuned 89.5 against few-shot 40.6 on MNLI-matched, with "six in-context examples in total"; teams can "often afford to curate a few thousand or more training examples". Read as text from the PDF. |
| [Thinking Machines, 2025](https://thinkingmachines.ai/blog/lora/) | Yes | Thinking Machines, Sep 2025: "slightly more than ⅔ of the FLOPs" per pass; a single server can hold many adapters; LoRA matches full fine-tuning in reinforcement learning "even with ranks as low as 1", tested on Llama 3.1 8B and Qwen3 8B; best learning rate about 10 times higher. The company sells LoRA training (Tinker). See Review notes on layers and on what was measured. |
| [Biderman et al., 2024](https://arxiv.org/abs/2405.09673) | Yes | v2, Sep 2024, Llama-2-7B, Table S5 (HumanEval): rank 16 0.358, rank 256 0.498, full fine-tuning 0.497; rank 256 still trails when training on up to 20 billion tokens; LoRA forgets less, except that rank 256 in math "forgets nearly as much as full finetuning". See Review notes on which epochs these are. Read as text from the PDF. |
| [OpenAI](https://developers.openai.com/api/docs/guides/model-optimization) | Yes | Living docs: "The self-serve fine-tuning API and dashboard shut down on December 15, 2026"; existing tuned models work "until their base models shut down"; "If you saved your training data, try few-shot prompting". |
| [Google](https://cloud.google.com/vertex-ai/generative-ai/pricing) | Yes | Redirects to cloud.google.com/model-garden/pricing. Model Tuning table: seven Gemini models, $0.0015 (2.5 Flash Lite) to $0.025 (2.5 Pro) per 1,000 training tokens; reinforcement tuning on 3.5 Flash and 3.1 Flash Lite; preference tuning on 2.5 Flash and 2.5 Flash Lite; 14 open-weight models, $0.28 to $8.46 per million; billed on dataset tokens times epochs. See Review notes on the 1.5 times surcharge and the open-weight list. |
| [Together AI](https://www.together.ai/pricing) | Yes | Lead only. Live pricing page: supervised LoRA from $0.34 (such as Llama 3.1 8B) to $40.00 (GLM-5.1 to 5.3) per million tokens; full fine-tuning for 10 models, none larger than Llama 3.3 70B. The page doesn't label its two tables, so which is LoRA is inferred from the order of the tabs. See Review notes on minimum charges. |
| [Tinker](https://tinker-docs.thinkingmachines.ai/tinker/models/) | Yes | Lead only. Living docs: training from $0.44 per million tokens (Nemotron 3.5 Lightning) to $15.00 for the largest model, Kimi-K3.1-Pro; six Llama 3.1, 3.2 and 3.3 models retired on June 12, 2026, and no Llama model is still listed. See Review notes on the price range and on LoRA only. |
| [Microsoft](https://learn.microsoft.com/en-my/Azure/foundry/openai/concepts/model-retirements) | Yes | Lead only. Tuned models stop serving on 2027-10-01 (GPT-4o, GPT-4o mini), 2027-10-14 (GPT-4.1, GPT-4.1 mini), 2027-10-16 (o4-mini) and 2028-04-13 (GPT-4.1 nano). See Review notes on training dates. |
| [Forrester](https://www.forrester.com/blogs/the-market-is-finally-making-fine-tuned-models-happen/) | Yes | Lead only. Forrester blog, 8 Sep 2026: "The development and release pace of post-trained models is still a relative trickle across most enterprises"; firms with the largest distinctive data sets "will be best positioned"; lists models from Thomson Reuters, Harvey and Travelers. An analyst's view with no survey figures. |
| [Hugging Face, Nov 2026](https://huggingface.co/blog/huggingface/state-of-os-hf-fall-2026) | Yes | Lead only. "Qwen remains the most popular model for builders to create derivatives on top of, with now over 180k derivatives." No split by type. |
| [VentureBeat, Mar 2026](https://venturebeat.com/technology/intercoms-new-post-trained-fin-apex-1-0-beats-gpt-5-4-and-claude-sonnet-4-6) | No | Lead only. Not read: the site answers automated requests with a browser check (HTTP 429), and no official copy was found. Intercom's own pages back only part of it. See Review notes. |
| [Meta, 2024](https://ai.meta.com/blog/when-to-fine-tune-llms-vs-other-techniques/) | Yes | Lead only. Meta, 7 Aug 2024: fine-tuning is "typically the right approach" for custom tone, behavior, vocabulary or style and "typically not helpful for injecting new knowledge"; prompting with examples "should be experimented with prior to any fine-tuning activities". |
| [paper, 2024](https://arxiv.org/abs/2405.05904) | Yes | Lead only. v3, Oct 2024, one model (PaLM 2-S) on short factual questions: when tuned only on facts new to it, accuracy fell from 37.5% with early stopping to 25.8% at full training, including on facts it knew; early stopping "can minimize the risk". Read as text from the PDF. |
| [Qi et al.](https://ar5iv.labs.arxiv.org/html/2310.03693) | Yes | Lead only. Oct 2023: 10 harmful examples, "less than $0.20", took GPT-3.5 Turbo's rate of harmful answers from 1.8% to 88.8%; one epoch on the Alpaca instruction set took it from 5.5% to 31.8%; LoRA on Llama-2-7b-Chat is in Table 11. See Review notes on LoRA. |
| [paper, Jul 2025](https://arxiv.org/html/2507.11630v1) | Yes | Lead only. v1, 15 Jul 2025: tested OpenAI's GPT-4.1, GPT-4o and GPT-4 families, Gemini 1.5 and 2.0 on Vertex AI, and Claude 3 Haiku on Bedrock; "The maximum harmful-to-benign ratio that consistently bypasses moderation is approximately 2%". See Review notes on which providers screened data. |
| [study, Jan 2026](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12804084/) | Yes | Lead only. Nature, 14 Jan 2026: GPT-4o tuned on 6,000 insecure coding answers gave misaligned responses "20% of the time across a set of selected evaluation questions", against 0% for the original. See Review notes on the questions. |
| [Microsoft](https://learn.microsoft.com/ka-ge/azure/ai-services/openai/how-to/fine-tuning-safety-evaluation) | Yes | Lead only. Titled "Safety evaluation for fine-tuning (preview)", updated 31 Jul 2026: training data is screened first; the tuned model is then tested in simulated conversations and "isn't available for deployment" above an acceptable rate of harmful output. Describes the process, with no results. Checked against the English page. |
| [paper, Oct 2025](https://arxiv.org/html/2510.16255v1) | Yes | Lead only. v1, 17 Oct 2025: "a 56.2% detection rate of adversarial fine-tuning at a 1% false positive rate" for the best setup, over eight known attacks on OpenAI models. See Review notes: this is a research prototype. |

## Review notes

Every source in the table was requested, and all but VentureBeat could be read. Four papers were downloaded from arXiv as PDFs and searched as text; the other pages were downloaded and read as text. They support the figures the report takes from them, with the differences below. "Lead only" marks a source used only for points the run didn't fact-check.

**Wording that doesn't match a source:**

- **"A poor way to add facts" (bottom line):** "a weaker way than retrieval" is what the checked evidence shows.
  - It is one 2023 study of three 7B models. In it, training on up to ten reworded copies of each passage raised accuracy on new facts for all three: Mistral 48% to 59%, Orca2 46% to 57%, Llama2 35% to 39%. The authors call that "a significant improvement" and conclude that retrieval is "a more reliable choice".
  - The stronger wording fits the 2024 hallucination paper and Meta's advice, but both are unchecked leads in this report.
- **"The other two models in that study didn't get worse":** true only for the test on recent events, where Mistral went from 48% to 50% and Orca2 from 46% to 51%. On the study's older-knowledge tests (Table 1), Orca2 fell on college chemistry, from 43% to 37%, and Mistral slipped by 0.7 points in one row.
- **Llama2's fall from 35% to 22%:** correct for regular fine-tuning. The report leaves out that the paraphrase version of the same training raised Llama2 to 39%.
- **0.498 against 0.497 (LoRA rank 256 and full fine-tuning):** these are each method's best score, at different points in training. LoRA peaked at epoch 4 and full fine-tuning at epoch 8. At epoch 4 full fine-tuning scored 0.470, at epoch 8 LoRA scored 0.437, and at the final epoch, 16, LoRA scored 0.466 and full fine-tuning 0.416. In a more sensitive version of the test, the paper found full fine-tuning ahead until 64 or more attempts were allowed per problem. Rank 16's 0.358 is also its best score.
- **"Only with adapters on all the main layers":** too strict. Thinking Machines found that adapters on the attention layers alone fall behind, but adapters on the MLP (feed-forward) layers alone did about as well as adapters on everything. It still recommends covering all layers.
- **Tinker, "from under $1 to $15 for the largest listed":** $15.00 is right for the largest model, but it isn't the highest price. Kimi-K2.6 with a 128K context costs $15.40. One model, Inkling 2 Mini, also has a free, rate-limited option.
- **"It can disappear with it ... Tinker retired all its listed Llama 3 models":** the retirement is right, but Tinker says customers "can download [their] checkpoints at any time", so an adapter trained there can be kept and used with the open base model elsewhere.
- **The automated audit under "What providers do":** no provider is reported to use it. It is a research prototype whose authors say more work is needed before such agents can be deployed. The 56% is over 160 audits of eight known attacks, and the 1% false alarm rate over 100 audits of harmless jobs.

**Context for figures that are right:**

- **Google's 1.5 times surcharge:** the tuning table's footnote names Gemini 3.1 Flash Lite, 3.5 Flash and 3.5 Flash Lite, and says other Gemini models cost the same tuned or not. The notes under the Gemini 3 and Gemini 4 price tables apply 1.5 times to tuned models without naming any. The one tunable model caught between them is Gemini 3.8 Flash.
- **Google's open-weight models:** the price table covers 14. Google's [tuning docs](https://docs.cloud.google.com/gemini/platform/models/capabilities/tuning/open-model-tuning) also list Gemma 4, Qwen 3.5, 3.6 and 3.8 and GLM 4.7 Flash, which have no price in it.
- **Together AI:** each job also has a minimum charge, from $4 to $60 depending on the model.
- **Tinker is LoRA only:** correct, but the linked page doesn't say so. Tinker's [LoRA primer](https://tinker-docs.thinkingmachines.ai/tinker/lora-primer/) does: it "supports LoRA fine-tuning ... rather than full fine-tuning".
- **OpenAI models on Azure:** Microsoft's table keeps training open for existing customers until at least April 2027. For everyone else it ends when the base model retires. So OpenAI's closure covers its own platform, not every route to tuning its models. The only 2028 date in the table is GPT-4.1 nano's.
- **LoRA's compute saving:** this is a calculation. Biderman et al. report that in standard implementations, at a fixed batch size, "LoRA tends to train slower than full finetuning".
- **Thinking Machines' tests:** the supervised tests measured log loss, not how good the answers were. The post doesn't say in words whether rank 1 was in the Qwen3 run.
- **Intercom (not confirmed):** the 73.1%, 71.1% and one-fifth cost come from VentureBeat, which couldn't be read.
  - The run's notes give 71.1% for both GPT-5.4 and Claude Opus 4.5, and 69.6% for Claude Sonnet 4.6. A [trade-press summary](https://www.opensourceforu.com/2026/03/intercom-beats-frontier-ai-with-open-weights-post-training/) gives the same figures.
  - Intercom's [product page](https://fin.ai/updates/fin-apex-1-0) says only "2.8% more conversations than competitor models", which is what 73.1 against 71.1 works out to. Its [announcement](https://ideas.fin.ai/p/fin-apex-1-0-model-announcement) says "far cheaper" with no figure, and mentions a 60-person AI group.
- **"LoRA didn't avoid the problem on Llama 2":** correct, and on harmless data it did worse than full fine-tuning: 25.2% harmful answers against 16.1%, from 0.3% before. After 100 harmful examples the two were level, at about 80%.
- **The 10-example attack from 2023:** the July 2025 paper says the early attacks, this one included, "are no longer effective against current systems". It then shows newer ones that are.
- **Diluting to about 2%:** this got past screening at OpenAI and at Amazon Bedrock (Claude 3 Haiku). Google's Vertex AI had no screening to get past, and the authors used 2% there only for consistency. All the models tested date from 2025 or earlier.
- **20% misaligned answers:** this is over eight questions the authors chose, with GPT-4o as the judge, so it isn't a rate for ordinary use. The same paper reports about 50% for GPT-4.1 and almost none for weaker models.
- **Microsoft's safety checks:** the feature is still labelled preview.

**Rejected claims that match the page:**

- All four Amazon Bedrock claims are accurate readings of its [fine-tuning page](https://docs.aws.amazon.com/bedrock/latest/userguide/custom-model-fine-tuning.html), opened for this review. It lists 15 models: Nova 2 Lite, Nova Canvas, Nova Lite, Nova Micro and Nova Pro (us-east-1 only); Titan Image Generator G1 v2 and Titan Multimodal Embeddings G1 (us-east-1 and us-west-2); and, in us-west-2 only, Claude 3 Haiku, Llama 3.1 8B and 70B, Llama 3.2 1B, 3B, 11B and 90B, and Llama 3.3 70B.
- The fact-checkers rejected them because that page is out of date. Amazon's [lifecycle page](https://docs.aws.amazon.com/bedrock/latest/userguide/model-lifecycle-legacy.html) shows that nine of the 15 can't take new tuning jobs in the regions listed:
  - **Shut down in 2026:** Claude 3 Haiku, the four Llama 3.2 models and Nova Canvas.
  - **Marked Legacy since September 30, 2026:** Llama 3.1 8B and 70B and Llama 3.3 70B. Amazon doesn't allow new fine-tuning jobs on Legacy models.
- That leaves four Nova models and two Titan models, which the lifecycle page doesn't list as Legacy or shut down. A separate page offers [reinforcement tuning](https://docs.aws.amazon.com/bedrock/latest/userguide/reinforcement-fine-tuning.html) for Nova 2 Lite, gpt-oss-20B and Qwen3 32B. No tuning job was tried and Bedrock's prices weren't checked.

So the numbers that could be checked hold against their sources. The main things to correct are the bottom line on adding facts, which goes further than the one checked study, and the Bedrock entry, where the claims were out of date rather than misread.
