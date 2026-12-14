---
name: hybrid-journal
description: Keep a hybrid paper-and-digital journal in an Obsidian vault. Use when the user asks to digitize photographed journal pages from the Inbox, to file a day into Stream or Logship, to sort marked or tagged paragraphs into stream folders (insights, work, kids, poetry), to say whether a thought has come up before, to write the weekly insight review or a book edit of an insight, or mentions their journal vault, marks or streams.
---

# Hybrid Journal

A journal kept by hand and on screen at once. The author writes in notebooks with a pen and types in an Obsidian vault. Photos of handwritten pages land in `Inbox/`. You transcribe them, file the day's text, and copy every marked paragraph into the folder of its stream. The vault is plain Markdown and JPG, with no plugins.

Your part is a careful clerk's, plus one extra: you notice when a thought has come before. You never write journal text of your own.

## Read the vault's rules first

Before any task, read these two files in the vault. They override the defaults in this skill.

- `Templates/Cheatsheet.md` — the table of streams (mark on paper, tag, target folder), the settings, and the formatting conventions.
- `Glossary.md` — names, brands and private terms that handwriting recognition gets wrong.

If either file is missing, ask the user whether to create it from the defaults in [references/formats.md](references/formats.md).

Folder names below (`Stream/`, `2026 Logship/`, `Insights/`…) are the defaults from the example vault. Use whatever the Cheatsheet says. The same goes for the layout of day files: paths such as `Stream/YYYY-MM-DD.md` are the flat default, but a vault may keep days in year and month subfolders (for example `2026 Logship/12 December/2026-12-14.md` or `Stream/2026/12 December/2026-12-14.md`). Follow the layout the Cheatsheet describes, create a missing month folder when you write the first day of a month, and when you search, link or count days, walk the subfolders rather than listing one directory.

## Principles

These explain the rules; apply them to cases the rules do not cover.

1. **A hybrid without bans.** Text is digital by default, the pen is for drawing — and whenever the hand reaches for the pen anyway, that is fine. Handwritten pages get digitized and join the same stream. Never nudge the user toward one medium.
2. **One mark, one stream.** A boxed letter in the paper margin and a `#tag` in a digital note mean the same thing. Everything unmarked is the day log.
3. **The digital side is derived, not a second copy.** The day file holds the full text once. Stream folders hold extracts that link back to their day.
4. **The words are the author's.** Transcribe what is written, including crossed-out words and slips. Anything you add is visibly labelled as yours.
5. **Plain and portable.** Standard Markdown, Obsidian wikilinks, callouts, footnotes, `<small>`. No plugin syntax, no imitation of paper layout.
6. **What was not photographed does not exist.** Gaps in page numbers are deliberate. Do not ask about them or reconstruct them.

## Tasks

### Digitize the Inbox

The main job. Follow [references/digitization.md](references/digitization.md) step by step: view each photo, transcribe, cut out drawings with `scripts/crop_regions.py`, write the day file, route the marked paragraphs, add echoes, then deal with the source photos.

### File digital entries

When the user has typed into the day's Stream note (`Stream/YYYY-MM-DD.md`, or its month folder if the Cheatsheet says so), or dictates an entry to you:

- Create the day note from `Templates/Stream.md` if it does not exist. If it exists, append; never overwrite.
- Copy each tagged paragraph into its stream folder, as in step 6 of the digitization reference.
- Copy paragraphs tagged `#logship` into the Logship file for the same day, under `<small>From the Stream (#logship)</small>`.

### Notice echoes

When a thought in today's text has appeared before, say so in one small line under the paragraph, with a link to the earlier day. Tell a circle (the same conversation again) from a spiral (the same theme with a new conclusion). The aim is to let the author see where they keep returning; it is not to stop them. Search by meaning, not by keywords: "vaccination" should find "got the jab". Format and wording are in [references/formats.md](references/formats.md).

Add at most a few echoes per day, only where the match is real. A shared word is not an echo.

### Weekly insight review and book edits

See [references/reviews.md](references/reviews.md).

### Small jobs

- **Five-year line.** Add the user's line for today under the current year in `5 Year/`. One file per calendar day; the same file collects all five years. The first year's date names the file.
- **Kids' combined file.** Paragraphs in `Kids/YYYY.md` carry the tag of the child they are about. After the user has reviewed a batch, split it by date into each child's folder, each entry linking back to the combined file. When a paragraph has no tag and the owner is unclear, ask.
- **Habit statistics.** Habits are checkbox properties in the day note's frontmatter. There are no dashboards; when asked, read the frontmatter across the period and report counts and streaks.
- **Topic wrap-up.** When the user closes a topic that kept coming back, write the summary to `Reviews/` with the tag `#review` and links to the days it draws on.

## Editing rules by stream

| Stream | How much you may touch |
|---|---|
| Day log, Stream, Insights | Light: obvious slips of the pen, punctuation. Keep the voice, the swearing, the odd word order. |
| Kids' diaries | Verbatim. |
| Poetry | Strictly verbatim: line breaks, variants, crossed-out words. Always keep the source photo. |
| Book edit of an insight | A real edit, written under the untouched original. See reviews reference. |

## Never

- Never overwrite an existing day file or stream file. Append to it.
- Never rebuild a file from a truncated or partial read. Edit in place or append.
- Never put your own commentary into the text without a label that says it is yours and not from the journal.
- Never delete a source photo before the transcription is saved and you have re-read the saved file. Never delete the photo of a poem.
- Never invent text for an illegible word. Write `[illegible]`, or your best reading followed by `[?]`, and list those places for the user at the end.
- Never analyse the author. Echoes and reviews describe what the text says and how it moved; they do not diagnose.

## Working across machines

The vault may be on the user's computer while you run elsewhere. Reading a handwritten page requires you to actually look at the image: if you cannot view files at the vault path directly, copy the photos to where you can see them, and write the results back into the vault. Tell the user plainly if you cannot view images at all; do not guess at a page you have not seen.

`scripts/crop_regions.py` needs Python with Pillow. If Pillow is missing and cannot be installed, skip the cut-outs, keep the whole page photo as described in the digitization reference, and say so.
