# Profile template

Section order for `<genre>-voice-profile.md`. Drop sections that do not apply
to the genre; keep **Corpus** first and **Using this profile** last. Tables
for numbers, short paragraphs for interpretation.

```markdown
# <Name>: <Genre> Voice Profile (descriptive)

What <Name> actually does in <genre>, measured from <n> of their own
<documents> written before <cutoff>. Companion profiles: <list>. Built
<date> with the voice-profile skill; the corpus and scripts' output stayed
in a working directory, not here.

## Corpus
Selection rule (authorship, dates, genre); what was dropped and why
(near-duplicates, coauthor-heavy, wrong genre, series cap); a table of
documents (year, kind, words) unless the genre is private, in which case
give counts by type and year only. Caveats: small corpus, coauthors,
heuristic counts.

## Length
Prose: sentence median/mean, percentiles, SD, short and long shares,
adjacent difference; paragraph length, one-sentence and uniform
paragraphs. Slides: frames per deck, words per frame, bullets per frame,
words per bullet, nesting. Letters/emails: words and paragraphs by type.

## Punctuation (per 1,000 words)
Em-dash (spaced or not), en-dash, semicolon, colon, parentheses, question
and exclamation marks, e.g./i.e./etc., contractions. Spelling choices.

## Person and voice
we / I / you rates, sentences starting with each, passive share, the
commonest *we*/*I* + verb pairs.

## Openings
Document, section and paragraph openers, with counts and examples.

## Hedges, intensifiers and words they avoid
Table of hedges and intensifiers with rates; the generic-AI word list with
the zeros spelled out; contrast frames.

## Transitions
Favoured and rare sentence-initial transitions (% of sentences), comma
habits, mid-sentence *but* / *however*.

## <Genre-specific sections>
Papers: Conclusions; Headings and structure; Titles.
Slides: Frame titles; Visual devices (emphasis, overlays, columns,
blocks); Openings and closings of decks.
Letters: Structure (salutation, opener, self-introduction, evidence,
closing, sign-off); Strength of recommendation; Weaknesses and limits.
Emails: Greeting and sign-off; length; how requests are made.

## Characteristic phrasings (verbatim)
8-12 numbered sentences with year, anonymised where needed, then one
paragraph naming the habits they show.

## Where practice differs from <their style guide>   (optional)

## Using this profile
8-12 numbered rules for checking a draft: habit + number + what to flag.
Cover length, paragraphing, transitions to flag, dash and punctuation
rates, person, hedges and intensifiers, openings, closings, genre
specifics, and the explicit never-used word list.
```

## Index template (`README.md`)

```markdown
# <Name>: Voice Profiles

Descriptive profiles of <Name>'s own writing before <cutoff>, one per
genre. Use the one that matches the draft; use the shared habits for
anything else.

| Genre | Profile | Use for | Corpus |
|---|---|---|---|
| Papers | `paper-voice-profile.md` | articles, chapters, reports | 20 papers, 71k words |
| Slides | `slides-voice-profile.md` | Beamer or PowerPoint decks | 28 decks, 539 frames |
| Letters | `letter-voice-profile.md` | reference and support letters | 82 letters |

## Shared habits (all genres)
- Never used in any genre: ...
- Spelling: ...
- Punctuation that holds everywhere: ...

## How the genres differ
<cross-genre table from measure.py --compare>, then one sentence per real
difference (e.g. *I* is absent from papers but normal on slides and in
letters).
```
