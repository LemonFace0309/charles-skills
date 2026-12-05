# charles-visual-essence

<!-- TODO before it goes public: real output under the title, from a run that passed. Use a section of its essence
     page that shows none of the source's work (a rules card with our crops, or the palette strip and the rounds
     table), about 1,200 px wide and under 400 KB. -->

Give it a set of work you love, and it tells you what the look is called and why it works, then writes a guide that
lets an agent make new pieces in it, and keeps testing that guide until blind critics can't tell the new pieces from
the originals.

```bash
npx skills add LemonFace0309/charles-skills --skill charles-visual-essence
```

Add `-g` to install it for every project, or copy this folder into `~/.claude/skills/` (Claude Code) or
`~/.agents/skills/` (Codex).

## What it does

- Names the look and every effect on it (is that film grain or halftone? a duotone or a colour grade?), each one
  proven with a zoomed-in crop.
- Measures what makes it work: the colours and how much of each, the type sizes, how much of the canvas is left
  empty, the grain. Then it makes a quick copy the way most people would and compares, so the guide only keeps the
  rules a copy gets wrong.
- Proves it: fresh agents make new pieces from nothing but the guide, and a blind critic, told some pieces are
  copies, tries to pick them out from the originals. Whatever gives them away gets fixed in the guide, round after
  round, until it stops improving. If you only want to know what a style is called and why it works, it stops before
  this part, so it's quick.

## Try it

```text
/charles-visual-essence these 15 posters by the same designer on X: <links>
/charles-visual-essence what's the aesthetic on this Pinterest board called, and how would I make it myself?
/charles-visual-essence this landing page's style, so I can build my own pages in it
```

## Needs

Python 3 with Pillow and NumPy, and Chrome. ffmpeg if the reference is a video. Proving the guide runs several
rounds of agents, and an image model when the look is photographic, so it takes a while. Naming and measuring alone
is much quicker.

## Pairs with

- **charles-create-graphics** makes posters in the looks it already has. A new look's guide from here can become one
  of them.
- **charles-color-analysis** goes deeper when the colour is the question.

## Credits

Inspiration from [ibelick's extract-taste](https://github.com/ibelick/skills/tree/main/skills/extract-taste) and
[Easya's three steps for AI pictures that don't look AI](https://x.com/Callmeeasya/status/2128324951598129251), plus my own ideas.
