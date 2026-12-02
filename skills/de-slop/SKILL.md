---
name: de-slop
description: Rewrite AI-assisted drafts to remove slop patterns (hollow intensifiers, AI-tell words, formulaic phrases, straw contrasts, padding). Proposes before/after edits first.
---

# De-Slop

## Purpose

Clean AI-assisted writing of the patterns that mark it as generic, low-density,
or machine-produced. This skill is for your own content — it proposes concrete
rewrites and edits files directly (with permission). It is constructive, not
investigative.

Typical invocations:
- "de-slop this draft"
- `/de-slop /path/to/paper.md`
- "run de-slop on §3 only"
- "de-slop these lecture notes before I share them"

---

## Step 1 — Setup

If not already provided, ask:
1. **File or text**: path to the document, or paste the text
2. **Scope**: full document, specific sections, or a pasted excerpt
3. **Target audience and register**: e.g. undergraduate lecture notes, journal
   paper, conference submission — affects what counts as appropriate hedging
   and formality

Then read the document in full before producing any rewrites.

If the user has a voice profile (a file such as `voice-profile.md` that
records their own measured writing habits: sentence length, punctuation and
transition rates, openings, titles), read it. The `voice-profile` skill
builds one per genre, with an index (`README.md`, by default in
`~/.claude/voice/`) that says which profile fits which kind of document:
read the index first and use the profile for this draft's genre. Use it as a second check: flag
prose that drifts from their measured voice, and make rewrites match their
habits rather than a generic academic voice. If there is no profile, use the
patterns below alone.

For slide decks, judge bullets and titles by slide norms (short fragments,
no full stops), not by prose sentence norms.

---

## Step 2 — Slop Scan

Identify every instance of the following.

### Lexical Slop

| Pattern | Fix Direction |
|---------|--------------|
| delve / delving | → examine, analyse, explore (context-dependent) |
| leverage (verb) | → use, apply, draw on |
| foster | → build, develop, encourage (be specific) |
| underscore (verb) | → show, confirm, highlight |
| navigate (metaphorical) | → handle, address, work through |
| seamlessly | delete or replace with what actually makes it smooth |
| tapestry | delete; describe what it actually is |
| multifaceted | → describe the specific dimensions |
| nuanced | → specify what the nuance is |
| paramount / pivotal / crucial | delete or replace with the actual reason it matters |
| robust (generic intensifier) | delete or specify: robust to what? |
| comprehensive (empty) | delete; if something is comprehensive, show it |
| groundbreaking / innovative | delete unless a specific novelty claim follows |
| it is worth noting that | delete the frame; state the thing directly |
| it is important to note / mention | same |
| a wide range of / various / numerous | → give the actual number or enumerate |
| significantly / substantially / considerably | → give the magnitude |

### Formulaic Openers

Rewrite any paragraph or section that opens with:
- "In recent years…" → start with the specific claim or finding instead
- "This paper aims to / explores / examines" → state what the paper *does*,
  not what it aims to do
- "In today's rapidly changing world…" → delete; start with the argument
- "In conclusion, this paper has shown…" → replace with genuine synthesis

### Hedge Stacking

Collapse redundant hedges:
- "may potentially suggest" → "suggests" (or justify stronger hedging)
- "could possibly indicate" → "indicates" or "may indicate"
- "seems to appear to" → pick one hedge and use it

### Transition Stacking

If *Furthermore*, *Moreover*, *Additionally*, *Notably*, *In addition* appear
more than twice per page, cut all but one per logical unit. Let the argument
connect paragraphs, not transition adverbs.

### Contrast Frames

Find claims defined by what they are not: *X rather than Y*, *X, not Y*, *not X
but Y*, *instead (of) Y*, *as opposed to Y*, *X, never Y* / *no X, only Y*.
Leave glosses and cited forms alone (*mipela* "we, not you").

For each frame, decide whether Y is a real alternative:
- **Doing work** (the contrast is a distinction the argument relies on, such
  as "positional rather than semantic"): keep it. If there are more than
  about one per page, keep the ones that carry the argument, and turn the
  rest into plain statements.
- **Straw contrast** (Y is an option nobody proposed): delete the contrast
  and state X directly.
  - "we list every contradiction for review rather than resolve it
    silently" → "we list every contradiction for review"
  - "written here, once, rather than in every language" → "written here,
    once, for all languages"
- **Stacked** (two frames in one sentence, or several paragraphs opening
  with one): keep at most one per sentence, and open the paragraph with the
  claim itself.

### Hollow Intensifiers

Delete adjectives that assert quality without demonstrating it:
- "innovative approach" → describe what is new about it
- "rigorous analysis" → describe what makes it rigorous
- "rich discussion" → describe what the discussion covers

### Conclusion Recycling

If the conclusion paraphrases the abstract or introduction, replace recycled
content with:
1. A statement of what changed in your understanding (for empirical papers)
2. Genuine implications — what should the reader do or think differently?
3. Honest limitations and specific future directions (not "future work could
   explore many interesting questions")

---

## Step 3 — Rewrite Pass

Present all proposed rewrites in a single structured list before editing
any file:

```
## Proposed Rewrites

### 1. §2 ¶3 — Lexical tell: "delve"
**Before:** "We delve into the nuanced relationship between X and Y."
**After:** "We examine how X shapes Y across three conditions."
**Reason:** "Delve" is a high-frequency LLM tell; the revision adds specificity.

### 2. §1 ¶1 — Formulaic opener
**Before:** "In recent years, interest in X has grown significantly."
**After:** "X now accounts for 40% of Y, up from 12% in 2019 [citation]."
**Reason:** Opens with the specific fact rather than a generic growth claim.

[... continue for all issues ...]

---
Total issues found: N
```

After presenting the full list, ask:
> "Apply all N rewrites? Or do you want to review/skip specific ones first?"

Do not edit the file until the user approves.

---

## Step 4 — Apply Changes

Once approved, edit the file using the Edit tool, one change at a time. For
each edit, use the smallest possible `old_string` that uniquely identifies
the passage — do not replace entire paragraphs when only a phrase needs fixing.

If the user approved all changes: apply them sequentially, reporting each
as it is made.

If the user wants to skip specific ones: apply only the approved subset.

---

## Step 5 — Summary

Report:

```
## De-Slop Summary

- Issues found: N
- Rewrites applied: N
- Skipped: N (list with reasons)

### Changes Made
1. §2 ¶3: "delve into" → "examine" [lexical tell]
2. §1 ¶1: generic opener → specific statistic [formulaic opener]
[...]

### What Was Not Changed
[List skipped items and why, if any]
```

---

## Calibration Notes

### What de-slop does NOT change

- Technical hedging that is correct given the evidence ("we observe a trend
  that may reflect…" — appropriate if the evidence is ambiguous)
- Discipline-standard passive voice where convention requires it
- Appropriate transition words used sparingly and correctly
- Strong claims that are actually supported by the paper's evidence
- Contrasts that state a distinction the argument depends on

### Register awareness

For lecture notes and teaching materials: apply a lighter touch on hedging
and formality than for a journal paper. Clarity and directness matter more
than academic register.

For student-facing materials: prefer concrete examples over abstract claims.
If a section is all abstraction, flag it for a concrete example even if no
lexical slop is present.

---

## Relationship to Other Skills

- `/slop-audit`: investigates someone else's work; read-only. Run that first
  if you are unsure whether a document needs improvement.
- A reviewer prompt (e.g. a demanding-editor persona): evaluates argumentation,
  structure, and contribution at the paper level. De-slop is a complementary copy-editing pass.
