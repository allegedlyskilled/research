AI agents that keep working without a person watching, started by a schedule or an event, and how much they should be allowed to do without asking. This topic covers levels of autonomy, background and scheduled agent products, how long agents can work alone, how autonomy is controlled, and who is accountable.

## Key points

- Agents that start on a schedule or an event and run with nobody watching were shipping products in 2026. Anthropic launched routines in Claude Code as a research preview on 14 April 2026, now called cloud scheduled tasks: a saved prompt, repositories and connectors that run on a schedule, from an API call or on a GitHub event, with the user's laptop closed. This is the one product the report checked in detail. ([Dec 2026 report](Agent-Autonomy-Report-Dec-2026.md))
- In that product, as documented in December 2026, cloud runs start in auto mode, where a classifier model allows or blocks actions in place of a person. A run waits for a person only when an action matches an "ask" rule or blocks pile up. Connectors are included by default and can write, and the limits are hourly (100 scheduled runs an hour per account), not the daily caps per plan given at launch. ([Dec 2026 report](Agent-Autonomy-Report-Dec-2026.md))
- Anthropic reported in March 2026 that users accept 93% of permission prompts, and that its auto-mode classifier wrongly blocked 0.4% of real internal actions but missed 17% of 52 real actions that went beyond what the user authorized. Anthropic says it is not a replacement for careful human review of high-stakes systems. These are the vendor's own figures. ([Dec 2026 report](Agent-Autonomy-Report-Dec-2026.md))
- METR's time horizon measures how hard a task, in skilled human hours, an agent finishes half the time, not how long it can safely run alone. METR's November 2026 update put Opus 5.5 at 39 hours and GPT-6 Astra at 40 hours, with 95% intervals running past 1,000 hours, and fitted a doubling time of about 3.6 months. Most of its long task times are researchers' estimates, not measured human times. ([Dec 2026 report](Agent-Autonomy-Report-Dec-2026.md))
- A 2026 preprint found agents that did well on short and medium tasks broke down on long ones, with success dropping sharply past a point instead of falling gradually, as small errors compounded and agents ignored constraints still in their context. It measures length in linked subtasks, not hours. ([Dec 2026 report](Agent-Autonomy-Report-Dec-2026.md))
- In Claude Code's scheduled tasks, anything a task does through GitHub or connectors "appears as you", under the account of the person who set it up. That settles whose name is on an action, not who is legally liable; the report found only unchecked leads on liability, regulation and jobs. ([Dec 2026 report](Agent-Autonomy-Report-Dec-2026.md))

## Open questions

- How often do automated approval systems let harmful actions through on long unattended runs?
- Who is liable when an agent acting under a person's identity causes harm?
- Does a METR time horizon say anything about real run length and reliability on open-ended work that can't be checked automatically?
- As people move from approving each action to governing systems, do jobs built on reviewing work shrink, or turn into audit and policy roles?

## Reports

Newest first.

| Date | Report | Tool | Model | Status |
|---|---|---|---|---|
| 2026-12-21 | [Agent Autonomy Report Dec 2026](Agent-Autonomy-Report-Dec-2026.md) | Claude Code /deep-research | `claude-opus-5-5` | Unreviewed |
