# charles-virality

Gives a short video its best shot at going viral, or tells you why one flopped.

```bash
npx skills add LemonFace0309/charles-skills --skill charles-virality
```

Add `-g` to install it for every project, or copy this folder into `~/.claude/skills/` (Claude Code) or
`~/.agents/skills/` (Codex).

## What it does

- Keeps people curious, and keeps the answer out of the hook
- Plans the hook three ways: what people see, hear and read first
- Picks from nine kinds of text hook, each with an example
- Starts from a video that already went viral, and looks for an idea nobody can scroll past
- Cuts every line that doesn't give people a reason to keep watching
- Tells whoever's on camera what to improve
- Goes through a video that flopped the same way, and tells you what to fix first

## What changes

The same model got the same request, the first three seconds of a 30-second video, with and without the skill:

| Video | | Without it | With it |
| --- | --- | --- | --- |
| Why new cars smell like that | See | A face leans in and sniffs a seat still wrapped in plastic | A nose pressed against a brand-new dashboard, plastic film still on it, taking one huge sniff |
| | Hear | "You're smelling the car fall apart." | "Okay, but what are you actually smelling right now?" |
| | Read | "New car smell" is glue and plastic | You've been sniffing WHAT this whole time? |
| How supermarkets get you to buy more | See | One carton of milk in an empty cart, then the same cart full | Filmed from inside the cart: one carton of milk lands, then an avalanche of snacks and an inflatable flamingo buries the camera |
| | Hear | "You came in for milk. The store made sure you walked past everything else first." | "I came in for milk. This was planned, just not by me." |
| | Read | Why the milk is always at the back | I came in for milk. |

Without the skill, the hook gives the answer away.

It can't tell you which idea will go viral. I checked, and it guesses old winners no better with the skill than without.

## Try it

```text
/charles-virality ten hooks for a reel about why new cars smell like that
/charles-virality this got 310 views and I usually get 4,000. Why? flop.md
```

## Needs

Nothing beyond your agent. If it can search the web, it finds the viral video to start from by itself.

## Pairs with

[charles-reel-plans](../charles-reel-plans/) plans the whole reel once you have the idea.
[charles-scripting-voice](../charles-scripting-voice/) makes the words sound like you.
[charles-claude-editing](../charles-claude-editing/) cuts it.

## Credits

Inspiration from Seth Godin (the purple cow), plus my own ideas.
