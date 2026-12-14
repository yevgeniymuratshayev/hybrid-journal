# Hybrid Journal

A journal kept on paper and on screen at the same time, and a Claude skill that does the clerical work between the two.

You write by hand in a notebook, or you type into an [Obsidian](https://obsidian.md) vault, whichever the moment asks for. Photos of the handwritten pages go into an `Inbox` folder. Claude reads them, types them up, files the day, and copies every marked paragraph into the right place: insights with insights, notes about each child into that child's diary, poems into the poetry folder. Along the way it tells you when a thought has come to you before.

Everything is plain Markdown and JPG in a folder. No plugins, no database, no service that can shut down.

This repository is a working example vault, the templates, and the skill.

## How it works

```mermaid
flowchart LR
    P[Handwritten page] -->|photo| I[Inbox]
    I -->|Claude transcribes| D
    T[Typed note] --> D[Day file<br>Stream or Logship]
    D -->|I| IN[Insights]
    D -->|W| W[Work]
    D -->|Z, V, A| K[Kids' diaries]
    D -->|§| PO[Poetry]
    IN --> R[Weekly review]
    R --> B[A book, some day]
```

1. **Write.** On paper, put a boxed letter in the margin next to any paragraph that belongs to a stream: `I` for an insight, `W` for work, a child's initial, `§` for a poem. In a typed note, the same thing is a tag at the end of the paragraph: `#insight`, `#work`. Unmarked text is simply the day.
2. **Photograph** the pages you want kept and drop the photos into `Inbox/`. Pages you do not photograph are treated as crossed out.
3. **Ask Claude to digitize the inbox.** It transcribes each page as written (crossed-out words included), cuts drawings out into separate images, and writes the day's text into one file.
4. **Claude sorts.** Each marked paragraph is copied into its stream folder with a link back to its day. The full text lives in one place; the stream folders are extracts.
5. **Claude notices echoes.** If today's thought appeared three weeks ago, a small line under the paragraph says so and links to it, and says whether you came back to the same conclusion (a circle) or a new one (a spiral).
6. **The photo is deleted.** The paper page is the original and the text is its working copy. Poems keep their photo, and so do pages whose look carries the meaning.
7. **On Sunday, a weekly review** of the insights: the lines of thought, what moved since last week, what could go into a book.

## Streams and marks

One mark means one stream, on paper and on screen.

| Stream | Mark on paper | Tag | Goes to |
|---|---|---|---|
| Day log | none (default) | — | `2026 Logship/` |
| Insights | I | `#insight` | `Insights/` |
| Work | W | `#work` | `Work/` |
| Zlata | Z | `#zlata` | `Zlata/` |
| Victoria | V | `#victoria` | `Victoria/` |
| Alisa | A | `#alisa` | `Alisa/` |
| Poetry | § | `#poem` | `Poetry/` |
| Matrix | M | `#matrix` | `Matrix/` |
| Logship pick | digital only | `#logship` | from `Stream/` into `2026 Logship/` |

The table lives in [`Templates/Cheatsheet.md`](Templates/Cheatsheet.md). Change it to your own streams; the skill reads it before doing anything. Marking in place matters: a separate notebook for insights does not work, because nobody stops mid-sentence to fetch another notebook and another pen.

## Principles

- **A hybrid without bans.** Text is digital by default and the pen is for drawing. If the hand picks up the pen at five in the morning anyway, that page is digitized like any other. The system is for something, not against something.
- **Digital is derived from the day, not a second copy.** One day file holds everything. Stream folders hold extracts that point back.
- **The words stay yours.** Claude transcribes; it does not write the journal. Whatever it adds is small, labelled and dated: a source line, an echo, a collapsed context note that says "added by Claude, not from the journal".
- **Native formatting only.** Footnotes for definitions, collapsed callouts for stories and digressions, `<small>` for passing remarks. No imitation of paper margins on screen.
- **Portable by construction.** Markdown and original-quality JPG. Sync with whatever you trust and back the folder up. If you change platform, you take the folder with you.
- **Editing depends on the stream.** Day log and insights: a light touch. Children's diaries: verbatim. Poems: strictly verbatim, with line breaks, variants and crossings-out, and the source photo attached. An insight on its way into a book gets a separate "Book edit" section under the untouched original.

## What is in this repository

The repository root is itself an Obsidian vault.

```
Inbox/                  drop page photos here
Stream/                 the full flow of each day (daily note)
2026 Logship/           the day log, one file per day
Insights/               paragraphs marked as insights
Insights/Reviews/       weekly insight reviews
Work/                   work notes
Zlata/ Victoria/ Alisa/ a diary per daughter
Kids/                   combined yearly kids' diary, split into the three above
Poetry/                 one file per poem, with its source photo
Matrix/                 an example of a custom stream
Reviews/                closing summaries of topics that kept coming back
5 Year/                 a five-year journal: one file per calendar day
Files/                  images, by date
Templates/              daily note template, habit properties, cheatsheet
Glossary.md             spellings that handwriting recognition gets wrong
skills/hybrid-journal/  the Claude skill
```

### Day files: flat or by month

The example vault keeps every day of the year in one folder. If 365 files in a folder is too many, set `Day files: by month` in [`Templates/Cheatsheet.md`](Templates/Cheatsheet.md) and the skill puts Stream and Logship days into month folders, creating each month's folder when it writes the month's first day. Stream folders such as `Insights/` stay flat either way.

`flat` (default):

```
Journal/
├── 2026 Logship/
│   ├── 2026-11-30.md
│   ├── 2026-12-01.md
│   └── 2026-12-14.md
├── Stream/
│   ├── 2026-11-30.md
│   ├── 2026-12-01.md
│   └── 2026-12-14.md
└── Insights/
    └── 2026-12-01.md
```

`by month`:

```
Journal/
├── 2026 Logship/
│   ├── 11 November/
│   │   └── 2026-11-30.md
│   └── 12 December/
│       ├── 2026-12-01.md
│       └── 2026-12-14.md
├── Stream/
│   └── 2026/
│       ├── 11 November/
│       │   └── 2026-11-30.md
│       └── 12 December/
│           ├── 2026-12-01.md
│           └── 2026-12-14.md
└── Insights/
    └── 2026-12-01.md
```

Links then carry the month folder too: `[[Stream/2026/12 December/2026-12-04|4 Dec]]`. Details are in [`references/formats.md`](skills/hybrid-journal/references/formats.md#day-file-layout).

Good files to open first:

- [`Stream/2026-12-04.md`](Stream/2026-12-04.md) — a full day: handwritten and typed sections, tags, an echo, a footnote, a collapsed block, a cut-out drawing, a page kept as an image.
- [`Insights/2026-11-29.md`](Insights/2026-11-29.md) — an insight with its book edit.
- [`Insights/Reviews/2026-W49.md`](Insights/Reviews/2026-W49.md) — a weekly review.
- [`Templates/Cheatsheet.md`](Templates/Cheatsheet.md) — all conventions on one page.

### About the examples

The entries are Lorem ipsum. The page "photos" are generated pictures, not real handwriting. Two collapsed blocks are real, translated from the author's journal, to show what such blocks are for: **Subject-Object Programming** in `Stream/2026-12-04.md` and **The Quarry Effect** in `Stream/2026-11-29.md`. The daughters' names are real; nothing written under them is.

## Getting started

1. Download or clone this repository into the folder where you keep Obsidian vaults and open it as a vault. Daily notes and templates are already pointed at `Stream/` and `Templates/`.
2. Edit the streams table in `Templates/Cheatsheet.md` and rename the stream folders to match. Delete the example entries. Put your own names and brands into `Glossary.md`.
3. Give Claude the skill (see below) and access to the vault folder.
4. Photograph a page, drop it into `Inbox/`, and say: *digitize the inbox*.

Other things to ask for:

- *File today's Stream* — sorts the tagged paragraphs of a typed day.
- *Has this thought come up before?*
- *Write the weekly insight review.*
- *Make a book edit of the insight from 29 November.*
- *Add today's line to the five-year journal: …*
- *How many days did I walk in November?* — habits are checkbox properties in the daily note; Claude counts them on request.

## The skill

[`skills/hybrid-journal/`](skills/hybrid-journal/) contains:

- `SKILL.md` — the principles, the tasks, the things Claude must never do.
- `references/digitization.md` — the inbox pipeline, step by step.
- `references/formats.md` — every file format and every kind of line Claude may add.
- `references/reviews.md` — the weekly review and the book edit.
- `scripts/crop_regions.py` — cuts drawings out of a page photo (Python, needs Pillow).

To use it with **Claude Code**, copy the folder to `.claude/skills/hybrid-journal/` inside your vault, or to `~/.claude/skills/hybrid-journal/` for all projects.

To use it in the **Claude apps**, zip the `hybrid-journal` folder and add it as a custom skill, then connect the vault folder to the conversation.

Reading handwriting needs a model that can see images, and the quality depends on the handwriting. Uncertain words come back marked `[?]` and are listed after each run so you can fix them from the paper. Corrections go into `Glossary.md`, so the same word is not misread twice.

## The paper side

None of this is required, but this is how the notebooks are divided in the journal this system grew from:

- **A weekly planner** looks forward. It stays on paper and is never digitized.
- **A daily planner page** is the day log and becomes the Logship entry.
- **A notebook for free writing**, mostly in the morning, becomes the Stream.
- **A sketchbook.** Sketches are photographed and attached to their day.
- **The phone**, for notes on the go, typed straight into the Stream with the same tags.

## Credits

This system was worked out over several months of daily writing and was written down together with Claude, which is also the clerk it describes.

## License

MIT. See [LICENSE](LICENSE).
