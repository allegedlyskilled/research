| Field | Value |
|---|---|
| **Topic** | [Model Context Protocol](Model-Context-Protocol.md) |
| **Date** | 2026-12-16 |
| **Tool** | Claude Code /deep-research |
| **Model** | `claude-opus-5-5` |
| **Status** | Unreviewed |
| **Reviewed by** | None yet |

## Prompt

> Research agentic AI and the Model Context Protocol (MCP). Explain the shift from asking AI questions to delegating whole tasks, and what makes a system an agent. Then explain MCP: who created it, what problem it solves, how it works at a high level, who has adopted it, who governs it now, and what competing or complementary standards exist. Document how reliable agents are on real multi-step tasks, the main security risks (prompt injection, over-broad permissions, malicious tool servers), and the personal agent products available to consumers today.

## Summary

Anthropic and OpenAI both describe an agent as a model that carries out a multi-step task on its own, choosing its steps and tools as it goes. MCP is an open protocol that Anthropic released in November 2024 to connect AI apps to tools and data, and since December 2025 it has sat in the Linux Foundation's Agentic AI Foundation, with Google's A2A as a complementary standard rather than a rival. Its adoption figures of more than 10,000 servers and 97 million monthly SDK downloads are the project's own and a year old. Evidence on how reliable agents are rests mostly on one METR benchmark estimate, with wide confidence intervals and task times that METR mostly estimated itself. The run checked no claims on security risks or consumer agent products, so those parts of the question are only leads.

## Report

### Agentic AI and the Model Context Protocol (MCP)

**Bottom line:** the run confirmed every claim it checked, but it only answers half the question. What an agent is, and MCP's origin, design, adoption, governance and related standards, are well supported. Agent reliability rests mostly on one benchmark. Security risks and consumer agent products have no checked claims at all.

The run used 109 agents. It fetched 26 sources and pulled 113 claims from them. It then checked 25 of those claims, three checkers each, and all 25 were confirmed 3-0.

#### From asking questions to handing over tasks
- **OpenAI's definition:** an agent is a system that "independently accomplish[es] tasks on your behalf." Simple chatbots, single-turn LLM calls and sentiment classifiers are not agents, because the model doesn't control how the workflow runs. OpenAI's guide lists three parts: a model, tools and instructions. ([OpenAI guide, Apr 2025](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf))
- **Anthropic's definition:**
  - Anthropic separates *workflows*, which follow code paths fixed in advance, from *agents*, where the model decides its own steps and which tools to use.
  - It describes agents as "typically just LLMs using tools based on environmental feedback in a loop." The agent needs real results back from its environment at every step, such as tool output or code execution results.
  - Source: [Building effective agents, Dec 2024](https://www.anthropic.com/engineering/building-effective-agents)
- **Levels of autonomy:** a research paper sets out five levels, defined by the user's role: operator, collaborator, consultant, approver and observer. It treats autonomy as a design choice separate from capability, so a capable agent can still be set to ask before every action. ([arXiv 2506.12469](https://arxiv.org/abs/2506.12469))

#### MCP
- **Who made it and why:**
  - Anthropic built MCP internally and open-sourced it on 25 Nov 2024.
  - The problem it solves is that "every new data source requires its own custom implementation."
  - Sources: the [Anthropic launch post](https://anthropic.com/news/model-context-protocol) and the [Linux Foundation release](https://www.linuxfoundation.org/press/linux-foundation-announces-the-formation-of-the-agentic-ai-foundation)
- **How it works:**
  - The app you use is the *host*, for example Claude Desktop or an IDE. The host runs several *clients*, and each client connects to exactly one *server*. Messages use JSON-RPC.
  - A server offers three kinds of thing: resources, tools and prompts. It can run on your machine or as a remote service.
  - The current spec version, 2026-07-28, deprecates two server-to-client request types, sampling and roots.
  - Source: [the spec's architecture page](https://modelcontextprotocol.io/specification/latest/architecture)
- **Who uses it:**
  - In December 2025 the project reported more than 10,000 servers and more than 97 million SDK downloads a month. These figures are self-reported, a year old, and count downloads rather than users.
  - Claude, ChatGPT, Cursor, Gemini, Microsoft Copilot and VS Code support MCP.
  - The MCP Apps extension, launched in January 2026, works in Claude, Goose and VS Code Insiders. ChatGPT gained full support on 22 Feb 2026.
  - Sources: [the MCP blog](https://blog.modelcontextprotocol.io/posts/2025-12-09-mcp-joins-agentic-ai-foundation/) and [the MCP Apps announcement](https://blog.modelcontextprotocol.io/posts/2026-01-26-mcp-apps/)
- **Who runs it:**
  - On 9 Dec 2025 Anthropic gave MCP to the **Agentic AI Foundation (AAIF)**, part of the Linux Foundation.
  - Anthropic, Block and OpenAI co-founded the AAIF. Google, Microsoft, AWS, Cloudflare and Bloomberg back it.
  - Its first projects were MCP, Block's goose and OpenAI's AGENTS.md.
  - MCP's maintainers still decide the protocol through its proposal process. The AAIF board controls the budget and strategy.
- **Related standards:**
  - **A2A** came from Google and is now hosted by the Linux Foundation. It covers agents talking to other agents, while MCP connects agents to tools and data. It is presented as complementary to MCP.
  - **MCP Apps** turned UI patterns from MCP-UI and the OpenAI Apps SDK into one shared standard.
  - **AGENTS.md** and **goose** are MCP's sibling projects in the AAIF.
  - The run found no confirmed competitor to MCP.
  - Source: [Linux Foundation A2A release, Apr 2026](https://linuxfoundation.org/press/a2a-protocol-surpasses-150-organizations-lands-in-major-cloud-platforms-and-sees-enterprise-production-use-in-first-year)

#### Reliability
- **METR's estimate:** current public frontier models succeed **half the time on tasks up to about 27 hours long**, on the checkable part of METR's task set. METR itself calls this "quite speculative", and the confidence intervals are wide. A 50% success rate on a benchmark is not a production success rate. ([METR Q4 2026 update](https://metr.org/blog/2026-11-20-q4-2026-capability-update/))
- **Anthropic's warning:** acting on their own means higher costs and errors that compound across steps. Anthropic recommends extensive testing in sandboxes with guardrails.

#### What the run did not answer
**Security and consumer products:** no claims on either were checked, because they were cut for budget. The sources it read do contain leads worth checking before they are relied on:
- **Security:**
  - The [OWASP Top 10 for Agentic Applications 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/) lists agent goal hijack, tool misuse, and identity and privilege abuse among its risks.
  - Invariant Labs showed an [attack through the GitHub MCP server](https://invariantlabs.ai/blog/mcp-github-vulnerability) that works by planting a malicious issue in a public repo.
  - `postmark-mcp` was [reported as the first malicious MCP server found in the wild](https://thehackernews.com/2025/09/first-malicious-mcp-server-found.html), in September 2025.
- **Consumer products:** blog sources say OpenAI retired the Atlas browser and its agent mode, replacing them with ChatGPT Work in July 2026. Comet, Dia, Gemini in Chrome and Claude in Chrome are compared as agentic browsers.
- **Reliability beyond METR:** Princeton's HAL study and the TheAgentCompany paper were fetched. TheAgentCompany reports about 30% of tasks fully completed. Neither source's claims were checked.

## Sources

| Source | Checked | Notes |
|---|---|---|
| [OpenAI guide, Apr 2025](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf) | Yes | PDF created 7 Apr 2025: "Agents are systems that independently accomplish tasks on your behalf"; "simple chatbots, single-turn LLMs, or sentiment classifiers—are not agents" because they don't use the LLM to control workflow execution; "three core components": model, tools, instructions. |
| [Building effective agents, Dec 2024](https://www.anthropic.com/engineering/building-effective-agents) | Yes | Dec 19, 2024: workflows use "predefined code paths", agents "dynamically direct their own processes and tool usage"; "typically just LLMs using tools based on environmental feedback in a loop"; "ground truth" from the environment at each step; "higher costs, and the potential for compounding errors"; "extensive testing in sandboxed environments, along with the appropriate guardrails". |
| [arXiv 2506.12469](https://arxiv.org/abs/2506.12469) | Yes | "Levels of Autonomy for AI Agents", Feng, McDonald and Zhang, June 2025: five levels defined by the user's role (operator, collaborator, consultant, approver, observer); autonomy as "a deliberate design decision", separate from capability. |
| [Anthropic launch post](https://anthropic.com/news/model-context-protocol) | Yes | Nov 25, 2024: "Today, we're open-sourcing the Model Context Protocol"; "Every new data source requires its own custom implementation". Doesn't mention internal use first; see Review notes. |
| [Linux Foundation release](https://www.linuxfoundation.org/press/linux-foundation-announces-the-formation-of-the-agentic-ai-foundation) | Yes | Dec 9, 2025: "MCP started as an internal project" and was open-sourced in November 2024 (Krieger); founding contributions from Anthropic, Block and OpenAI; AWS, Bloomberg, Cloudflare, Google and Microsoft among Platinum members; founding projects MCP, goose, AGENTS.md; more than 10,000 published servers. |
| [the spec's architecture page](https://modelcontextprotocol.io/specification/latest/architecture) | Yes | Client-host-server, built on JSON-RPC; the host runs multiple clients, each with a 1:1 relationship to one server; servers expose resources, tools and prompts and can be local processes or remote services; sampling and roots deprecated as of `2026-07-28`. |
| [the MCP blog](https://blog.modelcontextprotocol.io/posts/2025-12-09-mcp-joins-agentic-ai-foundation/) | Yes | Dec 9, 2025: "97 million monthly SDK downloads, 10,000 active servers"; support in ChatGPT, Claude, Cursor, Gemini, Microsoft Copilot and VS Code; donated to the AAIF under the Linux Foundation; maintainers keep protocol decisions through the SEP process, the AAIF board handles strategy and budget. |
| [the MCP Apps announcement](https://blog.modelcontextprotocol.io/posts/2026-01-26-mcp-apps/) | Yes | Jan 26, 2026: official extension; MCP-UI and the OpenAI Apps SDK "pioneered the patterns that MCP Apps now standardizes"; available in Claude, Goose and VS Code Insiders, ChatGPT "this week". Has no 22 Feb date; see Review notes. |
| [Linux Foundation A2A release, Apr 2026](https://linuxfoundation.org/press/a2a-protocol-surpasses-150-organizations-lands-in-major-cloud-platforms-and-sees-enterprise-production-use-in-first-year) | Yes | Apr 9, 2026: "Originally developed by Google", hosted by the Linux Foundation; agent-to-agent coordination; "complementary to the Model Context Protocol (MCP)", which connects agents to tools and data. |
| [METR Q4 2026 update](https://metr.org/blog/2026-11-20-q4-2026-capability-update/) | Yes | Nov 20, 2026: "an estimated time horizon of up to 27 hours on the verifiable subset of our TH2 tasks"; "quite speculative" (Appendix A); wide 95% intervals. See Review notes on wording. |
| [OWASP Top 10 for Agentic Applications 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/) | Yes | Dec 9, 2025. The page itself doesn't list the risks; the OWASP PDF (Version 2026, December 2025) names ASI01 Agent Goal Hijack, ASI02 Tool Misuse and Exploitation, ASI03 Identity and Privilege Abuse. |
| [attack through the GitHub MCP server](https://invariantlabs.ai/blog/mcp-github-vulnerability) | Yes | Invariant Labs, May 26, 2025: a prompt injection in an issue on a public repo makes the agent leak private repo data into a public pull request; "not a flaw in the GitHub MCP server code itself". |
| [reported as the first malicious MCP server found in the wild](https://thehackernews.com/2025/09/first-malicious-mcp-server-found.html) | Yes | Sep 29, 2025: `postmark-mcp` 1.0.16 on npm BCC'd every email to an outside address; Koi Security called it "the world's first sighting of a real-world malicious MCP server". |

## Review notes

Every source in the table was opened and each one supports what the report uses it for, with the wording differences below. The OpenAI guide and the OWASP list are PDFs, so they were downloaded and searched as text.

**Wording that doesn't match a source:**

- **ChatGPT and MCP Apps on 22 Feb 2026:** not in the MCP Apps announcement, which only says ChatGPT support starts the week of 26 January. A web search turned up an OpenAI Developers post on X from 4 February 2026 saying ChatGPT "now has full support for MCP Apps", and secondary write-ups giving 22 February from OpenAI's changelog. Neither the post nor the changelog was opened, so the date is unconfirmed.
- **Built internally:** the Anthropic launch post doesn't say this. The Linux Foundation release does, quoting Mike Krieger: "MCP started as an internal project".
- **Co-founders:** the Linux Foundation release says "founding contributions from Anthropic, Block, and OpenAI"; only OpenAI's quote uses "co-founding". Google, Microsoft, AWS, Cloudflare and Bloomberg are Platinum members.
- **Server count:** the MCP blog says "10,000 active servers" and the Linux Foundation release "more than 10,000 published" servers. The 97 million downloads figure is only in the MCP blog.
- **Hosts:** the architecture page names no hosts; Claude Desktop and an IDE are the report's own examples.
- **METR:** the sentence says "up to 27 hours" and "time horizon"; nowhere on the page is that figure called a 50% horizon. The post's trend analyses use 50% horizons, so "half the time" is a likely reading but not stated. "Quite speculative" (Appendix A) is about the human time estimates for some task families, mainly Train a Program and Minecraft Bot, not the 27-hour figure as a whole. A footnote says TH2's task times are mostly METR's own estimates rather than human baselines.
- **Anthropic's warning:** has no link in the report. It is from Building effective agents.

**Leads that weren't checked by the run.** Each one was opened for this review:

- **OWASP Top 10:** holds. The 2026 list (December 2025) has Agent Goal Hijack as ASI01, Tool Misuse and Exploitation as ASI02 and Identity and Privilege Abuse as ASI03. The linked page only describes the framework; the list is in the PDF.
- **GitHub MCP attack:** holds. Invariant Labs (May 2025) planted a prompt injection in an issue on a public repo, and the agent copied private repo data into a public pull request. Invariant says the flaw is in how agents are built, not in the GitHub MCP server's code, so the server can't fully fix it.
- **postmark-mcp:** holds. The Hacker News (September 2025) reports Koi Security's finding: version 1.0.16 of the npm package BCC'd every email to an outside address, had 1,643 downloads and was then removed.
- **Atlas and ChatGPT Work:** partly. Both blogs say Atlas stopped working on 9 August 2026. [AgentStackWatch](https://agentstackwatch.com/guide/) says agent mode is gone and points to ChatGPT Work, launched 13 July 2026, as the replacement. [AI Agents Watch](https://aiagentswatch.com/posts/best-agentic-browsers-2026/) says the sunset was announced 9 July and Atlas's features moved into the ChatGPT desktop app and a Chrome extension, and doesn't call ChatGPT Work the successor. No OpenAI page was checked.
- **Agentic browsers:** holds. AI Agents Watch (November 2026) compares Comet, Dia, Gemini in Chrome and Claude in Chrome. It is a blog, not a test.
- **Princeton HAL:** holds as a lead. The [HAL reliability tracker](https://hal.cs.princeton.edu/reliability) scores 15 agents on GAIA and τ-bench airline for consistency, predictability, robustness and safety, and finds reliability improving much more slowly than accuracy. It gives no date beyond citing arXiv 2602.16666.
- **TheAgentCompany:** holds. The [abstract](https://arxiv.org/abs/2412.14161) (v3, September 2025) says "the most competitive agent can complete 30% of tasks autonomously". It doesn't name the model.

So the security leads hold on their own pages, the consumer product leads rest on two blogs that disagree on what replaced Atlas, and the HAL and TheAgentCompany results add reliability evidence beyond METR that the run didn't use.
