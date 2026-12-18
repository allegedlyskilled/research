Agent skills are folders of instructions, scripts and resources that a coding agent loads when a task calls for them, usually described by a SKILL.md file. This topic covers the format, which tools read it, how skills are discovered and triggered, and how people write, test and share them.

## Key points

- Nearly every major coding agent reads SKILL.md skills. The portable core is `name`, `description` and a Markdown body. ([Agent Skills Report Dec 2026](Agent-Skills-Report-Dec-2026.md))
- `.agents/skills/` is the shared folder most tools read. Claude Code's docs, as checked, mention only `.claude/skills/`, so shipping skills in both is the safe choice. ([Agent Skills Report Dec 2026](Agent-Skills-Report-Dec-2026.md))
- The most common failure is a skill not being used when it should be. Test triggering with near-miss queries and compare runs with and without the skill. ([Agent Skills Report Dec 2026](Agent-Skills-Report-Dec-2026.md))
- Open skill registries have hosted malicious skills. Pin installs to a commit and read every file. ([Agent Skills Report Dec 2026](Agent-Skills-Report-Dec-2026.md))
- Agent Skills has moved to the Linux Foundation's Agentic AI Foundation. The first report had the 22 October 2026 donation as announced but not confirmed finished; the second found Anthropic's changelog saying "We've donated" and the project's own governance document, adopted 4 November 2026, which says it "will be established" as an LF Projects series. ([Agent Skills Report Dec 2026](Agent-Skills-Report-Dec-2026.md), [Agent Skills Report Dec 2026 2](Agent-Skills-Report-Dec-2026-2.md))
- The adoption figures of 1 million skills, nearly 280 million installs and 70+ platforms are self-reported. The first report gives them as Anthropic's own; the second run rejected them 1–2, though Anthropic's posts say them word for word and Vercel gives the same skill and install counts for skills.sh alone. ([Agent Skills Report Dec 2026](Agent-Skills-Report-Dec-2026.md), [Agent Skills Report Dec 2026 2](Agent-Skills-Report-Dec-2026-2.md))
- Activation is the model's own judgment, not keyword matching, so the description decides whether a skill fires. No checked source measures how often skills fire wrongly. ([Agent Skills Report Dec 2026 2](Agent-Skills-Report-Dec-2026-2.md))

## Open questions

- How portable is a skill between different agents in practice?
- What makes a skill trigger reliably without being loaded when it isn't needed?
- How many skills are published and installed across registries, measured independently rather than reported by the registries, and which directories dominate?
- Are there published false-positive and missed-trigger rates for skills, from with-and-without runs or trigger tests?
- Do public skill registries, or any the Agentic AI Foundation governs, scan, sign or review submitted skills?
- Which clients gate project-level skills on a trust check, and how do they sandbox skill scripts?

## Reports

Newest first.

| Date | Report | Tool | Model | Status |
|---|---|---|---|---|
| 2026-12-18 | [Agent Skills Report Dec 2026 2](Agent-Skills-Report-Dec-2026-2.md) | Claude Code /deep-research | `claude-opus-5-5` | Unreviewed |
| 2026-12-15 | [Agent Skills Report Dec 2026](Agent-Skills-Report-Dec-2026.md) | Claude Code /deep-research | `claude-opus-5-5` | Unreviewed |
