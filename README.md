<p align="center">
  <a href="https://www.instagram.com/charles.unemployed/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset=".github/assets/banner-dark.webp">
      <source media="(prefers-color-scheme: light)" srcset=".github/assets/banner-light.webp">
      <img alt="Charles' Skills, for Claude Code and Codex" src=".github/assets/banner-light.webp" width="680">
    </picture>
  </a>
</p>

# Charles' skills

[![skills.sh](https://skills.sh/b/LemonFace0309/charles-skills)](https://skills.sh/LemonFace0309/charles-skills)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue)](LICENSE)
[![Instagram](https://img.shields.io/badge/instagram-%40charles.unemployed-E4405F?logo=instagram&logoColor=white)](https://www.instagram.com/charles.unemployed/)

The skills I use to design apps and make my reels, for Claude Code, Codex and any agent that reads `SKILL.md`. I show
them working in my reels on [Instagram](https://www.instagram.com/charles.unemployed/), and every skill I've given away
there lives here.

<p align="center">
<a href="skills/drops/charles-hero-mockups/"><img src=".github/assets/hero-mockups.jpg" width="49%" alt="charles-hero-mockups: Mirage, a hot pink hero for a sunglasses brand, with a green visor"></a>
<a href="skills/design/charles-ux-animation/"><img src=".github/assets/ux-animation.webp" width="49%" alt="charles-ux-animation: a shoe added to the bag. The button presses, a copy of the shoe arcs into the bag and the count lands"></a>
<a href="skills/design/charles-store-screenshots/"><img src=".github/assets/store-screenshots.jpg" width="49%" alt="charles-store-screenshots: the first three frames of a Strava set, with one route running across all three"></a>
<a href="skills/drops/charles-create-posters/"><img src=".github/assets/create-posters.jpg" width="49%" alt="charles-create-posters: a mouse under a Mickey-shaped shadow for Disney, and a ghost in a bedsheet for Snapchat"></a>
<a href="skills/editing/charles-explainers-assets/"><img src=".github/assets/explainers-assets.jpg" width="49%" alt="charles-explainers-assets: two fixes, each before and after: a late photo pushes a button out from under the cursor until its space is kept, and an agent cursor deletes a label above a headline"></a>
<a href="skills/drops/charles-3d-explainers/"><img src=".github/assets/3d-explainers.jpg" width="49%" alt="charles-3d-explainers: How does sand think? A glowing grain of sand opens a 3D explainer on how chips are made"></a>
</p>

## Install

```bash
npx skills add LemonFace0309/charles-skills --skill '*'
```

That installs every skill. Add `-g` to install them for every project, not only this one. For one skill, name it:

```bash
npx skills add LemonFace0309/charles-skills --skill charles-unslop
```

Leave off `--skill` to pick from a list grouped by shelf.

<details>
<summary>Claude Code plugins, or by hand</summary>

<br>

In Claude Code you can add a whole shelf at once:

```text
/plugin install design --marketplace LemonFace0309/charles-skills
/plugin install drops --marketplace LemonFace0309/charles-skills
/plugin install editing --marketplace LemonFace0309/charles-skills
/plugin install qol --marketplace LemonFace0309/charles-skills
```

On Claude Code before 2.1.275, run `/plugin marketplace add LemonFace0309/charles-skills` first, then
`/plugin install design@charles-skills`. A plugin skill is called with its shelf in front, like
`/design:charles-unslop`. Pick one way to install: a skill installed both ways loads twice.

By hand, copy a skill's folder into `~/.claude/skills/` for Claude Code or `~/.agents/skills/` for Codex:

```bash
git clone https://github.com/LemonFace0309/charles-skills
cp -R charles-skills/skills/design/charles-unslop ~/.claude/skills/
```

</details>

## Use

Start a new session, then ask for it by name:

```text
/charles-unslop this login page
/charles-color-analysis critique the colours of my landing-page hero, hero.png
/charles-ux-animation the add-to-cart flow
/charles-hero-mockups four landing-page heroes for a ceramics studio, from my reference folder
/charles-store-screenshots three App Store screenshot sets for my habit tracker, from the captures in ./shots
/charles-learn-anything help me understand anti-aliasing
```

Codex uses `$charles-unslop` instead of the slash.

## The skills

### [Design](skills/design/): for the apps I build

| Skill | Use it when |
| --- | --- |
| [charles-unslop](skills/design/charles-unslop/) | A screen looks AI-generated and you want it to look designed |
| [charles-design-principles](skills/design/charles-design-principles/) | You're designing a screen, component or design system, or one looks off and you can't say why: few alignment lines, one colour temperature, clean layers, every state designed and nothing left waiting |
| [charles-polish](skills/design/charles-polish/) | The UI works but feels off, and it needs a last pass on states, spacing, contrast and motion |
| [charles-ux-animation](skills/design/charles-ux-animation/) | Your interface works but doesn't feel good yet: taps, menus, modals and page changes that should move with intent |
| [charles-color-analysis](skills/design/charles-color-analysis/) | Your colours clash, look muddy or just feel off, and you want exact fixes with before/after previews |
| [charles-unreasonable-craft](skills/design/charles-unreasonable-craft/) | A site or app screen has to wow people, held to the bar of an Awwwards Site of the Day |
| [charles-store-screenshots](skills/design/charles-store-screenshots/) | You need App Store screenshots that make people stop scrolling, rendered at Apple's exact sizes |
| [charles-create-graphics](skills/design/charles-create-graphics/) | You want a poster or a postage stamp in a named look, with live type, real pictures and true words: botanical, space photography, Japanese Swiss, motion blur sports poster, X-ray poster, utilitarian design, magazine cover, supergraphics, soft focus, neo-Swiss, vintage editorial poster, ethereal, tech spec, bitmap poster, duotone anime, torn paper poster, editorial brutalism, line and spectrum, visible grid, photo doodle, grainy gradient, experimental poster, spectrum gradient, brutalist typography, fragmented photography or industrial sci-fi, or two looks fused in one poster, with foil when you ask |
| [charles-extract-aesthetic](skills/design/charles-extract-aesthetic/) | You love a style (a designer's posts, a board, a site) and want to recreate it: it extracts the look into a guide an agent follows to make new pieces in it, tested until blind critics rank them beside the originals, and tells you what it's called and why it works |
| [charles-find-references](skills/design/charles-find-references/) | You need real work to look at before you design: describe a look or show a photo, and it finds 12 to 16 human-made pieces in it, with credits, what the look is called and what they share |

### [Drops](skills/drops/): specialist skills, one craft each

Each drop goes deep on a single craft.

| Skill | Use it when |
| --- | --- |
| [charles-hero-mockups](skills/drops/charles-hero-mockups/) | You want to see a landing page's look before you build it, or pitch a client three art directions as finished images |
| [charles-hero-effects](skills/drops/charles-hero-effects/) | Your hero looks flat and you want real effects added one at a time that stack: a grainy gradient, a 3D parallax, clouds and god rays on a photo, or a brush stroke on a sheet of paper |
| [charles-liquid-glass](skills/drops/charles-liquid-glass/) | You want Apple-style liquid glass on your landing page: a glass tile you can drag that bends your real photo and headline, in prism warp, deep dome, clear crystal or frost veil |
| [charles-design-tips](skills/drops/charles-design-tips/) | Your screen works but looks thrown together: long text centred, grey greys, one heavy shadow, buttons labelled Submit and empty states with nowhere to go |
| [charles-design-laws](skills/drops/charles-design-laws/) | A screen or flow feels confusing or cluttered: too many choices, groups that don't read as groups, nothing that says what to do next |
| [charles-create-posters](skills/drops/charles-create-posters/) | You want a poster people share for a company, brand or project: one witty picture that could only be that subject, with the art direction of Quartr's posters (earnings details only when you ask) |
| [charles-app-audit](skills/drops/charles-app-audit/) | Your app is about to go live and you want to know what could get you hacked, sued or hit with a surprise bill: keys in the browser, a database anyone can read, texts or AI anyone can trigger, no spending cap, and the privacy and store rules |
| [charles-cinematic-grade](skills/drops/charles-cinematic-grade/) | You want a photo to look like a still from a film: the light split into a rainbow at one edge, film grain, a warm glow round the bright parts, more light, and deeper, slightly blue shadows |
| [charles-3d-explainers](skills/drops/charles-3d-explainers/) | You want a cinematic 3D explainer, or 3D cutaways for a talking-head video |
| [charles-arcade-assets](skills/drops/charles-arcade-assets/) | You want playful pixel-art motion graphics timed to a voiceover |

### [Editing](skills/editing/): how I make my reels

| Skill | Use it when |
| --- | --- |
| [charles-virality](skills/editing/charles-virality/) | You want a short video to go viral, or to know why one flopped: an idea that already worked, a strong hook, a question that keeps people watching and a good ending |
| [charles-reel-plans](skills/editing/charles-reel-plans/) | You have a video idea and a reference, and want the script, real assets, caption and music before you film |
| [charles-scripting-voice](skills/editing/charles-scripting-voice/) | A script sounds like AI and you want it to sound like you talking |
| [charles-claude-editing](skills/editing/charles-claude-editing/) | You have raw talking-head footage and want a finished reel with captions, overlays and music |
| [charles-explainers-assets](skills/editing/charles-explainers-assets/) | A line in your video explains something and needs a clean visual that teaches it, timed to your words |
| [charles-launch-videos](skills/editing/charles-launch-videos/) | You're launching software and want a fast, beat-cut film of your app's real interface, shot like a car commercial with a moving camera and a lens |

### [QoL](skills/qol/): small things that save time

| Skill | Use it when |
| --- | --- |
| [charles-analytics-deep-dive](skills/qol/charles-analytics-deep-dive/) | You want your subscription app's analytics gone through in depth: paywall, trials, cancels, revenue and price tests against benchmarks, with what to fix first |
| [charles-eli14](skills/qol/charles-eli14/) | You want something explained clearly, the way a great teacher would explain it to a sharp 14-year-old |
| [charles-learn-anything](skills/qol/charles-learn-anything/) | You want to properly understand a topic in a few minutes: a narrated lesson with demos and quick checks, in Chrome |
| [charles-review-artifact](skills/qol/charles-review-artifact/) | An agent finished some work and you want to check it on one page, with each change recorded in the real app |
| [charles-storage-cleanup](skills/qol/charles-storage-cleanup/) | Your Mac is out of space and you want to know what's safe to delete |

## Credits

- `charles-unslop` is adapted from [unslop](https://github.com/heydamir/unslop) by Damir Sokolovsky and draws on Emil
  Kowalski's unslop design skill, Contra Labs' Frontier Design Benchmark, Impeccable, Anthropic's frontend-design
  skill, Nate Parrott and gokhan's How to unslop your UI videos. Its README credits each one.
- `charles-design-principles` takes its inspiration from Josh Puckett's
  [Interface Craft](https://www.interfacecraft.dev) and Emil Kowalski's design skills ([aiforui.dev](https://aiforui.dev)).
- `charles-polish` is built from Emil Kowalski's UI polish and animation skills ([aiforui.dev](https://aiforui.dev))
  and Josh Puckett's [Interface Craft](https://www.interfacecraft.dev).
- `charles-unreasonable-craft` adapts the critique method and the storyboard and live-tuning steps of Josh Puckett's
  [Interface Craft](https://www.interfacecraft.dev), and the physical-motion rules of Apple's
  [Designing Fluid Interfaces](https://developer.apple.com/videos/play/wwdc2018/803/) (WWDC 2018).
- `charles-ux-animation` is built on Disney's 12 principles of animation (Frank Thomas and Ollie Johnston, *The
  Illusion of Life*), Raphael Salaja's [userinterface.wiki](https://www.userinterface.wiki), Jon Yablonski's
  [Laws of UX](https://lawsofux.com), Emil Kowalski's animation skill and his
  [Practical Animation Tips](https://animations.dev/learn/animation-theory/practical-animation-tips) lesson, and the
  [Animations](https://www.interfacecraft.dev/library/animation-tips) lesson in Josh Puckett's Interface Craft. Its
  README credits each one.
- `charles-extract-aesthetic` takes inspiration from ibelick's
  [extract-taste](https://github.com/ibelick/skills/tree/main/skills/extract-taste) and Easya's
  [three steps for AI pictures that don't look AI](https://x.com/Callmeeasya/status/2128324951598129251).
- `charles-design-tips` takes twelve of its tips from Dan Liu's threads on
  [text layout](https://x.com/danliu/status/1576997489529344001) and
  [choosing colors](https://x.com/danliu/status/1579536039139758080), and eight from Emil Kowalski's design rules
  ([aiforui.dev](https://aiforui.dev)).
- `charles-design-laws` is built on Jon Yablonski's [Laws of UX](https://lawsofux.com), Jakob Nielsen's
  [progressive disclosure](https://www.nngroup.com/articles/progressive-disclosure/), Eric Johnson and Daniel
  Goldstein's 2003 study of defaults, and Raphael Salaja's [userinterface.wiki](https://www.userinterface.wiki).
- `charles-hero-effects` runs [Paper Shaders](https://shaders.paper.design) (Apache-2.0), installs Clouds from
  [Canvas UI](https://canvasui.dev) by David Haz with Canvas UI's own line, and makes depth maps with
  [Depth Anything V2](https://github.com/DepthAnything/Depth-Anything-V2) Small.
- `charles-liquid-glass`'s four looks are inspired by Divan Raj's
  [post on X](https://x.com/desdivj/status/2124447391416033354): I measured his clips frame by frame and wrote my own
  code.
- `charles-app-audit` merges ideas from the security skills of Anthropic, Cloudflare, OpenAI, Sentry and Trail of
  Bits, raroque's vibe-security-skill and BehiSecc's VibeSec-Skill, with OWASP's Top 10 lists and the platforms' and
  regulators' own rules. Its README links each one.

## License

MIT, except `charles-unslop`, which is CC BY 4.0 like the unslop it's adapted from, and the Paper Shaders inside
`charles-hero-effects/kit/vendor/`, which keep their Apache-2.0 licence and NOTICE. The fonts in the editing kits are
under the SIL Open Font License, with each licence beside its font, and the Earth textures and 3D models in
`charles-3d-explainers/kit` list their sources and licences in a `NOTICE.md` beside them.
