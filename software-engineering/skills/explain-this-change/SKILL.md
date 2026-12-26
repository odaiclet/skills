---
name: explain-this-change
description: Explain a code change in plain English, covering what is different, what could break, what to check before accepting it, and what it means for durability and scalability. Can also make an animated HTML page that shows the change with diagrams. Use when the user asks what a change, commit, diff or pull request does, whether it is safe to merge, whether it will last or scale, wants a change shown visually, or says they don't understand the code.
license: MIT
---

# Explain this change

You'll get a short summary that lets a non-coder decide whether to accept a change. Start by reading the whole change, not just its title or description.

## Steps

1. **Read** every changed file, and the code that uses it. Done when you can say what each file's change is for.
2. **Compare** the change with its description. Done when you've listed anything extra, missing or different.
3. **Translate** it into what a person would notice. Done when no sentence needs coding knowledge.
4. **Check** that each risk is real by finding how it could happen. Done when each one names who it affects and when.
5. **Write** the summary below. Done when it fits on one screen and says each thing once.

If you didn't run the change, say so.

## Summary format

- **In one sentence:** Product pages now load from a saved copy.
- **What's different:** Pages open faster after the first visit.
- **Not mentioned in the description:** Prices are saved too.
- **What could break:** Shoppers can see an old price for up to an hour.
- **Durability:** A restart clears the saved copies. Nothing is lost, but pages are slow until they refill.
- **Scalability:** Fine on one server. With several, each keeps its own copy, so shoppers may see different prices.
- **Check before accepting:** Change a price, then reload the page.
- **My advice:** Accept after a fix: don't save prices.

Durability means what happens after a crash, a restart or months of use. Scalability means what happens with ten times the users or data. If the change affects neither, say so in one line. Leave out any other line with nothing to say.

## Visual page

When the user asks for a visual, diagram, animation or HTML page, write the summary first, then follow [references/visual-page.md](references/visual-page.md).
