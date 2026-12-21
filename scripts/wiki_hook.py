#!/usr/bin/env python3
"""Hooks for the research wiki.

When /deep-research starts (typed, or the Skill tool) in a repository with a
research wiki, it notes the session. At Stop, if that research has saved a
report under reports/, or the deep-research workflow has reported its output
file in the transcript, it sends the agent back once per result to start
drafting it for the wiki in a separate worktree, committed on its own branch,
asking the user before anything is pushed. Runs may overlap.

Otherwise, at Stop, it checks the research wiki pages the agent changed: only in
a repository with a research wiki (wiki/Home.md with a Topics section) and only
when wiki/ has changes that aren't on the remote yet. It raises each set of
problems once so it can't loop. Answers {"decision": "block", "reason": ...} for
Claude-style events and {"followup_message": ...} for the camelCase `stop` event.
"""
import hashlib
import json
import os
import pathlib
import re
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from wiki_report import check_wiki  # noqa: E402

STATE = pathlib.Path(tempfile.gettempdir()) / "research-hook"


def sh(repo, *args):
    r = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True)
    return r.stdout.strip() if r.returncode == 0 else ""


def repo_root(event):
    for r in (event.get("cwd"), os.environ.get("CLAUDE_PROJECT_DIR"), os.getcwd()):
        if r and os.path.isdir(r):
            top = sh(r, "rev-parse", "--show-toplevel")
            if top:
                return pathlib.Path(top)
    return None


def is_research_wiki(repo):
    home = repo / "wiki" / "Home.md"
    return home.is_file() and "## Topics" in home.read_text()


def wiki_changed(repo):
    if sh(repo, "status", "--porcelain", "--", "wiki"):
        return True
    upstream = sh(repo, "rev-parse", "--abbrev-ref", "@{upstream}") or ("origin/main" if sh(repo, "rev-parse", "--verify", "--quiet", "origin/main") else "")
    return bool(upstream and sh(repo, "diff", "--name-only", f"{upstream}...HEAD", "--", "wiki"))


def already_said(repo, key):
    digest = hashlib.sha1(key.encode()).hexdigest()
    mark = repo / sh(repo, "rev-parse", "--git-path", "research-hook-seen")
    seen = mark.read_text().split() if mark.is_file() else []
    if digest in seen:
        return True
    try:
        mark.write_text("\n".join((seen + [digest])[-50:]) + "\n")
    except OSError:
        pass
    return False


def marker(event):
    return STATE / (re.sub(r"[^\w-]", "", event.get("session_id", "")) or "default")


def is_deep_research(event):
    name = event.get("command_name") or (event.get("tool_input") or {}).get("skill") or ""
    return name.split(":")[-1] == "deep-research"


def workflow_outputs(event):
    # The deep-research workflow writes no reports/ file; its result arrives as a background-task notification.
    # Only workflow summaries count: an agent's summary quotes its title, which may mention deep research too.
    path = event.get("transcript_path")
    if not path or not os.path.isfile(path):
        return []
    found = []
    with open(path, errors="replace") as f:
        for line in f:
            if "<task-notification>" not in line:
                continue
            try:
                content = json.loads(line).get("message", {}).get("content")
            except (ValueError, AttributeError):
                continue
            if isinstance(content, list):
                content = "\n".join(c.get("text", "") for c in content if isinstance(c, dict))
            if isinstance(content, str):
                found += re.findall(r"<output-file>([^<]+)</output-file>\s*<status>completed</status>\s*"
                                    r"<summary>Dynamic workflow \"[^\"<]*deep.research", content, re.I)
    return [pathlib.Path(p) for p in found]


def handled(event):
    # Workflow outputs already raised or older than the session's first run. It outlives the marker because runs overlap.
    return marker(event).with_suffix(".handled")


def note_start(event):
    STATE.mkdir(parents=True, exist_ok=True)
    marker(event).write_text(event.get("cwd") or os.getcwd())
    if not handled(event).is_file():
        handled(event).write_text("".join(f"{p}\n" for p in workflow_outputs(event)))


def new_reports(event):
    mark, done = marker(event), handled(event)
    if done.is_file():
        seen = done.read_text().splitlines()
        found = [p for p in dict.fromkeys(workflow_outputs(event)) if str(p) not in seen and p.is_file()]
        if found:
            with open(done, "a") as f:
                f.writelines(f"{p}\n" for p in found)
            mark.unlink(missing_ok=True)
            return found
    if not mark.is_file():
        return []
    since = mark.stat().st_mtime
    reports = pathlib.Path(mark.read_text().strip() or ".") / "reports"
    found = [p for p in reports.glob("*.md") if p.is_file() and p.stat().st_mtime >= since]
    if not found:
        return []
    mark.unlink()
    return [max(found, key=lambda p: p.stat().st_mtime)]


def reply(event, msg):
    if event.get("hook_event_name") == "stop" or "cursor_version" in event:
        print(json.dumps({"followup_message": msg}))
    else:
        print(json.dumps({"decision": "block", "reason": msg}))


def main():
    try:
        event = json.loads(sys.stdin.read() or "{}")
    except ValueError:
        event = {}
    if event.get("hook_event_name") in ("UserPromptExpansion", "PreToolUse"):
        repo = repo_root(event)
        if is_deep_research(event) and repo and is_research_wiki(repo):
            note_start(event)
        return
    if event.get("status") in ("aborted", "error"):
        return
    reports = new_reports(event)
    if reports:
        each = "Do this for each one, in its own background job. " if len(reports) > 1 else ""
        # Drafting in another worktree keeps wiki/ here clean, so the check below doesn't block every stop meanwhile.
        reply(event, f"/deep-research saved its result to {' and '.join(map(str, reports))}. {each}"
                     "Start publishing it to the research wiki now, "
                     "without asking first: load the research skill and start a background job that, in a new git "
                     "worktree on its own branch (not this checkout), writes the report and topic pages with "
                     "`wiki_report.py report` (tool `Claude Code /deep-research`, model your exact model ID, prompt "
                     "from the output's `question` field, or the user's /deep-research question if it has none), "
                     "opens and checks every source, updates the topic page, runs `wiki_report.py check`, renames "
                     "its branch after the report and commits the pages there once the check passes, as one commit "
                     "that it never amends, without pushing. When it is done, "
                     "show the user the pages and ask before pushing anything: the wiki is public. Publish the way "
                     "the user or the workspace's instructions (CLAUDE.md, CONTRIBUTING) say, such as a pull request "
                     "or a push to the default branch; if nothing says, ask which. Then remove the worktree.")
        return
    repo = repo_root(event)
    if not repo or not is_research_wiki(repo) or not wiki_changed(repo):
        return
    problems = check_wiki(repo / "wiki")
    if not problems or already_said(repo, "\n".join(problems)):
        return
    msg = ("The research wiki pages in wiki/ have problems. Fix them before finishing, following the "
           "research skill's page rules, then run `python3 scripts/wiki_report.py check --wiki wiki`:\n- "
           + "\n- ".join(problems))
    reply(event, msg)


if __name__ == "__main__":
    main()
