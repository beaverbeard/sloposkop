# Sloposkop

[Русский](README.md) · [English](README.en.md)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/pointnote-en-dark.png">
  <img src="assets/brand/pointnote-en-light.png" alt="Sloposkop. An eye on two slides." width="1280">
</picture>

**Sloposkop helps AI agents find and fix visual AI slop.** It compares a design with its brief, explains where the message gets lost and suggests small, targeted edits. Use it for slides, charts, illustrations, websites, interfaces and packaging.

> **Working on the words, too?** Give [Megatext](https://github.com/beaverbeard/megatext) your notes or a draft in Russian. It can turn an outline into a talk, sharpen slide headlines and check facts. Include a couple of writing samples to help it match your voice.
>
> **Putting a deck together?** Use [PointNote](https://github.com/beaverbeard/pointnote) to shape the story and design the slides. Then give Sloposkop the brief and the deck. Ask it to check whether key numbers are legible at presentation size, charts exaggerate differences or caveats got lost in the layout.

[Download the skill](https://github.com/beaverbeard/sloposkop/releases/latest/download/sloposkop.zip) · [Install](#installation) · [50 examples](https://beaverbeard.github.io/sloposkop/en.html) · [Research](#research) · [Русский](README.md)

## What decision are we asking for?

One location took 50 orders in a week. Of those, 38 came in after 6 pm. The team wants to try an evening shift for two weeks. Three identical cards give the proposal, the evidence and the caveat equal weight.

![The proposal moves into the heading and a dot chart shows 38 of 50 orders.](docs/examples/06-pitch.png)

The audience can now see what to vote on. The dots show the share of evening orders. The note beside them makes it clear that one week of observations at a single location cannot speak for the entire chain.

## Research

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/numbers-en-dark.svg">
  <img src="assets/brand/numbers-en-light.svg" alt="1,566 distinct works, 576 evidence cards, 40 checks, 50 example pairs." width="1280">
</picture>

We reviewed research and practitioner observations across **17 topics**, from anatomy, light and object function to multilingual lettering, interaction and slide narratives. Each topic includes 100–136 works. We read relevant sections of full texts and recorded methods, examples and limitations.

| What we collected | What the numbers mean |
|---|---|
| **1,924 entries** | 939 directly addressed a review question. Another 985 supplied context, explanations or counterexamples. |
| **1,566 distinct works** | 209 works appeared in multiple reviews, accounting for 358 repeat entries. Different publications can still share datasets. |
| **576 cards** | 326 empirical observations, 36 practitioner observations, 171 analytical syntheses and 43 hypotheses to test. |
| **40 checks across 8 modules** | Overlapping observations are grouped by how to inspect the design. Each check has a failure case, a legitimate exception and a repair to verify. |
| **50 before-and-after pairs** | 100 purpose-built layouts. Both versions use fictional examples. The artwork is in Russian, with an English walkthrough for every pair. |

[Source register](research/sources.csv) · [Topic table and data guide](research/README.md#english-data-guide) · [Russian source cards](.claude/skills/sloposkop/references/cards.jsonl) · [Reproduce the counts](tests/check.py)

### What people notice

In [Kamali et al., section 5.6](https://doi.org/10.1145/3706598.3713962), participants left 34,675 optional comments explaining why they suspected AI generation. Anatomy came up in 61% of comments, style in 30%, and object function in 21%. Comments could mention more than one category. In the researchers’ own annotations, functional problems were the most common.

Even when the hands look fine, it pays to follow the chain.

![Before, the bicycle chain falls short of the rear wheel. After, it connects the two sprockets.](docs/examples/17-bike.png)

## What changes in practice

### Keep the purple. Bring back the bread.

A bakery takes reservations for the next batch. Its homepage talks about care and tradition. A customer needs to know what is in the oven, when it will be ready and how to reserve a loaf.

![A generic hero becomes a preorder screen with bread, time, price and weight.](docs/examples/01-bakery.png)

The details come from the brief. If price or availability is unknown, the review should flag the missing information. Inventing an offer would create a new problem.

### Check the impression as well as the numbers

Friday sold 98 tickets and Saturday sold 100. Both charts have accurate labels. On the left, the axis starts at 96, making the second bar twice as tall.

![The chart on the right shows the same two-ticket difference from a common zero baseline.](docs/examples/02-bars.png)

The encoding matters. Bar length carries the comparison here. A line chart of small fluctuations can benefit from a clearly marked, narrow range.

### Change the color of one cat

An animal shelter needs a poster for three orange cats and two gray cats. The lettering is crisp, the composition works and there are exactly five cats. Ready to print?

![Two orange cats on the left. On the right, the center cat has changed color to match the brief.](docs/examples/11-cats.png)

Only **one** cat needs a change. The collars, expressions, background and composition are worth keeping. That distinction drives the review.

**[Browse all 50 examples →](https://beaverbeard.github.io/sloposkop/en.html)** · [View on GitHub](docs/examples/README.en.md)

The collection covers 12 web and app screens, nine illustrations, 11 data graphics and diagrams, ten typography and branding examples, and eight presentation examples.

## Two modes

| Mode | When to use it | What you get |
|---|---|---|
| **Detect** | “Review this”, “flag problems”, or any ambiguous request | Specific locations, task impact and proposed changes. Files stay untouched. |
| **Fix** | Explicit requests to edit or repair the work | Targeted changes where the agent has access, a repeat check and a clear distinction between completed edits and suggestions. |

Start with the complete artifact, the brief and the intended viewing size. Name the details that must survive any edit. It is fine for a review to find nothing worth changing.

### Prompts to try

**Landing page**

> Use Sloposkop in Detect mode. Review this page at phone width. Where do generic claims push the booking task out of view? Tell me what you would keep. Leave the files untouched.

**Slide deck**

> Read only the headings first. Then compare every conclusion with the source table and the charts. Give me slide numbers where the claim exceeds the evidence. Keep intentional repetitions.

**Product line**

> Use Sloposkop to fix a copy of the packaging series. Correct only discrepancies against the product sheet. Check SKU, origin, flavor and weight. Preserve the approved colors and verify the export.

**Overly polished illustration**

> Hide the caption. What happened here, and which details belong to this particular story? Suggest a minimal change if the treatment erased something important. Do not add artificial imperfections.

## Installation

Ask an agent with local skill installation support to do the following.

```text
Install Sloposkop from https://github.com/beaverbeard/sloposkop
The skill directory is .claude/skills/sloposkop
Keep SKILL.md, agents, references and scripts together.
Open the English guide and verify that checks D1 and S3 are available.
Leave my project files untouched.
```

For manual installation, [download sloposkop.zip](https://github.com/beaverbeard/sloposkop/releases/latest/download/sloposkop.zip). It contains a single bilingual skill folder. If your application supports skill ZIP imports, use the ZIP directly. Otherwise extract the folder into the agent's skill directory. Typical local paths are `~/.codex/skills/sloposkop/SKILL.md` or `~/.claude/skills/sloposkop/SKILL.md`.

Open a fresh session, attach a design and ask for “Sloposkop, Detect only”. For image-capable chats without native skill support, attach the [English field guide](.claude/skills/sloposkop/references/english.md) alongside the artifact. Editing and browser checks depend on the host's available tools.

## The eight modules

[The English guide](.claude/skills/sloposkop/references/english.md) includes the complete set of 40 checks. The expanded case notes and research card catalog are in Russian.

| Module | What to inspect |
|---|---|
| Scene | Anatomy, grip, contact, construction, reflections, physical support, counts, roles and cultural detail. |
| Type | Strings, label targets, spacing, language-specific glyphs, font fallback and OCR mistakes. |
| Style | Material texture, a lost event, generic templates and decorative elements that imply false status. |
| Series | Product identity, imported reference details and regressions after edits. |
| Interfaces | Task priority, behavior, recovery, input methods, focus and contrast. |
| Data | Values, baselines, directed links, sample size and what a comparison can support. |
| Slides | Narrative, viewing conditions, editable layers and export. |
| Evaluation | Candidate selection, provenance and checking the whole task. |

## Local tools and validation

- [lookup.py](.claude/skills/sloposkop/scripts/lookup.py) retrieves evidence cards by check code or card ID.
- [compare.py](.claude/skills/sloposkop/scripts/compare.py) compares selected text and structure in two SVG, PPTX or PDF files. PDF support requires PyMuPDF.
- [probe.js](.claude/skills/sloposkop/scripts/probe.js) inspects a browser frame for clipping, covered targets and some labeling and contrast issues.

These scripts run locally without calling AI services. The agent itself runs in the application you chose.

Our [96 browser fixtures](tests/README.md) cover eight tasks in six variants, each with a faulty and a control state. Repairs for the 48 faulty cases were scripted. The tests check engineering behavior. We have yet to measure how often an agent independently picks the right fix on unfamiliar projects or how people respond to the results.

## Can it tell who made an image?

Visual cues alone cannot establish authorship. Smooth skin can come from retouching. Repeated cards may help compare equivalent plans. Sloposkop looks for a consequence you can demonstrate. A screenshot can show a button. Confirming what it opens or whether a failed attempt preserves user input requires a working interface.

## Using Sloposkop with PointNote

With both skills installed, try this prompt.

> Build a meeting deck from my brief using PointNote. Then run Sloposkop in Detect mode. Show me where the proposal could be mistaken for a fact, where a chart conflicts with its headline and what went missing in the PDF export. If the PDF is unavailable, say so. Leave the slides unchanged.

Sloposkop also works on its own with slides from any presentation editor.

[ZIP in this repository](docs/downloads/sloposkop.zip) · [MIT license](LICENSE) · [Credits and third-party material](THIRD_PARTY_NOTICES.md) · [Report an issue](https://github.com/beaverbeard/sloposkop/issues)

If a suggested change damaged a good design decision, a small example with the original goal and the detail worth protecting is particularly useful. Remove confidential material before posting.
