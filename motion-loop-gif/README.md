# motion-loop-gif

Turns your content (a process, a list of steps, a plan, a loop, or a set of numbers) into one short motion-graphics GIF, 6 to 10 seconds long, that loops with no visible jump. Every frame is drawn in code from one HTML file, never by an image or video model, so every word and number stays exactly as you gave it. Made for LinkedIn, X, newsletters, and slides.

## When to use it
- You want an animated GIF of a process, numbered steps, a roadmap, an ops cycle, an agent loop such as ReAct, a Gantt plan, or a chart.
- You want to show items being judged and sorted, for example claims passing a check gate and dropping into Correct / Partial / Incorrect bins with counters.
- You want a card infographic where a spotlight moves from card to card.
- You want the loop checked by numbers, not by eye: the script measures that the first and last frames match.

Not for animating an image or figure you already have, SVG mascots or sprite sheets, or long videos with voice.

## Example request
> /motion-loop-gif the ReAct agent loop, warm theme

## Example output

![Looping GIF of the ReAct agent loop: a token laps Thought, Action and Observation with an iteration counter, then exits along the "goal met?" arrow to the Final answer card](example-agent-loop.gif)

This GIF was rendered from the bundled `assets/example-agent-loop.html` with:

```bash
python scripts/render_gif.py assets/example-agent-loop.html example-agent-loop.gif --theme warm --offset 6.0 --width 720
```

The script's measurements for this GIF:

| Metric | Meaning | Value | Target |
|---|---|---|---|
| `seam_scene` | difference between the first and last moment of the scene | 0.00 | 0.00 |
| `seam_gif` | difference between the last and first GIF frame | 0.06 | 1.5 or less |
| `excursion` | biggest change from frame 1 (proves the motion is visible) | 3.97 | 2.0 or more |
| `size_mb` | file size | 0.71 | under 5 for social media |

`--offset 6.0` makes the first GIF frame the "done" moment (Final answer lit), so link previews show the finished picture.

### Second example: claim sorter (dark theme)

> /motion-loop-gif how the fact-checker skill sorts claims, dark theme

![Looping GIF of the claim sorter: two claims from a post about the Eiffel Tower pass through a source check (papers, .gov data, news) and drop into Correct / Partial / Incorrect bins with counters, while the opinion "the most beautiful tower in the world" is left out](example-factcheck.gif)

This GIF uses the claim sorter recipe (closest example: `assets/example-sorter.html`). It is 720×900 pixels, 160 frames, 8 seconds per loop, and 0.90 MB. The first frame shows the finished result (1 correct, 1 incorrect, fix offered), so link previews show the full picture.

## How it works
1. **Ask once:** content word for word, recipe, size (1080×1080, 1080×1350, or 1200×675), and theme (dark or warm).
2. **Pick a recipe by the shape of the story** (a pipeline, a checklist, a loop, items sorted into categories, work over time, rich stages, or one number), and avoid repeating the recipe of the previous GIF. Then **pick a motion pattern:** *build, hold, return* (the picture builds, holds with one small moving detail, then returns to empty) or *spotlight walk* (the full picture stays visible while a highlight moves card by card).
3. **Build one HTML file** from the closest example in `assets/`. A single `draw(t)` function draws every moment, with no timers or randomness.
4. **Render and measure** with `scripts/render_gif.py`.
5. **Look at the check frames** before delivering.

## Requirements
Python with `playwright` and `pillow`, `ffmpeg`, and Chrome or Playwright's Chromium.

## Install
```bash
cp -r motion-loop-gif ~/.claude/skills/
```
Full instructions for the agent: [SKILL.md](SKILL.md)
