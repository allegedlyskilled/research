| Field | Value |
|---|---|
| **Topic** | [Open-Weight Models](Open-Weight-Models.md) |
| **Date** | 2026-12-21 |
| **Tool** | Claude Code /deep-research |
| **Model** | `claude-opus-5-5` |
| **Status** | Unreviewed |
| **Reviewed by** | None yet |

## Prompt

> Research open-weight models: language models whose weights anyone can download and run on their own hardware. Explain in plain language what model weights are, and how open-weight differs from open source and from hosted models reached only through an API. Document which open-weight models exist as of December 2026: the leading model families, who makes them, their sizes, and where people get them. Document their licenses: what each allows and forbids for commercial use, modification and redistribution. Document how they compare with the best hosted models on quality, cost, privacy and control, including how large the quality gap is and whether it is closing. Document what it takes to run them: the hardware needed at laptop, single-server and company scale, the role of quantization, the main software for running models locally, and the option of paying a third party to host them. Cover why companies and governments choose them, and the safety and policy debates they raise, including removed safety protections and export controls.

## Summary

Open-weight models can be downloaded and run by anyone, but licenses differ: some are plain MIT, while Kimi K3 and Llama 4 put conditions on large companies. In the first half of 2026, one index put the best ones about four months behind the best hosted models, and a US government test put DeepSeek V4 Pro about eight months behind, with a small gap on math and a wide one on cybersecurity and abstract reasoning. The report leaves open whether the gap is closing. Most of the quality and price evidence is from April and May 2026, and models and prices have changed since. The sections on running the models and on safety and policy rest on unchecked leads, which the run read in a source but didn't fact-check.

## Report

### Open-weight models

**Bottom line:** Open-weight models can be downloaded and run by anyone, but their licenses vary, and some put conditions on large companies. In the first half of 2026, two independent estimates put the best ones about four and eight months behind the best hosted models. The gap was small on math and wide on cybersecurity and abstract reasoning. The evidence doesn't settle whether it is closing. The run confirmed nothing on hardware, self-hosting, safety or government policy, so those parts rest on unchecked leads.

The run used 107 agents. It fetched 25 sources and pulled 114 claims from them. It checked 25 of those claims: 23 held up and 2 were rejected. Most of the confirmed quality and price evidence dates from April and May 2026. Points marked as leads were read in a source but not fact-checked.

#### What open-weight means
- **Weights** are the numbers a model ends up with after training. They decide how it responds to input ([Open Source Initiative](https://opensource.org/ai/open-weights)).
- **Open-weight** means those numbers are published, so others can run and adapt the model.
- **Open source** asks for more. The Open Source Initiative also wants the training code and detailed information about the data. That is the group's own definition, not a legal one.
- **Hosted models** are reached only through the provider's app or API, and the weights stay private. This is background knowledge, not a checked claim.

#### Which models exist

| Model | Maker | Size (total / active parameters) | License |
|---|---|---|---|
| Kimi K3.1 Pro | Moonshot AI, China | 2.8 trillion / 104 billion | Custom |
| DeepSeek V4 Pro | DeepSeek, China | 1.6 trillion / 49 billion | MIT |
| MiMo V2.5 Pro | Xiaomi, China | 1 trillion / 42 billion | MIT |
| Kimi K2.6 | Moonshot AI, China | 1 trillion / 32 billion | Modified MIT |

These models use only part of themselves for each token, which is why there are two sizes. The last three led the open-weight field in April 2026 ([Artificial Analysis](https://www.artificialanalysis.ai/articles/recent-open-weights-model-launches)).

- **The leader in December 2026:** Kimi K3.1 Pro was the top open-weight model on Artificial Analysis when a checker read the page. It is a free download of about 1.56 TB from [Hugging Face](https://huggingface.co/moonshotai/Kimi-K3.1-Pro).
- **China's lead:** in April 2026, all ten of the top open-weight models came from labs based in China. By December the list appeared to include Mistral, Amazon and Meta.
- **Lead: Amazon Ergo** (1.1 trillion parameters) was the top US open-weight model in early December ([Raschka](https://sebastianraschka.com/blog/2026/how-far-behind-are-open-weight-models.html)).
- **Lead: smaller models** that fit on one graphics card include Qwen3.8 27B and Gemma 4 31B ([Codersera](https://codersera.com/blog/open-source-llms-landscape-2026/)).

This is not a full list. The run confirmed nothing on several major families, including Qwen, GLM and gpt-oss.

#### What the licenses allow

| License | Commercial use | Main conditions |
|---|---|---|
| MIT (DeepSeek V4 Pro, MiMo V2.5 Pro) | Yes | Keep the copyright notice |
| [Kimi K3 and K3.1 Pro](https://huggingface.co/moonshotai/Kimi-K3/blob/main/LICENSE) | Yes, with limits on large users | Companies that sell access to models need a separate deal once group revenue passes $20 million in 12 months. Products with over 100 million monthly users, or $20 million in monthly revenue, must show the model's name |
| [Llama 4](https://raw.githubusercontent.com/meta-llama/llama-models/main/models/llama4/LICENSE) | Yes, with limits | Companies with over 700 million monthly users at its release need Meta's permission. Redistributors must show "Built with Llama", and models built from it must have names starting with "Llama" |

All three let you modify the model and pass it on. The Kimi conditions don't apply to purely internal use.

**Leads: other licenses**
- **EU limits on Llama 4:** Meta's policy reportedly withholds the image-capable Llama 4 models from people and companies based in the EU, though not from users of products built on them ([IntuitionLabs](https://intuitionlabs.ai/articles/open-weight-ai-model-licenses)).
- **Non-commercial by default:** MiniMax-M3.1-Flash ([MultiAI](https://multiai.co/blog/best-open-weight-ai-models)).
- **Terms vary within a family.** Check the license file for the exact version you plan to use.

#### How far behind they are

| Source | Period | Gap to the best hosted models |
|---|---|---|
| [Epoch AI](https://epoch.ai/data-insights/open-closed-eci-gap) | January–May 2026 | About 4 months, or 6 on a stricter test |
| [CAISI, a US government body](https://www.nist.gov/news-events/news/2026/05/caisi-evaluation-deepseek-v4-pro) | May 2026, DeepSeek V4 Pro only | About 8 months |

**The gap depends on the task.** CAISI compared DeepSeek V4 Pro with GPT-5.5:

| Test | DeepSeek V4 Pro | GPT-5.5 |
|---|---|---|
| Math (OTIS-AIME-2025) | 97% | 100% |
| Software engineering (SWE-bench Verified) | 74% | 81% |
| Software engineering (PortBench) | 44% | 78% |
| Abstract reasoning (ARC-AGI-2) | 46% | 79% |
| Cybersecurity | 32% | 71% |

- **Vendor scores can flatter.** DeepSeek's own tests made V4 look about two months behind, against CAISI's eight. Much of the difference comes from which tests each side chose. CAISI is also a US body judging a Chinese competitor.
- **Whether the gap is closing is unresolved.** One index showed it shrinking from about 13 points to 6 in the year to April 2026. A newer version showed about 19 points in December, but the two versions can't be compared.
- **Lead: December estimate.** Sebastian Raschka put the best open-weight model 106 days behind on December 16 ([Raschka](https://magazine.sebastianraschka.com/p/roundup-looped-transformers-qwen4)).
- **Lead: private tests show a bigger gap,** of about 8–10 months in May 2026 ([LessWrong](https://www.lesswrong.com/posts/rJcCrXyEsJKmmDpWG/how-far-behind-are-open-models)).

#### Cost, privacy and control
- **Cheaper through APIs:** in April 2026, the top three open-weight models cost between a half and a sixth as much as leading hosted models, which scored 3–6 points higher.
- **Not cheaper on every task:** CAISI found DeepSeek V4 Pro cheaper than the small hosted model GPT-5.4 mini on 5 of 7 tests. It ranged from 53% cheaper to 41% dearer, and DeepSeek has cut its price since.
- **Lead: privacy.** Some hosts promise not to keep your data, but your prompts still run on their machines. Only running the model yourself avoids that ([OpenRouter](https://openrouter.ai/blog/insights/self-hosted-llm-vs-api/)).

#### What it takes to run them
Everything in this section is a lead.

| Scale | Example | What it needs |
|---|---|---|
| Laptop or one graphics card | Qwen3.8 27B, compressed to 4 bits | About 17 GB, so a 24 GB card or a well-equipped Mac ([Codersera](https://codersera.com/blog/open-source-llms-landscape-2026/)) |
| One large server | DeepSeek V4 Pro | Eight H200 GPUs and about 832 GiB of storage ([NVIDIA](https://docs.nvidia.com/dynamo/latest/recipes/deepseek-v4-pro-0813)) |
| Several servers | Kimi K3.1 Pro | About twenty 80 GB GPUs for the weights ([MultiAI](https://multiai.co/blog/best-open-weight-ai-models)) |

- **Quantization** stores the weights with less precision to save memory. For one 8B model, 4-bit files were 69% smaller than the 16-bit original and scored about the same. The harshest 3-bit version did clearly worse, especially on math ([paper, Jan 2026](https://arxiv.org/html/2601.14277v1)).
- **Software:** llama.cpp is used on personal machines, and vLLM and SGLang on servers.
- **Paying a host:** companies such as Fireworks run open-weight models and charge per token ([Fireworks](https://docs.fireworks.ai/serverless/pricing)). Prices for the same model vary: OpenRouter listed DeepSeek V4.1 Flash at $0.14 to $1.80 per million output tokens in October 2026.
- **Self-hosting saves money only if the hardware stays busy.** OpenRouter found a small model paid off at 6–12% load, but a larger one on four rented H200s never beat the cheapest private API. That leaves out engineering time, and OpenRouter sells API access.

#### Safety and policy
Everything in this section is a lead.

- **Safety training can be removed cheaply.** RAND removed refusals from every open-weight model it tested. The final training runs cost tens of dollars, though the project's experiments cost about $12,000 in total. The process often made the models less capable ([RAND, 2026](https://www.rand.org/content/dam/rand/pubs/research_reports/RRA5100/RRA5112-1/RAND_RRA5112-1.pdf)).
- **Release can't be undone.** Once weights are copied, no one can recall them ([Lawfare, Sep 2026](https://www.lawfaremedia.org/article/how-export-controls-can-and-cannot-reduce-the-risks-of-open-weight-models)).
- **US export controls have limited reach.** Published weights typically fall outside them, and the US generally can't stop a Chinese developer from publishing (same source).
- **The US has debated restricting Chinese models.** In August 2026, 179 AI companies urged officials not to ([Just Security](https://www.justsecurity.org/150856/regulate-dont-ban-chinese-ai-models/)).
- **The EU AI Act eases some duties** for models under a truly free and open license, unless they are classed as a systemic risk ([European Commission](https://digital-strategy.ec.europa.eu/en/faqs/guidelines-obligations-gpai-providers)).

The run found little direct evidence on why companies and governments choose these models. The reasons its sources suggest are lower prices, keeping data in-house and not depending on one provider.

#### Rejected claims
- That Epoch's data showed the gap was not closing as of May 2026 (1–2).
- That running a small open-weight model yourself pays for itself in roughly 0.3 to 3 months (1–2).

#### Open questions
- How big is the gap in December 2026 on one consistent measure, and is it growing or shrinking?
- When does running your own model beat paying for an API, with staff time included?
- How much quality does quantization cost on today's largest models?
- What do the licenses for Qwen, Gemma, Mistral, Nemotron, GLM, gpt-oss and Meta's Muse models allow?
- Why do companies and governments that use open-weight models choose them?

## Sources

| Source | Checked | Notes |
|---|---|---|
| [Open Source Initiative](https://opensource.org/ai/open-weights) | Yes | OSI: open weights are "the final weights and biases of a trained neural network"; they "fall short" of Open Source AI without the training process, code and data details. See Review notes on data and on the license OSI expects. |
| [Artificial Analysis](https://www.artificialanalysis.ai/articles/recent-open-weights-model-launches) | Yes | 30 Apr 2026: Kimi K2.6 and Xiaomi's MiMo V2.5 Pro at 54, DeepSeek V4 Pro at 52, GPT-5.5 at 60; their sizes; all of the top 10 open-weight models from China-based labs; a gap of about 13 points a year earlier; prices "between half to one-sixth". It calls the licenses permissive without naming them. See Review notes on the 3–6 points and on the index version. |
| [Hugging Face](https://huggingface.co/moonshotai/Kimi-K3.1-Pro) | Yes | Model card: 2.8T total and 104B activated parameters, custom license. Hugging Face's file list: no access gate, 96 weight files, 1.56 TB. The weights are already stored at about 4 bits. The page gives no ranking; see Review notes. |
| [Raschka](https://sebastianraschka.com/blog/2026/how-far-behind-are-open-weight-models.html) | Yes | Lead only. 3 Dec 2026, updated 19 Dec: "Amazon Ergo led US open-weight models" on the Artificial Analysis Progress Index. The 1.1 trillion size isn't on this page; it is in his 19 Dec roundup and on Artificial Analysis. |
| [Codersera](https://codersera.com/blog/open-source-llms-landscape-2026/) | Yes | Lead only. 5 Oct 2026: Qwen3.8 27B takes "roughly 17 GB in a 4-bit quantisation" and fits a 24–32 GB GPU "or a well-specified Mac"; Gemma 4 31B is in the same tier. It lists laptops separately. See Review notes. |
| [Kimi K3 and K3.1 Pro](https://huggingface.co/moonshotai/Kimi-K3/blob/main/LICENSE) | Yes | License text for K3: all the terms in the table, plus an exemption for internal use and for certified partners. The K3.1 Pro file was compared line by line and differs only in the model name. See Review notes. |
| [Llama 4](https://raw.githubusercontent.com/meta-llama/llama-models/main/models/llama4/LICENSE) | Yes | License text, effective 5 Apr 2025: the 700 million user test on the release date, "Built with Llama", and the naming rule for distributed models. It also binds users to Meta's Acceptable Use Policy, which holds the EU limit. See Review notes. |
| [IntuitionLabs](https://intuitionlabs.ai/articles/open-weight-ai-model-licenses) | Yes | Lead only. License tables last verified 5 Sep 2026: describes the EU limit on image-capable Llama 4 models and its exception for end users, and shows terms differing within the Qwen, MiniMax and Mistral families. Meta's own policy confirms the EU limit; see Review notes. |
| [MultiAI](https://multiai.co/blog/best-open-weight-ai-models) | No | Lead only. 22 Nov 2026. It supports "around twenty 80 GB server GPUs" for Kimi K3.1 Pro's 1.6 TB of weights, but it doesn't mention MiniMax at all, so it can't back the report's MiniMax line. See Review notes. |
| [Epoch AI](https://epoch.ai/data-insights/open-closed-eci-gap) | Yes | 29 May 2026: an average lag of four months from 1 Jan to 28 May 2026, or six if the open model's score must be strictly higher rather than "better in at least 5% of samples"; a gap of 8 points, 90% confidence interval 7 to 11. Epoch says this may understate the true gap. |
| [CAISI, a US government body](https://www.nist.gov/news-events/news/2026/05/caisi-evaluation-deepseek-v4-pro) | Yes | 1 May 2026, updated 2 May: every score in the table, "about 8 months", and 53% cheaper to 41% dearer across 7 benchmarks. The cyber score is marked "Imputed from a subset of samples". See Review notes. |
| [Raschka](https://magazine.sebastianraschka.com/p/roundup-looped-transformers-qwen4) | Yes | Lead only. 19 Dec 2026: "As of December 16, the best open-weight model was 106 days behind the proprietary frontier", on the Artificial Analysis Progress Index v1. See Review notes on how the count moves. |
| [LessWrong](https://www.lesswrong.com/posts/rJcCrXyEsJKmmDpWG/how-far-behind-are-open-models) | Yes | Lead only. 28 May 2026, 17 benchmarks: "roughly 8-10 months" on private tests against 4–6 on public ones. It also says the gap has been growing since January 2025, which the report leaves out. See Review notes. |
| [OpenRouter](https://openrouter.ai/blog/insights/self-hosted-llm-vs-api/) | Yes | Lead only. 12 Nov 2026, prices from 8 Oct 2026: Qwen3.8 27B breaks even at 6 to 12% load on a rented RTX 3090; DeepSeek V4.1 Flash on four H200s "never" does against the cheapest endpoint that keeps no data; output prices of $0.14 to $1.80. See Review notes on the median price. |
| [NVIDIA](https://docs.nvidia.com/dynamo/latest/recipes/deepseek-v4-pro-0813) | Yes | Lead only. Living docs, v1.8.0: "Eight H200 GPUs on a single node"; "The checkpoint is ~832 GiB". The recipe is for DeepSeek-V4-Pro-0813, the August version. See Review notes. |
| [paper, Jan 2026](https://arxiv.org/html/2601.14277v1) | Yes | Lead only. v1, Jan 2026, Llama-3.1-8B-Instruct: the Q4_K_M 4-bit file is 69.41% smaller than the 16-bit one and averages 69.15 against 69.47 on five tests; the Q3_K_S 3-bit file averages 65.49 and falls from 77.63 to 68.31 on math (GSM8K). |
| [Fireworks](https://docs.fireworks.ai/serverless/pricing) | Yes | Lead only. Living docs: per-token prices for Kimi, DeepSeek, GLM and other models, such as Kimi K3.1 Pro at $2.00 input and $10.00 output per million tokens. The page doesn't say which models are open-weight. |
| [RAND, 2026](https://www.rand.org/content/dam/rand/pubs/research_reports/RRA5100/RRA5112-1/RAND_RRA5112-1.pdf) | No | Lead only. Not read: rand.org refuses automated requests (HTTP 403) for the PDF and for the report's own page, and no other official copy was found. See Review notes for what the run's notes say. |
| [Lawfare, Sep 2026](https://www.lawfaremedia.org/article/how-export-controls-can-and-cannot-reduce-the-risks-of-open-weight-models) | Yes | Lead only. 29 Sep 2026: "no export control directive can recall the copies"; general-purpose weights under permissive terms "will typically fall within" the exclusion for published material; the US "generally cannot prevent a Chinese developer acting abroad from publishing its weights". See Review notes on the conditions. |
| [Just Security](https://www.justsecurity.org/150856/regulate-dont-ban-chinese-ai-models/) | Yes | Lead only. Opinion piece, 3 Aug 2026: "179 AI companies (later joined by OpenAI, Google, SpaceX, and Amazon)" urged officials not to restrict Chinese open-weight models. It doesn't date the letter. See Review notes: the letter is from July. |
| [European Commission](https://digital-strategy.ec.europa.eu/en/faqs/guidelines-obligations-gpai-providers) | Yes | Lead only. Commission FAQ: providers of free and open-source models "may be exempt" from three duties if the license allows use, modification and distribution "without monetisation", the weights and architecture are public, and the model has no systemic risk. See Review notes on what still applies. |

## Review notes

Every source in the table was requested, and all but RAND could be read. The pages were downloaded and read as text. Most support what the report takes from them, with the differences below. "Lead only" marks a source used only for points the run didn't fact-check. Pages linked here but not in the table were opened for this review.

**Wording that doesn't match a source:**

- **Non-commercial by default, MiniMax-M3.1-Flash:** wrong source, and misleading.
  - The MultiAI page never mentions MiniMax. The run took this from a [Second Talent article](https://www.secondtalent.com/resources/open-weight-llms/).
  - MiniMax's [license](https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash/raw/main/LICENSE) does grant use "for non-commercial purposes", but it then allows commercial use. A product earning up to $20 million a year needs only a one-time notice to MiniMax and a "Built with MiniMax M3.1-Flash" label. Above that it needs written permission.
- **"All three let you modify the model and pass it on":** not for Llama 4 in the EU.
  - Meta's [Acceptable Use Policy](https://www.llama.com/llama4/use-policy), which is part of the license, says the rights to use, copy, modify and distribute "are not being granted" for multimodal Llama 4 models to individuals domiciled in the EU or companies with their principal place of business there. End users of products built on them are exempt.
  - The report lists this as an unchecked lead. Meta's own text confirms it. Meta's [model card](https://raw.githubusercontent.com/meta-llama/llama-models/main/models/llama4/MODEL_CARD.md) calls the Llama 4 models "natively multimodal", so the limit covers both released models, Scout and Maverick.
- **"Which scored 3–6 points higher":** true for Kimi K2.6 and MiMo V2.5 Pro, which scored 54 against 57 to 60 for the leading hosted models. DeepSeek V4 Pro scored 52, so it was 5 to 8 points behind.
- **"DeepSeek has cut its price since":** true only outside peak hours. CAISI used $1.74 per million input tokens and $3.48 output. [DeepSeek's price list](https://api-docs.deepseek.com/quick_start/pricing) now has $0.66 and $1.98 off-peak, and $1.32 and $3.96 at peak, so output costs more at peak than it did. Cached input also costs more at any hour. The current prices are for the August version of the model.
- **"Laptop or one graphics card" for Qwen3.8 27B:** an ordinary laptop won't hold it.
  - 17 GB is the size of the weights alone. In Raschka's December roundup, the model peaked at 20.2 GiB of memory with a short 8K context.
  - Codersera puts it on a 24–32 GB graphics card or Mac, and lists 8–16 GB laptops separately, for small models. MultiAI suggests gpt-oss-20b for a 16 GB laptop.
- **"In August 2026, 179 AI companies urged officials not to":** the letters were [reported on July 24](https://thenextweb.com/news/little-tech-association-chinese-open-weight-ai-ban-anthropic-startups), as coming from nearly 200 startups in the Little Tech Association. Only the opinion piece is from August. The 179 figure wasn't checked against the letter itself.
- **"Published weights typically fall outside" US export controls:** Lawfare says this of general-purpose weights released under permissive terms, with no limits on passing them on. It doesn't say it of every published model. It also says the US keeps leverage over chips and over services such as hosting and fine-tuning, which the report leaves out.
- **"Much of the difference comes from which tests each side chose":** CAISI says it "pre-committed to its overall benchmark suite" and didn't pick tests by their results. "Two months" is CAISI's reading of DeepSeek's figures, not a claim quoted from DeepSeek.

**Omissions that change the picture:**

- **The gap on Artificial Analysis's index:** the 13 and 6 points come from the April 2026 article, which doesn't name its index version. The 19 points come from [version 5.1](https://artificialanalysis.ai/articles/artificial-analysis-intelligence-index-v5-1), 18 Dec 2026: Claude Fable 5.2 at 62 against Kimi K3.1 Pro at 43. The report gives no link for it.
  - In between, the gap was 3 points on version 4.3 and 12 on [version 5](https://artificialanalysis.ai/articles/artificial-analysis-intelligence-index-v5), launched on 27 Oct 2026. That jump came with a new set of tests. The 12 counts Kimi K3.1 Pro before its weights were out; the best models with released weights were 26 points behind.
  - Kimi K3.1 Pro's own gap then went from 12 points to 18 on version 5.0.2. Newer hosted models had come out, and the index had minor revisions in between.
  - "Unresolved" is still fair, because figures from different versions can't be compared directly. The report does leave out signs of a growing gap: LessWrong's authors say it has been growing since January 2025, and Epoch's four months is up from three in its previous study.
- **The price advantage is from April:** in version 5.1 of the index, Kimi K3.1 Pro cost [$4.59 per task](https://artificialanalysis.ai/leaderboards/models) and scored 43, while the hosted GPT-6.2 Sol cost $1.14 and scored 54. DeepSeek V4.1 Flash cost $0.97 and scored 38. Cost per task counts how many tokens a model uses, so it isn't the same measure as April's prices.
- **Newer models:** three of the four models in the table are from April. By December the second-placed open-weight model was DeepSeek V4.1 Flash: 552 billion total and 16 billion active parameters, under the MIT license, scoring 38 on version 5.1. DeepSeek V4 Pro and MiMo V2.5 Pro also have newer versions.
- **Kimi K2.6's "Modified MIT":** the report doesn't say what was modified. Products with over 100 million monthly users or $20 million in monthly revenue must show "Kimi K2.6". The [license](https://huggingface.co/moonshotai/Kimi-K2.6/raw/main/LICENSE) has no clause on selling access.
- **Kimi K3 exemptions:** the two conditions also don't apply to use through Moonshot's own products or its certified partners. "Sell access" means giving others real control over the model's inputs, settings or training data. Products that only build the model into a feature, or only pass requests to another host, don't count. The revenue is that of the whole company group, from any source.

**Context for figures that are right:**

- **Open Source Initiative:** its [definition](https://opensource.org/ai/open-source-ai-definition) asks for data information detailed enough that "a skilled person can build a substantially equivalent system", not the data itself. It also asks for the complete code used to train and run the model. The linked page goes further and lists the full dataset "when legally possible". It assumes an OSI-approved license even for open weights, which the Kimi and Llama 4 licenses are not.
- **Model table:** the sizes and licenses match the makers' own pages for [Kimi K2.6](https://huggingface.co/moonshotai/Kimi-K2.6), [DeepSeek V4 Pro](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro) and [MiMo V2.5 Pro](https://huggingface.co/XiaomiMiMo/MiMo-V2.5-Pro). Xiaomi does make MiMo; its exact size is 1.02 trillion.
- **The December list:** [Artificial Analysis](https://artificialanalysis.ai/models/open-source) shows Kimi K3.1 Pro at 43, DeepSeek V4.1 Flash at 38, Mistral 5 Flash at 37, Amazon Ergo at 35, Tencent Hy4 at 32 and Meta's Muse Glimmer 1.5 at 31. The page shows a selection of models, so it isn't a full top ten, but the all-China top ten had ended.
- **Kimi K3.1 Pro's 1.56 TB** is the size after compression to about 4 bits, so there is less left to save by quantizing it.
- **CAISI's scores:** the 32% on cybersecurity is an estimate from a subset of the test, which the report doesn't say. The report also leaves out the science tests, where the gap was small: 74% against 79%, and 90% against 96%.
- **CAISI's eight months:** the figure is for DeepSeek V4 Pro, but CAISI also says the US frontier has tended to lead China's by "roughly 8 months".
- **53% cheaper to 41% dearer:** this covers only tasks both models solved. It leaves out PortBench and ARC-AGI-2, two tests where V4 Pro was far behind GPT-5.5.
- **Epoch's tests:** the looser one counts the open model as caught up if it beats an earlier hosted model in at least 5% of repeated samples. The stricter one needs a higher score outright.
- **Raschka's 106 days:** his two pages agree. The count was 64 days when Kimi K3.1 Pro's weights came out on November 4, 93 on December 3, 106 on December 16 and 109 on December 19. It rises by a day each day until a better open-weight model appears.
- **LessWrong's 8–10 months:** some of the "private" tests are only partly private, and the authors say open models run through outside hosts may score lower than they should.
- **NVIDIA's recipe:** NVIDIA calls the August version a "different checkpoint from DeepSeek-V4-Pro", the model CAISI tested. The [recipe for the April model](https://docs.nvidia.com/dynamo/latest/recipes/deepseek-v4-pro) also runs on eight H200s, but handles about 86,000 tokens at once instead of a million. The August recipe asks for 1,200 GiB of storage to hold the 832 GiB of files.
- **Twenty 80 GB GPUs:** this only just holds the 1.6 TB of weights and leaves no room for the memory used while running.
- **OpenRouter's self-hosting figures:** the larger model on four H200s did break even against the median price, at 82% load and $2.90 per GPU-hour, but not at $4.59. On two B200s it broke even against the cheapest price at 76% load. OpenRouter used published speed tests and didn't rent the GPUs. A cheaper host that opened on October 19 moved the small model's break-even from 8% to about 29% on short prompts.
- **RAND (not confirmed):** the run's notes say the "low tens of dollars" covers only the final training runs and leaves out early experiments and making the training data. They describe the $12,000 as computing cost for all the project's fine-tuning, so it isn't the full cost of the project.
- **EU AI Act:** the three duties are technical documentation for authorities, documentation for companies building on the model, and naming an EU representative. The copyright policy and the training-data summary are still required. The page says its guidelines aren't legally binding, and it doesn't say whether custom licenses such as Kimi's or Llama's qualify.
- **Why organizations choose these models (last line of Safety and policy):** the report gives no source, but its sources do name these reasons. OpenRouter covers cost and privacy, Lawfare covers cost and keeping data in-house, and MultiAI adds control and choice of host. These are the authors' own views. None of the pages that could be read has a survey of companies or governments.

**Rejected claims:**

- **Epoch, "not closing":** Epoch does say its four months is "slightly larger" than the three months it found for January 2023 to October 2025. It doesn't conclude from this that the gap isn't closing.
- **Payback in 0.3 to 3 months:** the [paper](https://arxiv.org/html/2509.18101v3) says break-even "can occur in as little as 0.3–3 months", so the claim turned a best case into a typical one. The authors say the estimates still need testing in practice and should add staffing and maintenance.

So most of the report's figures hold where the source could be read. The main things to correct are the MiniMax line, Llama 4's limits in the EU, the laptop example, and the April picture of prices and rankings, which had changed by December.
