# Cheatsheet

The rules of this vault on one page. People read it to remember the formatting; Claude reads it before touching anything.

## Streams and marks

One mark means one stream, on paper and on screen. On paper it is a boxed letter in the margin next to the paragraph. In a digital note it is a `#tag` at the end of the paragraph.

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
| Logship pick | digital only | `#logship` | copied from `Stream/` into `2026 Logship/` for the same day |

To add a stream: pick a free letter, add a row here, create the folder.

## Settings

- Processed page photos: **delete** (the paper page is the original). Exceptions: poems, and pages whose look carries the meaning.
- Main ink: **black**. Any other colour is recorded in `ink:`.
- Day files: **flat** (`flat` or `by month`). Flat keeps every day in one folder, `Stream/2026-12-14.md`; by month puts them in month folders, `Stream/2026/12 December/2026-12-14.md` and `2026 Logship/12 December/2026-12-14.md`.
- Week starts on **Monday**. Weekly insight review is written on **Sunday**.

## Native formatting only

Footnotes, collapsed blocks and small text are standard Obsidian Markdown. No plugins, no imitation of paper margins. The notes must read everywhere.

### Footnote — a definition or a short remark

I have turned into a digital grandpa[^grandpa].

[^grandpa]: Digital grandpa — a man who grumbles about paper and still writes with a fountain pen.

```
I have turned into a digital grandpa[^grandpa].

[^grandpa]: Digital grandpa — a man who grumbles about paper and still writes with a fountain pen.
```

### Collapsed block — a story or a digression

> [!note]- About the pen and the car
> The whole story, as many paragraphs as it needs.
>
> The second paragraph is still inside the block.

```
> [!note]- About the pen and the car
> The whole story, as many paragraphs as it needs.
>
> The second paragraph is still inside the block.
```

The minus after `[!note]` means collapsed by default. A plus (`[!note]+`) means open, but collapsible.

### Small text — a caption or a passing remark

<small>(in passing: the mosquito is back)</small>

```
<small>(in passing: the mosquito is back)</small>
```

## Lines that Claude adds

These are never journal text, and they always say so.

| What | How it looks |
|---|---|
| Where a section came from | `<small>Handwritten, Rhodia, pp. 14–20 (morning)</small>` |
| An echo of an earlier entry | `<small>↺ Seen before: [[Stream/2026-11-29\|29 Nov]] — "…". Spiral: …</small>` |
| Background to an entry | `> [!info]- Context — added by Claude on 4 Dec 2026, not from the journal` |
| A page kept as an image | `> [!note]- Page 21 as drawn` with the photo embedded inside |

## Editing tags

`#edited` — the entry has an accepted final version for the book. Entries without it are still to be revisited.

`#review` — a summary of a topic or of a week, not journal text.
