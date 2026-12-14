# Digitizing the Inbox

Photos of handwritten pages are in `Inbox/`. Work through them in the order below. Finish one day completely before starting the next.

## 1. Take stock

List the image files in `Inbox/`. Ignore everything else. Look at every photo before writing anything, and work out:

- **The date** of each page. It is written on the page; a page without a date continues the previous one. If a batch has no date at all, ask.
- **The notebook and page numbers**, if the pages are numbered. Gaps in numbering are deliberate: the author does not photograph pages that are not worth keeping. If a photographed page opens with the tail of a paragraph that started on a page you were not given, leave that tail out.
- **The order.** Sort by page number, then by the time of day the text mentions.
- **Which kind of page it is.** A daily planner page is the day log and goes to the Logship file. Notebook pages of free writing go to the Stream file. A poem goes to `Poetry/`.

## 2. Transcribe

Read `Glossary.md` first and use its spellings.

- Keep the author's words, word order and punctuation. Fix only an obvious slip of the pen.
- Crossed-out text stays, as `~~struck~~`. A page crossed out as a whole is skipped.
- Paragraph breaks follow the page. Do not merge or split paragraphs.
- An illegible word becomes `[illegible]`; an uncertain one, your best reading plus `[?]`. Collect these for the report in step 9.
- A boxed letter in the margin is a stream mark. Look it up in the Cheatsheet table and put the stream's `#tag` at the end of the paragraph it stands beside. One mark covers one paragraph. Older pages may use ★ for an insight.
- Emphasis on the page (underlined, block capitals in running text) becomes **bold**.
- A word the author explains in the margin becomes a footnote. A longer aside becomes a collapsed callout.
- When the user corrects a misread word, add it to `Glossary.md`.

## 3. Note the ink and the hand

Record in the day file's frontmatter:

- `notebook:` — where the text came from: notebook name, page range, time of day.
- `ink:` — the ink colour and the hand (cursive, block letters), but only where it differs from the main ink named in the Cheatsheet settings. Paler patches caused by the paper are not another colour.

Switching between cursive and print carries no meaning. Record it; do not interpret it.

## 4. Cut out the drawings

For each drawing on a page, decide its frame as fractions of the image: left, top, right, bottom, each between 0 and 1. Then run:

```
python3 scripts/crop_regions.py Inbox/IMG_0001.jpg \
    --box 0.28,0.42,0.70,0.60 \
    --out-dir Files/2026-12-04 --prefix 2026-12-04-p21
```

Repeat `--box` for several drawings on one page. The script writes `2026-12-04-p21-1.jpg`, `-2.jpg` and so on.

Then look at every cut-out. Check two things: no scraps of neighbouring handwriting inside the frame, and no part of the drawing cut off. If either is wrong, adjust the frame and run the script again for that drawing (`--start N` rewrites file number N). Do not embed a cut-out you have not looked at.

Embed each cut-out in the text where the drawing sits on the page: `![[Files/2026-12-04/2026-12-04-p21-1.jpg]]`.

A sketch on its own sheet (a sketchbook page, not a journal page) is not cut: move the photo to `Files/YYYY-MM-DD/` and embed it in that day's note.

## 5. Write the day file

Formats are in [formats.md](formats.md).

- Planner page → the Logship day file (`2026 Logship/YYYY-MM-DD.md`, or `2026 Logship/MM Month/YYYY-MM-DD.md` when the Cheatsheet sets `Day files: by month`).
- Free writing → the Stream day file, in the same layout (`Stream/YYYY/MM Month/YYYY-MM-DD.md` by month).
- Writing the first day of a month in the by-month layout: create the month folder first (`01 January` … `12 December`).
- If the file exists, append a new section; do not overwrite and do not reorder what is there. Merge new tags into the frontmatter and extend `notebook:` and `ink:`.
- Start each section with a small source line: `<small>Handwritten, Rhodia, pp. 14–20 (morning)</small>`.
- Later parts of the same day get their own heading (`## Day`, `## Evening`) when the page marks the break.
- The Logship file ends with a link to the same day's Stream file, when there is one.

## 6. Route the marked paragraphs

For every tagged paragraph, copy it (without the trailing tag) into `<Stream folder>/YYYY-MM-DD.md`:

- One file per stream per day. Several paragraphs from the same source go one after another, followed by one link back to the day they came from.
- If the file exists, append.
- Insights also get an italic source line saying where on paper they were written.
- A poem is different: one file per poem in `Poetry/`, named by its first line, with the source photo embedded. See formats.

A paragraph with two marks goes to both folders.

## 7. Add echoes

Search the vault by meaning for earlier appearances of today's thoughts and add the small `↺` lines described in formats. Put the same echo under the paragraph in the day file and in the stream file.

## 8. Deal with the source photos

The setting in the Cheatsheet decides. The default is that the paper page is the original and the transcription replaces the photo.

1. Re-read every file you wrote and confirm the text is there.
2. Then, for each photo:
   - **A poem** — always keep. Move to `Files/YYYY-MM-DD/` and embed under the poem.
   - **A page whose look carries the meaning** (a framed motto, changes of lettering, drawings woven into the text) — keep. Move to `Files/YYYY-MM-DD/` and embed in a collapsed callout under the entry: `> [!note]- Page 21 as drawn`.
   - **Everything else** — delete, if the Cheatsheet setting says delete. If you are not permitted to delete in this environment, move the photos to `Inbox/_processed/` and tell the user they can be removed.

On the first run in a vault where the setting is not written down, ask once and record the answer in the Cheatsheet.

Photos are kept in their original quality. Never recompress a kept photo.

## 9. Report

Tell the user, briefly:

- which days were filed and into which files;
- how many paragraphs went to each stream;
- every `[illegible]` and `[?]`, with the page, so they can be fixed from the paper;
- which photos were kept and why;
- the echoes you added, one line each.
