AI code review uses language models to review merge requests and pull requests, either as a single-pass bot or as a separate reviewer set up to find what is wrong with a change. This topic covers how well these reviewers catch defects, how noisy they are, what they cost and how teams wire them into a merge pipeline, including adversarial setups such as fresh-context, cross-model and reviewer-plus-critic review.

## Key points

- "Adversarial review" covers three separate changes, a fresh-context reviewer, a different model and a critic loop, and they have different effects. ([AI Code Review Report Dec 2026](AI-Code-Review-Report-Dec-2026.md))
- A model judging code in the session that wrote it is biased toward approving it; a fresh context largely removes the bias. ([AI Code Review Report Dec 2026](AI-Code-Review-Report-Dec-2026.md))
- Cross-model review helps only when the reviewer is at least as strong as the author model: Opus 4.7 raised GPT-5.5 drafts from 71.6% to 89.7%, while the reverse lowered Opus drafts from 91.4% to 82.8%. ([AI Code Review Report Dec 2026](AI-Code-Review-Report-Dec-2026.md))
- A naive reviewer-plus-critic loop scored worst on 100 real PRs; forcing every objection to cite code made it best, by about 0.04 F1. ([AI Code Review Report Dec 2026](AI-Code-Review-Report-Dec-2026.md))
- Single-pass review bots are noisy: AI suggestions were adopted 16.6% of the time against 56.5% for human ones. ([AI Code Review Report Dec 2026](AI-Code-Review-Report-Dec-2026.md))

## Open questions

- Which vendors ship a fresh-context, cross-model or critic-loop reviewer for merge requests, and how many teams use one?
- On real merge requests with production defects as ground truth, does a fresh-context or cross-model reviewer catch more than a single-pass bot or a human, and what does it add in cost and time to merge?
- Does a hostile "find what is wrong" prompt change precision or recall compared with a neutral prompt, with the same model and context?
- How much repository context should a fresh-context reviewer get: the diff only, whole files, the full repository or the ability to run tests?

## Reports

Newest first.

| Date | Report | Tool | Model | Status |
|---|---|---|---|---|
| 2026-12-16 | [AI Code Review Report Dec 2026](AI-Code-Review-Report-Dec-2026.md) | Claude Code /deep-research | `claude-opus-5-5` | Unreviewed |
