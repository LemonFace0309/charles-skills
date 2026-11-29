#!/usr/bin/env node
/* Copies the shared files of the charles-print family from their sources to every skill that ships a copy.

     node <charles-print-design>/kit/sync.mjs            copy, then print what changed
     node <charles-print-design>/kit/sync.mjs --json     also print the entries for scripts/copies.json
     node <charles-print-design>/kit/sync.mjs --only=charles-print-stamps,charles-print-botanical     only those skills

   Sources:  charles-print-design/kit/**                 -> <skill>/kit/**            (every other charles-print-* skill)
             charles-print-stamps/references/stamp.md    -> <style skill>/references/stamp.md
   Run it from the source kit only, after any change to a shared file. Never edit a copy. */
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const KIT = path.dirname(fileURLToPath(import.meta.url));
const HOME = path.dirname(KIT);                      // charles-print-design
const SHELF = path.dirname(HOME);                    // skills/drops
const REPO = path.resolve(SHELF, '..', '..');
if (path.basename(HOME) !== 'charles-print-design') { console.error('error: run the sync from charles-print-design/kit, the source'); process.exit(1); }

const walk = (dir, base = dir) => fs.readdirSync(dir, { withFileTypes: true }).flatMap((e) => {
  if (e.name === 'node_modules' || e.name === '.DS_Store' || e.name === 'package-lock.json') return [];
  const p = path.join(dir, e.name);
  return e.isDirectory() ? walk(p, base) : [path.relative(base, p)];
});
const only = (process.argv.find((a) => a.startsWith('--only=')) || '').slice(7).split(',').filter(Boolean);
const skills = fs.readdirSync(SHELF).filter((n) => /^charles-print-/.test(n) && n !== 'charles-print-design' && fs.existsSync(path.join(SHELF, n, 'SKILL.md')) && (!only.length || only.includes(n)));
const files = walk(KIT);
const groups = [];
let changed = 0;
const copy = (src, dest) => {
  const a = fs.readFileSync(src);
  if (fs.existsSync(dest) && fs.readFileSync(dest).equals(a)) return;
  fs.mkdirSync(path.dirname(dest), { recursive: true }); fs.writeFileSync(dest, a); changed++;
  console.log(`copied ${path.relative(REPO, dest)}`);
};
for (const f of files) {
  const src = path.join(KIT, f);
  for (const s of skills) copy(src, path.join(SHELF, s, 'kit', f));
  groups.push({ why: 'The print kit, shared by every charles-print skill so each works when installed alone. Change it in charles-print-design, then run its kit/sync.mjs.',
    source: path.relative(REPO, src), copies: skills.map((s) => path.relative(REPO, path.join(SHELF, s, 'kit', f))) });
}
// files a copy has that the source no longer does
for (const s of skills) {
  const dir = path.join(SHELF, s, 'kit'); if (!fs.existsSync(dir)) continue;
  for (const f of walk(dir)) if (!files.includes(f)) { fs.rmSync(path.join(dir, f)); changed++; console.log(`removed ${path.relative(REPO, path.join(dir, f))} (gone from the source)`); }
}
const stamp = path.join(SHELF, 'charles-print-stamps', 'references', 'stamp.md');
if (fs.existsSync(stamp)) {
  const styles = skills.filter((s) => s !== 'charles-print-stamps');
  for (const s of styles) copy(stamp, path.join(SHELF, s, 'references', 'stamp.md'));
  groups.push({ why: 'The stamp object\'s numbers. charles-print-stamps owns them; each style skill ships a copy so it can make a stamp when installed alone.',
    source: path.relative(REPO, stamp), copies: styles.map((s) => path.relative(REPO, path.join(SHELF, s, 'references', 'stamp.md'))) });
}
console.log(`${changed ? changed + ' file(s) updated' : 'every copy already matches'} across ${skills.length} skill(s): ${skills.join(', ')}`);
if (process.argv.includes('--json')) console.log(JSON.stringify(groups, null, 2));
