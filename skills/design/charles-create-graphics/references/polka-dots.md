# Polka dots

The polka dots look: flat round dots packed into a numeral, ringing a stack of tilted type, or covering a face, on a
printed black sheet. A poster. Read it whole before making one.

**Contents:** Goal · 1. Start, and say what the dots are · 2. Choose the carrier · 3. SHAPE: a numeral drawn by dots ·
4. TYPE: a turned stack ringed by dots · 5. FACE: skin packed with dots · 6. Colour · 7. Small type and words ·
8. Render and check · Never · Deliver

## Goal

A sheet where the dots are the subject and never a pattern behind it. From across a room: one thing made of dots,
ringed by dots or covered in them, in five colours on black. From a hand's width: every dot a flat, perfectly round
disc of one colour that touches no other dot and no letter. It is judged on a phone beside the best dot posters, and
it fails in four ways:

- **Dots as wallpaper:** a grid, a pattern fill, or dots laid over the words. Two critics called dots over a title
  clutter; ringing the same title passed.
- **A shape that frays:** a dot numeral whose thin strokes end in single dots, so its tips wander off into the dots
  scattered round it.
- **Tilts that read as mistakes:** lines leaning a few degrees left and right in turn were called "wonky rather
  than dancing".
- **One skeleton:** every sheet of a set ending on the same centred two-line foot of small capitals.

`<kit>` is the skill's `kit/` folder (`<kit>/README.md` lists every command and component). This look's own parts
are in the skill's `style/polka-dots/` folder (`<style>` below): `dots.js` (the dot fields and the three carriers;
its header lists every option), `dots.css` (the sheet, the palette, the two type voices) and `template/poster.html`.
A face's photograph is in [polka-dots-pictures.md](polka-dots-pictures.md). Whose facts go on the sheet, the floors
for small type, sets, the render's checks and what to deliver are in [words-sets-checks.md](words-sets-checks.md).

## Steps

### 1. Start, and say what the dots are

```bash
node <kit>/print.mjs new <dir> --format poster
cp <style>/dots.css <style>/dots.js <dir>/
cp <style>/template/poster.html <dir>/piece.html
```

The sheet is 1240 x 1754, a warm printed black (`ground="#0b0a0a" ground-texture="card"`), with one grain over
everything (`<print-grain amount="0.06" size="1.1">`). Every size below is CSS px on that sheet.

Start `<dir>/notes.md` with words-sets-checks.md's "Whose facts". Then write one line: *the dots are ___*. These
questions produce it:

- What in the subject is already round, counted or scattered? (Confetti at midnight. The points a machine reads on
  a face. Lights on a marquee. A dance called the polka.)
- What does it count, or count down to? That numeral is the shape.
- Is it about one face?

If nothing fills the line, say so and ask what the piece is for before going on. Why: this look is nothing but
dots, so dots that stand for nothing leave a pattern with a caption, the first failure above.

### 2. Choose the carrier

```
What is the sheet about?
├── a number, a date's figures, a word of four characters or fewer   → SHAPE: drawn by dots alone (step 3)
├── words: a night with a programme, five to seven short lines       → TYPE: a turned stack, ringed by dots (step 4)
└── one person, or faces as such (a portrait show, a singer)         → FACE: an egg of skin packed with dots (step 5)
```

- One carrier a sheet, and it fills the sheet: the shape, the stack or the egg is 62% of the sheet's width or more.
- In a set, each piece takes a different carrier (the second column of words-sets-checks.md's set table). A fourth
  piece repeats a carrier only with another kind of subject in it (a word after a numeral).

Keep one `Print.extend(...)` call in `piece.html` and delete the other two.

### 3. SHAPE: a numeral drawn by dots

```js
Print.extend(() => Dots.shape({ text: '12', family: 'Archivo', weight: 900, stretch: 62.5,
  box: [115, 330, 1010, 1090], r: 11.5, field: 66, keep: '.small', seed: 1231 }));
```

Dots of ONE size fill the shape in rows that follow its outline, and the same dots lie scattered thinly over the
rest of the sheet, so the shape is drawn by density alone. No outline, no fill, no second size.

| Option | Value | Why |
| --- | --- | --- |
| `family`, `weight` | Archivo at 900: a black grotesk with no hairlines. Never a serif, a light weight or a high-contrast face | A serif's foot and a figure's flag are thinner than two rows of dots. They end in single dots, and a critic saw the numeral "fray at its tips" into the scatter |
| `stretch` | 62.5 for two or three figures, 100 for one (a named step: 50, 62.5, 75, 87.5, 100, 112.5, 125) | Narrow figures stand tall, so two of them fill a portrait sheet |
| `box` | 115 px clear on each side; top and bottom clear of the type's rows by 150 px or more | The shape is the sheet: under 62% of the width it reads as a logo on a dotted ground |
| `r` | 11.5 (0.93% of the width), every dot | Dots shrunk where a stroke thinned were read as breaking the one-size rule |
| `strung` | 2: the first two rows are strung along the outline like beads, evenly | The edge of a shape drawn by density is only as crisp as its first row |
| `field`, `band` | 66 px between scattered dots; 56 px round the shape left empty | The shape reads because it is five times denser than the field and has air round it |
| `keep` | every small line: its row stays free of dots from edge to edge | A dot level with a line of type reads as a bullet |

The render prints a warning when the shape cannot hold its dots:
`dots: 9.3% of the shape is thinner than two rows of dots`. Change the face, the stretch or the box until it is
gone (square corners alone lose about 1%; the warning starts at 4%). Never lower `r` under 10 to silence it: under
10 px the dots turn to noise on a phone.

A plain silhouette (a heart, a bottle, a pin) goes in as `image: 'pic/shape.png'` (its opaque pixels are the
shape) in place of `text`, under the same warning.

The facts hang in the sheet's corners, one line each, on the margin (step 7).

### 4. TYPE: a turned stack ringed by dots

```html
<div class="stack" style="left:620px; top:850px; --r:-12deg; --gap:30px">
  <div class="heavy" style="font-size:240px">Polka</div>
  <div class="heavy" style="font-size:240px">Night</div>
  <div class="heavy" style="font-size:92px">Every Friday</div>
  ...
</div>
```
```js
Print.extend(() => Dots.ring({ type: '.stack > *', seed: 1844 }));
```

- **Five to seven lines, each its own element, one line of text each.** Two sizes: the name at 240 px (19% of the
  width) in one or two lines, everything else at 84 to 100 px. Every word the sheet needs is in the stack, the
  venue and the price as its last lines: this carrier has no small type. Why: the ring then runs unbroken round the
  whole sheet, and a foot of small capitals is what made three sheets read as one layout.
- **The widest line is 56 to 64% of the sheet's width** (about 700 to 790 px). Cut words or drop a size to keep it
  there; never go wider. Why: turned, the block needs 150 px of black on every side for two rows of dots.
- **One angle for the whole stack: `--r` between -10deg and -14deg**, so every line rises to the right in parallel.
  Never lines leaning left and right in turn, and never an angle under 8 degrees. Why: a lean of 4 or 5 degrees,
  alternating, was called "wonky rather than dancing"; a small tilt reads as a crooked line, one decisive tilt as a
  choice.
- **`.heavy` is the only face** (Roboto Serif at weight 880, width 62.5%, capitals): the heavy bracketed serif is
  what stands up to dots 62 px wide. Leave its `font-stretch` at 62.5%: the carrier redraws each line on a canvas
  to find its ink, and a canvas takes only the named widths.
- **The dots ring the block; none goes inside it.** `Dots.ring` closes the gaps between lines (`close: 80`) and
  lays rows that follow the block's outline: radius 31 next to the type, falling to 12 at the sheet's edge, each
  dot's edge 30 px or more from every letter. Keep those defaults. Why: big dots beside big type and small ones at
  the edge make the type the densest thing on the sheet; one even size made a border.

Check the mask once before judging the dots: set `<html data-dots-mask="1">`, render, and the block the carrier
worked from shows in red. It must cover every letter and nothing else. Remove the attribute for the real render.

### 5. FACE: skin packed with dots

Find and prepare the photograph first: [polka-dots-pictures.md](polka-dots-pictures.md) gives the egg and the
feature boxes this call needs.

```html
<div class="face"><img id="photo" src="pic/face.jpg" alt=""><print-grain amount="0.11" size="1.25" seed="9"></print-grain></div>
```
```js
Print.extend(() => Dots.skin({ photo: '#photo', egg: { cx: 620, cy: 814, rx: 500, ry: 683, taper: 0.2 },
  on: { x: 0.50, y: 0.47, rx: 0.22 },                       // the same egg on the picture, from the grid
  bare: [[0.31, 0.38, 0.14, 0.05, 34], /* eye */ ...],      // x, y, w, h on the picture, then the margin in sheet px
  lift: { box: [0.29, 0.37, 0.18, 0.06], tint: 'lilac' }, lips: { box: [0.40, 0.62, 0.20, 0.07], tint: 'pink' },
  seed: 76 }));
```

- **One face, in black and white, cut to an egg** 1000 px wide and 1366 tall (an ellipse that narrows 20% toward
  the chin), high on the sheet. The dots carry all the colour.
- **Four sizes, packed:** radii 7, 10.5, 15 and 21 in shares of 32, 33, 25 and 10%, two dots never nearer than 1.6
  times their radii. Keep the defaults. Why: a critic asked for packed density; one size on a face reads as a rash.
- **The features stay bare,** each by its own margin: eyes 34 px, brows 30, lips 24, the nose's tip 16, its ridge
  12, the skin between nose and upper lip 10, and the strip between a brow and its eye. Why: a critic found dots
  on the lash tips; two dots under the nose read as studs; dots squeezed between brow and eye fall into one row.
- **One feature is lifted:** an eye, shown again in a rectangle in lilac (`lift`), wide enough for its lashes. The
  lips of a colour photograph are tinted pink (`lips`). Never both eyes, never a band across them.
- **The title sits centred under the egg** in `.heavy` at 128 px, one `.small` line under it, and two `.small`
  lines in the top corners. The egg is symmetrical, so this is the one carrier that centres its type.

### 6. Colour

| Part | Colour |
| --- | --- |
| The sheet | warm printed black `#0b0a0a`. Never `#000`, never white or a colour |
| Type | paper white `#f5f1e6` (`class="small ink knock"`) |
| Dots | yellow `#ffd21f`, pink `#ff5aa5`, sky `#4cb9ff`, orange `#ff7a2b`, lilac `#b8a4ff`; paper white too, on a SHAPE only |

- Every dot is flat: one solid colour, no shading, no rim, no glow, nothing printed over it.
- No dot shares a colour with a near neighbour (the carriers see to it). Why: two touching dots of one colour read
  as one blob on a phone.
- A subject that owns a colour (a club's green, a flag's red) swaps it in for ONE of the five in `dots.css`, at the
  same lightness (OKLCH 0.72 to 0.88). Never fewer than four colours and never more than six. Why: the look reads
  as confetti because the hues are spread evenly round the wheel; three colours read as a brand pattern.
- Why black: each dot keeps its full colour on it. On white the yellow and the lilac wash out.

### 7. Small type and words

`.small` is the book serif in capitals (Newsreader, 46 px, 3.7% of the width): the one size for every small line a
viewer must read. Each carrier sets it its own way:

| Carrier | Where the small type goes |
| --- | --- |
| SHAPE | one line in each corner that has a fact, on the 62 px margin: where and when at the top, the rest at the foot. A corner with nothing true to say stays empty |
| TYPE | none: every word is in the stack |
| FACE | two corner lines at the top, and one line centred under the title |

- Never a centred two-line block at the foot of a SHAPE or a TYPE. Why: three sheets that each ended on one were
  called one layout.
- Two corner lines that share a row hold 30 characters between them, spaces counted. Cut words to get there. Why:
  at 46 px a row of capitals holds about 33, and two foot lines of 37 ran together as one word, "DOTSCOUNTDOWN".
- Dates and times in the form the person gave, one form a job (words-sets-checks.md, "Words").
- 12 to 30 words a sheet. The look is loud; the words are few and plain.

### 8. Render and check

Walk words-sets-checks.md's "Render and check", and add this look's own, at full size
(`node <kit>/print.mjs look <dir>/out/piece.png --box x,y,w,h`):

1. No dot touches another dot or a letter, and none sits inside a counter or between two lines of a stack.
2. SHAPE: follow the outline row once round each figure. It runs evenly to every tip, with no hole and no crowded
   pair, and no stray dot sits in the empty band round the shape.
3. TYPE: the ring is two dots deep or more on all four sides. Where it is one deep, shrink the stack.
4. FACE: no dot on a lash, in the nostrils' shadow or across the lifted rectangle's edge; no backdrop inside the egg.
5. On the phone copy, a SHAPE still reads as its figures at arm's length, and no two neighbouring dots merge.

The render's "type sits on the picture" lines are false alarms for the dot layer on a TYPE or a FACE sheet: the
dots are placed by measurement, 30 px clear of the type.

## Never

- **Never a dot that is not a flat round disc:** no strips, squares or confetti shapes, no shading. Why: the look
  is named for the dot, and a second shape turns the sheet into party clip art.
- **Never dots behind type or a picture, over the words, or in a grid, a screen or a pattern fill.** The only rows
  are the rows that follow a shape's outline. Why: a grid of dots is a printer's screen or a fabric, a different
  sheet from this one.
- **Never a dot that grazes a letter, sits in a gap inside a block of type, or is the type's own white beside it.**
- **Never a thin face for a SHAPE,** and never a shape the carrier warns about.
- **Never lines tilted two ways,** and never a tilt under 8 degrees.
- **Never two carriers on one sheet,** and never more than one face.
- **Never a real person's face found online or in an archive** (polka-dots-pictures.md).
- **Never a finish on a dot.** Foil, when asked for, takes the display type (finishes.md, "On which look"); every
  dot stays flat ink.

## Deliver

What words-sets-checks.md lists, plus the line "the dots are ___" from notes.md, the carrier, and, for a FACE,
whose photograph it is or that the face is generated and of nobody.
