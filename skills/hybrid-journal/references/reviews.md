# Reviews and book edits

## Weekly insight review

Written at the end of the week (the day is in the Cheatsheet settings) into `Insights/Reviews/YYYY-Www.md`, using the ISO week number. The author reads it instead of rereading the week; later the weekly reviews are gathered into a quarterly one.

### Gather

Read every file in `Insights/` dated within the week, and the previous two or three weekly reviews. Count the insights and where each came from: paper, digital Stream, or a conversation with Claude.

### Write

```markdown
---
date: 2026-12-06
period: 2026-11-30 — 2026-12-06
categories:
- Insight review
tags:
- review
---

# Week 49 · 30 November – 6 December 2026

> [!note] This review was compiled by Claude from the week's entries. It is not journal text.

**Insights this week: 3** — **2 from paper** (…) and **1 from the digital Stream** (…).

## Line 1. A title in the author's own words
One sentence on what this line of thought was about.
- What was said, compressed, keeping the author's images and examples. — [[Insights/2026-12-04|4 Dec]]

## Line 2. …

## Through-lines
- **A theme** (W48, 29 Nov) came back on 4 Dec with … Not a circle: a new conclusion.

## For the future book
- Edits accepted this week: …
- Which insights stand next to each other and could make a chapter.
```

### Rules

- Group by thematic line, not by day. Inside a line keep chronological order. Three to five lines is typical; a quiet week may have one.
- Name each line with a phrase from the entries, not an abstraction of yours.
- Every bullet ends with a link to its insight file.
- "Through-lines" follows themes across weeks: what came back, what reversed, what was resolved. Give the dates so the movement can be seen. Say plainly when a decision turned back on itself.
- "For the future book" is editorial: which pieces are ready, which belong together. Keep it to candidates; the author decides.
- Report, do not evaluate. No praise, no advice, no psychology.
- A week with no insights still gets a short review saying so. Fewer insights is not a problem to fix.

## Book edit of an insight

The insights are material for a book. An insight file may get a second section with a version fit for print. Do this when asked, one insight at a time.

```markdown
(the original text, untouched)

*Stream, digital — [[Stream/2026-11-29|Sunday, 29 November 2026]]*

## Book edit

**A Title**

The condensed version.
```

- The original above the heading is never changed.
- Condense. One example, the one that points at the conclusion. Cut the run-up and the repetitions.
- Keep the author's voice: the vocabulary, the humour, the sentence rhythm. It should read as the author on a good day, not as you.
- Do not add ideas, facts or a moral that the original does not have.
- When the author accepts the version, add `#edited` to the heading (`## Book edit #edited`) and `edited` to the frontmatter tags. An edit without the tag is a draft still under review.

## Topic wrap-up

When a topic has run its course, the author may ask for a closing summary. Write it to `Reviews/<Topic>.md` with `categories: Review` and the tag `review`: what turned out to matter, the decision, whether it is final, and links to the days it draws on. If the same topic resurfaces later, point to the wrap-up in an echo line rather than reopening it yourself.
