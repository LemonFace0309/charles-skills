# charles-launch-videos

![Six frames from the kit's example film: the name with what it does, the paste landing on the Mac, a feature card, the range of things it carries, the tagline on the full-bleed accent, the end card](examples/ferry.jpg)

Makes launch films for software that look like the ones the best product teams post: short claims that say what each
feature does and why it matters, each proven by the real app up close, all of it cut to the beat of your song.

```bash
npx skills add LemonFace0309/charles-skills --skill charles-launch-videos
```

Add `-g` to install it for every project, or copy this folder into `~/.claude/skills/` (Claude Code) or
`~/.agents/skills/` (Codex).

## What it does

- Writes the claims first, as what each feature does and why you'd care, and checks they're short enough to read
  and held long enough to be read
- Finds the chorus or the drop in your song, fits a beat grid to it, and puts every cut, click and landing on a beat
- Rebuilds your app's real screens and films them close, with a cursor or a finger doing the work, then critiques
  its own frames against your reference films and fixes them before it hands anything over

## Try it

```text
/charles-launch-videos a 20 s launch film for my menu bar app, cut to song.mp3 from the chorus
/charles-launch-videos storyboard a launch video like this one (link) for our CLI before you build it
```

## Needs

Node 18+, ffmpeg, [uv](https://docs.astral.sh/uv/) for the beat grid, and Chrome or Remotion's own headless browser.
Everything runs on your machine; nothing costs money.

## Pairs with

- [charles-3d-explainers](../charles-3d-explainers/) when a feature needs a 3D cutaway of how it works
- [charles-reel-plans](../charles-reel-plans/) for the post's caption and the rest of the launch

## Credits

Inspiration from launch films by [Anthropic](https://x.com/claudeai/status/2127510153205608636), [Google Gemini](https://x.com/GeminiApp/status/2115845164824711247), [Meta](https://x.com/alexandr_wang/status/2104925780547399986) and [Glisse](https://x.com/kelvinzhg/status/2127449712064172086), studied frame by frame; built on [Remotion](https://www.remotion.dev/).
