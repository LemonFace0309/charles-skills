# charles-print-stamps

<p align="center">
<img src="examples/anemone-foil.jpg" width="49%" alt="A stamp on black: the etched lines of a 1690 anemone stamped in holographic foil on a black panel inside a bone margin">
<img src="examples/tiger-lily-pair.jpg" width="49%" alt="A se-tenant pair on oxblood: a tiger lily shut and open, from an 1873 chromolithograph">
</p>

Postage stamps as printed objects: real teeth, real type, a picture cropped to mean something, and foil when you
want it.

```bash
npx skills add LemonFace0309/charles-skills --skill charles-print-stamps
```

Add `-g` to install it for every project, or copy this folder into `~/.claude/skills/` (Claude Code) or
`~/.agents/skills/` (Codex).

## What it does

- Starts from an idea, not a frame: what the stamp says about its subject, and how the crop or the set shows it
- Builds the object to measured numbers: a single, a se-tenant pair, a strip, a block of four or a cluster, with 11 to
  21 teeth a side, a bone margin and a ground drawn from the picture
- Sets every word as live type, and fills the small type with facts you can check against the picture
- Lays a finish through the artwork's own shapes: holographic, gold, silver or copper foil, liquid chrome, frosted
  glass, a prism, a blind emboss
- Renders at 2160 x 2700 with a phone-size copy, and can write the build step by step for a tutorial

## Try it

```text
/charles-print-stamps a stamp set for my coffee roastery, four origins
/charles-print-stamps a holographic foil stamp of a stag beetle from an old engraving
/charles-print-stamps turn this poster into a stamp: ./poster.png
```

## Needs

Node 18+, Google Chrome and the npm package `playwright-core` (`npm install` in `kit/`). Fonts and pictures are
free and download as you go.

## Pairs with

A style gives the stamp its look: [charles-print-botanical](../charles-print-botanical/) for old plant plates.
[charles-print-design](../charles-print-design/) picks the style for you.

## Credits

The bar it's held to is Alex Socoloff's "Stamps I created vol. 1" ([produx.design](https://produx.design)). It takes
the art direction, never his pictures or words. The example plates are J. B. Monnoyer, *Bouquet*, about 1690
(Cleveland Museum of Art, CC0) and *Lilium tigrinum splendens* from *Flore des serres et des jardins de l'Europe*,
vol. 19, Ghent 1873 (Missouri Botanical Garden, via the Biodiversity Heritage Library; public domain).
