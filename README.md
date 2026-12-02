# AI Help Desk

A single static page on using AI tools for research and teaching in
linguistics and Asian studies, from the Computational Linguistics Lab,
Palacký University Olomouc.

Intended to be served with GitHub Pages from the `bond-lab` organisation at
<https://bond-lab.github.io/ai-help-desk/> and linked from
<https://bond-lab.github.io/links.html>.

- `index.html`: the page (plain HTML + Bootstrap from a CDN; no build step)
- `slides/`: PDFs of talks
- `skills/`: one folder per skill; `build.py` renders each as `skills/<name>.html`
  and rebuilds `skills/<name>.zip` (run `uv run --with markdown python build.py`
  after changing a skill)

To preview locally: `python3 -m http.server -d .` and open <http://localhost:8000>.

Text is CC BY 4.0.
