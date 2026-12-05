# Naive design

The naive design look: a child's drawing made on purpose, in torn or cut paper, felt pen and crayon, with a title in
a child's own capitals, beside a few crisp printed lines. A poster. Read it whole before making one.

**Contents:** Goal · 1. The record, then what a child would draw · 2. Which mark leads · 3. Sheet, paper and
colours · 4. Lay it out in draft · 5. Draw it as a hand does · 6. The title · 7. The printed facts · 8. Words ·
9. Render and check · Never · Deliver

## Goal

A sheet a family stops for: one big drawing a six-year-old could have made, in flat primaries on cream paper, and
beside it the only crisp thing on the sheet, a few printed lines a designer set. The drawing is naive and the sheet
is not: the scale, the crop and the printed block are a designer's, and that contrast is the look. It is judged on a
phone beside printed posters and covers made with real crayon, torn paper and hand lettering, and it fails in four
ways:

- **The tidy fake:** a neat vector drawing under a crayon texture. Critics call it "filtered", "an adult faking a
  child's drawing", "too tidy to look unselfconscious".
- **A font where a hand should be:** two identical Es give a handwriting font away at once.
- **No designer on the sheet:** without the crisp block and a bold crop it is a child's drawing pinned to a wall,
  not a poster.
- **A set on one template:** the same title spot and the same footer on every sheet ("an afternoon on one
  template").

Nothing on the sheet is a found picture: no plate, no photograph, no scan of a real drawing, nothing from an image
model. Every mark is drawn for this sheet by code that models the hand: pressure, wobble, wax on the paper's tooth,
a tear.

`<kit>` is the skill's `kit/` folder (`<kit>/README.md` lists every command and component). This look's own parts
are in the skill's `style/naive-design/` folder (`<style>` below): `hand.py` (the hand: crayon, felt pen, torn and
cut paper, a child's capitals; a drawing is run through it, and its top lists every call), `paper/` (the scan whose
tooth catches the wax), `naive.css` (the printed facts), `template/art.py` (a small worked drawing) and
`template/poster.html`. The drawing needs `uv`, or python3 with NumPy, SciPy and Pillow. Whose facts go on the
sheet, how a set differs and how a render is checked are in [words-sets-checks.md](words-sets-checks.md); this page
adds only what is this look's own.

## Steps

### 1. The record, then what a child would draw

Start the piece and a notes file before any drawing:

```bash
node <kit>/print.mjs new <dir> --format poster
cp <style>/naive.css <dir>/
cp <style>/template/poster.html <dir>/piece.html
cp <style>/template/art.py <dir>/art.py
```

In `<dir>/notes.md` write the facts (words-sets-checks.md, "Whose facts": who, what, when, where, what it costs).
Then write three lines, each beginning "a child asked to draw this would draw". These questions produce them:

- What is the one creature or thing it is about, drawn as big as the paper? (A whale hall reopens: the whale.)
- What does it promise, taken literally? (Every dog wins a ribbon: a dog with a rosette as big as its chest.)
- What do people do there? (Draw your city: a street of houses, no two alike.)

Keep the line that is ONE thing, or one row of things, that a phone shows in a second and that could only be this
subject. The title then says it the way a child would shout it, in two to five words ("THE WHALE IS BACK!").

- One leading thing and at most four small ones (a fish, a ball, a flag). Why: the look is one bold drawing; a
  sheet of many small drawings reads as clutter and nothing on it survives a phone.
- Never the look's stock subjects: a hand with a rainbow, a sun with rays behind a hand, a face with earbuds, a
  flamingo under a masthead. Why: they are its best-known sheets, and a second one is read as a copy.

### 2. Which mark leads

Three hand marks. One leads a sheet and covers half the drawn area or more; the other two appear small.

```
What is the drawing?
├── one big creature or object (a whale, a boat, a cake)       → TORN PAPER: flat shapes torn from coloured stock,
│                                                                a second piece glued on, small parts cut with
│                                                                scissors; crayon and pen only for details
├── one character doing something (a dog trotting, a child     → PEN AND CRAYON: a felt-pen outline, coloured in
│   on a bike)                                                   with crayon that runs over the line
└── a scene of many things (a street, a garden, a crowd)       → CRAYON: every shape drawn and coloured in crayon,
                                                                 each its own way, one or two cut-paper pieces on top
```

Why one leads: three marks in equal parts have no author; a judge praised a set as "one designer's set with real
craft in it" where each sheet had one way of being made.

### 3. Sheet, paper and colours

The sheet is 1240 x 1754 (an A-series sheet). The drawing is one picture, `pic/art.png`, drawn at 2480 x 3508:
**every number in art.py and in steps 4 to 6 is art px, twice the sheet's CSS px.** Step 7's are the sheet's.

- **Paper:** cream, `Sheet("#f2e8d2", seed)` (or `#f5f0e4`, `#f3e9d1`). Each sheet of a job takes its own seed, so no
  two show the same part of the scan.
- **Colours: a box of five and the paper.** Cobalt `#2a3a9e`, cadmium red `#dc3b2a`, yellow `#f3b21b`, leaf green
  `#2f9a52`, felt-pen black `#17171b`; cream stock `#f7f1e3` for a glued piece (a belly, an eye, a label).
- **One colour leads:** the biggest shape takes the colour the thing is to a child (a whale is blue, a fire engine
  red, a chick yellow), and no other colour covers more than a fifth of what it does: a sea, a lawn or a sky that
  runs off both sides is a few crayon lines or a thin band, never a field. Use each of the others at least once,
  small. Two sheets of one colour are never exactly one colour: a piece under another is a step darker
  (`#22318a` under cobalt).
- Flat colour only. Never a pastel, a neon, an electric or cyan blue, a gradient, a glow, gloss or metal. Why: the
  colours are what a crayon box and sugar paper come in; one soft or shiny colour and the sheet belongs to another
  look.

### 4. Lay it out in draft

```bash
uv run <style>/hand.py <dir>/art.py --draft     # flat fills, plain lines, no paper: seconds. Writes pic/art-draft.png
```

`art.py` is a plain script with no imports: `hand.py` runs it with its calls in scope. `template/art.py` uses each
call once. Replace its shapes with yours as authored points (a shape is 6 to 20 points; `(x, y, 'c')` marks a
corner), and settle these in draft, where a change costs seconds:

- **Big.** The leading thing spans 70% of the sheet's width or more (of its height, when the thing is taller than
  it is wide: a lighthouse, a giraffe), drawn bigger or run off the trim with
  `S.place(k, about=(x, y), shift=(dx, dy))`. Why: the look's nerve is its scale; a whole small animal in the
  middle of the paper is a greetings card.
- **Off the trim, or well inside it.** A shape either runs off the sheet or keeps 100 px clear of it; 8 to 40 px
  from the edge reads as a mistake. A sea, a street or a lawn runs off both sides.
- **Where the title and the facts go** follows from what the thing rests on:

```
What does the thing drawn rest on?
├── nothing: it swims, flies or floats  → the drawing takes the middle and runs off one side; the title sits under
│                                         it; the facts take the top corner it leaves bare
├── the ground, and it is one figure    → the figure stands mid-sheet on a short ground of its own; the title sits
│                                         under its feet; the facts are a head row, or the top corner behind its back
└── the ground, and it is a row         → the row stands along the foot and runs off both sides; the title is above
                                          it, in the sky; the facts go on a paper label glued over the ground
```

- The margin under the last line of the title equals the side margin (160 to 240 px). Why: a critic measured a
  title 65 px off the foot beside 165 px at the sides.

### 5. Draw it as a hand does

```bash
uv run <style>/hand.py <dir>/art.py             # the real marks, a minute or two. Writes pic/art.png
```

**Order of work:** crayon fills first, each pen outline on top of its own fill, then paper pieces (the under piece
first), then the pen and crayon marks that sit on paper (a rail, a window, an eye), then the title. **In front means in front:** a line or a fill behind a nearer thing stops where the near
thing starts (a wall stops at a tree's crown, grass stops short of feet, no window sits behind a tree).

The tool gives the grain, the wobble and the tear. What makes a drawing a child's is how unevenly you author it, and
each row below is something critics named:

| A tidy drawing | A hand | How |
| --- | --- | --- |
| Colours in a repeating order, even gaps, one ruled ground line | No order (red, cobalt, yellow, red, green, cobalt), gaps that differ by a third or more with one overlap, a ground that rises and dips 30 to 60 px | author it so; `lumpy(points, rng, 5 to 22)` on every shape |
| One crayon for every fill | Each fill its own `width` (30 to 46), `spacing`, hatch `angles` and `grain`, from fine and waxy `(0.15, 1.0)` to coarse and dry `(0.45, 2.6)`; one fill changes direction part way | `colour_in(..., split=8)`, `S.crayon(loops(...))` for bushes, suns and clouds |
| Colouring kept inside the lines | The fill off register by 30 to 40 px, strokes 30 to 100 px past the line at the end the hand swings to and short at the other | `reg`, `ends` (the defaults do this) |
| A shape half coloured | Every shape coloured to its edges | check the draft |
| Outlines of one weight that close exactly | Two or three pen widths on a sheet (22 to 34), ends that overshoot or stop short, one or two lines gone over twice | `extend(path, a, b)`, a second `S.marker` pass |
| A tear the same all round | Long bare runs and long runs of pale core, rough stretches and nearly smooth ones; the biggest shape torn from two sheets, with a wandering seam where they overlap | `torn_vary=0.6 to 0.75`, `fringe_run=(-0.25, 1.45, 520)`, `clip_half` |
| Mirrored or evenly repeated things (a spout's arcs, windows, trees, drops, waves) | Lopsided counts (three one side, two the other), each one its own size and tilt, windows at every size and in no rows | author each one; draw repeats in a loop with `rng` on size, place and turn |

Why: "red, blue, yellow in strict order, evenly spaced", "one straight baseline, the same outline weight and neat
windows", "one crayon grain everywhere", a torn edge "even all round" and a spout "nearly mirrored" were each read
as "filtered" or "faked". Ruled walls on a grid under a crayon grain are still a vector drawing.

**Paper must show its making at phone size:**

- Torn: `torn` 15 to 26 and `fringe` 34 to 46 on the big shape (5 and 12 on a drop or a fish), `fibres` 0.45.
  Scissors: no `torn`, `fringe` 5 to 7, `fibres` 0.3 to 0.5, long snips (`facet=(110, 240)`). Why: a smooth vector
  shape standing in for cut paper is the first thing a judge calls clip art.
- Every piece lies on the sheet: `lift` 1.6 for a small piece to 2.8 for the big one (its shadow), `tex` 2 to 2.6
  and `mottle_size=70` on a big shape, so the stock's own mottle shows.
- A piece glued over another's torn edge covers that edge by 40 px or more, or stops 100 px short of it. Why:
  slivers of pale core peeping from under a glued belly "read as debris".

### 6. The title

A child's capitals drawn one letter at a time by `scrawl()`: each letter built from its own strokes, with its own
size, width, tilt, baseline and pen weight. It draws A to Z, 0 to 9 and `! ? . , - ' : +`. Never a font, a
handwriting or single-line font included. Why: critics read one as "a handwriting font" from its repeated letters.

- One title, two to five words on one or two lines, capitals 200 to 300 px (8 to 12% of the art's width), in felt
  pen (`S.marker`, 26 to 31 px) or crayon. A second, smaller line: capitals 100 to 110 px with a 16 px pen.
- Fit it the way the template does: draw once to measure, then again scaled to the measure.
- Even gaps and a steady pen: `track` 0.32 to 0.34, `track_j` 0.12 to 0.15, `weight_j` 0.07 to 0.1, `twice=0`.
  Why: at looser settings letters ran into each other and one came out heavier than the rest ("WIN S", an E
  sitting on its H, Bs knotted shut), and each read as a mistake on a phone.
- **Read the draft title at 330 px wide as a stranger would.** A letter that reads as another (an S with a flat top
  is a 5; a tilted I beside a B is a slash) first gets another hand: change the line's seed
  (`np.random.default_rng(n)`). If one letter is still wrong and the rest are right, give that letter its own
  shape, `shapes={"S": (width, strokes)}`, with as many points as the tool's own, so every other letter stays as it
  was. Why: one title went out reading "THE WHALE 15 BACK!".

### 7. The printed facts

The one crisp thing on the sheet, in Bricolage Grotesque from `naive.css`, in the pen's black (`class="print
ink-clean"`). Three sizes and no more (sheet px): the wordmark (who it is, two lines: 80 px in a corner block, 48 px in a head
row or on a label), the line a viewer acts on (when: `.act`, 42 px, two lines at most), and one to three lines of
the rest at 24 px. The shared floor for a line a viewer acts on (words-sets-checks.md, "Small type") holds here for
the date and the hours; where it is and what it costs may sit in the 24 px lines when the wordmark already names the
place. Set them ONE way, the way step 4's tree gave:

| Setting | Class | Where |
| --- | --- | --- |
| A corner block: wordmark, rule, lines | `.block.tl` or `.block.tr` | the top corner the drawing leaves bare |
| A head row: wordmark and two columns over a rule | `.head` | across the top, over a figure whose title sits under it |
| A paper label | `.label` | on a pale label cut with scissors in art.py and turned 1 to 2 degrees, glued over the ground at the foot |

A label is one more paper piece, drawn last but for the title, and the printed block takes its box:

```python
c, w, h, turn = np.array([1240.0, 3250.0]), 1520, 300, np.radians(-1.6)       # centre, size and turn, in art px
R = np.array([[np.cos(turn), -np.sin(turn)], [np.sin(turn), np.cos(turn)]])
box = [tuple(c + R @ np.array(v)) + ('c',) for v in [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)]]
S.cut(outline(box), "#fbf8f1", seed=61, overcut=False, facet=(90, 220), fibres=0.25, core="#fffefa")
```

```html
<div class="print label ink-clean" style="left:240px;top:1550px;width:760px;height:150px;transform:rotate(-1.6deg)">
```

The block's `left` and `top` are the centre halved, less half its own size; its width, height and turn are the
label's, halved and unchanged.

- The block keeps 60 px clear of every drawn mark. Lines break at phrases. Why: a spout that ran into the facts and
  a line broken mid-phrase were both named.
- The wordmark's letters never touch, and its rule ends where the block's longest line ends (the CSS does both;
  leave the tracking alone). Why: "set so tight that its letters touch" and a rule "ending at no edge" were named
  up close.
- Never a second face, a tinted panel behind the block, or the facts in the child's capitals. Why: the crisp block
  is what makes the drawing read as a choice; drawn facts cannot be read, and a panel is an app's card.

### 8. Words

words-sets-checks.md, "Words" and "Small type", hold. This look's own:

- The title says plainly what happens, in words a child has (BACK, WINS, DRAW, COME), and ends on an exclamation
  mark only when a child would shout it.
- Under 35 printed words. A fact with no place in the three sizes is cut.
- Nothing is in both the title and the block: the title says what happens, the block says who, when and where.

### 9. Render and check

```bash
node <kit>/print.mjs render <dir>
```

The render's `check: type` line counts only the printed block (three sizes, one family); the drawn title is part of
the picture. Then walk words-sets-checks.md, "Render and check", and these:

1. On the phone copy: name the thing drawn in one second, read the title aloud, find the wordmark.
2. At full size (`print.mjs look out/piece.png --box x,y,w,h`): a torn edge shows its pale core in places and none
   in others; the heaviest crayon still shows bare specks of paper; no two neighbouring fills share one grain.
3. Every outline sits on its own fill, and nothing is drawn through something nearer.
4. Every trim: off the sheet, or 50 px clear on the sheet (100 px of art).

**A set.** In words-sets-checks.md's table the second column is the leading mark, and no two sheets share it while
there are three or fewer. Each sheet also takes another colour to lead, another setting of the facts, and its title
on another side of the drawing where step 4's tree allows.

## Never

- **Never a found or generated picture:** no plate, photograph, clip art, scanned drawing or image-model drawing,
  whole or traced. Why: the look is the hand you can see making it; a found picture makes the sheet a collage, which
  is another look's job.
- **Never a font for the title,** and never a vector line with no pressure in it.
- **Never smooth shapes posing as cut paper, or noise over a flat fill posing as crayon.** The edge, the stock and
  the shadow show at phone size, or it is not paper.
- **Never tidy:** no strict colour order, even spacing, ruled ground, single grain, single outline weight, mirrored
  shape or colouring kept inside the lines.
- **Never a pastel, a neon, a gradient, gloss or metal.** The one exception is a foil sticker, when foil is asked
  for (finishes.md, "On which look").
- **Never clutter:** one leading thing, four small ones at most, three sizes of printed type.
- **Never the facts drawn by hand, or the title printed.** Each voice keeps its job.
- **Never copy a reference poster's subject, words or layout,** and never give a reference image to an image model.

## Deliver

What words-sets-checks.md lists, with `art.py` (the drawing can be redrawn or changed from it) and one line saying
that nothing on the sheet is a found or generated picture: every mark is drawn in code, on ambientCG's Paper 001
scan (CC0).
