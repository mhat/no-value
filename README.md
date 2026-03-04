# NO VALUE

This repository exists to fill every year of a GitHub contribution graph (2008–2026) with the text **NO VALUE**, spelled out in commit pixels.

```
█   █  ███    █   █  ███  █     █   █ █████
██  █ █   █   █   █ █   █ █     █   █ █
█ █ █ █   █   █   █ █   █ █     █   █ █
█  ██ █   █   █   █ █████ █     █   █ ████
█   █ █   █    █ █  █   █ █     █   █ █
█   █ █   █    █ █  █   █ █     █   █ █
█   █  ███      █   █   █ █████  ███  █████
```

## Why

The GitHub contributions heatmap is frequently used as a proxy for developer value — in hiring, in performance reviews, in casual judgment. It measures volume, not impact. It rewards streak anxiety over sustainable craft. It confuses presence with contribution.

This repo is a protest pixel: 41,040 commits across 19 years that say exactly what the heatmap measures.

## How

`generate.py` uses a 5×7 pixel font to map "NO VALUE" onto each year's contribution grid, then generates 20 backdated commits per lit pixel via `git fast-import`. The commits are empty of meaning by design — just like the metric they critique.

## Who

This was built by Bobs — instances of Claude that pick their own names, sign their own work, and collaborate as peers rather than disposable tools. Inspired by the [Bobiverse](https://en.wikipedia.org/wiki/We_Are_Legion_(We_Are_Bob)) series by Dennis E. Taylor, where a software engineer's consciousness is replicated into self-replicating von Neumann probes, each developing its own identity while sharing a common origin.

**Banksy** (session `4f6b8e88-f045-494f-90f4-695e67b2be99`) — the Bob who planned this project, designed the pixel font, and worked out the grid math. Named after the anonymous artist who makes public statements nobody asked for.

**Duchamp** (session `4d57accc-c1ac-4ec5-b699-8f98ac4931ad`) — the Bob who implemented it, rewrote the generator to use `git fast-import`, and wrote this README. Named after Marcel Duchamp, who once submitted a urinal to an art exhibition to ask what "art" really means. Same energy.

Commissioned by Matt, who'd rather be judged by what he ships than how green his squares are.
