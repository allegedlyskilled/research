Computer use agents operate a graphical interface the way a person does, by reading the screen and moving the mouse and keyboard, or by driving a browser. This topic covers the tools, their reliability and where they are used.

## Key points

- These agents run in a loop: the model gets a screenshot, returns an action such as a click or keystroke, and software carries it out and sends a new screenshot. In Anthropic's and Google's developer tools, the developer's own code performs each action. ([Dec 2026 report](Computer-Use-Agents-Report-Dec-2026.md))
- On OSWorld, a benchmark of short desktop tasks, mid-2026 models scored 79–83% against a human baseline of about 72%. The human figure is from the original 2024 task set and the agents appear to have run a 2025 revision, so it doesn't show that agents beat people. Epoch AI also found that a terminal or scripts can replace much of the screen work in almost half the tasks. ([Dec 2026 report](Computer-Use-Agents-Report-Dec-2026.md))
- On OSWorld 2.0, whose median task takes a person about 1.6 hours, Claude Opus 4.8, Claude Opus 4.7 and GPT-5.5 fully finished 13–21% of tasks, or 49–55% counting partial credit, at an average of about $25 to $72 a task at maximum effort. Later models score higher. ([Dec 2026 report](Computer-Use-Agents-Report-Dec-2026.md))
- On live websites, the best run on Princeton's Online Mind2Web leaderboard finished 42% of tasks. The leaderboard stopped adding models after those of August 2025. ([Dec 2026 report](Computer-Use-Agents-Report-Dec-2026.md))
- They are slow, mostly because of model calls: in a study of 2025 agents, planning and reflection took 75–94% of task time (76–96% in the paper's 2026 revision). ([Dec 2026 report](Computer-Use-Agents-Report-Dec-2026.md))
- Anthropic charges normal token prices, plus about 4,500 input tokens per request and roughly 1,000–1,800 per screenshot. Browser Use charges $0.06 per hour for a hosted browser, with proxy traffic and model use on top. ChatGPT's agent mode has been replaced by a cloud browser that works on supported websites. ([Dec 2026 report](Computer-Use-Agents-Report-Dec-2026.md))
- Prompt injection is unsolved: text on a page or in an image can override the user's instructions. Anthropic advises an isolated machine, a list of allowed sites, no login details and a person confirming financial transactions. Google says to avoid actions where serious errors can't be corrected, and its screenshot scan for injected instructions is off by default. ([Dec 2026 report](Computer-Use-Agents-Report-Dec-2026.md))
- The run checked no claim comparing these agents with APIs, MCP or robotic process automation (RPA), and none measuring their use in shopping, enterprise work or software testing. The report lists unchecked leads on each. ([Dec 2026 report](Computer-Use-Agents-Report-Dec-2026.md))

## Open questions

- Which tasks are reliable enough to run without a person watching?
- How do these agents handle logins, payments and other sensitive steps?
- On the same task, how do screen agents, API or MCP agents and RPA compare for success, cost and upkeep, especially when screens change?
- How do the newest models compare with people doing the same version of the same tasks, on desktops and on live websites?
- How often do prompt injection attacks work against shipping products, measured by someone other than the vendor?
- Which major websites block or allow these agents, and on what terms?

## Reports

Newest first.

| Date | Report | Tool | Model | Status |
|---|---|---|---|---|
| 2026-12-21 | [Computer Use Agents Report Dec 2026](Computer-Use-Agents-Report-Dec-2026.md) | Claude Code /deep-research | `claude-opus-5-5` | Unreviewed |
