# charles-print-design

<p align="center">
<img src="examples/first-week-of-june.jpg" width="32%" alt="A botanical stamp on a deep red ground: a bouquet of foxglove, pansies, a poppy and a peony from Prévost's 1805 plate, titled First week of June">
<img src="examples/east-river-bridge.jpg" width="27%" alt="A neo-Swiss poster: a 1982 survey photograph of the Brooklyn Bridge's Manhattan tower in black and white, the river printed in cobalt, the headline East River Bridge in compressed black capitals">
<img src="examples/first-sunrise.jpg" width="32%" alt="A Japanese Swiss poster on bone paper: Mount Fuji in black and white with a large red sun behind its summit, 初日の出 set vertically down the right, and a timeline of the first sunrise of 2026 along the bottom">
</p>

Tell it what poster or stamp you want and it sends you to the print style that makes it.

```bash
npx skills add LemonFace0309/charles-skills --skill charles-print-design
```

Add `-g` to install it for every project, or copy this folder into `~/.claude/skills/` (Claude Code) or
`~/.agents/skills/` (Codex).

## What it does

- Reads your request, or a reference image, for the look, and picks one of the styles under "Pairs with"
- Decides the format (a poster, a stamp, a set of stamps) and any finish (foil, chrome, glass, prism)
- Hands off to the one skill that owns that look, and asks you once when two looks fit

It also holds the kit the whole family renders with: layered HTML, live type, generated paper and ink, real
perforations.

## Try it

```text
/charles-print-design a stamp of foxgloves with holographic foil
/charles-print-design a poster for our studio's open day, something Swiss and grainy
/charles-print-design which style is this? ./reference.jpg
```

## Needs

Nothing itself. The skills it hands off to need Node 18+, Google Chrome and `playwright-core`.

## Pairs with

The styles it routes to:

- [charles-print-botanical](../charles-print-botanical/): real botanical plates, printed as their period would have printed them
- [charles-print-japanese-swiss](../charles-print-japanese-swiss/): bone, black and one red sun behind a real photograph
- [charles-print-neo-swiss](../charles-print-neo-swiss/): a real photograph or a grainy gradient under a grotesk headline

[charles-print-stamps](../charles-print-stamps/) makes the stamp itself and its finishes for every style. For a
poster built on one witty picture for a brand, use [charles-create-posters](../charles-create-posters/).

## Credits

The family is held to Alex Socoloff's posters and stamps ([produx.design](https://produx.design)). It takes the art
direction, never his pictures or words.
