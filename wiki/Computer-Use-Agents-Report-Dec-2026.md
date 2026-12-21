| Field | Value |
|---|---|
| **Topic** | [Computer Use Agents](Computer-Use-Agents.md) |
| **Date** | 2026-12-21 |
| **Tool** | Claude Code /deep-research |
| **Model** | `claude-opus-5-5` |
| **Status** | Unreviewed |
| **Reviewed by** | None yet |

## Prompt

> Research computer use agents: AI agents that operate a graphical interface the way a person does, by reading the screen and moving the mouse and keyboard, or by driving a browser. Explain in plain language how they work (screenshots or page structure in, clicks and keystrokes out) and how they differ from agents that work through APIs and tool connections such as MCP. Document the tools available as of 2026: the computer use and browser agent products from the major AI labs, agentic browsers, and open-source frameworks, with what each can do and what it costs. Document their reliability: success rates on the standard benchmarks next to human performance, speed and cost per task, and the tasks where they still fail. Document where they are used: consumer tasks such as shopping and booking, enterprise automation of software that has no API, software testing, and how they compare with traditional robotic process automation. Cover the risks: prompt injection from web pages, actions that cannot be undone, access to logged-in accounts, and how websites respond to agent traffic.

## Summary

On OSWorld, a benchmark of short desktop tasks, mid-2026 models scored 79–83% against a human baseline of about 72%, but the human figure comes from the original 2024 task set and the agents appear to have run a 2025 revision, so it doesn't show that agents beat people. On OSWorld 2.0, whose median task takes a person about 1.6 hours, the same models fully finished 13–21%. The agents are slow, long tasks cost tens of dollars each at maximum effort, and Anthropic and Google both still warn about prompt injection. The sections on APIs and MCP, robotic process automation (RPA) and most use cases rest on unchecked leads, which the run read in a source but didn't fact-check. Many of the other figures come from vendors or from 2025 models, so treat them as dated.

## Report

### Computer use agents

**Bottom line:** These agents now match or beat people on short desktop tasks, and still fail most long ones. On the original OSWorld benchmark, mid-2026 frontier models scored 79–83%, against about 72% for humans. On OSWorld 2.0, where the median task takes a person about 1.6 hours, the same models fully finished only 13–21%. They are also slow, and prompt injection is still unsolved. The run confirmed nothing on APIs and MCP, robotic process automation (RPA), agentic browsers or real-world adoption, so those parts rest on unchecked leads.

The run used 108 agents. It fetched 26 sources and pulled 125 claims from them. It checked 25 of those claims: 23 held up and 2 were rejected. Points under a "Leads" heading were read in a source but not fact-checked.

#### How they work
- **The loop:** the model gets a screenshot and returns an action such as a click, keystroke or scroll. Software carries out the action and sends back a new screenshot, until the task ends.
- **Who does the clicking:** in Anthropic's and Google's developer tools, the developer's own code performs each action. The model never connects to the machine directly ([Anthropic](https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool), [Google](https://ai.google.dev/gemini-api/docs/computer-use)).
- **Page structure instead of pixels:** some agents also read the accessibility tree, the text outline of a page or app. No confirmed claim covers this.

**Leads: compared with APIs and MCP**
- **The trade-off:** an API or MCP call goes straight to a function, so it is faster and more exact, but it only reaches what the app exposes. A screen agent can reach anything a person can see.
- **One admin task, two ways:** a vision agent needed about 53 steps and 551,000 input tokens, against 8 calls and 12,000 tokens through an API. The tester, Reflex, sells API tooling ([Reflex, Apr 2026](https://reflex.dev/blog/computer-use-is-45x-more-expensive-than-structured-apis/)).
- **Using both can help:** on MCPWorld, agents with both succeeded 75% of the time, against 71% for screen only and 53% for MCP only. With the shell tool turned off, the combined agent lost its lead ([paper, 2025](https://arxiv.org/pdf/2506.07672)).

#### Tools and prices (December 2026)

| Product | What it does | Cost |
|---|---|---|
| Anthropic computer use tool | 17 actions, no beta header needed for the current version | Normal token prices, plus about 4,500 input tokens per request and roughly 1,000–1,800 per screenshot |
| Google Gemini Computer Use | Browser, mobile and desktop, on Gemini 4 and 3.x models | Not given on the page checked |
| ChatGPT cloud browser | Completes steps on supported websites; replaced ChatGPT agent mode, which is retired | Included for users with access |
| Browser Use Cloud | Hosted browsers with stealth and CAPTCHA solving | $0.06 per browser-hour, plus $5/GB for home-IP proxy traffic; model use is extra |
| Browser Harness (Browser Use) | Open source (MIT), runs in your own Chrome | Free, but you pay for the model |

Sources: [Anthropic](https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool), [Google](https://ai.google.dev/gemini-api/docs/computer-use), [OpenAI](https://help.openai.com/en/articles/11752874-using-cloud-browser-in-chatgpt), [Browser Use](https://browser-use.com/pricing).

**Leads: other products**
- **OpenAI API:** it has a computer use tool, but for GPT-6 Astra OpenAI recommends letting the model write scripts instead ([docs](https://developers.openai.com/api/docs/guides/tools-computer-use)).
- **Microsoft:** computer-using agents have been generally available in Copilot Studio since May 2026 ([Microsoft](https://www.microsoft.com/en-us/copilot/blog/copilot-studio/new-and-improved-computer-using-agents-a-new-workflows-experience-and-real-time-voice-experiences/)).
- **Agentic browsers:** the run touched only OpenAI's Atlas and Anthropic's Claude for Chrome extension, and only for security.

#### Reliability

| Benchmark | Agents | Humans |
|---|---|---|
| OSWorld (short desktop tasks) | 79–83%, mid-2026 | About 72% |
| OSWorld 2.0 (long tasks) | 13–21% fully done, about 49–55% with partial credit, mid-2026 | No success rate found; median time about 1.6 hours |
| Online Mind2Web (live websites) | 42% at best, frozen at August 2025 models | Not given |

Sources: [Epoch AI](https://epoch.ai/blog/what-does-osworld-tell-us-about-ais-ability-to-use-computers), [OSWorld 2.0](https://arxiv.org/abs/2606.29537), [Princeton HAL](https://hal.cs.princeton.edu/online_mind2web).

- **The original OSWorld flatters agents.** Most tasks take fewer than ten actions. Epoch AI judged that almost half need little or no use of the graphical interface, because a terminal or script can do the work.
- **The OSWorld 2.0 figures are already dated.** They cover Claude Opus 4.8, Claude Opus 4.7 and GPT-5.5. A fact-checker saw a later leaderboard with Claude Opus 5 at 44%, which wasn't confirmed.
- **Where they fail on long tasks:** they lose track of constraints, miss information that arrives partway through, guess instead of asking, and skip checking their work. In one test an agent leaked a planted API key. This is one paper's reading of its runs, not a measured breakdown.
- **Lead: one success doesn't mean repeatable.** An agent solved about 78% of OSWorld tasks at least once in 10 tries, but only about 36% on all 10 ([paper, Apr 2026](https://arxiv.org/pdf/2604.17849)).

#### Speed and cost per task
- **Slow, mostly from thinking:** in a study of 2025 agents, model calls took 75–94% of task time. Double-spacing two paragraphs took 12 minutes, against 30 seconds or less for a person ([OSWorld-Human](https://arxiv.org/html/2506.16042v1)).
- **Simple browser jobs are cheap:** Browser Use quotes about $0.03 to submit a form and $0.04 to reach checkout, on a low-cost model. These are the vendor's figures, with no success rate given.
- **Long jobs are expensive:** OSWorld 2.0 tasks averaged about $25 (GPT-5.5) to $72 (Claude Opus 4.8) each at maximum effort. The two sets of prices cover very different work, so don't compare them directly.

#### Where they are used
Only vendor guidance was confirmed here: Anthropic suggests jobs where speed isn't critical, such as background research and software testing. The rest are leads.

- **Shopping and booking:** no measured results found.
- **Software with no API:** Microsoft says the relocation company Graebel runs a live agent on its own platform, which has no API. No reliability figures were given.
- **Enterprise workflows:** agents managed 67–85% of simple interface tasks but 9–19% of complex ones, against 98% and 61% for people. UiPath, an automation vendor, built the test and entered its own agent ([UI-CUBE, Nov 2025](https://www.arxiv.org/pdf/2511.17131)).
- **Software testing:** the best of 10 models scored 26% (F1) at finding defects in web apps, and most reported defects weren't real ([WebTestBench, Mar 2026](https://arxiv.org/html/2603.25226)).

**Leads: compared with RPA**
- **RPA wins on stable screens.** In a hospital-report task, a scripted bot was 98.9% accurate against 96.5% for an agent. It was about 13 times faster and cost $0.03 per report against $0.19 ([paper, Nov 2026](https://arxiv.org/pdf/2611.03853)).
- **Agents are quicker to set up.** One developer needed 10–15 minutes of prompting, against 38–240 minutes building in UiPath ([paper, Sep 2025](https://arxiv.org/pdf/2509.04198v1)).
- **Changing screens are untested.** Agents are supposed to cope better when a layout changes, but neither study properly measured that. Microsoft advises using RPA for fixed, high-volume work and agents for exceptions ([Microsoft](https://learn.microsoft.com/en-au/windows-365/agents/when-to-use-w365a)).

#### Risks
- **Prompt injection:** text on a page or in an image can override your instructions. Anthropic trains against it and scans tool results. Google's screenshot scan is off by default, so developers must turn it on.
- **Actions that can't be undone:** Google says to avoid tasks where serious errors can't be corrected. Anthropic says a person should confirm things like financial transactions.
- **Logged-in accounts:** Anthropic says using an agent inside logged-in apps raises the risk. It recommends an isolated machine, a list of allowed sites and no access to login details.
- **Websites pushing back:** OpenAI's cloud browser works only on supported sites, and each site decides whether to allow it. Browser Use builds stealth and CAPTCHA solving into its price, which suggests blocking is common, though that is an inference.

**Leads: attacks and responses**
- **How often attacks work:** Anthropic reported about 1% success against Claude Opus 4.5 in its own tests ([Nov 2025](https://www.anthropic.com/research/prompt-injection-defenses)). An independent preprint found 0 of 140 against two 2026 models, but warned that this doesn't prove immunity ([Jun 2026](https://www.alphaxiv.org/abs/2606.05233.md)).
- **What an attack looks like:** in OpenAI's own test, a planted email made its Atlas agent send a resignation instead of an out-of-office reply. OpenAI says the agent now detects that attack, and that the problem is unlikely ever to be fully solved ([Dec 2025](https://openai.com/index/hardening-atlas-against-prompt-injection)).
- **Letting trusted agents in:** Cloudflare, Visa and Mastercard are building signed identities, so sites can admit registered shopping agents and block other bots ([Oct 2025](https://blog.cloudflare.com/secure-agentic-commerce/)).

#### Rejected claims
- That Claude Opus 4.8's 20.6% was the best OSWorld 2.0 result (0–3). The 13–21% range above describes three named models, not the current best.
- That the best agents take 2.7–4.3 times more steps than people (1–2).

#### Open questions
- On the same task, how do screen agents, API or MCP agents and RPA compare for success, cost and upkeep, especially when screens change?
- How do the newest models score on OSWorld 2.0 and live websites, next to people doing the same tasks?
- How often do prompt injection attacks work against shipping products, measured by someone other than the vendor?
- Which major websites block or allow agents, and on what terms?

## Sources

| Source | Checked | Notes |
|---|---|---|
| [Anthropic](https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool) | Yes | Living docs: 17 member tools, "your application runs every call in an environment you control", and Claude "doesn’t directly connect to this environment"; "needs no beta header"; standard tool use pricing plus about 4,500 input tokens for the toolset and "roughly 1,000–1,800 input tokens" per screenshot; latency "might be too slow", so use it where speed isn't critical, such as background research and software testing; page or image instructions "might override your instructions"; the model is trained to resist and classifiers scan tool results; advises a virtual machine or container, a domain allowlist, no login details and human confirmation of financial transactions; logged-in apps raise the risk. See Review notes on older models. |
| [Google](https://ai.google.dev/gemini-api/docs/computer-use) | Yes | Redirects to aistudio.google.com/docs/computer-use. Developers implement "the client-side execution environment"; Gemini 4 and 3.x models support browser, mobile and desktop environments; avoid "actions where serious errors cannot be corrected"; "Prompt injection detection is an opt-in feature. The default is `false`" (Gemini 3.5 Flash-Lite or later). No prices on the page. |
| [Reflex, Apr 2026](https://reflex.dev/blog/computer-use-is-45x-more-expensive-than-structured-apis/) | Yes | Lead only. Reflex, 27 Apr 2026: the same admin-panel task with Claude Sonnet took a vision agent 53 ± 13 steps and 550,976 input tokens (3 runs), against 8 calls and 12,151 tokens through the API (5 runs). See Review notes on the walkthrough. |
| [paper, 2025](https://arxiv.org/pdf/2506.07672) | Yes | Lead only. MCPWorld, 9 Jun 2025: 201 tasks on open-source desktop apps, Claude 3.7 Sonnet; hybrid 75.12%, GUI-only 70.65%, MCP-only 53.23%; with the bash tool disabled, 65.50%, 67.00% and 43.00% (Appendix D). See Review notes. Read as text from the PDF. |
| [OpenAI](https://help.openai.com/en/articles/11752874-using-cloud-browser-in-chatgpt) | Yes | Redirects to a different article, "Agentic tools in ChatGPT": "ChatGPT agent mode is no longer available", and ChatGPT "can use the cloud browser to complete steps on supported websites if you have access". It doesn't cover the cost or say that each site decides; OpenAI's separate cloud browser article does. See Review notes. |
| [Browser Use](https://browser-use.com/pricing) | Yes | Page and its Markdown copy, updated 20 Dec 2026: $0.06 per browser-hour, stealth and CAPTCHA solving included, no subscription; home-IP proxy $5/GB; model tokens billed separately; Browser Harness $0, MIT, free in your own Chrome; typical all-in runs on GPT-6 Luna about $0.03 to submit a form and $0.04 to "reach checkout", with no task success rate. See Review notes on what is extra. |
| [docs](https://developers.openai.com/api/docs/guides/tools-computer-use) | Yes | Lead only. OpenAI docs: "For GPT-6 Astra, we recommend code execution. The computer tool remains supported as an alternative." |
| [Microsoft](https://www.microsoft.com/en-us/copilot/blog/copilot-studio/new-and-improved-computer-using-agents-a-new-workflows-experience-and-real-time-voice-experiences/) | Yes | Lead only. Microsoft, May 2026: computer-using agents "now generally available in Copilot Studio"; Graebel's own Global Connect platform "lacked API support" and its Service Order Agent "is live today"; results are described in words only, such as "meaningful reduction in manual effort". |
| [Epoch AI](https://epoch.ai/blog/what-does-osworld-tell-us-about-ais-ability-to-use-computers) | Yes | Epoch AI, 30 Oct 2025: human baseline "from the original OSWorld paper was 72%"; models went "from less than 10% to almost 70%"; most tasks take fewer than ten steps; "About 15% of tasks only require a terminal" and an additional 30% can swap much of the GUI use for a terminal and Python. The 79–83% isn't here; it is in the OSWorld 2.0 paper. See Review notes on the human baseline. |
| [OSWorld 2.0](https://arxiv.org/abs/2606.29537) | Yes | v2, 13 Jul 2026: 108 tasks, median human time about 1.6 hours; Table 3, fully done, partial credit and cost per task: Claude Opus 4.8 20.6%, 54.8%, $72.4; Opus 4.7 18.2%, 48.9%, $33.6; GPT-5.5 13.0%, 49.5%, $25.5; "the same frontier agents are saturated at 79–83% binary accuracy on OSWorld 1.0"; agents "lose track of constraints, miss information that arrives mid-task, guess rather than ask the user, and skip verification"; the planted-key leak is in Appendix H.4.1. No human success rate. See Review notes on the failure breakdown. Read as text from the PDF. |
| [Princeton HAL](https://hal.cs.princeton.edu/online_mind2web) | Yes | Princeton HAL: 300 tasks on 136 live websites, 22 evaluations; best is SeeAct with GPT-5 Medium (August 2025) at 42.33%, a single run; "We have paused updating HAL leaderboard with new models"; no human baseline. |
| [paper, Apr 2026](https://arxiv.org/pdf/2604.17849) | Yes | Lead only. v1, 20 Apr 2026: Agent S3 with GPT-5 on OSWorld, success at least once in 10 tries "approximately 78%", success on all 10 "only about 36%". Read as text from the PDF. |
| [OSWorld-Human](https://arxiv.org/html/2506.16042v1) | Yes | OSWorld-Human v1, 19 Jun 2025, ICML 2025 workshop: planning and reflection take "75% to 94% of the total latency" for Agent S2 on 37 tasks; double-spacing two paragraphs takes 12 minutes against "under 30 seconds" for a person. v2 (18 May 2026) changes the share; see Review notes. Both versions read as text from the PDF. |
| [UI-CUBE, Nov 2025](https://www.arxiv.org/pdf/2511.17131) | Yes | Lead only. UI-CUBE, UiPath, 21 Nov 2025: 226 tasks on mock apps; agents 67–85% on simple and 9–19% on complex tasks; people 97.9% and 61.2%; UiPath's own agent is among the five tested. See Review notes on both sets of figures. Read as text from the PDF. |
| [WebTestBench, Mar 2026](https://arxiv.org/html/2603.25226) | Yes | Lead only. WebTestBench v1, 26 Mar 2026: best F1 of 10 models is GPT-5.1's 26.4%; "Most models achieve precision around 30%", so most reported defects weren't real. Read as text from the PDF. |
| [paper, Nov 2026](https://arxiv.org/pdf/2611.03853) | Yes | Lead only. v1, 2 Nov 2026: a Playwright bot against a browser-use agent on Gemini 2.5 Flash-lite; 98.90% against 96.49% accuracy, 16.07 s against 207.21 s per patient, $0.030 against $0.187 per report; the portal "showed no structural layout changes". See Review notes on "hospital". Read as text from the PDF. |
| [paper, Sep 2025](https://arxiv.org/pdf/2509.04198v1) | Yes | Lead only. v1, Sep 2025: UiPath against Anthropic's agent on Claude Sonnet 4; setup about 38 and 240 minutes against about 10 and 15, one developer, one measurement each. See Review notes on changing layouts and success rates. Read as text from the PDF. |
| [Microsoft](https://learn.microsoft.com/en-au/windows-365/agents/when-to-use-w365a) | Yes | Lead only. Microsoft Learn, updated 2 Jun 2026: "Use RPA for predictable, high-volume tasks" and computer-using agents for exception handling, dynamic workflows and long-tail automation. Says agents adapt to layout changes, with no data. |
| [Nov 2025](https://www.anthropic.com/research/prompt-injection-defenses) | Yes | Lead only. Anthropic, 24 Nov 2025: Claude Opus 4.5 in its browser extension, against an internal attacker given 100 attempts per environment; "A 1% attack success rate—while a significant improvement—still represents meaningful risk". |
| [Jun 2026](https://www.alphaxiv.org/abs/2606.05233.md) | Yes | Lead only. arXiv 2606.05233 v1, 3 Jun 2026, checked against the arXiv PDF: 0 of 140 multi-step attacks worked on Claude Sonnet 4.6 and GPT-5.4 (95% upper bound 2.60%); "We do not claim CUAs are unattackable". See Review notes on "independent" and on what was tested. |
| [Dec 2025](https://openai.com/index/hardening-atlas-against-prompt-injection) | Yes | Lead only. OpenAI, Dec 2025: a planted email made the Atlas agent send a resignation instead of an out-of-office reply; after an update, agent mode "successfully detects a prompt injection attempt"; prompt injection is "unlikely to ever be fully “solved”". |
| [Oct 2025](https://blog.cloudflare.com/secure-agentic-commerce/) | Yes | Lead only. Cloudflare, 24 Oct 2025: Visa's Trusted Agent Protocol and Mastercard's Agent Pay use Web Bot Auth to verify registered shopping agents; Cloudflare planned managed rules to let them past while blocking most automated traffic. Announced plans, not results. |

## Review notes

Every source in the table was opened. The papers were downloaded from arXiv as PDFs and searched as text; the web pages were downloaded and read as text. The sources support the figures the report takes from them, with the differences below. "Lead only" marks a source used only for points the run didn't fact-check.

**Wording that doesn't match a source:**

- **"These agents now match or beat people on short desktop tasks" (72% against 79–83%):** the two numbers weren't measured on the same test.
  - The human 72.36% is from the [original 2024 OSWorld paper](https://arxiv.org/abs/2404.07972). The people were computer science students who hadn't seen the tasks or the software before.
  - The OSWorld 2.0 paper gives 79–83% on "OSWorld 1.0", but its introduction puts Claude Opus 4.8's 83.5% on OSWorld-Verified. The paper doesn't name the version for the other two models. OSWorld-Verified is the [July 2025 revision](https://xlang.ai/blog/osworld-verified), which fixed more than 300 issues, unclear instructions among them. Its authors still quote about 72% "from our original study".
  - None of the sources opened reports people doing the revised tasks, so read this as agents passing an old reference score.
- **"Model calls took 75–94% of task time":** this is v1 of the paper, for one agent (Agent S2) on 37 tasks, and it counts planning and reflection only. The May 2026 revision gives 76–96% for Agent S2 and 91–96% for a second agent, GTA1, on 39 tasks. The conclusion is the same. The 12-minute example is in both versions, and the 30 seconds for a person is the authors' estimate.
- **"Included for users with access" (ChatGPT cloud browser):** the linked page says only "if you have access". OpenAI's [cloud browser article](https://help.openai.com/en/articles/20001280-using-cloud-browser-in-chatgpt) says it comes with supported paid plans in eligible regions, that Free and Go don't include it, and that use can count toward a plan's allowance. It isn't free.
- **"Each site decides whether to allow it":** correct, but it is in that second OpenAI article ("each website ultimately decides"), not on the linked page.
- **Browser Use, "model use is extra":** correct for the $0.06 per browser-hour. The $0.03 and $0.04 task prices in the cost section already include the model, search, browser time and traffic. Traffic with the proxy off costs $0.20/GB, which the table leaves out. The low-cost model behind the task prices, GPT-6 Luna, isn't the default for new US projects.
- **"Changing screens are untested ... neither study properly measured that":** true of the 2026 paper, which says its portal didn't change and that adaptability "could not be fully evaluated". The 2025 paper did include a form whose layout changes every round. UiPath completed it in 10 of 10 runs. The agent found the right fields but froze, and failed its only run. It is a small test and not a redesign of a live app, but it doesn't show an advantage for agents.
- **"Agents are quicker to set up":** the setup times are right, but the report leaves out the results. UiPath succeeded in 10 of 10 runs on all three tasks. The agent managed 9 of 10 and 6 of 10 on the two it could finish, and was about 2 and 10 times slower. The 10–15 minutes covers only those two.
- **"In a hospital-report task":** the reports were mammography and breast ultrasound results from one laboratory's web portal, collected for a patient-record platform. The paper doesn't describe a hospital.
- **"An independent preprint":** the only author is affiliated with Patronus AI, an AI evaluation company, and UC Berkeley. That is independent of Anthropic and OpenAI, whose models it tested, but not of the AI industry, and the paper is marked as a preprint. The 0 of 140 is for hand-written attacks in a browser and leaves out one task with a faulty answer key (2 of 158 with it). In the same paper, malicious text in email and chat pages, read from screenshots, got the agents to start on the attacker's goal in 5 of 20 tries, and attacks through coding-agent skills reached 100% on Sonnet 4.6 and 79% on GPT-5.4.
- **"Not a measured breakdown" (OSWorld 2.0 failures):** the paper's appendix does count behaviours, labelled by a model and checked by people. Stopping early or wrongly claiming to be done appears in 75–83% of runs, and trouble reading or locating things on screen in 20–61%, depending on the model. So basic screen errors aren't rare. The labels overlap and don't rank causes.
- **The leaked API key:** that run was Claude Sonnet 4.6, not one of the three models the report names.
- **"Almost half need little or no use of the graphical interface":** Epoch says 15% need only a terminal. For another 30%, scripts can replace "much of the intended GUI use", which is weaker than "little or no".

**Context for figures that are right:**

- **MCPWorld:** all three headline scores had a shell tool switched on, so "screen only" isn't only mouse and keyboard. With it off, the combined agent scored 65.5% against 67.0% for screen only, as the report says. It is one model, Claude 3.7 Sonnet, from 2025.
- **UI-CUBE, people:** 97.9% and 61.2% match the paper. The testers hadn't used the applications before, and the authors list having to type answers as JSON among the reasons for the low complex-task score. The paper doesn't say how many people took part.
- **UI-CUBE, agents:** the ranges are averages over three screen sizes, including 4K, where scores drop sharply. The top of both ranges is UiPath's own agent; Claude and OpenAI scored 67–70% and about 10%.
- **Reflex:** the vision agent handled only one of four reviews on the original prompt. The 53 steps are from three runs with a 14-step walkthrough. Reflex sells an app platform whose framework can generate API endpoints.
- **OSWorld 2.0 costs:** these are for batched actions at each model's highest thinking level. Weaker models in the same table cost $2 to $22 a task and finished 3–8%.
- **Anthropic's tool:** Claude Opus 4.7, Opus 4.6, Sonnet 4.6 and Opus 4.5 support only an earlier version, which still needs a beta header.
- **Google's screenshot scan:** it works only on Gemini 3.5 Flash-Lite or later.

**Rejected claims that match the pages:**

- **Claude Opus 4.8's 20.6% as the best result (0–3):** the paper does say Opus 4.8 "scores best". It is no longer the best: [Snorkel's OSWorld 2.0 leaderboard](https://snorkel.ai/leaderboard/os-world-2-0/), opened for this review, lists Claude Opus 5 at 44.33% fully done. That matches the later figure the report calls unconfirmed. It is one leaderboard, and its entry gives no cost.
- **2.7–4.3 times more steps (1–2):** the abstract of the paper's v2 says this; v1 said 1.4–2.7. In v2's results section the same two numbers are how far the top agent's 41.4% falls on step-weighted scores (15.6% and 9.6%), which isn't a direct count of steps.

**Fetched but not used in the report:** [OSWorld-MCP](https://arxiv.org/html/2510.24563v2) and [arXiv 2611.09847](https://arxiv.org/pdf/2611.09847) both compare screen and tool or API access, so they bear on the API section. They weren't opened for this review. The 26 fetched sources also include Anthropic's computer use docs under a second address and a legal newsletter that gave no claims.

So the numbers hold against their sources. The main thing to correct is the bottom line: the evidence doesn't show that agents now beat people on short tasks.
