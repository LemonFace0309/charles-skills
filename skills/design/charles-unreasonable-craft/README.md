# charles-unreasonable-craft

![What AI gives you on top: a split hero with the driver's name, a paragraph and two buttons. With charles-unreasonable-craft below: VARGA across the page behind him, and the cursor a liquid lens that shows his helmet](examples/kai-varga.jpg)

Holds a new site, page, app screen or redesign to the bar of an Awwwards Site of the Day and an Apple Design Award.

```bash
npx skills add LemonFace0309/charles-skills --skill charles-unreasonable-craft
```

Add `-g` to install it for every project, or copy this folder into `~/.claude/skills/` (Claude Code) or
`~/.agents/skills/` (Codex).

## What it does

- Renders three or more directions side by side before picking one
- Designs from one system and generates its own assets
- Checks every page and animation frame by frame at every screen size, then has a fresh critic score the result

## Example

From my reel: a landing page for Kai Varga, a made-up Formula 1 driver. The top page is what AI gives you. With the
skill, five start lights count the page in to 100%, his name lands behind him, and the cursor becomes a liquid lens
that shows his helmet.

![The loader: five columns of red start lights over a blue page, with 100% counted in large type](examples/start-lights.jpg)

## Try it

```text
/charles-unreasonable-craft a landing page for my ceramics studio
/charles-unreasonable-craft redesign the onboarding screens of my iOS app
```

## Needs

Node 18+, ffmpeg and Google Chrome for its capture scripts (`npm install --prefix scripts` from this folder), and
Xcode for iOS apps. Generated assets use whichever API keys you have (fal, OpenAI, Gemini, ElevenLabs, Replicate). No
other skills: the critique method and the motion rules it works by are inside it.

## Pairs with

[charles-polish](../charles-polish/) for a pass on a screen that's already built.

## Credits

The critique method and the storyboard and live-tuning steps are adapted, in my own words, from Josh Puckett's
[Interface Craft](https://www.interfacecraft.dev). The physical-motion rules (velocity hand-off, momentum, rubber
banding, materials) come from Apple's talk [Designing Fluid Interfaces](https://developer.apple.com/videos/play/wwdc2018/803/)
(WWDC 2018), and the curves and timings match [charles-ux-animation](../charles-ux-animation/)'s, which credits
Emil Kowalski.
