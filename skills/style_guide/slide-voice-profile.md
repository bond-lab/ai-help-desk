# Francis Bond: Slide Voice Profile (descriptive)

What Francis actually does on his own Beamer slides, measured from his pre-LLM decks. It is a
companion to `voice-profile.md` (paper prose). `SKILL.md` §III says what he *recommends* for
presentations, and this file says what he *does*. Where the two differ, the differences are listed
near the end. Extracted 2026-10-26. The scripts (a Beamer frame/bullet parser plus a spaCy-based
analysis) and the intermediate data were kept in a session scratchpad, not here.

## Corpus

Beamer decks (`\documentclass{beamer}`) where Francis is the sole or first-listed author, dated
before 2023 from the path, `\date{}` or venue. Paths are relative to `~/papers`.

- **Deduplication.** Many talks reuse frames from earlier ones. Seven decks were dropped because
  more than half of their frames recur almost unchanged in a later deck: `poss-idm` 2015, GWC 2016
  CILI, LREC 2016 wn-senti, FOSSASIA 2016, ALOR 2016, the GlobaLex 2018 OMW keynote, and LREC 2022
  Sensen (superseded by its Wrocław 2022 expansion). In the decks that remain, a frame was dropped
  if its 3-word shingles overlapped 80% or more with a frame in a later deck. The *Dup* column
  counts these.
- **Series cap.** The yearly NTU-lab updates to DELPH-IN form a series, so it is capped at 3
  (2016, 2019, 2022).
- **Quoted material.** Twelve frames that are mostly quoted or generated text were left out: lists
  of generated paraphrases, student and reviewer feedback, a quoted licence text, and a quoted
  literary passage.
- **Course lectures.** His pre-2023 course lectures at NTU (HG8011, HG2051, Language and the
  Computer) were written in `foils`, not Beamer. The only pre-2023 Beamer lectures are the two
  2022 Palacký introductory lectures.
- **Words.** Words are counted after stripping LaTeX, math, IGT (`exe`/`xlist`/`\gll`), AVMs,
  TikZ, verbatim/code and table cells. Table cells are counted separately: 3.6k words.

| Year | Kind | Source | Frames | Words | Dup |
|---|---|---|--:|--:|--:|
| 2009 | workshop talk (J/K NLP) | `Talks/2009/KHU/egad.tex` | 28 | 665 | 0 |
| 2012 | workshop talk (DELPH-IN) | `Talks/2012/DELPH-IN/slides.tex` | 16 | 291 | 0 |
| 2015 | invited seminar (NTU TGIF) | `Talks/2015/NTU/tgif-poss.tex` | 27 | 1,155 | 1 |
| 2016 | project update (DELPH-IN) | `Talks/2016/DELPHIN/ntu-update.tex` | 9 | 463 | 0 |
| 2016 | internal (grantsmanship) | `svn/cradle-grantmanship-trf/main.tex` | 7 | 540 | 3 |
| 2017 | invited talk (Cambridge) | `Talks/2017/Cambridge/tutoring.tex` | 28 | 1,442 | 1 |
| 2017 | conference (NUS TEL) | `Talks/2017/NUS-TEL/2017-tel-ebc.tex` | 12 | 707 | 0 |
| 2017 | conference panel (LDK) | `Talks/2017/LDK/cfwn-fcb.tex` | 14 | 702 | 0 |
| 2018 | conference (LREC) | `LREC/2018/lrec-epigraph-slides.tex` | 21 | 731 | 0 |
| 2018 | workshop (LDL) | `LDK/2018/ldl-teaching-tagging.tex` | 33 | 1,847 | 0 |
| 2018 | invited talk (TUFS) | `Talks/2018/TUFS/goi.tex` | 19 | 534 | 6 |
| 2018 | internal (DH cluster) | `LREC/2018/dh_cluster.tex` | 14 | 498 | 0 |
| 2018 | invited talk (Olinco) | `Olinco/ml-ambiguity-slides.tex` | 22 | 1,126 | 0 |
| 2019 | conference (GWC) | `GWC/2019/gnwn/slides.tex` | 13 | 592 | 0 |
| 2019 | conference (GWC) | `GWC/2019/gwc-wn-senti/slides.tex` | 15 | 700 | 4 |
| 2019 | conference (GWC) | `GWC/2019/zipf/slides.tex` | 30 | 561 | 0 |
| 2019 | invited talk (Alibaba) | `Talks/2019/AliBaba/hpsg-isf.tex` | 60 | 2,037 | 1 |
| 2019 | invited talk (Wrocław UT) | `Talks/2019/WUT/nlp-big-data.tex` | 22 | 1,344 | 2 |
| 2019 | project update (DELPH-IN) | `Talks/2019/DELPH-IN/ntu-update.tex` | 5 | 376 | 0 |
| 2019 | internal (NTU data sharing) | `Talks/2019/NTU-Sharing/NTU-OMW.tex` | 19 | 683 | 2 |
| 2021 | seminar (Dagstuhl UNLID) | `Talks/2021/UNLID/synsem-fcb.tex` | 4 | 306 | 0 |
| 2022 | invited talk (Tokyo) | `Talks/2022/Tokyo/omw.tex` | 64 | 2,925 | 12 |
| 2022 | conference (HPSG) | `HPSG/2022/2022-hpsg-ltdb-slides.tex` | 14 | 1,018 | 0 |
| 2022 | invited talk (Wrocław) | `Talks/2022/Wroclaw/sense-sentiment.tex` | 27 | 1,293 | 0 |
| 2022 | project update (DELPH-IN) | `Talks/2022/DELPH-IN/ntu-update-2022.tex` | 4 | 237 | 0 |
| 2022 | public talk (NLB, MT and AI) | `Talks/2022/NLB-AI/2022-nlb-mt-ai.tex` | 8 | 563 | 0 |
| 2022 | lecture (Palacký intro) | `UPOL/Intro/model-meaning.tex` | 17 | 925 | 2 |
| 2022 | lecture (Palacký intro) | `UPOL/Intro/extra-proof.tex` | 10 | 741 | 0 |
| | **28 decks, 2009-2022** | | **562** | **25,002** | |

The cleaned frames contain 2,581 bullets.

**Caveats.**

- Most decks have coauthors in `\author`, but the slides are usually his own. The 2012 DELPH-IN
  deck and the GWC 2019 Zipf deck have the most coauthor material.
- He comments out old frames instead of deleting them. Only uncommented frames were counted, so a
  file can look much larger than the talk.
- The counts are regex heuristics plus spaCy (`en_core_web_sm`) for the sentence/fragment and
  imperative tags. Treat them as rough to ±3 points.
- Linguistic examples outside IGT environments (e.g. *I scratch my head*) are still in the
  counts. They inflate *I* and the full-sentence rate a little.
- There are only 7 conference decks; most of the corpus is invited talks and updates.

## Size and density

| Measure | Value |
|---|--:|
| Frames per deck (median; range) | 16.5 (4-64); conference talks 12-30 |
| Words per deck (median) | about 700 |
| Words per frame (median / mean) | 43 / 45; 90th pct 85 |
| Frames with no prose at all (figure, table, AVM or example only) | 67 (12%) |
| Deck means of words per frame | 18-77; half the decks fall between 36 and 59 |
| Bullets per frame (all frames, median / mean) | 4 / 4.7 |
| Bullets per frame (frames that have a list) | median 6, mean 6.7, 90th pct 11, max 29 |
| Frames with no list | 31% |

His frames are fairly full. About 45 words in six bullets is typical, and a frame of 10 or more
bullets is not unusual (10% of frames with lists).

## Bullets

| Measure | Value |
|---|--:|
| Words per bullet: median / mean | **7** / 8.5 |
| 10th / 25th / 75th / 90th pct | 2 / 4 / 11 / 17 |
| Bullets over 15 words / over 20 words | 12% / 5% |
| Deck medians of words per bullet | 5-12 (most 5-8) |
| Nesting: level 1 / 2 / 3 | 57% / 40% / 3.5% |
| Frames whose deepest level is 1 / 2 / 3 | 155 / 207 / 27 (none deeper) |
| Full sentences (finite verb + subject) vs fragments | 29% / 71% |
| Full sentences by level (1 / 2 / 3) | 33% / 24% / 19% |
| Capitalised first word | 79% |
| Terminal punctuation | none 69%, `)` 17%, `.` 6%, `?` 2.6%, `…` 2.3%, `:` 2.1%, `!` 1.3% |
| Full-sentence bullets ending in a full stop | 12% |
| Imperative bullets (spaCy) | about 8% (*Add, Use, Identify, Look, Include, Write, Find, Make, Ask, Check*) |
| Bullets opening with *So / But / And / Or* | 2.5% (*So we go on to look in a corpus*) |

He writes fragment bullets that usually start with a capital letter and have **no final full
stop**. That holds even for full sentences: 88% of his sentence bullets have no full stop.

Second-level bullets are very common, used in 40% of bullets and in half the frames. Third-level
bullets are rare, and there is never a fourth level. Sub-bullets are shorter than top-level
bullets (7.0 vs 9.7 words).

A bullet often ends with a parenthesis (17%) that holds a gloss, count, example, language list or
source: *Dictionary definitions (en, ja, zh)*, *Found 6,129 examples (0.17: one in 574
sentences)*, *70 morphological rules (inflection and derivation)*, *The data and code are released
under an open licence at URL (MIT)*.

The commonest first words of bullets are *The* (107), *We* (101), *I* (38), *This* (38), *A*
(33), *It* (27), language names (*Japanese, English, Chinese*), *How* (21), *More*, *If*, *Some*.

`itemize` dominates: 829 lists against 16 `enumerate` and 1 `description`.

## Frame titles

| Measure | Value |
|---|--:|
| Titled frames | 547 of 562 (15 untitled: title-like closers, plots) |
| Length median / mean (words) | **3** / 3.2; 10th-90th pct 1-6 |
| One-word titles | 22% (*Ambiguity, Usage, Thanks, Representation, Vader*) |
| Case, where decidable (n = 411) | Title Case 57%, sentence case 30%, mixed 13% |
| Questions | 42 (7.7%) |
| Colon (*Topic: subtopic*) | 48 (8.8%) |
| Em-dash | 9 (*Why Open? --- Not just the warm inner glow*) |
| Ending in a full stop | 0 |
| Ending in `!` | 1 (*Data! Data! Data!*) |

- **Case.** He mostly uses Title Case (*Grammar Engineering Spiral*, *Authors Play with
  Epigraphs*) but is not consistent: *The cross-lingual crossword (hints)*, *Trans-european
  Influence*.
- **Question titles** come in his *Wh-* forms: *Why HPSG?*, *Why Open?*, *Why Wordnet?*, *What
  makes a good model?*, *What do we want?*, *Where do we fit in?*, *How did we do it?*, *Can we link
  concepts?*, and **Where do we go from here?** (recurring). Also *So What?* before *Future Work* in
  GWC 2019.
- **Colon titles** are mostly running labels: *Methodology: Corpora*, *Results: Predictive power*,
  *Our Focus: Chinese Learners (English natives)*, *The solution: an InterLingual Index (ILI)*.
- **Stock titles** are frequent: *Results* 11, *Overview* 7-8, *References/Bibliography* 12,
  *Acknowledg(e)ments* 10, *Conclusion(s)* 9, *Introduction* 8, *Summary* 7, *Future Work* 6
  (+*ToDo* 3), *Thanks* 6, *Outline* 3 (as a first frame it is commoner, see below). He never uses
  *Roadmap*, *Key Takeaways* or *Questions?*. *Motivation* and *Background* appear twice each.
- **Repeated titles** within a deck are fine: two frames called *Digital Humanities*, *Why Open?*,
  or *Zipf's meaning-frequency law* in a row, sometimes numbered (*Moses errors 1, 2, 3*).
- **Literary titles.** Sherlock Holmes allusions appear in Holmes-corpus talks (*Data! Data!
  Data!*, *The Adventure of the Readable Texts*). The NLB 2022 public talk titles every frame with
  a book title and ends by asking *Did you spot the pattern in my slides?*

## Punctuation (per 1,000 words)

| Mark | Slides | Papers (voice-profile.md) |
|---|--:|--:|
| Em-dash `---` | 2.4 (60 in total; in 22 of 28 decks, at most 8 per deck) | 0.95 |
| En-dash as a dash | 0.44 (plus 0.44 numeric ranges) | 0.42 |
| Colon | 15.8 | 6.0 |
| Semicolon | 3.2 | 2.0 |
| Opening parenthesis | 30 | 13.8 |
| `\ldots` / … | 4.0 | - |
| Question mark | 4.3 | 0.35 |
| Exclamation mark | 2.0 | ~0 |
| Arrows (`$\rightarrow$`, `\To`, `\ra`, →) in prose | 1.7 | - |
| *e.g.* / *i.e.* / *etc.* | 0.76 / 0.04 / 0.16 | 0.61 / 0.17 / 0.10 |

- **Colons** are labels inside bullets (*Parser: …*, *Problem: …*, *Japanese: politeness,
  evidentiality*) and lead-ins to sub-lists (*This gives us:*, *So far, we have:*).
- **Parentheses** are the main aside device, at twice the paper rate.
- **Em-dashes** are used on slides to join a label to a comment (*Wordnets: … --- bug fixes, minor
  enhancements*, *I wrote many converters --- many checks*). They are spaced `---`, as in his papers.
- ***etc.*** is replaced by a trailing `\ldots` (*Visitors/Interns: …*, *Maybe a talk series,
  blogs, tutorials, …*).
- **Exclamation marks** carry real enthusiasm about news or findings (*PWN had a loop!*, *This is
  our debut presentation!*, *Come and visit us in beautiful Olomouc!*, *Actually look at your
  data!*).

## Person and voice

| Measure | Count | Per 1,000 words |
|---|--:|--:|
| *we/our/us* | 376 | 15.0 (papers 19.7) |
| *I/my/me* | 136 | 5.5 (papers ~0) |
| *you/your* | 88 | 3.5 |
| *let's* | 0 | 0 |

- **Slides use authorial *I*, papers never do.** About two thirds of the *I/my/me* tokens are his
  own: self-introductions (*I head the NTU Computational Linguistics Laboratory*, *I worked at NTT
  in Japan on Machine Translation*), teaching (*I teach semantics and pragmatics*), opinion (*In my
  personal opinion, Restricting access to information about human language … is immoral.*) and
  asides (*Mostly done by me on weekends*, *Most people (me included) can't*). The rest are
  inside linguistic examples.
- ***We*** is the default for the work itself: *We want …* (15), *We need …* (10), *We would like
  …* (5). He does not write *we hope* on slides, although his papers do.
- ***You*** addresses the audience directly (*If you practice incorrectly, you reinforce
  errors*, *Did you spot the pattern in my slides?*).
- **Imperatives** (about 8% of bullets) are advice and to-do items (*Tailor your application to
  the requirements of the call*, *Use CILI for open class words*, *Add illustrations*).

## Hedges, intensifiers and AI-tell words (25.0k words)

| Word | n | /1k | Word | n | /1k | Word | n | /1k |
|---|--:|--:|---|--:|--:|---|--:|--:|
| should | 54 | 2.2 | so | 57 | 2.3 | also | 39 | 1.6 |
| only | 33 | 1.3 | very | 31 | 1.2 | hard | 26 | 1.0 |
| good | 23 | 0.9 | just | 21 | 0.8 | still | 18 | 0.7 |
| would | 16 | 0.6 | may | 15 | 0.6 | could | 14 | 0.6 |
| interesting | 12 | 0.5 | easy | 11 | 0.4 | typically | 9 | 0.4 |
| useful | 9 | 0.4 | easily | 9 | 0.4 | really | 7 | 0.3 |
| great / nice | 7 / 7 | 0.3 | quite | 5 | 0.2 | probably / actually | 4 / 5 | 0.2 |
| perhaps / might / clearly / simply / rather | 1 each | 0.04 | | | | | | |

- ***should*** is mostly normative (*Research should be open in principle*, *Problems should be
  neither too hard or too easy*), not a hedge.
- **Plain evaluatives** (*hard, easy, good, great, nice, interesting, useful*) are commoner than
  on paper. *It is hard to …* is a stock bullet (*It is hard to get money to maintain wordnets*).
- ***Of course*** occurs only 3 times.

**AI-tell words.** None of *delve, crucial, pivotal, comprehensive, seamless(ly), landscape,
tapestry, realm, showcase, underscore, foster, meticulous, intricate, nuanced, multifaceted,
streamline, empower, unlock, moreover, furthermore, additionally, notably, significant, thereby,
indeed, nonetheless, subsequently, utilize, holistic, transformative, innovative, harness,
elevate, navigate, ensure, vital, paradigm, synergy* occurs (synergy appears only in a section
name). The rare hits are:

- *leverage* 1: *we wanted to leverage existing work*.
- *crucially* 1: *Crucially also linked to the same concepts*.
- *essential* 5, used plainly: *Precise, timely feedback is essential*, *this is slow, but
  essential*.
- *key* 2.
- *journey* 1.
- *robust* 13, a technical term.
- *novel* 4.

## Contrast and punchlines

- **Contrast lines are rare.** *not X but Y* appears in 8 frames (1.4%), *X, not Y* in 3,
  *rather than* in 1 and *instead (of)* in 3. When contrast does appear it is a concession about a
  limit: *Not perfect, but suitable for sense tagging*, *not complete, but getting there*, *Not
  the most efficient way to annotate text, but you get a good result in the end*.
- **No framed antitheses.** He does not use the slogan-style *It's not X, it's Y* at all.
- **Punchline lines are rare too.** Only about 25 of the 389 list frames (6%) have any text after
  the last list, and most of those are sources or footnotes (*Images from Wikipedia: …*). Real
  takeaway lines number about 6:
  - *How can we build this efficiently? A language engineering problem* (2009)
  - *Our models are normally imperfect: we aim for iteratively improved approximations* (2019)
  - *Language only hints at meaning* (2022)
  - *Sadly, no one site has given us what we want, so like many before us, we ended up producing
    our own.* (2018)
- **Takeaways sit inside the list.** Where a frame has a slogan, it is usually a bullet: *Wordnets
  are the trusted source!*, *Restrictive licenses are restrictive*, *More data is better data* (a
  title).

## Visual devices

| Device | Frames using it (of 562) |
|---|--:|
| Any overlay (`\pause`, `<n->`, `\only`, `\uncover`, `\onslide`) | **1** (an animated demo session, TEL 2017) |
| `\textbf` | 59 (10.5%) |
| `\textit` (mostly cited forms, not emphasis) | 52 (9%) |
| `\txx` (bold blue, his own macro) | 45 (8%) |
| `\ul` / underline | 30 (5%) |
| colour commands (`\textcolor`, `\bl`, `\rd`, …) | 20 (3.6%) |
| `\emph` | 8 (1.4%) |
| `\alert` | 0 |
| any emphasis at all | 154 (27%) |
| `block` / `exampleblock` / `alertblock` | 13 / 0 / 0 |
| `columns` | 0 |
| Images (`\includegraphics`) | 52 frames (9%); 0-11 per deck, median 1 |
| Tables | 85 frames (15%) |
| IGT examples / AVMs | 40 / 40 frames |
| Inline citations (`\cite`) | 51 frames (9%) |
| URLs (`\url`, `\href`) | 54 frames (10%) |

- **No overlays.** He builds nothing incrementally: every frame appears all at once.
- **Light emphasis.** Emphasis is bold, blue bold (`\txx`) or underline on a key term, in about a
  quarter of frames, and never `\alert`.
- **Layout.** Layout is a full-width itemize. Content goes in boxes (blocks) or two columns
  rarely or never.
- **Evidence.** Evidence comes as tables, linguistic examples, AVMs and the occasional plot, with
  a citation or URL in the bullet.

## Openings

The first content frame after the title page (n = 28):

| Opening | Decks |
|---|--:|
| *Outline* or *Overview* (a typed list of topics) | 14 |
| *Introduction* (usually the claim or the problem in bullets: *We present a database of epigraphs …*) | 5 |
| A question title (*What do we want?*, *How can Technology Enhance Language Learning?*, *Why HPSG?*) | 3 |
| *Background* / *Self Introduction* (a short CV in bullets) | 4 |
| Straight into the topic (*Digital Humanities*, *Pattern Recognition*) | 2 |

- **Outlines are typed by hand.** The *Outline* frame is usually a list of bullets, not
  `\tableofcontents` (only 7 decks have a TOC frame).
- **No roadmap hook.** No pre-2023 deck uses an `\AtBeginSection` roadmap. Only 10 of 28 use
  `\section` at all.
- **Motivation comes early.** It sits inside the first two or three frames as *Why X?*, *What do
  we want?* or *Goals*, not as a frame titled *Motivation* (2 decks).
- **Invited talks start with himself.** They often open with a self-introduction or lab
  introduction (*I head …*, *I worked at NTT …*).

## Closings

The last frames, ignoring *References/Bibliography*:

- **Thanks or acknowledgements come last** in 16 of 28 decks (*Thanks*, *Thank you*, *Thanks and
  more*, *Acknowledg(e)ments* with grant numbers, *Thank you for your attention*). There is never
  a *Questions?* frame.
- **References or a bibliography** follow in 12 decks, usually conference and invited talks.
- **Conclusions/Summary** frames appear in 10 decks. They restate what was built and its numbers:
  *We have created a new sense-based sentiment lexicon …*, *The Egad system allows us to: …*, *We
  presented annotation for sentiment at the lexical level …*. Summaries reuse whole bullets
  across talks (*We are developing a system that will make it possible for the computer to drill
  students and give feedback*).
- **Future work** (*Future Work*, *ToDo*, *Where do we go from here?*, *Applications and Future
  Work*) appears near the end in 11 decks. It comes **before** the conclusion in 5 (Egad, GWC
  senti, WUT, HPSG 2022, TEL) but is the **last content frame** in 5 (LREC epigraph, GWC gnwn,
  Alibaba HPSG, Wrocław 2022, NTU sharing).
- **Invitations** close the internal and community talks: *Please Join in*, *Please drop by
  anytime!*, *Come and visit us in beautiful Olomouc!*, *Welcome to GWC 2018*, and *Members*
  lists in lab updates.
- **Release statements** recur: *The data and code are released under an open licence at URL
  (MIT)*, *Grammar, demo, testsets and results are available online URL*.

## Characteristic phrasings (verbatim)

1. "Restrictive licenses are restrictive" (LDK 2017)
2. "Wordnets are the trusted source!" (GWC 2019, gnwn)
3. "More data is better data" (frame title, WUT 2019)
4. "Actually look at your data!" (WUT 2019)
5. "Our models are normally imperfect: we aim for iteratively improved approximations" (Alibaba
   2019)
6. "Language only hints at meaning" (Palacký 2022)
7. "Where do we go from here?" (frame title, Alibaba 2019; NTU 2019; Tokyo 2022)
8. "Why Open? --- Not just the warm inner glow" (frame title, NTU sharing 2019)
9. "Mostly done by me on weekends, some help from Lars Nygaard, John McCrae and of course the
   individual projects." (Tokyo 2022)
10. "Sadly, no one site has given us what we want, so like many before us, we ended up producing
    our own." (LDL 2018)
11. "Not perfect, but suitable for sense tagging" (Olinco 2018)
12. "It is hard to get money to maintain wordnets" (LDK 2017)
13. "Every new wordnet makes the network much richer" (NTU 2019; Tokyo 2022)
14. "The students noticed things in their reports that I missed!" (LDL 2018)
15. "So we must have human translators, if only to train their AI overlords!" (NLB 2022)
16. "Most people (me included) can't" (Alibaba 2019)
17. "So What?" (frame title before *Future Work*, GWC 2019)
18. "Data! Data! Data!" (frame title, Holmes-corpus talks)
19. "Tailor your application to the requirements of the call" (grantsmanship 2016)
20. "In my personal opinion, Restricting access to information about human language, the great
    achievement of our species, is immoral." (TUFS 2018)

These show his habits:

- tautology and repetition used as wit (*restrictive licenses are restrictive*, *more data is
  better data*);
- a plain admission of limits (*Not perfect, but …*, *still an unsolved problem*);
- credit to named people (students, interns, colleagues), with personal asides in parentheses;
- literary allusion when the corpus is literary;
- strong opinions on openness, stated in the first person.

## Where practice differs from SKILL.md §III

| SKILL.md §III says | What his pre-2023 decks do |
|---|---|
| "Incremental revelation with overlays: setup → problem → solution" | Overlays appear in 1 frame of 562. He shows the whole frame at once. |
| "Roadmap slide early; return to it between sections" | Half the decks open with a hand-typed *Outline/Overview*, but none returns to it between sections. There is no `\AtBeginSection` hook before 2023 (the template now has one), and 18 of 28 decks have no `\section` at all. The title is never *Roadmap*. |
| "Color sparingly (blue or red for key points)" | Matches: colour or `\txx` in about 11% of frames and `\alert` never. Emphasis of any kind appears in about 27% of frames. |
| "2-3 levels of bullets maximum" | Matches: never more than 3, and level 3 is only 3.5% of bullets. Level 2 is very common (40%). |
| "'Key Takeaway' slide after complex sections: 1-2 sentences in large font" | No such frames. Takeaways are bullets or a rare closing line (about 1% of frames). |
| "'What We Did' slide … link back to motivation" | *Conclusions/Summary* in 10 of 28 decks, as restated achievements in bullets. Usually there is no explicit callback to the opening question. |
| "What Should Researchers Do?": actionable recommendations | Only in advice talks (grantsmanship *General Advice*, *Actually look at your data!*). Otherwise he gives release URLs and invitations to join. |
| "End with contributions, not future work" | Mixed. Future work is the last content frame in 5 decks, and in 5 more it comes just before the conclusion. The literal last frame is usually *Thanks/Acknowledgements* (16) or *References*. |
| "Side-by-side comparison tables … include confidence intervals" | Tables in 15% of frames. Confidence intervals do not appear. |
| "Dedicate 3-4 slides to a worked running example" | Often true in research talks (the synset for 虎, *Abigail* paraphrases, the 頭を掻いた example), but not in updates or invited overviews. |

## Using this profile

**Going forward (Francis, 2026-10-26):** the lack of overlays and section roadmaps comes from
years of writing slides in `foils`, which supported neither. He wants to use both more from now
on, so rules 6 and 12 are not reasons to remove overlays or the `\AtBeginSection` roadmap from
`template-beamer.tex`. For those, follow `SKILL.md` §III.

1. **Bullet length.** His median is 7 words per bullet (10th-90th pct 2-17), and only 5% of
   bullets exceed 20 words. A deck whose median bullet is over 10 words, or with more than 10% of
   bullets over 20 words, is unlike him.
2. **Fragments without full stops.** About 70% of his bullets are fragments, and 94% of all
   bullets (88% even of full sentences) have no final full stop. A deck where most bullets are
   full sentences ending in `.` is not his style. Capitalise the first word (79%).
3. **Frame density.** Typical frame: about 45 words, 4-6 bullets, two levels. Frames run from
   0 (figure or table only) to about 85 words (90th pct). He does not use nearly empty
   "one big sentence" frames, except for a closing line or a quotation.
4. **Nesting.** Use second-level bullets freely (40% of his bullets) and third-level rarely (under
   5%). Never use four levels.
5. **Titles.** Short (median 3 words; 90% are 6 or fewer), mostly Title Case, never ending in a
   full stop. About 1 title in 13 is a question (*Why X?*, *What do we want?*, *Where do we go from
   here?*). Titles longer than 8 words, or many titles that are full declarative sentences, are
   unlike him.
6. **Overlays (past practice only).** He used `\pause`/`<n->` in 1 of 562 frames, a legacy of
   `foils`. Do not flag overlays: he wants to use them more (see the note above).
7. **Emphasis and boxes.** At most one emphasised term per frame, in about a quarter of frames:
   `\txx`, `\textbf` or `\ul`, never `\alert`. Blocks appear in about 2% of frames, columns in
   none, and `exampleblock`/`alertblock` never.
8. **Punctuation.** Colons as labels (about 16 per 1,000 words) and parenthetical glosses (about
   30 per 1,000; 17% of bullets end in `)`) are normal. Em-dashes run at about 2.4 per 1,000 words
   and at most 8 in a deck, so more than 5 per 1,000 words is AI-like. A trailing `\ldots` replaces
   *etc.* One or two genuine `!` per deck is normal.
9. **Person.** Use *we* for the work (about 15 per 1,000 words). Authorial *I* is fine on slides
   (self-introduction, opinion, credit), unlike in his papers. Address the audience as *you*
   occasionally.
10. **Banned and rare words.** Flag any of *delve, crucial, pivotal, comprehensive, seamless,
    moreover, furthermore, additionally, notably, indeed, utilize, landscape, showcase, ensure,
    vital*: none occurs in 25k words. He prefers plain evaluatives (*hard, easy, good, nice,
    interesting*).
11. **No slogan scaffolding.** *Not X but Y* contrasts appear in about 1.4% of frames, and he
    never uses *It's not X, it's Y*, *Key Takeaway* frames or a bold punchline under every list.
    Flag more than one closing punchline line per 10 frames. His wit is a tautology or an
    admission of limits (*Restrictive licenses are restrictive*, *Not perfect, but …*).
12. **Opening and closing.**
    - **Open** with a typed *Outline/Overview* list, *Introduction*, a self-introduction or a
      *Why X?* question.
    - **Close** with *Conclusions/Summary* that restate what was built, with numbers, plus the
      release URL and licence where relevant. Then *Acknowledgements* (with grant numbers) or
      *Thanks*, then *References*.
    - An invitation is welcome (*Please join in*, *Come and visit us*).
    - Future work may come near the end, but he never ends with a *Questions?* frame.
