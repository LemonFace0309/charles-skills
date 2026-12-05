# Polka dots: the face

Only the FACE carrier of [polka-dots.md](polka-dots.md) uses a picture: one face, front-on, printed in black and
white inside an egg and covered in dots. This page finds the photograph, prepares it, and reads off it the numbers
`Dots.skin` needs. A SHAPE or a TYPE sheet uses no picture: skip this page.

**Contents:** Whose face · What the photograph must be · Prepare it · Read the egg and the features off a grid ·
How to tell it worked · Never

## Whose face

```
Did they give a photograph of the person the sheet is about (themselves, their singer, their model)?
├── Yes → use it, and nothing else. Record it in pic/sources.json as theirs.
└── No
    ├── the sheet is about a named real person  → ask for a photograph they may use. Never search for one.
    └── the sheet is about faces as such (a portrait show, a beauty counter, "a face in dots")
             → a face of nobody: generate it (generated-pictures.md), with the brief below
```

Never a real person's face taken from the web, a museum or an archive, whatever its licence. Why: the look paints
over a face and lifts its eye out in a tint, and a licence to print a photograph is not that person's consent to
be decorated.

The brief for a generated face, in this order (generated-pictures.md asks for people candid; this look names its
pose, because an egg needs a still, frontal head): "studio portrait of an adult, head and neck only, facing the
camera straight on, eyes open and looking into the lens, mouth closed and relaxed, hair pulled back off the
forehead and cheeks, both ears hidden or small, even soft light from the front with no hard shadow, plain pale grey
backdrop, natural skin with pores, colour photograph, sharp, no jewellery, no glasses, no hands, no text, numbers,
logos or watermarks anywhere". Ask for 3:4 at the model's largest size. Make three and keep one
(generated-pictures.md, "Count before you keep": two eyes that match, one hairline, ears that agree).

## What the photograph must be

It must pass these in order, theirs or generated:

1. **Front-on and level:** both eyes on one horizontal line, the nose under the midpoint between them. Why: the
   egg is symmetrical, and a turned head leaves backdrop inside it on one side.
2. **Evenly lit, pale skin tones in black and white:** no hard shadow down one cheek. Why: the dots sit on the
   skin's light, and a dot on a shadow looks pasted on black.
3. **Nothing over the face:** no hair across the forehead or cheeks, no glasses, no hands. Why: the skin is where
   the dots go; a fringe leaves them a strip.
4. **Big enough:** hairline to chin 1,300 px or more. The egg prints 1,366 px tall and the render doubles it.

A photograph of theirs that fails 1 to 3 is not rescued here: say which test it fails and ask for another, or offer
a SHAPE of their name's initial or a TYPE sheet.

## Prepare it

- Keep the colour file: the lips' tint is found from their colour, and the sheet makes the black and white itself
  (`.face img` in `dots.css`).
- Under 1,300 px from hairline to chin: enlarge twice with Lanczos and NO sharpening, into `pic/face.jpg`:

  ```bash
  python3 -c "from PIL import Image; im = Image.open('<dir>/work/face.jpg'); im.resize((im.width * 2, im.height * 2), Image.LANCZOS).save('<dir>/pic/face.jpg', quality=95)"
  ```

  Why no sharpening: it crumples skin, generated skin most of all.

## Read the egg and the features off a grid

```bash
node <kit>/print.mjs grid <dir>/pic/face.jpg                        # a labelled grid over the whole picture
node <kit>/print.mjs grid <dir>/pic/face.jpg --box 0.2,0.3,0.6,0.4  # zoomed; the labels stay whole-picture fractions
```

Every number below is a fraction of the picture: x of its width, y of its height.

**The egg (`on`).** `x`: the line down the middle of the nose. `rx`: the distance from that line to the nearer
edge of the face at cheekbone height, less 0.01. `y`: the midpoint between the hairline and the point just under
the chin. Then check its height: the egg is 2.73 times `rx` tall on the sheet, so in the picture it reaches
`1.366 × rx × (picture width ÷ picture height)` above and below `y`. Its top may run into the hair; its foot must
stop at the chin's underside, never on the neck. If it runs onto the neck, lower `rx`.

**The features (`bare`).** One box each, drawn tight round the feature on the zoomed grid, then its margin in px
on the sheet:

| Feature | The box takes in | Margin |
| --- | --- | --- |
| Each eye | lid to lid and corner to corner, the lashes and any liner's wing included | 34 |
| Each brow | the whole brow | 30 |
| The strip between a brow and its eye | from the brow's underside to the lid | 2 |
| The nose's tip | both nostrils and the tip | 16 |
| The nose's ridge | a narrow box from between the brows to the tip | 12 |
| Under the nose | from the nostrils to the upper lip's bow | 10 |
| The lips | the whole mouth | 24 |

A box is `[x, y, w, h, margin]`. A box is read as the ellipse inside it, so a tight box is right.

**The lift.** `lift.box`: the box of ONE eye grown to take its lashes and the brow's underside, about 0.6 of `rx`
wide and 0.44 as tall as it is wide on the sheet. **The lips.** `lips.box`: the lips' box grown by a tenth each
way; only its pixels whose red stands clear of their green are tinted, so skin inside the box stays grey. A
black-and-white photograph has no such pixels: leave `lips` out, and the lifted eye carries the colour alone.

## How to tell it worked

Render, then look at the egg at full size (`node <kit>/print.mjs look <dir>/out/piece.png --box 0.1,0.05,0.8,0.8`):

- No backdrop, ear or neck inside the egg. A sliver at a temple or the jaw: lower `on.rx` by 0.01.
- No dot on a lash, on the liner's wing, in a nostril's shadow or between the nose and the lip. One there: grow
  that feature's box, never its margin (the margin is the same for every face).
- No dot cut by the lifted rectangle's edge, and the rectangle holds the whole eye with its lashes.
- The lips are tinted to their own outline. Pink on the skin beside them: raise `lips.clear` from 44 to 60. Lips
  half grey: lower it to 30.
- The skin under the dots is smooth and pale. Mottled or crumpled: the file was sharpened or enlarged too far.

## Never

- **Never a real person's face found online or in an archive,** and never a famous face asked of an image model.
- **Never more than one face a sheet,** and never a profile or a three-quarter view.
- **Never a sharpened enlargement.**
- **Never pass off a generated face as a person:** the line that delivers the piece says the face is generated and
  of nobody.
- **Never give an image model anyone's photograph or a reference poster.**
