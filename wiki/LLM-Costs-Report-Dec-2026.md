| Field | Value |
|---|---|
| **Topic** | [LLM Costs](LLM-Costs.md) |
| **Date** | 2026-12-21 |
| **Tool** | Claude Code /deep-research |
| **Model** | `claude-opus-5-5` |
| **Status** | Unreviewed |
| **Reviewed by** | None yet |

## Prompt

> Research LLM costs: what it costs to use large language models as a customer. Explain in plain language what a token is and how token pricing works, including input and output prices, reasoning tokens, and subscription plans next to pay-per-use API pricing. Document current prices as of December 2026 across the major providers and model tiers, and the discounts available: prompt caching, batch processing, and lower-priority service tiers. Explain why agents cost more than chat (many calls per task, growing context, tool results, retries) and give worked examples of what real tasks cost. Document how teams measure spend (per task, per user, per successful outcome) and the main ways to cut it: routing work to cheaper models, caching, trimming context, batching, smaller or distilled models, and self-hosting open-weight models. Cover the open questions: whether falling token prices lower total bills or raise usage, and how sustainable current prices and flat-rate plans are for providers.

## Summary

Language models are billed per token, and on 11 of the 15 models priced here output costs five times as much as input. Prices are a snapshot from December 21, 2026: $0.10 to $8 per million input tokens on the main current models, with discounts of 75–98% for text already in the cache and 20–50% for work that can wait. Agents cost more than chat because every step bills the earlier conversation again, and very long prompts can raise the price of the whole request. The list prices were checked against the vendors' own pages, but the sections on measuring spend, on whether bills fall as tokens get cheaper and on whether prices can last rest on unchecked leads, which the run read in a source but didn't fact-check. The Review notes correct several of those leads, including one that describes Anthropic's company-wide margin as profit on API sales.

## Report

### LLM costs

**Bottom line:** Models are billed per token, and output usually costs about five times as much as input. In December 2026, list prices on the main current models run from $0.10 to $8 per million input tokens. The biggest confirmed discounts are for text the model has already seen (75–98% off) and work that can wait (20–50% off). Agents cost far more than chat because each step sends the whole conversation again. The run confirmed list prices well, but nothing on what teams really spend, whether cheaper tokens lower bills, or whether today's prices can last. Those parts rest on unchecked leads.

The run used 108 agents. It fetched 26 sources and pulled 120 claims from them. It checked 25 of those claims: 24 held up and 1 was rejected. Nearly all the confirmed claims come from the vendors' own price pages, read on December 21, 2026. Points marked as leads were read in a source but not fact-checked.

#### How pricing works
- **Token:** a small chunk of text, such as a word, part of a word or a punctuation mark. This definition is background knowledge.
- **Input and output:** you pay one price for what you send and a higher one for what the model writes.
- **Reasoning tokens:** text the model writes to itself while thinking. Google and xAI bill for them, so a short answer can cost more than it looks. As a lead, Anthropic bills them as output too ([Claude Code docs](https://code.claude.com/docs/en/costs)).
- **Pay-per-use or subscription:** API customers pay per token. Subscribers pay a flat monthly fee for a limited allowance.
- **Prices don't compare cleanly:** models split text differently. Anthropic says its newer models turn the same text into about 30% more tokens than its older ones.

#### API prices (December 2026)

Dollars per million tokens, standard speed:

| Provider | Model | Input | Output |
|---|---|---|---|
| OpenAI | GPT-6.3 Astra | $8 | $40 |
| OpenAI | GPT-6.2 Sol | $2 | $10 |
| OpenAI | GPT-6.1 Terra | $1 | $5 |
| OpenAI | GPT-6 Luna | $0.10 | $0.50 |
| Anthropic | Claude Fable 5.2 | $8 | $40 |
| Anthropic | Claude Opus 5.5 | $4 | $20 |
| Anthropic | Claude Sonnet 5.5 | $2 | $10 |
| Anthropic | Claude Haiku 5.5, prompts up to 100,000 tokens | $0.10 | $0.50 |
| Google | Gemini 4 Carbon | $4 | $20 |
| Google | Gemini 4 Neon | $3 | $15 |
| Google | Gemini 3.8 Flash, until December 31 | $0.75 | $3.75 |
| Google | Gemini 2.5 Flash-Lite | $0.10 | $0.40 |
| xAI | grok-4.7 | $2 | $6 |
| DeepSeek | deepseek-v4-pro, off-peak | $0.66 | $1.98 |
| DeepSeek | deepseek-flash, off-peak | $0.15 | $0.60 |

Sources: [OpenAI](https://developers.openai.com/api/docs/pricing), [Anthropic](https://platform.claude.com/docs/en/about-claude/pricing), [Google](https://aistudio.google.com/docs/pricing), [xAI](https://docs.grok.com/developers/pricing), [DeepSeek](https://api-docs.deepseek.com/quick_start/pricing).

- **Very long prompts cost more:**
  - OpenAI's GPT-6 models charge double for input and 1.5 times for output once a request passes 272,000 input tokens.
  - Grok prices double at 200,000 tokens.
  - Haiku 5.5 costs five times more above 100,000 tokens.
  - The higher rate covers the whole request, not just the part over the limit.
- **Changes coming:** Gemini 3.8 Flash and 3.6 Flash double in price on January 1, 2027.
- **DeepSeek has peak hours:** prices double for seven hours a day on weekdays.

#### Discounts and surcharges

| Option | What you get | Who offers it |
|---|---|---|
| Prompt caching | 75–98% off text sent again | All five providers |
| Batch processing | 50% off (OpenAI, Anthropic) or 20% off (xAI), with results later | OpenAI, Anthropic, xAI |
| Background requests | 30% off within 2 hours, 40% off within 8 | OpenAI |
| Flex, a lower-priority tier | 50% off, but not on the top models | OpenAI, which is winding it down |
| Faster service | About twice the standard price | OpenAI, Anthropic, xAI |

- **Caching isn't free:** saving text to the cache costs 1.25 to 2.5 times the normal input price at OpenAI and Anthropic. It pays off only if you reuse the text. Google starts charging for cache writes on January 12, 2027.
- **Google's batch and flex prices aren't listed here,** because the claim about them was rejected.

#### Subscriptions
- **ChatGPT and Codex:** Free, Go at $8 a month, Plus at $20, and Pro at $100, $200 or $500. Business is $20 per user a month, billed yearly ([OpenAI](https://learn.chatgpt.com/docs/pricing)).
- **They are limited:** Plus gives an estimated 17–180 Codex messages every five hours on GPT-6.2 Sol, or 350–3,000 on the much smaller GPT-6 Luna.
- **Lead: Claude** costs $20 a month for Pro, $100 for Max and $200 for Ultra ([Anthropic](https://claude.com/pricing)).
- **Lead: GitHub Copilot** costs $10, $39 or $100 a month. It converts token use into credits ([GitHub](https://docs.github.com/en/copilot/concepts/billing-and-usage/individuals/billing)).

#### Why agents cost more than chat
Each step of an agent's work is a new request that sends the earlier conversation and tool results again. Tools can carry their own fees too: xAI charges $5 per 1,000 web searches.

**A worked example, using my own assumed token counts at $2 input and $10 output:**

| Job | Cost |
|---|---|
| One chat turn: 2,000 tokens in, 500 out | About $0.01 |
| An agent making 20 calls, starting at 10,000 tokens and growing by 5,000 each time, without caching | About $2.50 |
| The same agent with caching | About $0.57 |

**Vendors' own examples:** Anthropic prices a one-hour Opus 5.5 coding session at $0.58, or $0.43 with caching. OpenAI's estimate for a typical Codex task works out to $0.08–$0.60. Neither is a measured average.

**Leads: measured agent costs**
- **Coding tasks:** across 12 models on SWE-bench Verified, one agent task averaged about 2 million tokens and $1.12, against about $0.02 for a chat-style coding task ([paper, Dec 2026](https://arxiv.org/abs/2604.22750)).
- **Costs are hard to predict:** in the same study, the dearest successful run of a task cost about twice the cheapest.
- **Harder jobs cost far more:** three-hour terminal tasks averaged about $48 each at list prices without caching. Between 83% and 99% of each model's spending went on tasks it never solved ([LHTB 2.0, Oct 2026](https://arxiv.org/abs/2610.14146)).
- **The software around the model matters:** for the same model and similar success, costs differed by up to 5.1 times between coding tools ([paper, Dec 2026](https://arxiv.org/abs/2612.05657)).

#### How teams measure spending
Everything in this section is a lead.

- **Per person:** Anthropic says companies using Claude Code average about $13 per developer per active day, or $150–250 a month ([docs](https://code.claude.com/docs/en/costs)).
- **Per result:** this counts failed runs as part of the cost of each success, and it can change which model looks cheapest. On SWE-bench Verified, GPT-6 Astra used the fewest tokens but cost $1.95 per solved task, against $0.85 for Claude Sonnet 5 ([paper](https://arxiv.org/abs/2604.22750)).
- **Many don't measure it:** in G2's interviews with US business leaders, 53% of the 96 who answered had no formal measure of cost per outcome ([G2, Oct 2026](https://learn.g2.com/tech-signals-cost-per-outcome-llms)).

#### Ways to cut costs
The list prices show what each option could save, not what teams achieve.

- **Use a cheaper model where it's good enough.** GPT-6.3 Astra costs 80 times as much per token as GPT-6 Luna. As a lead, the FinOps Foundation says sending each request to a suitable model cuts the average cost by 60–80%, but it cites no study ([FinOps](https://www.finops.org/insights/token-economics/)).
- **Cache repeated text.** As a lead, caching cut costs by 41–80% in a test of over 500 agent sessions ([paper, Jan 2026](https://arxiv.org/html/2601.06007v2)).
- **Trim the context.** This lowers input and keeps requests under the long-prompt limits. As a lead, the same paper warns that editing old messages breaks the cache, so the two can work against each other.
- **Batch work that can wait,** for 20–50% off.
- **Lower the reasoning effort.** As a lead, Claude Fable 5.2 cost about $7.50 per coding task at high effort and $44 at maximum, and scored slightly lower at maximum ([Artificial Analysis](https://artificialanalysis.ai/agents/coding-agents)).
- **Run an open-weight model yourself.** As a lead, OpenRouter found this pays off at 6–12% load for one small model, but never on one setup for a larger one. That leaves out engineering time, and OpenRouter sells API access ([OpenRouter](https://openrouter.ai/blog/insights/self-hosted-llm-vs-api/)).
- **Smaller distilled models:** the run found nothing on savings. See the [Model Distillation](Model-Distillation.md) page.

#### Do cheaper tokens mean lower bills?
Everything in this section is a lead.

- **For most of 2026, no.** On OpenRouter, token use rose 44 times between January and late November, while spending rose 7.6 times ([OpenRouter, Nov 2026](https://openrouter.ai/blog/insights/is-jevons-paradox-holding)).
- **Lately, spending has levelled off.** Business spending has been flat since late July, even though token use rose 89% and the average price fell 47% ([TechCrunch, Dec 2026](https://techcrunch.com/2026/12/09/ais-jevons-paradox-may-be-losing-steam/)).
- **Each source sees only part of the market.** OpenRouter's figures cover its own paid traffic.

#### Can current prices last?
Everything in this section is a lead.

- **API sales look profitable before training costs.** Anthropic's filing implies a gross margin of about 85% for the first half of 2026. That leaves out $9.7 billion of research and development, which includes training. Its operating margin was 8% in the second quarter ([Motley Fool, Oct 2026](https://fool.com/investing/2026/10/31/anthropics-gross-margin-rocketed-to-85-from-12-in)).
- **Heavy subscribers may cost more than they pay.** SemiAnalysis found that $200 plans allow thousands of dollars of use at API prices. It estimates that Anthropic loses money on someone who uses up a plan on Opus 5.5, but not on a typical user ([SemiAnalysis, Oct 2026](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x)).
- **Flat-rate plans are tightening.** In April 2026 GitHub paused new sign-ups for two Copilot plans and tightened limits, blaming agents ([PCWorld](https://www.pcworld.com/article/3120296/flat-rate-ai-plans-are-broken-blame-ai-agents.html)).

#### Rejected claim
- That Google's batch and flex tiers are half price and its priority tier costs about 1.8 times the standard price (0–3). The record doesn't say which part was wrong.

#### Open questions
- What do real agent tasks cost per successful result, once retries, failures and human review are counted?
- Will spending keep levelling off as prices fall, or start growing again?
- How long can flat-rate plans last if agents use up most of each allowance?
- At what volume does running your own model beat the cheapest APIs, with staff time included?

## Sources

| Source | Checked | Notes |
|---|---|---|
| [Claude Code docs](https://code.claude.com/docs/en/costs) | Yes | Lead only. Living docs: "around $13 per developer per active day and $150-250 per developer per month" across enterprise deployments, and below $30 a day for 90% of users; "Thinking tokens are billed as output tokens"; the full conversation is sent with every request. |
| [OpenAI](https://developers.openai.com/api/docs/pricing) | Yes | Living page: all four OpenAI rows; cached input 95% off (90% on GPT-6 Luna); cache writes $10 and $20 against $8 input on GPT-6.3 Astra; batch at half price; background requests 30% and 40% off; Fast mode at twice Standard on GPT-6 models; above 272,000 input tokens "Long rates apply to all input and output tokens in that request". See Review notes on Flex and on unmarked rows. |
| [Anthropic](https://platform.claude.com/docs/en/about-claude/pricing) | Yes | Living docs: all four Claude rows; cache reads 90% to 97.5% off; cache writes 1.25 or 2 times input; batch 50% off; Haiku 5.5 five times dearer above 100,000 tokens; about 30% more tokens from Claude 4.7 on; the $0.58 and $0.428 example. See Review notes on fast mode and on what the example leaves out. |
| [Google](https://aistudio.google.com/docs/pricing) | Yes | Living docs: all four Gemini rows; output prices include thinking tokens; 3.8 Flash and 3.6 Flash double on January 1, 2027; cache writes on Gemini 4 models charged from January 12, 2027. See Review notes: the page also gives Batch, Flex and Priority prices, which the report leaves out. |
| [xAI](https://docs.grok.com/developers/pricing) | Yes | Living docs: grok-4.7 at $2/$6, cached input $0.50, doubling once a prompt reaches 200,000 tokens, "for all tokens in the request"; batch 20% off; priority at twice the standard rate; reasoning tokens billed; web search $5 per 1,000 calls. |
| [DeepSeek](https://api-docs.deepseek.com/quick_start/pricing) | Yes | Living docs: both DeepSeek rows; cached input 98% off on deepseek-flash and about 97% on deepseek-v4-pro; peak rates are double, 01:00–04:00 and 06:00–10:00 UTC on weekdays, except Chinese public holidays. |
| [OpenAI](https://learn.chatgpt.com/docs/pricing) | Yes | Living docs: every plan price in the report; Business is $25 when billed monthly; 17–180 GPT-6.2 Sol or 350–3,000 GPT-6 Luna local messages per five hours on Plus, "not fixed message limits"; 2–15 credits for a typical task. See Review notes on the dollar conversion. |
| [Anthropic](https://claude.com/pricing) | Yes | Lead only. Living page: Pro $20 billed monthly, or $17 a month billed yearly; Max $100; Ultra $200. All have usage limits. |
| [GitHub](https://docs.github.com/en/copilot/concepts/billing-and-usage/individuals/billing) | Yes | Lead only. Living docs: Pro $10, Pro+ $39 and Max $100 a month; token use is converted to credits worth $0.01 each. |
| [paper, Dec 2026](https://arxiv.org/abs/2604.22750) | Yes | Lead only. v4, 10 Dec 2026: 2.00M tokens and $1.123 per agent task on SWE-bench Verified, averaged over 12 models in OpenHands, against $0.023 for code chat; the most expensive successful run cost 2.15 times the cheapest on average; $0.85 (Sonnet 5) and $1.95 (GPT-6 Astra) per solved task. See Review notes on what the per-task example shows. Read as text from the PDF. |
| [LHTB 2.0, Oct 2026](https://arxiv.org/abs/2610.14146) | Yes | Lead only. v1, 9 Oct 2026, 77 tasks and 15 models: "an estimated $48.4 per task" at list prices with no cache discount; "Between 83% and 99% of every model's spend goes to tasks it never solves". See Review notes on the average. Read as text from the PDF. |
| [paper, Dec 2026](https://arxiv.org/abs/2612.05657) | Yes | Lead only. v1, 3 Dec 2026: in 36 of 72 comparisons success rates were within 5%, "yet costs differ by up to 5.1× (median 1.33×)". See Review notes on the median. Read as text from the PDF. |
| [G2, Oct 2026](https://learn.g2.com/tech-signals-cost-per-outcome-llms) | Yes | Lead only. G2, 9 Oct 2026: 53% of the 96 US enterprise leaders who answered "have no formal metric" for cost per outcome. From 102 interviews run by AI; G2 says the percentages "show direction more than precision". |
| [FinOps](https://www.finops.org/insights/token-economics/) | Yes | Lead only. Redirects to finops.org/wg/token-economics-saas, last updated 28 Oct 2026: routing "can reduce average cost per query by 60 to 80 percent", with no study cited. |
| [paper, Jan 2026](https://arxiv.org/html/2601.06007v2) | Yes | Lead only. v2, Jan 2026, four models: cost savings of 41% to 80% over more than 500 agent sessions, against no caching; summarizing or pruning old tool calls breaks the cache. See Review notes on the split by model. Read as text from the PDF. |
| [Artificial Analysis](https://artificialanalysis.ai/agents/coding-agents) | Yes | Lead only. Living leaderboard, Index v2.1: Claude Fable 5.2 in Claude Code averages $7.51 per task at high effort (score 0.582) and $44.22 at maximum (0.557). Read from the chart data in the page source. |
| [OpenRouter](https://openrouter.ai/blog/insights/self-hosted-llm-vs-api/) | Yes | Lead only. OpenRouter, 12 Nov 2026, prices from October 8: Qwen3.8 27B on one RTX 3090 breaks even at 6 to 12% load; DeepSeek V4.1 Flash on four H200s "never breaks even against the cheapest ZDR endpoint" (ZDR means the provider keeps no data); engineering time left out. OpenRouter didn't rent the hardware; it used published benchmarks. See Review notes on "never". |
| [OpenRouter, Nov 2026](https://openrouter.ai/blog/insights/is-jevons-paradox-holding) | Yes | Lead only. OpenRouter, 26 Nov 2026: "So far in 2026, token volume is up 44x, while total spend is up 7.6x", on its own paid traffic, with spending up only "marginally since early October". |
| [TechCrunch, Dec 2026](https://techcrunch.com/2026/12/09/ais-jevons-paradox-may-be-losing-steam/) | Yes | Lead only. TechCrunch, 9 Dec 2026: token spending flat since late July, use up 89% and the average price per token down 47%. See Review notes: the data comes from Ramp and Citadel Securities. |
| [Motley Fool, Oct 2026](https://fool.com/investing/2026/10/31/anthropics-gross-margin-rocketed-to-85-from-12-in) | Yes | Lead only. Motley Fool, 31 Oct 2026, citing Anthropic's S-1 filing: 85% implied gross margin, $9.7 billion of research and development, which includes model training, and an 8% operating margin in the second quarter. See Review notes: the 85% isn't for API sales alone. |
| [SemiAnalysis, Oct 2026](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) | Yes | Lead only. SemiAnalysis, 5 Oct 2026, measured usage limits: about $2,900 of GPT-6 Astra use on OpenAI's $200 plan; $2,485 of Fable 5.1 takes half of Anthropic's. It estimates a gross margin of -369% on a plan fully used on Opus 5.5 and 6% at 20% use. The end of the post is for paying subscribers and wasn't read. |
| [PCWorld](https://www.pcworld.com/article/3120296/flat-rate-ai-plans-are-broken-blame-ai-agents.html) | Yes | Lead only. PCWorld, 21 Apr 2026: GitHub was "halting all new signups for its Copilot Pro and Pro+ plans" and tightening limits, and blamed agent use. See Review notes: sign-ups have reopened. |

## Review notes

Every source in the table was opened on December 21, 2026. The four papers were downloaded from arXiv as PDFs and searched as text; the other pages were downloaded and read as text. All 15 rows of the price table match the vendors' pages. "Lead only" marks a source used only for points the run didn't fact-check.

**Corrections:**

- **"API sales look profitable before training costs":** the 85% gross margin covers all of Anthropic's revenue, subscriptions included, so it doesn't show what API sales earn.
  - The report gives the second quarter's 8% operating margin but not the half-year result, which was a loss of $693 million. That figure comes from two analyses of the filing ([sec-api.io](https://sec-api.io/insights/anthropic-ant-s-1-ipo-sec-filing-analysis), [HackerNoon](https://hackernoon.com/anthropics-s-1-shows-%24163b-in-half-year-revenue-a-900percent-nrr-and-an-%24807b-loss-that-mostly-isnt)); the filing itself wasn't opened.
  - "Which includes training" is right. The $9.7 billion also covers other research computing and staff, so it isn't the cost of training alone.
- **GitHub's sign-up pause is over.** GitHub began [reopening sign-ups](https://github.blog/changelog/2026-06-17-copilot-individual-plan-sign-ups-are-reopening/) for its individual plans on June 17, 2026, and its [plans page](https://github.com/features/copilot/plans) now offers Pro, Pro+ and Max.
- **"It can change which model looks cheapest":** the example doesn't show this. Claude Sonnet 5 is cheaper than GPT-6 Astra per attempt ($0.74 against $1.67) as well as per solved task ($0.85 against $1.95). What it shows is that the model using the fewest tokens isn't the cheapest. Counting failures does reorder some models in the paper: GPT-5.2 is cheaper than Kimi K3 per attempt ($0.78 against $0.84) but dearer per solved task ($1.24 against $0.90).
- **Google's batch, flex and priority prices:** the page lists Batch and Flex at half the Standard price and Priority at 1.8 times, for input and output on every Gemini row in the price table. Gemini 4 Carbon costs $2/$10 on Batch and Flex, $4/$20 on Standard and $7.20/$36 on Priority.
  - The rejected claim also said that Carbon has no Flex price. The page lists one, and that is the only part of the claim that doesn't match it. The run's record doesn't say whether this is why it was rejected. The report's shortened version of the claim leaves that part out, so what it prints as rejected is in fact what the page says.
  - Google therefore belongs in the "Batch processing" and "Flex" rows, and its page doesn't say Flex is being wound down.
- **"Never on one setup" (running a model yourself):** this holds only against the cheapest API endpoint that keeps no data. Against the median price of such endpoints, OpenRouter calculates that the same four-H200 setup breaks even at 82% load at the lower of two rents.
  - The larger model also breaks even on two B200s, at 76% load against the cheapest endpoint, again at the lower rent.
  - The small model's 6–12% uses prices from October 8, 2026 and a best-case speed. An endpoint added on October 19 raised it to about 29% for short prompts.
- **"Business spending has been flat":** TechCrunch's figures come from Ramp and Citadel Securities and cover businesses that use Ramp, not all businesses. The report names the limits of OpenRouter's data but not of this one.

**Wording that is looser than the source:**

- **"Output usually costs about five times as much as input":** exactly five times on 11 of the 15 rows. It is four times on Gemini 2.5 Flash-Lite and deepseek-flash, and three times on grok-4.7 and deepseek-v4-pro.
- **Rows that leave out a higher rate:** the four OpenAI rows and grok-4.7 show only the short-prompt price, and the table doesn't mark them. The Haiku and DeepSeek rows are marked. The Google models listed have no long-prompt rate, and neither do Claude Fable 5.2, Opus 5.5 and Sonnet 5.5.
- **"A typical Codex task":** OpenAI's estimate of 2–15 credits is for GPT-6.2 Sol only. The conversion to $0.08–$0.60 is right at that model's API prices, where 25 credits equal $1. What a purchased credit costs depends on the plan.
- **Anthropic's $0.43 with caching:** Anthropic's example leaves out the charge for writing the text to the cache first. It also assumes only 50,000 input tokens in an hour, while the SWE-bench paper measured about 2 million tokens per coding task.
- **The worked example can't be repeated from the text.** The totals are right, but only if the agent writes 1,000 tokens per call, which the report doesn't say. The $0.57 also assumes that all repeated text is found in the cache, and the cheapest cache writes (1.25 times input). With one-hour writes at Anthropic it would be about $0.72, and with 12-hour writes at OpenAI about $0.83.
- **"About $48 each" for "three-hour" tasks:** three hours was the limit; the average run took 94 minutes. The $48 is an average over 15 models from $3.71 to $397, and without GPT-6 Astra, the dearest, it is about $23.50.
- **"Up to 5.1 times":** the median was 1.33 times. The 5.1 is one case, GPT-5.6 Luna on SWE-bench Lite in Claude Code against a small tool called Pi.
- **Caching "cut costs by 41–80%":** that is each model's best setting: GPT-5.2 80%, Claude Sonnet 4.5 79%, GPT-4o 46% and Gemini 2.5 Pro 41%. With a worse setting Gemini saved 28%. All four are older models than those in the price table.
- **"But not on a typical user":** SemiAnalysis assumes average use of 20% of a plan, which leaves a 6% margin on Opus 5.5. That is an outside estimate that also assumes a 92% margin on API sales. Anthropic hasn't published these numbers.
- **"Lately, spending has levelled off":** OpenRouter says the slowdown "may be a lull between waves", because the same measure dipped in December 2024 and November 2025 and then recovered.

**Context for points that are right:**

- **"Each step sends the whole conversation again":** the run's fact-checked claims don't cover this, but the pages support it. OpenAI [says](https://developers.openai.com/api/docs/guides/conversation-state) all previous input tokens are billed even when it stores the conversation, and the SWE-bench paper finds that the extra tokens are mainly input. Repeated text is usually billed at the cached rate, and some tools shorten old history.
- **The long-prompt rules cover the whole request at all three vendors.** OpenAI: "all input and output tokens in that request". xAI: "all tokens in the request". Anthropic prices each Haiku 5.5 request by its prompt length, and cached tokens count toward the limit there and at OpenAI.
- **"All five providers", 75–98% off:** correct. The 75% is grok-4.7; every other row is 90% or more.
- **Cache writes:** 1.25 times (30 minutes) or 2.5 times (12 hours) at OpenAI, and 1.25 times (5 minutes) or 2 times (1 hour) at Anthropic. OpenAI charges this only on GPT-5.6 and later. Google's charge from January 12, 2027 covers Gemini 4 models, and customers can opt out.
- **Faster service:** Anthropic belongs in that row. Its fast mode costs twice the standard price on Fable 5.2 and Opus 5.5, but isn't offered on Sonnet 5.5 or Haiku 5.5. OpenAI also sells a faster Ultrafast mode at three to six times the standard price.
- **Flex "winding down":** OpenAI says so in its [Flex guide](https://developers.openai.com/api/docs/guides/flex-processing), not on the linked price page, and hasn't set an end date. Flex isn't offered on GPT-6.3 Astra, GPT-6.2 Astra or GPT-6.2 Sol.
- **Reasoning tokens:** OpenAI bills them as output too, according to its [reasoning guide](https://developers.openai.com/api/docs/guides/reasoning). The report names only Google, xAI and Anthropic.
- **The SWE-bench figures** come from version 4 of the paper (December 10, 2026). Version 2, from April, gave $1.86 and 4.17 million tokens per task over eight models. The new figures are for one coding tool, OpenHands. In a lighter one, the four newest models cost $0.21 to $0.47 per task. Sonnet 5's cost is partly estimated, because its cache use wasn't reported.
- **OpenRouter's 44 and 7.6 times:** the post says "so far in 2026" and is dated November 26.
- **Fable 5.2 by effort:** the figures are in the page's chart data, not its text. The best score (0.585) was at extra-high effort, for about $15.50, almost level with high effort (0.582).

The list prices and most of the figures hold. The main things to correct are the claim about API profits, the GitHub pause, which has ended, and the rejected Google claim, whose half-price and 1.8 times figures match the page.
