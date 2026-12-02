#!/usr/bin/env python3
"""Measure a writer's habits in a corpus made by collect.py.

    python3 measure.py work/paper.jsonl            # writes work/paper-measures.{md,json}
    python3 measure.py --compare work/*-measures.json   # one table across genres

The report is the raw material for a voice profile: Claude reads it,
plus samples of the text, and writes the profile.  All counts are regex
heuristics (no tagger), so treat small differences as noise.
Standard library only.
"""

from __future__ import annotations

import argparse
import json
import re
import statistics as st
from collections import Counter
from pathlib import Path

WORD = re.compile(r"[A-Za-z][A-Za-z'’-]*|\d+(?:[.,]\d+)*")
ABBREV = (
    "e.g.",
    "i.e.",
    "etc.",
    "et al.",
    "cf.",
    "vs.",
    "Fig.",
    "Figs.",
    "Sec.",
    "Eq.",
    "No.",
    "Dr.",
    "Prof.",
    "Mr.",
    "Mrs.",
    "Ms.",
    "St.",
    "pp.",
    "p.",
    "Vol.",
    "vol.",
    "ch.",
    "approx.",
    "resp.",
    "viz.",
    "ca.",
    "Jr.",
    "U.S.",
)

TRANSITIONS = (
    "however",
    "but",
    "and",
    "so",
    "also",
    "yet",
    "thus",
    "therefore",
    "hence",
    "consequently",
    "moreover",
    "furthermore",
    "additionally",
    "indeed",
    "notably",
    "importantly",
    "interestingly",
    "crucially",
    "ultimately",
    "overall",
    "specifically",
    "similarly",
    "likewise",
    "instead",
    "meanwhile",
    "still",
    "finally",
    "first",
    "firstly",
    "second",
    "secondly",
    "third",
    "then",
    "further",
    "in addition",
    "for example",
    "for instance",
    "in particular",
    "in contrast",
    "on the other hand",
    "of course",
    "unfortunately",
    "in general",
    "in fact",
    "in other words",
    "in short",
    "in summary",
    "to summarize",
    "to sum up",
    "as a result",
    "at the same time",
    "that said",
    "because",
    "although",
    "while",
    "since",
    "currently",
)
HEDGES = (
    "may",
    "might",
    "could",
    "would",
    "should",
    "can",
    "perhaps",
    "possibly",
    "likely",
    "probably",
    "seem",
    "seems",
    "seemed",
    "appear",
    "appears",
    "appeared",
    "suggest",
    "suggests",
    "typically",
    "generally",
    "relatively",
    "somewhat",
    "arguably",
    "potentially",
)
INTENSIFIERS = (
    "very",
    "really",
    "quite",
    "just",
    "rather",
    "clearly",
    "simply",
    "obviously",
    "certainly",
    "extremely",
    "highly",
    "truly",
    "particularly",
    "especially",
    "interesting",
    "interestingly",
    "easily",
    "unfortunately",
    "of course",
    "significantly",
    "substantially",
    "considerably",
)
# Words and phrases common in generic LLM prose.  Zero or near-zero
# counts here are usually the most useful lines in the profile.
AI_TELLS = (
    "delve",
    "delves",
    "delving",
    "leverage",
    "leverages",
    "leveraging",
    "leveraged",
    "landscape",
    "tapestry",
    "realm",
    "pivotal",
    "showcase",
    "showcases",
    "underscore",
    "underscores",
    "foster",
    "fosters",
    "fostering",
    "meticulous",
    "meticulously",
    "intricate",
    "nuanced",
    "multifaceted",
    "streamline",
    "empower",
    "empowers",
    "unlock",
    "unlocks",
    "thereby",
    "indeed",
    "nonetheless",
    "subsequently",
    "utilize",
    "utilizes",
    "utilise",
    "crucial",
    "crucially",
    "comprehensive",
    "seamless",
    "seamlessly",
    "robust",
    "novel",
    "notably",
    "moreover",
    "furthermore",
    "additionally",
    "testament",
    "ensure",
    "ensures",
    "vital",
    "navigate",
    "navigating",
    "holistic",
    "embark",
    "elevate",
    "harness",
    "garner",
    "paramount",
    "commendable",
    "invaluable",
    "groundbreaking",
    "innovative",
    "transformative",
    "endeavor",
    "endeavour",
    "noteworthy",
    "it is worth noting",
    "it is important to note",
    "it should be noted",
    "plays a crucial role",
    "plays a key role",
    "plays a pivotal role",
    "in the realm of",
    "to the best of our knowledge",
    "paves the way",
    "pave the way",
    "opens new avenues",
    "sheds light",
    "shed light",
    "a wide range of",
    "in today's",
    "in recent years",
    "in conclusion",
    "not only",
    "it's not",
    "rather than",
    "as opposed to",
)
CONTRAST = (
    r"\brather than\b",
    r",\s*not\s+\w+",
    r"\bnot\s+\w+(?:\s+\w+)?\s*,?\s+but\b",
    r"\binstead of\b",
    r"\bas opposed to\b",
    r"\bit'?s not\b.*\bit'?s\b",
    r"\bnot only\b",
)
PASSIVE = re.compile(
    r"\b(am|is|are|was|were|be|been|being)\s+(\w+ly\s+)?"
    r"(\w+ed|\w+en|made|done|given|shown|seen|found|built|known|"
    r"used|taken|set|put|kept|held|left|run|said|told|thought|"
    r"brought|bought|sent|spent|taught|meant|lost|won|led)\b",
    re.I,
)
SPELLING = {
    "-ize/-ise": (r"\b\w+iz(e|es|ed|ing|ation)\b", r"\b\w+is(e|es|ed|ing|ation)\b"),
    "license/licence (noun)": (r"\blicenses?\b", r"\blicences?\b"),
    "color/colour": (r"\bcolors?\b", r"\bcolours?\b"),
    "labeled/labelled": (r"\blabeled\b|\blabeling\b", r"\blabelled\b|\blabelling\b"),
    "modeling/modelling": (r"\bmodeling\b", r"\bmodelling\b"),
    "analyze/analyse": (r"\banalyz", r"\banalys(e|es|ed|ing)\b"),
    "behavior/behaviour": (r"\bbehavior", r"\bbehaviour"),
}
STOP = set(
    "the a an of to in and or for on with by as at is are was were be this that "
    "it from which we i you they he she its our their his her not but".split()
)


def words(s: str) -> list[str]:
    """Word tokens."""
    return WORD.findall(s)


def sentences(p: str) -> list[str]:
    """Split a paragraph into sentences, protecting common abbreviations."""
    t = p
    for i, a in enumerate(ABBREV):
        t = t.replace(a, a.replace(".", f"\x00{i}\x00"))
    t = re.sub(r"(\b[A-Z])\.(?=\s?[A-Z]\.)", "\\1\x01", t)  # initials A. B.
    parts = re.split(r"(?<=[.!?…])[\"”’)]*\s+(?=[\"“‘(]?[A-Z0-9])", t)
    out = []
    for s in parts:
        s = re.sub(r"\x00(\d+)\x00", ".", s).replace("\x01", ".")
        if len(words(s)) >= 2:
            out.append(s.strip())
    return out


def pct(xs: list[float], q: float) -> float:
    """q-th percentile (0-100), nearest rank."""
    if not xs:
        return 0.0
    xs = sorted(xs)
    k = max(0, min(len(xs) - 1, round(q / 100 * (len(xs) - 1))))
    return xs[k]


def per_k(n: int, total: int) -> float:
    """Rate per 1,000 words."""
    return round(1000 * n / total, 2) if total else 0.0


def count_terms(text_lc: str, terms: tuple[str, ...]) -> Counter:
    """Whole-word counts of each term in lower-cased text."""
    c = Counter()
    for t in terms:
        n = len(re.findall(r"(?<![\w-])" + re.escape(t) + r"(?![\w-])", text_lc))
        if n:
            c[t] = n
    return c


def initial_transition(s: str) -> str | None:
    """The transition word/phrase a sentence starts with, if any."""
    low = s.lower().lstrip('"“‘( ')
    for t in sorted(TRANSITIONS, key=len, reverse=True):
        if re.match(re.escape(t) + r"\b", low):
            return t
    return None


# --------------------------------------------------------------------------
# Prose


def measure_prose(docs: list[dict]) -> dict:
    """Sentence, punctuation, person, transition and lexical measures."""
    paras = [p for d in docs for p in d["paragraphs"]]
    text = "\n\n".join(paras)
    low = text.lower()
    nw = len(words(text))
    sents = [s for p in paras for s in sentences(p)]
    slen = [len(words(s)) for s in sents]
    para_sents = [sentences(p) for p in paras]
    para_n = [len(ps) for ps in para_sents if ps]
    adj = [
        abs(a - b)
        for ps in para_sents
        for a, b in zip([len(words(s)) for s in ps], [len(words(s)) for s in ps][1:], strict=False)
    ]
    uniform = spread = 0
    spreads = []
    for ps in para_sents:
        ls = [len(words(s)) for s in ps]
        if len(ls) >= 3:
            spread += 1
            spreads.append(max(ls) - min(ls))
            if max(ls) - min(ls) <= 4:
                uniform += 1

    first_words = Counter(words(s)[0] for s in sents if words(s))
    para_open = Counter(" ".join(words(ps[0])[:2]) for ps in para_sents if ps)
    trans = Counter(t for s in sents if (t := initial_transition(s)))
    trans_comma = Counter()
    for s in sents:
        t = initial_transition(s)
        if t and re.match(re.escape(t) + r",", s.lower().lstrip('"“‘( ')):
            trans_comma[t] += 1

    punct = {
        "em-dash": len(re.findall(r"—", text)),
        "en-dash as dash": len(re.findall(r"\s–\s", text)),
        "en-dash in ranges": len(re.findall(r"\d\s?–\s?\d", text)),
        "semicolon": text.count(";"),
        "colon": len(re.findall(r":(?!//)", text)),
        "parentheses": text.count("("),
        "question mark": text.count("?"),
        "exclamation mark": text.count("!"),
        "e.g.": low.count("e.g."),
        "i.e.": low.count("i.e."),
        "etc.": low.count("etc."),
        "contractions": len(re.findall(r"\w(n't|'re|'ve|'ll|'m|'d)\b", low)),
    }
    person = {
        "we/our/us": len(re.findall(r"\b(we|our|ours|us)\b", low)),
        "I/my/me": len(re.findall(r"\b(I|my|me|mine)\b", text)),
        "you/your": len(re.findall(r"\b(you|your|yours)\b", low)),
    }
    start = Counter(words(s)[0].lower() for s in sents if words(s))
    passive = sum(bool(PASSIVE.search(s)) for s in sents)

    spelling = {
        k: (len(re.findall(a, low)), len(re.findall(b, low))) for k, (a, b) in SPELLING.items()
    }

    # Signature n-grams: 3- and 4-grams used in at least 3 documents.
    df: Counter = Counter()
    for d in docs:
        toks = [w.lower() for w in words(" ".join(d["paragraphs"]))]
        grams = set()
        for n in (3, 4):
            for i in range(len(toks) - n + 1):
                g = toks[i : i + n]
                if sum(w in STOP for w in g) <= n - 2 and not any(w.isdigit() for w in g):
                    grams.add(" ".join(g))
        df.update(grams)
    ndocs = len(docs)
    signature = [(g, c) for g, c in df.most_common(400) if c >= max(3, ndocs // 6)][:40]

    heads: Counter = Counter()
    for d in docs:
        for k, v in d.get("headings", {}).items():
            heads[k] += len(v)

    doc_rows = []
    for d in docs:
        ss = [len(words(s)) for p in d["paragraphs"] for s in sentences(p)]
        doc_rows.append(
            {
                "path": d["path"],
                "date": d["date"],
                "words": len(words(" ".join(d["paragraphs"]))),
                "median_sentence": st.median(ss) if ss else 0,
            }
        )

    return {
        "kind": "prose",
        "documents": ndocs,
        "words": nw,
        "sentences": len(sents),
        "paragraphs": len(para_n),
        "sentence_length": {
            "median": st.median(slen) if slen else 0,
            "mean": round(st.mean(slen), 1) if slen else 0,
            "sd": round(st.pstdev(slen), 1) if slen else 0,
            "p10": pct(slen, 10),
            "p25": pct(slen, 25),
            "p75": pct(slen, 75),
            "p90": pct(slen, 90),
            "short_lt8_pct": round(100 * sum(x < 8 for x in slen) / len(slen), 1) if slen else 0,
            "long_ge40_pct": round(100 * sum(x >= 40 for x in slen) / len(slen), 1) if slen else 0,
            "adjacent_diff_mean": round(st.mean(adj), 1) if adj else 0,
        },
        "paragraph_length": {
            "median_sentences": st.median(para_n) if para_n else 0,
            "mean_sentences": round(st.mean(para_n), 1) if para_n else 0,
            "p10": pct(para_n, 10),
            "p90": pct(para_n, 90),
            "one_sentence_pct": round(100 * sum(x == 1 for x in para_n) / len(para_n), 1)
            if para_n
            else 0,
            "uniform_pct": round(100 * uniform / spread, 1) if spread else 0,
            "median_spread": st.median(spreads) if spreads else 0,
        },
        "punctuation_per_1k": {k: per_k(v, nw) for k, v in punct.items()},
        "punctuation_counts": punct,
        "person_per_1k": {k: per_k(v, nw) for k, v in person.items()},
        "sentence_start_pct": {
            w: round(100 * start[w] / len(sents), 1)
            for w in ("we", "i", "the", "this", "it", "there", "in", "you")
        },
        "passive_pct": round(100 * passive / len(sents), 1) if sents else 0,
        "first_words_top": first_words.most_common(20),
        "paragraph_openers_top": para_open.most_common(20),
        "transitions_initial_pct": {
            t: round(100 * c / len(sents), 2) for t, c in trans.most_common()
        },
        "transitions_with_comma": dict(trans_comma),
        "mid_sentence": {
            ", but": low.count(", but"),
            "but (all)": len(re.findall(r"\bbut\b", low)),
            ", however,": low.count(", however,"),
        },
        "hedges": {t: [c, per_k(c, nw)] for t, c in count_terms(low, HEDGES).most_common()},
        "intensifiers": {
            t: [c, per_k(c, nw)] for t, c in count_terms(low, INTENSIFIERS).most_common()
        },
        "ai_tells": {t: count_terms(low, (t,)).get(t, 0) for t in AI_TELLS},
        "contrast_frames": {p: len(re.findall(p, low)) for p in CONTRAST},
        "spelling": spelling,
        "signature_ngrams": signature,
        "headings": dict(heads),
        "footnotes_per_1k": per_k(sum(d.get("footnotes", 0) for d in docs), nw),
        "titles": [d.get("title", "") for d in docs if d.get("title")],
        "first_sentences": [
            (
                d["path"],
                sentences(d["paragraphs"][0])[0]
                if d["paragraphs"] and sentences(d["paragraphs"][0])
                else "",
            )
            for d in docs
        ],
        "last_paragraphs": [
            (d["path"], d["paragraphs"][-1][:400]) for d in docs if d["paragraphs"]
        ],
        "salutations": Counter(d["salutation"] for d in docs if d.get("salutation")).most_common(),
        "closings": Counter(d["closing"] for d in docs if d.get("closing")).most_common(),
        "per_document": doc_rows,
    }


# --------------------------------------------------------------------------
# Slides


def measure_slides(docs: list[dict]) -> dict:
    """Frame, bullet and title measures for slide decks."""
    frames = [f for d in docs for f in d["frames"]]
    bullets = [(lvl, t) for f in frames for lvl, t in f["bullets"]]
    blen = [len(words(t)) for _, t in bullets]
    fwords = [
        sum(len(words(t)) for _, t in f["bullets"]) + sum(len(words(p)) for p in f["prose"])
        for f in frames
    ]
    nb = [len(f["bullets"]) for f in frames]
    nb_list = [x for x in nb if x]
    levels = Counter(lvl for lvl, _ in bullets)
    deepest = Counter(max((lvl for lvl, _ in f["bullets"]), default=0) for f in frames)
    ends = Counter()
    for _, t in bullets:
        t = t.rstrip()
        e = t[-1] if t else ""
        ends[{".": ".", ")": ")", "?": "?", "!": "!", ":": ":", "…": "…"}.get(e, "none")] += 1
    titles = [f["title"] for f in frames if f["title"]]
    tlen = [len(words(t)) for t in titles]
    stop_small = {
        "a",
        "an",
        "the",
        "of",
        "and",
        "or",
        "in",
        "on",
        "to",
        "for",
        "with",
        "vs",
        "at",
        "by",
    }

    def title_case(t: str) -> bool:
        ws = [w for w in t.split() if w[:1].isalpha()]
        return bool(ws) and all(w[0].isupper() or w.lower() in stop_small for w in ws)

    text = "\n".join([t for _, t in bullets] + [p for f in frames for p in f["prose"]] + titles)
    low = text.lower()
    nw = len(words(text))
    first = Counter(words(t)[0] for _, t in bullets if words(t))
    deck_titles = [[f["title"] for f in d["frames"]] for d in docs]
    return {
        "kind": "slides",
        "documents": len(docs),
        "frames": len(frames),
        "words": nw,
        "frames_per_deck": {
            "median": st.median([len(d["frames"]) for d in docs]),
            "min": min(len(d["frames"]) for d in docs),
            "max": max(len(d["frames"]) for d in docs),
        },
        "words_per_frame": {
            "median": st.median(fwords),
            "mean": round(st.mean(fwords), 1),
            "p90": pct(fwords, 90),
        },
        "frames_without_list_pct": round(100 * sum(x == 0 for x in nb) / len(nb), 1),
        "frames_without_text_pct": round(100 * sum(x == 0 for x in fwords) / len(fwords), 1),
        "bullets_per_frame_with_list": {
            "median": st.median(nb_list) if nb_list else 0,
            "mean": round(st.mean(nb_list), 1) if nb_list else 0,
            "p90": pct(nb_list, 90),
            "max": max(nb_list, default=0),
        },
        "words_per_bullet": {
            "median": st.median(blen) if blen else 0,
            "mean": round(st.mean(blen), 1) if blen else 0,
            "p10": pct(blen, 10),
            "p25": pct(blen, 25),
            "p75": pct(blen, 75),
            "p90": pct(blen, 90),
            "over15_pct": round(100 * sum(x > 15 for x in blen) / len(blen), 1) if blen else 0,
            "over20_pct": round(100 * sum(x > 20 for x in blen) / len(blen), 1) if blen else 0,
        },
        "bullet_level_pct": {
            lvl: round(100 * c / len(bullets), 1) for lvl, c in sorted(levels.items())
        },
        "deepest_level_frames": dict(sorted(deepest.items())),
        "bullet_end_pct": {k: round(100 * c / len(bullets), 1) for k, c in ends.most_common()},
        "bullet_capitalised_pct": round(
            100 * sum(t[:1].isupper() for _, t in bullets) / len(bullets), 1
        )
        if bullets
        else 0,
        "bullet_first_words_top": first.most_common(20),
        "titles": {
            "median_words": st.median(tlen) if tlen else 0,
            "p90_words": pct(tlen, 90),
            "question_pct": round(100 * sum(t.endswith("?") for t in titles) / len(titles), 1)
            if titles
            else 0,
            "full_stop_pct": round(100 * sum(t.endswith(".") for t in titles) / len(titles), 1)
            if titles
            else 0,
            "title_case_pct": round(100 * sum(map(title_case, titles)) / len(titles), 1)
            if titles
            else 0,
        },
        "emphasis_per_frame": round(sum(f["emphasis"] for f in frames) / len(frames), 2),
        "frames_with_overlays_pct": round(
            100 * sum(f["overlays"] > 0 for f in frames) / len(frames), 1
        ),
        "frames_with_columns_pct": round(100 * sum(f["columns"] for f in frames) / len(frames), 1),
        "frames_with_blocks_pct": round(
            100 * sum(f["blocks"] > 0 for f in frames) / len(frames), 1
        ),
        "punctuation_per_1k": {
            "em-dash": per_k(text.count("—"), nw),
            "colon": per_k(text.count(":"), nw),
            "parentheses": per_k(text.count("("), nw),
            "exclamation mark": per_k(text.count("!"), nw),
        },
        "person_per_1k": {
            "we/our/us": per_k(len(re.findall(r"\b(we|our|us)\b", low)), nw),
            "I/my/me": per_k(len(re.findall(r"\b(I|my|me)\b", text)), nw),
            "you/your": per_k(len(re.findall(r"\b(you|your)\b", low)), nw),
        },
        "ai_tells": {t: count_terms(low, (t,)).get(t, 0) for t in AI_TELLS},
        "contrast_frames": {p: len(re.findall(p, low)) for p in CONTRAST},
        "first_titles": [(d["path"], t[:3]) for d, t in zip(docs, deck_titles, strict=False)],
        "last_titles": [(d["path"], t[-3:]) for d, t in zip(docs, deck_titles, strict=False)],
        "sample_titles": titles[:: max(1, len(titles) // 40)][:40],
        "per_document": [
            {"path": d["path"], "date": d["date"], "frames": len(d["frames"])} for d in docs
        ],
    }


# --------------------------------------------------------------------------
# Report


def table(rows: list[tuple], head: tuple) -> str:
    """A small Markdown table."""
    out = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    out += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    return "\n".join(out)


def report(m: dict, genre: str) -> str:
    """Markdown report of the measures (input for writing the profile)."""
    L = [f"# Measures: {genre}", ""]
    if m["kind"] == "prose":
        L.append(
            f"{m['documents']} documents, {m['words']:,} words, {m['sentences']:,} sentences, "
            f"{m['paragraphs']:,} paragraphs.\n"
        )
        L += [
            "## Sentence and paragraph length",
            "",
            table(
                list(m["sentence_length"].items())
                + [("paragraph " + k, v) for k, v in m["paragraph_length"].items()],
                ("measure", "value"),
            ),
            "",
        ]
        L += [
            "## Punctuation per 1,000 words",
            "",
            table(
                [(k, v, m["punctuation_counts"][k]) for k, v in m["punctuation_per_1k"].items()],
                ("mark", "/1k", "n"),
            ),
            "",
        ]
        L += [
            "## Person and voice",
            "",
            table(list(m["person_per_1k"].items()), ("pronouns", "/1k")),
            "",
            table(list(m["sentence_start_pct"].items()), ("sentence starts with", "%")),
            "",
            f"Sentences with a be + participle passive (rough): {m['passive_pct']}%",
            "",
        ]
        L += [
            "## Sentence-initial transitions (% of sentences)",
            "",
            table(
                [
                    (t, p, m["transitions_with_comma"].get(t, 0))
                    for t, p in m["transitions_initial_pct"].items()
                ],
                ("transition", "%", "with comma"),
            ),
            "",
            f"Mid-sentence: {m['mid_sentence']}",
            "",
        ]
        L += [
            "## Hedges",
            "",
            table([(t, c, r) for t, (c, r) in m["hedges"].items()], ("word", "n", "/1k")),
            "",
            "## Intensifiers",
            "",
            table([(t, c, r) for t, (c, r) in m["intensifiers"].items()], ("word", "n", "/1k")),
            "",
        ]
        L += [
            "## Generic-AI words and phrases (whole corpus)",
            "",
            "Zero: " + ", ".join(t for t, c in m["ai_tells"].items() if c == 0),
            "",
            table(
                [(t, c) for t, c in sorted(m["ai_tells"].items(), key=lambda x: -x[1]) if c],
                ("used", "n"),
            ),
            "",
        ]
        L += [
            "## Contrast frames",
            "",
            table(list(m["contrast_frames"].items()), ("pattern", "n")),
            "",
        ]
        L += [
            "## Spelling",
            "",
            table([(k, a, b) for k, (a, b) in m["spelling"].items()], ("pair", "first", "second")),
            "",
        ]
        L += [
            "## Openers",
            "",
            "Sentence first words: " + ", ".join(f"{w} {c}" for w, c in m["first_words_top"]),
            "",
            "Paragraph first two words: "
            + ", ".join(f"{w} {c}" for w, c in m["paragraph_openers_top"]),
            "",
        ]
        L += [
            "## Signature n-grams (in several documents)",
            "",
            ", ".join(f"*{g}* ({c})" for g, c in m["signature_ngrams"]),
            "",
        ]
        if m["headings"]:
            L += [
                "## Headings",
                "",
                table(list(m["headings"].items()), ("command", "n")),
                f"\nFootnotes per 1k words: {m['footnotes_per_1k']}",
                "",
            ]
        if m["salutations"] or m["closings"]:
            L += [
                "## Salutations and closings",
                "",
                table(m["salutations"], ("salutation", "n")),
                "",
                table(m["closings"], ("closing", "n")),
                "",
            ]
        if m["titles"]:
            L += ["## Titles", ""] + [f"- {t}" for t in m["titles"]] + [""]
        L += (
            ["## First sentences (read these)", ""]
            + [f"- {s}" for _, s in m["first_sentences"]]
            + [""]
        )
        L += (
            ["## Last paragraphs (read these)", ""]
            + [f"- {s}" for _, s in m["last_paragraphs"]]
            + [""]
        )
    else:
        L.append(f"{m['documents']} decks, {m['frames']:,} frames, {m['words']:,} words.\n")
        rows = []
        for k in (
            "frames_per_deck",
            "words_per_frame",
            "bullets_per_frame_with_list",
            "words_per_bullet",
            "titles",
            "bullet_level_pct",
            "deepest_level_frames",
            "bullet_end_pct",
            "punctuation_per_1k",
            "person_per_1k",
        ):
            rows.append((k, ", ".join(f"{a}: {b}" for a, b in m[k].items())))
        for k in (
            "frames_without_list_pct",
            "frames_without_text_pct",
            "bullet_capitalised_pct",
            "emphasis_per_frame",
            "frames_with_overlays_pct",
            "frames_with_columns_pct",
            "frames_with_blocks_pct",
        ):
            rows.append((k, m[k]))
        L += [table(rows, ("measure", "value")), ""]
        L += [
            "## Generic-AI words and phrases",
            "",
            "Zero: " + ", ".join(t for t, c in m["ai_tells"].items() if c == 0),
            "",
            table(
                [(t, c) for t, c in sorted(m["ai_tells"].items(), key=lambda x: -x[1]) if c],
                ("used", "n"),
            ),
            "",
        ]
        L += [
            "## Contrast frames",
            "",
            table(list(m["contrast_frames"].items()), ("pattern", "n")),
            "",
        ]
        L += [
            "## Bullet first words",
            "",
            ", ".join(f"{w} {c}" for w, c in m["bullet_first_words_top"]),
            "",
        ]
        L += ["## Opening and closing frame titles (read these)", ""]
        L += [
            f"- {', '.join(a)} … {', '.join(b)}"
            for (_, a), (_, b) in zip(m["first_titles"], m["last_titles"], strict=False)
        ]
        L += ["", "## Sample titles", "", "; ".join(m["sample_titles"]), ""]
    L += [
        "## Documents",
        "",
        table([tuple(r.values()) for r in m["per_document"]], tuple(m["per_document"][0].keys())),
        "",
    ]
    return "\n".join(L)


KEY = (
    ("documents", ("documents",)),
    ("words", ("words",)),
    ("median sentence", ("sentence_length", "median")),
    ("sentence p10-p90", None),
    ("median words/bullet", ("words_per_bullet", "median")),
    ("median words/frame", ("words_per_frame", "median")),
    ("em-dash /1k", ("punctuation_per_1k", "em-dash")),
    ("semicolon /1k", ("punctuation_per_1k", "semicolon")),
    ("colon /1k", ("punctuation_per_1k", "colon")),
    ("parentheses /1k", ("punctuation_per_1k", "parentheses")),
    ("we/our/us /1k", ("person_per_1k", "we/our/us")),
    ("I/my/me /1k", ("person_per_1k", "I/my/me")),
    ("you/your /1k", ("person_per_1k", "you/your")),
    ("passive % sentences", ("passive_pct",)),
)


def compare(paths: list[str]) -> str:
    """Side-by-side table of key measures across genres."""
    ms = [(Path(p).stem.replace("-measures", ""), json.loads(Path(p).read_text())) for p in paths]
    rows = []
    for label, keys in KEY:
        row = [label]
        for _, m in ms:
            if keys is None:
                sl = m.get("sentence_length")
                row.append(f"{sl['p10']}-{sl['p90']}" if sl else "")
                continue
            v = m
            for k in keys:
                v = v.get(k, "") if isinstance(v, dict) else ""
            row.append(v)
        rows.append(tuple(row))
    tells = []
    for g, m in ms:
        used = {t for t, c in m["ai_tells"].items() if c}
        tells.append((g, used))
    never = sorted(set(AI_TELLS) - set().union(*(u for _, u in tells)))
    out = [
        "# Across genres",
        "",
        table(rows, ("measure",) + tuple(g for g, _ in ms)),
        "",
        "**Never used in any genre:** " + ", ".join(never),
        "",
    ]
    return "\n".join(out)


def main() -> None:
    """Command-line entry point."""
    ap = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    ap.add_argument("corpus", nargs="+", help="a <genre>.jsonl, or measures files with --compare")
    ap.add_argument("--compare", action="store_true", help="compare *-measures.json files")
    args = ap.parse_args()
    if args.compare:
        print(compare(args.corpus))
        return
    for c in args.corpus:
        path = Path(c)
        docs = [json.loads(line) for line in path.open()]
        genre = path.stem
        if not docs:
            print(f"{c}: empty corpus")
            continue
        m = measure_slides(docs) if "frames" in docs[0] else measure_prose(docs)
        (path.parent / f"{genre}-measures.json").write_text(
            json.dumps(m, ensure_ascii=False, indent=1)
        )
        (path.parent / f"{genre}-measures.md").write_text(report(m, genre))
        print(f"wrote {path.parent / (genre + '-measures.md')}")


if __name__ == "__main__":
    main()
