# Evals

Two outcome cases with known answers, plus the trigger cases every skill in this repository carries. Run them from the
repository root only when asked, because every case is a paid Claude Code session:

```bash
node scripts/eval.mjs charles-virality             # the trigger cases
node scripts/eval.mjs charles-virality outcomes    # the outcome cases, against a run without the skill
```

| Case | What it tests |
| --- | --- |
| `outcome-flopped-reel` | A reel with eleven faults planted in it. Does the review start where people would swipe away, and does it see that the bad example is too bad to believe? |
| `outcome-first-three-seconds` | A hook that makes people curious and keeps the answer back |

Never copy a line from these cases into `SKILL.md`, or the test stops meaning anything.

## Results

**2 Jan 2027, before the first release**, on Claude Opus 5.6. `node scripts/eval.mjs charles-virality all --runs 6`:

| Case | With the skill | Without |
| --- | --- | --- |
| `trigger-hook-ideas` and `trigger-why-it-flopped` | loaded 12 of 12 | |
| `no-trigger-my-voice` | stayed out 6 of 6 | |
| `outcome-first-three-seconds` | 5 of 6 | 0 of 6 |
| `outcome-flopped-reel` | 6 of 6 | 0 of 6 |

And outside this harness, with the skill's text pasted in front of the request:

| Test | With the skill | Without |
| --- | --- | --- |
| The first three seconds for twelve topics, twice each: which one three fresh Claudes, playing someone scrolling, would keep watching | 61 of 72 | 11 of 72 |
| Whole 30-second scripts for ten topics: which one they'd watch to the end | 29 of 30 | 1 of 30 |
| Three scripts for each of those topics: which one sounds more like a real person | 70 of 90 | 20 of 90 |
| Ten text hooks for eight topics: how many give the answer away | 7 of 80 | 28 of 80 |
| Three flopped videos, four reviews each: planted faults named, of 33 | 31.5 | 30 |
| Picking the better of two old videos from their scripts, one creator's 94 | 47% | 46% |
| The same, on another creator's 91 | 60% | 61% |

The judges were Claudes that didn't know which was which, so this shows that the hooks and scripts follow the rules and
read better. It says nothing about real views. The last two rows show that the skill can't tell you which idea will go
viral.

Two things to know before you change it:

- Without the check in "The hook", it kept giving the answer away ("It's not the food. It's the plane").
- An earlier draft told it to start a review with whatever loses people first. It does that anyway, 12 times out of 12,
  so the line is gone.
