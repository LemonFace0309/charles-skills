# Magazine cover

The magazine cover look: one person in black and white, caught and not posed, one hot colour doing one job, a
masthead as heavy and narrow as type gets set behind the head, and a magazine's own furniture. Read it whole before
making one.

**Contents:** Goal · 1. The issue and its one story · 2. The portrait · 3. The colour and its one job · 4. Compose
from the portrait · 5. Words · 6. Alternate covers · 7. Render and check · Never · Deliver

## Goal

A cover someone would pick up: the cover star fills it, the title runs margin to margin behind their head, and
every piece of furniture a real cover carries is there and true (the title, the issue and its date, the star's
name, one line saying what happened, a barcode that scans). It is judged on a phone beside real covers and the best
fan-made ones, and it fails in four ways:

- **A captioned photograph.** The title in front of the head, no issue line, no barcode: a poster, not a cover.
- **A lookbook page.** A full figure with "a thumbnail-sized face" in "a mostly white field".
- **A generated face.** Posed, symmetrical, evenly lit; an earring that is a shapeless blob; cloth melting into
  lumps under the hair.
- **The stock alternate-cover kit.** A centred head under a pink title with a "No." sticker, five slogans, a band
  of colour over the eyes.

`<kit>` is the skill's `kit/` folder (`<kit>/README.md` lists every command and component). This look's own parts
are in the skill's `style/magazine-cover/` folder (`<style>` below): `cover.css` (the photograph's layers, the type,
the barcode's box), `portrait.py` (the portrait at the sheet's shape, the numbers the composition needs, the
backdrop's mask) and `template/poster.html`. Three parts are the kit's: the masthead is fitted by `lib/fit.js`, the
head is cut out by `fusion/matte.py`, and the barcode is `<print-barcode kind="ean13">`. Choosing and preparing the
portrait is in [magazine-cover-pictures.md](magazine-cover-pictures.md). Whose facts go on a sheet, how small type
may be, how a set differs and how a render is checked are in [words-sets-checks.md](words-sets-checks.md); this
page adds only what is a cover's own.

The sheet has one margin on all four sides, 0.05 of its width. Sizes and positions on this page are CSS px on the
template's canvas, where that margin is 54 px: on another sheet, scale them by the ratio of the widths, and keep what
stands on the bottom margin on it.

## Steps

### 1. The issue and its one story

```bash
node <kit>/print.mjs new <dir> --format poster
cp <style>/cover.css <dir>/
cp <style>/template/poster.html <dir>/piece.html
```

Answer words-sets-checks.md's "Whose facts" in `<dir>/notes.md`. Then fill a cover's six slots there, each with
where it came from:

| Slot | What goes in it | Never |
| --- | --- | --- |
| Masthead | The title: one word of four to eight letters, or two short words set as one line (the tree below) | A real magazine's title |
| Issue line | The issue's number, its season or month and year, its price when there is one | A page number; "the debut issue" beside No. 07 |
| Name | The cover star's first name, or the name they go by | A real person the piece is not about or for |
| Cover line | What happened, in two to four words with a verb in it ("Goes solo", "Opens Friday") | A slogan ("Not made to blend") |
| Quote | Only on the alternate that swaps roles (step 6): their own words, quoted | A sentence written in their voice |
| Barcode | The code from the second tree, with the issue's number as its add-on | Stripes that encode nothing |

```
Where does the title come from?
├── They have one: a zine, a band, a shop, a club, a night   → that title, as they write it
├── A gift or a portrait ("put my sister on a cover")         → the occasion's own word: the place, the family
│                                                                name, what the group calls itself. The star's
│                                                                first name stays in the name slot
├── Nobody's (a sample cover)                                 → a coined compound, searched once as
│                                                                words-sets-checks.md says: a real magazine
│                                                                already carries nearly every dictionary word
└── They name a real magazine ("me on the cover of Vogue")    → never. Say in one line that a real title is its
                                                                 publisher's mark and that this look sets their
                                                                 own; offer the word from a branch above
```

Why their own title: beside posters of real, checkable subjects, an invented magazine was the first thing two
judges marked a cover down for, and a critic who looked up an invented one-word title found real magazines under it.

- With no issue number given, ask once. For a gift it is a number true of the person (an age, an anniversary).
- The issue's facts agree with each other: the number on the issue line is the barcode's add-on, and no line
  contradicts it. Why: a critic caught "The debut issue" beside "No. 07".

```
Does the title have an ISSN?
├── Yes → value = 977, the ISSN's first seven digits, then 00
└── No  → value = 20, the issue's year and month (YYYYMM), its number (two digits), then 00
```

The add-on is the issue's number, two digits; the component works out the check digit. Why 20: codes that open 20
to 29 are kept for a shop's own labels, so one can never be a real product's, while 977 opens the code of a title
that holds an ISSN. Why a real code at all: a striped box that encodes nothing reads as a fake at full size, and a
real one is the detail a second look rewards.

### 2. The portrait

Follow [magazine-cover-pictures.md](magazine-cover-pictures.md): one frame of one person, fitted to the sheet and
matted, with the backdrop's mask. It ends with `portrait.py read`, whose four lines steps 3 and 4 are decided from:

```
backdrop: 61% of the sheet, tone 0.80, 78% of it within 0.2 of that: pale and plain: the colour can be ...
head: its top is at y 164
masthead of 8 letters (about y 54 to 230): the figure covers x 629 to 811 there and hides about 1.5 letters, ...
foot band (y 1150 to 1386): backdrop from the left margin to x 370; backdrop from x 966 to the right margin
```

### 3. The colour and its one job

One colour for the whole issue, beside black, white and the photograph's greys:

```
Does the subject own a colour (a band's, a shop's, a team's)?
├── Yes, and `print.mjs palette` on their own artwork gives it an OKLCH lightness of 0.55 to 0.68 and a chroma
│        of 0.2 or more                                    → that colour
└── No, or it falls outside                                → hot magenta #ff2a8d (oklch 0.66 0.25 0). A
                                                              second issue in the same job takes violet
                                                              #7a45ff (oklch 0.57 0.26 288)
```

Set it once in piece.html's `<style>`: `:root { --hot: #7a45ff; }`.

- Why that window: white type must read on the colour when it is the wall, and it must stay a colour on white
  paper and over black hair. A pale or greyed colour turns the cover into a tinted photograph.
- One colour on every cover of an issue. Why: two magenta covers and one violet read as "a slip rather than a
  plan".

Then its ONE job on this cover, from `read`'s backdrop line and the crop:

```
What is behind the head?
├── pale and plain (a paper wall, a white room, an even sky)
│     ├── bare wall beside the figure, a third of the width or more  → THE MASTHEAD in the colour, on the
│     │                                                                 paper lit to white
│     ├── head and shoulders, wall above and little beside           → THE WALL in the colour, the masthead
│     │                                                                 white
│     └── a close-up, the face over half the sheet's width           → THE SPLIT: the colour over the
│                                                                       photograph from one line of the face
│                                                                       to an edge; the masthead black off the
│                                                                       colour and white on it
├── dark and plain    → THE MASTHEAD in the colour, or THE SPLIT. Never the wall: a colour multiplied onto
│                        black is black
└── busy or mid-grey  → THE MASTHEAD, in the colour where it holds against what is behind it, else white.
                         Never the wall: a tinted room reads as a filter
```

Each job's layers, in this order after `<img class="portrait" data-bleed>` (keep `data-bleed`: the portrait fills
the sheet, and without it the render reports its four edges as nicking the art):

| Job | Layers |
| --- | --- |
| THE MASTHEAD | `<div class="behind paper"><div class="fill" style="--c:#333"></div></div>` (a pale paper wall only: it lights the paper to white and keeps the flash's shadow), then `<div class="behind over"><span class="fit mast hot" ...>Title</span></div>` |
| THE WALL | `<div class="behind"><div class="fill"></div></div><div class="behind lift"><div class="fill"></div></div>`, then `<div class="behind over"><span class="fit mast wh" ...>Title</span></div>` |
| THE SPLIT | `<div class="tint" style="left:712px;top:0;width:368px;height:1440px"></div><div class="lift" style="(the same box)"></div>`, then the masthead twice, cut at the line: `.behind.over` in ink with `clip-path: inset(0 368px 0 0)`, and `.behind.over` with `.wh` and `clip-path: inset(0 0 0 712px)` |

- **A masthead in the colour or in white is laid flat (`.behind.over`), never multiplied.** Why: multiplied, the
  flash's shadow crossed one letter and turned it maroon, and one letter in another colour read on a phone as a
  mistake. A black masthead is multiplied (plain `.behind`), so the wall's shading stays in it.
- **The wall takes both layers.** Why: a colour multiplied onto grey paper is darker than the same colour as a flat
  masthead; `.lift` screens it back, so every cover of the issue shows one colour.
- **The split's line is a line of the face** (the bridge of the glasses, a parting) and runs from sheet edge to
  sheet edge. It never passes through an eye, a ring or a hand. Why: both judges read a band over the eyes as "a
  censor bar".
- **The colour appears once.** No sticker, no disc, no second band. Why: a numbered disc in the colour made a cover
  "the stock alternate-cover kit".

### 4. Compose from the portrait

Positions are decided here, in this order, from `read`'s lines and the photograph itself.

**a. The masthead** runs across the top, its capitals' tops on the margin, fitted to both margins by its ink:
`<span class="fit mast" data-x="54" data-w="972" data-y="54" data-track="-0.01">`. It goes behind the head.

- The head hides a letter and a half at most, and every hidden letter still shows part of itself above or beside
  the head. `read --letters <n>` prints both and a `PROBLEM` past the limit: then lower or shrink the head
  (pictures page, "Fit"), never shorten or move the title. Why: the title must read with letters missing, and it
  does only while a stranger can rebuild each one from what shows.
- Never in front of the head when there is backdrop to put it behind. Why: in front, it is a caption.
- Where a white masthead crosses from dark hair onto a pale backdrop, put `<div class="scrim"></div>` before it.

**b. The cover star's name** goes at the foot, on the side `read`'s foot band calls backdrop: `.star` (a didone
italic, 120 px), black on a pale backdrop, `.wh` on the colour or on dark cloth. An italic capital overhangs its
box: start a J, T or V 6 px left of the margin so its stem sits on it.

**c. One cover line** under the name, on the name's own edge: `.line`, bold capitals at 38 px, two lines at most.
Its last baseline is on the bottom margin (on the template's canvas, `top:1312px` for two lines and `top:1353px` for
one), and the name's `top` is 124 px above the line's. On the right side both take `.r` and `right:54px`. Why 38: lines
set at 22 px came out 7 px tall on a phone, and nobody could read them.

**d. The barcode** in `.barbox` (196 x 96, white) on the opposite foot corner, its foot on the bottom margin:
`<print-barcode kind="ean13" value="..." addon="07" h="58" bar="1.25">`. The name block's last baseline sits on the
box's foot, on the bottom margin. Why: a critic measures the foot first, and two feet that miss by a few px read as an
error.

**e. The issue line** goes where the photograph leaves plain ground near the top: `.issue` (34 px capitals), its
`top` 32 px under the title's foot (the y `read` printed), with `.fine` (18 px mono) 42 px under that, on bare
backdrop beside the head; or one `.fine` line along the foot, its `top` 74 px above the sheet's foot. Never on the
flash's shadow, and never where black type would lie half on shadow and half on paper.

**f. What each block lies on.** Black on the backdrop, white on hair and cloth; a `.wash` under white fine print on
shiny cloth. No block lies half on cloth and half on backdrop, touches hair, or crosses the face. Why: type on a
jacket's snap and type touching hair were each named as defects, and a line over the eyes is the censor bar again.

### 5. Words

words-sets-checks.md's "Words" and "Small type" hold. A cover's own:

- **Three blocks of words and no more:** the issue line, the name with its cover line, the masthead. Why: five
  competing slogans is what both judges marked the weakest covers down for.
- **A quote is set in the cover line's capitals,** in quotation marks, with the closing mark hung outside the
  measure (`<span class="hang">”</span>`). Why: in the italic it was "close to unreadable" on the colour and still
  "a grey pattern" on black at a larger size.
- **No page number, no "No." sticker, no web address.** Why: no cover carries a page number, and one read as a
  defect.

### 6. Alternate covers

More than one cover in a job is ONE issue's alternates, as a newsstand sells them: the same title set the same way
across the top of each, the same colour, the same margins and barcode box. Why: a title "set a different way on
each cover" is something "variant covers of one issue wouldn't do", and the shared furniture is what makes three
covers one magazine.

What differs, written as rows in notes.md before placing anything (words-sets-checks.md, "A set"; the second column
is the colour's job):

| Cover | The colour's job | Crop and pose | Name and line | Issue line |
| --- | --- | --- | --- | --- |

- No two covers share a job, a crop or a pose. Why: the same pose three times was read as generated, and three
  covers alike in all but the face as "one template used three times".
- One alternate swaps the roles: the name in the masthead's family (`.star.grot`, 150 px) and the line a quote.
- The barcode's last two digits before the check count the alternates: 01, 02, 03.
- The issue line moves from cover to cover (step 4e).

### 7. Render and check

Walk words-sets-checks.md's "Render and check", then a cover's own, on `out/piece.png` at full size:

1. Read the title aloud from the phone copy. If a stranger could not, the head hides too much: step 4a.
2. Walk the head's edge where it crosses the masthead (`print.mjs look out/piece.png --box x,y,w,h`): single hairs
   stay dark over the letters, with no pale fringe and no grey islands in loose hair. A fault there is the
   matte's: pictures page, "Matte".
3. Nothing crosses the eyes; no block is half on cloth and half on backdrop.
4. The colour is one colour everywhere it appears, and it appears once.
5. Read the digits under the barcode against notes.md: the component prints the code it drew, check digit last.

## Never

- **Never a real magazine's title, a real person the piece is not for, or a real group's name.** A title is its
  publisher's mark; a cover of someone is theirs to ask for.
- **Never a colour photograph, and never two colours on one cover.** Why: the look is black, white and one colour;
  a second colour is a second cover.
- **Never a band, box or sticker over the eyes, and never type across the face.**
- **Never the masthead in front of the head when there is backdrop to put it behind.**
- **Never a full figure.** Three-quarter length at most. Why: "a lookbook page, not a cover".
- **Never a posed, evenly lit, symmetrical portrait, or the same pose on two covers.** Why: judges read both as
  generated.
- **Never a cut-out with a pale fringe or grey islands in its hair.**
- **Never glitter, glitch, sparkles or torn paper.** The finish is the photograph's own grain.
- **Never a headline that states a fact about the photograph, a giant numeral, a spec row or a technical mark.** A
  cover's biggest word is the magazine's title, its only number is the issue's, and it always carries the issue
  line and the barcode. Why: without the furniture the sheet is a photograph with a headline, and a viewer files it
  under another kind of poster.

## Deliver

What words-sets-checks.md lists, plus: the title and where it came from (theirs, or coined and searched), the
barcode's full code, and whose photograph the portrait is (theirs, licensed, or generated and of nobody).
