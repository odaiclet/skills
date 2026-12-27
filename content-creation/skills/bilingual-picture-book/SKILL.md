---
name: bilingual-picture-book
description: Make an illustrated children's book in Spanish and English using only Codex, from the idea to print-ready Amazon KDP files. Covers the story, a character sheet, the illustrations, both languages, layout and publishing steps. Use when someone wants to write, illustrate, translate, lay out or publish a picture book in Spanish, English or both. Not for novels, comics or ebooks.
license: MIT
---

# Bilingual picture book

You'll take someone from "I have an idea" to two printed books, one in Spanish and one in English, that share the same art. Codex writes the text, makes the pictures with its built-in image generation, and builds the PDFs with the scripts in this skill.

Start by looking for `book.md` in the current folder. If it's there, read it and continue from the first unchecked step.

## How to work with the person

- Talk in their language, in plain words. They may not know publishing or design terms.
- Ask one question at a time, and only when the answer changes the book.
- Show pictures, not descriptions of pictures.
- Stop at every **Approval** below and wait. Skipping one is how a whole book of art gets redone.
- Save every decision in `book.md`, with the steps below as a checklist.

## Project folder

```
my-book/
  book.md          decisions and progress
  characters.md    how each character looks, in words
  voice.md         how the author writes
  story-es.md      Spanish text     (from assets/templates/story.md)
  story-en.md      English text
  book.json        layout           (from assets/templates/book.json)
  art/references/  the author's photos; never publish or commit them
  art/approved/    approved pictures, original size
  art/print/       the same pictures enlarged
  output/          the PDFs
```

## Steps

1. **Idea.** Find out who the book is for (age), what happens, what's true and what's invented, and the culture and places it comes from. Default format: two separate books, 12 scenes, 28 pages, 8.5 x 8.5 inches. One book with both languages on each page is possible; the text must then be about half as long. Done when `book.md` has the answers.

2. **Story.** Read [references/writing.md](references/writing.md) and write the 12 scenes in the author's stronger language. Done when each scene has one thing worth drawing.

3. **Voice.** Follow [references/sound-like-me.md](references/sound-like-me.md) so the text sounds like the author and not like AI. Then read the story aloud, line by line. **Approval: the author approves the text.**

4. **Second language.** Retell the story, following "The other language" in [references/writing.md](references/writing.md). **Approval: the author, or someone who grew up with that language, approves it.**

5. **Characters.** Read [references/illustrating.md](references/illustrating.md). Make one character sheet and write `characters.md`. **Approval: the author says every person and pet is recognizable, including skin, hair and eye color.** Draw no scene before this.

6. **Scenes.** Make scene 1 and get it approved as the style reference. Then make the rest in small groups, checking each one against the list in `illustrating.md`. **Approval: every scene.** The same art serves both languages, so it never contains words.

7. **Cover.** Make one wraparound picture: front on the right half, calm back on the left. **Approval: the cover.**

8. **Layout.** Read [references/layout.md](references/layout.md). Enlarge the art, fill in `book.json`, build, and look at every page yourself. **Approval: the author reads both complete previews.**

9. **Publish.** Guide them through [references/publishing.md](references/publishing.md), one screen at a time. Order a printed proof before publishing. The author clicks Publish, never you.

## Rules

- **Real people:** ask whether each real person agreed to appear. If the author wants to protect someone, change the name, looks, place and any detail that identifies them.
- **Children's photos:** use one only if it's the author as a child, or a parent or guardian says yes. Otherwise work from a written description.
- **Skin and features:** draw people as they are. Never lighten skin or slim noses or lips.
- **Style:** describe materials, colors and mood. Don't imitate a living artist, a studio or an existing character.
- **Honesty about AI:** text and pictures made by Codex are AI-generated for KDP, even after heavy editing. Say so in the KDP form.
- **Invented details:** tell the author what you made up, so they can change it.
- **Privacy:** legal names, bank details and tax details stay out of the project folder.
