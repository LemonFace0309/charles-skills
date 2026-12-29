# Transitions

Contents: Pick the transition · Timing · Rules for every one · Gold

The change is the moment the card exists for, so it's the best-made move in the clip: the part itself folds, rolls, travels or turns into its new state, the way the finished interface would do it. Pick it by what happens to the part, never by what looks impressive.

## Pick the transition

```
What happens to the part on my word?
├── It goes
│   ├── It had its own line or row (helper text, a banner, a filter bar)
│   │   └── FOLD: it fades in the first third as its height closes, and everything under it
│   │       glides up on the same curve. The panel shrinks with it
│   ├── It sat beside something that stays (a badge, a dot, an emoji)
│   │   └── LEAVE: it shrinks to 0.88 and fades where it stands, and nothing else moves
│   ├── It sat inside a line of text (a symbol, a word)
│   │   └── LEAVE, and the gap it held closes as the words on its right slide in
│   └── It's a line or a bar (a coloured border, a divider)
│       └── DRAW BACK along its length, the way it would have been drawn
├── Its words change (a label, a heading, a button)
│   └── ROLL: the old words leave upward behind a mask as the new ones come up from under it.
│       A button resizes to its new words over the same time
├── It turns into something else in the same place (an emoji into an icon, a checkbox into a switch)
│   └── SWAP: the old one shrinks and blurs out as the new one comes up from 0.7
├── It moves or grows (a total to its button, a hit area to the row, Delete away from Save)
│   └── CARRY: it travels there itself, whole and on top, on a plain ground of its own so what it
│       crosses never shows through. The agent takes it when it has a corner or an edge to hold
├── Several layers become one (dialogs, sheets)
│   └── STACK DOWN: the top one shrinks into the control it was opened from, the next follows
│       90 ms later, and what they held opens there
├── Many sizes, gaps or positions settle into a few
│   └── SETTLE: every line glides to its place at once, each with its value changing beside it
├── A colour across the whole subject
│   └── SWEEP (`marks.md`)
└── Something loads (a photo into its box, a skeleton into rows)
    └── RESOLVE: the shape holds still and its content fades up inside it, row by row
```

## Timing

- **What leaves or arrives** runs 0.26-0.36 s on `E.out`: it answers my word at once.
- **What travels, resizes or folds** runs 0.36-0.46 s on `E.inOut`; a part or a line crossing the whole card takes 0.44-0.55 s on `E.travel`.
- **Several of the same thing** go 45-60 ms apart, top to bottom, and the last lands by T + 0.6. Why: closer than that reads as one jump, and further apart the last is still moving as I start the next line.
- **The faded rest comes back** from T + 0.3 to T + 0.58, so the after is seen whole for at least half a second.
- **The Before/After tab turns over at T + 0.12,** as the marks go green. Why: a paused frame that says After over red marks calls the flaw the fix.

## Rules for every one

- **One transition per card,** and one curve for everything it moves: what folds and what closes up over it share a curve and a length.
- **The part stays the same element.** Never cross-fade two layouts: for a moment both are there and neither can be read.
- **Nothing decorates it:** no bounce, overshoot, spin, flash or zoom, and no blur over 4 px or outside a swap.
- **It starts from what's on screen.** Never reset the scene to replay it.
- **A second round** ("critique it, then delete more") is the same transition again on the next part, 0.45 s later, never a new kind of move.

## Gold

`examples/clean-list.jpg`: twenty cards a moment before their change and at the end. Their scenes, when the claude-editing repository is present: `videos/eradicating-ai-slop/unslop-ui/explainers/scenes/src/`, a card per transition in the tree (fold 02 and 05, leave 06 and 13, draw back 01, roll 04 and 16, swap 12, carry 08, 09 and 20, stack down 03, settle 17, sweep 11, resolve 07 and 10). The kit's `leave`, `arrive`, `swap` and `roll` draw them (`kit.md`).
