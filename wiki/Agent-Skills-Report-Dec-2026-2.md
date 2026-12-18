| Field | Value |
|---|---|
| **Topic** | [Agent Skills](Agent-Skills.md) |
| **Date** | 2026-12-18 |
| **Tool** | Claude Code /deep-research |
| **Model** | `claude-opus-5-5` |
| **Status** | Unreviewed |
| **Reviewed by** | None yet |

## Prompt

> 2026 Research agent skills: packaged instructions, scripts and reference files, built around a SKILL.md file, that teach an AI agent a specific task and load only when needed. Explain in plain language what problem skills solve, how an agent finds and loads one (short descriptions first, full instructions only on a match), and how skills differ from a system prompt, fine-tuning, plugins and MCP servers. Document who created the format, who governs it now, which AI products support it as of 2026, how many skills exist and where people get them, and what differs between implementations. Cover how teams write and test skills, including how they measure whether a skill improves results. Cover the risks: third-party skills that carry malicious instructions or code, skills that trigger at the wrong time or not at all, and quality control in public skill libraries.

## Summary

Agent skills are folders built around a SKILL.md file: an agent sees each skill's name and description at startup, reads the full file only when the model judges that a task matches, and opens bundled files only when the instructions point to them. Anthropic created the format, published it as an open standard on December 18, 2025, and on October 22, 2026 donated it to the Linux Foundation's Agentic AI Foundation; the project's own governance document was adopted on November 4, 2026. The run checked product support only for GitHub Copilot, and it has no checked evidence on how many skills exist, how teams test them, how often they fire at the wrong time, or how public libraries control quality. The adoption figure it rejected (1 million skills, nearly 280 million installs, 70+ platforms) is what Anthropic's own posts say, and Vercel gives the same skill and install counts for its skills.sh registry, so read it as self-reported, not as wrong; the Review notes cover this and a few loose citations. Almost every checked source comes from Anthropic, the agentskills project or GitHub.

## Report

### Agent skills

**Bottom line:** The run checked the format and its governance well, but nothing on scale, testing or quality control. A skill is a folder with a SKILL.md file that an agent loads only when a task calls for it. Anthropic created the format, and since October 2026 it belongs to the Linux Foundation's Agentic AI Foundation, which also holds MCP. The checked evidence doesn't cover how many skills exist, how teams test them, or how public libraries police quality.

The run used 107 agents. It fetched 25 sources and pulled 118 claims from them. It checked 25 of those claims: 23 held up and 2 were rejected.

#### What a skill is and what problem it solves
- **The format:** a skill is a folder whose only required file is SKILL.md. That file starts with two required fields ([spec](https://agentskills.io/specification)):
  - `name`: up to 64 lowercase characters, matching the folder name;
  - `description`: up to 1,024 characters, saying what the skill does and when to use it.

  The Markdown instructions follow. The folder can also hold `scripts/`, `references/` and `assets/`, which are conventions rather than requirements.
- **How it loads**, in three tiers ([implementer guide](https://agentskills.io/client-implementation), [Anthropic](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills), [GitHub](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills)):
  1. **At startup** the agent sees only each skill's name and description, about 50–100 tokens per skill.
  2. **When a task matches,** it reads the full SKILL.md. The recommended limit is under 5,000 tokens, or about 500 lines.
  3. **When the instructions point to a bundled file,** it opens that file. When a script runs, only its output enters the context.
- **The problem it solves:** an agent can keep many specialised workflows on hand without paying for them in every conversation. That's the difference from a system prompt, which is always loaded.
- **Not covered:** the run checked nothing comparing skills with fine-tuning, plugins or MCP servers.

#### How an agent picks a skill
- **Activation is usually the model's own judgment, not keyword matching.** The model reads the catalog, decides a skill fits, and then either reads SKILL.md with its normal file tool or calls a tool such as `activate_skill`.
- **Users can also call a skill by name** (`/skill-name`, `$skill-name`). Agents without file access can have the skill's text put into the prompt for them.
- **So the description decides** whether a skill fires at the right time, too often, or never. This is inferred from the design. No checked source measured how often skills fire wrongly. ([guide](https://agentskills.io/client-implementation))

#### Who made it and who runs it now
- **Origin:** Anthropic launched skills in Claude in October 2025. It published the format as an open standard at agentskills.io on December 18, 2025. ([Anthropic](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills), [repo](https://github.com/agentskills/agentskills))
- **Governance now:** on October 22, 2026, Anthropic gave the name, logo, GitHub organisation and domain to the Agentic AI Foundation under the Linux Foundation ([changelog](https://claude.com/changelog/agent-skills-agentic-ai-foundation)).
  - A governance document adopted November 4, 2026 makes Agent Skills "a Series of LF Projects, LLC".
  - Changing the governance rules needs a two-thirds vote of the core maintainers plus the Linux Foundation's approval.

#### Which products support it and how they differ
- **GitHub Copilot is the only product whose support was checked.** Skills work in:
  - the Copilot app, CLI, cloud agent and code review;
  - agent mode in VS Code, Visual Studio and JetBrains, depending on the IDE version.
- **Other products were named but not checked:** OpenAI Codex/ChatGPT, Cursor, Goose, Amp and OpenCode appear only in the checkers' notes. Anthropic's own figure of 70+ platforms wasn't checked either.
- **The biggest difference between products is where they look for skills.** The spec defines what goes inside a skill folder, not where the folder lives.
  - The guide suggests a folder of the product's own plus a shared `.agents/skills/`, and notes some products also read `.claude/skills/`.
  - Copilot reads `.github/skills`, `.claude/skills` or `.agents/skills` in a project, and `~/.copilot/skills` or `~/.agents/skills` for personal skills.
  - Copilot's cloud agent doesn't see personal skills unless they're in a dotfiles repository.
- **Other differences:**
  - support for optional fields such as `allowed-tools`;
  - activating by file read or by a dedicated tool;
  - how cloud or sandboxed agents find skills.

#### Risks
- **Third-party skills carry both instructions and code.** Anthropic warns that a malicious skill can steal data or take actions you didn't intend. It advises installing skills only from trusted sources and reading every bundled file in a less-trusted one first.
- **A freshly cloned repository can bring skills with it.** The implementer guide warns that a repo's own skills can inject instructions without anyone noticing. It suggests loading them only after the user marks the folder as trusted. That is advice, and the run didn't check which products do it.

#### What the run didn't cover
- **No checked claims on:**
  - how many skills exist and where people get them;
  - how teams write and test skills, or measure whether a skill helps;
  - how often skills fire at the wrong time or not at all;
  - quality control in public libraries.
- **Rejected:**
  - "1 million skills published, 280 million installs, 70+ platforms as of September 2026" (rejected 1–2);
  - "agentskills.io names no governing body" (rejected 0–3).
- **Source quality:** nearly every source is from an interested party (Anthropic, the agentskills project, GitHub). Anthropic's blog post is dated January 2026 but mentions October 2026 events, so it was edited after it went up.
- **Unchecked leads.** These were fetched, but none of their claims were checked:
  - **Use and distribution:** [Vercel's state of agent skills](https://vercel.com/blog/state-of-agent-skills) and [skills.sh announcement](https://vercel.com/changelog/introducing-skills-the-open-agent-skills-ecosystem), [OpenAI Codex skills docs](https://developers.openai.com/codex/skills), [arXiv 2602.08004](https://arxiv.org/pdf/2602.08004), and two directory lists ([agenticskills.io](https://agenticskills.io/ai-skills-directories), [agensi.io](https://www.agensi.io/learn/complete-list-ai-agent-skill-directories-2026)).
  - **Testing:** Anthropic's [skill-creator post](https://claude.com/blog/improving-skill-creator-test-measure-and-refine-agent-skills) and [best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices), agentskills.io on [evaluating skills](https://agentskills.io/skill-creation/evaluating-skills) and [optimizing descriptions](https://agentskills.io/skill-creation/optimizing-descriptions), and [Phil Schmid on testing skills](https://www.philschmid.de/testing-skills).
  - **Security:** [Snyk's ToxicSkills](https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/) on malicious skills in ClawHub, and arXiv [2601.10338](https://arxiv.org/html/2601.10338), [2602.06547](https://arxiv.org/html/2602.06547v1) and [2603.16572](https://arxiv.org/html/2603.16572v1).
  - **Other:** [Simon Willison](https://simonwillison.net/b/9203).

## Sources

| Source | Checked | Notes |
|---|---|---|
| [spec](https://agentskills.io/specification) | Yes | "A skill is a directory containing, at minimum, a `SKILL.md` file"; `name` "Max 64 characters", lowercase letters, numbers and hyphens, "Must match the parent directory name"; `description` "Max 1024 characters", "what the skill does and when to use it"; `scripts/`, `references/` and `assets/` are "recommendations"; `allowed-tools` "Experimental"; metadata "~100 tokens", instructions "< 5000 tokens recommended", "Keep your main `SKILL.md` under 500 lines". See Review notes on 500 lines. |
| [implementer guide](https://agentskills.io/client-implementation) | Yes | Three tiers: catalog "~50-100 tokens per skill", instructions "<5000 tokens (recommended)", resources "When the instructions reference them"; "Most implementations rely on the model's own judgment"; file-read or `activate_skill` activation; `/skill-name` or `$skill-name`; "inject skill content into the prompt" when the model can't read files; client folder plus `.agents/skills/`, some also `.claude/skills/`; the spec "does not mandate where skill directories live"; trust check so repos can't be "silently injecting instructions"; cloud and sandboxed discovery. |
| [Anthropic](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills) | Yes | Dated 16 Oct 2025, with an 18 Dec 2025 update: "We've published Agent Skills as an open standard". Name and description pre-loaded into the system prompt, full SKILL.md read when relevant, bundled files "only as needed"; a script runs "without loading either the script or the PDF into context". Warns malicious skills can "exfiltrate data and take unintended actions", recommends "installing skills only from trusted sources" and reading the bundled files of less-trusted ones. |
| [GitHub](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills) | Yes | Copilot app, CLI, cloud agent, code review, and agent mode in VS Code, Visual Studio and JetBrains; "IDE support depends on the version you use"; project skills in `.github/skills`, `.claude/skills` or `.agents/skills`, personal in `~/.copilot/skills` or `~/.agents/skills`; personal skills reach the cloud agent only through a dotfiles repository, which "does not apply to GitHub Actions-based sessions". Says skills load "when relevant" but doesn't lay out the three tiers. |
| [repo](https://github.com/agentskills/agentskills) | Yes | README: "originally developed by Anthropic, released as an open standard, and has been adopted by a growing number of agent products". Its GOVERNANCE.md, "Adopted November 4, 2026", says Agent Skills "will be established as Agent Skills a Series of LF Projects, LLC" and that amendments need "a two-thirds majority of all Core Maintainers and by LF Projects, LLC". See Review notes. |
| [changelog](https://claude.com/changelog/agent-skills-agentic-ai-foundation) | Yes | 22 Oct 2026, "Agent Skills moves to the Agentic AI Foundation": donated to the AAIF under the Linux Foundation, "the same home as the Model Context Protocol". It doesn't list the name, logo, GitHub organisation and domain; see Review notes. |
| [Vercel's state of agent skills](https://vercel.com/blog/state-of-agent-skills) | Yes | 25 Sep 2026: "the skills.sh registry grew to one million agent skills and recorded nearly 280 million installs" in seven months; 375 skills (0.04%) account for 62% of installs. Lead only. |
| [skills.sh announcement](https://vercel.com/changelog/introducing-skills-the-open-agent-skills-ecosystem) | Yes | 20 Jan 2026: Vercel's `skills` CLI ("npx skills add") and skills.sh, "a directory and leaderboard for skill packages"; used with 17 agents including Claude Code, Cursor, Codex and Gemini CLI. Lead only. |
| [OpenAI Codex skills docs](https://developers.openai.com/codex/skills) | Yes | Redirects to learn.chatgpt.com/docs/build-skills. Codex reads `.agents/skills` from the working directory up to the repo root plus user, admin and system folders; explicit `$` or `/skills`, or implicit; progressive disclosure; `$skill-installer` for curated skills. Lead only. |
| [arXiv 2602.08004](https://arxiv.org/pdf/2602.08004) | Yes | Bosch Research and CMU, 8 Feb 2026: analysis of 40,285 skills listed on skills.sh, with per-platform install counts; content concentrated in software engineering, a supply and demand gap between categories by average installs, wide redundancy, some skills enable "state-changing or system-level actions". Lead only. Read as text from the PDF. |
| [agenticskills.io](https://agenticskills.io/ai-skills-directories) | Yes | Directory list from AgenticSkills, figures "verified" 4 Sep 2026: skills.sh 1,367,794, SkillsMP 2,000,000+, Skills Directory 194,149; says crawled totals reflect GitHub repos, not quality. Promotes its own curated catalog. Lead only. |
| [agensi.io](https://www.agensi.io/learn/complete-list-ai-agent-skill-directories-2026) | Yes | Agensi, 29 Jun 2026 (updated 26 Aug): lists about 10 directories including skills.sh and ClaudeSkills.info, and ranks its own marketplace first; only count is its own "2,000+ skills". Lead only. |
| [skill-creator post](https://claude.com/blog/improving-skill-creator-test-measure-and-refine-agent-skills) | Yes | 3 Mar 2026: skill-creator writes evals, benchmarks "eval pass rate, elapsed time, and token usage", runs blind A/B comparisons with or without the skill, and tunes descriptions; "improved triggering on 5 out of 6 public skills". Lead only. |
| [best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) | Yes | "Create evaluations BEFORE writing extensive documentation"; "Build three scenarios"; baseline without the skill; test with Haiku, Sonnet and Opus; "There is not currently a built-in way to run these evaluations"; body under 500 lines; "Only the script's output consumes tokens". Lead only. |
| [evaluating skills](https://agentskills.io/skill-creation/evaluating-skills) | Yes | Run each case "with the skill" and "without it" (or the previous version) in a clean context; assertions graded PASS or FAIL with evidence; `benchmark.json` with pass rate, time and tokens; blind comparison by an LLM judge. Lead only. |
| [optimizing descriptions](https://agentskills.io/skill-creation/optimizing-descriptions) | Yes | About 20 queries, 8-10 should trigger and 8-10 near-misses that shouldn't; 3 runs each for a "trigger rate"; ~60/40 train and validation split; "Five iterations is usually enough". Lead only. |
| [Phil Schmid on testing skills](https://www.philschmid.de/testing-skills) | Yes | 4 Mar 2026: 10-20 prompts including negative tests, grade "outcomes, not paths" with deterministic checks, 3-5 trials per case, optional LLM judge, and run evals "with the skill unloaded". Lead only. |
| [Snyk's ToxicSkills](https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/) | Yes | 5 Feb 2026: scanned 3,984 skills from ClawHub and skills.sh; 76 confirmed malicious payloads; 13.4% (534) with at least one critical issue; 91% of malicious skills also use prompt injection. Vendor research. Lead only. |
| [2601.10338](https://arxiv.org/html/2601.10338) | Yes | "Agent Skills in the Wild", 15 Jan 2026: 31,132 skills from skills.rest and skillsmp.com analysed; 26.1% have at least one vulnerability; 5.2% show high-severity patterns suggesting malicious intent; skills with scripts 2.12 times as likely to be vulnerable. Lead only. |
| [2602.06547](https://arxiv.org/html/2602.06547v1) | Yes | "Malicious Agent Skills in the Wild", 6 Feb 2026: 98,380 skills from skills.rest and skillsmp.com; 157 confirmed malicious; one actor behind 54.1%; 93.6% of reported skills removed within 30 days. Lead only. |
| [2603.16572](https://arxiv.org/html/2603.16572v1) | Yes | "Malicious Or Not", 17 Mar 2026: 238,180 skills from three marketplaces and GitHub; marketplaces flag 46.8% of ClawHub, 23.0% of skills.sh and 6.0% of SkillsDirectory skills; only 0.12% of skills.sh skills flagged by all five scanners; 18 sampled flagged repos judged benign; 121 skills exposed to hijack through abandoned repos. Lead only. |
| [Simon Willison](https://simonwillison.net/b/9203) | Yes | 19 Dec 2025 link post on agentskills.io: an "open standard", spec "deliciously tiny" but "quite heavily under-specified"; adopters listed include OpenCode, Cursor, GitHub and VS Code, with a 20 Dec update adding OpenAI Codex. Lead only. |

## Review notes

Every source in the table was opened on 2026-12-18. The arXiv PDF was downloaded and searched as text; the rest were read with WebFetch. Two pages the run used but the body doesn't link were also opened: the [claude.com blog post](https://claude.com/blog/building-agents-with-skills-equipping-agents-for-specialized-work) behind the rejected adoption figure, and the [agentskills.io home page](https://agentskills.io/) behind the rejected governance claim. So was Anthropic's [donation announcement](https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation). The checked sources support the report, with the differences below.

**Wording that doesn't match a source:**

- **Name, logo, GitHub organisation and domain:** the cited changelog only says Agent Skills was donated. The four items are listed in Anthropic's [announcement](https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation) of the same day: "name and logo, the GitHub organization, and the agentskills.io domain".
- **Governance document:** the body gives no link; it is `GOVERNANCE.md` in the [repo](https://github.com/agentskills/agentskills/blob/main/GOVERNANCE.md). It says Agent Skills "will be established as" a Series of LF Projects, LLC. Amendments need two-thirds of all Core Maintainers and approval by LF Projects, LLC (not the Linux Foundation as such), "subject to a veto by any Lead Maintainer", which the body leaves out.
- **"Under 5,000 tokens, or about 500 lines":** the spec gives both, but as separate recommendations, not as equivalents. The three pages cited for that bullet give only the token figure; 500 lines comes from the spec and the best-practices page.
- **Only a script's output enters the context:** the Anthropic post says a script runs "without loading either the script or the PDF into context", which is close. The plain wording is on the best-practices page ("Only the script's output consumes tokens") and the claude.com blog, neither cited there.
- **The three tiers and GitHub:** GitHub's page says skills load "when relevant" but doesn't describe the tiers.
- **Copilot's dotfiles route:** GitHub adds that it "does not apply to GitHub Actions-based sessions".
- **Launched in October 2025:** this rests on the Anthropic post's date, 16 Oct 2025.
- **"Anthropic's blog post is dated January 2026":** this is the unlinked claude.com post, dated 22 Jan 2026. It does mention the 22 Oct 2026 donation and figures "as of September 2026", so the point about later edits holds. The Anthropic engineering post that the body links shows no 2026 update.
- **Products "named but not checked":** the leads go further. Codex's docs describe its skill folders and invocation, Vercel says its CLI has been used with 17 agents including Claude Code, Cursor, Codex and Gemini CLI, and Simon Willison lists OpenCode, Cursor, GitHub, VS Code and Codex as adopters.

**Rejected claims, against the pages:**

- **1 million skills, 280 million installs, 70+ platforms (1-2):** the claude.com post says, word for word, "As of September 2026, 1 million skills have been published and nearly 280 million installed" and "More than 70 agent platforms have integrated it". Anthropic's announcement gives the same figures without a date ("So far"). Vercel's own post of 25 Sep 2026 gives one million skills and nearly 280 million installs for the skills.sh registry alone, so the counts look like one registry's figures. In the workflow output, all three verifiers found the quote on the page. The two who rejected it point to the figures being qualified or Anthropic's own; their full reasons are cut off. Read it as matching the source but unconfirmed, not as false. The earlier [Agent Skills Report Dec 2026](Agent-Skills-Report-Dec-2026.md) relays the same figures as Anthropic's own.
- **"agentskills.io names no governing body" (0-3):** the home page, as fetched, names none. It credits Anthropic and points to GitHub and Discord. The governance is on other pages: the changelog, Anthropic's announcement and the repo's GOVERNANCE.md, adopted 4 Nov 2026. In the workflow output, all three verifiers say the first two sentences of the claim match the home page; their reasons for rejecting the third are cut off. Read it as true of that one page, while the standard itself does have a governing body.

**Changes since the earlier report:** the [Agent Skills Report Dec 2026](Agent-Skills-Report-Dec-2026.md) (15 Dec) said Anthropic "announced it was donating" the standard and that whether the transfer had finished was unconfirmed. The changelog of the same day says "We've donated", and a GOVERNANCE.md was adopted on 4 Nov 2026, though it still says the LF Projects series "will be established". So the move has gone further than the first report could confirm, but no page checked here says it is complete. The earlier report checked support in about a dozen clients; this run checked only Copilot, so its narrower support list isn't evidence that other clients dropped support.

**Leads that weren't checked by the run.** Each one was opened for this review:

- **Use and distribution:**
  - **Vercel's state of agent skills:** skills.sh reached one million skills and nearly 280 million installs (Sep 2026); 375 skills take 62% of installs.
  - **skills.sh announcement:** Vercel's `npx skills` CLI and the skills.sh directory and leaderboard (Jan 2026).
  - **OpenAI Codex skills docs:** the link redirects to ChatGPT's "Build skills" page; Codex reads `.agents/skills`, takes `$` or `/skills`, and installs curated skills with `$skill-installer`.
  - **arXiv 2602.08004:** 40,285 skills on skills.sh (Feb 2026), mostly software engineering, with heavy redundancy and some risky actions; it uses skills.sh install counts to compare supply and demand by category, not to total installs.
  - **agenticskills.io:** lists skills.sh at 1,367,794 skills and SkillsMP at 2,000,000+, noting that crawled counts don't mean quality; the publisher promotes its own catalog.
  - **agensi.io:** a marketplace's list of about 10 directories that ranks itself first; no independent counts.
- **Testing:**
  - **skill-creator post:** evals, pass rate, time and token benchmarks, blind A/B against no skill, and description tuning that improved triggering on 5 of 6 skills.
  - **Best practices:** build three evaluations first and compare against a no-skill baseline; says there is no built-in way to run them.
  - **Evaluating skills:** with and without the skill, assertions graded on evidence, benchmarks of pass rate, time and tokens.
  - **Optimizing descriptions:** about 20 should- and shouldn't-trigger queries, 3 runs each, a train and validation split, about five rounds.
  - **Phil Schmid:** 10-20 prompts with negative tests, 3-5 trials, deterministic checks first, and runs without the skill.
- **Security:**
  - **Snyk ToxicSkills:** 76 confirmed malicious payloads among 3,984 skills from ClawHub and skills.sh, not ClawHub alone.
  - **arXiv 2601.10338:** 26.1% of 31,132 skills from skills.rest and skillsmp.com have at least one vulnerability; 5.2% look malicious.
  - **arXiv 2602.06547:** 157 confirmed malicious skills among 98,380, over half from one actor; 93.6% removed within 30 days of disclosure.
  - **arXiv 2603.16572:** scanners disagree widely (all five agree on 0.12% of skills.sh skills), and adding repository context cuts flagged skills sharply.
- **Other:**
  - **Simon Willison:** the open standard's launch (Dec 2025), a "quite heavily under-specified" spec, and early adopters including OpenCode, Cursor, GitHub, VS Code and Codex.

So the format, loading and governance points hold, with the donated items, the governance details and the 500-line figure resting on pages other than the ones cited. Both rejected claims match the pages they came from, and the leads hold evidence on scale, testing and security that the run didn't check.
