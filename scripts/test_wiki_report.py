#!/usr/bin/env python3
import contextlib
import io
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import wiki_hook
import wiki_report

HOOK = Path(__file__).with_name("wiki_hook.py")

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
            subprocess.run(["git", "init", "-q", str(dest)], check=True)
            subprocess.run(["git", "-C", str(dest), "remote", "add", "origin",
                            "https://github.com/someone/research.wiki.git"], check=True)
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

    def test_export_refuses_a_folder_that_is_not_a_wiki_clone(self):
        with tempfile.TemporaryDirectory() as dest:
            dest = Path(dest)
            subprocess.run(["git", "init", "-q", str(dest)], check=True)
            subprocess.run(["git", "-C", str(dest), "remote", "add", "origin",
                            "https://github.com/someone/research.git"], check=True)
            (dest / "README.md").write_text("keep")
            with self.assertRaises(SystemExit):
                self.run_cli("export", "--dest", str(dest), "--base-url", "https://github.com/someone/research/wiki")
            self.assertTrue((dest / "README.md").exists())

    def test_sources_keep_brackets_inside_urls(self):
        listed = wiki_report.sources("[Foo](https://en.wikipedia.org/wiki/Foo_(bar)) and "
                                     "(see https://en.wikipedia.org/wiki/Baz_(qux)).")
        self.assertIn("](https://en.wikipedia.org/wiki/Foo_(bar))", listed)
        self.assertIn("](https://en.wikipedia.org/wiki/Baz_(qux))", listed)
        self.assertNotIn("(bar |", listed)
        self.assertEqual(listed.count("| No |"), 2)

    def test_page_names_drop_characters_the_wiki_rejects(self):
        self.assertEqual(wiki_report.page_name('AI: "Agents" / Tools?'), "AI-Agents-Tools")


class CheckTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.wiki = Path(self.tmp.name)
        (self.wiki / "Home.md").write_text(HOME)
        (self.wiki / "body.md").write_text(BODY)
        with contextlib.redirect_stdout(io.StringIO()):
            wiki_report.main(["report", "--wiki", str(self.wiki), "--topic", "Agent Skills", "--tool", "Claude Code",
                              "--model", "claude-opus-5-5", "--prompt", "Q?", "--summary", "S.",
                              "--body", str(self.wiki / "body.md"), "--date", "2026-12-15"])
        (self.wiki / "body.md").unlink()
        self.report = self.wiki / "Agent-Skills-Report-Dec-2026.md"
        # A fresh report lists its sources as No with no note; give them notes as the skill does.
        self.report.write_text(self.report.read_text().replace("| No | |", "| No | Page gone |"))

    def tearDown(self):
        self.tmp.cleanup()

    def edit(self, page, old, new):
        path = self.wiki / page
        self.assertIn(old, path.read_text())
        path.write_text(path.read_text().replace(old, new))

    def problems(self):
        return "\n".join(wiki_report.check_wiki(self.wiki))

    def test_pages_the_script_writes_pass(self):
        self.assertEqual(self.problems(), "")

    def test_unchecked_source_needs_a_note(self):
        self.edit(self.report.name, "| No | Page gone |", "| No | |")
        self.assertIn("marked No with no note", self.problems())

    def test_frontmatter_full_wiki_links_and_missing_pages_are_flagged(self):
        self.edit("Agent-Skills.md", "Newest first.", "Newest first. [x](https://github.com/a/b/wiki/Home) [y](Nope.md)")
        (self.wiki / "Extra.md").write_text("---\ntitle: x\n---\n")
        found = self.problems()
        self.assertIn("Agent-Skills.md: links to a wiki page by full URL", found)
        self.assertIn("Agent-Skills.md: links to Nope.md, which doesn't exist", found)
        self.assertIn("Extra.md: starts with YAML frontmatter", found)

    def test_angle_placeholders_flagged_only_outside_code(self):
        self.edit("Agent-Skills.md", "Newest first.", "Newest first. `<ok>` and <placeholder>")
        found = self.problems()
        self.assertIn("<placeholder>", found)
        self.assertNotIn("<ok>", found)

    def test_autolinks_are_not_placeholders(self):
        self.edit("Agent-Skills.md", "Newest first.",
                  "Newest first. <https://arxiv.org/abs/2411.15114> <mailto:a@example.com> <a@example.com> <name here>")
        found = self.problems()
        self.assertNotIn("arxiv", found)
        self.assertNotIn("example.com", found)
        self.assertIn("<name here>", found)

    def test_report_infobox_and_status_rules(self):
        self.edit(self.report.name, "| **Model** | `claude-opus-5-5` |", "| **Model** | `Claude Opus` |")
        self.edit(self.report.name, "| **Status** | Unreviewed |", "| **Status** | Verified |")
        found = self.problems()
        self.assertIn("is not an exact model ID", found)
        self.assertIn("Verified needs a reviewer", found)
        self.assertIn("Status is Verified but Agent-Skills.md lists it as Unreviewed", found)

    def test_report_missing_from_topic_and_topic_missing_from_home(self):
        self.edit("Agent-Skills.md", "[Agent Skills Report Dec 2026](Agent-Skills-Report-Dec-2026.md)", "Gone")
        self.edit("Home.md", "- [Agent Skills](Agent-Skills.md)", "")
        found = self.problems()
        self.assertIn("not listed in the Reports table on Agent-Skills.md", found)
        self.assertIn("Agent-Skills.md: topic is not listed under Topics on Home.md", found)

    def test_templates_may_link_to_example_pages(self):
        (self.wiki / "Template-Topic.md").write_text("[x](Topic-Name.md) <placeholder>")
        self.assertEqual(self.problems(), "")


class HookTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.repo = Path(self.tmp.name) / "repo"
        self.repo.mkdir()
        os.mkdir(self.tmp.name + "/state")
        self.git("init", "-q", "-b", "main")

    def tearDown(self):
        self.tmp.cleanup()

    def git(self, *args):
        subprocess.run(["git", "-C", str(self.repo), "-c", "user.name=T", "-c", "user.email=t@example.com", *args],
                       check=True, capture_output=True)

    def hook(self, **event):
        event = {"cwd": str(self.repo), "session_id": "s1", "hook_event_name": "Stop", **event}
        r = subprocess.run([sys.executable, "-B", str(HOOK)], input=json.dumps(event), capture_output=True,
                           text=True, check=True, env={**os.environ, "TMPDIR": self.tmp.name + "/state"})
        return json.loads(r.stdout) if r.stdout.strip() else None

    def make_wiki(self):
        (self.repo / "wiki").mkdir()
        (self.repo / "wiki" / "Home.md").write_text(HOME)
        self.git("add", "-A")
        self.git("commit", "-qm", "init")

    def write_report(self):
        (self.repo / "reports").mkdir(exist_ok=True)
        (self.repo / "reports" / "Vector search.md").write_text("# Vector search\n")

    def test_starts_publishing_once_after_a_typed_deep_research(self):
        self.make_wiki()
        self.hook(hook_event_name="UserPromptExpansion", command_name="deep-research")
        self.assertIsNone(self.hook())
        self.write_report()
        out = self.hook()
        self.assertEqual(out["decision"], "block")
        for part in ("Vector search.md", "without asking first", "background job", "git worktree",
                     "Claude Code /deep-research", "`question` field", "renames its branch after the report",
                     "commits the pages there once the check passes", "never amends", "without pushing","ask before pushing", "CONTRIBUTING", "ask which"):
            self.assertIn(part, out["reason"])
        self.assertIsNone(self.hook())

    def test_silent_while_a_draft_sits_in_another_worktree(self):
        self.make_wiki()
        draft = Path(self.tmp.name) / "draft"
        self.git("worktree", "add", "-q", "-b", "draft", str(draft))
        (draft / "wiki" / "Home.md").write_text(HOME + "\n[broken](Nope.md)\n")
        self.assertIsNone(self.hook())
        self.git("-C", str(draft), "commit", "-qam", "Draft")
        self.assertIsNone(self.hook())

    def test_offers_after_deep_research_started_by_the_skill_tool(self):
        self.make_wiki()
        self.hook(hook_event_name="PreToolUse", tool_name="Skill",
                  tool_input={"skill": "anthropic-skills:deep-research"})
        self.write_report()
        self.assertEqual(self.hook()["decision"], "block")

    def test_offers_after_the_deep_research_workflow_completes(self):
        self.make_wiki()
        self.hook(hook_event_name="UserPromptExpansion", command_name="deep-research")
        out_file = Path(self.tmp.name) / "wf.output"
        transcript = Path(self.tmp.name) / "t.jsonl"
        note = ("<task-notification>\n<task-id>w1</task-id>\n<output-file>%s</output-file>\n<status>completed</status>\n"
                "<summary>Dynamic workflow \"Deep research harness\" completed</summary>\n</task-notification>" % out_file)
        transcript.write_text(json.dumps({"type": "user", "message": {"role": "user", "content": note}}) + "\n")
        self.assertIsNone(self.hook(transcript_path=str(transcript)))  # output file not written yet
        out_file.write_text("{}")
        out = self.hook(transcript_path=str(transcript))
        self.assertEqual(out["decision"], "block")
        self.assertIn("wf.output", out["reason"])
        self.assertIsNone(self.hook(transcript_path=str(transcript)))

    def finish_workflows(self, *names):
        out = []
        for name in names:
            path = Path(self.tmp.name) / f"{name}.output"
            path.write_text("{}")
            out.append(json.dumps({"type": "user", "message": {"role": "user", "content": (
                f"<task-notification>\n<output-file>{path}</output-file>\n<status>completed</status>\n"
                "<summary>Dynamic workflow \"Deep research harness\" completed</summary>\n</task-notification>")}}) + "\n")
        transcript = Path(self.tmp.name) / "t.jsonl"
        with open(transcript, "a") as f:
            f.writelines(out)
        return str(transcript)

    def test_overlapping_deep_research_runs_each_start_a_draft(self):
        self.make_wiki()
        for _ in range(2):
            self.hook(hook_event_name="UserPromptExpansion", command_name="deep-research")
        self.assertIn("a.output", self.hook(transcript_path=self.finish_workflows("a"))["reason"])
        transcript = self.finish_workflows("b")
        reason = self.hook(transcript_path=transcript)["reason"]
        self.assertIn("b.output", reason)
        self.assertNotIn("a.output", reason)
        self.assertIsNone(self.hook(transcript_path=transcript))

    def test_runs_that_finish_together_are_named_together(self):
        self.make_wiki()
        self.hook(hook_event_name="UserPromptExpansion", command_name="deep-research")
        transcript = self.finish_workflows("a", "b")
        reason = self.hook(transcript_path=transcript)["reason"]
        for part in ("a.output", "b.output", "its own background job"):
            self.assertIn(part, reason)
        self.assertIsNone(self.hook(transcript_path=transcript))

    def test_a_run_that_finishes_as_the_next_one_starts_still_counts(self):
        self.make_wiki()
        self.hook(hook_event_name="UserPromptExpansion", command_name="deep-research")
        transcript = self.finish_workflows("a")
        self.hook(hook_event_name="UserPromptExpansion", command_name="deep-research", transcript_path=transcript)
        self.assertIn("a.output", self.hook(transcript_path=transcript)["reason"])

    def test_results_from_before_the_first_start_stay_quiet(self):
        self.make_wiki()
        transcript = self.finish_workflows("old")
        self.assertIsNone(self.hook(transcript_path=transcript))
        self.hook(hook_event_name="UserPromptExpansion", command_name="deep-research", transcript_path=transcript)
        self.assertIsNone(self.hook(transcript_path=transcript))

    def test_ignores_agents_that_only_mention_deep_research(self):
        transcript = Path(self.tmp.name) / "t.jsonl"
        notes = [("a1", 'Agent "Check deep-research start marker" finished'),
                 ("w1", 'Dynamic workflow "Deep research harness — fan-out web searches, fetch sources, adversarially '
                        'verify claims, synthesize a cited report." completed')]
        transcript.write_text("".join(json.dumps({"type": "user", "message": {"role": "user", "content": (
            "<task-notification>\n<task-id>%s</task-id>\n<tool-use-id>toolu_1</tool-use-id>\n"
            "<output-file>/tmp/tasks/%s.output</output-file>\n<status>completed</status>\n"
            "<summary>%s</summary>\n</task-notification>" % (tid, tid, summary))}}) + "\n" for tid, summary in notes))
        self.assertEqual(wiki_hook.workflow_outputs({"transcript_path": str(transcript)}),
                         [Path("/tmp/tasks/w1.output")])

    def test_silent_about_deep_research_outside_a_research_wiki_repo(self):
        self.hook(hook_event_name="UserPromptExpansion", command_name="deep-research")
        self.write_report()
        self.assertIsNone(self.hook())

    def test_silent_about_reports_without_a_deep_research(self):
        self.hook(hook_event_name="UserPromptExpansion", command_name="review")
        self.write_report()
        self.assertIsNone(self.hook())

    def test_silent_in_a_repo_without_a_research_wiki(self):
        (self.repo / "README.md").write_text("hi")
        self.assertIsNone(self.hook())

    def test_silent_when_wiki_has_no_changes(self):
        (self.repo / "wiki").mkdir()
        (self.repo / "wiki" / "Home.md").write_text(HOME.replace("Topic template](Template-Topic)", "x](Nope.md)"))
        self.git("add", "-A")
        self.git("commit", "-qm", "init")
        self.assertIsNone(self.hook())

    def test_blocks_once_on_problems_in_changed_pages(self):
        (self.repo / "wiki").mkdir()
        (self.repo / "wiki" / "Home.md").write_text(HOME + "\n[broken](Nope.md)\n")
        out = self.hook()
        self.assertEqual(out["decision"], "block")
        self.assertIn("Nope.md, which doesn't exist", out["reason"])
        self.assertIsNone(self.hook())


if __name__ == "__main__":
    unittest.main()
