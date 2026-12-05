# Cross-stitch: the chart and the photograph

Where a cross-stitch poster's motif comes from, how a printed chart becomes cells, and which photograph can stand in
for the cloth. Read with [cross-stitch.md](cross-stitch.md), at its step 3.

**Contents:** Which books · Find a page · Read the chart · Clean the motif · How to tell it worked · A photograph
for the cloth

`<kit>` is the skill's `kit/` folder and `<style>` its `style/cross-stitch/` folder.

## Which books

Pattern books (model books) have printed charts for counted embroidery since the 1520s: a ruled grid with filled
squares, set in bands, each band captioned with its number of rows. They are public domain, and museums have
scanned whole books a page at a time.

| Search | Finds |
| --- | --- |
| `node <kit>/print.mjs source search met "Modelbuch"` | German model books of 1524 to 1615 (Schönsperger, Jobin, Latomus, Bretschneider, Sibmacher), page by page |
| `node <kit>/print.mjs source search met "Sibmacher"` | every page of the *Schön Neues Modelbuch* (Nuremberg, 1597): the cleanest square charts, one or two bands a page |
| `node <kit>/print.mjs source search commons "Model Buch"` | Rosina Helena Fürst's *Model Buch* (Nuremberg, 1660 to 1676) |
| `node <kit>/print.mjs source search met "sampler"` | stitched samplers of the 17th to 19th centuries: study their alphabets and their thread, never trace one |

A chart the person owns (a grandmother's pattern, a club's banner chart) comes first: photograph it flat and read it
the same way, and its record is theirs.

## Find a page

```bash
node <kit>/print.mjs source thumbs met "Sibmacher" --out <dir>/work/thumbs      # a contact sheet to choose from
node <kit>/print.mjs source get met <id> --out <dir>/pic                        # the page, and its record in pic/sources.json
```

Choose the page for one motif on it, not for the page: a band usually repeats a motif between two others. The
motif must be 13 to 45 cells across, whole on at least one side of its own middle (a band's frame often cuts the
motif at the band's end), and something you can name by sight: a tree, an eight-petal rose, a knot of four rings, a
stag. Print that plain name. Never print a folk meaning the book does not give. Why: the motif's record is the one
checkable fact this sheet always carries, and an invented symbolism is the first line a reader who knows textiles
corrects.

The page itself is never shown on the sheet. It is read, and credited.

## Read the chart

1. **Box one motif, not the band.** `node <kit>/print.mjs grid <dir>/pic/<page>.jpg` writes the page with a grid
   labelled in fractions and prints the page's size in px. Take the band's full height (its border rows included)
   and the motif's width plus two or three cells either side, and multiply the fractions out to page px. Why: a
   whole band read in one go came out as solid blobs across its darker half, because one threshold serves a page
   whose inking varies; the same motif boxed alone read cleanly.
2. **Work out the cell.** The band's caption gives its rows as a Roman numeral ("Mitt LV Gengen" is 55 rows): the
   band's height in px divided by that is `--approx`.
3. **Read it:**

   ```bash
   uv run <style>/chart.py <dir>/pic/<page>.jpg --box x0,y0,x1,y1 --approx 17 --inner 0.3 \
       --out <dir>/work/raw.txt --preview <dir>/work/check.jpg
   ```

4. **Check it before going on.** It prints the cells it found ("34 x 55 cells"): the second number must be the
   caption's. Open `check.jpg`: the found grid is cyan, with a red dot in every cell read as filled and a green dot
   in every cell read as empty. Every dot sits in the middle of a cell. Dots on the lines mean the pitch is off:
   correct `--approx`, or move the box's edge by half a cell, and read again.

## Clean the motif

```bash
python3 <style>/chartview.py <dir>/work/raw.txt <dir>/work/raw.png --px 14      # numbered rows and columns
python3 <style>/motif.py <dir>/work/raw.txt <dir>/pic/motif.txt --crop x0,y0,x1,y1 --sym x --from right --strays 2
```

- `--crop` is in cells, read off `raw.png`: the motif without the band's border rows or its neighbours.
- `--sym x` finds the mirror axis and prints how well the halves agree. 0.9 or more is a symmetric motif with a
  woodcut's slips: mirror it. Under 0.85 the crop is wrong or the motif was never symmetric: fix the crop, or leave
  `--sym` off. `--from right` (or `left`) keeps the whole of the half the frame did not cut and mirrors it.
- `--sym d4` is for a motif that is the same turned a quarter (a rose, a knot).
- Then open `motif.txt` and take out, by hand, any stitches standing apart from the motif. Why: two detached pairs
  beside a tree's scrolls read as specks at phone size.
- Write what you did into the page's record in `pic/sources.json`: add `"charts": ["motif.txt"]` and a `"note"`
  naming the page, the crop, what was mirrored and every cell removed. The credit then says "after" its maker
  ("Tree of life after Johann Siebmacher, Nuremberg 1597"), since the chart is a reading, not a facsimile.

## How to tell it worked

Draw the cleaned chart (`chartview.py <dir>/pic/motif.txt <dir>/work/motif.png --px 12`) and look at it beside the
page:

- You can name the motif at that size, and every arm, leaf and scroll of the printed one is there.
- Its two halves match cell for cell, and no stitch stands alone.
- Its outline is the book's: nothing was redrawn to look neater.

## A photograph for the cloth

Only for the OVER A PHOTOGRAPH carrier. Search two sources (`source search commons "<place> <what> <decade>"`,
`source search loc "..."`), look at the contact sheets (`source thumbs`), and keep one that passes, in order:

1. **Public domain or CC0,** with a maker, a title and a year you can print. `source get` refuses the rest.
2. **Monochrome or sepia.** The thread is the only colour on the sheet.
3. **Big enough to be the whole sheet:** 2,480 px or more across the part you will show.
4. **A calm light area as large as the motif** (half the sheet's width, such as smoke, sky or a wall) **and a calm
   dark band for the title.** People are small, or turned away: nothing sewn may cross a face.

It is used whole, in its own tones: no filter, no duotone, no frame, cropped only by the sheet. Its credit is one
block of small type: the maker, the title in italics, the year.
