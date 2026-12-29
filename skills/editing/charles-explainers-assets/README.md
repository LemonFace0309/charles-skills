# charles-explainers-assets

![Three fixes in motion: a late photo pushes a button out from under the cursor until its space is kept, three stacked dialogs drop into one, and an agent cursor drags a tiny View link out to the whole row](examples/three-fixes.webp)

Builds the visual for each point you make in a reel, timed to your words, in one clean look.

```bash
npx skills add LemonFace0309/charles-skills --skill charles-explainers-assets
```

Add `-g` to install it for every project, or copy this folder into `~/.claude/skills/` (Claude Code) or
`~/.agents/skills/` (Codex).

## What it does

- Picks the form each line needs: a fix that flips from before to after on your word, a principle side by side
  without it and with it, the real thing marked in red, or a term's definition above a demo
- Shows a real screen on a calm ground and puts the eye on the flaw: everything else fades, then a line, a box, a
  highlight or an agent cursor marks it, red while it's wrong and green once it's fixed
- Makes the fix in one smooth move, picked by what happens to the part: it folds away, rolls over to new words, turns
  into another control, or travels to where it belongs
- Sizes each clip for its slot in your edit, and keeps it simple enough to read in the second or two a phone viewer
  gets
- Checks every clip at phone size and frame by frame around the change

## Examples

At the top, three cards from my list of 20 ways to unslop your UI: "Prevent layout shift", "Never nest modals" and
"Make the full row clickable". All twenty, each a moment before its change and after it:

![Twenty pairs of interface cards, before and after: colored borders gone from a list, helper text folded out of a form, a purple plan card turned plain, emojis turned into icons, seven font sizes settled into three](examples/clean-list.jpg)

When a line teaches a line of CSS, the card carries its code. From my practical design tips reel, "Keep delete far away
from the save button": the agent moves Delete on the word, and the one value that changed lights up.

<p align="center">
<img src="examples/clean-before.jpg" width="49%" alt="Before: an Edit project dialog whose Delete button sits right beside Cancel and Save, a purple Agent cursor on it, and the CSS margin-right: 0 under it">
<img src="examples/clean-after.jpg" width="49%" alt="After: Delete has moved to the far left, away from Save, and the CSS now reads margin-right: auto, with the new value highlighted">
</p>

## Try it

```text
/charles-explainers-assets a before and after for "use tabular numbers", for a 1080x960 card
/charles-explainers-assets a card for every item of script.md, my 20-tip list reel
/charles-explainers-assets these explainer cards are too busy, you can't tell what changed
```

## Needs

Bun, Google Chrome and ffmpeg.

## Pairs with

- [charles-claude-editing](../charles-claude-editing/), which asks for these at the size its layout needs
- [charles-reel-plans](../charles-reel-plans/), which puts the finished cards into the plan page's mockup of the reel

## Credits

My own ideas, with inspiration from gokhan's
[How to unslop your UI](https://x.com/gkurttech/status/2136014514784989589) videos. The cards' photos are by Bernhard,
Barney Goodman, Tom Crew, khloe arledge and feey on Unsplash and Natalia S on Pexels.
