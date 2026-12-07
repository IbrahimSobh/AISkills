# AISkills

A collection of useful AI skills. Each skill lives in its own folder with a `SKILL.md` file that tells an AI agent (such as Claude) when to use the skill and how to carry it out.

![AISkills skills map](assets/aiskills-map.png)

## Skills

| # | Skill | Description |
|---|---|---|
| 1 | [fact-checker](fact-checker/) | Checks the factual claims in a piece of text against reputable sources. Returns a Markdown table rating each claim ✅ Correct, 🟡 Partially Correct, or ❌ Incorrect, with cited references, and offers a corrected version of the text. Answers in the same language as the claims. |
| 2 | [ai-news-weekly](ai-news-weekly/) | Produces a fact-only briefing of the most significant AI news from the last 7 days (models, research, open source, tools, infrastructure, funding, safety and regulation). Every item is checked live against official primary sources and dated inside the window. The briefing ends with summary counts, the sources checked, any blind spots, and the candidates that were dropped. |
| 3 | [tweet-post](tweet-post/) | Writes a 100–120 word X/Twitter post about technical work (your own project or someone else's paper or finding). Every post follows a hook → turn → substance → reasoning → close structure in plain A2–B1 English, keeps numbers exact, and ends with 2–3 specific hashtags. Supports English and Arabic (fusha). |
| 4 | [high-fidelity-summarizer](high-fidelity-summarizer/) | Compresses technical, legal, or financial text to about 25% of its length. It keeps every name, number, and term of art, follows the source's order and formatting, rewrites the prose in new words, and adds no outside information. Includes a `check_summary.py` script that checks the length band and flags terms that went missing. |
| 5 | [content-mermaid](content-mermaid/) | Creates Mermaid diagrams (flowcharts, sequence, state, ER, class, Gantt, mindmap, timeline) for technical processes and architectures. It picks the diagram type that fits the content and uses a consistent, high-contrast color system that looks the same in light and dark themes. |
| 6 | [skill-doctor](skill-doctor/) | Reviews an existing AI skill. It explains what the skill does, why, how and when it triggers, and can draw an optional workflow diagram. It then checks the skill's design quality and the technical accuracy of its content, and ends with a ranked list of fixes and an overall health rating. Edits are handed off to `skill-creator`. It works with [fact-checker](fact-checker/) (accuracy checks) and `content-diagrams` (diagrams) when those skills are available. |
| 7 | [linkedin-english-science-post](linkedin-english-science-post/) | Turns a scientific paper, abstract, or research write-up into a 200–300 word English LinkedIn post, plus 3 hook options. It never invents findings, keeps every number exact, states key limitations, and ends with "Link in the comments 👇" and 3 specific hashtags. Written in plain A2–B1 English. |
| 8 | [interactive-course-lite](interactive-course-lite/) | Turns a table of contents, notes or docs into a free, self-paced, interactive course: one offline `index.html` where every lesson pairs a plain explanation with a live demo beside highlighted code and a quiz, ending with a final quiz and a free certificate. It plans the course with you step by step, builds it from an included template, and checks it with automated tests, screenshots and a clarity checklist. Requires Node.js 22+, Chrome or Edge, and Python 3 with Pillow. |
| 9 | [content-explainer-slide](content-explainer-slide/) | Turns an experiment, paper, pipeline, or benchmark into one 16:9 story slide of 3–6 numbered cards (discovery → problem → method → where the numbers come from → result and lesson) that a junior engineer understands at first read. Every number is traceable to its source, each method step shows a visible WHY, and the result reports gains and losses honestly. Renders as a PNG via matplotlib or HTML. |
| 10 | [perplexity-answer-engine](perplexity-answer-engine/) | Answers a factual or current question in Perplexity style: it searches the live web, gives a short answer where every claim cites a numbered source with its date, and lists follow-up questions. Works in `quick` or `pro` mode, with focus options for web, academic, docs, news, or community sources. Never answers from memory. |
| 11 | [motion-loop-gif](motion-loop-gif/) | Makes a short (6–10 s), seamlessly looping motion-graphics GIF from your content: a process flow, numbered steps, roadmap, ops cycle, agent loop (such as ReAct), claim sorter (items checked and dropped into verdict bins), Gantt plan, card infographic with a moving spotlight, or animated chart. Every frame is drawn in code from one HTML file, never by an image model, and every number and word is kept exactly. A bundled `render_gif.py` script renders the GIF and measures the loop seam, the amount of motion, and the file size. Requires Python with Playwright and Pillow, ffmpeg, and Chrome. |

## Usage

To use a skill with Claude Code, copy its folder into your skills directory:

```bash
cp -r fact-checker ~/.claude/skills/
```

Then ask Claude to "fact-check" some text, or invoke a skill directly by its name, for example `/fact-checker` or `/tweet-post`.

## License

[MIT](LICENSE) © Ibrahim Sobh
