# charles-explainers-assets

<p align="center">
<img src="examples/clean-before.jpg" width="49%" alt="Before: an Edit project dialog whose Delete button sits right beside Cancel and Save, a purple Agent cursor on it, and the CSS margin-right: 0 under it">
<img src="examples/clean-after.jpg" width="49%" alt="After: Delete has moved to the far left, away from Save, and the CSS now reads margin-right: auto, with the new value highlighted">
</p>

Builds the visual for each point you make in a reel, timed to your words, in one clean look.

```bash
npx skills add LemonFace0309/charles-skills --skill charles-explainers-assets
```

Add `-g` to install it for every project, or copy this folder into `~/.claude/skills/` (Claude Code) or
`~/.agents/skills/` (Codex).

## What it does

- Picks the form each line needs: a fix that flips from before to after on your word, a principle side by side
  without it and with it, the real thing marked in red, or a term's definition above a demo. In a fast list, each
  card is the after alone
- Shows the real component on a calm ground, and points at what changes with lines, boxes and an agent cursor that
  makes the change, red while it's wrong and green once it's fixed
- Sizes each clip for its slot in your edit, and keeps it simple enough to read in the second or two a phone viewer
  gets
- Checks every clip at phone size and frame by frame around the change

## Examples

At the top, from my practical design tips reel: "Keep delete far away from the save button." The agent cursor moves
Delete to the far left on the word, and the one CSS value that changed lights up. More from the same reel, each a
moment before and after its word:

![Nineteen before and after pairs: a zigzag line that straightens as text aligns left, a hatched gap that closes, brackets round the words that change, an agent cursor relabelling a button](examples/clean-marks.jpg)

## Try it

```text
/charles-explainers-assets a before and after for "use tabular numbers", for a 1080x960 card
/charles-explainers-assets a teaching visual for every line of script.md
/charles-explainers-assets these explainer cards are too busy, you can't tell what changed
```

## Needs

Bun, Google Chrome and ffmpeg.

## Pairs with

- [charles-claude-editing](../charles-claude-editing/), which asks for these at the size its layout needs
- [charles-reel-plans](../charles-reel-plans/), which puts the finished cards into the plan page's mockup of the reel
