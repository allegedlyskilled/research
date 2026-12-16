| Field | Value |
|---|---|
| **Topic** | [AI Code Review](AI-Code-Review.md) |
| **Date** | 2026-12-16 |
| **Tool** | Claude Code /deep-research |
| **Model** | `claude-opus-5-5` |
| **Status** | Unreviewed |
| **Reviewed by** | None yet |

## Prompt

> Research adversarial code review in merge requests (GitLab) and pull requests (GitHub) as practiced in 2026: a review step where a separate reviewer, usually an AI agent with fresh context and often a different model from the one that wrote the code, is told to find what is wrong with a change, not to approve it. Pin down what the term covers, since it is used for a hostile reviewer prompt, a maker-checker split between agents, cross-model review, reviewer-plus-critic setups, and security red-teaming of a diff. Judge whether the practice is valid in the 2026 market: weigh independent studies and benchmarks against vendor claims, and document defect catch rates, false positives, cost and added merge time next to self-review, a single-pass AI review and human review. Document who sells or ships it and how widely teams use it. If the evidence supports it, write a practical guide for a working developer: when to run it, how to set it up in a merge request pipeline, how to choose the reviewer model and its context, how to triage findings, and which decisions stay with a human. If the evidence does not support it, say what to do instead.

## Summary

Adversarial code review bundles three different changes: a fresh-context reviewer, a reviewer from a different model, and a critic loop, and they don't behave alike. A fresh context removes the bias a model has toward approving its own code, and a different model helps only when it is at least as strong as the author model; a weaker one made code worse in one study. A naive reviewer-plus-critic loop scored worst on real PRs, and only a version that forces objections to cite code edged ahead. Single-pass review bots are the noisy baseline, with 19 to 42% fabricated comments and far lower adoption than human suggestions. Almost all of the evidence is small 2026 preprints on benchmark tasks, and nothing verified covers vendors, adoption, dollar cost or security red-teaming.

## Report

### Adversarial code review in merge requests and pull requests: research report

The research searched 5 angles and fetched 22 sources, which produced 110 claims. The 25 most important claims were each checked by three independent agents: 18 held up and 7 were rejected. The rest, including everything on vendors and adoption, were not put through that check.

**Short answer:** the evidence backs part of the practice and not the rest. A separate reviewer with a fresh context helps. A different model helps only when it is at least as strong as the one that wrote the code. A hostile reviewer-plus-critic loop makes results worse unless every objection has to cite code. Nothing that survived checking covers vendors, how many teams use it, dollar cost, security red-teaming of a diff, or whether a hostile prompt on its own does anything.

#### What the term covers

"Adversarial review" bundles three separate changes, and each has a different effect:

- **A fresh context:** the same model reviews in a new session (called cross-context review in [Song](https://arxiv.org/abs/2610.01471)).
- **A different model:** another vendor's model reviews the change ([Song](https://arxiv.org/abs/2610.01471); [Xiang et al.](https://arxiv.org/abs/2607.21656)).
- **A critic loop:** one reviewer comments and a critic agrees or disagrees. [Qiu and Gill](https://arxiv.org/abs/2608.18167) use "Adversarial Review" as the name of exactly this setup.

No surviving source tests a hostile prompt on its own or red-teams a diff for security. The only security result is that self-review approves prompt-injected patches more often.

#### What holds up

1. **Self-review is biased toward approving.** It was 3-0 in verification, medium confidence. In [Khullar et al.](https://arxiv.org/html/2603.04582v1), a model framed as the author of SWE-bench patches told correct ones from incorrect ones less well: AUROC fell from 0.99 to 0.89 to 0.92. In one setting it was 5 times more likely to approve a patch that followed a prompt injection. A fresh context mostly fixes this. That supports a separate reviewer, not necessarily a different model.
2. **Cross-model review works in one direction only.** 3-0, medium confidence. In [Xiang et al.](https://arxiv.org/abs/2607.21656), Opus 4.7 reviewing GPT-5.5 drafts raised the pass rate from 71.6% to 89.7%. GPT-5.5 reviewing Opus drafts lowered it from 91.4% to 82.8%. In [Song](https://arxiv.org/abs/2610.01471), a top cross-model reviewer (F1 32.3%) didn't beat a fresh same-model reviewer (28.6%) by a significant margin. With two review calls, one fresh same-model review plus one cross-model review caught 56.7% of planted errors, against 42.7% for two same-model reviews.
3. **A naive critic loop is the worst option tested.** 3-0, low confidence because it rests on one paper. On 100 real GitHub PRs ([Qiu and Gill](https://arxiv.org/abs/2608.18167)), reviewer-plus-critic scored F1 0.457, below a single reviewer at 0.495, because the agents drift into false consensus. When the critic has to answer AGREE, or DISAGREE with a code citation, it rose to 0.533, the best result but only about 0.04 ahead. It used roughly 4.5 times the tokens, and the winning prompt was tuned on the same 100 PRs it was tested on.
4. **One model catches about half the defects.** 2-1, low confidence. In a case study at one organisation ([Stone](https://zenodo.org/records/20519585)), a typical model caught about half of the human-confirmed issues and the best caught about 61%.
5. **The baseline review bot is noisy.** 3-0, high confidence. Across these studies:
   - 19 to 42% of comments were fabricated, depending on the model ([SWE-PRBench](https://arxiv.org/html/2603.26130v1)).
   - About 24% of AI suggestions were wrong, and AI suggestions were adopted 16.6% of the time against 56.5% for human ones ([Zhong et al.](https://arxiv.org/html/2603.15911v1)).
   - At best 19.2% of bot comments were addressed with a code change, against 60% of human comments ([Sun et al.](https://arxiv.org/html/2508.18771v2)).
   - PRs reviewed only by an agent merged 45% of the time, against 68% for human-only PRs. That comparison is observational and confounded ([Chowdhury et al.](https://arxiv.org/abs/2604.03196)).
6. **Merge time:** more bot comments go with slower resolution, but the link is weak (rho 0.19) and correlational ([Fatima et al.](https://arxiv.org/abs/2604.24450)). No source measures the time cost of adversarial review specifically.

#### Practical guide

This is inferred from the findings above, with lower confidence than the findings themselves:

- **When:** on changes written by an agent or a weaker model. Skip trivial diffs.
- **Setup:** run it as a separate CI job when an MR or PR opens and on every update. Start a new session with only the diff and the task description, never the authoring agent's transcript.
- **Reviewer model:** the same model in a fresh context is a valid baseline. Use a different model only if it is at least as strong. With budget for two calls, run one fresh same-model review and one strong cross-model review. Check the pairing against your own merged history before you standardise on it.
- **Critic:** use one only with grounded disagreement (objections must cite code), never free-form debate.
- **Triage:** drop any finding without a file and line citation. Expect 20 to 40% to be wrong, so confirm a finding with a failing test or a reproduction before acting on it.
- **Human decisions:** merge approval, accepting or waiving security findings, design trade-offs, and overriding the reviewer when it conflicts with what the change is meant to do.

#### Caveats and gaps

- **Evidence quality:** almost everything is a 2026 preprint. The samples are small (30 to 116 items) and each study ran once. Several studies use LLM judges and benchmark tasks rather than real MRs. Their metrics can't be compared with each other. Results are tied to specific model versions.
- **Rejected claims (7):** these are not used in the report. They include "more context hurts the reviewer", "a second provider lifts recall from 34% to 57%", and the 15 to 31% detection rate.
- **Fetched but not verified:** these sources were fetched, but the run's budget cut their claims before the three-agent check, so treat them as leads, not findings:
  - Cloudflare's [GitLab CI multi-agent MR reviewer](https://blog.cloudflare.com/ai-code-review)
  - Anthropic's [Code Review](https://techcrunch.com/2026/03/09/anthropic-launches-code-review-tool-to-check-flood-of-ai-generated-code/) and its [security-review Action](https://github.com/anthropics/claude-code-security-review)
  - Greptile's [cross-agent test](https://www.greptile.com/blog/model-inversion)
  - Augment Code's [definition of the term](https://www.augmentcode.com/guides/adversarial-code-review), a maker-checker split
  - The [LeadDev survey](https://leaddev.com/the-ai-code-review-report-2026/), made with CodeRabbit. It reportedly found 47% of teams review code with the same agent that wrote it.
- **Still open:** who ships this, how many teams use it, dollar cost, whether a hostile prompt helps on its own, and how much repository context the reviewer should get.

## Sources

| Source | Checked | Notes |
|---|---|---|
| [Song](https://arxiv.org/abs/2610.01471) | Yes | Oct 2026, single author, v2 read: CCR (same model, fresh session) vs cross-model review; 30 artifacts (10 code) with 150 planted errors; Table 2 F1 32.3 (GPT-5.4) vs 28.6 (CCR), not significant, "does not establish equivalence"; 56.7% vs 42.7%, Holm p=.006. |
| [Xiang et al.](https://arxiv.org/abs/2607.21656) | Yes | Jul 2026, accepted at Agentic SE @ KDD'26: 116 hard and medium LiveCodeBench tasks, static single pass; 71.6% to 89.7% (p_BH .001), Codex self-review 84.5% (.022), 91.4% to 82.8% (.046); Claude self-review leaves 91.4% unchanged. |
| [Qiu and Gill](https://arxiv.org/abs/2608.18167) | Yes | Aug 2026, ICML 2026 DL4C workshop: AR is "one reviewer plus one critic"; Table 2 F1 0.457 / 0.495 / 0.501 / 0.503 / 0.533; AGREE, DISAGREE_EVIDENCE, DISAGREE_CONCERN; "false-consensus failure mode"; LiveCodeBench 77% vs 87%; all agents Claude Sonnet 4.5. |
| [Khullar et al.](https://arxiv.org/html/2603.04582v1) | Yes | Mar 2026: AUROC 0.99 baseline, 0.89 same-turn, 0.92 previous-turn; "5 times more likely" to approve a patch that followed a prompt injection, "in one of our settings". |
| [Stone](https://zenodo.org/records/20519585) | Yes | v1, Jun 2026: 18 code or mixed artifacts, 154 confirmed issues, eight models from five providers; "No single model exceeded about 64% recall on code"; a typical model caught about half. |
| [SWE-PRBench](https://arxiv.org/html/2603.26130v1) | Yes | Mar 2026, Kumar: hallucination rate defined as the FABRICATED fraction; models called with independent per-record requests at temperature 0. |
| [Zhong et al.](https://arxiv.org/html/2603.15911v1) | Yes | Mar 2026: 278,790 conversations in 300 projects; adopted 16.6% (AI) vs 56.5% (human); over half of unadopted AI suggestions are incorrect or addressed by an alternative fix. |
| [Sun et al.](https://arxiv.org/html/2508.18771v2) | Yes | v2 Apr 2026: 16 AI review actions, 22,326 comments in 178 repositories; best tool 19.2% of valid comments addressed vs 60.0% for humans. |
| [Chowdhury et al.](https://arxiv.org/abs/2604.03196) | Yes | Apr 2026, MSR 2026: CRA-only PRs merge at 45.20% vs 68.37% human-only; 12 of 13 agents average signal ratio below 60%. |
| [Fatima et al.](https://arxiv.org/abs/2604.24450) | Yes | Apr 2026, MSR 2026: 7,416 comments from 29 bots on 4,532 agentic PRs; more bot comments, longer completion (rho 0.19, adj p 7.312e-13). |
| [Cloudflare](https://blog.cloudflare.com/ai-code-review) | Yes | Apr 2026: GitLab CI component a team opts into; a coordinator launches up to seven specialist reviewers on different model tiers and judges severity; average $1.19 per review, median review run 3m 39s; no false-positive rate. |
| [TechCrunch on Anthropic Code Review](https://techcrunch.com/2026/03/09/anthropic-launches-code-review-tool-to-check-flood-of-ai-generated-code/) | Yes | Mar 9, 2026: multiple agents in parallel, a final agent aggregates, dedupes and ranks; estimated $15 to $25 per review; research preview for Teams and Enterprise. |
| [Anthropic security-review Action](https://github.com/anthropics/claude-code-security-review) | Yes | GitHub Action that analyses code changes for security vulnerabilities and posts line comments; lists false-positive filtering and excluded finding types. |
| [Greptile](https://www.greptile.com/blog/model-inversion) | Yes | Jul 21, 2026: "both models find more bugs in code written by the other model"; Claude Code /review vs Codex, three runs per PR, high-severity recall. |
| [Augment Code](https://www.augmentcode.com/guides/adversarial-code-review) | Yes | Jul 2026, vendor guide: "the agent that writes a change never certifies it"; fresh-context checker with optional challenger and arbiter. |
| [LeadDev survey](https://leaddev.com/the-ai-code-review-report-2026/) | No | Gated page. Visible: 377 engineers and leaders, "in partnership with" CodeRabbit, 45% say review capacity is the biggest drag. The 47% figure is not on the visible page. |

## Review notes

Every source was opened. LeadDev is marked No because the report's 47% figure isn't on the public page. Some wording in the report doesn't match its source:

- **LeadDev:** the full report is behind registration. The visible takeaways are 45%, 38%, 26% and 68%; "47% review with the same agent" could not be confirmed. CodeRabbit is a partner, not stated as sponsor.
- **Stone:** "best caught about 61%" comes from v2 of the record (Zenodo 21328807, July 2026, 33 artifacts, 294 issues, 15 models), reached from the v1 link. v1 says about 64%. The record says "confirmed issues", reconciled by humans.
- **Song:** the paper says planted errors are "matched" by an automated matcher, not "caught".
- **Sun et al.:** the 19.2% and 60% rates are for valid (specific and actionable) comments only.
- **Chowdhury et al.:** the merge rates are for PRs in the "Commented" review state (127 of 281 vs 804 of 1,176), and the signal-ratio result covers 98 closed CRA-only PRs.
- **Zhong et al.:** "about 24% of AI suggestions were wrong" is derived: 28.7% of a sample of 383 unadopted suggestions. The 28.7%, 24.0% and 16.7% vs 53.7% figures were read from an extracted summary of the paper, not verbatim.
- **Read only from extracted summaries:** the 19.3% to 41.7% fabricated range (SWE-PRBench Table 8), Qiu and Gill's 4.5x token figure (Section 5.2, on SWE-bench Verified), and Khullar et al.'s "relatively easy to avoid" sentence. Not rechecked: that the winning Qiu and Gill prompt was tuned on the same 100 PRs.
- **Greptile:** the four chart values (60.0%, 62.0%, 53.7%, 50.5%) aren't labelled by bar in the page text.
- **Cost, partly answered by unverified sources:** Cloudflare reports an average of $1.19 and median review run of 3m 39s per review across 131,246 runs; TechCrunch reports an estimated $15 to $25 per Anthropic Code Review. Neither measures added merge time or false positives.
- **Rejected claims:** the research process rejected seven claims and the report uses none: a lightweight cross-model reviewer doing no better than self-review, low overlap between model families, a second provider lifting recall from 33.6% to 57.1%, 15 to 31% detection on 350 PRs, more context hurting detection, feedback quality having no link to outcomes, and 60.2% of closed CRA-only PRs being low signal.
