# charles-print-neo-swiss

<p align="center">
<img src="examples/east-river-bridge.jpg" width="49%" alt="A tall poster: a 1982 survey photograph of the Brooklyn Bridge's Manhattan tower in black and white, the river below printed in cobalt, the headline East River Bridge in compressed black capitals and its Japanese name ブルックリン橋 at the top">
<img src="examples/kind-of-blue.jpg" width="49%" alt="A 3:4 poster for Miles Davis' Kind of Blue: five columns of grainy cobalt falling to near-black, each as wide as its track is long, with the timings from the 1959 label, the Japanese edition title and the album title in bone capitals">
</p>

Neo-Swiss posters and label stamps: one real monochrome photograph or a grainy gradient, a grotesk headline that
states the one fact the picture proves, and checked Japanese.

```bash
npx skills add LemonFace0309/charles-skills --skill charles-print-neo-swiss
```

Add `-g` to install it for every project, or copy this folder into `~/.claude/skills/` (Claude Code) or
`~/.agents/skills/` (Codex).

## What it does

- Finds a real photograph of your subject in open collections (the Library of Congress' survey and FSA negatives,
  the National Archives, NASA, the Met, the Rijksmuseum) and prints its maker, date and negative number. Nothing is
  generated
- Reads the record for the headline: the one fact the picture proves, as a number, a name, a few words or a
  sentence its maker wrote
- Prints the photograph as one ink (a tonal grain, photocopy black or a cut-out), lays one hot colour as a grainy
  gradient, and places the type on one margin where the picture leaves room
- With no photograph to be had (a record, a piece of music), divides the sheet by the subject's own numbers
- Sets the subject's Japanese name only when Wikipedia or the dictionary gives one, and never translates
- Renders a 1214 x 2048 poster, a 3:4 poster or a label stamp, and checks it at phone size

Both pieces at the top came out of it, made by agents that had only this skill. Every word on them is live type.

## Try it

```text
/charles-print-neo-swiss a poster about the Brooklyn Bridge
/charles-print-neo-swiss a 3:4 poster for Miles Davis' Kind of Blue
/charles-print-neo-swiss a label stamp for the Bell X-1
```

## Needs

Node 18+, Google Chrome and the npm package `playwright-core` (`npm install` in `kit/`). Python 3 with Pillow for
the contact sheets of search results. The photographs and fonts are free and download as you go; the Japanese
checks call Wikipedia's and Jisho's public APIs.

## Pairs with

[charles-print-stamps](../charles-print-stamps/) for stamp sets, grounds and foil, and
[charles-print-design](../charles-print-design/) if you're not sure which print style you want.

## Credits

The bar it's held to is Alex Socoloff's brutalism posters ([produx.design](https://produx.design)). It takes the art
direction, never his pictures or words. The bridge photograph is Jet Lowe's "View looking E at Manhattan Tower with
Manhattan Bridge in background", 1982, HAER NY-18-36, Historic American Engineering Record, Library of Congress
(public domain, via Wikimedia Commons). The Kind of Blue poster uses no picture: its timings are those printed on
Columbia CL 1355, 1959.
