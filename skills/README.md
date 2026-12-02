# Shareable skills

Four skills: three for checking writing and one for understanding code, from the Computational Linguistics
Lab, Palacký University Olomouc. Text CC BY 4.0, except `the-editor`, which is
MIT (see its `LICENSE`).

| Skill | What it does |
|-------|--------------|
| `de-slop` | Rewrites *your own* drafts to remove the marks of machine prose. Proposes every change before editing. |
| `code-explainer` | Turns a script into an HTML page you can learn from: background, intuition, a walk through the code, and a quiz. `explainer_check.py` flags names, line references and links that do not match the source. |
| `the-editor` | A blunt seven-audit review of a paper (abstract, introduction, sections, argument, prose, citations, overall), filed as a report. Never edits your files. Has an R&R mode for checking a response to referees. |
| `slop-audit` | Read-only check of *someone else's* paper or student work. Separates hard evidence (invented citations, left-in LLM text) from weak stylistic signals. |

Stylistic signals alone are not evidence: automatic detection is unreliable.

## Install

- **Claude app (web or desktop):** download the `.zip`, then
  *Customize → Skills → + → Create skill → Upload a skill*.
  Needs *Settings → Capabilities → Create and edit files* switched on.
- **Claude Code:** unzip into `~/.claude/skills/`.

`de-slop` works better with a profile of your own writing; a skill to build
one is in preparation.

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
