# Artifacts

Skills for making excellent artifacts: pages, documents, visuals and small apps. An artifact is a page or small app your assistant makes, which opens beside the chat or in your browser.

## Skills

| Skill | What you get |
|---|---|
| [make-it-beautiful](skills/make-it-beautiful/SKILL.md) | A plain page redesigned to look inviting, with the same words and features |
| [tiny-tool](skills/tiny-tool/SKILL.md) | A small working page for a chore you repeat, such as a calculator or tracker |
| [share-ready-page](skills/share-ready-page/SKILL.md) | Messy notes turned into one clean page you can send or print |
| [data-to-dashboard](skills/data-to-dashboard/SKILL.md) | A spreadsheet turned into a page that answers your question |
| [artifact-check](skills/artifact-check/SKILL.md) | A page tested before you share it, with clear mistakes fixed in a copy |

## Before and after

All the people, places and numbers in these examples are invented.

### make-it-beautiful

"This looks so boring, can you make it something kids would actually want to click on?"

| Before | After |
|---|---|
| ![A plain library page with black text on white](../images/artifacts/make-it-beautiful-before.png) | ![The same page as a bright yellow stamp card with six stamps filled in](../images/artifacts/make-it-beautiful-after.png) |

It works for shops too:

| Before | After |
|---|---|
| ![A plain bakery price list in a basic table](../images/artifacts/bakery-before.png) | ![The same price list with drawings of each item, plus and minus buttons and an order receipt](../images/artifacts/bakery-after.png) |

### tiny-tool

"Can you make me something for that?"

| Before | After |
|---|---|
| ![A message asking for help pricing homemade candles](../images/artifacts/tiny-tool-before.png) | ![A candle price calculator showing $9.66 and where the money goes](../images/artifacts/tiny-tool-after.png) |

### share-ready-page

"Turn my notes into something I can send to the parents."

| Before | After |
|---|---|
| ![Messy notes about a school camping trip](../images/artifacts/share-ready-page-before.png) | ![A clean page for parents with the deadline, dates and costs](../images/artifacts/share-ready-page-after.png) |

It left out the private remarks and marked the return time "to confirm", because the notes gave two.

### data-to-dashboard

"Which class has the most people who book and don't show up, and what is it costing me?"

| Before | After |
|---|---|
| ![Rows of raw class booking data](../images/artifacts/data-to-dashboard-before.png) | ![A dashboard that answers: Spin, 184 of 494 bookings, worth $2,760](../images/artifacts/data-to-dashboard-after.png) |

### artifact-check

"I'm about to send this to everyone on our mailing list, is it ready?"

| Before | After |
|---|---|
| ![A ticket page in dark mode with text too dark to read](../images/artifacts/artifact-check-before.png) | ![The repaired copy with readable text](../images/artifacts/artifact-check-after.png) |

It said the page wasn't ready yet. The Reserve button didn't reserve anything, the concert date had passed, and a staff discount code was hidden in the page's code.

## Install

**Claude Code**

```
/plugin marketplace add odaiclet/skills
/plugin install artifacts@odaiclet
```

**Codex**

```
codex plugin marketplace add odaiclet/skills
codex plugin add artifacts@odaiclet
```

Then ask as usual, for example: "Make this page look better: my-page.html."
