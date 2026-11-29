# The stamp as an object

The numbers a stamp keeps whatever its style. They were measured on fifteen reference stamps and then corrected by
blind judges who ranked ours beside them; each carries its reason, so you can tell when a case falls outside it.
Sizes are CSS px on the 1080 x 1350 canvas.

**Contents:** Forms and sizes · One peak · Paper, teeth, margin · Ground and shadow · Edges · Where the type goes ·
Type sizes · Words · Cancellation · Sets · What the render must show

## Forms and sizes

First the form, from what the stamp says:

| Form | Use it when | Sheet (`w` x `h`) | `perf` | Template |
| --- | --- | --- | --- | --- |
| Single | One subject, one picture | by the subject's shape, below | | `stamp` |
| Se-tenant pair | Two halves of one idea: before and after, shut and open, question and answer | 904 x 670, `cols="2"` | 28 | `pair` |
| Strip of three | A sequence or a rising order | 906 x 606, `cols="3"` | 25 | `strip` |
| Block of four | One grid, four of a kind | 864 x 850, `cols="2" rows="2"` | 21.6 | `block` |
| Cluster | A collection: one hero and one or two smaller relatives overlapping its corners | hero about 660 x 660, smalls about 240 x 296 | 30, 17 | three `print-stamp` elements |

Then, for a single stamp, the shape. It comes from the silhouette of what you keep of the picture: measure the
subject's width over its height on the grid (`print.mjs grid`).

```
Width over height of the subject you keep
├── over 1.2 (a spread moth, a branch, a fish)        → landscape 900 x 600, perf 30
├── 0.85 to 1.2 (one bloom face on, a wreath, a word)  → square 760 x 760, perf 34, or 680 x 850, perf 32, when the
│                                                        type needs a band of its own
├── 0.5 to 0.85 (a bouquet, a plant, a figure)         → portrait 600 x 900, perf 30
└── under 0.5 (one stem, a tower)                      → slit 453 x 1056, perf 34
```

Change `w` and `h` on `<print-stamp>`, centre it (`left` = (1080 - w) / 2, `top` = (1350 - h) / 2) and resize the
keyline and picture box to keep the margin. Why the shape follows the subject: a wide creature in a tall frame is
either shrunk until it floats or clipped at both sides, and blind judges named both ("a tight image box, not a
decided bleed").

- A single stamp covers 33 to 42% of the canvas. Why: at 28% two blind judges in a row called ours small and safe,
  and its small type was dust on a phone; over 46% it stops reading as a stamp on a ground.
- A set is 80 to 86% of the canvas width. Why: a set at 70% is the dullest thing in a feed; the ground still keeps
  about 40% of the canvas.
- Never invent a set to fill space. The form has to mean something (the table's middle column), or it is one stamp.

## One peak

Open the phone copy and name the ONE thing you see first. If you cannot, nothing is big enough.

- On a single stamp the peak is the lead subject: one bloom, one face, one creature, one word. Alone in its frame it
  is 55% of the frame's width or more; in a bouquet the mass covers 55 to 70% of the frame (the render prints the
  share).
- On a set, the same grid repeated at one size is flat however good each crop is. The peak of a set is a picture:
  ONE picture running across the gutters so the perforations cut it, or one stamp that leads (the largest subject,
  the set's name).
- The words that carry the idea are never small beside the numerals: a title is at least 0.6 of the value's size.
  Why: a judge found a block's titles "a third the height of the numerals" when the titles were the whole idea.

## Paper, teeth, margin

- **Paper is bone, never white:** oklch(0.87 to 0.94, 0.02 to 0.04, 71 to 89), for example `#F3EAD9`, `#EFE5D2`,
  `#E9E0D1`. Why: white paper looks like a screen. Special papers (all-over red, grey, a black panel inside a bone
  margin) are a style's decision.
- **Teeth:** 11 to 24 across the short side of one stamp, a pitch of 2.0 to 3.2% of the canvas width (21 to 34 px).
  `hole` 0.55 to 0.6. Why: fewer than 10 reads as a ticket or a coupon; more than 24 turns to fuzz on a phone. The
  renderer prints the count: read it.
- **Corners** end in a full tooth (`corner="tooth"`, the default). `round="0.25"` for crisp teeth; `round="1"` for
  the soft wavy edge of an old stamp, only with aged paper (`age="0.4"`).
- **Margin:** 5 to 7% of the stamp's width of bare paper between the teeth and anything printed (34 px on a 600 px
  stamp). Why: on a real sheet the design never reaches the perforation line; art that touches the teeth is the
  fastest tell of a fake. A hairline keyline (`.keyline`, 1 px, 70% opacity) may mark that edge, or the picture's
  own edge does. In a sheet, each cell keeps its own margin, so the gutter sits in double margin.

## Ground and shadow

One flat colour, chosen by this tree:

```
Does the picture hold one hot colour (a red poppy, a blue robe, an orange sun)?
├── Yes, as an accent (under a third of the stamp) → the ground is that colour, sampled from the picture
│     with `print.mjs palette` (colour echo) and then DEEPENED: lightness 0.40 to 0.50, and at least 0.08 below
│     the lead subject's own (the lightness of the most chromatic palette colour that belongs to it), so the
│     subject on the stamp stays brighter than the field around it
├── Yes, and it fills a third of the stamp or more → the ground is the picture's DARKEST colour
│     (lightness 0.2 to 0.3: an oxblood under vermilion lilies), so the picture stays the brightest thing
├── The stamp itself is dark or printed all over → black ground
└── No (the picture is many-coloured or monochrome)
      ├── a set → bone ground #F2EADD, or a deep green drawn from the picture's leaves
      └── a single stamp → black ground
```

- Never put a single bone stamp on a bone ground. Why: measured beside the references, it disappears at phone size;
  their bone-on-bone pieces are all sets 78% of the canvas wide or more.
- The ground never outshouts the picture. If the ground is the first thing you see on the phone copy, darken it.
- `shadow="soft"` on a bone or pale ground; `shadow="dark"` on a deep colour (a hint of lift, so the stamp is an
  object and not a flat cut-out); `shadow="none"` on black only. Why: one consistent light, and without any lift
  a stamp on a colour was called "flat and dead centre".
- The ground stays empty. No type on it, no pattern, no second object. (A style may break this once, with reason.)

## Edges

Every edge of the frame does one of two things to the art: it CLEARS it, with 14 px of paper or more between them,
or it CUTS THROUGH ITS MASS, so that what is hidden is plainly most of a form. Nothing in between.

- A tip is never cut. A leaf, a wing or a petal that loses under 5% of the frame's width looks like art that did
  not fit. Move the picture until the tip clears the edge, or zoom in until the edge passes through the body.
- A subject floating in paper (art covering under half the frame) is not cut at its sides at all. Zoom out until it
  is whole, or change the stamp's shape to the subject's. Stems and a ground line may run off the bottom.
- A cut made when the picture was prepared is the same fault: if a cap or a wing runs off the picture's own edge,
  prepare the plate again with a wider `--box`.
- The render measures this. It prints `PROBLEM ... the frame's right edge clips the art at 254, 373 px down the
  frame, with only 40 px of the clipped form hidden` and how far to move the picture. Fix every one.
- Why: across two rounds, blind judges named clipped tips on every piece that had them ("leaves sliced by the
  keyline at three heights", "hind wings cut by the panel's sides") and never complained of a hard cut through a
  bloom.

## Where the type goes

The type goes where the picture leaves paper, so its place is read off the picture, never copied from a template.

1. Place the picture and render before you touch the template's type. Read two lines: `covers N% of its frame`
   and `bare paper at the frame's corners, w x h px: top left 286 x 311, top right 530 x 129, ...`.
2. Give each block of type a corner. A block is a `<div class="hang tl">`: `tl`, `tr`, `bl`, `br` hang it from a
   corner of the frame, `tc` and `bc` centre it on the top or bottom edge, and it grows away from where it hangs.

```
Which corners hold bare paper (from the render)?
├── both top corners (a clear band across the top)       → title tl, value tr
├── both bottom corners                                  → title bl, value br
├── one side, top and bottom (the subject leans away)    → title at that side's top, value at its bottom
├── two opposite corners (the subject runs on a diagonal) → title in the larger, value in the other
├── paper all round one centred subject (a specimen)     → title tc, value bc; or all four corners: title tl,
│                                                          value tr, one list bl, one list br
└── no corner holds 40% x 12% of the frame               → give the type a band: shorten the picture box to the top
                                                           72% of the frame, draw a rule under it, title left and
                                                           value right on the band (the layout of the set templates)
```

3. The title goes in at the largest size from the table that fits its corner in three lines or fewer with 12 px
   to spare. Lists hang under the title or the value in the same block, or take a corner of their own.
4. Render again. `PROBLEM type sits on the picture` means a block is over art: move it to another corner, shorten
   its lines, or move the picture. One sprig may come within 6 px of a letter; nothing crosses one.

- The imprint line always sits in the bottom margin, outside the frame.
- When you make more than one single stamp in a job, they must not come out with the same shape and the same
  corners. If they do, the pictures were placed alike: crop one differently.
- Why: two stamps of unrelated subjects that shared one skeleton "from stamp size to imprint line" were called
  templated by a blind judge who otherwise ranked them first and second. Type hung where each picture leaves
  paper cannot repeat.

## Type sizes

For a 600 px wide stamp. Scale by the stamp's width for other forms, within the floors below.

| Element | Font size | Tracking | Line height |
| --- | --- | --- | --- |
| Title | 54 to 62 px (a set's cell: 34 to 40) | -0.02em | 0.98 to 1.0 |
| Value numerals | 62 to 68 px (a set's cell: the title's size to 1.6 times it) | -0.02em | |
| The ¢ or currency mark | 0.48 x the numerals, raised to their cap line | | |
| Stacked lists, POSTAGE, captions | 12 px capitals on a single stamp; 10.5 to 11 px in a set's cell | 0.24 to 0.26em | 1.7 |
| Imprint line | 10.5 px capitals | 0.24em | |
| A "No. 27", a Latin name or a motto in italic | 16 to 21 px | 0 | 1.2 |

- Nothing is set under 10 px, and lists on a single stamp are 12 px. Why: blind judges measured our captions at
  5 px on a phone and called them unreadable twice; at 12 px on a 600 px stamp the capitals stand 6 px tall there.
- The largest type is 5 to 6.5 times the smallest, and there are at most six sizes (title, value, its raised mark,
  small capitals, imprint, one italic). Why: more contrast than that makes a poster; more sizes makes a flyer.
- Right-aligned tracked capitals need a negative right margin equal to their tracking (the tracking adds a space
  after the last letter). Inside `hang tr` and `hang br` the kit does it for `.caps`.

## Words

Fill the slots with facts about THIS subject. 20 to 45 words on one stamp, in five blocks or more; a set repeats
the slots, so a block of four runs 50 to 90 in all.

| Slot | What goes in it | Never |
| --- | --- | --- |
| Title | What the stamp says about the subject, in 1 to 4 words, sentence case | A slogan that fits any stamp ("A brighter tomorrow") |
| Value | A number that means something here: the plate number, a year's last two digits, a count in the picture | A random 50 or 60 |
| Issuer line | `POSTAGE`, or an invented issuer in two or three words | A real postal authority's name or emblem: this is a design object, not a counterfeit |
| Stacked list | Two to six things that are IN the picture or true of the subject, one per line | Abstract nouns in a column ("people / places / ideas") |
| Imprint line | Who made the picture, where and when, and its plate or catalogue number, from the source's own record | An invented attribution |
| Motto (optional) | One sentence that names how the picture is cropped or what the set does | A second slogan |

Why so strict: generic copy is the one place the reference stamps are weak, and it is what makes a piece read as
generated. A stranger should be able to check every word against the picture or the source.

## Cancellation

Optional, and only on a stamp with bare paper for it beside the picture. `<print-postmark class="ink-worn">`:

- Ring diameter 24 to 30% of the stamp's width; type on the ring naming a real place or the series; **a date in
  the middle** (`date="14 MAY|1873"`, taken from the subject's record); 4 to 6 killer waves leaving one side.
- Struck, not drawn: leave the stroke at its default (1.5% of the size), keep `class="ink-worn"` so the strike is
  uneven, set opacity 0.8 to 0.9, rotate it 8 to 20 degrees.
- It crosses an edge: it runs off the stamp's side, or over the picture's edge. It never covers the title, a list
  or the lead subject.
- Why: a blind judge called a pale hairline ring with an empty middle "a vector ornament" that "nearly vanishes at
  phone size". A postmark that sits neatly inside the paper was drawn, not struck. The render refuses one with no
  date or under 72% opacity.

## Sets

- Fix the grid; vary the picture, the title and the value. The repetition is the design.
- One subject a cell, sitting at the same place in every cell. When the crops come from ONE plate, use one
  `data-zoom` for all of them (different zooms give different line weights). When each cell has its own plate, take
  them from one book so the hand matches, and size each subject to the same share of its cell (60 to 70%).
- Every cell obeys "Edges": a subject is whole in its cell or cut through its mass, and it never stands on the
  caption rule with its base shaved off.
- Values rise in reading order (10, 20, 30, 40). A strip or cluster has a lead: one stamp carries the set's name or
  the largest picture.
- A pair or block may share ONE picture across the gutter, each stamp showing its own part: the strongest peak a set
  can have.
- Number the set truthfully ("No. 2 of 4") or not at all.

## What the render must show

Before you look at taste, the render's lines should read: a single stamp 33 to 42% of the canvas, a set 80 to 86%
of its width; teeth 11 to 24 a stamp; the art covering 55 to 70% of its frame (40% is the floor; a line picture for
foil is exempt); smallest cap height 0.6% of the canvas or more; at most six sizes and three families; and no
`PROBLEM` lines: no clipped tips, no type on the picture, no undated or faded postmark.

Then open `out/piece.png` at full size and walk the frame of every stamp, edge by edge:

- **No slivers.** A scrap of a neighbouring subject, a dot of colour, a leaf tip at an edge: erase it
  (`print.mjs erase`) or move the crop.
- **No scan residue.** A ghost of the plate's signature, a plate number, a fold line, the plate mark as a straight
  grey line, an engraver's cast shadow: erase it or crop it out.
- **No type touching art,** a keyline or another block of type.

Then open `out/piece-phone.png`: it must read as a stamp (teeth visible), the title and the lists must be readable,
and you must be able to name its one peak.
