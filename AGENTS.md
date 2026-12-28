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

- `build` and `check` pass `--execute --strict` so Jupyter content runs during the build, and both finish with `myst-tools pwa`.
- Print exports: `build:exports`, `build:pdf`, `build:docx`.
- Source lives under `content/`, not `chapters/`.
- `myst-tools pwa` builds icons from `images/logo.svg`, a spinning top drawn for this book.

## Presentation gap

Homework is written as notebook sections titled Exercise N, including paper-and-pencil and Jupyter submissions. It does not use `{exercise}` or `{solution}`. Aligning that computational pedagogy is deferred.
