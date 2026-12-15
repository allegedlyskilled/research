# research

A wiki of research on AI: tools, models, agents and methods. **[Read the wiki →](https://github.com/allegedlyskilled/research/wiki)**

Each topic page sums up what is known and links to the reports behind it. Every report records the tool and model that produced it, the prompt it answered, and whether its sources have been checked. A report stays Unreviewed until someone other than its author has opened its sources.

## How it works

The pages live in [`wiki/`](wiki/). When a pull request that changes that folder is merged, the [Sync wiki](.github/workflows/sync-wiki.yml) workflow copies it to the wiki tab and turns links like `Agent-Skills.md` into full wiki URLs. Edits made in the wiki tab directly are overwritten, so all changes go through pull requests.

## Contributing

Copy [`wiki/Template-Report.md`](wiki/Template-Report.md) or [`wiki/Template-Topic.md`](wiki/Template-Topic.md) to a new file in `wiki/`, fill it in and open a pull request.

Or let Claude Code do it. This repo is also a skill that turns research into a report page, checks its sources and opens the pull request:

```
/plugin marketplace add allegedlyskilled/marketplace
/plugin install research@allegedlyskilled
```

Or as a skill folder:

```
git clone git@github.com:allegedlyskilled/research.git ~/.claude/skills/research
```

Then ask it to research something and add it to the wiki, or hand it research you already have. It asks before pushing anything.

## Your own wiki

Fork the repo. Forks don't copy the wiki, so enable the wiki in the fork's settings, save any first page in the wiki tab, turn on Actions and run **Sync wiki** once. After that your fork publishes `wiki/` to its own wiki, with links pointing there.

## Scripts

- `scripts/wiki_report.py`: writes report and topic pages into `wiki/`, and `export` mirrors the folder into a wiki clone with full-URL links. Run it with `--help` for the options.
- `scripts/test_wiki_report.py`: the tests. Run with `python3 scripts/test_wiki_report.py`.

## License

CC0 1.0, see LICENSE. Quotes from sources stay under their original copyright.
