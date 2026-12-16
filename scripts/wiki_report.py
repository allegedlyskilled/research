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
import subprocess
import sys
from pathlib import Path

# URLs may hold one level of balanced brackets, as Wikipedia's do: /wiki/Foo_(bar).
LINK = re.compile(r"\[([^\]]+)\]\((https?://(?:[^()\s]|\([^()\s]*\))+)\)|(https?://(?:[^\s()<>\]]|\([^\s()]*\))+)")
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


def valid_model(model):
    return model == "None" or bool(model) and not re.search(r"\s", model)


def check_model(model):
    if not valid_model(model):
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


INFOBOX_ROWS = ("Topic", "Date", "Tool", "Model", "Status", "Reviewed by")
REPORT_SECTIONS = ("Prompt", "Summary", "Report", "Sources", "Review notes")
FULL_WIKI_LINK = re.compile(r"\]\(https://github\.com/[^/)]+/[^/)]+/wiki/")
# Autolinks such as <https://x.org>, <mailto:a@b.org> and <a@b.org> render as links, so they aren't placeholders.
PLACEHOLDER = re.compile(r"<(?![A-Za-z][A-Za-z0-9+.-]{1,31}:[^\s<>]*>|[^\s<>@]+@[^\s<>@]+>)[A-Za-z][^<>\n]*>")


def prose_lines(text):
    """Lines outside code fences, with inline code spans removed."""
    fenced = False
    for line in text.splitlines():
        if FENCE.match(line):
            fenced = not fenced
        elif not fenced:
            yield re.sub(r"`[^`]*`", "", line)


def infobox(text):
    rows = {}
    for line in text.splitlines():
        m = re.match(r"^\| \*\*(.+?)\*\* \| (.*) \|$", line)
        if m:
            rows[m.group(1)] = m.group(2).strip()
        elif rows and not line.startswith("|"):
            break
    return rows


def table_rows(text, header):
    lines = text.splitlines()
    if header not in lines:
        return []
    out = []
    for line in lines[lines.index(header) + 2:]:
        if not line.startswith("|"):
            break
        out.append([c.strip() for c in re.split(r"(?<!\\)\|", line)[1:-1]])
    return out


def check_wiki(wiki):
    """Problems that would break the wiki or its rules, as 'Page.md: message' strings."""
    wiki, problems = Path(wiki), []
    pages = {p.name: p.read_text() for p in sorted(wiki.glob("*.md"))}
    home = pages.get("Home.md", "")
    if "## Topics" not in home:
        problems.append("Home.md: missing the '## Topics' section")

    for name, text in pages.items():
        if text.startswith("---\n"):
            problems.append(f"{name}: starts with YAML frontmatter, which the wiki shows as text")
        if name.startswith("Template-"):
            continue
        for line in prose_lines(text):
            if FULL_WIKI_LINK.search(line):
                problems.append(f"{name}: links to a wiki page by full URL; link it as Page-Name.md")
            for m in PLACEHOLDER.finditer(line):
                problems.append(f"{name}: {m.group(0)} is read as an HTML tag and disappears; wrap it in backticks")
            for m in PAGE_LINK.finditer(line):
                if f"{m.group(1)}.md" not in pages:
                    problems.append(f"{name}: links to {m.group(1)}.md, which doesn't exist")

        if text.startswith("| Field | Value |"):
            problems += check_report(name, text, pages)
        elif REPORTS_HEADER in text and name != "Home.md" and f"({name})" not in home:
            problems.append(f"{name}: topic is not listed under Topics on Home.md")
    return list(dict.fromkeys(problems))


def check_report(name, text, pages):
    problems, box = [], infobox(text)
    for row in INFOBOX_ROWS:
        if not box.get(row):
            problems.append(f"{name}: infobox has no {row} row")
    for section in REPORT_SECTIONS:
        if f"\n## {section}\n" not in text:
            problems.append(f"{name}: missing the '## {section}' section")
    model = box.get("Model", "").strip("`")
    if "Model" in box and not valid_model(model):
        problems.append(f"{name}: Model {model!r} is not an exact model ID")
    status = box.get("Status")
    if status and status not in ("Unreviewed", "Verified"):
        problems.append(f"{name}: Status must be Unreviewed or Verified, not {status!r}")
    if status == "Verified" and box.get("Reviewed by") in (None, "", "None yet"):
        problems.append(f"{name}: Verified needs a reviewer in Reviewed by")
    for row in table_rows(text, "| Source | Checked | Notes |"):
        if len(row) == 3 and row[1] == "No" and not row[2]:
            problems.append(f"{name}: source {row[0]} is marked No with no note; open it and say what's wrong")

    topic = re.search(r"\]\(([^)]+\.md)\)", box.get("Topic", ""))
    if topic and topic.group(1) in pages:
        rows = [r for r in table_rows(pages[topic.group(1)], REPORTS_HEADER) if f"({name})" in r[1]]
        if not rows:
            problems.append(f"{name}: not listed in the Reports table on {topic.group(1)}")
        elif status and rows[0][-1] != status:
            problems.append(f"{name}: Status is {status} but {topic.group(1)} lists it as {rows[0][-1]}")
    return problems


def check(args):
    problems = check_wiki(args.wiki)
    for p in problems:
        print(p)
    if problems:
        sys.exit(1)
    print("wiki ok")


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
    # Export deletes every file in dest that isn't a wiki page, so only run it on a wiki clone.
    origin = subprocess.run(["git", "-C", str(dest), "remote", "get-url", "origin"], capture_output=True, text=True)
    if not (dest / ".git").exists() or not origin.stdout.strip().endswith(".wiki.git"):
        sys.exit(f"{dest} is not a clone of a GitHub wiki (its origin should end in .wiki.git)")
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
    c = sub.add_parser("check")
    c.add_argument("--wiki", required=True)
    c.set_defaults(func=check)
    args = p.parse_args(argv)
    args.func(args)


if __name__ == "__main__":
    main()
