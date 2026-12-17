# Contributing

Anyone can add to this wiki. You don't need to be in the allegedlyskilled org: fork the repository and open a pull request from your fork. Nobody edits the wiki tab directly, because the sync overwrites it on every merge.

There are three ways to help:

- **Add a report:** research you ran on a topic, with its tool, model, prompt and sources.
- **Start a topic:** a new page that later reports link to.
- **Review a report:** open the sources of someone else's report and mark it Verified, or say what's wrong. This is the most useful thing you can do, because a report stays Unreviewed until someone other than its author has checked it.

## From a fork

1. Fork https://github.com/allegedlyskilled/research and clone your fork:

   ```
   gh repo fork allegedlyskilled/research --clone
   cd research
   git checkout -b open-weight-models-report-dec-2026
   ```

2. Make your change in `wiki/` (see below).
3. Run the check and the tests. Both use only the Python standard library:

   ```
   python3 scripts/wiki_report.py check --wiki wiki
   python3 scripts/test_wiki_report.py
   ```

4. Push the branch to your fork and open a pull request against `main` of allegedlyskilled/research. Fill in the template it shows you.

The **Check** workflow runs the same check on your pull request. If it's your first contribution, a maintainer has to approve the run before it starts.

### With Claude Code

Install the plugin, then run `/deep-research` in your clone of the fork, or ask Claude to add research you already have:

```
/plugin marketplace add allegedlyskilled/marketplace
/plugin install research@allegedlyskilled
```

Claude drafts the pages in a separate worktree, opens every source, runs the check and commits the pages on a branch named after the report. It asks you before it pushes the branch to your fork and opens the pull request.

## Adding a report

- Write it with the script, or copy [`wiki/Template-Report.md`](wiki/Template-Report.md):

  ```
  python3 scripts/wiki_report.py report --wiki wiki \
    --topic "Open Weight Models" --tool "ChatGPT Deep Research" --model o3-deep-research \
    --prompt "..." --summary "..." --body research.md
  ```

- **Tool and model:** the exact product and model ID that produced the research, such as `claude-opus-5-5`, not a marketing name such as "Claude" or "GPT". Use `unknown` if you don't know the model, and `None` for both if you wrote it by hand.
- **Prompt:** the question as you asked it, with names of people, companies and private projects taken out.
- **Sources:** open every source. Mark it Yes only if the page supports what the report says, and say what it supports in Notes. Otherwise leave it No and explain why in Review notes.
- **Status:** leave it Unreviewed. You can't verify your own report.
- **Topic page:** add a key point that links to your report, or a new open question. The script adds the row to the topic's Reports table.
- **Published reports aren't edited.** If something changes, add a newer report and update the topic page.

## Starting a topic

```
python3 scripts/wiki_report.py topic --wiki wiki \
  --name "Agent Evals" --intro "One paragraph on what this topic covers." \
  --question "An open question"
```

Or copy [`wiki/Template-Topic.md`](wiki/Template-Topic.md). The intro says what the topic covers. It doesn't make claims that no report backs yet.

## Reviewing a report

1. Pick a report whose Status is Unreviewed. You must not be its author.
2. Open every source in its Sources table and read it against the report.
3. If the report holds up:
   - set **Status** to `Verified`;
   - set **Reviewed by** to your GitHub handle;
   - change the report's Status in its topic page's Reports table to match.
4. If you find problems, add them to the report's Review notes and leave the Status as Unreviewed. Corrections to the text go in a newer report, not in this one.

## Rules

- Change only files in `wiki/`. Changes to the scripts, hooks or plugin are welcome too, but in a separate pull request.
- No YAML frontmatter and no `<angle bracket>` placeholders: both render badly on the wiki.
- Link other pages by file name, such as `[Agent Skills](Agent-Skills.md)`. The sync turns these into wiki links.
- Keep quotes from sources short and linked.
- One report per pull request.

## License

Wiki content is CC0 1.0 (see [LICENSE](LICENSE)). By contributing, you release your pages under CC0. Quotes from sources stay under their owners' copyright.
