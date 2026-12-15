Agent skills are folders of instructions, scripts and resources that a coding agent loads when a task calls for them, usually described by a SKILL.md file. This topic covers the format, which tools read it, how skills are discovered and triggered, and how people write, test and share them.

## Key points

- Nearly every major coding agent reads SKILL.md skills. The portable core is `name`, `description` and a Markdown body. ([Agent Skills Report Dec 2026](Agent-Skills-Report-Dec-2026.md))
- `.agents/skills/` is the shared folder most tools read. Claude Code's docs, as checked, mention only `.claude/skills/`, so shipping skills in both is the safe choice. ([Agent Skills Report Dec 2026](Agent-Skills-Report-Dec-2026.md))
- The most common failure is a skill not being used when it should be. Test triggering with near-miss queries and compare runs with and without the skill. ([Agent Skills Report Dec 2026](Agent-Skills-Report-Dec-2026.md))
- Open skill registries have hosted malicious skills. Pin installs to a commit and read every file. ([Agent Skills Report Dec 2026](Agent-Skills-Report-Dec-2026.md))

## Open questions

- How portable is a skill between different agents in practice?
- What makes a skill trigger reliably without being loaded when it isn't needed?

## Reports

Newest first.

| Date | Report | Tool | Model | Status |
|---|---|---|---|---|
| 2026-12-15 | [Agent Skills Report Dec 2026](Agent-Skills-Report-Dec-2026.md) | Claude Code /deep-research | `claude-opus-5-5` | Unreviewed |
