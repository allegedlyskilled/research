#!/usr/bin/env python3
"""Write research reports and topic pages into the repo's wiki/ folder, and export it to a GitHub wiki.

  wiki_report.py topic  --wiki DIR --name NAME --intro TEXT [--question Q ...]
  wiki_report.py report --wiki DIR --topic NAME --tool TOOL --model MODEL
                        --prompt TEXT --summary TEXT --body FILE [--date YYYY-MM-DD]
  wiki_report.py export --wiki DIR --dest WIKI_CLONE --base-url https://github.com/OWNER/REPO/wiki/

A report gets its own page, a row in its topic's Reports table, and the topic
is listed on Home. Pages follow Template-Report.md and Template-Topic.md and
link to each other as Page-Name.md, which works when browsing the repo. Export
mirrors the folder into a wiki clone and rewrites those links to full wiki URLs.
"""
import argparse
import datetime
import re
import shutil
import sys
from pathlib import Path

LINK = re.compile(r"\[([^\]]+)\]\((https?://[^)\s]+)\)|(https?://[^\s)>\]]+)")
PAGE_LINK = re.compile(r"\]\(([A-Za-z0-9][^():/\s]*)\.md(#[^)\s]*)?\)")
FENCE = re.compile(r"^\s*(```|~~~)")
HEADING = re.compile(r"^(#{1,6})(\s)")
REPORTS_HEADER = "| Date | Report | Tool | Model | Status |"


def page_name(title):
    # Wiki page names come from file names: hyphens show as spaces, and some characters aren't allowed.
    name = re.sub(r'[\\/:*?"<>|#]', "", title).strip()
    return re.sub(r"\s+", "-", name)


def cell(text):
    return text.replace("|", "\\|").replace("\n", " ")


def check_model(model):
    if model != "None" and (not model or re.search(r"\s", model)):
        sys.exit(f"--model must be an exact model ID such as claude-opus-5-5, or None; got {model!r}")


def headings(lines):
    fenced = False
    for i, line in enumerate(lines):
        if FENCE.match(line):
            fenced = not fenced
        elif not fenced and HEADING.match(line):
            yield i, len(HEADING.match(line).group(1))


def demote(body, top=3):
    # The report sits under "## Report", so its highest heading becomes ### whatever level it started at.
    lines = body.splitlines()
    found = list(headings(lines))
    if found:
        shift = top - min(level for _, level in found)
        for i, level in found:
            lines[i] = "#" * max(1, min(6, level + shift)) + lines[i][level:]
    return "\n".join(lines).strip()


def sources(body):
    seen, rows = set(), []
    fenced = False
    for line in body.splitlines():
        if FENCE.match(line):
            fenced = not fenced
            continue
        if fenced:
            continue
        for m in LINK.finditer(line):
            title, url = (m.group(1), m.group(2)) if m.group(2) else (None, m.group(3).rstrip(".,;:"))
            if url in seen:
                continue
            seen.add(url)
            rows.append(f"| [{cell(title or url)}]({url}) | No | |")
    if not rows:
        return "*No links found in the report.*"
    return "| Source | Checked | Notes |\n|---|---|---|\n" + "\n".join(rows)


def topic_page(intro, questions):
    qs = "\n".join(f"- {q}" for q in questions) or "*None listed yet.*"
    return (
        f"{intro.strip()}\n\n"
        "## Key points\n\n*None yet. Add findings from the reports below.*\n\n"
        f"## Open questions\n\n{qs}\n\n"
        f"## Reports\n\nNewest first.\n\n{REPORTS_HEADER}\n|---|---|---|---|---|\n"
    )


def ensure_topic(wiki, name, intro=None, questions=()):
    path = wiki / f"{page_name(name)}.md"
    if not path.exists():
        path.write_text(topic_page(intro or f"*No summary of {name} yet.*", questions))
        add_to_home(wiki, name)
    return path


def add_to_home(wiki, name):
    home = wiki / "Home.md"
    text = home.read_text()
    m = re.search(r"(## Topics\n\n)(.*?)(\n## |\Z)", text, re.S)
    if not m:
        sys.exit("Home.md has no '## Topics' section")
    items = [l for l in m.group(2).splitlines() if l.startswith("- ")]
    entry = f"- [{name}]({page_name(name)}.md)"
    if entry not in items:
        items.append(entry)
    items.sort(key=str.lower)
    home.write_text(text[: m.start(2)] + "\n".join(items) + "\n" + m.group(3) + text[m.end(3):])


def add_report_row(topic_path, row):
    lines = topic_path.read_text().splitlines()
    try:
        i = lines.index(REPORTS_HEADER)
    except ValueError:
        sys.exit(f"{topic_path.name} has no Reports table")
    lines.insert(i + 2, row)
    topic_path.write_text("\n".join(lines) + "\n")


def report(args):
    check_model(args.model)
    if not args.tool.strip():
        sys.exit("--tool is required; use None for research done by hand")
    wiki = Path(args.wiki)
    date = datetime.date.fromisoformat(args.date) if args.date else datetime.date.today()
    body = Path(args.body).read_text()

    base = page_name(f"{args.topic} Report {date:%b %Y}")
    name, n = base, 2
    while (wiki / f"{name}.md").exists():
        name, n = f"{base}-{n}", n + 1
    title = name.replace("-", " ")

    prompt = "\n".join(f"> {l}" if l else ">" for l in args.prompt.strip().splitlines())
    page = (
        "| Field | Value |\n|---|---|\n"
        f"| **Topic** | [{cell(args.topic)}]({page_name(args.topic)}.md) |\n"
        f"| **Date** | {date.isoformat()} |\n"
        f"| **Tool** | {cell(args.tool)} |\n"
        f"| **Model** | `{cell(args.model)}` |\n"
        "| **Status** | Unreviewed |\n"
        "| **Reviewed by** | None yet |\n\n"
        f"## Prompt\n\n{prompt}\n\n"
        f"## Summary\n\n{args.summary.strip()}\n\n"
        f"## Report\n\n{demote(body)}\n\n"
        f"## Sources\n\n{sources(body)}\n\n"
        "## Review notes\n\nNone yet.\n"
    )
    (wiki / f"{name}.md").write_text(page)

    topic = ensure_topic(wiki, args.topic)
    add_report_row(topic, f"| {date.isoformat()} | [{title}]({name}.md) | {cell(args.tool)} | `{cell(args.model)}` | Unreviewed |")
    print(f"wrote {name}.md, updated {topic.name}")


def topic(args):
    path = Path(args.wiki) / f"{page_name(args.name)}.md"
    if path.exists():
        sys.exit(f"{path.name} already exists")
    ensure_topic(Path(args.wiki), args.name, args.intro, args.question)
    print(f"wrote {path.name}")


def wiki_links(text, base_url):
    # GitHub renders a short wiki link as "wiki/Page", which breaks on every page but the wiki's front page.
    out, fenced = [], False
    for line in text.splitlines(keepends=True):
        if FENCE.match(line):
            fenced = not fenced
        elif not fenced:
            line = PAGE_LINK.sub(lambda m: f"]({base_url}{m.group(1)}{m.group(2) or ''})", line)
        out.append(line)
    return "".join(out)


def export(args):
    src, dest = Path(args.wiki), Path(args.dest)
    base_url = args.base_url.rstrip("/") + "/"
    if not (src / "Home.md").exists():
        sys.exit(f"{src} has no Home.md")
    wanted = {p.relative_to(src) for p in src.rglob("*") if p.is_file()}
    for p in sorted(dest.rglob("*"), reverse=True):
        rel = p.relative_to(dest)
        if rel.parts[0] == ".git":
            continue
        if p.is_file() and rel not in wanted:
            p.unlink()
        elif p.is_dir() and not any(p.iterdir()):
            p.rmdir()
    for rel in sorted(wanted):
        target = dest / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        if rel.suffix == ".md":
            target.write_text(wiki_links((src / rel).read_text(), base_url))
        else:
            shutil.copyfile(src / rel, target)
    print(f"exported {len(wanted)} files to {dest}")


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    t = sub.add_parser("topic")
    t.add_argument("--wiki", required=True)
    t.add_argument("--name", required=True)
    t.add_argument("--intro", required=True)
    t.add_argument("--question", action="append", default=[])
    t.set_defaults(func=topic)
    r = sub.add_parser("report")
    for flag in ("--wiki", "--topic", "--tool", "--model", "--prompt", "--summary", "--body"):
        r.add_argument(flag, required=True)
    r.add_argument("--date")
    r.set_defaults(func=report)
    e = sub.add_parser("export")
    for flag in ("--wiki", "--dest", "--base-url"):
        e.add_argument(flag, required=True)
    e.set_defaults(func=export)
    args = p.parse_args(argv)
    args.func(args)


if __name__ == "__main__":
    main()
