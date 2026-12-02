---
name: voice-profile
description: Measure your own pre-AI writing and build a voice profile per genre (papers, slides, letters, ...) that de-slop and drafting can check against. Descriptive, not prescriptive.
---

# Voice Profile

Build a **descriptive** profile of how one person actually writes, measured
from their own writing from before they used AI. Each genre (papers, slides,
reference letters, emails, grant proposals, lecture notes, ...) gets its own
profile, because one person writes differently in each: a writer who never
says *I* in a paper may use it on every other slide. A short index ties the
profiles together, says which to use when, and records the habits shared
across all genres.

The profiles are for checking drafts (`/de-slop` reads them) and for drafting
in the person's voice. They record what the writer *does*, with numbers. They
are not advice about what anyone *should* do.

Typical invocations:
- "build my voice profile from my papers in ~/papers"
- "add a slides profile" / "add a profile for my reference letters"
- "update my paper profile with the 2019-2022 papers"

---

## Step 1: Setup

Ask, unless already given:

1. **Genres.** Which kinds of writing? Suggest the ones that matter for
   checking drafts: papers, slides, letters (references, support), emails,
   proposals, teaching notes. One profile per genre; start with one or two.
2. **Sources.** For each genre, where the files are (folders or files;
   `.tex`, `.md`, `.txt`, `.docx`, `.odt`, `.pptx`, `.pdf`). In the Claude app,
   ask the person to upload a zip.
3. **Authorship.** Only text the person wrote: sole- or first-authored, and
   not heavily edited by coauthors. Coauthored text blurs the profile.
4. **Cutoff.** Only writing from before they used AI assistance. Default:
   before 2023-01-01 (ChatGPT was released at the end of November 2022).
   Ask when they started using AI; a later cutoff is fine if they did.
5. **Where to save.** Default `~/.claude/voice/` in Claude Code. In the
   Claude app, the profiles are produced as files to download (see
   "In the Claude app" below).
6. **Privacy.** Letters and emails name other people. The profile must not:
   quote phrases with names, institutions or details that identify anyone
   (anonymise as `[Name]`, `[University]`), and must not list file paths of
   private documents. The intermediate corpus stays in the scratch/working
   directory, not next to the profile.

Aim for at least 15,000 words per prose genre (10-20 papers; 40+ letters or
emails) and at least 10 decks for slides. Fewer works, but say how few in
the profile.

## Step 2: Collect (one genre at a time)

```bash
S=<this skill's directory>/scripts
W=<working directory, e.g. the scratchpad>/voice
python3 $S/collect.py --genre paper --out $W ~/papers/ACL ~/papers/LREC ...
python3 $S/collect.py --genre slides --kind slides --out $W ~/talks
python3 $S/collect.py --genre letter --kind prose --before 2023-01-01 --out $W ~/letters
```

`collect.py` keeps documents dated before the cutoff (date from a year in the
path, then `\date{}`/text, then file time), strips LaTeX, lists, tables,
figures, maths, code, citations and footnotes, and drops near-duplicates
(80% overlap of 3-word shingles; the later version is kept). For slides it
also drops frames repeated almost unchanged in a later deck. It writes
`<genre>.jsonl` and `<genre>-manifest.tsv`.

**Then check the manifest yourself.** This step matters most:
- Remove documents that are not this genre. A folder of "letters" often holds
  referee reports, forms and admin mail. Read the first lines of each
  candidate to classify it.
- Remove documents mostly written by someone else (coauthor-heavy, student
  drafts, quoted material, templates).
- Check documents dated only by file time (`mtime`): copying resets it.
- Cap a long series (yearly updates, reissued letters) at about three.

Write the kept paths to a list (or edit the manifest) and collect again:

```bash
python3 $S/collect.py --genre letter --kind prose --out $W --list $W/letter-keep.tsv
```

Record what was dropped and why: it goes in the profile's Corpus section.

## Step 3: Measure

```bash
python3 $S/measure.py $W/paper.jsonl            # -> paper-measures.md / .json
python3 $S/measure.py --compare $W/*-measures.json   # once there are 2+ genres
```

Prose measures: sentence and paragraph length (percentiles, spread, uniform
paragraphs), punctuation per 1,000 words, pronouns, sentence-initial words
and transitions (with comma habits), hedges, intensifiers, words common in
generic AI prose (zeros are informative), contrast frames, spelling choices,
signature n-grams, headings, first sentences and last paragraphs. Slide
measures: frames per deck, words per frame and per bullet, nesting, bullet
endings and capitals, title length, case and questions, emphasis, overlays,
columns and blocks.

The counts are regex heuristics without a tagger. The sentence splitter is
imperfect around lists and abbreviations; the passive count is rough. Report
numbers with sensible rounding and do not build rules on small differences.

## Step 4: Read

Numbers do not capture everything. Read, for each genre:
- every first sentence and last paragraph in the measures report;
- at least five documents in full (or 15 decks' titles plus five decks);
- the signature n-grams in context.

Note, with counts where you can:
- **Openings and closings.** How documents, sections and paragraphs start;
  how they end (papers: conclusion pattern; slides: last frames; letters:
  salutation, opener sentence, closing formula, sign-off).
- **Characteristic phrasings.** 8-12 verbatim sentences that sound most like
  the person, each with its source year (anonymised for private genres).
  Say what habits they show (counting things out loud, plain verbs, how they
  concede a limit, how they show a reaction).
- **Genre specifics.** Papers: headings, titles, how results are reported.
  Slides: title style, opening and closing frames, visual devices. Letters:
  length by type, praise vocabulary, strength markers, how limits are
  stated. Emails: greeting, sign-off, length, how requests are phrased.

Use `references/profile-template.md` for the section order.

## Step 5: Write the profile

Write `<genre>-voice-profile.md` from the template. Rules:
- Descriptive throughout: *what they do*, measured. If the person has a
  style guide of their own, add a short section on where practice differs
  from it, without judging either.
- Every number from the measures, rounded; no invented figures.
- The last section, **Using this profile**, is what `/de-slop` reads. Give
  8-12 numbered rules. Each states the habit, the number, and what to flag:
  "Median sentence about 19 words; a draft whose median is outside 15-24 is
  unlike them." Include the words and transitions they never use (from the
  zero counts) as an explicit flag list.

## Step 6: Write or update the index

`README.md` in the profiles directory (template at the end of
`references/profile-template.md`):
- a table of genre → profile file → how to recognise a draft of that genre
  (`\documentclass{beamer}` → slides; `\documentclass{letter}` or a letter
  folder → letter; otherwise paper);
- **shared habits**: words and phrases at zero in every genre (from
  `--compare`), spelling choices, punctuation that holds everywhere;
- **how the genres differ**: the cross-genre table with a sentence on each
  real difference (person, sentence length, dashes).

## Step 7: Check with the person

Show the index and the *Using this profile* rules, and ask about anything
surprising ("You never start a sentence with *But*: 0 in 3,446 sentences.
Does that match how you think you write?"). A surprise is usually either a
real habit they had not noticed or a corpus problem (a coauthor's paper, a
mis-dated file). Fix corpus problems by re-collecting, not by editing
numbers. Then tell them where the files are and how to use them.

---

## Using the profiles

- **With `/de-slop`:** it looks for a voice profile; point it at the index
  (in Claude Code, mention `~/.claude/voice/README.md` in `CLAUDE.md`, e.g.
  "My voice profiles are in ~/.claude/voice/; read README.md to pick one").
- **When drafting:** ask for the draft "in my voice, following my
  <genre> profile", then run `/de-slop` on it.
- **Updating:** add older documents and re-run; never add text written with
  AI help after the cutoff, or the profile starts measuring the model.

## In the Claude app

The scripts need only Python's standard library, so they run in the app's
code sandbox (*Settings → Capabilities → Create and edit files* must be on).
Upload a zip of the documents; PDFs work, but `.docx`, `.tex` or `.txt` give
cleaner counts. Download the finished profiles and add them to a Project's
files, so every chat in that Project can use them, or put them in a personal
skill folder next to `de-slop`.
