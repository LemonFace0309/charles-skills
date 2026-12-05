# Y2K chrome

The Y2K chrome look: the glossy futurism of 1997 to 2004, with one word or number in liquid or bevelled chrome as
big as the sheet allows, on electric blue, acid lime or holographic foil, under wide techno labels. A poster. Read
it whole before making one.

**Contents:** Goal · 1. The subject and the chrome word · 2. The lead and the chrome's mode · 3. Make the chrome ·
4. The ground and the one motif · 5. Set the type · 6. Gloss · 7. Render and check · Never · Deliver

## Goal

A sheet that is new, cold and shiny: the chrome is the poster, it reflects a world (sky, a hard horizon, a dark
floor, softboxes), and everything else is small, wide and tracked. It is judged on a phone beside the record
sleeves, game covers and club flyers of those years, and it fails in four ways:

- **Chrome that is not metal:** a flat grey gradient, a bevel preset, a rainbow fill, a puffy 3D balloon.
- **A stock kit round it:** wireframe globes, sparkles, "compliant" badges. A critic read them as clip art, and the
  same sparkles on three sheets as a template.
- **Someone's trademark:** a real brand as the advertiser, or a maker's wordmark left on a photographed object.
- **A line a pedant can correct,** on a sheet whose whole subject is a date.

`<kit>` is the skill's `kit/` folder (`<kit>/README.md` lists every command and component). This look's own parts
are in the skill's `style/y2k-chrome/` folder (`<style>` below): `y2k.css` (grounds, shadows, type classes,
pictogram boxes), `y2k.js` (speed lines, one flare), `holo.py` (a sheet of holographic foil), `sweep.py` (cuts an
object from a white sweep), `unmark.py` (takes a maker's marks off it) and `template/poster.html`. The chrome itself
is made by the kit's `chrome.py`: [finishes.md](finishes.md), "Chrome", holds how. What every poster shares (whose
facts, a set, the render's checks, what to deliver) is in [words-sets-checks.md](words-sets-checks.md).

## Steps

### 1. The subject and the chrome word

```bash
node <kit>/print.mjs new <dir> --format poster
cp <style>/y2k.css <style>/y2k.js <dir>/
cp <style>/template/poster.html <dir>/piece.html
node <kit>/print.mjs fonts unbounded exo-2 michroma        # the faces chrome.py and the page use
```

The sheet is 1240 x 1754.

Walk words-sets-checks.md, "Whose facts", first. A real event of theirs keeps its own date. When the piece is
nobody's, set it in 1997 to 2004 whatever the subject (a roller disco night becomes a night of 2000): a party, a
release, a game, a gadget, a show of those years' things. Why: the look is those years' print, and a made-up night
dated today is a costume.

Then choose the ONE thing set in chrome:

```
What is the news: a number or a name?
├── a number (a year, an age, an edition, a model)
│        ├── four figures     → two stacked rows of two, each as wide as the sheet
│        └── two or three     → one line as wide as the sheet
└── a name or a word          → one line: the whole name when it has 8 characters or fewer (a hyphenated pair
                                stays on one line), else its shortest word
```

- **A subject with both takes the number.** A party has a name and a year: the year is the chrome and the name is
  the top line. Why: figures in two rows, or one row of two, cover a third to a half of the sheet. A five-letter
  word on one line stands 200 px tall on a 1754 px sheet, and step 2 then has to fill the rest.
- The chrome's ink spans 85 to 95% of the sheet's width, on a 72 to 80 px margin. Why: the chrome is the poster;
  smaller, it needs things round it, and those are what read as clip art.
- Never a short second row under a long one. Why: it reads as an orphan, and the two rows no longer share columns.
- The chrome's word is printed once. A label carries the rest of the name ("ROLLER NIGHT" over a chrome DISCO),
  never the whole name again.

### 2. The lead and the chrome's mode

One lead colour a sheet. What fills the sheet chooses it:

```
What fills the sheet?
├── a real object is the subject (a gadget, a thing   → HOLO: the photographed object on holographic foil, under
│   of those years, see-through plastic)                dark bubble chrome
├── the chrome alone: two stacked rows, or one row    → BLUE: liquid bubble chrome on electric blue
│   of two or three characters
└── one row of four characters or more                → LIME: bevel chrome on acid lime over a black band, with
                                                        speed lines and pictograms
```

Why BLUE is only for chrome that fills the sheet: a five-letter word alone on blue left a third of the sheet empty
above it and a third below. On LIME the band, the speed lines and the pictograms carry what one row of letters
cannot.

| Lead | Ground | Chrome (finishes.md, "Chrome") | Type on it | Its one motif |
| --- | --- | --- | --- | --- |
| BLUE | `.ground-blue` (`#3b7bff` at the centre to `#06103f`) and `.sheen` | `--profile bubble --env mirror`, Unbounded 900 | ice `#eaf6ff`, kicker `#9fd2ff` | a timecode or a countdown; one flare at most |
| LIME | `.ground-lime` (`#c6f526`), `.band-black` (`#0d0f0c`) over the foot's third | `--profile bevel --env mirror`, Exo 2 Black Italic | black on lime, lime on black | speed lines behind the word; two to four pictograms |
| HOLO | `pic/holo.jpg` from `holo.py` (lilac `#dcd6ee` with pink, cyan and mint) | `--profile bubble --env night`, Unbounded 900 | indigo `#2b1a73` | the object itself, and two short lists either side of it |

- Chrome is silver-blue on all three; it is never tinted to the ground. Why: metal that takes the ground's colour
  reads as coloured plastic.
- On foil the chrome is lit as night. Why: bright chrome on a pale ground has nothing dark to reflect and vanishes;
  dark chrome holds the title against it.
- A hue not in the table (pink, orange) may lead only when the subject owns it; chrome needs a deep or a saturated
  ground either way.

### 3. Make the chrome

[finishes.md](finishes.md), "Chrome type", makes it with `<kit>/chrome.py`: read that section now. It holds the
flags, how two rows are rendered so they reflect one world, how a slab ends round (`--soften`) and the check that
every stroke is its own pillow. This look adds only its numbers:

- **Size:** `--size 1180` for two characters across the sheet, `620` for six in the italic. The PNG is twice the
  width it is shown at.
- **Two rows stand flush.** Both rows' ink is one width (`--stretch` the narrower glyph) and both take one
  `--radius`. Why: a 2 over a 0 is narrower, and ragged columns read as two words.
- **Long words melt first.** In a word of seven or eight letters the counters of H, R, B, E and S are narrower
  than the radius, and the swell runs across them. Look at those letters at 100% before any layout; if they
  cannot be opened, the chrome is the subject's number or its shortest word (step 1) and the title is a label.

Place each PNG by its ink (it sits `--pad` px inside every edge, 40 px at shown size with the default), with
`class="chrome"` on blue, `chrome on-lime` or `chrome on-holo` (the classes carry the right shadow) and the word
it sets in its `alt`.

### 4. The ground and the one motif

One motif family a sheet, from its lead's row, never two. Why: a globe, sparkles and badges together were read as
a kit; one family reads as a system.

- **BLUE:** `<div class="fill ground-blue">`, then `<div class="fill sheen">`. A timecode is the subject's own
  date and time, set once. A flare (`<svg class="flare" data-flare="x,y,length">`) sits on the chrome's brightest
  highlight, on one sheet of a job at most.
- **LIME:** `<div class="fill ground-lime">` and `<div class="band-black" style="top:1180px">`. Speed lines:
  `<svg class="speed" data-box="0,420,960,480" data-n="46" data-seed="11">` under the word, behind it. Pictograms:
  one 100-unit drawing per feature the subject really has (`<svg class="picto">` outlined, `picto solid` filled),
  each with its one-word `.picto-label` (seven letters or fewer: a longer word is wider than its box); alternate
  outlined and solid. A pictogram with no label, or a label that
  is not a feature of the subject, is decoration: leave it off.
- **HOLO:** `uv run <style>/holo.py --out <dir>/pic/holo.jpg` (a new `--seed` for each sheet of a job), placed as
  `<img class="fill">`. Why a tool and not the foil finish: that finish stamps foil through a shape on a dark
  panel, mostly silver with one band of colour, and laid as a whole pale sheet it is a smear. The object:
  1. A real photograph, theirs or public domain or CC0 (`node <kit>/print.mjs source search commons "<object>
     white background"`, then `source get`), on a plain white sweep, 1,400 px tall or more. Never a generated
     object: an invented gadget passed off as a thing of those years is a false record.
  2. `uv run <style>/sweep.py <photograph> <dir>/pic/object.png --trim`. Lay it on the foil and walk its edge at
     100%: no white fringe, no grey scrap of shadow under it (raise `--tol`).
  3. Every maker's wordmark comes off: read each mark's box off `node <kit>/print.mjs grid pic/object.png`, write
     `marks.json` and run `uv run <style>/unmark.py pic/object.png pic/object-clean.png marks.json` (its header
     has the format). Why: a public-domain photograph clears the photograph, not the trademark on the thing in it.
  4. Show it 55 to 60% of the sheet's height, centred, turned 6 to 10 degrees, `class="object"`. Credit the
     photographer without the product's name ("Photograph by <name> (public domain)"), and say in the delivery line
     that the object is still recognisable by its shape: whether that is acceptable is theirs to decide.

### 5. Set the type

| Role | Class | Size on the 1240 px sheet | `--track` |
| --- | --- | --- | --- |
| Top line, the event's or the thing's name | `.label` (Michroma capitals) | 44 to 50 px | 0.2em |
| Kicker under it | `.kicker` (Exo 2 Bold Italic capitals) | 28 to 34 px | 0.26em to 0.33em |
| Each line a reader acts on (date, time, door, price) | `.label` | 42 to 46 px, all of them one size | 0.16em |
| Lists, specs, a code | `.label` | 21 to 25 px, line height 1.9 to 2.05 | 0.16em to 0.3em |
| A date or number as a second voice | `.techno` (Exo 2 Black Italic) | 64 to 96 px | none |
| One Japanese line | `.jp` (Noto Sans JP Black) | 56 to 64 px | none |

- Tracking is set as `--track` on the block, never as `letter-spacing`: a centred line (`.centre`) takes the same
  amount back off its right side, so it centres on its ink and not on the space after its last letter.
- **One line is the second voice.** On a sheet with a date, a time or a price, that one line steps out of the
  facts into the table's `.techno` row (`class="techno centre"`), and the other facts keep one size. Why: a top
  line at 50 px over two facts at 42 px, all centred, was called "six small centred lines that barely differ in
  weight", a preset under the chrome.
- Colour comes from the ground: `.on-blue` (add `.glow` to the top line and the facts, `.dim` to the kicker),
  `.on-holo`, `.on-lime`, `.on-black`. No glow off blue. Why: a glow on dark type is a smudge.
- **Edges line up.** Every block is centred on the sheet's axis, or starts on the chrome's left ink edge, or ends
  on its right one; nothing starts anywhere else. The kicker is tracked, inside the table's range, until its ends
  meet the ends of the top line it sits under; when it cannot get there, change its words (add or cut one) before
  its size. A small label beside big type sits on its baseline. Why: critics measure a kicker that stops short of
  its title's edge before they read it.
- A list keeps to three lines, and the sheet to 16 to 34 words. Separators and dates are the period's: a middle dot
  between items, dates with points (31.12.1999, 09.09.99).
- A sheet about a date is where a pedant looks first: count every "first" and "last" before it is set
  (words-sets-checks.md, "Words").
- A Japanese line (the import edition's second language) only when a lookup returns it:
  `node <style>/../neo-swiss/ja.mjs wiki "<title>"` or `word <noun>`. Never katakana you wrote yourself. Why: one
  wrong character is seen by every Japanese reader and by nobody who could have checked it.
- Add each face to `data-fonts` on `<html>` (`michroma exo-2`, and `noto-sans-jp` for a Japanese line).

### 6. Gloss

`<print-grain amount="0.1" size="1">` once, over everything, and the soft shadows the classes give the chrome and
the object. Nothing else: no `<print-paper>`, no `.ink` classes, no wear. Why: this look is glossy print and
screen; paper tooth or letterpress under chrome reads as two posters.

The chrome is this sheet's one finish. Asked for foil, glass or an emboss on a Y2K chrome poster, say the chrome is
its finish and make it without.

### 7. Render and check

```bash
node <kit>/print.mjs render <dir>          # out/piece.png, out/piece-phone.png, check and PROBLEM lines
```

Walk [words-sets-checks.md](words-sets-checks.md), "Render and check", and add this look's own:

1. On `out/piece-phone.png`, in one second: read the chrome word and name the lead colour. If the eye lands
   anywhere else first, that thing is too big or the chrome too small.
2. On `out/piece.png` at full size: a horizon crosses every row of chrome; two of the same letter do not reflect
   alike; every counter is open and every stroke its own pillow; a bevel's edge has no steps; the object has no
   fringe and no mark.
3. A `PROBLEM` line saying a chrome picture is shown above its resolution is real: render it again at twice the
   width it is shown.

**A set** (words-sets-checks.md, "A set"): the second column is the lead, and no two pieces share one, so mode,
ground and motif all change with it. Wide capitals and an italic kicker are the look's system and may repeat; a
centred stack at the foot of every sheet may not.

## Never

- **Never chrome as a grey gradient, a bevel preset or a rainbow fill:** it mirrors a world or it is not chrome
  (finishes.md, "Chrome").
- **Never four-point sparkles, glitter, or more than one flare.** Why: a critic read the period's sparkle as
  today's "AI" icon, and the same sparkles on three sheets as a template.
- **Never the stock kit:** wireframe globes, "compliant" badges, a barcode of nothing.
- **Never paper, wear, a warm palette or flat stepped stripes.** This sheet is cold, glossy and new; printed
  nostalgia is another poster.
- **Never a sunset, palm trees or a grid floor.** That is the 1980s revival, a different decade.
- **Never a real brand as the poster's own, and never a maker's wordmark left readable on the object.**
- **Never a generated object or person,** and never a second finish over the chrome.
- **Never small type in chrome.** Chrome is for the one word; a label in metal is unreadable at phone size.

## Deliver

What words-sets-checks.md lists, and: the chrome's commands (in a comment at the top of `piece.html`, so the sheet
can be rebuilt), the lead and why, the photograph's credit and licence with the line about its recognisable shape
when there is an object, and that the subject is made up when it is.
