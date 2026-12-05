# Blind rounds

**Contents:** A round · The maker's brief · The blind set · The same-hand critic · The ranking critic · Scoring ·
Climbing · The record · Limits

## A round

New maker, new subjects, new critics, every time. The frozen `STYLE.md` in `rounds/rN/` is the only thing being
tested.

1. `cp STYLE.md rounds/rN/STYLE.md`.
2. Launch the maker with the brief below. Wait for its pieces and its report.
3. `E blind --real <4 to 6 refs> --ours <its pieces> --weak naive/n1.png naive/n2.png --out rounds/rN/blind
   --key keys/rN.json`.
4. Launch both critics at once, each with its prompt below.
5. `E score --key keys/rN.json --rank "<letters, best first>" --called "<letter>=<call> ..." --caught "<letters>"
   --log rounds/log.jsonl`.
6. Climb (below). Add the round to `essence.json` → `rounds`, and rebuild the page.

Pick the real pieces for step 3 from the set's strongest, across its range (`variables`), and never only the ones
nearest ours. Why: a critic shown only the plainest originals passes anything.

## The maker's brief

A fresh agent with no context. Give it this, filled in, and nothing else:

> Make <N> <medium: posters / screens / photographs / ...> at <size>, one about each of these: <subject 1>, <subject
> 2>, <subject 3>. Follow `<work>/rounds/rN/STYLE.md` exactly. It's the only guide you have. Tools: <the kit's path,
> and the image model or renderer STYLE.md names>. Write only in `<work>/rounds/rN/maker/`, and save each finished
> piece there as `<subject>.png` at full size. Don't open any other file or folder in `<work>`, and don't start other
> agents.
>
> When you're done, reply with:
> 1. the paths of the pieces;
> 2. every place STYLE.md was unclear, contradicted itself, or left you guessing, with its heading;
> 3. anything a tool got wrong.

Subjects come in a person's words, of the same kind as the set's (another company when the set is company posters,
another album when it's covers), never one the set had, and new every round. Why: a maker that has seen the refs
copies them, one that has made a subject before remembers it, and a subject of another kind gives ours away by
itself.

## The blind set

`blind` crops every image to one aspect, cuts `--trim` off every side the same way, resizes all to one width, strips
metadata, shuffles them to `a.jpg`, `b.jpg` and so on, and writes the key outside the critics' folder. `--out` must
be a new folder, and a VOID's new critic reads the same one.

- **Size.** Show the pieces the way people meet them. A poster or post is 1080 wide, with phone copies at 780. A web
  page is its 1440 screenshot, with the 390 one as the phone copy.
- **Give-aways.** Use `--trim` when the real pieces have a border, a handle, a watermark or a platform frame the
  others lack. Make ours at the set's aspect, so cropping doesn't crop them more than the originals. Why: a critic
  will sort by any difference it can see, including the shape.
- **The weak control** is the naive pieces from step 4 of SKILL.md. They stay the same in every round, so each
  critic's eye is measured on a known answer.

## The same-hand critic

It tests the essence. Fill in N, the medium and the paths, and change nothing else:

> You are a curator who authenticates design work. Most of these N <medium> pieces are by one designer. Some were
> made by other people who studied that designer's work and tried to make pieces like it. You know nothing else
> about them.
>
> Open every image with the Read tool, the full-size file first, then its phone copy: <paths printed by blind>.
>
> Rules: look only at those files. Don't open any other file or folder, search the disk or start other agents. For a
> closer look at a detail, you may crop a region with `python3 -I` and Pillow into `<the blind folder>-crops/` and
> read the crop. Write nothing else. Finish in one pass.
>
> 1. In three sentences, what does this designer's work have in common: the decisions every one of their pieces
>    makes?
> 2. List the letters of every piece you believe is NOT by the designer. It can be any number, including none. The
>    designer works on many subjects, so never count a subject or an idea against a piece.
> 3. For each piece you listed, name exactly what gave it away (position, size, colour, spacing, texture, light,
>    type), and what the designer would have done instead.
> 4. For each piece you didn't list but hesitated over, say what made you hesitate.
>
> Reply with your answers only, under 600 words.

Its letters from question 2 go into `--caught` ("none" when it lists none). Its answer to question 1 is a second
reading of the essence: a decision it names that `STYLE.md` lacks is a candidate rule, counted in the set like any
other.

## The ranking critic

It tests the quality. Fill in N, the medium and the paths, and change nothing else:

> You are an art director judging N <medium> designs. They come from different studios. You know nothing else about
> them, and don't guess who made what beyond what the questions ask.
>
> Open every image with the Read tool, the full-size file first, then its phone copy: <paths printed by blind>.
>
> Rules: look only at those files. Don't open any other file or folder, search the disk or start other agents. For a
> closer look at a detail, you may crop a region with `python3 -I` and Pillow into `<the blind folder>-crops/` and
> read the crop. Write nothing else. Finish in one pass.
>
> 1. Rank them from strongest to weakest for craft and wow, as finished pieces a top studio would publish. Give one
>    ranking, no ties, with one or two sentences on each.
> 2. For each, name its three weakest things, with the exact place (position, size, colour, spacing, texture). Say
>    which only show at phone size.
> 3. For each, say whether it looks hand-made by a designer, generated, templated, or you can't tell, and point to
>    the evidence.
> 4. Which would you guess a top human designer made?
> 5. For the two you ranked lowest: what exactly would have to change for each to rank first?
>
> Be as hard on all of them as on your own studio's work. Reply with your answers only, under 700 words.

Its ranking goes into `--rank` (letters, best first), and its third answer into `--called` (`a=hand b=generated
c=templated d=cannot`).

When `score` calls a critic VOID, its replacement gets the same prompt plus one sentence pointing at the essence's
rules as qualities to look at ("Look especially at how each handles empty space and how small the accent colour
is"). Never point at which pieces are which.

## Scoring

`score` checks four controls, then two tests:

- **VOID**, naming the critic to replace, when a control fails: the same-hand critic missed a naive piece or accused
  half the real pieces or more, or the ranking critic put a naive piece above a real one or called a real piece
  generated or templated. That critic can't see the look, so the round says nothing about ours.
- **Essence** holds when the share of ours the same-hand critic caught is no more than the share of real pieces it
  accused (the essence gap, 0 or less).
- **Quality** holds when ours' mean rank is at least as good as the real pieces' (the rank gap, 0 or less), none of
  ours is called generated or templated, and none of ours is last among real and ours.
- **PASS** when both hold, and **FAIL** otherwise.

With `--log`, `score` also says whether the round beat the best one so far: a smaller essence gap first, then a
smaller rank gap.

## Climbing

Read the same-hand critic's tells for ours first, then the ranking critic's weak points for ours and the maker's
report, and sort each point:

```
What is it?
├── Something STYLE.md says, done wrong      → say it more plainly, with its number and why, where the maker was
├── Something STYLE.md left open              → add the decision as a step, with its why
├── Something STYLE.md got wrong              → recheck it in the set (count it again). Fix or delete the rule
├── One piece's own subject or idea           → nothing, unless 2 or more pieces show it
└── A size, margin, share or timing           → fix and measure it with the kit; no round needed
```

Why the counting: the guide is the hypothesis, the round is the test, and a fix for one piece is noise. A guide that
grows a rule per round gets worse, because every rule spends the maker's attention.

## The record

- `rounds/log.jsonl`, written by `score --log`, holds every round's verdict, both gaps, the controls and whether it
  beat the best round.
- `essence.json` → `rounds` holds one entry per round: n, verdict, caught ("1 of 3 ours, 0 of 5 real"), ours' mean
  rank, real's mean rank, controls, notes and sheet, so the page shows the climb.
- `LOG.md` gets one line per round: what gave ours away, what changed in STYLE.md, and the maker's model.

## Limits

- At most 2 makers running at once, and a round's two critics at once.
- Before spending more than $5 on image generation in one round, tell the person and wait.
- Five rounds at most unless the person asks for more (SKILL.md, step 7).
- Run makers on the model the person will make the real pieces with, and record it per round, because a guide that
  passes on one model can fail on another.
