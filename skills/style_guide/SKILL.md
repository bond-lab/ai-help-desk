---
name: style_guide
description: Francis Bond's writing and presentation style guide. Use when drafting, editing, or reviewing his papers, theses, Beamer slides, tables, linguistic examples (IGT), citations, or AI-use disclosures.
---

> **Shared as an example.** This is Francis Bond's own style guide, with
> measured profiles of his papers (`voice-profile.md`) and slides
> (`slide-voice-profile.md`). His style may not be yours. Use it as a model
> for writing down your own conventions, and measure your own voice with the
> `voice-profile` skill. Paths such as `~/git/bunko` refer to his machines;
> the letter profile it mentions is not included because it is built from
> private letters.


# Francis Bond: Writing and Presentation Style Guide

Based on Francis Bond's "(Computational) Linguistic Style Guidelines" (v2.1, 2013) and related materials.

This guide says what to do. `voice-profile.md`, in this directory, measures what Francis actually does: sentence length, punctuation and transition rates, openings, conclusions and titles, from 20 of his sole- or first-authored papers (2005–2022). Read it when drafting or de-slopping his prose, and follow its rules of thumb where they are more specific than this guide.

`slide-voice-profile.md` does the same for his Beamer slides: bullet length, frame size, titles, emphasis, openings and closings, from 28 of his decks (2009–2022). Read it when drafting or de-slopping his slides. Its rules on overlays and roadmaps describe the older `foils` habits he wants to move away from; for those, follow §III of this guide.

`letter-voice-profile.md` does the same for his reference and recommendation letters: length by letter type, salutation, opener, self-introduction, praise vocabulary, evidence, limits and closing, from 82 of his letters (2004–2022). Read it when drafting or de-slopping a reference letter; the `rules/` of this guide that concern papers (no *I*, roadmap paragraphs, conclusions) do not apply to letters.

---

## I. WRITING STYLE

### A. Opening and Structure

- **Practical problem first**: lead with the concrete problem, not a literature review
- **Simple to complex**: provide intuition before formalism
- **Explicit roadmap**: tell readers what's coming

### B. Sentence-Level Style

**Prefer active, direct construction**
- "We show that..." not "It is shown that..."
- "Our results demonstrate..." not "These results can be interpreted as demonstrating..."
- "This paper provides..." not "This paper aims to provide..."

**Use subordinate clauses to set up tension, then resolve it**

**Em-dashes for clarification without breaking flow**
- Use to add precision without a full parenthetical digression

### C. Things NOT to Write

Avoid these — they weaken claims and bore readers (based on Green & Morgan, 1996).

**Hedges**: *should, may, can, some, seem, considered, likely*, scare quotes

**Intensifiers and self-congratulation**: *simply, easily, strongly, clearly, naturally, intuitive(ly), obviously, certainly, quite, rather, very*

> When you write "It is clear that..." or "Obviously..." it often signals the opposite. If it were obvious, why argue for it? Let the assertion stand on its own. If it can't, spell out the argument in more detail.

**Unnecessarily personalizing**: *I submit, I maintain, I claim, I propose*
- Use first person for describing experiments; use third person for theoretical claims — it forces you to talk about the relation of ideas to each other, not your relation to the ideas

**Repetition as litany**: do not copy-paste the same formulation of a claim every time you refer to it. Restate in varied terms — it shows understanding, and keeps readers awake. Verbatim repetition implies you don't know any other way to say what you mean.

### D. Technical Precision

- **Define before using**: never use notation without explicit definition
- **Number and name assumptions**: *Assumption 1 (Relevance). For all k...*
- **State conditions before results**: propositions state conditions upfront; interpretation follows in text, not in the proposition itself
- **Running example**: find a single example or quote that can illustrate the whole discussion

### E. Connecting to Literature

- Explicitly state how your approach differs: "This issue is distinct from the Freedman (2008) critique..."
- Give credit generously; never claim priority without evidence
- Reference figures and tables inline: "(Figure 1)"; never orphan them without discussion

---

## II. FIGURES AND TABLES

- Plan tables to fit the page without crowding; leave white space between columns
- Minimize lines: no vertical rules unless necessary; no unnecessary horizontal rules — maximize the data-ink ratio (Tufte, 2001)
- Column heads should be short; use numbers or letters with explanations if longer headings are needed
- Text columns: left-justified; number columns: right-justified
- Align numbers on the decimal point; use consistent decimal places; avoid spurious precision
- Use thousands separators: 20,000 not 20000
- **Bold the best result** in each column or row — standard in computational linguistics; makes results easy to scan
- Captions go below; only the initial letter capitalized; include a concise title and optionally a brief explanation
- Refer to tables and figures as "Table X" / "Figure X" (capitalized first letter); never "the following table" or "the preceding figure"
- Number all tables and figures if there are more than one

---

## III. PRESENTATION STYLE

### A. Slide Design

- Large, bold titles; 2–3 levels of bullets maximum
- Color sparingly (blue or red for key points); white space is your friend
- Center equations; box or highlight the key result; build equations step by step; no more than 2–3 equations per slide
- Incremental revelation with overlays: setup → problem → solution
- Look for the structure hiding in a list: a comparison, a before/after or a who-did-what is a table, not bullets

### B. Flow

- **Open with the result**: straight after the title, one slide with what was done (with numbers) and the one sentence the audience should remember; then the self-introduction and roadmap
- Write that sentence down before making slides; it goes on the opening slide and again on the summary
- Roadmap slide early; return to it between sections. Each roadmap costs a slide, so keep to about five sections and merge small ones
- Start from the audience's problem, not only yours (*You probably have one too*)
- **Skeptic slide** (*A Skeptic Would Say*): the audience's strongest objections, in their words, each with an answer; place it before the limitations or conclusions. It also seeds the questions
- Title test: reading only the titles should show the argument. Make the key slides say what they show, within six words (*540 Commits, Mostly Checking*, not *What It Took*); leave topic titles elsewhere
- Motivation before math: "Why should you care?" → concrete example → formal treatment
- Dedicate 3–4 slides to a worked running example; use consistent color scheme and formatting throughout

### C. Results

- Side-by-side comparison tables (standard vs. proposed); highlight differences; include confidence intervals
- Figure fonts must be readable from the back of the room; annotate key features directly on plots
- One message per chart; label lines directly instead of using a legend; highlight the one or two numbers that matter instead of showing a whole table
- "Key Takeaway" slide after complex sections: 1–2 sentences in large font

### D. Conclusion

- "What We Did" slide: bullets, not paragraphs; link back to motivation
- "What Should Researchers Do?": actionable recommendations; point to code/packages if relevant
- End with contributions, not future work
- Close by returning to the opening problem, as an invitation (*What have you left almost finished?*)

Several points in B–D are adapted from Alessandro Spina's *Rhetoric of Decks*
(github.com/aspi6246/Claude-Code-Skills-for-Academics). Deliberately not
adopted: one idea per slide, statement titles on every slide, and dropping the
summary and thanks slides. They conflict with `slide-voice-profile.md`.

---

## IV. ANTI-PATTERNS

**Writing**
- Starting with a literature review
- Introducing notation without definition
- Propositions without stated assumptions
- Results without interpretation
- Burying limitations in footnotes
- Passive constructions: "It is shown that..."
- Equations without context

**Presentations**
- Walls of text
- >3 equations per slide
- Skipping motivation
- No roadmap
- Tiny fonts on figures
- Ending with "Future Work" (end with contributions instead)
- Technical details in main slides (move to appendix)
- **Contrastive aphorisms** — *X is not Y*, *not X but Y*, *It's not X, it's Y*
  (*"Precision is not pedantry"*, *"a slip is not cosmetic — it misleads"*,
  *"Augmentation, not automation"*). He does not use slogan scaffolding; state
  the point plainly and let the concrete bullet above it carry the weight.
  (slide-voice-profile §11)
- **Em-dash overuse** — he joins a label to a comment with `---` but *sparingly*
  (~2.4 per 1,000 words, at most ~8 per deck; more than 5/1,000 is an AI tell).
  Default to a **colon** for a label→comment (*substantial: the guidelines
  work*) or a comma; reserve `---` for a title or a closing line.
  (slide-voice-profile §8)
- **Vague borrowed metaphors** — *a figure you can poke*, *a speed regulator*,
  *cognitive debt* used as decoration. Say the concrete thing (*a chart shows
  the outliers a table hides*; *spot-check a sample before trusting the whole*).
- **Abstraction with no example** — he values examples highly ("showing is
  crucial"). Every abstract claim wants a concrete instance, ideally with a real
  number or form (*e.g. past→pastka*, *all 1,919 role-noun synsets*).
- **Flat bullet lists** — he nests in about half of frames. Use a second-level
  sub-bullet, often to hold the concrete example under the claim.

---

## V. LINGUISTIC CONVENTIONS

*Conventions specific to linguistics writing.*

### A. Typography for Linguistic Forms

| Purpose | Style | Example |
|---|---|---|
| Cited linguistic forms; book and journal titles | *italics* | the word *grok*; *Journal of Martian Studies* |
| Lexemes | ***bold italics*** | the lexeme ***go*** (forms: *go, goes, gone, went*) |
| Technical terms (first occurrence); emphasis | SMALL CAPITALS | |
| Semantic/ontological concepts | **bold sans** | dog₁ is a kind of animal₁ |

- Do **not** use italics for foreign words in ordinary use: a-priori, ad hoc, inter alia, ipso facto, prima facie — all without italics (LSA, 1988)
- Do **not** use italics for emphasis; use SMALL CAPS instead
- Check journal preference: some (e.g., *Machine Translation*) prefer **bold** for emphasis over SMALL CAPS

### B. Punctuation

- Quotation mark precedes other punctuation unless the mark is part of the quoted matter:
  - The word means 'cart', not 'horse'. He writes, 'This is false.' Does that mean 'You heard me'?
- **Never** use quotation marks to enclose a cited linguistic example — use italics instead
- Double quotes for titles of shorter works: journal articles, book chapters, episode titles: "The One Where Chandler Can't Cry"
- Parentheses enclose optional elements: *NTT uses the money (that) it earns*
- Square brackets enclose relevant context: *a knowledge [of Japanese]*
- Footnote markers come **after** punctuation

### C. Cited Forms and Glosses

- Cited forms always in italics, even when set out on a separate line: the suffix *-s*, the word *like*, the construction *mich friert*
- Phonetic/phonemic transcription in square brackets or slants: [s], /layk/ — never underscore or change fonts inside the brackets
- Non-Latin-alphabet forms must be transliterated (this applies to Greek too), unless there is a cogent reason for the original script
- For Japanese: use Hepburn romanization; double or macron long vowels (*toozen* or *tōzen*); be consistent with *shi/si, ji/zi, chi/ti, tsu/tu*

**Interlinear Glossed Text (IGT)** — follow the Leipzig Glossing Rules (Comrie et al., 2008):

```
(1) manmosu-wa    zetumetu-shita
    mammoth-TOP   die.out-PST
    "Mammoths died out" [jpn]
```

- Left-align examples and glosses word-by-word (not morpheme-by-morpheme)
- SMALL CAPS for grammatical elements in glosses; lower-case for lexical material
- Underline the portions of the example critical to the argument
- Hyphens separate corresponding components; full stops mark components unseparated in the source
- Keep the same number of tokens and hyphens in source and gloss line
- Tag each IGT with the ISO 639-3 language code in square brackets at end of the translation line
- Final punctuation goes inside the quotation mark
- Be consistent about capitalizing and punctuating example sentences; example words/phrases should not be capitalized or punctuated
- Cite primary sources of examples; avoid quoting at second hand
- Refer to examples as "(12)" or "(17a–b)" in text; do not begin a sentence with a parenthesized example number
- You may optionally add the original orthographic form on a line above the transliteration
- More detail here:  https://www.eva.mpg.de/lingua/resources/glossing-rules.php
- Wikipedia conventions here:  https://en.wikipedia.org/wiki/List_of_glossing_abbreviations

**Foreign-language glosses**:
- First occurrence: cited form followed immediately by gloss in double quotes, no comma: Japanese *hitsuji* "sheep" is a noun
- Comma only if required by the sentence: Latin *ovis* "sheep", *equus* "horse", and *canis* "dog" are nouns

### D. Abbreviations

- Abbreviations ending in a lower-case letter take a period; those ending in upper-case do not
- Language names as adjectives: abbreviated (OE, Jap., Ger., Gk. not Gr.); as nouns: not abbreviated (*the meaning of* OE *guma* vs. the meaning of *guma* in Old English)
- Grammatical terms directly attached to forms: abbreviated (1sg., 2pl., 3sg. impf.); elsewhere: spelled out (the Latin imperfect)
- Explain all non-self-explanatory abbreviations; list them separately when numerous
- Keep abbreviations out of running prose — limit to glosses, tables, figures, and formulae

### E. Bibliographic References

- Follow the **Unified Style Sheet for Linguistics** (Committee of Editors of Linguistics Journals): http://celxj.org/
- In-text citation: (Bloomfield, 1933) or (Hocket, 1964:240–241) — page numbers for the specific passage only, not the whole paper
- Integrated citation: "Bloomfield (1933:264) introduced the term..."
- Multiple citations: chronological order, semicolons: (Balda, 1980; Kamil, 1988; Pepperberg & Funk, 1990)
- Exception: separate a major citation with "see also": (Minor, 2001; see also Adams, 1999; Storandt, 1997)
- Author names in bibliography: use full given names as they appear in the paper; only initialize if that is the author's own practice (thus Miller, Roy Andrew; but Palmer, F. R.)
- Use initials in-text only to disambiguate within a single article (N. Chomsky vs. C. Chomsky)
- In-text citations go in the body text, not footnotes, unless referring specifically to a statement in a footnote

**Verifying references (mandatory).** Every bibliography entry must be checked against a source before the paper is circulated. Never write one from memory. A reference that looks plausible is the most dangerous kind: in one paper, entries written from memory merged the title of one paper with the authors of another, invented page numbers, and gave a DOI that pointed to a different article.

- **Where to take entries from**, in order of preference:
  1. Francis's curated bib files in `~/git/bunko/bib/` (`mtg.bib` holds his own papers; `kpsewhich nlp.bib` resolves there). Entries with a `checked` field have already been verified.
  2. The ACL Anthology `.bib` export.
  3. The publisher, Crossref or DataCite record for the DOI.
  4. For datasets, the release on Zenodo or GitHub.
- **What to check against the source:** title, every author and their order, venue, year, pages, volume and number, the entry type (a chapter is `@incollection`, not `@article`), and that the URL or DOI resolves to *this* paper.
- **Check the claim too:** the cited work must actually support the sentence it is cited for. A figure attributed to a paper must appear in that paper.
- **Datasets and resources:** cite the version used, credit the people the release itself credits, and cite the part used where the resource asks for that (for example, a single WOLD vocabulary, not only WOLD).
- **When it cannot be verified,** say so to the author. Do not guess, and do not fill in missing fields.
- **Inherited errors:** fix errors found in the curated bib files at the source (`~/git/bunko/bib`), as well as in the paper.

**Self-citation: at most 25%.** No more than a quarter of the works cited may have Francis as an author (any position), and much less is fine. Check it whenever citations are added and before submission: count the distinct cited keys (from `\cite*{...}` in the uncommented source, including `\input` files), and how many of those bib entries list Bond among the authors. If the share is over 25%, say so and propose fixes. In order of preference:
1. Cite other people's work where a claim rests on it (the standard reference for a resource or a tool, for example).
2. Merge self-citations that support the same point.
3. Drop self-citations the argument does not need.

Never pad with irrelevant citations to dilute the share.

### F. Inclusive Language

- Avoid masculine generics: "Everybody has their own preference" (not "his own preference")
- Do not add gendered modifiers or suffixes unnecessarily (*lady professor*, *male secretary*)
- Use parallel forms of reference: Mr Ogura and Ms Kamezaki (not Kentarou and Ms Kamezaki)
- Avoid religious expressions in technical use: "given that name because of..." (not "so christened because of...")
- Avoid stereotyping or demeaning content in examples
- Use gender-neutral names in examples: *Kim smiled* rather than *Mary smiled*; especially avoid male agent / female patient defaults
- When glossing, do not introduce gender-specificity or asymmetry absent in the original

---

## VI. RESEARCH ETHICS AND AI TRANSPARENCY

### A. Disclosing AI Use (mandatory)

Follow COPE (Committee on Publication Ethics) guidelines:

- **Always disclose** AI tool use in manuscript writing, editing, data analysis, or code development
- **Name the specific tool and version**: write the exact model name and version actually used (e.g. "Claude Opus 5.5 (Anthropic)"), not just "Claude" or "an AI assistant"
- **Authors remain fully responsible** for all content, regardless of AI involvement — verify every result against source data

### B. Where to Disclose

| AI used for | Where to disclose |
|---|---|
| Prose drafting or editing | Acknowledgements section |
| Analysis code development | Methods / Data analysis subsection |
| Figure generation | Figure caption or Methods |

Example Acknowledgements sentence:
> [Model name and version] (Anthropic) assisted with prose drafting and editing throughout the manuscript, and with development of the statistical analysis code. All results were verified by the authors against the source data, and all content was reviewed and approved by the authors.

Example Methods sentence:
> Analysis code was developed with assistance from [model name and version] (Anthropic); all results were verified by the authors against the source data.

### C. The Transparency Principle

Transparency about AI use is not optional and not a mark against the work — it is a mark of integrity. For papers that study AI, failing to disclose AI assistance in their own preparation would be an obvious inconsistency. Disclose early, disclose specifically, and state clearly what was verified by the authors.

---

## VII. LATEX IMPLEMENTATION

*LaTeX-specific suggestions for implementing the conventions above. See also Doug Arnold's LaTeX for Linguists: http://www.essex.ac.uk/linguistics/external/clmt/latex4ling/*

### Engine and Emacs local variables

Francis edits in Emacs with AUCTeX. Every main `.tex` file ends with a
local-variables block after `\end{document}` that names the engine, so
`C-c C-c` compiles with the right one. Use `xetex` for any paper with
non-Latin script set through `fontspec`; drop the `TeX-engine` line for a
pdfLaTeX paper.

```latex
%%% Local Variables:
%%% mode: latex
%%% TeX-master: t
%%% TeX-engine: xetex
%%% End:
```

In a file that is `\input` from a main file, set `TeX-master` to the main
file's name (e.g. `"paper.tex"`) instead of `t`. If the project also has a
`latexmkrc`, it should name the same engine (`$pdf_mode = 5;` for XeLaTeX).

### Typography Macros

```latex
% Technical terms (first occurrence) — define as small caps or bold in preamble
\newcommand{\txx}[1]{\textsc{#1}}       % SMALL CAPS variant
% \newcommand{\txx}[1]{\textbf{#1}}     % bold variant (some journals prefer)

% Semantic/ontological concepts — bold sans
\newcommand{\nd}[1]{\textbf{\textsf{#1}}}
```

### Interlinear Glossed Text

Use `langsci-gb4e.sty` (Language Science Press's version of `gb4e`, with
`cgloss` and `\jambox` built in) for numbered linguistic examples, not plain
`gb4e`:

```latex
\usepackage{langsci-gb4e}    % from Language Science Press; not plain gb4e
\examplesitalics             % italicize the source line and single-line examples
```

```latex
\begin{exe}
  \ex
  \gll manmosu-wa zetumetu-shita \\
       mammoth-\textsc{top} die.out-\textsc{pst} \\
  \glt ``Mammoths died out'' \jambox{[jpn]}
\end{exe}
```

`\jambox` sets the language code flush right on the translation line.

### Attribute-Value Matrices

Use `langsci-avm.sty` (on CTAN) for feature structures, not `avm.sty`:

```latex
\usepackage{langsci-avm}
```

```latex
\begin{exe}
  \ex
  \avm{[\type*{head-marker}
        cat  & [ head & \1 \\
                 val  & \2 ] \\
        dtrs & < [ head & \1 ], [ val & \2 ] > ]}
\end{exe}
```

- Write features in lower case: the package sets them in small caps
- `\type*{...}` for the type heading a matrix
- Tags as `\1`, `\2`; lists as `< ... >`
- An AVM can go inside an `exe` example, a footnote, or a tree node

### Citations with natbib

```latex
\usepackage{natbib}

\citep[p.~111]{key}      % (Huddleston, 1984, p. 111)
\citet[p.~111]{key}      % Huddleston (1984, p. 111)
\citealt[111]{key}       % Huddleston 1984, 111  (no parentheses)
\citeauthor{key}         % Huddleston
\citeyear{key}           % 1984
```

Multiple citations: list keys in chronological order within `\citep{}`, separated by commas.

### Tables

```latex
\usepackage{booktabs}    % \toprule, \midrule, \bottomrule — no vertical rules
\usepackage{mathpazo}    % Palatino: bold numbers same width as regular (good for bolding best results)
\usepackage{siunitx}     % S column type — aligns numbers on decimal point
```

Use `\textbf{}` to bold the best result in each column. Prefer `booktabs` over `\hline` for cleaner tables with better data-ink ratio.

### Generated Figures (`facts.tex`)

Never type a number that comes from data into the text by hand. Have the scripts that compute it write it to a JSON file, generate `facts.tex` from that file, `\input{facts}` in the preamble, and cite every figure by key. A rebuild then updates every figure in the paper at once, instead of requiring a hunt through the text, and stale numbers cannot survive a data change.

- **Pipeline:** each resource's script writes its figures to `facts.json`. A small generator (`facts_tex.py`) turns every numeric leaf into a macro, keyed by a prefix plus the JSON path with dots (`kin.concepts.total`), and writes `facts.tex` with a header saying "Generated … do not edit by hand". Figures for several resources together get their own summed key (`all.ili.linked`), computed by the generator, not by hand.
- **Two macros:**
  - `\fact{key}` gives the figure in digits, for tables, parentheses, percentages and numbers with units.
  - `\factw{key}` is for running text: it spells out zero to nine (*four wordnets*), and gives digits from 10 up, as `\fact` does.
- **Formatting is done by the generator:** integers get thousands separators (1,030), and other numbers get one decimal place (94.5).
- **Sentences:** don't start a sentence with `\fact` or `\factw`. A figure of 10 or more would come out as digits, so rephrase.
- **Undefined keys must be loud:** an unknown key prints a bold **??** and raises a LaTeX warning, so a missing figure is never silently blank. Check the log for `Undefined fact` before submission.
- **Overleaf:** commit the generated `facts.tex` with the paper, because Overleaf can't run the scripts. Regenerate it in the repository and push.

```latex
% in facts.tex (generated)
\newcommand{\fact}[1]{%
  \ifcsname fact@#1\endcsname\csname fact@#1\endcsname
  \else\textbf{??}\PackageWarning{facts}{Undefined fact `#1'}\fi}
\newcommand{\factw}[1]{%
  \ifcsname factw@#1\endcsname\csname factw@#1\endcsname\else\fact{#1}\fi}
\expandafter\def\csname fact@kin.concepts.total\endcsname{306}
\expandafter\def\csname fact@kin.concepts.restored\endcsname{2}
\expandafter\def\csname factw@kin.concepts.restored\endcsname{two}
```

Reference implementations:
- `~/git/paper-omw-mul/facts_tex.py`, with `\factw`, reading `omw-kinship` and `omw-pronoun`'s `facts.json`;
- the Cygnet paper (`~/papers/GWC/2027/cygnet`), whose `facts.tex` comes from `cygnet/scripts/paper_facts.py`.

### Beamer Presentation Template

When creating or updating Beamer slides, read the canonical template first:
`template-beamer.tex` (in the same directory as this skill file)

It defines the standard font stack, theme, colour scheme, section-roadmap hook, logo, linguistics packages, and macros. Align any new or edited `.tex` presentation file with this template rather than reconstructing the preamble from scratch.

---

## VIII. ACL SUBMISSIONS: CHECKS THAT ARE EASY TO MISS

From the ACL formatting guidelines (https://acl-org.github.io/ACLPUB/formatting.html); the `acl.sty` template handles fonts, margins, rulers and link colours, so these are the things it cannot enforce. A workshop's call for papers overrides them.

- **Abstract: at most 200 words**, plain text (no markup in the metadata copy). Count it after expanding macros: long abstracts are the most common breach.
- **Order after the main text:** Conclusion → Limitations (required, titled exactly "Limitations") → Ethical Considerations (optional) → Acknowledgements → References → Appendices. Acknowledgements go *immediately before the references*; Limitations and Ethics follow the conclusion with no page break. None of these count toward the page limit, but they must not contain new experiments, figures or analysis.
- **Review version:** no acknowledgements (an AI-use disclosure that identifies no one may stay). Appendices follow the same anonymity rules. Do not point reviewers to code or data they cannot reach: "anonymised for review" for the repository fails this, so use an anonymous mirror (e.g. anonymous.4open.science). Avoid URLs that name an author (a GitHub user name) until camera-ready.
- **Self-contained:** reviewers need not read appendices, so nothing the argument depends on may live only there.
- **Non-Latin script:** original, then a Latin transliteration, then the English gloss in single quotes — for every Chinese, Japanese, etc. word, even single words in a list.
- **Citations:** never a parenthetical citation as a sentence constituent ("(Gusfield, 1997) showed" → "Gusfield (1997) showed"). Give DOIs wherever they exist; otherwise the ACL Anthology URL. Full author names, not initials. Cite the archival version, or the version actually used. Self-citations at most 25% of cited works (see §V.E).
- **PDF:** A4 only (`pdfinfo` should say 595.276 x 841.89 pts); every font embedded (`pdffonts`: all "yes" under emb, including CJK fonts and fonts inside figures).
- **Figures and tables:** at least one column wide, no text wrap, captions below, readable in greyscale (never colour alone), vector graphics or high-resolution images.
- **Title:** title case, no markup, and identical to the title on the submission site.
- **Final version:** one extra page of content; remove page numbers and ruler; add acknowledgements and authors (with ORCID where the venue asks).
