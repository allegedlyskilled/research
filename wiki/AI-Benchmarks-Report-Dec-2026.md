| Field | Value |
|---|---|
| **Topic** | [AI Benchmarks](AI-Benchmarks.md) |
| **Date** | 2026-12-17 |
| **Tool** | Claude Code /deep-research |
| **Model** | `claude-opus-5-5` |
| **Status** | Unreviewed |
| **Reviewed by** | None yet |

## Prompt

> Research AI benchmarks: the standardized tests used to measure and compare AI models. Explain what a benchmark is, the main types (knowledge, reasoning, coding, agent tasks, human preference rankings), and which ones matter most right now. Document the known problems: tests that models have maxed out, test questions leaking into training data, companies tuning for the test, and the gap between scores and real-world usefulness. Cover the independent organizations that track model performance, including Artificial Analysis, how each one is funded and how it tests, and give a practical guide to reading a "world's smartest AI" claim critically.

## Summary

Benchmark scores are weaker evidence than headlines suggest: in an ICML 2026 study about half of 60 widely used benchmarks were saturated, and the 4 private ones saturated about as fast as the public ones. Test questions leak into training data in ways that word-matching filters miss, and a study partly by Cohere researchers, which LMArena disputes, found that Chatbot Arena let some large labs test many private variants and publish only the best. METR's 2025 trial found experienced developers took 19% longer with AI tools, but METR now marks it out of date and calls its 2026 follow-up only very weak evidence. Artificial Analysis runs its own tests with fixed settings and changes its index often, so scores from different index versions aren't like for like, and its rule that providers can't pay for results is its own unaudited statement. The run checked nothing on the basic benchmark types or on other trackers such as Epoch AI, and some details in the report, such as Artificial Analysis's seed round, come from sources it doesn't link.

## Report

### AI benchmarks

**Bottom line:** a benchmark score is weaker evidence than the headline makes it look. Many widely used tests are maxed out, test questions leak into training data, and preference leaderboards can be gamed. The one real-world trial showed the gap between scores and usefulness, but it is now out of date. Read a "world's smartest AI" claim as "top score on one tracker's current index, under its settings". It doesn't tell you how useful the model will be on your work.

The run used 105 agents. It fetched 23 sources and pulled 115 claims from them. It checked 25 of those claims: 23 held up and 2 were rejected.

#### What a benchmark is, and which ones count now
A benchmark is a fixed set of tasks with an automatic or judged score, used to compare models. The run checked no claims on the basic types (knowledge quizzes, reasoning, coding, agent tasks, preference arenas). So its only answer to "which matter most now" is the mix Artificial Analysis currently uses.

**Artificial Analysis Intelligence Index v5.0.2:** nine evaluations in four categories, each worth 25% of the index.

| Category | Evaluations (weight) |
|---|---|
| Knowledge work | AA-Briefcase 15%, AutomationBench-AA 5%, GDP.pdf 5% |
| Coding | FrontierCode-AA 2.0 15%, Terminal-Bench 4.1 10% |
| Science | Terminal-Bench-Science 15%, CritPt v2 Hard 10% |
| General | AA-Omniscience v1.1 15%, HLE-Diamond 10% |

The index has moved away from old knowledge quizzes towards agent-style knowledge work, coding and hard science. ([AA methodology](https://artificialanalysis.ai/methodology/intelligence-benchmarking))

#### Known problems
- **Maxed-out tests:**
  - An ICML 2026 study looked at 60 widely used benchmarks. 29 of them, about half, were highly saturated, and 14 very highly. Older tests were more saturated.
  - Hiding the test set didn't stop it: the 4 private benchmarks saturated about as fast as the 56 public ones. With only 4 private tests, that shows no detectable difference rather than proving the rates are equal.
  - Source: [When AI Benchmarks Plateau](https://arxiv.org/html/2602.16763)
- **Test questions leaking into training data:**
  - **GSM1k:** Scale AI built GSM1k, a fresh copy of the GSM8k math test, and some 2024 models scored up to 8 points lower on it. The more likely a model was to reproduce GSM8k test items, the bigger its drop, which suggests partial memorization. The Phi and Mistral families showed the gap. Frontier models (GPT, Claude, Gemini) barely did. ([GSM1k paper](https://arxiv.org/abs/2405.00332))
  - **Reworded questions:** the usual filters only catch word-for-word copies, so questions reworded with the same meaning slip through. In a sample of the Olmo3 training data, every MBPP problem and 77.5% of CodeForces problems had a reworded duplicate. This is an unreviewed preprint, and the figures are lower bounds. ([Soft contamination](https://arxiv.org/html/2602.12413v1))
  - **Controlled experiments:** mixing copies of the MATH test into training raised scores, and even one copy helped. The models had at most 344 million parameters. The paper itself says the boost shrinks with the kind of long training frontier models get. ([Contamination study](https://arxiv.org/abs/2601.04301))
- **Tuning for the test:**
  - The Leaderboard Illusion study found that big labs could privately test many variants on Chatbot Arena (LMArena) and publish only the best one.
  - Meta tested 27 private variants before Llama 4. Google and OpenAI each got about a fifth of all Arena data, while 83 open-weight models shared about 30%.
  - Training a small model on Arena-style data more than doubled its win rate on ArenaHard while its MMLU score stayed flat.
  - Some of the authors work at Cohere, a competitor, and LMArena disputes how the paper frames this.
  - Sources: [The Leaderboard Illusion](https://arxiv.org/abs/2504.20879) and [TechCrunch](https://techcrunch.com/2025/04/30/study-accuses-lm-arena-of-helping-top-ai-labs-game-its-benchmark)
- **Scores versus real work:**
  - In METR's 2025 trial, 16 experienced developers took **19% longer** on 246 real issues when AI tools were allowed, even though those models scored well on coding benchmarks.
  - METR suggests one reason: benchmarks test well-defined, auto-graded tasks, and real work has unstated requirements. That is METR's hypothesis, not a finding. METR now marks the study as out of date. ([METR 2025](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/))
  - METR's 2026 follow-up shows a speedup of roughly 4–18%. Both confidence intervals include zero, and METR calls the result "only very weak evidence". ([METR 2026](https://metr.org/blog/2026-02-24-uplift-update/))

#### Artificial Analysis: how it tests and how it makes money
- **How it tests:**
  - It runs every test itself, on its own copies of the datasets and with fixed settings, so it doesn't rely on numbers the labs report.
  - It generally scores each model on its first answer, averaged over repeated runs.
  - Several tests are its own versions of other groups' benchmarks, so its scores can't be compared with the original papers.
- **It keeps changing the index:**
  - It has dropped MMLU-Pro, IFBench, SciCode and GDPval-AA.
  - It cut saturated and already-published questions from AA-Omniscience, and problems that every frontier model solved from CritPt.
  - It hardened Terminal-Bench against models gaming its graders.
  - So scores from different index versions can't be compared.
- **Money:**
  - The comparison site is free. Revenue comes from Pro subscriptions at $417 per seat per month, plus custom Enterprise plans.
  - Providers can't pay for results, method changes or placement. That rule is AA's own statement and hasn't been audited.
  - Secondary sources say AA also sells private benchmarking and launch support to the labs it ranks, and that its seed round was led by Nat Friedman and Daniel Gross. Its revenue isn't disclosed.
  - Source: [AA pricing](https://artificialanalysis.ai/pricing)

#### How to read a "world's smartest AI" claim
1. **Whose leaderboard, and which version?** An Artificial Analysis score belongs to one index version. It can't be compared with older versions or with numbers the lab reports.
2. **Are the tests behind it maxed out?** Gains on old, nearly saturated tests mean little.
3. **Assume some leakage.** Private test sets saturate too, and the usual filters miss reworded questions.
4. **For arena rankings:** ask how many private variants were tried, and whether the model at the top is the one you can actually use.
5. **Who scored it, and who pays them?** A tracker's own runs beat a lab's self-reported numbers, but the tracker is paid by the industry it ranks.
6. **One number is a summary of selected, well-defined tasks.** Test on your own work when you can.

#### What the run didn't cover
- **Basics:** no claim was checked on what the main benchmark types are.
- **Other trackers:** no claim was checked on Epoch AI, Scale SEAL, HELM or Vals, or on how LMArena or METR are funded.
- **Rejected claims:**
  - That training on MuSR duplicates also lifted scores on the half of the test it never saw (rejected 0-3).
  - That METR presents its trial as evidence that benchmarks overstate usefulness (rejected 1-2). METR offers that only as a hypothesis.
- **Unchecked leads:**
  - TechCrunch on [LMArena's $1.7B valuation](https://techcrunch.com/2026/01/06/lmarena-lands-1-7b-valuation-four-months-after-launching-its-product)
  - TechCrunch on [a benchmark group's late disclosure of OpenAI funding](https://techcrunch.com/2025/01/19/ai-benchmarking-organization-criticized-for-waiting-to-disclose-funding-from-openai)
  - Reporting on Llama 4 and the Arena: [TechCrunch](https://techcrunch.com/2025/04/11/metas-vanilla-maverick-ai-model-ranks-below-rivals-on-a-popular-chat-benchmark), [The Register](https://theregister.com/2025/04/08/meta_llama4_cheating)
  - TechCrunch on [Grok 3's benchmark claims](https://techcrunch.com/2025/02/22/did-xai-lie-about-grok-3s-benchmarks)
  - MIT Technology Review on [the evaluation crisis](https://www.technologyreview.com/2025/06/24/1119187/fix-ai-evaluation-crisis/amp/)
  - Explainers on benchmark types: [Nanonets](https://nanonets.com/blog/ai-benchmarks-explained-gpqa-swe-bench-chatbot-arena/), [Splunk](https://www.splunk.com/en_us/blog/learn/llm-benchmarks.html)

## Sources

| Source | Checked | Notes |
|---|---|---|
| [AA methodology](https://artificialanalysis.ai/methodology/intelligence-benchmarking) | Yes | Index v5.0.2 with the nine evaluations and weights in the table, 25% per category; "We maintain internal copies of all evaluation datasets"; "We generally use pass@1 scoring"; repeats per evaluation; GDP.pdf, HLE-Diamond and AA-Omniscience v1.1 "not directly comparable" with originals or v1; version history removes MMLU-Pro in v4.0, IFBench in v4.1, SciCode and GDPval-AA in v5.0; AA-Omniscience cut to 3,000 questions; Terminal-Bench 4.1 verifiers resist "reward hacking". See Review notes on CritPt. |
| [When AI Benchmarks Plateau](https://arxiv.org/html/2602.16763) | Yes | v4, 6 Aug 2026, ICML 2026 proceedings (PMLR 306): 60 benchmarks, "29 exhibit high or very high saturation", 14 very high, "rates increasing with age"; public (N=56) and private (N=4) show "no statistically meaningful difference", rejecting H1. Read as text from the PDF. |
| [GSM1k paper](https://arxiv.org/abs/2405.00332) | Yes | v4, 22 Nov 2024: "accuracy drops of up to 8%", absolute accuracy differences in its appendix tables, so points; Phi and Mistral families score higher on GSM8k at almost every size; Spearman 0.36 between likelihood of generating GSM8k items and the gap; Gemini, GPT and Claude "show little to no signs of overfitting". Read as text from the PDF. |
| [Soft contamination](https://arxiv.org/html/2602.12413v1) | Yes | v1, 12 Feb 2026, preprint: n-gram filters "fail to detect 'semantic' duplicates"; 1% of Olmo3 Base data plus all Instruct finetuning data embedded; 100% of MBPP and 77.5% of CodeForces problems have a semantic duplicate; figures are a lower bound. See Review notes on the rejected MuSR claim. |
| [Contamination study](https://arxiv.org/abs/2601.04301) | Yes | v3, 28 Sep 2026: models up to 344M parameters with 0 to 3,162 MATH test replicas; performance rises with contamination; "even a single test set replica" gives lower loss than the clean corpus's irreducible error; "overtraining with fresh data dilutes contamination effects". Read as text from the PDF. |
| [The Leaderboard Illusion](https://arxiv.org/abs/2504.20879) | Yes | v2, 12 May 2025: "27 private LLM variants tested by Meta in the lead-up to the Llama-4 release"; Google 19.2% and OpenAI 20.4% of arena data; 83 open-weight models 29.7%; up to 112% relative gain on ArenaHard; MMLU fell slightly (66.5% to 64.4%). Read as text from the PDF. |
| [TechCrunch](https://techcrunch.com/2025/04/30/study-accuses-lm-arena-of-helping-top-ai-labs-game-its-benchmark) | Yes | 30 Apr 2025: study by Cohere, Stanford, MIT and Ai2 says LM Arena let some labs privately test variants and withhold weak scores; Meta 27 variants Jan-Mar 2025; Cohere's Sara Hooker a co-author; LM Arena's Ion Stoica calls it full of "inaccuracies". |
| [METR 2025](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/) | Yes | 16 experienced developers, 246 issues, 19% longer with AI allowed; banner "These results are out of date"; benchmarks "may overestimate model capabilities by only measuring performance on well-scoped, algorithmically scorable tasks", one of three hypotheses. |
| [METR 2026](https://metr.org/blog/2026-02-24-uplift-update/) | Yes | 24 Feb 2026: 57 developers, 143 repositories, 800+ tasks; returning developers -18% (CI -38% to +9%), new recruits -4% (CI -15% to +9%), labelled as speedups (the page doesn't spell out the sign); "only very weak evidence". |
| [AA pricing](https://artificialanalysis.ai/pricing) | Yes | Pro at $417 per seat per month, single seat; Enterprise custom for 150+ employees; no free trial; "We have a strict independence policy"; "Providers cannot pay for results, methodology changes, or listing on the website". See Review notes on what it doesn't say. |
| [LMArena's $1.7B valuation](https://techcrunch.com/2026/01/06/lmarena-lands-1-7b-valuation-four-months-after-launching-its-product) | Yes | 6 Jan 2026: $150M Series A at $1.7B led by Felicis and UC Investments; revenue mainly from paid AI Evaluations, about $30M annualised. Lead only. |
| [a benchmark group's late disclosure of OpenAI funding](https://techcrunch.com/2025/01/19/ai-benchmarking-organization-criticized-for-waiting-to-disclose-funding-from-openai) | Yes | 19 Jan 2025: Epoch AI disclosed on 20 Dec 2024 that OpenAI funded FrontierMath. Lead only. |
| [TechCrunch](https://techcrunch.com/2025/04/11/metas-vanilla-maverick-ai-model-ranks-below-rivals-on-a-popular-chat-benchmark) | Yes | 11 Apr 2025: the released Llama 4 Maverick ranked below GPT-4o, Claude 3.5 Sonnet and Gemini 1.5 Pro after LM Arena scored it in place of the experimental variant. Lead only. |
| [The Register](https://theregister.com/2025/04/08/meta_llama4_cheating) | Yes | 8 Apr 2025 (redirects to a tollbit.theregister.com address): experimental Maverick ranked second on LMArena at Elo 1417; Meta denied training on test sets. Lead only. |
| [Grok 3's benchmark claims](https://techcrunch.com/2025/02/22/did-xai-lie-about-grok-3s-benchmarks) | Yes | 22 Feb 2025: xAI's "world's smartest AI" chart left out o3-mini-high's cons@64 AIME 2025 score. Lead only. |
| [the evaluation crisis](https://www.technologyreview.com/2025/06/24/1119187/fix-ai-evaluation-crisis/amp/) | Yes | 24 Jun 2025, news feature: saturated and contaminated benchmarks; fixes include harder expert tests, private test sets and refreshed benchmarks. Lead only. |
| [Nanonets](https://nanonets.com/blog/ai-benchmarks-explained-gpqa-swe-bench-chatbot-arena/) | Yes | Redirects to trailhq.com; 10 Apr 2026 explainer of MMLU, GPQA Diamond, HLE, HumanEval, SWE-bench, HealthBench and Chatbot Arena; no agent benchmarks. Lead only. |
| [Splunk](https://www.splunk.com/en_us/blog/learn/llm-benchmarks.html) | Yes | 9 Sep 2026 explainer listing benchmark categories from language understanding to coding, safety and multimodal; says many are saturated and flags contamination. Lead only. |

## Review notes

Every source in the table was opened. The five arXiv papers were downloaded as PDFs and searched as text; the rest were read with WebFetch. Each supports what the report uses it for, with the differences below.

**Wording that doesn't match a source:**

- **Rejected MuSR claim:** the report says the run rejected "that training on MuSR duplicates also lifted scores on the half of the test it never saw". The paper says that part is true: finetuning on duplicates of half of MuSR made performance go up "equally on the unseen half", by about 20%. The verifiers' notes say the first sentence of the claim holds and the second "misreads the paper"; that sentence said scores on related benchmarks (TrueDetective, ARC Challenge, HumanEval) stayed mostly flat. In the paper TrueDetective stayed stable after MuSR finetuning, but HumanEval jumped after finetuning on MBPP semantic duplicates. Read the report's bullet as wrong.
- **CritPt:** the report says AA dropped problems "that every frontier model solved". The page says "the 30 problems that seven frontier models solved in all five attempts".
- **Repeated runs:** the number of repeats varies by evaluation, and AA-Omniscience and HLE-Diamond run once, so "averaged over repeated runs" isn't true for every test.
- **Index versions can't be compared:** the methodology page says several components aren't comparable across their own versions, but has no sentence saying whole-index scores can't be compared across index versions. That follows from the changing components and weights; it is an inference, not AA's statement.
- **Contamination boost and frontier models:** the paper says overtraining with fresh data dilutes the effect and that larger models lose their advantage sooner when overtrained. Its limitations section says 344M parameters "is small relative to frontier scales" and limits "direct extrapolation to larger frontier models". It doesn't say the boost shrinks for frontier models; that is the report's reading of the overtraining result.
- **"The comparison site is free":** not on the linked pricing page, which lists only paid plans and no free trial.
- **Private benchmarking, launch support and the seed round led by Nat Friedman and Daniel Gross:** not on any linked page. The workflow credits them to secondary sources (Latent Space, Jan 2026) that the report doesn't link and nobody opened. The pricing page does list "Custom Model, Inference, and Hardware Benchmarking", but doesn't say who buys it.
- **Dropped evaluations:** the page's version history confirms all four: MMLU-Pro in v4.0, IFBench in v4.1, SciCode and GDPval-AA in v5.0. It also lists GPQA Diamond, Humanity's Last Exam, AA-LCR and others as removed, which the report doesn't mention.

**The other rejected claim:** METR offers benchmarks overstating capability as one of three hypotheses and says "no measurement method is perfect", so the 1-2 rejection matches the page.

**Leads that weren't checked by the run.** Each one was opened for this review:

- **LMArena valuation:** $150M Series A at $1.7B in January 2026, after a $100M seed at $600M; it earns money mainly by selling evaluations to enterprises and model labs, about $30M annualised.
- **Late OpenAI funding disclosure:** Epoch AI, funded mainly by Open Philanthropy, disclosed OpenAI's funding of FrontierMath only at the o3 launch and admitted it should have been more transparent.
- **TechCrunch on Maverick:** LM Arena apologised, changed its policies and ranked the released model, which fell below older rivals.
- **The Register on Llama 4:** the chat-tuned experimental variant ranked second at Elo 1417; Meta denied training on test sets.
- **Grok 3:** the "world's smartest AI" chart left out a rival's 64-attempt score, an example of a claim that hides how a score was produced.
- **MIT Technology Review:** a news feature on saturation and contamination and proposed fixes; no new data.
- **Nanonets:** now at trailhq.com; an explainer of knowledge, reasoning, coding and preference benchmarks, with no agent benchmarks.
- **Splunk:** an explainer of benchmark categories that says many tests are saturated and contaminated; no new data.

So the primary sources hold for the report's figures, but one rejected-claim bullet misstates the paper, and the AA funding details beyond its pricing page rest on sources nobody opened.
