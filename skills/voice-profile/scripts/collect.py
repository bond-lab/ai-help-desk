#!/usr/bin/env python3
"""Collect one genre of a writer's own documents into a clean JSONL corpus.

Reads .tex (papers, letters, Beamer), .md, .txt, .docx, .odt, .pptx and
.pdf; keeps documents dated before a cutoff (default 2023-01-01, before
ChatGPT); drops near-duplicates; writes one JSON object per document.

Prose documents become a list of paragraphs (lists, tables, figures,
maths, code, citations and footnotes removed).  Slide decks become a
list of frames, each with a title and (level, text) bullets.

Standard library only, so it also runs in the Claude app's sandbox.

    python3 collect.py --genre paper --out work/ ~/papers/ACL ~/papers/LREC
    python3 collect.py --genre slides --kind slides --out work/ talks/
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

EXTS = {".tex", ".md", ".txt", ".docx", ".odt", ".pptx", ".pdf"}

# Environments whose content is not the writer's running prose.
DROP_ENVS = (
    "figure",
    "figure*",
    "table",
    "table*",
    "tabular",
    "tabular*",
    "tabularx",
    "longtable",
    "equation",
    "equation*",
    "align",
    "align*",
    "gather",
    "gather*",
    "multline",
    "eqnarray",
    "math",
    "displaymath",
    "verbatim",
    "Verbatim",
    "lstlisting",
    "minted",
    "alltt",
    "exe",
    "xlist",
    "examples",
    "covexample",
    "avm",
    "tikzpicture",
    "forest",
    "tree",
    "algorithm",
    "algorithmic",
    "thebibliography",
    "itemize",
    "enumerate",
    "description",
    "quote",
    "quotation",
    "comment",
    "landscape",
    "lstlisting",
    "center",
    "flushleft",
    "flushright",
    "small",
    "footnotesize",
    "minipage",
)
# Commands whose argument is kept as text (formatting).
KEEP_ARG = (
    "emph",
    "textit",
    "textbf",
    "textsc",
    "texttt",
    "textsf",
    "textrm",
    "underline",
    "uline",
    "ul",
    "txx",
    "alert",
    "mbox",
    "hbox",
    "text",
    "textup",
    "textnormal",
    "textsl",
    "lex",
    "word",
    "eng",
    "jpn",
    "ja",
    "url",
    "furl",
    "href",
    "structure",
    "highlight",
)
# Commands dropped together with their argument(s).
DROP_ARG = (
    "cite",
    "citep",
    "citet",
    "citealp",
    "citealt",
    "citeauthor",
    "citeyear",
    "citeyearpar",
    "nocite",
    "parencite",
    "textcite",
    "autocite",
    "footcite",
    "label",
    "ref",
    "eqref",
    "pageref",
    "autoref",
    "cref",
    "Cref",
    "vref",
    "footnote",
    "footnotetext",
    "thanks",
    "includegraphics",
    "input",
    "include",
    "bibliography",
    "bibliographystyle",
    "vspace",
    "hspace",
    "pause",
    "author",
    "title",
    "date",
    "institute",
    "affil",
    "address",
    "email",
    "keywords",
    "newcommand",
    "renewcommand",
    "providecommand",
    "def",
    "usepackage",
    "documentclass",
    "setlength",
    "setcounter",
    "addtolength",
    "color",
    "textcolor",
    "pgfdeclareimage",
    "logo",
)
SECTION_CMDS = (
    "part",
    "chapter",
    "section",
    "subsection",
    "subsubsection",
    "paragraph",
    "subparagraph",
)


# --------------------------------------------------------------------------
# Dates


YEAR_RE = re.compile(r"(?<!\d)(19[89]\d|20[0-4]\d)(?!\d)")


def guess_date(path: Path, raw: str) -> tuple[dt.date, str]:
    """Best guess at when a document was written, and where it came from.

    Order: a year in the path, a year in \\date{} or the first lines, the
    file's modification time.  Years give 1 July of that year.
    """
    years = YEAR_RE.findall(str(path))
    if years:
        return dt.date(int(years[-1]), 7, 1), "path"
    m = re.search(r"\\date\{([^}]*)\}", raw)
    if m and YEAR_RE.search(m.group(1)):
        return dt.date(int(YEAR_RE.search(m.group(1)).group(1)), 7, 1), "\\date"
    head = raw[:3000]
    if YEAR_RE.search(head):
        return dt.date(int(YEAR_RE.search(head).group(1)), 7, 1), "text"
    ts = dt.date.fromtimestamp(path.stat().st_mtime)
    return ts, "mtime"


# --------------------------------------------------------------------------
# LaTeX helpers


def strip_comments(tex: str) -> str:
    """Remove % comments (not \\%)."""
    return re.sub(r"(?<!\\)%.*", "", tex)


def match_brace(s: str, i: int) -> int:
    """Index just after the brace group that starts at s[i] == '{'."""
    depth = 0
    for j in range(i, len(s)):
        c = s[j]
        if c == "\\":
            continue
        if c == "{" and (j == 0 or s[j - 1] != "\\"):
            depth += 1
        elif c == "}" and (j == 0 or s[j - 1] != "\\"):
            depth -= 1
            if depth == 0:
                return j + 1
    return len(s)


def drop_envs(tex: str, envs: tuple[str, ...]) -> str:
    """Delete whole environments (handles nesting of the same name)."""
    for env in envs:
        e = re.escape(env)
        pat = re.compile(
            r"\\begin\{" + e + r"\}(?:(?!\\begin\{" + e + r"\}).)*?\\end\{" + e + r"\}", re.S
        )
        prev = None
        while prev != tex:
            prev = tex
            tex = pat.sub("\n\n", tex)
    return tex


def drop_cmd_with_args(tex: str, names: tuple[str, ...]) -> str:
    """Delete \\name[opt]{arg} (all brace groups that follow)."""
    pat = re.compile(r"\\(" + "|".join(map(re.escape, names)) + r")\*?(?![A-Za-z])")
    out, pos = [], 0
    for m in pat.finditer(tex):
        if m.start() < pos:
            continue
        out.append(tex[pos : m.start()])
        j = m.end()
        while True:
            k = j
            while k < len(tex) and tex[k] in " \t":
                k += 1
            if k < len(tex) and tex[k] == "[":
                close = tex.find("]", k)
                j = close + 1 if close != -1 else k + 1
            elif k < len(tex) and tex[k] == "{":
                j = match_brace(tex, k)
            else:
                break
        pos = j
    out.append(tex[pos:])
    return "".join(out)


def keep_cmd_args(tex: str, names: tuple[str, ...]) -> str:
    """Replace \\name{x} by x (repeatedly, for nesting)."""
    pat = re.compile(
        r"\\(?:"
        + "|".join(map(re.escape, names))
        + r")\*?(?:\[[^\]]*\])?\{((?:[^{}]|\{[^{}]*\})*)\}"
    )
    prev = None
    while prev != tex:
        prev = tex
        tex = pat.sub(r"\1", tex)
    return tex


ACCENTS = {
    r"\'e": "é",
    r"\'a": "á",
    r"\"o": "ö",
    r"\"u": "ü",
    r"\`e": "è",
    r"\'i": "í",
    r"\'o": "ó",
    r"\v{c}": "č",
    r"\v{s}": "š",
}


def tex_to_text(tex: str) -> str:
    """Turn a LaTeX fragment into plain prose (structure already removed)."""
    tex = drop_envs(tex, DROP_ENVS)
    tex = re.sub(r"\$\$.*?\$\$|\\\[.*?\\\]", " ", tex, flags=re.S)
    tex = re.sub(r"(?<!\\)\$[^$]*\$", " X ", tex)
    tex = drop_cmd_with_args(tex, DROP_ARG)
    tex = keep_cmd_args(tex, KEEP_ARG)
    for k, v in ACCENTS.items():
        tex = tex.replace(k, v)
    tex = tex.replace("---", "—").replace("--", "–")
    tex = tex.replace("``", "\u201c").replace("''", "\u201d")
    tex = re.sub(r"\\(ldots|dots)\b\s*", "…", tex)
    tex = tex.replace("~", " ").replace("\\&", "&").replace("\\%", "%")
    tex = re.sub(r"\\[,;:!/ ]", " ", tex)
    tex = re.sub(r"\\\\(\[[^\]]*\])?", " ", tex)
    tex = re.sub(r"\\begin\{[^}]*\}|\\end\{[^}]*\}", " ", tex)
    tex = re.sub(r"\\[A-Za-z@]+\*?(\[[^\]]*\])?", " ", tex)
    tex = tex.replace("{", "").replace("}", "")
    return tex


def paragraphs_from_text(text: str) -> list[str]:
    """Split on blank lines; normalise spaces; drop empty bits."""
    paras = []
    for p in re.split(r"\n\s*\n", text):
        p = re.sub(r"\s+", " ", p).strip()
        if len(re.findall(r"[A-Za-z]{2,}", p)) >= 3:
            paras.append(p)
    return paras


def tex_body(raw: str) -> str:
    """Body between \\begin{document} and the bibliography/end."""
    tex = strip_comments(raw)
    m = re.search(r"\\begin\{document\}", tex)
    if m:
        tex = tex[m.end() :]
    cut = re.search(
        r"\\bibliography\{|\\begin\{thebibliography\}|\\printbibliography"
        r"|\\end\{document\}|\\(?:section|chapter)\*?\{(?:Acknowledge?ments?|"
        r"References|Bibliography)\}",
        tex,
    )
    if cut:
        tex = tex[: cut.start()]
    return tex


def headings(tex: str) -> dict[str, list[str]]:
    """Sectioning commands and their titles."""
    out: dict[str, list[str]] = {}
    for m in re.finditer(r"\\(" + "|".join(SECTION_CMDS) + r")\*?(?:\[[^\]]*\])?\{", tex):
        end = match_brace(tex, m.end() - 1)
        title = re.sub(r"\s+", " ", tex_to_text(tex[m.end() : end - 1])).strip()
        out.setdefault(m.group(1), []).append(title)
    return out


def tex_prose(raw: str) -> dict:
    """A prose .tex document: paragraphs, headings, abstract, title."""
    title = ""
    m = re.search(r"\\title(?:\[[^\]]*\])?\{", raw)
    if m:
        end = match_brace(raw, m.end() - 1)
        title = re.sub(r"\s+", " ", tex_to_text(raw[m.end() : end - 1])).strip()
    body = tex_body(raw)
    heads = headings(body)
    footnotes = len(re.findall(r"\\footnote\b", body))
    # A section heading ends a paragraph.
    body = re.sub(r"\\(" + "|".join(SECTION_CMDS) + r")\*?(?:\[[^\]]*\])?\{", "\n\n\\\\SEC{", body)
    body = drop_cmd_with_args(body, ("SEC",))
    # letter class: keep the body between \opening and \closing
    opening = closing = ""
    mo = re.search(r"\\opening\{([^}]*)\}", body)
    mc = re.search(r"\\closing\{([^}]*)\}", body)
    if mo:
        opening = tex_to_text(mo.group(1)).strip()
        body = body[mo.end() :]
    if mc:
        closing = tex_to_text(mc.group(1)).strip()
        body = body[: body.find("\\closing")] if "\\closing" in body else body
    text = tex_to_text(body)
    return {
        "title": title,
        "paragraphs": paragraphs_from_text(text),
        "headings": heads,
        "footnotes": footnotes,
        "salutation": opening,
        "closing": closing,
    }


# --------------------------------------------------------------------------
# Beamer


def beamer_frames(raw: str) -> list[dict]:
    """Frames of a Beamer deck: title, bullets (level, text), other prose."""
    tex = strip_comments(raw)
    frames = []
    for m in re.finditer(r"\\begin\{frame\}(.*?)\\end\{frame\}", tex, re.S):
        body = m.group(1)
        title = ""
        hm = re.match(r"\s*(?:<[^>]*>)?\s*(?:\[[^\]]*\])?\s*\{", body)
        if hm:
            end = match_brace(body, hm.end() - 1)
            title = body[hm.end() : end - 1]
            body = body[end:]
        tm = re.search(r"\\frametitle(?:<[^>]*>)?\{", body)
        if tm:
            end = match_brace(body, tm.end() - 1)
            title = body[tm.end() : end - 1]
            body = body[: tm.start()] + body[end:]
        raw_body = body
        title = re.sub(r"\s+", " ", tex_to_text(title)).strip()
        emphasis = len(re.findall(r"\\(textbf|txx|alert|emph|ul|uline|underline)\b", raw_body))
        overlays = len(re.findall(r"\\pause\b|<\d[-,\d]*>", raw_body))
        # Remove non-prose environments but keep lists.
        envs = tuple(
            e
            for e in DROP_ENVS
            if e
            not in (
                "itemize",
                "enumerate",
                "description",
                "center",
                "small",
                "footnotesize",
                "minipage",
            )
        )
        body = drop_envs(body, envs)
        bullets, prose = [], []
        depth = 0
        for tok in re.split(
            r"(\\begin\{(?:itemize|enumerate|description)\}|"
            r"\\end\{(?:itemize|enumerate|description)\}|\\item\b(?:\[[^\]]*\])?)",
            body,
        ):
            if tok.startswith("\\begin{"):
                depth += 1
                continue
            if tok.startswith("\\end{"):
                depth = max(0, depth - 1)
                continue
            if tok.startswith("\\item"):
                bullets.append([depth, ""])
                continue
            text = re.sub(r"\s+", " ", tex_to_text(tok)).strip()
            if not text:
                continue
            if bullets and depth > 0 and bullets[-1][1] == "":
                bullets[-1][1] = text
            elif bullets and depth > 0:
                bullets[-1][1] += " " + text
            else:
                prose.append(text)
        bullets = [(lvl, t) for lvl, t in bullets if t]
        frames.append(
            {
                "title": title,
                "bullets": bullets,
                "prose": prose,
                "emphasis": emphasis,
                "overlays": overlays,
                "columns": "\\begin{columns}" in raw_body,
                "blocks": len(
                    re.findall(r"\\begin\{(?:block|alertblock|exampleblock)\}", raw_body)
                ),
            }
        )
    return frames


# --------------------------------------------------------------------------
# Office formats and PDF

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
P = "{http://schemas.openxmlformats.org/presentationml/2006/main}"
TXT = "{urn:oasis:names:tc:opendocument:xmlns:text:1.0}"


def docx_prose(path: Path) -> dict:
    """Paragraphs of a .docx; headings and list items kept apart."""
    with zipfile.ZipFile(path) as z:
        root = ET.fromstring(z.read("word/document.xml"))
    paras, heads = [], {}
    for p in root.iter(W + "p"):
        style = p.find(f"{W}pPr/{W}pStyle")
        sval = style.get(W + "val", "") if style is not None else ""
        is_list = p.find(f"{W}pPr/{W}numPr") is not None or "List" in sval
        text = "".join(t.text or "" for t in p.iter(W + "t")).strip()
        if not text:
            continue
        if sval.lower().startswith(("heading", "title")):
            heads.setdefault(sval, []).append(text)
        elif not is_list and len(re.findall(r"[A-Za-z]{2,}", text)) >= 3:
            paras.append(re.sub(r"\s+", " ", text))
    return {"title": "", "paragraphs": paras, "headings": heads, "footnotes": 0}


def odt_prose(path: Path) -> dict:
    """Paragraphs of an .odt."""
    with zipfile.ZipFile(path) as z:
        root = ET.fromstring(z.read("content.xml"))
    paras, heads = [], {}
    for el in root.iter():
        if el.tag == TXT + "h":
            heads.setdefault("heading", []).append("".join(el.itertext()).strip())
        elif el.tag == TXT + "p":
            text = re.sub(r"\s+", " ", "".join(el.itertext())).strip()
            if len(re.findall(r"[A-Za-z]{2,}", text)) >= 3:
                paras.append(text)
    return {"title": "", "paragraphs": paras, "headings": heads, "footnotes": 0}


def pptx_frames(path: Path) -> list[dict]:
    """Slides of a .pptx: title placeholder plus bullet paragraphs by level."""
    frames = []
    with zipfile.ZipFile(path) as z:
        names = sorted(
            (n for n in z.namelist() if re.fullmatch(r"ppt/slides/slide\d+\.xml", n)),
            key=lambda n: int(re.search(r"(\d+)", n).group(1)),
        )
        for n in names:
            root = ET.fromstring(z.read(n))
            title, bullets = "", []
            for sp in root.iter(P + "sp"):
                ph = sp.find(f".//{P}nvPr/{P}ph")
                ptype = ph.get("type", "") if ph is not None else ""
                for para in sp.iter(A + "p"):
                    text = "".join(t.text or "" for t in para.iter(A + "t")).strip()
                    if not text:
                        continue
                    if ptype in ("title", "ctrTitle"):
                        title = (title + " " + text).strip()
                    else:
                        ppr = para.find(A + "pPr")
                        lvl = int(ppr.get("lvl", "0")) + 1 if ppr is not None else 1
                        bullets.append((lvl, text))
            frames.append(
                {
                    "title": title,
                    "bullets": bullets,
                    "prose": [],
                    "emphasis": 0,
                    "overlays": 0,
                    "columns": False,
                    "blocks": 0,
                }
            )
    return frames


def pdf_text(path: Path) -> str:
    """Text of a PDF via pdftotext or pypdf; empty string if neither works."""
    if shutil.which("pdftotext"):
        r = subprocess.run(["pdftotext", "-layout", str(path), "-"], capture_output=True, text=True)
        if r.returncode == 0:
            return r.stdout
    try:
        import pypdf  # type: ignore

        return "\n\n".join(page.extract_text() or "" for page in pypdf.PdfReader(str(path)).pages)
    except Exception:  # noqa: BLE001 - any failure means no text
        return ""


def pdf_prose(path: Path) -> dict:
    """Rough paragraphs from a PDF (dehyphenated; references cut)."""
    text = pdf_text(path)
    text = re.split(r"\n\s*(References|Bibliography|REFERENCES)\s*\n", text)[0]
    text = re.sub(r"-\n(\w)", r"\1", text)
    paras = []
    for block in re.split(r"\n\s*\n", text):
        lines = [ln.strip() for ln in block.splitlines() if ln.strip()]
        # drop blocks that look like tables, headers or captions
        if not lines or sum(len(ln) < 25 for ln in lines) > len(lines) / 2:
            continue
        p = " ".join(lines)
        if len(re.findall(r"[A-Za-z]{2,}", p)) >= 8:
            paras.append(re.sub(r"\s+", " ", p))
    return {"title": "", "paragraphs": paras, "headings": {}, "footnotes": 0}


def md_prose(raw: str) -> dict:
    """Markdown or plain text: headings counted, lists and code dropped."""
    raw = re.sub(r"```.*?```", "\n\n", raw, flags=re.S)
    heads: dict[str, list[str]] = {}
    keep = []
    for line in raw.splitlines():
        hm = re.match(r"(#{1,6})\s+(.*)", line)
        if hm:
            heads.setdefault(f"h{len(hm.group(1))}", []).append(hm.group(2).strip())
            keep.append("")
        elif re.match(r"\s*([-*+]|\d+[.)])\s+", line) or line.lstrip().startswith(("|", ">")):
            keep.append("")
        else:
            keep.append(line)
    text = "\n".join(keep)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"[*_`]", "", text)
    return {
        "title": "",
        "paragraphs": paragraphs_from_text(text),
        "headings": heads,
        "footnotes": 0,
    }


# --------------------------------------------------------------------------
# Deduplication


def shingles(text: str, n: int = 3) -> set[tuple[str, ...]]:
    """Word n-gram shingles of a text, lower-cased."""
    w = re.findall(r"[a-z0-9']+", text.lower())
    return {tuple(w[i : i + n]) for i in range(len(w) - n + 1)}


def doc_text(d: dict) -> str:
    """All text of a collected document, for shingling."""
    if "frames" in d:
        return " ".join(
            f["title"] + " " + " ".join(t for _, t in f["bullets"]) + " " + " ".join(f["prose"])
            for f in d["frames"]
        )
    return " ".join(d["paragraphs"])


def overlap(a: set, b: set) -> float:
    """Share of the smaller set that is also in the larger."""
    if not a or not b:
        return 0.0
    return len(a & b) / min(len(a), len(b))


def dedup(docs: list[dict], threshold: float) -> tuple[list[dict], list[tuple[str, str]]]:
    """Drop the earlier of any pair of documents that overlap >= threshold."""
    docs = sorted(docs, key=lambda d: (d["date"], len(doc_text(d))))
    sh = [shingles(doc_text(d)) for d in docs]
    dropped = set()
    pairs = []
    for i in range(len(docs)):
        for j in range(i + 1, len(docs)):
            if j in dropped or i in dropped:
                continue
            if overlap(sh[i], sh[j]) >= threshold:
                dropped.add(i)
                pairs.append((docs[i]["path"], docs[j]["path"]))
    return [d for k, d in enumerate(docs) if k not in dropped], pairs


def dedup_frames(docs: list[dict], threshold: float) -> int:
    """Within decks, drop frames repeated almost unchanged in a later deck."""
    removed = 0
    later_sh: list[set] = []
    for d in sorted(docs, key=lambda d: d["date"], reverse=True):
        keep = []
        for f in d["frames"]:
            s = shingles(f["title"] + " " + " ".join(t for _, t in f["bullets"]))
            if len(s) >= 5 and any(overlap(s, t) >= threshold for t in later_sh):
                removed += 1
                continue
            keep.append(f)
        later_sh.extend(
            shingles(f["title"] + " " + " ".join(t for _, t in f["bullets"])) for f in d["frames"]
        )
        d["frames_dropped"] = len(d["frames"]) - len(keep)
        d["frames"] = keep
    return removed


# --------------------------------------------------------------------------
# Main


def is_beamer(raw: str) -> bool:
    """True for a Beamer deck."""
    return bool(re.search(r"\\documentclass(\[[^\]]*\])?\{beamer\}", raw))


def find_files(paths: list[str]) -> list[Path]:
    """Expand directories into candidate files."""
    out = []
    for p in map(Path, paths):
        p = p.expanduser()
        if p.is_dir():
            out += [
                f
                for f in p.rglob("*")
                if f.suffix.lower() in EXTS
                and f.is_file()
                and not any(part.startswith(".") for part in f.parts)
            ]
        elif p.is_file():
            out.append(p)
    return sorted(set(out))


def load(path: Path, kind: str) -> dict | None:
    """Read one file into a document record, or None if unusable."""
    suf = path.suffix.lower()
    raw = ""
    if suf in (".tex", ".md", ".txt"):
        raw = path.read_text(errors="replace")
    date, src = guess_date(path, raw)
    rec: dict = {"path": str(path), "date": date.isoformat(), "date_source": src}
    try:
        if suf == ".tex":
            if (
                "\\documentclass" not in raw
                and "\\begin{document}" not in raw
                and "\\begin{frame}" not in raw
            ):
                return None  # an \input fragment
            if kind == "slides" or (kind == "auto" and is_beamer(raw)):
                rec["frames"] = beamer_frames(raw)
            else:
                rec.update(tex_prose(raw))
        elif suf == ".pptx":
            rec["frames"] = pptx_frames(path)
        elif suf == ".docx":
            rec.update(docx_prose(path))
        elif suf == ".odt":
            rec.update(odt_prose(path))
        elif suf == ".pdf":
            rec.update(pdf_prose(path))
        else:
            rec.update(md_prose(raw))
    except (zipfile.BadZipFile, ET.ParseError, KeyError, UnicodeDecodeError) as e:
        print(f"skip {path}: {e}", file=sys.stderr)
        return None
    if "frames" in rec:
        return rec if rec["frames"] else None
    words = sum(len(p.split()) for p in rec["paragraphs"])
    return rec if words >= 50 else None


def main() -> None:
    """Command-line entry point."""
    ap = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    ap.add_argument("paths", nargs="*", help="files or directories")
    ap.add_argument(
        "--list",
        help="file with one path per line (e.g. an edited manifest:"
        " first column used, lines starting with # ignored)",
    )
    ap.add_argument("--genre", required=True, help="name, e.g. paper, slides, letter, email")
    ap.add_argument(
        "--kind",
        choices=("auto", "prose", "slides"),
        default="auto",
        help="force prose or slide parsing (default: by file type)",
    )
    ap.add_argument(
        "--before",
        default="2023-01-01",
        help="keep documents dated before this (default 2023-01-01)",
    )
    ap.add_argument("--after", default="1900-01-01", help="and on or after this")
    ap.add_argument(
        "--dedup",
        type=float,
        default=0.8,
        help="near-duplicate threshold on 3-word shingles (default 0.8)",
    )
    ap.add_argument("--out", required=True, help="working directory for the corpus")
    args = ap.parse_args()

    out = Path(args.out).expanduser()
    out.mkdir(parents=True, exist_ok=True)
    paths = list(args.paths)
    if args.list:
        for line in Path(args.list).expanduser().read_text().splitlines():
            if line.strip() and not line.startswith("#") and not line.startswith("path\t"):
                paths.append(line.split("\t")[0])
    if not paths:
        ap.error("give paths or --list")
    docs, too_new, unusable = [], 0, 0
    for f in find_files(paths):
        rec = load(f, args.kind)
        if rec is None:
            unusable += 1
            continue
        if not (args.after <= rec["date"] < args.before):
            too_new += 1
            continue
        docs.append(rec)
    kept, pairs = dedup(docs, args.dedup)
    frames_dropped = dedup_frames([d for d in kept if "frames" in d], args.dedup)

    corpus = out / f"{args.genre}.jsonl"
    with corpus.open("w") as fh:
        for d in kept:
            fh.write(json.dumps(d, ensure_ascii=False) + "\n")
    with (out / f"{args.genre}-manifest.tsv").open("w") as fh:
        fh.write("path\tdate\tdate_source\tunits\twords\n")
        for d in kept:
            units = len(d["frames"]) if "frames" in d else len(d["paragraphs"])
            fh.write(
                f"{d['path']}\t{d['date']}\t{d['date_source']}\t{units}\t"
                f"{len(doc_text(d).split())}\n"
            )
        for a, b in pairs:
            fh.write(f"# dropped {a} (near-duplicate of {b})\n")

    print(
        f"{args.genre}: kept {len(kept)} documents; dropped {len(pairs)} near-duplicates,"
        f" {too_new} outside the date range, {unusable} unusable or too short"
        + (f"; {frames_dropped} repeated frames" if frames_dropped else "")
    )
    mt = sum(d["date_source"] == "mtime" for d in kept)
    if mt:
        print(f"warning: {mt} documents dated only by file time; check {corpus.stem}-manifest.tsv")
    print(f"wrote {corpus}")


if __name__ == "__main__":
    main()
