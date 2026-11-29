# charles-print-japanese-swiss

<p align="center">
<img src="examples/first-sunrise.jpg" width="32%" alt="A poster on bone paper: a black-and-white photograph of Mount Fuji with a large red sun behind its summit, 初日の出 set vertically down the right, First sunrise top left, and a timeline of the first sunrise of 2026 at Fuji's summit, Cape Inubō and Tokyo along the bottom">
<img src="examples/pine-trees-at-new-year.jpg" width="32%" alt="A se-tenant pair of tall stamps on black: one panel from each of Hasegawa Tōhaku's Pine Trees screens, one red sun across the perforations between them, titled Pine Trees and at New Year">
<img src="examples/sakurajima.jpg" width="27%" alt="A tall poster: the volcano Sakurajima in black and white with a red sun behind it, 桜島 down the right, Sunrise from the volcano top left, and a timeline of when the first sunrise clears the volcano at four places in Kagoshima">
</p>

Japanese Swiss posters and stamps: one red sun behind a real black-and-white photograph or ink painting, bone paper,
Japanese set top to bottom, and a few true facts in small type.

```bash
npx skills add LemonFace0309/charles-skills --skill charles-print-japanese-swiss
```

Add `-g` to install it for every project, or copy this folder into `~/.claude/skills/` (Claude Code) or
`~/.agents/skills/` (Codex).

## What it does

- Starts from a fact the sun can stand for: when it rises over the place, where it reaches first, when the work is
  shown. The disc is the idea, not decoration
- Finds a real photograph (CC0) or ink painting (museum open access) and prints it in one black: a photographer's
  colour filter, a tone curve that sends haze and snow to bare paper, and the sky cut along a traced skyline so the
  sun sits behind the mountain
- Sets the Japanese vertically and checks every line for meaning, reading and setting; the English and the numbers
  are facts with a source, drawn to scale where they are numbers
- Renders it as a poster, a tutorial poster in seven steps, or a stamp pair, and checks it beside the best work in
  the style at phone size

All three pieces at the top came out of it; the third was made by an agent given only the skill. Every word on
them is live type, and nothing in them is generated.

## Try it

```text
/charles-print-japanese-swiss a poster about the first sunrise of the year on Mount Fuji
/charles-print-japanese-swiss a stamp pair from Tōhaku's Pine Trees screens
/charles-print-japanese-swiss a poster of Sakurajima I could hang
```

## Needs

Node 18+, Google Chrome and the npm package `playwright-core` (`npm install` in `kit/`). Python 3 with Pillow and
NumPy for the tools in `style/tools/`. Pictures, fonts and the study references download on first use.

Part of the `charles-print-*` family: `charles-print-design` picks the style, `charles-print-stamps` owns stamp
sets and finishes.
