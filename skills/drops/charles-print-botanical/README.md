# charles-print-botanical

<p align="center">
<img src="examples/first-week-of-june.jpg" width="49%" alt="A single stamp on a deep red ground: a bouquet of foxglove, pansies, a poppy and a peony from Prévost's 1805 plate, titled First week of June">
<img src="examples/tiger-lily-pair.jpg" width="49%" alt="A se-tenant pair of stamps on oxblood: a tiger lily shut and open, from an 1873 chromolithograph">
</p>

Botanical stamps and posters made from real plates of the 1600s to 1800s, cropped hard on bone paper and set with
small serif type.

```bash
npx skills add LemonFace0309/charles-skills --skill charles-print-botanical
```

Add `-g` to install it for every project, or copy this folder into `~/.claude/skills/` (Claude Code) or
`~/.agents/skills/` (Codex).

## What it does

- Finds a real plate for your subject in open museum collections (Cleveland, the Rijksmuseum, the Biodiversity
  Heritage Library) and credits it in its own imprint line. Nothing is generated
- Lifts the plate's old paper away and sinks the art into fresh bone paper, so the whites are paper and the blacks
  are ink
- Crops into the plate until one bloom carries the sheet, then sets a title, a value and a few true words: the
  species you can see, the painter, the place and the year
- Renders it as a stamp, a set of stamps or a poster, and checks it beside the best work in the style at phone size

Both pieces at the top came out of it. Every word on them is live type.

## Try it

```text
/charles-print-botanical a stamp of tiger lilies
/charles-print-botanical a block of four stamps about the mushrooms of an English wood
/charles-print-botanical a poster for our garden open day with peonies, "Open Garden, 14 June"
```

## Needs

Node 18+, Google Chrome and the npm package `playwright-core` (`npm install` in `kit/`). Python 3 with Pillow for
the contact sheets of search results. The plates and fonts are free and download as you go.

## Pairs with

[charles-print-stamps](../charles-print-stamps/) for sets, grounds and foil, and
[charles-print-design](../charles-print-design/) if you're not sure which print style you want.

## Credits

The bar it's held to is Alex Socoloff's stamps ([produx.design](https://produx.design)). It takes the art direction,
never his pictures or words. The plates in the examples are J. L. Prévost, *Collection des fleurs et des fruits*,
Paris 1805 (Cleveland Museum of Art, CC0), with a hoverfly from Jacob Hoefnagel's *Diversae insectarum volatilium
icones*, 1630 (Rijksmuseum, public domain), and *Lilium tigrinum splendens* from *Flore des serres et des jardins de
l'Europe*, vol. 19, Ghent 1873 (Missouri Botanical Garden, via the Biodiversity Heritage Library; public domain).
