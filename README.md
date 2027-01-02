# Modern Classical Mechanics

An open textbook with 14 chapters, executable Python investigations, and
eight problem sets. Start with the [reading guide](front/preface.md).

## Acknowledgment

This project acknowledges the earlier work of Danny Caballero and other contributors. The present edition has been substantially revised and should not be interpreted as authored or endorsed by them.

The book is built with [MyST Markdown](https://mystmd.org/) from Jupytext
Markdown notebooks and course pages. The Markdown files are the editable
sources. See [Resources](back/resources.md#running-notebooks) for instructions
on opening a notebook in JupyterLab.

## Structure

- [`myst.yml`](myst.yml) — project metadata and table of contents
- [`index.md`](index.md) — book landing page
- [`front/preface.md`](front/preface.md) — reading guide and problem set sequence
- [`chapters/`](chapters/) — one executable Markdown notebook per chapter
- [`problems/`](problems/) — independent graded problem sets
- [`back/resources.md`](back/resources.md) — references and notebook setup
- [`images/`](images/) — figures referenced by the notebooks
- `npx myst-tools structure` — fast structural / accessibility checks
- `myst-tools site` — installs the shared offline page and service worker after HTML builds
- [`.github/workflows/`](.github/workflows/) — CI and GitHub Pages deployment

## Build

Use Node 26, npm 11, and Python 3.12. Keep the Python environment active
while building so MyST can launch Jupyter and run the code cells.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
npm ci
npm run start          # live preview
npm run build          # execute notebooks, strict HTML build, then PWA assets
npm run verify         # fast structural checks (TOC, labels, images, alt text)
npm run check          # verify + executed strict build + link check + PWA
```

Use `npm install` when updating the lockfile after a dependency change.
Generated output is written to `_build/` and is not committed. Pull requests
are checked by CI, and pushes to `main` deploy `_build/html` to GitHub Pages.
The HTML build also installs progressive-web-app assets under `_build/html/`
so the published site can be installed and read offline.

During installation, npm generates redirects for former activity, notes, and
homework URLs from [the route map](scripts/legacy-links.json). When adding
a route, include its directory in the book’s Bindery profile under
`localStatic` and in `project.static_files` in `myst.yml`.

## Print editions

The whole book can also be built as a PDF and a Word document, using the
LaTeX template in [`templates/book/`](templates/book/). Requires a TeX Live
install with XeLaTeX, latexmk, and Poppler’s `pdftotext` for the PDF, and additionally
[pandoc](https://pandoc.org/) for the DOCX (the DOCX is built from the PDF's
intermediate `.tex` rather than MyST's own `--docx` writer, which drops
equations in as raw LaTeX strings rather than editable Word math — see
[`scripts/tex-to-docx.py`](scripts/tex-to-docx.py) for why).

```bash
npm run build:pdf      # exports/modernClassicalMechanics.pdf
npm run build:docx     # + exports/modernClassicalMechanics.docx
npm run build:exports  # both
```

`exports/` is a build artifact and is not committed; the `Exports` GitHub
Actions workflow builds it monthly, on `v*` tags, and on demand, and the
GitHub Pages deploy downloads its latest output so the site's download menu
stays populated without every push paying for a TeX Live install.

## Editing

Use `npm run verify` to check notebook metadata, the preface, practice
solutions, and grading totals. The export commands also compare the printed
point values and solution counts with the Markdown sources. Use the npm
commands for print builds so the shared exercise transform runs.

Edit the Markdown cells in the source notebooks directly. Images referenced
from a notebook in `chapters/` use paths such as
`../images/notes/unit1/box_fbd.png`. Keep the preface, `project.toc`, and the print article list in `myst.yml` in sync.

See the [MyST guide](https://mystmd.org/guide) for supported Markdown,
directives, math, figures, citations, and cross-references.

## License

Book content is licensed under
[CC BY-NC 4.0](LICENSE-CONTENT.md). Scripts, PWA assets, templates, and other
repository tooling are available under the [MIT License](LICENSE). See
[SOURCES.md](SOURCES.md) for lineage and figure attribution.

## Individual chapter PDFs

With the full PDF in `exports/` (from `npm run build:pdf` or the Exports
artifact), run the following in a Python virtual environment before building
the site.

```sh
python3 -m pip install PyMuPDF==1.26.7 PyYAML==6.0.3
npm run build:chapters
npm run build
```

Each chapter keeps the book's printed page numbers and includes its attribution
page. Pages deployment runs the extraction automatically when a compatible
book PDF is available.
