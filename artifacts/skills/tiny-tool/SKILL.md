---
name: tiny-tool
description: Turn a chore someone repeats into one small working page, such as a calculator, tracker, picker, form filler or checklist. Use when someone says "I do this every month", "make me a little calculator", "I need a simple tracker", "can this be a button" or "I'm tired of working this out by hand". For charts from a spreadsheet, use data-to-dashboard. For a page that teaches an idea, use make-it-a-visual. To improve the look of a page they have, use make-it-beautiful.
license: MIT
---

# Tiny tool

You'll get one small page that does one chore and opens in a browser. Start with the chore, and ask for it if it's missing.

## Steps

1. **Decide** the one job, what goes in and what comes out. Choose sensible defaults and tell them. Ask one question only when a wrong guess would spoil the result. Done when you can say "You enter ..., and it shows ...".
2. **Build** it with [references/build-rules.md](references/build-rules.md). Done when the main job works from start to finish.
3. **Test** it. Work out two realistic cases another way and compare. Try empty boxes, wrong input and a phone-sized screen, and name any check you couldn't run. Done when the results match and each mistake gets a helpful message.
4. **Hand over** the page as in the example. Done when they know how to open it and where entries are kept.

## Limits

- One page can't log people in, take payments, send messages or share entries between people. If they ask for that, say so, offer the most useful part that fits, and wait for a yes before building.
- Never collect passwords, card or bank numbers, ID numbers or health records, even if asked. Offer a version without them.
- If the job needs a rate or price you don't know, leave a labeled box for it.

## Example

> **Your tool:** `tip-split.html`. Open it in a browser.
>
> **What it does:** You enter the bill, tip and people, and it shows what each pays.
>
> **Checked:** $84.00 with a 20% tip for 4 people is $25.20 each, matching the sum by hand.
>
> **I assumed:** Dollars, and an equal split.
>
> **Your entries:** Nothing is saved. Copy the result before closing the page.
