import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { parse } from 'yaml';

const read = path => readFileSync(path, 'utf8');
const { project } = parse(read('myst.yml'));
const guide = read('front/preface.md');
const pages = project.toc.flatMap(item => item.children ?? [item]);
const chapters = pages.filter(({ file }) => file.startsWith('chapters/'));
const printed = project.exports.find(({ id }) => id === 'book').articles;
assert.deepEqual(printed.filter(item => item.file).map(item => item.file),
  pages.slice(1, -1).map(item => item.file), 'Print and web reading order differ');
for (const [i, { file }] of chapters.entries()) {
  const number = String(i + 1).padStart(2, '0');
  assert.ok(file.startsWith(`chapters/ch-${number}-`), file);
  assert.ok(read(file).includes(`(summary-${number})=`), file);
}
for (const { file } of pages) {
  if (!file.startsWith('chapters/') && !file.startsWith('problems/')) continue;
  const source = read(file);
  const name = file.split('/').pop();
  const metadata = parse(source.split(/^---$/m)[1]);
  assert.equal(metadata.kernelspec.name, 'python3', file);
  assert.equal(metadata.jupytext.text_representation.format_name, 'myst', file);
  assert.ok(metadata.label && guide.includes("(#" + metadata.label + ")"), `Missing preface link for ${file}`);

  if (file.startsWith('chapters/')) {
    assert.match(source, /^```\{note\} Learning objectives$/m, file);
    assert.match(source, /^## Summary$/m, file);
    const practice = [...source.matchAll(/^```\{exercise\}.*\n:label: (ex:\S+)/gm)];
    assert.ok(practice.length, `Missing practice in ${file}`);
    for (const [, label] of practice) {
      const solution = source.split('```{solution} ' + label + '\n')[1]?.split('```')[0];
      assert.ok(solution?.includes(':class: dropdown'), `Missing dropdown for ${label}`);
    }
  }

  if (!file.startsWith('problems/')) continue;
  assert.doesNotMatch(source, /^```\{solution\}/m, file);
  const exercises = [...source.matchAll(/^```\{exercise\} (\d+) points\n:label: (\S+)\n:enumerator: (\d+)$/gm)];
  assert.ok(exercises.length, `Missing exercises in ${file}`);
  let total = 0;
  for (const [index, [, points, label, number]] of exercises.entries()) {
    assert.equal(Number(number), index + 1, file);
    assert.equal(label, `ex:hw${Number(name.slice(4, -3))}:${number}`, file);
    total += Number(points);
  }
  assert.equal(total, Number(source.match(/^Total points: \*\*(\d+)\*\*/m)?.[1]), file);
}
console.log('Verified notebook metadata, course links, practice solutions and homework points.');
