| Field | Value |
|---|---|
| **Topic** | [Agent Harnesses](Agent-Harnesses.md) |
| **Date** | 2026-12-22 |
| **Tool** | Claude Code /deep-research |
| **Model** | `claude-fable-5-2` |
| **Status** | Unreviewed |
| **Reviewed by** | None yet |

## Prompt

> Survey the state of practice in AI agent harnesses as of late 2026. An agent harness is the software wrapped around an AI model that turns it into a working agent: the loop, tools, system instructions, context and memory management, and permission and safety rules. Document, from primary sources (official docs, repositories, vendor engineering posts) where possible: (1) the main coding harnesses from the AI labs (such as Claude Code, OpenAI Codex CLI, Gemini CLI) and from independent and open-source projects (such as Cursor, OpenCode, Aider, Cline, Amp, Goose, OpenHands, Pi, mini-SWE-agent), and what each is; (2) the main harnesses for general, non-coding work (such as computer-use and browser agents, desktop or cowork-style agents, Manus-style general agents); (3) the software kits for building custom harnesses (such as the Claude Agent SDK, OpenAI Agents SDK, Google ADK, LangChain Deep Agents and LangGraph, Vercel AI SDK, Pydantic AI and others), and which models each supports; (4) how these differ in design: the agent loop, built-in tools, how context is compacted and memory is stored, subagents, extension points such as MCP, skills, hooks and plugins, and open versus closed source; (5) how their permission and safety designs differ: approval modes, sandboxing (operating-system sandboxes, containers, cloud VMs), allow and deny rules, network restrictions, defenses against prompt injection, and any published evidence on how well these work. Do not cover benchmark comparisons of the same model in different harnesses, the definition of harness engineering, or vendor lock-in arguments; those are already researched. The named products are examples, not a required or complete list: report what the sources actually show, and flag products that have been renamed, discontinued or changed.

## Summary

This report describes four coding harnesses from their own documentation: Claude Code with the Claude Agent SDK, OpenAI Codex, Gemini CLI and OpenCode, and notes that Roo Code appears to have been discontinued. The three lab harnesses run the same basic loop of model calls and tool calls, and differ most in safety design: Codex relies first on operating-system sandboxes with network off by default, the Claude Agent SDK on permission modes, allow and deny rules and a classifier, and Gemini CLI offers several sandbox backends but its default macOS profile leaves file reads and network open. Be careful with the coverage: nothing here covers non-coding harnesses, the other coding harnesses, building kits other than the Claude Agent SDK, or defenses against prompt injection. Every finding is what a vendor documents, not behaviour anyone tested, and no source measures how well any of these safety designs work. These products change often, so the details date quickly.

## Report

### Agent harnesses: coding harnesses and their permission and safety design

#### Summary

The 23 verified claims cover only four coding harnesses (Claude Code with the Claude Agent SDK, OpenAI Codex, Gemini CLI and OpenCode) plus one discontinuation (Roo Code), so this pass answers parts of questions 1, 3, 4 and 5 and nothing on question 2. All three lab harnesses run the same basic loop of model calls and tool calls until no tool call remains, and extend through MCP, skills, hooks and subagents, but they differ most in safety design. Codex is sandbox-first: OS-level sandboxes per platform, network off by default and protected .git/.codex paths. Claude Code and its SDK are documented mainly through permission modes, allow/deny rules and a model classifier in auto mode. Gemini CLI offers five sandbox backends, but its default macOS profile leaves reads and network open. Three product changes need flagging: Gemini CLI was replaced by Antigravity CLI for unpaid and Google One users on June 18, 2026; Codex retired the 'untrusted' approval policy and moved its docs to learn.chatgpt.com; and the Roo Code sunsetting post now redirects to a successor product, Roomote. No verified claim gives measured evidence of how well any of these safety designs work.

#### Findings

##### 1. Claude Code and the Claude Agent SDK: one agent loop

**Claim.** Claude Code and the Claude Agent SDK share one agent loop. Claude Code's docs describe it as three blended phases (gather context, take action, verify results) and gloss 'agentic harness' as the layer around the model that provides tools and manages context. The SDK bundles a native Claude Code binary in both its TypeScript and Python packages and runs the same loop: Claude calls tools, receives results and repeats until it responds with no tool calls. The loop can also end early on max_turns, max_budget_usd, an execution error or structured-output retry limits.

**Confidence:** high. **Vote:** 3-0 (claims 0, 3).

**Evidence.** Merges claims 0 and 3, both 3-0, verified against live first-party docs on 2026-12-22. The docs say the phases blend and that not every task uses all three. The bundling was not checked against the npm or PyPI package contents, and the docs say 'most installs' need no separate Claude Code install.

**Sources:** [How Claude Code works](https://code.claude.com/docs/en/how-claude-code-works), [Claude Agent SDK: agent loop](https://code.claude.com/docs/en/agent-sdk/agent-loop), [Claude Agent SDK: overview](https://code.claude.com/docs/en/agent-sdk/overview)

##### 2. Claude Code's built-in tools and extension points

**Claim.** Claude Code's built-in tools are documented in five categories: file operations, search, execution, web and code intelligence, with code intelligence requiring plugins. The SDK docs list 14 tools: Read, Edit, Write, Glob, Grep, Bash, WebSearch, WebFetch, ToolSearch, Agent, Skill, AskUserQuestion, TaskCreate and TaskUpdate. Read-only tools can run concurrently while Edit, Write and Bash run sequentially. It runs on Claude models and is extended through skills, MCP, hooks and subagents, with plugins also mentioned on the same page.

**Confidence:** high. **Vote:** 3-0 (claims 1, 4).

**Evidence.** Merges claims 1 and 4, both 3-0. Neither list is presented as exhaustive: the docs say tools 'generally' fall into five categories and that there are further orchestration tools. TaskCreate and TaskUpdate are opt-in on some models. Custom tools default to sequential unless marked readOnlyHint. Whether Claude Code can be pointed at non-Claude models through gateways was not checked.

**Sources:** [How Claude Code works](https://code.claude.com/docs/en/how-claude-code-works), [Claude Agent SDK: agent loop](https://code.claude.com/docs/en/agent-sdk/agent-loop)

##### 3. Claude Code context compaction and memory

**Claim.** Claude Code and the SDK compact context automatically near the auto-compact window by replacing older messages with a summary, and the docs warn that early instructions may be lost. Persistent rules belong in CLAUDE.md, which is re-injected on every request, and AGENTS.md can be read in its place. Auto memory loads the first 200 lines or 25KB of MEMORY.md at session start. MCP tool definitions are deferred by default and loaded on demand through tool search. A PreCompact hook and manual /compact are available.

**Confidence:** high. **Vote:** 3-0 (claims 2, 6).

**Evidence.** Merges claims 2 and 6, both 3-0, which describe the same compaction behaviour from two pages. Qualifiers: MCP deferral is a default that can be turned off (ENABLE_TOOL_SEARCH=false) and does not apply on some older models and cloud deployments; the MEMORY.md limit applies only while auto memory is on; in the SDK, CLAUDE.md loads only when settingSources enables it. This is documented behaviour, not tested behaviour.

**Sources:** [How Claude Code works](https://code.claude.com/docs/en/how-claude-code-works), [Claude Agent SDK: agent loop](https://code.claude.com/docs/en/agent-sdk/agent-loop), [Claude Code: memory](https://code.claude.com/docs/en/memory), [Claude Code: MCP](https://code.claude.com/docs/en/mcp)

##### 4. Claude Agent SDK permission modes

**Claim.** The Claude Agent SDK exposes six permission modes (default, acceptEdits, plan, dontAsk, auto, bypassPermissions) alongside allowedTools and disallowedTools rules. Auto mode uses a model classifier to allow or block the actions it reviews, such as shell commands and network requests. bypassPermissions is documented as for CI, containers or other isolated environments only.

**Confidence:** high. **Vote:** 3-0 (claim 5).

**Evidence.** Claim 5, 3-0, consistent across two official pages. Qualifiers: the classifier reviews only some actions and auto mode has model and provider limits; allowedTools is a pre-approval list, not a restriction, and does not constrain bypassPermissions; deny rules, ask rules and hooks still apply under bypassPermissions; 'isolated environments only' is guidance, not enforcement. A separate claim that Claude Code itself has four permission modes with Auto as the starting mode from v2.1.283 was refuted 0-3, so the report should not state a mode count for the Claude Code product from this pass.

**Sources:** [Claude Agent SDK: agent loop](https://code.claude.com/docs/en/agent-sdk/agent-loop), [Claude Agent SDK: permissions](https://code.claude.com/docs/en/agent-sdk/permissions)

##### 5. Codex sandboxing

**Claim.** Codex local (CLI and IDE) enforces its sandbox with OS-level mechanisms: Seatbelt via sandbox-exec on macOS, bubblewrap plus seccomp by default on Linux, and on Windows a sandbox called MXC (Microsoft Execution Containers) with 'elevated' and 'unelevated' as legacy fallbacks. config.toml exposes three sandbox modes: read-only, workspace-write and danger-full-access. Network access is off by default, including in workspace-write, and .git and .codex stay read-only inside writable roots.

**Confidence:** high. **Vote:** 3-0 (claims 7, 8, 10).

**Evidence.** Merges claims 7, 8 and 10, all 3-0. The developers.openai.com/codex URLs now 308-redirect to learn.chatgpt.com. Qualifiers: MCX preference is conditional, since the standalone CLI and enterprise deployments need prefer_mxc = true and a Windows 11 host with the capability; .agents is also protected; network-off covers local command execution only, while web search is a separate channel and Codex Cloud has network during setup; under WSL2 the Linux sandbox is used. Docs were read through a summarising fetch and not checked against shipped behaviour.

**Sources:** [Codex: agent approvals and security](https://learn.chatgpt.com/docs/agent-approvals-security), [Codex: config reference](https://learn.chatgpt.com/docs/config-file/config-reference), [Codex: Windows sandbox](https://learn.chatgpt.com/docs/windows/windows-sandbox.md)

##### 6. Codex approval policy

**Claim.** Codex's approval policy now takes on-request, never or a granular table. The 'untrusted' policy is retired and can stop the client from starting, and 'on-failure' is deprecated, so write-ups listing four approval modes are out of date. A separate approvals_reviewer setting sends eligible requests to the user or to an automatic reviewer (auto_review). On launch Codex uses 'Auto' (workspace write plus on-request approvals) for version-controlled folders and read-only for others.

**Confidence:** high. **Vote:** 3-0 (claims 9, 11).

**Evidence.** Merges claims 9 and 11, both 3-0, cross-checked against the config schema in the openai/codex repo. The documented replacement for untrusted is read-only sandbox with on-request approvals, scoped to interactive read-only use. Unresolved details: the schema also contains a third reviewer value, guardian_subagent, that the docs do not list; one leftover sentence on the docs page still mentions untrusted; the version that retired it (reported as v0.149.0 by a third-party blog) was not confirmed; and whether the launch settings are recommendations or applied defaults was not confirmed word for word.

**Sources:** [Codex: agent approvals and security](https://learn.chatgpt.com/docs/agent-approvals-security), [Codex: config reference](https://learn.chatgpt.com/docs/config-file/config-reference), [openai/codex repository](https://github.com/openai/codex)

##### 7. Codex permission profiles and network proxy

**Claim.** Codex supports named permission profiles with per-path filesystem rules (read, write, deny) and a domain allow/deny network proxy. The proxy is experimental and off by default, and once running it blocks all external destinations until allow rules are added. Profiles are a newer beta mechanism that is mutually exclusive with sandbox_mode.

**Confidence:** high. **Vote:** 3-0 (claim 12).

**Evidence.** Claim 12, 3-0, plus the profile qualification from claim 10's verifier. Important caveat: domain rules are enforced only while the proxy is running. With the proxy off, a profile with network enabled has unrestricted direct access, so this is not a default network block through domain rules. The last third of the reference page was not read.

**Sources:** [Codex: config reference](https://learn.chatgpt.com/docs/config-file/config-reference)

##### 8. Gemini CLI: changed status, extension points and safety features

**Claim.** Gemini CLI has changed status: its official docs carry a banner saying that for unpaid-tier and Google One users it was replaced by Antigravity CLI on June 18, 2026. Its documented extension points are extensions, MCP servers, Agent Skills, hooks, subagents (including remote subagents), GEMINI.md context files, persistent memory and checkpointing. Its documented safety features are sandboxing, a policy engine, trusted folders and a read-only plan mode.

**Confidence:** high. **Vote:** 3-0 (claims 13, 14, 15).

**Evidence.** Merges claims 13, 14 and 15, all 3-0. The banner is scoped to those user groups; that paid API-key and enterprise users keep Gemini CLI comes from Google's blog post and press coverage read only as search summaries. Subagents, remote subagents and plan mode carry an experimental-looking marker. The docs index is a table of contents, so it shows these features exist, not how they behave. A basic descriptive claim about Gemini CLI (npm package name and purpose) was refuted 1-2 and is left out.

**Sources:** [Gemini CLI docs](https://geminicli.com/docs/), [Google Developers Blog](https://developers.googleblog.com/)

##### 9. Gemini CLI sandbox backends

**Claim.** Gemini CLI documents five sandbox backends: macOS Seatbelt, Docker/Podman containers, a Windows native sandbox, gVisor/runsc and experimental LXC/LXD. The default macOS Seatbelt profile (permissive-open) denies by default but confines only writes, still allowing broad file reads and open network access; stricter or proxied profiles must be chosen through SEATBELT_PROFILE. It also has tool-level sandboxing for individual tool executions and a 'sandbox expansion' prompt that asks the user to approve extra permissions for one command run.

**Confidence:** high. **Vote:** 3-0 (claims 16, 17, 18).

**Evidence.** Merges claims 16, 17 and 18, all 3-0; claim 17 was cross-checked against the profile file itself. Qualifiers: gVisor runs through Docker, so it is a hardened container variant more than a separate backend; the default profile also allows writes to temp and cache directories and denies reads of Gemini token files, .env files and Docker sockets; 'complete process isolation' is the vendor's wording, not tested evidence; whether tool-level sandboxing is on by default was not checked.

**Sources:** [Gemini CLI sandbox docs](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/sandbox.md), [sandbox-macos-permissive-open.sb](https://github.com/google-gemini/gemini-cli/blob/main/packages/cli/src/utils/sandbox-macos-permissive-open.sb)

##### 10. OpenCode

**Claim.** OpenCode (repo anomalyco/opencode) is an MIT-licensed open-source coding agent with about 235k GitHub stars and 32k forks on 2026-12-22. It ships two built-in primary agents switched with the Tab key: 'build', the default with full access, and 'plan', which denies file edits by default and asks before running bash. Plan is a built-in agent with a restrictive permission preset, not a separate permission-mode setting.

**Confidence:** high. **Vote:** 3-0 (claims 19, 20, 21).

**Evidence.** Merges claims 19, 20 and 21 (3-0 each; claim 21's verifier confidence was medium because 'permission mode' was the claim's framing, not the source's). Star and fork counts came from the GitHub API. Plan is no-edit-by-default rather than strictly read-only: the docs say it may write OpenCode plan files. Built-in subagents (general, explore) also exist. The actual default permission values in source were not checked.

**Sources:** [anomalyco/opencode repository](https://github.com/anomalyco/opencode), [OpenCode docs: agents](https://opencode.ai/docs/agents/)

##### 11. Roo Code appears discontinued or pivoted

**Claim.** Roo Code appears discontinued or pivoted: its sunsetting blog post URL now returns a 301 redirect to roomote.dev, the site of Roomote, described as an open-source, self-hosted cloud coding agent 'by the creators of' Roo Code. The announcement's own text, including what shut down and when, could not be retrieved.

**Confidence:** medium. **Vote:** 3-0 (claim 22).

**Evidence.** Claim 22, 3-0 on the redirect itself. Rated medium because the substance rests on unopened secondary coverage: search summaries give an April 20, 2026 announcement and a May 15, 2026 shutdown of Cloud and Router with the extension repo archived, and those sources disagree on whether the extension gets further maintenance. No archived copy of the post was checked.

**Sources:** [Roo Code sunsetting post](https://roocode.com/blog/sunsetting-roo-code-extension-cloud-and-router), [Roomote](https://roomote.dev/)

#### Caveats

Coverage is the main limit. Only Claude Code and its SDK, Codex, Gemini CLI, OpenCode and Roo Code have verified claims. Nothing survived on Cursor, Aider, Cline, Amp, Goose, OpenHands, Pi or mini-SWE-agent; nothing on non-coding harnesses (question 2); and for building kits (question 3) only the Claude Agent SDK is covered, with no verified claims on the OpenAI Agents SDK, Google ADK, LangGraph or Deep Agents, Vercel AI SDK or Pydantic AI. No claim addresses prompt-injection defenses or published evidence of how well any safety design works; every finding describes documented design, not measured effectiveness.

Almost every finding rests on a single vendor's own documentation. That is the right source for descriptive claims, but none of it was tested against shipped behaviour. Several pages were read through a summarising fetch, not raw, and some long pages were read only in part (the Codex config reference, the Claude Code MCP page).

Two claims were refuted and are excluded: a four-mode description of Claude Code's own permission modes (0-3) and a basic description of Gemini CLI's npm package and purpose (1-2). The Claude Code product's permission modes are therefore not established here; only the SDK's six modes are.

Time sensitivity is high. All pages were fetched on 2026-12-22 and these products change often: Codex docs moved to learn.chatgpt.com, Codex's permission profiles are beta, Gemini CLI's status changed in June 2026, and GitHub star counts date quickly. Citations to developers.openai.com/codex should be updated to the new host.

#### Open questions

- What do primary sources show for the harnesses with no verified claims: Cursor, Aider, Cline, Amp, Goose, OpenHands, Pi and mini-SWE-agent, plus all non-coding harnesses (computer-use, browser, desktop and Manus-style agents)?
- Which models do the other building kits support (OpenAI Agents SDK, Google ADK, LangGraph and Deep Agents, Vercel AI SDK, Pydantic AI), and how do their loops and safety controls differ from the Claude Agent SDK?
- Is there any published, measured evidence on how well these sandboxes, classifiers (Claude auto mode, Codex auto_review) and prompt-injection defenses work, as opposed to vendor descriptions of their design?
- What are Claude Code's own current permission modes and default starting mode, and what exactly did the Roo Code sunsetting announcement say (an archived copy may settle it)?

#### Refuted claims (excluded)

These two claims failed verification. They are listed so nobody re-adds them; they are not findings of this report.

- **Refuted, vote 0-3.** "Claude Code has four documented permission modes (Auto, Manual, Accept edits, Plan); in Auto a classifier reviews actions and blocks risky ones, and from v2.1.283 Auto is the built-in starting mode for interactive terminal and VS Code sessions. Per-command allow rules go in .claude/settings.json, and file checkpoints (separate from git) allow undo but do not cover remote side effects." Source it was drawn from: [How Claude Code works](https://code.claude.com/docs/en/how-claude-code-works)
- **Refuted, vote 1-2.** "Gemini CLI is a terminal agent for Gemini models, installed via npm as @google/gemini-cli, aimed at understanding code, automating tasks and building workflows with local project context." Source it was drawn from: [Gemini CLI docs](https://geminicli.com/docs/)

#### Run statistics

5 search angles, 25 sources fetched, 115 claims extracted, 25 claims verified (23 confirmed, 2 killed, 0 unverified), 11 findings after synthesis, 1 duplicate URL, 4 dropped for budget, 107 agent calls.

## Sources

| Source | Checked | Notes |
|---|---|---|
| [How Claude Code works](https://code.claude.com/docs/en/how-claude-code-works) | Yes | Supports the three blended phases, the "agentic harness" gloss, the five tool categories with code intelligence needing plugins, Claude models, the skills, MCP, hooks and subagents extensions, automatic compaction with the warning about early instructions, CLAUDE.md and AGENTS.md, the 200 lines or 25KB of MEMORY.md, and MCP tools deferred by default. See Review notes on the refuted claim. |
| [Claude Agent SDK: agent loop](https://code.claude.com/docs/en/agent-sdk/agent-loop) | Yes | Supports the bundled binary and "most installs", the same loop repeating until a response with no tool calls, the four early endings, the 14 named tools, concurrent read-only and sequential Edit, Write and Bash, readOnlyHint, compaction, CLAUDE.md re-injected on every request, the PreCompact hook, /compact, and the six permission modes. |
| [Claude Agent SDK: overview](https://code.claude.com/docs/en/agent-sdk/overview) | Yes | Says the SDK gives "the same tools, agent loop, and context management that power Claude Code" and runs the Claude Code binary. The bundling sentence itself is on the agent loop page. |
| [Claude Code: memory](https://code.claude.com/docs/en/memory) | Yes | Supports the first 200 lines or 25KB of MEMORY.md loading while auto memory is on, AGENTS.md read in place of CLAUDE.md, and CLAUDE.md being re-injected after compaction. |
| [Claude Code: MCP](https://code.claude.com/docs/en/mcp) | Yes | Says "Tool search is enabled by default: MCP tools are deferred and discovered on demand", that ENABLE_TOOL_SEARCH=false loads all tools upfront, and that earlier models and some cloud deployments load upfront. |
| [Claude Agent SDK: permissions](https://code.claude.com/docs/en/agent-sdk/permissions) | Yes | Lists the six modes and the auto mode classifier, and supports the qualifiers: allowed_tools does not constrain bypassPermissions, and deny rules, ask rules and hooks still apply under it. |
| [Codex: agent approvals and security](https://learn.chatgpt.com/docs/agent-approvals-security) | Yes | Supports Seatbelt through sandbox-exec, bwrap plus seccomp, MXC with elevated and unelevated as legacy fallbacks, the Linux sandbox under WSL2, network off by default, read-only .git, .codex and .agents, the retired untrusted policy, auto_review, and Auto for version-controlled folders with read-only for others. Read through a summarising fetch. |
| [Codex: config reference](https://learn.chatgpt.com/docs/config-file/config-reference) | Yes | Supports the three sandbox modes, approval_policy as on-request, never or granular with on-failure deprecated and untrusted unsupported, approvals_reviewer as user or auto_review, per-path read, write and deny rules in beta profiles, and the experimental, off-by-default proxy that allows no external destination until allow rules are added. Only the first 100,000 of about 166,000 characters were read, through a summarising fetch. |
| [Codex: Windows sandbox](https://learn.chatgpt.com/docs/windows/windows-sandbox.md) | Yes | Names Microsoft Execution Containers (MXC) as the recommended sandbox on compatible Windows 11 devices, with prefer_mxc and with elevated and unelevated as legacy fallbacks. |
| [openai/codex repository](https://github.com/openai/codex) | No | The link opens the repository front page and README, which say nothing about approval policies or reviewers. The config schema the finding was cross-checked against is not linked. |
| [Gemini CLI docs](https://geminicli.com/docs/) | Yes | Carries the banner "Unpaid tier and Google One users: Gemini CLI was replaced by Antigravity CLI on June 18th, 2026" and lists every extension point and safety feature named, with subagents, remote subagents and plan mode marked experimental. |
| [Google Developers Blog](https://developers.googleblog.com/) | No | The link is the blog's front page, which mentions neither Gemini CLI nor Antigravity CLI. The post the finding relies on is not linked. |
| [Gemini CLI sandbox docs](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/sandbox.md) | Yes | Lists the five sandbox methods with LXC/LXD as experimental, permissive-open as the default Seatbelt profile set through SEATBELT_PROFILE, tool-level sandboxing and sandbox expansion. |
| [sandbox-macos-permissive-open.sb](https://github.com/google-gemini/gemini-cli/blob/main/packages/cli/src/utils/sandbox-macos-permissive-open.sb) | Yes | The profile starts with deny default, allows all file reads and outbound network, limits writes to the project, temp and cache directories, and denies reads of Gemini credential files, .env files and Docker sockets. |
| [anomalyco/opencode repository](https://github.com/anomalyco/opencode) | Yes | Shows the MIT license, 235.4k stars and 32.4k forks, and the README's two built-in agents switched with Tab: build, "Default, full-access agent", and plan, "Read-only agent for analysis and code exploration". |
| [OpenCode docs: agents](https://opencode.ai/docs/agents/) | No | Supports part of the finding: plan "Explores and plans without editing normal project files", may write plan files, and general and explore subagents exist. It gives no deny or ask values for plan and does not mention the Tab key. |
| [Roo Code sunsetting post](https://roocode.com/blog/sunsetting-roo-code-extension-cloud-and-router) | Yes | The URL returns a 301 redirect to roomote.dev, as the finding says. The post's own text was not seen. |
| [Roomote](https://roomote.dev/) | Yes | Describes Roomote as "an open source, self-hosted AI coding teammate" and shows "By the creators of" with the Roo Code logo. |

## Review notes

Sources were opened on 2026-12-22 by the report's author. Fifteen of the eighteen support what the report says; three do not.

- **openai/codex repository.** Finding 6 says its claims were cross-checked against the config schema in this repository, but the link goes to the repository's front page, which does not show the schema. The third reviewer value, guardian_subagent, is therefore unconfirmed here. The rest of finding 6 is supported by the two Codex documentation pages.
- **Google Developers Blog.** Finding 8's evidence says that paid API-key and enterprise users keep Gemini CLI, citing a Google blog post. The link is the blog's front page and shows no such post. The banner and feature list in finding 8 are supported by the Gemini CLI docs alone.
- **OpenCode docs: agents.** Finding 10 says plan "denies file edits by default and asks before running bash". The page says plan works "without editing normal project files" and that shell commands "remain permission-controlled", with no explicit values. The Tab key and the description of build as full-access come from the repository README, not from this page.
- **Refuted claim on Claude Code's permission modes.** The run's verifiers rejected this claim 0-3 and the result does not record why. When opened, the How Claude Code works page listed Auto, Manual, Accept edits and Plan, and said Auto is the built-in starting mode from v2.1.283 for interactive terminal and VS Code sessions, close to the refuted claim's wording. The page links to a separate permission modes page that was not opened, so the list of four may be incomplete. Treat the refutation as unsettled until someone checks that page.
- **Wording differences.** The Codex approvals page says "bwrap", not bubblewrap. "MCX" in finding 5's evidence is a typo for MXC. The config reference says not to combine permission profiles with sandbox_mode; "mutually exclusive" is the report's wording. The Roomote page uses both "open source" and "Source available".
- Nothing here was tested against the products themselves.
