# Francis Bond: Voice Profile (descriptive)

What Francis actually does in his own academic prose, measured from his pre-LLM papers. It
complements `SKILL.md`, which says what he *recommends*. Use it to check whether a draft sounds like
him, not just whether it avoids generic AI tells. Extracted 2026-10-25 (scripts and cleaned text
were kept in a session scratchpad, not here).

## Corpus

Sole- or first-authored by Francis, written before 2023, final version where a directory held
drafts. Paths are relative to `~/papers`. Words = cleaned body text only: abstract and body kept;
LaTeX, comments, math, tables, figures, lists, numbered examples/IGT, verbatim/code, footnote text,
citations, bibliography and acknowledgements removed. Lists were dropped, so prose inside `itemize`
is not counted.

| Year | Venue | Source | Words | Median sent. |
|---|---|---|--:|--:|
| 2005 | MT Summit X | `Summit/05/final.tex` | 4,145 | 19.5 |
| 2006 | Lang. Res. & Eval. | `LRE/2006/hinoki-lre.tex` | 2,628 | 18 |
| 2008 | IWSLT | `IWSLT/2008/smt-para.tex` | 2,995 | 18 |
| 2008 | LREC | `LREC/2008/wn-clip.tex` (sole) | 1,595 | 17 |
| 2008 | TALIP (journal sub.) | `TALIP/cl-multi-gen.tex` | 5,028 | 17 |
| 2010 | Lang. Res. & Eval. | `LRE/2010/wn-ja.tex` | 3,483 | 18 |
| 2010 | Machine Translation | `MT/2010/deep-osmt.tex` | 5,222 | 19 |
| 2012 | GWC | `GWC/2012/wn-license.tex` | 2,443 | 20 |
| 2013 | ACL | `ACL/2013/wn-multi-ext.tex` | 4,885 | 19 |
| 2014 | GWC | `GWC/2014/wn-multi-ce.tex` | 3,659 | 20 |
| 2015 | ACL workshop | `ACL/2015/grm-eng-agile.tex` | 2,807 | 24 |
| 2015 | HPSG | `HPSG/2015/camera-poss.tex` | 2,444 | 18.5 |
| 2015 | LRE (journal sub., sole) | `LRE/2012/wn-multi.tex` | 7,003 | 17.5 |
| 2016 | GWC | `svn/wn-cili/main.tex` | 3,001 | 20 |
| 2018 | LREC | `LREC/2018/lrec-2018-epigraph.tex` | 1,792 | 19 |
| 2019 | GWC | `GWC/2019/gnwn/main.tex` | 2,070 | 18 |
| 2019 | GWC | `GWC/2019/gwc-wn-senti/main.tex` | 4,355 | 19 |
| 2019 | GWC | `GWC/2019/zipf/zipf-gwc.tex` | 3,184 | 20 |
| 2020 | LREC | `LREC/2020/omw/2020-lrec-omw.tex` | 3,630 | 22 |
| 2022 | LREC | `LREC/2022/Sensen/main.tex` | 4,283 | 20 |
| | **20 papers** | | **70,652** | **19** |

That is 3,446 sentences and 1,051 paragraphs.

**Caveats.** Most of these papers have coauthors who edited the text; Summit 2005 (Oepen et al.),
CILI 2016 (Vossen, McCrae, Fellbaum) and Zipf/sentiment 2019 (Wrocław coauthors) show the most
outside phrasing. Only `wn-clip` and `wn-multi` are sole-authored, and `wn-multi` is a draft with
FIXMEs. `GWC/2021/trans/main.tex` is a copy of `gnwn`, so `gnwn` was used. Left out on purpose:
`teachtag` 2021 (long student-written sections), `HPSG/2022` ltdb (text reused from Hashimoto et
al.), slides, posters and grant documents. The counts are regex heuristics: the passive rate is
rough and the sentence splitter is imperfect around inline lists. Citations were deleted before
counting, so the parenthesis counts are his own asides only.

## Sentence and paragraph length

| Measure | Value |
|---|--:|
| Sentence median / mean (words) | 19 / 20.5 |
| 10th / 25th / 75th / 90th percentile | 9 / 13 / 26 / 34 |
| SD of sentence length | 10.0 |
| Very short (< 8 words) | 4.8% |
| Long (>= 40 words) | 4.9% |
| Mean difference between adjacent sentences | 10 words |
| Paragraph median / mean (sentences) | 3 / 3.3 (10th-90th: 1-6) |
| One-sentence paragraphs | 18% (some are artefacts of removing lists/tables) |
| Paragraphs (>= 3 sentences) with all sentences within ±2 words of each other | 3% |
| Median within-paragraph spread (longest - shortest) | 16 words |

The medians are stable over 17 years (17-22 per paper). Later papers run slightly longer. Length
varies a lot from one sentence to the next: a 9-word sentence often sits beside a 30-word one.

## Punctuation (per 1,000 words)

| Mark | Rate | Notes |
|---|--:|---|
| Em-dash `---` | 0.95 | Spaced (` --- `) 52 times, unspaced 11. None at all in 8 of the 20 papers; clustered in a few (LRE 2010: 13, ACL 2015: 12). |
| En-dash as a dash | 0.42 | Plus 0.30 for numeric ranges |
| Semicolon | 2.0 | |
| Colon | 6.0 | Mostly before lists, examples and "two questions: (i)... (ii)" |
| Parentheses (own asides, citations excluded) | 13.8 | About 1 for every 3.5 sentences: abbreviations, glosses, counts, asides |
| Footnotes | 2.05 | About 7 per paper (counted before stripping; includes `\furl` URL footnotes) |
| *e.g.* / *i.e.* | 0.61 / 0.17 | Followed by a comma in about 45% of cases |
| *etc.* / *and so on* | 0.10 / 0.14 | |
| Question marks | 0.35 | Rare; some are research questions (*two questions: (i)...?*) |
| Contractions | 0.16 | Essentially never |

Spelling is mixed and mostly American, probably set by the venue or a coauthor: *-ize* 190, *-ise*
about 76 including false hits; *license* 150, *licence* 6; *labelled* 5, *labeled* 2; *colour/color*
6/8.

## Person and voice

| Measure | Value |
|---|--:|
| *we/our/us* | 19.7 per 1,000 words |
| Authorial *I/my/me* | about 0 (all 17 tokens are inside examples) |
| Sentences starting *We* | 11.7% |
| Sentences with a be + participle passive (rough) | 28.5% |
| *this paper* | 0.92 per 1,000 words (about 3 per paper) |
| *In this paper we...* | 22 times without a comma, 10 with one |

His commonest *we* + verb pairs: *we have* (103), *we can* (56), *we are* (54), *we will* (45), *we
also* (44), *we use* (41), *we show* (31), *we would* (24), *we look* (18), *we give* (18), *we
then* (16), *we discuss* (16), *we describe* (15). *We propose* (8) and *we believe* (4) are rare,
and *we argue* and *we claim* do not appear.

Passives are common, despite the guide. They appear in descriptions of methods and results (*are
shown in Table 1*, *was tagged*, *is linked*), not in the *It is shown that* frame, which does not
appear.

## Openings

**Introductions (first sentence, n = 20).** 11 open with a general fact, a definition or some
history of the field (*It is rare for languages to...*, *An epigraph is a quotation at...*, *Within
10 years of the release of Wordnet...*). 8 announce the paper (*In this paper we
describe/consider/answer/present...*, *This paper is motivated by...*, *The aim of this paper
is...*). 1 opens with a goal (*We wish to create a lexicon covering...*). None opens with a
literature review or a sweeping claim about the importance of the field. A roadmap paragraph (*In
Section 2 we...*) almost always comes near the end of the introduction.

**Sections (n = 267):** *The* 19%, *We* 15%, *In this section/paper* 12%, *This* 4.5%, *In order to*
3.7%. A section usually starts by saying what it does (*In this section we...*) or with *We* + verb.

**Ordinary paragraphs (n = 784):** *The* + topic noun 19%, *We* 11%, *There is/are* 3.6%, *Finally*
2.6%. 6% point at a table or figure in the first sentence (*The automatic evaluation results are
given in Table 1.*). These openers are plain topic sentences: they rarely start with a transition
word and never with a rhetorical question.

## Hedges, intensifiers, and words he avoids (counts in 70.7k words)

| Word | n | /1k | Word | n | /1k | Word | n | /1k |
|---|--:|--:|---|--:|--:|---|--:|--:|
| should | 112 | 1.5 | would | 104 | 1.4 | could | 73 | 1.0 |
| may | 60 | 0.8 | typically | 29 | 0.4 | appear(s) | 26 | 0.37 |
| generally | 25 | 0.35 | relatively | 22 | 0.3 | likely | 12 | 0.17 |
| seem(s/ed) | 12 | 0.17 | might | 7 | 0.1 | perhaps | 3 | 0.04 |
| very | 73 | 1.0 | just | 45 | 0.6 | rather | 29 | 0.4 |
| interesting(ly) | 26 | 0.37 | easily | 26 | 0.35 | clearly | 17 | 0.24 |
| quite | 17 | 0.24 | simply | 15 | 0.2 | unfortunately | 11 | 0.16 |
| really | 9 | 0.13 | certainly | 4 | 0.06 | obviously | 1 | 0.01 |

So he does use the guide's "banned" hedges and intensifiers, but at a low rate: *very* about once
every 47 sentences, *clearly/quite/simply* about once per paper. *Of course* (23, 0.33/1k) and
*Unfortunately* are his characteristic attitude markers.

**Words common in generic AI prose (whole corpus).** Zero occurrences of *delve, leverage(s/ing),
landscape, tapestry, realm, pivotal, showcase, underscore, foster, meticulous, intricate, nuanced,
multifaceted, streamline, empower, unlock, thereby, indeed, nonetheless, subsequently,* bare
*utilize*, or the phrases *it is worth noting*, *it is important to note*, *plays a crucial/key
role*, *in the realm of*, *to the best of our knowledge*, *it should be noted*. Only 1-3 each of
*moreover* (1) and *furthermore* (2), both only in the coauthor-heavy Summit and CILI papers,
*comprehensive* 1, *seamless* 1, *crucial(ly)* 3, *leveraged* 1, *a wide range of* 1, *in other
words* 1, *for instance* 1. Low: *additionally* 4, *notably* 5, *novel* 5, *significant(ly)* 15
(mostly statistical). *robust* (15) is a technical term (robust parsing/MT), not praise. Common:
*thus* 53 (0.75/1k, mostly mid-sentence) and *in order to* 46 (0.65/1k).

## Transitions (sentence-initial, % of all sentences)

**Favoured:** For example 2.0, However 1.7, Finally 1.5, Because 1.0, In addition 0.96, In this
paper 0.87, While 0.6, Further 0.6, In particular 0.5, Although 0.44, In general / Currently / First
0.4 each, Therefore 0.38, Of course / Similarly / Unfortunately 0.23-0.26.

**Rare or absent:** **But 0**, Indeed 0, So 0.17, Also 0.15, And 0.09, In contrast 0.09,
Furthermore 0.06, Secondly 0.06, Moreover 0.03, Additionally 0.03, Hence / Consequently 0.03 each.

Comma habits: *However,* nearly always takes a comma (57 of 61). *For example,* takes one 49 times
out of 59. *Finally, we* (16) is commoner than *Finally we* (7). *In addition* is split evenly with
and without a comma. Mid-sentence *but* is common (225 tokens, 158 of them *, but*), so his
contrasts go inside the sentence. Mid-sentence *, however,* occurs only twice.

## Characteristic phrasings (verbatim)

1. "In this paper we consider two questions." (TALIP 2008)
2. "It is rare for languages to have many freely available lexical semantic resources." (LRE 2010)
3. "In general, the freer the license, the more a wordnet appears to be used." (GWC 2012)
4. "Our first reaction was shock --- of course there are wordnets for French and Italian." (GWC
   2012)
5. "One is pedagogical --- it is useful to have pictures in learners' dictionaries." (LREC 2008)
6. "Of course, semantic transfer does not solve all the problems of machine translation." (MT 2010)
7. "In practice, adding a new language turned out to be difficult for two reasons." (GWC 2012)
8. "We find some encouragement in the success of Jim Breen's EDICT." (MT Summit 2005)
9. "We hope to find out." (MT Summit 2005)
10. "The more data there is, the better it should work." (TALIP 2008)
11. "Unfortunately, there are limits to how much bilingual data exists." (IWSLT 2008)
12. "This makes clip art more attractive than photos, although ideally we would like both." (LREC
    2008)

These show his habits: he counts things out loud (*two questions*, *two reasons*, *three main
differences*, *There are several...*); he uses *the X-er, the Y-er* comparisons; he admits limits
with *Of course* and *Unfortunately*; he writes plain Anglo-Saxon verbs (*find, look, give, take,
make*); he occasionally shows a personal reaction (*shock*, *encouragement*); and he states what he
wants (*we would like*, 14 times; *we hope*, 11).

## Conclusions

The heading is "Conclusion(s)" in about half the papers and "Discussion and Future Work" or
"Conclusion and Future Work" in the rest. Median length is about 230 words (range 42-1,080).

| Part | Pattern (of 19 with a conclusion) |
|---|---|
| First sentence | *We have created/surveyed/introduced/implemented...* 9; *In this paper we presented/described...* 4; *We presented* / *This paper presents* 2; a general claim 4 (*The aims of descriptive linguists and computational linguists are very similar*) |
| Body | Restates concrete numbers (*98% of the core classes*; *0.83, slightly below human (0.88)*) |
| Last thing | A contribution, finding or position about 9 (*"we aim to make substantive research possible for anyone"*, Summit 2005); future work about 5, often as a list (*"In future work, we will: (i)..."*, *"We have some ideas for future work:"*); a release statement about 4 (*"The data and code are released at URL under an open license (MIT)."*) |

Release and licence statements are a hallmark. There are no grand closing sentences (*paves the
way*, *opens new avenues*).

## Headings and structure

Added 2026-10-26 from the same 20 papers, counting uncommented sectioning commands in the main
`.tex` file (`\input` files not followed).

| Command | Total | Papers using it | Per 1,000 words* |
|---|--:|--:|--:|
| `\section` | 135 | 20 | 1.2 |
| `\subsection` | 130 | 19 | 1.2 |
| `\subsubsection` | 37 | 11 (17 of them in one long LRE draft) | 0.3 |
| `\paragraph` | 8 | 3 (MT 2010: 4, GWC 2012: 3, ACL 2015: 1) | 0.07 |

\*Per 1,000 words of raw source (about 108k words), not the cleaned word counts above.

He structures papers with sections and subsections and almost never with run-in `\paragraph`
headings: 17 of the 20 papers have none. Recent AI-assisted papers use far more: the Cygnet paper
(GWC 2027) has 3 `\paragraph` (about 0.6 per 1,000 words), and the LMF paper (GWC 2027) has 6 in
one section (about 1.1 per 1,000 words). Those six came in through an Overleaf sync, so whether a
coauthor or an assistant wrote them is not recorded.

## Titles

Source: every `\title{}` in non-slide `.tex` files under `~/papers` where Francis is an author,
1994-2026. After removing duplicates, drafts, notes, grant documents and garbled Japanese titles,
208 remain. **118 (57%) are first-authored.** Draft variants push up the descriptive share, because
the playful titles tend to be the final published ones.

| Type | All (208) | First-authored (118) | Before 2010 / 2010 on |
|---|--:|--:|--:|
| Plain descriptive | 88.5% | 88.1% | 91.8% / 84.7% |
| Pun or wordplay | 5.3% (11) | 6.8% (8) | 3.6% / 7.1% |
| Self-exemplifying | 3.8% (8) | 1.7% (2) | 1.8% / 6.1% |
| Allusion or quotation | 2.4% (5) | 3.4% (4) | 2.7% / 2.0% |

- **Puns and wordplay:** *Still Tagging an Aligned Japanese/English Corpus* (1996, a sequel title);
  *Anchoring Floating Quantifiers in Japanese-to-English MT* (1998); *High Precision Treebanking ---
  Blazing Useful Trees Using POS Information* (2004); *Toward An Epic Epigraph Graph* (2018);
  *Semantic Transformer --- Using Wordnet to Transform Texts* (2021); *Metonymy is more multilingual
  than metaphor* (2025); *The DELPH-IN Grammary* (2026). Not first-authored: *... Grafting Treebank
  Maintenance into the Grammar Revision Cycle* (2004).
- **Self-exemplifying:** *Making English Possessed Idioms Our Own* (2013); *Feeling our way to an
  analysis of English possessed idioms* (2015). Not first-authored: *Losing one's mind over meaning:
  Analysing possessive idioms* (2015); *Multiword Expressions: A Pain in the Neck for NLP* (2002);
  *Wow! What a useful extension! Introducing Non-Referential Concepts...* (2018); *Singlish Where
  Got Rules One?* (2022).
- **Allusions:** *Sense and Sentiment* (2022, Austen); *How much does wordnet cover? A close reading
  of The Adventures of the Speckled Band and Dancing Men* (2015); *Yet another classification of
  Numeral Classifiers* (2007, the "yet another" convention); *A Manifesto for Open Source Lexicons*
  (2002).
- **Descriptive (the norm):** *Linking and Extending an Open Multilingual Wordnet*; *A Survey of
  WordNets and their Licenses*; *Some Issues with Building a Multilingual Wordnet*. Recurring
  frames: *X through Y* (*Parsing/Disambiguation/Treebanking through Translation*), *Toward(s) X*,
  *Some Issues with X*, and *X in Japanese-to-English MT* in the 1990s.

**Shape.** 34 of the 208 titles (16%) have a subtitle after a colon or `---`. Half of the playful
titles (12 of 24) have one, and the playful part comes first: *Pun --- plain description*, or *Pun:
plain description*. Questions are rare (4): *How many senses should a word have?* One draft title
literally reads *Grammar Writing as Software Development --- Snappy subtitle here*.

**Verdict.** He is right that he likes puns and self-exemplifying titles, especially since 2010 and
for possessive idioms, but they are the exception (about 1 title in 9), not his default. The
self-exemplifying titles cluster on idioms and Singlish, where the phenomenon fits into a title.
Several of the best are on papers his students or coauthors led.

## Using this profile

1. **Sentence length.** His median is about 19 words; 10% of sentences are under 9 words and 10%
   over 34. A paragraph of three or more sentences that all fall within ±2 words of each other (3%
   of his) is unlike him, and so is a draft whose median is outside 15-24.
2. **Paragraphs.** Usually 2-5 sentences (median 3). Each opens with a plain topic sentence (*The* +
   noun, *We* + verb, *There are*), not a transition word.
3. **Banned transitions.** He essentially never uses *Moreover*, *Furthermore*, *Additionally*,
   *Indeed*, *Notably* or *Consequently* at the start of a sentence (each under 0.1% of sentences),
   and never *it is worth noting*, *delve*, *leverage*, *landscape*, *crucial*, *pivotal* or
   *comprehensive*. Flag any of these. Use *In addition*, *Further*, *Also* or nothing instead.
4. **No sentence-initial *But*** (0 in 3,446 sentences). His contrasts go inside the sentence with
   *, but* or open with *However,* (1.7% of sentences, nearly always with a comma). More than one
   *However* per 30 sentences is too many.
5. **Dashes and punctuation.** Em-dashes about 1 per 1,000 words (spaced `---`), and many of his
   papers have none. More than 3 per 1,000 words is AI-like. Semicolons about 2 and colons about 6
   per 1,000 words. Parentheses are frequent (about 14 per 1,000 words), so asides belong in
   parentheses rather than in dashes.
6. ***We*, not *I*.** *We* about 20 per 1,000 words; about 12% of sentences start with *We*.
   No authorial *I*, even in sole-authored papers. Passives are fine for method and results
   (about 28% of sentences).
7. **Hedges and intensifiers.** Modals *should/would/could/may* run at 0.8-1.5 per 1,000 words and
   *very* at about 1; *perhaps* and *might* hardly ever. More than one *clearly/simply/quite* per
   page is not him. *Of course* and *Unfortunately* are acceptable, and they are the usual way he
   concedes a limitation.
8. **Introduction.** Opens with a concrete fact, definition or gap, or with *In this paper we...*
   (usually no comma). End it with a roadmap paragraph. No sweeping claims about how important the
   field is.
9. **Conclusion.** Open with *We have [created/shown/...]* and restate the key numbers. Then either
   say where the data and code are released and under which licence, or list future work. Never use
   a grand closing line (*paves the way*).
10. **Headings.** Use `\section` and `\subsection`, and `\subsubsection` only in long papers.
    He almost never uses run-in `\paragraph` headings (8 in 20 papers; 17 papers have none), so
    don't add them. Where a draft has a run of them, propose subsections or plain topic sentences
    instead. Two or more `\paragraph` in a short paper is unlike him.
11. **Titles.** The default is plain and descriptive. When a title can be playful, use the *Pun ---
    plain description* shape, and prefer a title that exemplifies its phenomenon (an idiom paper
    titled with an idiom). Offer a pun as one option, alongside a plain alternative.

