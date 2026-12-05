# Cross-stitch

The cross-stitch look: folk embroidery as pixels. A real motif read square by square from an old pattern book and a
title sewn on the same grid, on linen or over a photograph, with a few lines of small printed type. A poster. Read
it whole before making one.

**Contents:** Goal · 1. The record, then what the stitch says · 2. Choose the carrier · 3. Find the motif and read
it · 4. One weave · 5. Thread and cloth · 6. The title, sewn · 7. Stitch and compose · 8. Small type and words ·
9. Render and check · Never · Deliver

## Goal

A sheet that is read twice. On a phone: one motif and a title built of crisp squares, like early pixel art, in one
thread colour. At full size: thread you could touch, two-strand floss with a twist, the top stroke lying on the
bottom one, a shadow on the cloth, a needle hole at every corner of the grid. The stitch is the pixel: every square
of a 400-year-old chart is one X of thread, and each sheet has one reason of its own for being sewn.

It is judged on a phone beside real stitched and embroidered posters, and it fails in four ways:

- **Stitches as an effect:** an X off the grid, a stitch texture on a font, a pattern fill, three stitch sizes on one
  cloth. A critic called the last "stamped computer graphics".
- **A motif with no source,** or one motif used twice in a job ("one asset reused").
- **A title that reads wrong on a phone:** "SAV U", "ARCH IVE", an O that "leans toward a Q", red thread so thin the
  word turns pink.
- **"The default museum layout":** a title, a centred ornament and a caption in each corner, with nothing that says
  why this subject is sewn. A critic: "nothing leads".

`<kit>` is the skill's `kit/` folder (`<kit>/README.md` lists every command and component). This look's own parts are
in the skill's `style/cross-stitch/` folder (`<style>` below): `chart.py` reads a printed chart, `chartview.py`
numbers its cells, `motif.py` cleans it, `stitch.py` sews a scene, `linen.py` weaves the cloth, `half.py` leaves part
of a motif printed, and `cross-stitch.css` with `template/` set the sheet. Finding and reading the chart, and the
photograph for a ground, are in [cross-stitch-pictures.md](cross-stitch-pictures.md). Whose facts go on the sheet,
sets, the render's checks and what to deliver are in [words-sets-checks.md](words-sets-checks.md).

The sheet is 1240 x 1754 (an A-series sheet); the tools work at twice that, 2480 x 3508.

## Steps

### 1. The record, then what the stitch says

```bash
node <kit>/print.mjs new <dir> --format poster
cp <style>/cross-stitch.css <dir>/
cp <style>/template/poster.html <dir>/piece.html
cp <style>/template/scene.json <dir>/scene.json
node <kit>/print.mjs fonts space-mono jost          # the faces the title is sampled from
```

Start `<dir>/notes.md` as words-sets-checks.md says ("Whose facts"). Then write three idea lines, each *one fact
about the subject* + *what the stitches do to show it*. These questions produce them:

- What in the subject is made stitch by stitch, row by row, or square by square? (A pattern archive. Forty years
  of a knitting circle. A recipe copied out by hand.)
- What in it is old, and what is new? A chart of 1597 is a bitmap: the look's own joke is that the two are one grid.
- What was handed down, and by whom? (Songs learned by ear. A dialect. A town's coat of arms.)

Keep the line that could only be this subject: it chooses the carrier in step 2. Why first: the sheet two critics
ranked last of its set had a title and a centred motif and no idea ("the default museum layout").

### 2. Choose the carrier

```
What does the idea need the stitches to do?
├── show the chart BECOMING thread (a pattern, a kit, a thing being made or revived)
│        → HALF-STITCHED: the motif's upper rows still printed on the linen as flat squares, the way a stamped
│          kit is sold, its lower rows sewn. Natural linen.
├── belong to a place, a people or a time, and a public-domain photograph of it exists
│        → OVER A PHOTOGRAPH: the photograph is the cloth, used whole. The motif is sewn over its calmest
│          area in stitches twice or three times the title's; the title is sewn in the pale thread on its
│          darkest calm band.
├── show something a screen does to it (an archive goes online, a file, a download)
│        → SELECTED: dyed cloth, the motif in the pale thread, a running-stitch marquee round it between four
│          corner handles, and an arrow cursor, all on the one weave. ONE screen device a sheet.
└── none of these → go back to step 1. A motif with a title is not yet an idea.
```

- A set takes a different carrier for each piece and a different motif for each (words-sets-checks.md, "A set": the
  carrier is its second column). Why: two sheets that shared a rosette were called "one asset reused", and two
  screen jokes in one set read as one joke told twice.
- Never two screen devices on a sheet, and never a screen device that is not sewn. A drawn cursor over stitches
  reads as a screenshot.

### 3. Find the motif and read it

Follow [cross-stitch-pictures.md](cross-stitch-pictures.md): find a chart page in an open collection, read it into
cells, clean it. One motif a poster. It must pass, in order:

1. **You can name it** on `chartview.py`'s picture at 12 px a cell: a rose, a tree, a knot, a stag.
2. **It is 13 to 45 cells across.** Why: the sheet is 61 stitches wide at the usual weave; a wider motif needs
   stitches too small to read as thread, and a narrower one is sewn in bigger stitches (step 4).
3. **Its record is clean:** public domain, with the book's maker, place and year, which the sheet will print.

### 4. One weave

The cross-stitch grid is the only grid on the sheet. Decide it before anything is placed, in `scene.json`:

| | The usual weave | The fine weave |
| --- | --- | --- |
| `"cell"` (output px; half that on the sheet) | 40 | 32 |
| Columns x rows on the sheet | 61 x 87 | 77 x 109 |
| `"origin"` | `[20, 14]` | `[8, 14]` |
| Use it when | the title's longest line has 6 letters or fewer | it has 7 or 8 |

- **The origin puts the sheet's middle on the middle of a cell.** `stitch.py` prints it ("the sheet's middle is at
  column 30.5") and, for every layer, where the layer's own middle falls. The two numbers must match for the title
  and for the motif. A thing with an even number of columns cannot centre on this grid: change its kerning by one
  stitch (step 6), never the origin. Why: a title one cell off centre was the first defect a critic found.
- **A bigger stitch is a whole multiple, in a scene of its own.** A motif sewn at two or three times the weave gets
  its own scene file with `"cell"` 80 or 120 (96 on the fine weave) and an `"origin"` moved from the weave's by
  whole cells of the weave, and its own pair of pictures under the title's. Use it when the motif has 25 cells or
  fewer across. Never a third size. Why: one cloth with three stitch sizes "reads as stamped computer graphics".
- Everything sewn sits on this grid: the motif, the title, a marquee's corners, a cursor.

### 5. Thread and cloth

One thread colour leads, and a sheet never has more than two.

| Cloth | Leading thread | Second thread, only for a thing of another kind | `"width"` | `"shadow"` |
| --- | --- | --- | --- | --- |
| Natural linen `#ece2cd` (`linen.py --holes`) | Turkey red `#a3222a` | black `#1d1714` | 0.37 | 0.32 |
| A sepia or monochrome photograph | red `#c22a2a` for the motif | cream `#efe5cf` for the title | 0.30 | 0.45 to 0.5 |
| Dyed linen, red `#a8242b` (`linen.py --strength 1.2`) | cream `#f1e7d2` | black `#1d1714` (a cursor's outline) | 0.30; 0.40 for a small two-colour chart | 0.5 |

```
Does the subject own a colour (a club's, a flag's, a region's costume)?
├── Yes, and it is dark (OKLCH lightness 0.55 or less) → it is the thread, on natural linen
├── Yes, and it is light or loud                        → it dyes the cloth; sew in cream
└── No → Turkey red on natural linen, the colour of European redwork
```

- **Red on pale linen takes the heavier thread, 0.37.** Why: at 0.30 the cloth showing between a stitch's arms
  turned a red title pink at phone size, and a cream arrow on red cloth turned pink the same way until it went to
  0.40.
- **The cloth is clean and pressed.** No stains, folds or frayed edges: the wear in this look is the thread's
  twist. `linen.py --holes <cell>,<origin x>,<origin y>` puts a needle hole at every corner of the scene's grid, so
  the cloth shows the grid the way graph paper does.
- **Printed squares** (HALF-STITCHED) are the thread's colour mixed about halfway to the cloth: `#d4857a` for
  Turkey red on linen.
- A dyed cloth may carry one soft glow behind the motif (a CSS radial gradient set to `screen`, 55% at its centre
  to nothing by 600 px): a screen's light, for SELECTED only.

### 6. The title, sewn

The title is the subject's name, in capitals, one or two lines. It is sewn on the weave from pixel-sampled type:

| Face | `"ppem"` | Capitals | Reads as |
| --- | --- | --- | --- |
| `SpaceMono-Bold.ttf` | 13 | 9 stitches tall, 6 wide | a sampler's square letters |
| `Jost[wght].ttf` with `"axes": [700]` | 12 to 16 | 9 to 12 stitches tall | a geometric sans; its V and N keep their diagonals |

Always with `"flat": true` and `"strays": 2`. Run `stitch.py` with `--grid <dir>/work/grid.png` and read the title
there, one square a stitch, before sewing at full size:

```
Does every letter read as itself at that size?
├── Yes → keep the sampled letters
└── A letter leans toward another (an O toward a Q, an S toward an 8)
         → draw this title's letters by hand in "glyphs", as a sampler's alphabet is drawn: stems two stitches
           wide, a round O, an S that is the same turned upside down. Draw every letter of the title, so the
           alphabet is one hand.
```

- **Space each line by its closest gaps, in whole stitches:** two between most letters, one where diagonals nest
  (AV, VA), never three beside two. `"tracking"` sets all pairs, `"kern": {"AV": -1}` one pair. Why: "SAV U" and
  "ARCH IVE" were each one stitch too many, read as two words on a phone.
- **Keep the sum of a line's kerns even,** then move `"at"` until `stitch.py` prints the line's middle on the
  sheet's. An odd sum leaves the line half a stitch off centre for good.
- **A lone stitch is a slip of the needle:** `"strays": 2` drops them at a letter's tips; `"drop": [[x, y]]` removes
  one the sampling left where the outline does not read.
- A title that spans the sheet leaves 4 columns or more to each edge.

### 7. Stitch and compose

Positions are in cells, in `scene.json` (its keys are listed at the top of `stitch.py`). The motif is the largest
thing on the sheet after the title: 50 to 60% of the sheet's width, centred, with 3 rows or more of bare cloth
between it and the title.

```bash
uv run <style>/linen.py --w 2480 --h 3508 --color "#ece2cd" --holes 40,20,14 --seed 3 --out <dir>/pic/linen.jpg
uv run <style>/stitch.py <dir>/scene.json --grid <dir>/work/grid.png --out <dir>/pic/stitches.png --shadow <dir>/pic/shadow.png
```

By carrier:

- **HALF-STITCHED.** `python3 <style>/half.py <dir>/pic/motif.txt --done-from <row> --size 2480,3508 --origin 20,14
  --cell 40 --at <x>,<y> --color "#d4857a" --stitched <dir>/pic/motif-stitched.txt --svg <dir>/pic/printed.svg`,
  then point the scene's chart layer at `motif-stitched.txt`. The cut is one whole row, 40 to 55% of the way down
  the motif, where the motif is wide. Why a whole row: a part-done row made a mirrored tree look lopsided on a phone.
- **OVER A PHOTOGRAPH.** The photograph replaces the linen: the template's `img.cloth` takes its file, placed with
  `object-position`. The motif goes over its calmest light area (smoke, sky, a wall), the title on its darkest calm
  band; nothing sewn crosses a face. Keep the motif's top 12 px or more below the small type's top line.
- **SELECTED.** The marquee is four `"run"` layers between four 2 x 2 `"rect"` handles, each run on the handles'
  middle line and stopping 0.6 of a cell short of them (`"dash": [1.39, 0.99]`, `"width": 0.27`). Why: runs drawn
  through the handles "ran through the middle of every handle". The cursor is `<style>/template/cursor.txt` (an
  arrow drawn on the grid, `"map": {"o": "#1d1714"}` for its outline), set with its tip on the marquee's lower
  right handle.

Then stack the pictures in `piece.html` (the template has them in order: cloth, printed squares, shadow, stitches)
and delete the layers the carrier does not use.

### 8. Small type and words

Small type is printed, never sewn, in Space Mono, at words-sets-checks.md's floors: `.act` (3.4% of the width, bold
capitals) for the lines a viewer must act on, `.label` and `.note` (1.78%) for the rest. Four blocks at most, each
hung from a corner the stitches leave free (`class="hang tl|tr|bl|br"`).

- **Margins:** 60 px from the top and the foot (`--m`); at the sides the stitched title's own edges when it spans
  the sheet (`--side`: its first column times the cell plus the origin, halved), else 60 px. Why: small type on a
  70 px margin under a title that began at 107 px was measured as a miss at phone size.
- **The motif's own record is always one block:** what it is, who drew it, where, when ("Tree of life after Johann
  Siebmacher, Nuremberg 1597"). A name, and a range of years, stay whole on one line.
- On dyed cloth or a photograph's darks the small type is cream: `class="sm note ink knock on-dark"`. Never type
  over twigs, grass or any busy part of a photograph.
- Never a chained line ("Every square a stitch, every stitch a pixel"): say what the thing is.

### 9. Render and check

Render and walk the checks in words-sets-checks.md ("Render and check"). This look adds:

- On the phone copy the title reads as its word and is the thread's colour, not a tint of it.
- At full size follow one stitch: two strands, a twist, the top stroke over the bottom one, a shadow down and to
  the right. Then follow one row across the title into the motif: every X sits on the same grid as the needle
  holes.
- Read `stitch.py`'s lines once more: the title's middle and the motif's middle are the sheet's.

## Never

- **Never a stitch off the grid,** a stitch texture on a font, or a pattern fill. Every X is drawn as thread on the
  one weave.
- **Never a motif invented to look old,** and never the same motif twice in a job. A chart from a real book, with
  its record, or (for a screen device only) a shape drawn on the grid and said to be drawn.
- **Never the chart's page on the sheet:** no scan, no engraving, no old paper. The page is read into stitches and
  its record goes in the small type; a printed plate shown as a plate is a different poster.
- **Never a face, a figure or a photograph turned into stitches.** At 60 stitches across it is a blur of squares;
  the motifs are the pattern books' own.
- **Never more than two thread colours,** a third stitch size, or thread thin enough to tint.
- **Never wrecked or dirty cloth,** and never a faux-embroidered script face for small type.

## Deliver

What words-sets-checks.md lists, plus the motif's chart (`pic/motif.txt`) with its book, page and collection from
`pic/sources.json`, and `scene.json`.
