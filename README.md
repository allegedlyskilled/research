# research

A wiki of research on AI: tools, models, agents and methods. **[Read the wiki →](https://github.com/allegedlyskilled/research/wiki)**

Each topic page sums up what is known and links to the reports behind it. Every report records the tool and model that produced it, the prompt it answered, and whether its sources have been checked. A report stays Unreviewed until someone other than its author has opened its sources.

## Contributing

Copy the [report template](https://github.com/allegedlyskilled/research/wiki/Template-Report) or the [topic template](https://github.com/allegedlyskilled/research/wiki/Template-Topic) in the wiki and fill it in.

Or let Claude Code do the formatting. This repo is also a skill that turns research into a wiki page:

```
/plugin marketplace add allegedlyskilled/marketplace
/plugin install research@allegedlyskilled
```

Or as a skill folder:

```
git clone git@github.com:allegedlyskilled/research.git ~/.claude/skills/research
```

Then ask it to research something and add it to the wiki, or hand it research you already have. It asks before pushing.

## Scripts

- `scripts/wiki_report.py`: writes a report page, adds it to its topic page and lists new topics on Home. Run it with `--help` for the options.
- `scripts/test_wiki_report.py`: the tests. Run with `python3 scripts/test_wiki_report.py`.

## License

CC0 1.0, see LICENSE. Quotes from sources stay under their original copyright.
