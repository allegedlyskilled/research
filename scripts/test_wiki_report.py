#!/usr/bin/env python3
import contextlib
import io
import tempfile
import unittest
from pathlib import Path

import wiki_report

HOME = """Intro.

## Topics

*No topics yet. Start one from the [Topic template](Template-Topic).*

## How it's organised

- stuff
"""

BODY = """# Findings

Skills are folders with a SKILL.md ([spec](https://example.com/spec)).
See https://example.org/post, and [spec again](https://example.com/spec).

```
# not a heading https://example.net/in-code
```
"""


class WikiReportTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.wiki = Path(self.tmp.name)
        (self.wiki / "Home.md").write_text(HOME)
        (self.wiki / "body.md").write_text(BODY)

    def tearDown(self):
        self.tmp.cleanup()

    def run_cli(self, *argv):
        with contextlib.redirect_stdout(io.StringIO()):
            wiki_report.main([*argv[:1], "--wiki", str(self.wiki), *argv[1:]])

    def report(self, model="claude-opus-5-5", date="2026-12-15"):
        self.run_cli("report", "--topic", "Agent Skills", "--tool", "Claude Code /deep-research",
                     "--model", model, "--prompt", "What are agent skills?\n\nBe thorough.",
                     "--summary", "Short summary.", "--body", str(self.wiki / "body.md"), "--date", date)

    def test_report_page_has_infobox_prompt_and_demoted_headings(self):
        self.report()
        page = (self.wiki / "Agent-Skills-Report-Dec-2026.md").read_text()
        self.assertIn("| **Tool** | Claude Code /deep-research |", page)
        self.assertIn("| **Model** | `claude-opus-5-5` |", page)
        self.assertIn("> What are agent skills?\n>\n> Be thorough.", page)
        self.assertIn("### Findings", page)
        self.assertIn("# not a heading", page)
        self.assertNotIn("## not a heading", page)

    def test_sources_are_deduplicated_and_skip_code_blocks(self):
        self.report()
        listed = (self.wiki / "Agent-Skills-Report-Dec-2026.md").read_text().split("## Sources")[1]
        self.assertEqual(listed.count("](https://example.com/spec)"), 1)
        self.assertIn("| [https://example.org/post](https://example.org/post) | No | |", listed)
        self.assertNotIn("example.net", listed)

    def test_report_creates_topic_lists_it_on_home_and_adds_row(self):
        self.report()
        topic = (self.wiki / "Agent-Skills.md").read_text()
        self.assertIn("| 2026-12-15 | [Agent Skills Report Dec 2026](Agent-Skills-Report-Dec-2026.md) |", topic)
        home = (self.wiki / "Home.md").read_text()
        self.assertIn("## Topics\n\n- [Agent Skills](Agent-Skills.md)\n\n## How it's organised", home)
        self.assertNotIn("No topics yet", home)

    def test_second_report_same_month_gets_suffix_and_goes_first(self):
        self.report(date="2026-12-01")
        self.report(date="2026-12-15")
        self.assertTrue((self.wiki / "Agent-Skills-Report-Dec-2026-2.md").exists())
        rows = [l for l in (self.wiki / "Agent-Skills.md").read_text().splitlines() if l.startswith("| 2026")]
        self.assertTrue(rows[0].startswith("| 2026-12-15"))
        self.assertEqual((self.wiki / "Home.md").read_text().count("Agent-Skills.md)"), 1)

    def test_home_topics_stay_sorted(self):
        self.run_cli("topic", "--name", "Model Context Protocol", "--intro", "MCP.")
        self.run_cli("topic", "--name", "Agent Evals", "--intro", "Evals.", "--question", "How?")
        home = (self.wiki / "Home.md").read_text()
        self.assertLess(home.index("Agent Evals"), home.index("Model Context Protocol"))
        self.assertIn("- How?", (self.wiki / "Agent-Evals.md").read_text())

    def test_headings_start_at_level_three_whatever_the_input(self):
        self.assertEqual(wiki_report.demote("### Title\n\n#### Part"), "### Title\n\n#### Part")
        self.assertEqual(wiki_report.demote("# Title\n\n## Part"), "### Title\n\n#### Part")
        self.assertEqual(wiki_report.demote("##### Deep\n\n```\n# code\n```"), "### Deep\n\n```\n# code\n```")

    def test_marketing_model_names_are_rejected(self):
        with self.assertRaises(SystemExit), contextlib.redirect_stderr(io.StringIO()):
            self.report(model="Claude Opus")
        self.report(model="None")

    def test_export_rewrites_page_links_and_mirrors_the_folder(self):
        (self.wiki / "Home.md").write_text(
            "[Skills](Agent-Skills.md) [part](Agent-Skills.md#reports) [site](https://example.com/a.md)\n"
            "```\n[kept](Agent-Skills.md)\n```\n")
        (self.wiki / "images").mkdir()
        (self.wiki / "images" / "chart.png").write_bytes(b"\x89PNG")
        with tempfile.TemporaryDirectory() as dest:
            dest = Path(dest)
            (dest / ".git").mkdir()
            (dest / ".git" / "HEAD").write_text("ref")
            (dest / "Old-Page.md").write_text("gone")
            self.run_cli("export", "--dest", str(dest), "--base-url", "https://github.com/someone/research/wiki")
            home = (dest / "Home.md").read_text()
            self.assertIn("[Skills](https://github.com/someone/research/wiki/Agent-Skills)", home)
            self.assertIn("[part](https://github.com/someone/research/wiki/Agent-Skills#reports)", home)
            self.assertIn("[site](https://example.com/a.md)", home)
            self.assertIn("[kept](Agent-Skills.md)", home)
            self.assertFalse((dest / "Old-Page.md").exists())
            self.assertTrue((dest / ".git" / "HEAD").exists())
            self.assertEqual((dest / "images" / "chart.png").read_bytes(), b"\x89PNG")

    def test_page_names_drop_characters_the_wiki_rejects(self):
        self.assertEqual(wiki_report.page_name('AI: "Agents" / Tools?'), "AI-Agents-Tools")


if __name__ == "__main__":
    unittest.main()
