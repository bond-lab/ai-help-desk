# Shareable skills

Six skills: four for writing (checking it, and measuring your own voice), one for
understanding code, and an example style guide, from the Computational Linguistics
Lab, Palacký University Olomouc. Text CC BY 4.0, except `the-editor`, which is
MIT (see its `LICENSE`).

| Skill | What it does |
|-------|--------------|
| `de-slop` | Rewrites *your own* drafts to remove the marks of machine prose. Proposes every change before editing. |
| `code-explainer` | Turns a script into an HTML page you can learn from: background, intuition, a walk through the code, and a quiz. `explainer_check.py` flags names, line references and links that do not match the source. |
| `the-editor` | A blunt seven-audit review of a paper (abstract, introduction, sections, argument, prose, citations, overall), filed as a report. Never edits your files. Has an R&R mode for checking a response to referees. |
| `voice-profile` | Measures your own writing from before you used AI and writes a profile per genre (papers, slides, letters, ...) that `de-slop` checks drafts against. Two standard-library Python scripts do the counting. |
| `style_guide` | Francis Bond's own style guide, with his measured paper and slide profiles, shared as an example. His style may not be yours: use it as a model for writing down your own. |
| `slop-audit` | Read-only check of *someone else's* paper or student work. Separates hard evidence (invented citations, left-in LLM text) from weak stylistic signals. |

Stylistic signals alone are not evidence: automatic detection is unreliable.

## Install

- **Claude app (web or desktop):** download the `.zip`, then
  *Customize → Skills → + → Create skill → Upload a skill*.
  Needs *Settings → Capabilities → Create and edit files* switched on.
- **Claude Code:** unzip into `~/.claude/skills/`.

`de-slop` works better with a profile of your own writing: build one with
`voice-profile`.

## Credits

- slop-audit's artefact categories: Glynn (2024), *Academ-AI*, arXiv:2411.15218.
- Citation checking: sciwrite-lint (Samsonau 2025, arXiv:2604.08501); the
  per-entry check follows Scott Cunningham's `/bibcheck`
  (github.com/scunning1975/MixtapeTools).
- code-explainer is modelled on Geoffrey Litt's *explain-diff*
  (<https://www.geoffreylitt.com/2026/07/02/understanding-is-the-new-bottleneck.html>).
- the-editor: adapted from Alessandro Spina's *The Editor* persona
  (<https://github.com/aspi6246/Claude-Code-Presentation>, MIT licence,
  © 2026 Alessandro Spina), generalised from finance to any discipline.
- Trope list: <https://tropes.fyi>.
