# File formats

Every note is Markdown with YAML frontmatter. `date` is the day the entry is about, not the day it was typed. `categories` names the folder. `tags` lists the stream tags that occur in the body, without `#`.

Link text for a day is its full heading (`Friday, 4 December 2026`); inside small lines use the short form (`4 Dec`).

## Default layout

```
Inbox/                  photos of handwritten pages, waiting
Stream/                 YYYY-MM-DD.md — the full flow of the day, typed or transcribed (flat layout, see below)
2026 Logship/           YYYY-MM-DD.md — the day log; a new folder each year (flat layout, see below)
Insights/               YYYY-MM-DD.md — extracts tagged #insight
Insights/Reviews/       YYYY-Www.md — weekly insight reviews
Work/                   YYYY-MM-DD.md — extracts tagged #work
Zlata/ Victoria/ Alisa/ YYYY-MM-DD.md — one diary per child
Kids/                   YYYY.md — combined kids' diary, split later
Poetry/                 one file per poem, named by its first line
Matrix/                 YYYY-MM-DD.md — an example of a custom stream
Reviews/                topic wrap-ups
5 Year/                 YYYY-MM-DD.md — one file per calendar day, five year sections
Files/YYYY-MM-DD/       images: cut-out drawings, kept page photos
Templates/              Stream.md, Habits.md, Cheatsheet.md
Glossary.md             spellings for handwriting recognition
```

## Day-file layout

The Cheatsheet setting `Day files:` decides where day files live. Both layouts hold the same files; only the folders differ. If the Cheatsheet does not say, use `flat`.

`flat` (default) — every day of the year in one folder:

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

`by month` — days grouped into month folders, so a year is 12 folders instead of 365 files:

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

To switch it on, set this line in the Cheatsheet settings:

```
- Day files: by month
```

Notes:

- Month folders are named `01 January` … `12 December`, so they sort in calendar order.
- `Stream/` gets a year level (`Stream/2026/`) because, unlike `2026 Logship/`, its name carries no year.
- Stream folders (`Insights/`, `Work/`, the children's diaries…), `5 Year/` and `Files/` stay flat in both layouts: stream folders hold only the days that have an extract.
- Links carry the full path as the file lies: `[[Stream/2026/12 December/2026-12-04|4 Dec]]`.
- In Obsidian, the Daily notes core plugin can create the month folders itself: set its date format to `YYYY/MM MMMM/YYYY-MM-DD` (month names follow the app's language).

The examples below use the flat layout.

## Stream day — `Stream/YYYY-MM-DD.md`

```markdown
---
date: 2026-12-04
categories:
  - Stream
tags:
  - zlata
  - insight
notebook: handwritten, Rhodia, pp. 14–20 (morning); digital (morning)
ink: pp. 14–20 — green, fountain pen, cursive
English: false
Sport: false
---

## Friday, 4 December 2026
<br>

<small>Handwritten, Rhodia, pp. 14–20 (morning)</small>

A paragraph of the day's writing. #zlata

Another paragraph, unmarked: it stays here only.

<small>Digital, morning</small>

A typed paragraph. #insight

## Day

<small>Handwritten, Rhodia, pp. 21–22 — black, fountain pen</small>

…
```

The habit properties come from `Templates/Stream.md`; leave their values to the user.

## Logship day — `2026 Logship/YYYY-MM-DD.md`

```markdown
---
date: 2026-12-04
categories:
- 2026 Logship
tags:
- victoria
notebook: daily planner, 4 Dec
ink: black, block letters (planner)
---

## Friday, 4 December 2026
<br>

<small>Daily planner, 4 Dec — black, block letters</small>

Short factual entries of the day. #victoria

<small>From the Stream (#logship)</small>

A paragraph the author tagged #logship in the Stream.

<small>Weather: +4…+10 °C, sunny, wind 0–5 km/h</small>

— [[Stream/2026-12-04|Stream for 4 Dec]]
```

The weather line is added only if the user gives the weather or asks you to look it up.

## Stream extract — `<Stream folder>/YYYY-MM-DD.md`

```markdown
---
date: 2026-12-04
categories:
- Zlata
tags:
- zlata
---

The paragraph, copied without its trailing tag.

A second paragraph from the same source.

— [[Stream/2026-12-04|Friday, 4 December 2026]]
```

An insight ends with an italic source line instead of the dash line:

```markdown
*Stream, handwritten, Rhodia, pp. 14–20 — [[Stream/2026-12-04|Friday, 4 December 2026]]*
```

## Poem — `Poetry/<First line>.md`

```markdown
---
categories:
- Poetry
tags:
- poem
digitized: 2026-11-29
ink: dark purple
source: [poem-p07.jpg]
---

***
First line of the poem,
Second line with a ~~struck~~ kept word,

*Variant of line 2:* the other wording, if the page has one

---
*Source:*

![[Files/2026-11-29/poem-p07.jpg]]
```

Use the poem's own title instead of `***` if it has one. A poem by someone else is filed the same way with the author in the file name: `Title (author Name).md`.

## Five-year file — `5 Year/YYYY-MM-DD.md`

```markdown
---
date: 2026-12-04
categories:
- 5 Year
---

## 04.12

### 2026

The line for this day.

### 2027

<br>
```

## Lines that are yours

Everything you add to a journal file takes one of these forms. Nothing else.

**Source line** — opens each section:

```markdown
<small>Handwritten, Rhodia, pp. 14–20 (morning)</small>
<small>Digital, morning — from a conversation with Claude about evolution</small>
```

**Echo** — under the paragraph it refers to. Pick the opener that fits:

```markdown
<small>↺ Seen before: [[Stream/2026-11-29|29 Nov]] — "a short quote". Circle: the same conclusion.</small>
<small>↺ Seen before: [[Stream/2026-11-29|29 Nov]] — "a short quote". Spiral: then the cause, today the cost.</small>
<small>↺ Nearby: [[Stream/2026-11-22|22 Nov]] — a related thought, in a few words.</small>
<small>↺ Continues [[Insights/2026-11-15|15 Nov]] ("its title"). New: what today adds.</small>
<small>↺ [[Stream/2026-12-03|3 Dec]] — "hope it works out tomorrow". It did.</small>
```

Quote a few of the author's own words from the earlier entry so the link can be judged without opening it.

**Context** — background the reader will need later, collapsed, dated and signed:

```markdown
> [!info]- Context — added by Claude on 4 Dec 2026, not from the journal
> Two or three sentences. Where the thought came from, what it refers to.
```

Add context only when asked, or when the entry cannot be understood without the conversation it came from.

**A kept page:**

```markdown
> [!note]- Page 21 as drawn
> ![[Files/2026-12-04/page-21.jpg]]
```

## Author's own inserts

The author uses the same native tools. Keep them as they are.

- Footnote for a definition: `word[^key]` with `[^key]: …` at the end of the note.
- Collapsed callout for a story or a named idea: `> [!note]- Title`.
- `<small>(…)</small>` for a passing remark.
