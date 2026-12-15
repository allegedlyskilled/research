---
name: research
description: |
  Publish AI research to the allegedlyskilled research wiki as a report page
  with its tool, model, prompt and sources recorded, and keep the topic pages
  and Home in step. Use this when the user wants to save, publish or
  contribute research to the research wiki, says "add this to the wiki",
  "save this report", "publish this research", or has just run a deep
  research and wants it kept. Also use it to start a new topic page. Records
  the exact tool and model that produced the research, never a guess.
---

# Research wiki

The wiki lives at https://github.com/allegedlyskilled/research/wiki. Its pages are a git repo of their own: `git@github.com:allegedlyskilled/research.wiki.git`. A **report** is one research result, dated and never edited after it is published. A **topic** page sums up a subject and links to its reports. Every report says which tool and model produced it.

`<skill-folder>` below means the folder this SKILL.md is in. The script uses only the Python standard library.

## Publishing a report

1. **Get a local clone of the wiki.** Use an existing clone if the user has one, otherwise `git clone git@github.com:allegedlyskilled/research.wiki.git` into a working folder, and `git pull` before writing.
2. **Have the research ready.** If the user hasn't done the research yet, run it first (a deep-research skill if one is available, otherwise research it directly). Save the research text to a file, as written; don't rewrite it.
3. **Record the tool and model exactly.**
   - Research you produced in this session: the tool is the product and command you ran it with (for example `Claude Code /deep-research`), and the model is your exact model ID from your system context (for example `claude-opus-5-5`).
   - Research the user brings from elsewhere: ask which tool and which model. Don't guess from the writing style. If they don't know the model, use `unknown`.
   - Research written by hand: `None` for both.
   - A marketing name such as "Claude" or "GPT" is not a model ID. The script rejects anything with spaces.
4. **Write the prompt as asked**, with names of people, companies and private projects taken out.
5. **Write a summary** of three to five sentences in plain words: what the research found and what to be careful about. No hype, no "comprehensive overview".
6. **Run the script:**

   ```
   python3 <skill-folder>/scripts/wiki_report.py report --wiki <clone> \
     --topic "Agent Skills" --tool "Claude Code /deep-research" --model claude-opus-5-5 \
     --prompt "..." --summary "..." --body research.md
   ```

   It writes `<Topic>-Report-<Mon>-<YYYY>.md`, lists every link in the research under Sources with Checked set to No, creates the topic page if it doesn't exist, adds a row to the topic's Reports table, and lists a new topic on Home.
7. **Check the sources.** Open each source in the Sources table. Where it supports what the report says, set Checked to Yes and say in Notes what it supports. Where it doesn't, or the page is gone, leave No and say what's wrong in Review notes. Never mark a source Yes without opening it. Leave Status as Unreviewed: only someone other than the author can mark a report Verified.
8. **Update the topic page** if the report adds something: a line under Key points that links to the report, or a new open question. Keep each claim traceable to a report.
9. **Commit and push.** One commit per report, with a subject like `Add Agent Skills report for Dec 2026`. Show the user the new pages and ask before pushing, because the wiki is public. If they can't push, give them the page text to paste into the wiki's web editor.

## Starting a topic

```
python3 <skill-folder>/scripts/wiki_report.py topic --wiki <clone> \
  --name "Agent Evals" --intro "One paragraph on what this topic covers." \
  --question "An open question" --question "Another"
```

The intro says what the topic covers. It doesn't make claims that no report backs yet.

## Page rules

The wiki renders GitHub Markdown, so:

- No YAML frontmatter and no `<angle bracket>` placeholders; both render badly.
- Link other wiki pages by full URL: `[Agent Skills](https://github.com/allegedlyskilled/research/wiki/Agent-Skills)`. GitHub renders a short link like `(Agent-Skills)` as `wiki/Agent-Skills`, which breaks on every page except the wiki's front page. All pages sit in one flat list, so the URL is the page name with hyphens for spaces.
- Keep quotes from sources short and linked. Content is CC0, but quotes stay under their owners' copyright.
