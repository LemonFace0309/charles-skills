#!/usr/bin/env node
// Checks a storyboard against the rules a launch film can be measured by: cuts on beats, a length of whole phrases,
// claims short enough to read and held long enough to be read, one accent per claim, claims followed by proof.
// With the song's beats.json (from tools/beats.py) it also lists the phrase downbeats and the music's hardest hits,
// and what the storyboard puts on each. A hit counts as covered once a shot starts there or `hits` names it: this
// checks the plan, so check the render lands there too (node tools/stills.mjs <Film> --hits).
//
//   node tools/check.mjs src/films/ferry/storyboard.json [--beats beats.json]
//
// storyboard.json may set "ring" (seconds the film runs past its last bar while the last downbeat rings under the end
// card) and "limit" (the longest the film may be, in seconds, when the user set one). A claim may set "subAt", the
// bar.beat its subhead lands on: its words are then also checked against the time from there to the cut. A feature
// card's "sub" may be a list of body lines (the fact, then the reason) with "subAt" a list, one bar.beat per line, and
// its "eyebrow" ("01 / 03 · Speed") counts as one word: it is glanced at, not read.
// It also reads the film's .tsx files beside the storyboard and warns about a hit with no key written at its beat
// (G.bar(3, 2) or G.b(9)): the hits sheet checks the storyboard's beats, so a key moved in the code leaves it checking
// the wrong frame.
// Exit code 1 when a rule fails. Warnings don't fail; read them anyway.
import fs from 'node:fs';
import path from 'node:path';

const args = process.argv.slice(2);
const file = args[0];
if (!file) {
  console.error('usage: node tools/check.mjs storyboard.json [--beats beats.json]');
  process.exit(1);
}
const bi = args.indexOf('--beats');
const board = JSON.parse(fs.readFileSync(file, 'utf8'));
const beatsFile = bi >= 0 ? args[bi + 1] : board.song?.beats;
const beats = beatsFile && fs.existsSync(beatsFile) ? JSON.parse(fs.readFileSync(beatsFile, 'utf8')) : null;

const fps = board.fps ?? 60;
const bpm = board.bpm;
const beatSec = 60 / bpm;
const fails = [];
const warns = [];

const parseBB = (s, what) => {
  const m = /^(\d+)\.(\d+)(\+?)$/.exec(String(s));
  if (!m || Number(m[2]) < 1 || Number(m[2]) > 4) {
    fails.push(`${what}: "${s}" is not bar.beat (beat 1-4, "+" for the and)`);
    return 0;
  }
  return (Number(m[1]) - 1) * 4 + (Number(m[2]) - 1) + (m[3] ? 0.5 : 0);
};
const words = (lines) => (lines ?? []).join(' ').split(/\s+/).filter(Boolean);
const TEXT = new Set(['claim', 'tagline']);
const CAPTIONED = 'captioned'; // words over the product: counts as half text, never as a slide

if (!bpm) fails.push('storyboard needs "bpm"');
if (!Number.isInteger(board.bars) || board.bars % 4 !== 0) fails.push(`length: ${board.bars} bars is not whole 4-bar phrases (8, 12 and 16 are the usual)`);
else if (![8, 12, 16].includes(board.bars)) warns.push(`length: ${board.bars} bars; 8, 12 or 16 bars is a whole musical phrase`);

const ring = board.ring ?? 0;
const total = board.bars * 4 * beatSec + ring;
if (board.limit && total > board.limit + 1e-6) fails.push(`length: ${total.toFixed(2)} s with the ring-out, over the ${board.limit} s limit; take the shorter phrase and spend the spare on the ring`);
if (ring > 2) warns.push(`ring: ${ring} s after the last bar; 1 to 1.5 s rings out, more drags`);

const shots = board.shots ?? [];
const starts = shots.map((s, i) => {
  if (String(s.at).endsWith('+')) fails.push(`shot ${i + 1}: cut at ${s.at} sits on an "and"; cuts go on beats`);
  return parseBB(s.at, `shot ${i + 1}`);
});
const endBeat = board.bars * 4;
if (starts[0] !== 0) fails.push('the first shot must start at 1.1');
starts.forEach((b, i) => {
  if (i && b <= starts[i - 1]) fails.push(`shot ${i + 1} starts before or with shot ${i}`);
});

const rows = [];
let textBeats = 0;
shots.forEach((s, i) => {
  const beatsLong = (i + 1 < shots.length ? starts[i + 1] : endBeat) - starts[i];
  const sec = beatsLong * beatSec;
  const subs = s.sub === undefined ? [] : Array.isArray(s.sub) ? s.sub : [s.sub];
  const w = [...words([...(s.lines ?? []), ...subs]), ...(s.eyebrow ? ['(eyebrow)'] : [])];
  let need = '';
  if (beatsLong < 1) fails.push(`shot ${i + 1}: shorter than a beat`);
  if (beatsLong > 8) warns.push(`shot ${i + 1} (${s.kind}): ${beatsLong} beats; past two bars the pace drops`);
  if (TEXT.has(s.kind)) {
    textBeats += beatsLong;
    const lines = s.lines ?? [];
    if (!lines.length) fails.push(`shot ${i + 1}: a ${s.kind} with no lines`);
    if (lines.length > 2) fails.push(`shot ${i + 1}: ${lines.length} lines; a claim screen holds two at most`);
    lines.forEach((l, j) => {
      const n = words([l]).length;
      if (n > 8) fails.push(`shot ${i + 1} line ${j + 1}: ${n} words; eight at most, six reads better`);
      else if (n > 6) warns.push(`shot ${i + 1} line ${j + 1}: ${n} words; six or fewer reads at a glance`);
    });
    if (subs.length) {
      const n = words(subs).length;
      const most = subs.length > 1 ? [12, 16] : [10, 14];
      if (n > most[1]) fails.push(`shot ${i + 1} sub: ${n} words; ${subs.length > 1 ? 'a body says the fact and the reason in twelve' : 'a subhead says why in ten'} or fewer`);
      else if (n > most[0]) warns.push(`shot ${i + 1} sub: ${n} words; ${most[0]} or fewer`);
      const ats = s.subAt === undefined ? [] : Array.isArray(s.subAt) ? s.subAt : [s.subAt];
      ats.forEach((at, k) => {
        // a line landing on a later beat has only the rest of the hold to be read in, with the lines after it
        const from = parseBB(at, `shot ${i + 1} subAt`);
        const until = i + 1 < shots.length ? starts[i + 1] : endBeat;
        const left = (until - from) * beatSec;
        const rest = words(subs.slice(k)).length;
        const needSub = 0.3 + 0.2 * rest;
        if (from < starts[i] || from >= until) fails.push(`shot ${i + 1}: subAt ${at} is outside the shot`);
        else if (left + 1e-6 < needSub) fails.push(`shot ${i + 1} sub: ${rest} words from ${at} to the cut is ${left.toFixed(2)} s; needs ${needSub.toFixed(2)} s (cut words, or land it a beat sooner)`);
      });
    }
    const needSec = Math.max(1.2, 0.3 + 0.2 * w.length);
    const budget = Math.max(0, Math.floor((sec - 0.3) / 0.2 + 1e-6));
    need = `${w.length}/${sec + 1e-6 >= 1.2 ? budget : 0}`;
    if (sec + 1e-6 < needSec) fails.push(`shot ${i + 1}: ${w.length} words held ${sec.toFixed(2)} s; needs ${needSec.toFixed(2)} s to be read`);
    const accents = w.filter((x) => /^_.*_[.,!?;:]*$/.test(x)).length;
    if (accents > 1) warns.push(`shot ${i + 1}: ${accents} accented words; one carries more`);
    const prev = shots[i - 1];
    if (prev && TEXT.has(prev.kind) && s.kind === 'claim') warns.push(`shots ${i} and ${i + 1}: two text screens in a row; show the first one working before the next claim`);
    if (s.kind === 'claim' && !subs.length && !/\?\s*$/.test(lines[0] ?? '')) {
      // a feature screen is a headline over a subhead that says why it matters; two equal lines read as a slide
      warns.push(`shot ${i + 1}: a claim with no "sub"; put why it matters (a consequence or a number) in a subhead, not a second line at the same size`);
    }
  } else if (!s.shows) warns.push(`shot ${i + 1} (${s.kind}): say what it "shows"`);
  if (s.kind === CAPTIONED) {
    textBeats += beatsLong / 2;
    if (!(s.lines ?? []).length) warns.push(`shot ${i + 1}: a captioned proof with no lines`);
  }
  rows.push({n: i + 1, at: s.at, kind: s.kind, sec, frame: Math.round(starts[i] * beatSec * fps), need, text: [...(s.eyebrow ? [`[${s.eyebrow}]`] : []), ...(s.lines ?? []), ...subs.map((x) => `(${x})`)].join(' / ') || s.shows || ''});
});
const last = shots[shots.length - 1];
if (last && last.kind !== 'end') warns.push('the film should end on its end card (kind "end")');
const share = textBeats / endBeat;
if (share < 0.3) warns.push(`text screens fill ${(share * 100).toFixed(0)}% of the film; say what it does and why it matters more often`);
if (share > 0.6) warns.push(`text screens fill ${(share * 100).toFixed(0)}% of the film; it is turning into slides, show more`);

const pad = (s, n) => String(s).padEnd(n);
const ringNote = ring ? ` + ${ring} s ring = ${total.toFixed(2)} s` : '';
console.log(`${board.film ?? file}: ${board.bars} bars at ${bpm} BPM = ${(endBeat * beatSec).toFixed(2)} s${ringNote}, ${shots.length} shots, text ${(share * 100).toFixed(0)}% of the time\n`);
console.log(`${pad('#', 3)}${pad('at', 6)}${pad('kind', 9)}${pad('frame', 7)}${pad('secs', 6)}${pad('words', 7)}what     (words: used/the most this hold can be read in)`);
for (const r of rows) console.log(`${pad(r.n, 3)}${pad(r.at, 6)}${pad(r.kind, 9)}${pad(r.frame, 7)}${pad(r.sec.toFixed(2), 6)}${pad(r.need, 7)}${r.text.slice(0, 70)}`);

for (const h of board.hits ?? []) parseBB(h.at, `hit "${h.what}"`);

// the keys written in the film's code, as beats from 1.1: G.bar(bar, beat) and G.b(n) with literal numbers
const dir = path.dirname(path.resolve(file));
const code = fs.readdirSync(dir).filter((f) => f.endsWith('.tsx')).map((f) => fs.readFileSync(path.join(dir, f), 'utf8')).join('\n');
if (code) {
  const keys = new Set();
  for (const m of code.matchAll(/G\.bar\(\s*(\d+(?:\.\d+)?)\s*(?:,\s*(\d+(?:\.\d+)?)\s*)?\)/g)) keys.add((Number(m[1]) - 1) * 4 + (Number(m[2] ?? 1) - 1));
  // G.b(21 + i * 0.5) in a loop counts its first beat
  for (const m of code.matchAll(/G\.b\(\s*(\d+(?:\.\d+)?)\b/g)) keys.add(Number(m[1]));
  for (const h of board.hits ?? []) {
    const b = parseBB(h.at, 'hit');
    if (!keys.has(b)) warns.push(`hit ${h.at} ("${h.what}"): no key at its beat in the film's code (G.bar(...) or G.b(${b})); if the key moved, move the hit, or the hits sheet checks the wrong frame`);
  }
}
if (beats?.window?.length) {
  // the phrase downbeats first: the drop, each new phrase, and the downbeat after the last bar (under the end card)
  const used = new Set([...starts, ...(board.hits ?? []).map((h) => parseBB(h.at, 'hit'))].map((b) => Math.round(b * 2) / 2));
  const at = (r) => (r.bar - 1) * 4 + (r.beat - 1);
  const phrases = beats.window.filter((r) => r.beat === 1 && (r.bar - 1) % 4 === 0 && at(r) <= endBeat);
  console.log('\nthe phrase downbeats (the biggest changes go here):');
  for (const r of phrases) {
    const n = at(r);
    const what = n === endBeat ? (ring ? 'rings under the end card' : 'the film stops before it; give it a ring-out (storyboard "ring")') : used.has(n) ? 'cut or hit' : '— nothing; a phrase downbeat wants the biggest change';
    console.log(`  ${r.bar}.${r.beat}  ${r.t.toFixed(2)} s  f${r.frame}  ${what}`);
  }
  // the music's hardest hits inside the film: where something should land or cut
  const inFilm = beats.window.filter((r) => r.t < endBeat * beatSec - 1e-6);
  const score = (r) => r.snare + r.cymbal + r.kick * 0.5;
  const ranked = [...inFilm].sort((a, b) => score(b) - score(a));
  const top = ranked.slice(0, Math.max(6, Math.round(board.bars * 0.75)));
  const next = ranked[top.length];
  const flat = next && score(top[top.length - 1]) - score(next) < 0.05 * score(top[0]) && score(top[top.length - 1]) > 0.85 * score(top[0]);
  if (flat) {
    const back = inFilm.filter((r) => r.beat === 2 || r.beat === 4);
    const loud = back.filter((r) => score(r) > 0.85 * score(top[0])).length;
    console.log(`\nthe hardest hits are a steady pattern (${loud} of ${back.length} backbeats within 15% of each other, as on a click track):`);
    console.log('  no single hit stands out; land the moves on the backbeats where the story turns, and keep claim screens quiet');
    console.log('  (a claim can still mark its backbeat: the second line landing, or the accent word lighting up with accentAt)');
  } else {
    console.log('\nthe hardest hits in the music, and what lands on them:');
    for (const r of top.sort((a, b) => a.t - b.t)) {
      const n = at(r);
      const shot = shots[starts.findLastIndex((b) => b <= n)];
      const quiet = shot && TEXT.has(shot.kind) ? "; inside a claim: land its second line here, or light its accent (accentAt)" : '';
      const what = used.has(n) ? 'cut or hit' : `— nothing; worth a cut or a landing${quiet}`;
      console.log(`  ${r.bar}.${r.beat}  ${r.t.toFixed(2)} s  f${r.frame}  ${what}`);
    }
  }
  if (Math.abs((beats.bpm ?? bpm) - bpm) > 0.05) fails.push(`storyboard bpm ${bpm} but the song is ${beats.bpm}`);
}

console.log('');
for (const w of warns) console.log(`warn  ${w}`);
for (const f of fails) console.log(`FAIL  ${f}`);
console.log(fails.length ? `\n${fails.length} failing, ${warns.length} warnings` : `\nall rules pass, ${warns.length} warnings`);
process.exit(fails.length ? 1 : 0);
