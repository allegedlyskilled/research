#!/usr/bin/env python3
"""Stop hook: before the agent finishes, check the research wiki pages it changed.

Runs only in a repository with a research wiki (wiki/Home.md with a Topics
section) and only when wiki/ has changes that aren't on the remote yet. It runs
wiki_report.py's check and sends the agent back with the problems, raising each
set once so it can't loop. Answers {"decision": "block", "reason": ...} for
Claude-style events and {"followup_message": ...} for the camelCase `stop` event.
"""
import hashlib
import json
import os
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from wiki_report import check_wiki  # noqa: E402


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


def main():
    try:
        event = json.loads(sys.stdin.read() or "{}")
    except ValueError:
        event = {}
    if event.get("status") in ("aborted", "error"):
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
    if event.get("hook_event_name") == "stop" or "cursor_version" in event:
        print(json.dumps({"followup_message": msg}))
    else:
        print(json.dumps({"decision": "block", "reason": msg}))


if __name__ == "__main__":
    main()
