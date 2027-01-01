# AGENTS.md

## Standard

<!-- Bindery standard -->
This book follows the [QuadriviumPress MyST baseline](https://github.com/QuadriviumPress/bindery/blob/main/doc/myst-baseline.md) and the [presentation skill](https://github.com/QuadriviumPress/bindery/blob/main/skills/quadrivium-myst-presentation/SKILL.md).

Run `npm ci` before using the shared tools. Both `build` and `check` run
`myst-tools check-site`. Keep the page slugs in `scripts/site-check.json`
aligned with the TOC when renaming pages. For reviewed JPEG photographs,
`npx myst-tools photos images/photo.jpg` writes a sibling AVIF. Preserve
the original and its attribution.
<!-- End Bindery standard -->

## Commands

Activate a Python 3.12 environment with `requirements.txt` installed.
Use `npm run check:project` for the course checks alone.

```bash
npm run start
npm run build
npm run verify
npm run check
npm run build:exports
npm run build:pdf
npm run build:docx
```

`npm run check` is the production-equivalent verification and HTML build.

## Intentional differences

- `build` and `check` pass `--execute --strict` so Jupyter content runs during the build, and the shared site command installs the PWA and checks the output.
- Print exports: `build:exports`, `build:pdf`, `build:docx`.
- Each `chapters/ch-NN-slug.md` combines an investigation and theory in one Python kernel. Keep graded notebooks under `problems/`.
- `myst-tools pwa` builds icons from `images/logo.svg`, a spinning top drawn for this book.

## Notebook presentation

- Keep Jupytext Markdown as the source. Preserve executable cell order and keep each directive inside a single Markdown cell.
- Each chapter opens with learning objectives and a reading prompt. Close with a summary, a labeled practice exercise and a linked dropdown solution.
- Homework uses topic headings and labeled exercises with explicit local numbers and point values. Keep graded answers out of the book.
- Add new notebooks to the preface, TOC and print articles. Run `npm run verify` and `npm run check`.
- Build print editions through the npm scripts. They enable the shared print transform and verify the exercises and solutions in the resulting files.

## Presentation gap

A computational exercise can continue across several notebook cells. Wrap the
opening prompt in the exercise directive and keep later code and response cells
separate so students can run them in Jupyter.
