| Field | Value |
|---|---|
| **Topic** | [Recursive Self-Improvement](Recursive-Self-Improvement.md) |
| **Date** | 2026-12-15 |
| **Tool** | Claude Code /deep-research |
| **Model** | `claude-opus-5-5` |
| **Status** | Unreviewed |
| **Reviewed by** | None yet |

## Prompt

> Research recursive self-improvement (RSI) in AI: AI systems being used to build better AI systems. Explain the concept and where it came from, then document what is actually happening today: how much AI labs use their own models for coding, research and model training, and any published measurements of how much AI research and development is automated. Lay out the strongest case that a fast feedback loop is close and the strongest case that bottlenecks (compute, data, experiment time, human oversight) will slow it. Cover how AI labs and governments treat RSI as a safety and policy issue.

## Summary

AI now writes most of the code at at least one frontier lab, and labs report a growing share of other research work handed to their models. The one independent measurement, METR's assessment of Anthropic, finds capability progress about twice as fast as in 2024-25, mostly due to AI, but public model data show no clear acceleration across labs. Whether this becomes a runaway loop turns on whether returns to software research stay above 1 with hardware held fixed, and current estimates straddle that line. Nearly all the hard numbers are the labs' own and unaudited, most come from Anthropic, and the policy section rests on claims that were extracted but not cross-checked.

## Report

### Recursive self-improvement in AI: research report (as of Dec 2026)

This report draws on 24 sources and 115 extracted claims. The 25 most important claims were checked by three independent agents each: 23 held up and 2 were rejected. Policy claims marked **[unverified]** were taken straight from primary sources but did not get the three-agent check.

#### 1. The concept and where it came from

- **[I.J. Good, 1965](https://quoteinvestigator.com/2022/01/04/ultraintelligent/)**, "Speculations Concerning the First Ultraintelligent Machine". Designing machines is itself intellectual work, so a machine that beats humans at all intellectual work could design better machines. That would cause an "intelligence explosion" and make it "the last invention that man need ever make", with the proviso "provided that the machine is docile enough to tell us how to keep it under control". That proviso is the first statement of the safety problem.
- **Vernor Vinge, 1993**, "[The Coming Technological Singularity](https://edoras.sdsu.edu/~vinge/misc/singularity.html)", popularised the idea. He predicted superhuman intelligence within 30 years and said he would be surprised if it came before 2005 or after 2030.
- **Eliezer Yudkowsky** is usually credited with the term "recursive self-improvement" in the 2000s. His 2013 paper "[Intelligence Explosion Microeconomics](https://intelligence.org/files/IEM.pdf)" gave the debate a shared frame. The question is whether **returns on reinvested cognitive work** stay above or below 1, borrowed from the factor *k* in a nuclear reactor:
  - *k* < 1 means "fizzle": returns run out.
  - *k* ≈ 1 means "combustion": gradual, economy-wide speedup, the view of economist Robin Hanson.
  - *k* ≫ 1 means "explosion": fast takeoff.
- The modern equivalent of *k* is [Forethought](https://www.forethought.org/research/will-ai-r-and-d-automation-cause-a-software-intelligence-explosion)'s *r*: how many times software efficiency doubles for each doubling of research effort. If *r* > 1, the loop speeds itself up.

#### 2. What labs report today

Almost all the hard numbers come from the labs themselves and nobody has audited them. They also come mostly from one lab, Anthropic.

| Measure | Figure | Source |
|---|---|---|
| Share of merged code written by Claude | >80% as of May 2026, up from low single digits before Feb 2025 | Anthropic, "[When AI builds itself](https://www.anthropic.com/institute/recursive-self-improvement)" |
| Code merged per engineer per day | ~8x 2024 levels in Q2 2026; Anthropic calls this "almost certainly an overstatement" of the productivity gain | Anthropic |
| R&D tasks that AI "leads" | 26% (Aug 2026), up from under 1% early in 2026; no category is fully autonomous | Anthropic R&D Automation Index, relayed by [METR](https://metr.org/blog/2026-11-20-q4-2026-capability-update/) and [UK AISI](https://www.aisi.gov.uk/blog/technical-primer-how-ai-is-being-used-to-build-ai) |
| Experiment velocity | 1.6x its 2025 level (Aug 2026) | OpenAI, relayed by METR |
| AI-agent spend per researcher | Median $2,400/month (Oct 2026), up 62% from September **[unverified]** | OpenAI, relayed by UK AISI |
| LLM-training-speedup task | Opus 4 ~3x (May 2025), Mythos Preview ~52x (Apr 2026), vs ~4x for a skilled human. Anthropic says this is not a real-world training speedup | Anthropic |
| AlphaEvolve | 23% faster Gemini kernel, cutting Gemini training time by 1%; weeks of kernel tuning done in days | [Google DeepMind](https://deepmind.google/discover/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/), May 2025 |
| RE-Bench (late 2024 agents) | 4x human experts at a 2-hour budget. Humans pull ahead with more time: roughly level at 8h, ~2x the best agent at 32h | [METR](https://arxiv.org/abs/2411.15114) |

The [International AI Safety Report 2026](https://arxiv.org/abs/2602.21012) says AI is now routinely used to write training code, design hardware and generate synthetic data **[unverified]**.

##### The one independent measurement

[METR's assessment of Anthropic](https://metr.org/blog/2026-11-05-anthropic-ai-rd-acceleration-assessment) (Nov 5, 2026) is the only independent measurement found:

- Anthropic is likely improving its models' capabilities on well-specified tasks at **~2x the rate of 2024–25**, with a plausible range of 1.3x to 3x. Anthropic's internal capability index grew 1.9x faster (95% CI 1.5 to 2.8).
- METR's best guess is that **~80% of that acceleration is due to AI**. It saw convincing evidence that the cause was not extra training compute.
- METR's own caveats: much of the data was redacted, it had no access to staff, the internal index data are sparse, and other reasonable analysis choices give anywhere from 1.1x to 2.9x.
- Public models show much less. Across public Anthropic models the trend steepened by only 1.26x (CI 0.66 to 2.16). OpenAI's public models show no change, and **across all public frontier models METR sees no obvious acceleration** ([METR Q4 2026 update](https://metr.org/blog/2026-11-20-q4-2026-capability-update/)).

#### 3. The strongest case that a fast loop is close

1. **METR found no binding bottlenecks for the next 12 months.** That covers algorithms, training compute, experiment compute and data. It warns of "a significant risk" of even faster acceleration, though it says its view on bottlenecks "changed several times".
2. **The length of tasks AI can do is growing fast.** METR's task time horizons double about every 3.6 months, and every 1.65 months on its verifiable subset (very wide CI). Frontier models reach about 27 hours.
3. **Models predict an explosion once research is fully automated.** [Forethought (Eth & Davidson, 2025)](https://www.forethought.org/research/will-ai-r-and-d-automation-cause-a-software-intelligence-explosion) judges a software intelligence explosion "at least decently likely" once AI fully automates AI research, holding hardware fixed and assuming no policy brakes. The [follow-up by Davidson & Houlden](https://www.forethought.org/research/how-quick-and-big-would-a-software-intelligence-explosion-be) gives:
   - ~60% that more than 3 years of progress gets compressed into 1
   - ~20% for more than 10 years

   Forethought calls this a rough calculation good to one significant figure at most.
4. **Narrow ML-engineering tasks already beat humans.** The 52x vs 4x and RE-Bench results above show this.

#### 4. The strongest case that bottlenecks slow it

1. ***r* is right at the threshold.** Forethought's best guess for *r* is 1 to 4 overall, but **0.5 to 2 once hardware is held fixed**, so the tipping point sits inside the range. Epoch AI's computer-vision estimate has a median of 1.4 (5th to 95th percentile 0.8 to 2.4). Its [chess-engine estimate](https://epoch.ai/publications/do-the-returns-to-software-rnd-point-towards-a-singularity) is 0.83 **[unverified]**.
2. **Compute and experiments.** In Forethought's words: "Take away the continued expansion of computing power, and maybe most of the software gains also dry up." Some innovations only pay off at large scale, so they can't be confirmed with small, cheap experiments ([Epoch](https://epoch.ai/gradient-updates/the-least-understood-driver-of-ai-progress)) **[unverified]**. [UK AISI](https://www.aisi.gov.uk/blog/technical-primer-how-ai-is-being-used-to-build-ai) adds that experiments which depend on each other's results gain little from running many agents in parallel, and that AI agents and experiments compete for the same chips **[unverified]**.
3. **Human oversight is already the bottleneck.** [Anthropic](https://www.anthropic.com/institute/recursive-self-improvement) reports that human code review has become the new constraint, as Amdahl's law predicts: the steps that aren't sped up cap the overall pace. Anthropic's own most likely scenario is compounding efficiency gains with humans still setting research direction. It calls full recursive self-improvement plausible but gives no date.
4. **Benchmarks miss real research work.** The [International AI Safety Report](https://arxiv.org/abs/2602.21012) notes that benchmarks leave out unclear goals and the long wait to learn whether a change actually improved a model **[unverified]**.
5. **The data so far look like "combustion", not "explosion".** About 2x at one lab, weaker in public data, and a 1% training-time gain at Google.

#### 5. How labs and governments treat it as a safety and policy issue

Most of this section is **[unverified]**: the workflow extracted these claims from primary sources but did not check them.

##### Labs

- **[Anthropic's Responsible Scaling Policy (RSP)](https://www.anthropic.com/rsp)**
  - It has AI R&D capability thresholds. AI R&D-4 is fully automating entry-level AI research; AI R&D-5 is dramatically accelerating effective scaling.
  - v3.1 (Apr 2026) defined the threshold as compressing two years of 2018–2024 progress into one year. v3.4 (Jul 2026) revised it again.
  - Crossing AI R&D-4 requires an affirmative safety case on misalignment.
  - Anthropic judged in Feb 2026 that Opus 4.6 does not cross AI R&D-4. In April 2026 it said ruling AI R&D-4 out was "becoming increasingly difficult".
  - **On Dec 10, 2026 it raised its rating of catastrophic risk from automated AI R&D from "low" to "uncertain"**, citing the growing consequences of model theft.
- **[OpenAI's Preparedness Framework v2](https://openai.com/index/updating-our-preparedness-framework/) (Apr 2025)**
  - "AI Self-improvement" is one of only three tracked risk categories, alongside bio/chem and cyber.
  - At the Critical level, development halts until safeguards meet the Critical standard.
  - OpenAI also says it may relax its requirements if a competitor ships a high-risk system without comparable safeguards.
- **Others:** Google DeepMind ("ML R&D"), Microsoft, Amazon and Magic all track automated AI R&D in their safety frameworks ([International AI Safety Report 2026](https://arxiv.org/abs/2602.21012)).

##### Governments and international bodies

- **[UK AI Security Institute (Nov 2026 primer)](https://www.aisi.gov.uk/blog/technical-primer-how-ai-is-being-used-to-build-ai)**
  - Separates *AI R&D automation* from *RSI* (full automation with no human involvement).
  - Warns that some properties that make AI systems monitorable weaken as models get more capable, so human sign-off risks becoming "a formality".
  - Flags a transparency gap: if internal capabilities run ahead of public releases, governments may underestimate how soon risks arrive. AISI says it is working with developers on transparency practice.
- **[International AI Safety Report 2026 (Bengio et al.)](https://arxiv.org/abs/2602.21012)**
  - Names how little anyone understands these feedback loops as a key evidence gap.
  - Warns that "decades of progress could happen in years" if each advance speeds up the next.
  - Reports that forecasting experts put 20% (median) on six years of progress compressed into two; superforecasters put 8%.
- **[EU AI Act, Code of Practice for general-purpose AI](https://artificialintelligenceact.eu/code-of-practice-overview/):** automated AI R&D is not named as its own risk. It falls under "loss of control", one of the default systemic risks that providers must assess.
- **US:** no source on US federal or CAISI policy turned up.

#### Bottom line

AI is now doing most of the *coding* at frontier labs and a growing share of other R&D work. The one independent measurement shows real but modest acceleration: about 2x at Anthropic, mostly due to AI. There is no sign yet across all labs. Whether this becomes an explosion depends on whether *r* > 1 with hardware fixed, and that is still unresolved. In the meantime, human review is both the main brake and the main safeguard. Labs now formally treat automated AI R&D as a top-tier risk category. Anthropic moved its rating to "uncertain" on Dec 10, 2026. Governments are still mostly asking for transparency rather than regulating.

---

I didn't run the three-agent check on the policy claims (section 5) or the Epoch, AISI and Safety Report claims in section 4, and I found nothing on US policy. Most of the acceleration data are self-reported by Anthropic, and Anthropic published them around its IPO filing.

## Sources

| Source | Checked | Notes |
|---|---|---|
| [I.J. Good, 1965](https://quoteinvestigator.com/2022/01/04/ultraintelligent/) | Yes | Good's "intelligence explosion", "the last invention that man need ever make" and the "docile enough" proviso, citing Advances in Computers vol. 6, 1965. |
| [The Coming Technological Singularity](https://edoras.sdsu.edu/~vinge/misc/singularity.html) | Yes | Superhuman intelligence "within thirty years", surprised if "before 2005 or after 2030"; quotes Good. |
| [Intelligence Explosion Microeconomics](https://intelligence.org/files/IEM.pdf) | Yes | "Returns on cognitive reinvestment", Fermi's pile, k below 1 "intelligence fizzle", k ≈ 1+ "intelligence combustion" attributed to Hanson, "prompt critical". |
| [Forethought](https://www.forethought.org/research/will-ai-r-and-d-automation-cause-a-software-intelligence-explosion) | Yes | Definition of r, best guess ~1-4 and ~0.5-2 with hardware fixed, Epoch computer-vision median 1.4 (0.8 to 2.4), "at least decently likely", the compute quote. |
| [When AI builds itself](https://www.anthropic.com/institute/recursive-self-improvement) | Yes | Over 80% of merged code by Claude as of May 2026, 8x lines per engineer per day called an overstatement, ~3x and ~52x vs a human's 4x on the speedup task, code review as the new bottleneck, the three scenarios. |
| [METR](https://metr.org/blog/2026-11-20-q4-2026-capability-update/) | Yes | 26% of R&D led by models, OpenAI 1.6x experiment velocity (both relayed unaudited), 1.26x slope change for public Anthropic models, 0.94x for OpenAI, 3.61-month and 1.65-month doubling times, up to 27 hours. |
| [UK AISI](https://www.aisi.gov.uk/blog/technical-primer-how-ai-is-being-used-to-build-ai) | Yes | 26% and $2,400 (up 62%) figures, AI R&D automation vs RSI, dependent experiments and shared chips, monitorability weakening and oversight as "a formality", transparency gap. |
| [Google DeepMind](https://deepmind.google/discover/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/) | Yes | 23% faster kernel, 1% less Gemini training time, weeks of expert effort to days. |
| [METR](https://arxiv.org/abs/2411.15114) | Yes | Abstract: 4x human experts at 2 hours on 7 environments; humans narrowly ahead at 8 hours and 2x at 32 hours. |
| [International AI Safety Report 2026](https://arxiv.org/abs/2602.21012) | Yes | Checked in the PDF: AI routinely used for training code, hardware design and synthetic data; ambiguous goals and slow feedback; feedback loops as an evidence gap; "decades of progress"; 20% vs 8% forecasts; framework table listing Google, Amazon, Microsoft and Magic. |
| [METR's assessment of Anthropic](https://metr.org/blog/2026-11-05-anthropic-ai-rd-acceleration-assessment) | Yes | About twice the earlier rate (1.3x or 3x "would not be surprised"), AECI 1.9x (1.5-2.8), ~80% due to AI, not training compute, robustness range 1.1x-2.9x, no significant bottlenecks in 12 months. |
| [follow-up by Davidson & Houlden](https://www.forethought.org/research/how-quick-and-big-would-a-software-intelligence-explosion-be) | Yes | ~60% (57%) for more than 3 years in under 1, ~20% (18%) for more than 10; "at most one significant figure". |
| [chess-engine estimate](https://epoch.ai/publications/do-the-returns-to-software-rnd-point-towards-a-singularity) | Yes | r of about 0.83 (SE 0.15) from Stockfish data. |
| [Epoch](https://epoch.ai/gradient-updates/the-least-understood-driver-of-ai-progress) | Yes | Innovations that look good only at scale, and the compute bottleneck for fast software progress; the author calls the evidence shaky. |
| [Anthropic's Responsible Scaling Policy (RSP)](https://www.anthropic.com/rsp) | Yes | Two AI R&D levels (entry-level automation, dramatic acceleration of effective scaling), v3.4 threshold revision, affirmative case at AI R&D-4, Opus 4.6 below it, Dec 10 2026 move from "low" to "uncertain" citing theft. See Review notes for two dating slips. |
| [OpenAI's Preparedness Framework v2](https://openai.com/index/updating-our-preparedness-framework/) | Yes | AI Self-improvement as one of three Tracked Categories, safeguards during development at Critical, may adjust if a rival ships without comparable safeguards. |
| [EU AI Act, Code of Practice for general-purpose AI](https://artificialintelligenceact.eu/code-of-practice-overview/) | Yes | Appendix 1.4 lists loss of control with CBRN, cyber offence and harmful manipulation; automated AI R&D is not named. |

## Review notes

Every source was opened. Some wording in the report doesn't match its source:

- **RSP, April 2026 quote:** "confidently ruling out this threshold is becoming increasingly difficult" is in the RSP page's Feb 10, 2026 entry, not an April 2026 one.
- **RSP, v3.1:** the "two years of 2018-2024 progress into one year" wording is v3 wording that v3.1 clarified, not a new v3.1 definition. The RSP page doesn't number the two levels; the AI R&D-4/AI R&D-5 labels come from the extraction.
- **OpenAI, Critical level:** OpenAI's post says Critical systems need safeguards during development. "Halts" comes from the International AI Safety Report's summary of the framework, not from OpenAI's post.
- **METR Q4, "under 1%":** METR says "up from near zero in January".
- **Anthropic, scenarios:** Anthropic says "we're likely heading into" the compounding-gains scenario, not that it is the most likely.
- **Rejected claims:** the research process rejected two claims 1-2. One was a summary of the RE-Bench result that human advantage returns at longer horizons, but the RE-Bench abstract does give the 8-hour and 32-hour figures the report uses. The other was that METR's public evidence can't rule out drastic acceleration within a couple of years, which the report does not use.
