# <img src=".claude-plugin/icon.svg" alt="" width="48" align="absmiddle"> research

A wiki of research on AI: tools, models, agents and methods. **[Read the wiki →](https://github.com/allegedlyskilled/research/wiki)**

Each topic page sums up what is known and links to the reports behind it. Every report records the tool and model that produced it, the prompt it answered, and whether its sources have been checked. A report stays Unreviewed until someone other than its author has opened its sources.

## How it works

The pages live in [`wiki/`](wiki/). When a pull request that changes that folder is merged, the [Sync wiki](.github/workflows/sync-wiki.yml) workflow copies it to the wiki tab and turns links like `Agent-Skills.md` into full wiki URLs. Edits made in the wiki tab directly are overwritten, so all changes go through pull requests.

## Contributing

Anyone can contribute, from outside the org too: fork the repository, add a report, start a topic or review someone else's report in `wiki/`, and open a pull request from your fork. [CONTRIBUTING.md](CONTRIBUTING.md) has the steps and rules, and the pull request template asks for the topic, the tool and model, and how many sources you checked.

To do it by hand, copy [`wiki/Template-Report.md`](wiki/Template-Report.md) or [`wiki/Template-Topic.md`](wiki/Template-Topic.md) to a new file in `wiki/` and fill it in.

Or let Claude Code do it. Install the plugin:

```
/plugin marketplace add allegedlyskilled/marketplace
/plugin install research@allegedlyskilled
```

There is no command to learn. Run Claude Code's own `/deep-research` as usual in your clone of this repository or your fork, and when it saves its report the plugin's hook has Claude start publishing it at once. A background job drafts the report and topic pages in a separate worktree, checks every source, runs the check and commits the pages on a branch named after the report. Then Claude shows you the pages and asks before it pushes anything. It publishes the way you or your workspace's instructions say, as a pull request or a push to the default branch, and asks which if nothing says. You can also ask in plain words to add research you already have.

Without the hook, the same skill works as a folder you ask in plain words:

```
git clone git@github.com:allegedlyskilled/research.git ~/.claude/skills/research
```

## Checks

`python3 scripts/wiki_report.py check --wiki wiki` catches what would break the wiki or its rules: broken page links, full wiki URLs, frontmatter, `<placeholders>` that render as nothing, report pages missing an infobox row or section, model names that aren't model IDs, sources marked No without a note, and reports whose Status doesn't match their topic's table. It runs in three places:

- **Pull requests:** the [Check](.github/workflows/check.yml) workflow runs it with the tests, so it covers contributors who don't use Claude Code.
- **Claude Code:** the plugin's Stop hook runs it when Claude finishes with unpushed changes in `wiki/`, and sends Claude back to fix what it finds. It stays quiet in other repos and raises the same problems only once. The hook comes with the plugin install, not the skill-folder install.
- **The skill** runs it before committing.

## Your own wiki

Fork the repo. Forks don't copy the wiki, so enable the wiki in the fork's settings, save any first page in the wiki tab, turn on Actions and run **Sync wiki** once. After that your fork publishes `wiki/` to its own wiki, with links pointing there.

## Scripts

- `scripts/wiki_report.py`: writes report and topic pages into `wiki/`, `check` lints the folder, and `export` mirrors it into a wiki clone with full-URL links. Run it with `--help` for the options.
- `scripts/wiki_hook.py`: the hooks. It notes when `/deep-research` starts, starts publishing its report at Stop, and runs the check at Stop.
- `scripts/test_wiki_report.py`: the tests. Run with `python3 scripts/test_wiki_report.py`.

## License

CC0 1.0, see LICENSE. Quotes from sources stay under their original copyright.
