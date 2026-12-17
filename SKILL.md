---
name: research
description: |
  Publish AI research to a research wiki as a report page with its tool,
  model, prompt and sources recorded, and keep the topic pages and Home in
  step. The pages live in a repository's wiki/ folder and reach the GitHub
  wiki through a pull request. Use this when the user wants to save, publish
  or contribute research to the research wiki, says "add this to the wiki",
  "save this report", "publish this research", or has just run a deep
  research and wants it kept. Also use it to start a new topic page. Records
  the exact tool and model that produced the research, never a guess.
user-invocable: false
---

# Research wiki

The pages live in the `wiki/` folder of a repository: https://github.com/allegedlyskilled/research by default, or a fork of it. When a change to `wiki/` is merged into `main`, the repository's workflow copies the folder to its GitHub wiki. Nobody edits the wiki tab directly; edits made there are overwritten.

A **report** is one research result, dated and never edited after it is merged. A **topic** page sums up a subject and links to its reports. Every report says which tool and model produced it.

`<skill-folder>` below means the folder this SKILL.md is in. The script uses only the Python standard library.

## Publishing a report

1. **Get a clone of the repository.** Use the one the user is working in if it has a `wiki/` folder. Otherwise clone the user's fork, or fork https://github.com/allegedlyskilled/research with `gh repo fork --clone` if they have no write access. Pull `main` and create a branch named after the report, such as `agent-skills-report-dec-2026`, in a new `git worktree` if you're drafting in the background, so the checkout the user is in stays clean until they approve.
2. **Have the research ready.** If the user hasn't done the research yet, run it first (a deep-research skill if one is available, otherwise research it directly). Save the research text to a file outside the repository, as written; don't rewrite it.
3. **Record the tool and model exactly.**
   - Research you produced in this session: the tool is the product and command you ran it with (for example `Claude Code /deep-research`), and the model is your exact model ID from your system context (for example `claude-opus-5-5`).
   - Research the user brings from elsewhere: ask which tool and which model. Don't guess from the writing style. If they don't know the model, use `unknown`.
   - Research written by hand: `None` for both.
   - A marketing name such as "Claude" or "GPT" is not a model ID. The script rejects anything with spaces.
4. **Write the prompt as asked**, with names of people, companies and private projects taken out.
5. **Write a summary** of three to five sentences in plain words: what the research found and what to be careful about. No hype, no "comprehensive overview".
6. **Run the script:**

   ```
   python3 <skill-folder>/scripts/wiki_report.py report --wiki <repo>/wiki \
     --topic "Agent Skills" --tool "Claude Code /deep-research" --model claude-opus-5-5 \
     --prompt "..." --summary "..." --body research.md
   ```

   It writes `<Topic>-Report-<Mon>-<YYYY>.md`, lists every link in the research under Sources with Checked set to No, creates the topic page if it doesn't exist, adds a row to the topic's Reports table, and lists a new topic on Home.
7. **Check the sources.** Open each source in the Sources table. Where it supports what the report says, set Checked to Yes and say in Notes what it supports. Where it doesn't, or the page is gone, leave No and say what's wrong in Review notes. Never mark a source Yes without opening it. Leave Status as Unreviewed: only someone other than the author can mark a report Verified.
8. **Update the topic page** if the report adds something: a line under Key points that links to the report, or a new open question. Keep each claim traceable to a report.
9. **Run the check** and fix everything it lists: `python3 <skill-folder>/scripts/wiki_report.py check --wiki <repo>/wiki`. It catches broken page links, full wiki URLs, frontmatter, `<placeholders>`, missing infobox rows or sections, model names that aren't IDs, sources marked No without a note, and reports whose Status doesn't match their topic's table. The same check runs on every pull request, and the plugin's Stop hook runs it when you finish with changes in `wiki/`.
10. **Commit, then publish the way the user works.** Commit on the report's branch once the check passes: one commit per report, with a subject like `Add Agent Skills report for Dec 2026`. Don't amend it; if something needs fixing afterwards, add another commit. Show the user the new pages and ask before pushing anything, because the repository is public. Publish the way the user or the workspace's instructions (CLAUDE.md, CONTRIBUTING) say; if nothing says, ask which they want:
    - **Pull request:** push the branch (to the user's fork if they have no write access) and open a pull request against `main` of the repository that hosts the wiki. If the repository has a pull request template (`.github/pull_request_template.md`), fill it in, ticking only the boxes that are true; otherwise write a short body: the topic, the tool and model, and how many sources were confirmed.
    - **Push to the default branch:** rebase the branch onto the remote's default branch if it has moved, fast-forward that branch and push it. Never force-push.

    If you drafted in a worktree, remove it afterwards with `git worktree remove`, and delete the local branch once it is merged.

## Starting a topic

```
python3 <skill-folder>/scripts/wiki_report.py topic --wiki <repo>/wiki \
  --name "Agent Evals" --intro "One paragraph on what this topic covers." \
  --question "An open question" --question "Another"
```

The intro says what the topic covers. It doesn't make claims that no report backs yet. Commit and open a pull request as for a report.

## Page rules

The wiki renders GitHub Markdown, so:

- No YAML frontmatter and no `<angle bracket>` placeholders; both render badly.
- Link other pages by file name: `[Agent Skills](Agent-Skills.md)`. That works when browsing the repository, and the sync rewrites it to the full wiki URL, because GitHub breaks short links on every wiki page except the front page. All pages sit in one flat folder.
- Keep quotes from sources short and linked. Content is CC0, but quotes stay under their owners' copyright.

## Running your own wiki

Fork the repository, enable the wiki in the fork's settings and save any first page in the wiki tab, because GitHub creates the wiki's git repository only then. Turn on Actions in the fork and run the **Sync wiki** workflow once. From then on, every merge to `main` that touches `wiki/` updates the wiki, with links pointing at the fork's own wiki. Under Settings, restrict wiki editing to collaborators so nobody edits pages the sync will overwrite.
