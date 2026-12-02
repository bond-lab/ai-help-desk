"""Render the skills as readable HTML pages and rebuild their zips.

For each folder in skills/ this writes skills/<name>.html (SKILL.md, then
every other Markdown file, with links to the remaining files) and
skills/<name>.zip (the folder at the zip root, ready to upload).  It also
renders skills/README.md as skills/index.html.

    uv run --with markdown python build.py
"""

from __future__ import annotations

import html
import re
import zipfile
from pathlib import Path

import markdown

ROOT = Path(__file__).parent
SKILLS = ROOT / "skills"
EXTENSIONS = ["tables", "fenced_code", "sane_lists", "toc"]

PAGE = """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title} &mdash; AI Help Desk</title>
  <link rel="icon" type="image/x-icon" href="https://bond-lab.github.io/static/favicon.ico">
  <link rel="icon" type="image/png" href="https://bond-lab.github.io/static/favicon.png">
  <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css"
    rel="stylesheet"
    integrity="sha384-QWTKZyjpPEjISv5WaRU9OFeRpok6YctnYmDr5pNlyT2bRjXh0JMhjY6hW+ALEwIH"
    crossorigin="anonymous">
  <style>
    body {{ padding-top: 3.5rem; }}
    main {{ max-width: 50rem; }}
    h1 {{ font-size: 1.8rem; }} h2 {{ margin-top: 2rem; font-size: 1.4rem; }}
    h3 {{ font-size: 1.15rem; margin-top: 1.5rem; }}
    table {{ font-size: 0.9rem; }}
    pre {{ background: #f6f8fa; padding: 0.8rem; border-radius: 4px; }}
    blockquote {{ border-left: 4px solid #ccc; padding-left: 1rem; color: #444; }}
    .front {{ background: #f6f8fa; padding: 0.8rem 1rem; border-radius: 4px; }}
    section.file {{ border-top: 2px solid #dee2e6; margin-top: 3rem; padding-top: 1rem; }}
  </style>
</head>
<body>
<nav class="navbar fixed-top navbar-dark bg-dark py-1">
  <div class="container">
    <a href="https://bond-lab.github.io/" class="navbar-brand">CL Lab (凡土研)</a>
    <a href="../" class="navbar-text text-light">AI Help Desk</a>
  </div>
</nav>
<main class="container my-4">
{body}
<hr>
<p class="small text-muted">Licence: {licence}.
  <a href="index.html">All skills</a> &middot; <a href="../">AI Help Desk</a></p>
</main>
</body>
</html>
"""


LIST_ITEM = re.compile(r"\s*([-*+]|\d+\.)\s")


def loosen_lists(text: str) -> str:
    """Add the blank line Python-Markdown needs before a list.

    GitHub renders a list straight after a paragraph line; Python-Markdown
    runs it into the paragraph unless a blank line comes first.
    """
    out: list[str] = []
    fenced = False
    for line in text.splitlines():
        if line.lstrip().startswith("```"):
            fenced = not fenced
        prev = out[-1] if out else ""
        if (
            not fenced
            and LIST_ITEM.match(line)
            and prev.strip()
            and not LIST_ITEM.match(prev)
            and not prev.startswith((" ", "\t"))
        ):
            out.append("")
        out.append(line)
    return "\n".join(out)


def render_md(text: str) -> str:
    """Markdown to HTML, with tables inside pipes and fenced code."""
    md = markdown.Markdown(extensions=EXTENSIONS)
    out = md.convert(loosen_lists(text))
    return out.replace("<table>", '<table class="table table-sm">')


def split_front(text: str) -> tuple[dict[str, str], str]:
    """YAML-ish front matter (name, description) and the rest."""
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        return {}, text
    front = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            front[k.strip()] = v.strip()
    return front, text[m.end() :]


def licence_of(folder: Path) -> str:
    """MIT where the folder carries an MIT LICENSE; CC BY 4.0 otherwise."""
    lic = folder / "LICENSE"
    if lic.exists() and "MIT License" in lic.read_text():
        return 'MIT (see <a href="{0}/LICENSE">LICENSE</a>)'.format(folder.name)
    return "CC BY 4.0"


def skill_page(folder: Path) -> str:
    """One HTML page for a skill folder."""
    front, body = split_front((folder / "SKILL.md").read_text())
    name = front.get("name", folder.name)
    files = sorted(
        p for p in folder.rglob("*") if p.is_file() and not hidden(p.relative_to(folder))
    )
    links = " &middot; ".join(
        f'<a href="{folder.name}/{p.relative_to(folder)}"><code>'
        f"{html.escape(str(p.relative_to(folder)))}</code></a>"
        for p in files
    )
    parts = [
        f"<h1>{html.escape(name)}</h1>",
        f'<p class="front">{html.escape(front.get("description", ""))}</p>',
        f'<p><a class="btn btn-primary btn-sm" href="{folder.name}.zip">Download '
        f"{folder.name}.zip</a> &nbsp; Files: {links}</p>",
        render_md(body),
    ]
    for p in files:
        if p.suffix == ".md" and p.name != "SKILL.md":
            rel = p.relative_to(folder)
            parts.append(f'<section class="file"><p class="text-muted">File <code>{rel}</code></p>')
            parts.append(render_md(p.read_text()) + "</section>")
    return PAGE.format(title=html.escape(name), body="\n".join(parts), licence=licence_of(folder))


def hidden(rel: Path) -> bool:
    """True for caches and dot files, which are not published."""
    return any(part.startswith(".") or part == "__pycache__" for part in rel.parts)


def build_zip(folder: Path) -> None:
    """Zip a skill folder with the folder itself at the zip root."""
    out = SKILLS / f"{folder.name}.zip"
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for p in sorted(folder.rglob("*")):
            if p.is_file() and not hidden(p.relative_to(SKILLS)):
                z.write(p, p.relative_to(SKILLS))


def main() -> None:
    """Build every skill page and zip, then the index."""
    folders = sorted(p for p in SKILLS.iterdir() if (p / "SKILL.md").exists())
    for folder in folders:
        (SKILLS / f"{folder.name}.html").write_text(skill_page(folder))
        build_zip(folder)
        print(f"built {folder.name}.html and {folder.name}.zip")
    readme = (SKILLS / "README.md").read_text()
    readme = re.sub(
        r"`([\w-]+)`",
        lambda m: (
            f"[`{m.group(1)}`]({m.group(1)}.html)"
            if (SKILLS / m.group(1) / "SKILL.md").exists()
            else m.group(0)
        ),
        readme,
    )
    (SKILLS / "index.html").write_text(
        PAGE.format(
            title="Skills", body=render_md(readme), licence="CC BY 4.0, except the-editor (MIT)"
        )
    )
    print("built index.html")


if __name__ == "__main__":
    main()
