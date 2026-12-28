**1.0.0**　·　[Download ZIP](https://github.com/beaverbeard/sloposkop/releases/latest/download/sloposkop.zip)　·　[Русский](README.md)　/　English

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/header-en-dark.svg">
  <img src="assets/brand/header-en-light.svg" alt="Sloposkop. An eye on two slides." width="1280">
</picture>

**Sloposkop helps AI agents spot and fix visual AI slop.** Give it a slide, website, package or illustration. It shows where the message gets lost, suggests a small edit and points out what to keep.

[Install](#installation)　·　[10 annotated examples](examples/README.en.md)　·　[First 50 pairs](docs/examples/README.en.md)　·　[Research](#research)

We reviewed **2,266 sources** across two rounds. The first covered 1,566 works. The second added 700 new sources. Explore 60 before-and-after pairs below.

## Where’s the bread?

<picture>
  <source media="(max-width: 640px)" srcset="assets/brand/bakery-en-mobile.png">
  <img src="assets/brand/bakery-en.png" alt="Before, “More than bread” and a “Learn more” button. After, a 500 g wheat sourdough loaf for 280 ₽, pickup at 5 pm today and a “Reserve a loaf” button." width="1280">
</picture>

Crumb’s homepage had room for quality, care and tradition. Somehow it ran out of room for bread.

Now you can see what’s coming out of the oven at five, how much it costs and how to reserve a loaf. **The purple stays. It was never the problem.**

[Explore the example in the gallery](https://beaverbeard.github.io/sloposkop/en.html#n1)

## Three modes

| Mode | When to use it | What you get |
|---|---|---|
| **Prevent** | “Review my brief before design starts. How can I show that a second checkout was approved only for summer?” | A more specific brief and a test for the first draft. |
| **Detect** | “Review this”, “flag problems”, or any ambiguous request | Specific locations, task impact and proposed changes. Files stay untouched. |
| **Fix** | Explicit requests to edit or repair the work | Targeted changes where the agent has access, a repeat check and a clear distinction between completed edits and suggestions. |

Start with the complete artifact, the brief and the intended viewing size. Name the details that must survive any edit. It is fine for a review to find nothing worth changing.

[Summer shift example](examples/README.en.md#case-54)

<details>
<summary><strong>Four more prompts for your own projects</strong></summary>

**Landing page**

> Use Sloposkop in Detect mode. Review this page at phone width. Where do generic claims push the booking task out of view? Tell me what you would keep. Leave the files untouched.

**Slide deck**

> Read only the headings first. Then compare every conclusion with the source table and the charts. Give me slide numbers where the claim exceeds the evidence. Keep intentional repetitions.

**Product line**

> Use Sloposkop to fix a copy of the packaging series. Correct only discrepancies against the product sheet. Check SKU, origin, flavor and weight. Preserve the approved colors and verify the export.

**Overly polished illustration**

> Hide the caption. What happened here, and which details belong to this particular story? Suggest a minimal change if the treatment erased something important. Do not add artificial imperfections.

</details>

## Can you spot the mistake?

South moved to first place after sorting. It had 120 orders. Find South using just the legend.

<p align="center"><img src="examples/en/52-before.png" width="640" alt="The legend shows North in teal and South in coral. The bar for 120 is teal."></p>

<details>
<summary><strong>Reveal the annotated review</strong></summary>

Color followed rank. South has 120 orders by its label and 90 by its color. Both bars belong to one finding.

![Sloposkop highlights the two swapped bars and gives one instruction.](examples/en/52-note.png)

**Retest.** Start at South in the legend. Follow the coral color to a bar and read the value at the end. You should get 120.

![The corrected coral bar represents South and has the value 120.](examples/en/52.png)

</details>

### One review, two formats

[**PNG for sharing**](examples/en/52-note.png) puts a short instruction beside the marked design. [**Interactive HTML**](examples/en/52.html) lets you hide markers, read the reasoning and check the result. Download the HTML and open it locally. The image is included.

> Check this chart against the source table. Start with a category that changed rank. Mark the mistake. Give me a short PNG for chat and a detailed HTML review for the designer. Leave the original alone.

## Three more edits

### Two vases, two valid SKUs

The blue 20 cm vase is BR–20. Both codes are spelled correctly. Each appears below the wrong product.

![The labels swap places. BR–20 now belongs to the blue vase and BR–30 to the rust one.](examples/en/55.png)

[Check the label against the product](examples/README.en.md#case-55)

### Can a daisy show you the way to the stage?

<picture>
  <source media="(max-width: 640px)" srcset="assets/brand/hall-en-mobile.png">
  <img src="assets/brand/hall-en.png" alt="The first slide shows a flower next to the heading “Getting to the stage”. On the second, six circles mark the tables and an arrow leads from the entrance to the stage." width="1280">
</picture>

The flower has six petals. The hall has six tables. We arranged the same coral circles in two rows, marked the entrance and the stage, and drew an arrow down the aisle.

[See the floor plan in the gallery](https://beaverbeard.github.io/sloposkop/en.html#n48)

### A record sleeve gets its sticker back

Each volume in the series has a different palette and pattern angle. The red numbered sticker ties them together. It went missing on the second release.

![The second sleeve gets sticker 02 while keeping its lavender background and distinct pattern.](examples/en/60.png)

[See the cover review](examples/README.en.md#case-60) · [All 10 annotated pairs](examples/README.en.md) · [First 50 examples](https://beaverbeard.github.io/sloposkop/en.html)

These are fictional teaching examples. The first 50 use Russian artwork with English explanations. The new 10 have English artwork and notes. Interface mockups show screen states. Test clicks, navigation and keyboard behavior in the running product.

## Research

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/numbers-en-dark.svg">
  <img src="assets/brand/numbers-en-light.svg" alt="2,266 sources, 1,977 second-review records, 40 checks, 60 example pairs." width="1280">
</picture>

Our first review covered research and practitioner observations across **17 topics**, from anatomy, light and object function to multilingual lettering, interaction and slide narratives. Each topic includes 100–136 works. We read relevant sections of full texts and recorded methods, examples and limitations.

| What we collected | What the numbers mean |
|---|---|
| **1,924 entries** | 939 directly addressed a review question. Another 985 supplied context, explanations or counterexamples. |
| **1,566 distinct works** | 209 works appeared in multiple reviews, accounting for 358 repeat entries. Different publications can still share datasets. |
| **576 cards** | 326 empirical observations, 36 practitioner observations, 171 analytical syntheses and 43 hypotheses to test. |
| **700 new sources** | We screened 1,003 candidates for the second review and excluded 303. We fully rechecked 150 of the accepted sources, counting each only once. |
| **1,977 records** | The second review produced 1,954 observations and 23 follow-ups. We grouped this material by 66 mechanisms and hypotheses, with evidence and limitations. |
| **40 checks across 8 modules** | Overlapping observations are grouped by how to inspect the design. Each check has a failure case, a legitimate exception and a repair to verify. |
| **60 before-and-after pairs** | 120 purpose-built layouts. The 10 new pairs include English artwork, annotations and interactive reviews. |

[Second review records](.claude/skills/sloposkop/references/observations.jsonl) · [66 mechanisms and hypotheses](.claude/skills/sloposkop/references/mechanisms.jsonl).

[First review register](research/sources.csv) · [Topic table and data guide](research/README.md#english-data-guide) · [Russian source cards](.claude/skills/sloposkop/references/cards.jsonl) · [Reproduce the counts](tools/corpus.py)

### What people notice

In [Kamali et al., section 5.6](https://doi.org/10.1145/3706598.3713962), participants left 34,675 optional comments explaining why they suspected AI generation. Anatomy came up in 61% of comments, style in 30%, and object function in 21%. Comments could mention more than one category. In the researchers’ own annotations, functional problems were the most common.

Even when the hands look fine, it pays to follow the chain.

![Before, the bicycle chain falls short of the rear wheel. After, it connects the two sprockets.](docs/examples/17-bike.png)

## Can it tell who made an image?

Visual cues alone cannot establish authorship. Smooth skin can come from retouching. Repeated cards may help compare equivalent plans. Sloposkop looks for a consequence you can demonstrate. A screenshot can show a button. Confirming what it opens or whether a failed attempt preserves user input requires a working interface.

## From draft to presentation

**[Megatext](https://github.com/beaverbeard/megatext)** helps draft a talk in Russian, sharpen slide headlines and check facts. Include a couple of writing samples so it can match your voice.

**[PointNote](https://github.com/beaverbeard/pointnote)** turns the story into slides. It includes Sloposkop starting with PointNote 0.4.0. The embedded version varies by release.

> Build a meeting deck with PointNote. Use its built-in Sloposkop review to find proposals that look like facts, headlines that contradict charts and details lost during PDF export. Show the findings and leave the slides untouched.

## Installation

Ask an agent with local skill installation support to do the following.

```text
Install Sloposkop from this copy of the repository.
The skill directory is .claude/skills/sloposkop
Keep SKILL.md, agents, references and scripts together.
Open the English guide and verify that checks D1 and S3 are available.
Leave my project files untouched.
```

For this version, copy the complete [sloposkop folder](.claude/skills/sloposkop). For a packaged build, check the version in [Releases](https://github.com/beaverbeard/sloposkop/releases). If your application supports skill ZIP imports, use the ZIP directly. Otherwise extract the folder into the agent's skill directory. Put the folder in `~/.codex/skills/` for Codex or `~/.claude/skills/` for Claude Code.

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

- [find.py](.claude/skills/sloposkop/scripts/find.py) searches both reviews for examples, counterexamples and limitations.
- [mark.py](.claude/skills/sloposkop/references/markup.md) turns the same notes into a shareable PNG or an interactive HTML review.
- [lookup.py](.claude/skills/sloposkop/scripts/lookup.py) retrieves evidence cards by check code or card ID.
- [compare.py](.claude/skills/sloposkop/scripts/compare.py) compares selected text and structure in two SVG, PPTX or PDF files. PDF support requires PyMuPDF.
- [probe.js](.claude/skills/sloposkop/scripts/probe.js) inspects a browser frame for clipping, covered targets and some labeling and contrast issues.

These scripts run locally without calling AI services. The agent itself runs in the application you chose.

Our [96 browser fixtures](tests/README.md) cover eight tasks in six variants, each with a faulty and a control state. Repairs for the 48 faulty cases were scripted. The tests check engineering behavior. They cannot measure audience response or how often an agent independently picks the right fix.

[MIT license](LICENSE) · [Credits and third-party material](THIRD_PARTY_NOTICES.md) · [Report an issue](https://github.com/beaverbeard/sloposkop/issues)

If a suggested change damaged a good design decision, a small example with the original goal and the detail worth protecting is particularly useful. Remove confidential material before posting.

## The riidaktor newsletter

In riidaktor, our Russian-language newsletter, we explore how to write and edit with AI. Learn to give agents clearer briefs, retain your own voice, and check facts.

[Subscribe to the newsletter →](https://redaktozavr.ru/rAIdactor?utm_source=skills)
