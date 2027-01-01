// Preserve links from the former paired activity and notes notebooks.
// MyST copies each static directory to the site root by basename.
import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { basename } from 'node:path';
import { parse } from 'yaml';

const { project } = parse(readFileSync('myst.yml', 'utf8'));
const pages = project.toc.flatMap(item => item.children ?? [item]);
const slugs = new Set(pages.map(({ file }) => basename(file, '.md')));
const routes = JSON.parse(readFileSync('scripts/legacy-links.json', 'utf8'));
for (const [old, slug] of Object.entries(routes)) {
  const dir = 'redirects/' + old;
  if (!/^[a-z0-9-]+$/.test(old) || !/^[a-z0-9-]+$/.test(slug)
      || slugs.has(old) || !slugs.has(slug) || !project.static_files.includes(dir)) {
    throw new Error(`Invalid legacy route: ${old} → ${slug}`);
  }
  mkdirSync(dir, { recursive: true });
  writeFileSync(dir + '/index.html', `<!doctype html>
<html lang="en"><meta charset="utf-8">
<title>Modern Classical Mechanics</title>
<meta name="robots" content="noindex">
<link rel="canonical" href="../${slug}/">
<script>location.replace("../${slug}/" + location.search + location.hash)</script>
<meta http-equiv="refresh" content="0;url=../${slug}/">
<a href="../${slug}/">Continue to the new page</a></html>
`);
}
console.log(`Prepared ${Object.keys(routes).length} legacy links.`);
