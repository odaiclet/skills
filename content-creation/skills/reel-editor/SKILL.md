---
name: reel-editor
description: Edit raw talking-to-camera footage into a finished vertical video on the user's own computer, with clean cuts, color, bilingual subtitles, zooms, graphics, sound effects and a cover. Use when the user has filmed a Reel, TikTok or Short and wants it edited, subtitled or given a cover, or asks for changes to a video edited this way. Not for writing scripts or generating video with AI.
license: MIT
---

# Reel editor

You'll get a finished video with its cover and subtitles, edited with free tools on your computer. Start by looking through the folder for footage, screenshots, a style guide and notes from past edits.

This needs an assistant that can run commands on the computer where the footage is, such as Claude Code or Codex. Do the whole edit and hand over the video, not instructions for making it.

## Steps

1. **Set up** the project. Check which tools are installed, then say what's missing and install it: FFmpeg, Python, WhisperX, Remotion and Pillow cover most edits. Make folders for originals, resources, subtitles, scripts and results. Done when the tools run and the originals are safe.
2. **Choose** the look. Follow the person's own style guide if they have one. If they don't, offer the default in [references/style.md](references/style.md), or brand-style-guide-builder to make their own. Pick one palette, one subtitle style and one cover style for this video. Done when all three are written in the edit notes.
3. **Transcribe** the footage with a timestamp for every word. Fix names and technical terms, which are often misheard ("cloud" for "Claude"). Done when the text matches what they said.
4. **Cut** the best version from all the takes, following [references/editing.md](references/editing.md). Done when it opens strong and no word or breath is cut in half.
5. **Build** the color, zooms, subtitles, graphics and sound, using the same two references. Done when every graphic appears as its idea is mentioned.
6. **Make** the cover from a flattering frame or a photo they provide. Done when the title is readable at thumbnail size.
7. **Check** the exported video with the list in [references/editing.md](references/editing.md). Fix what you find and export again. Done when every check passes, or you've said which ones you couldn't do.
8. **Deliver** the files listed below, then ask what they'd change. Save each new version next to the old ones.

## What to deliver

- The final video: MP4, H.264, 1080 x 1920, 30 fps, AAC audio
- A clean version without subtitles or graphics
- The cover: PNG, 1080 x 1920
- One SRT subtitle file per language, and the full transcript
- The scripts and editable project files
- Edit notes: the cuts, palette, cover, subtitles and effects used

## For the next video

Save the look in `VIDEO_STYLE_GUIDE.md`, unless they already have a guide. Add a line to `AGENTS.md` or `CLAUDE.md` telling the assistant to read it before editing. Keep a list of finished videos and their palettes, so the next one can use a different palette.

## Rules

- **Originals:** never change, move or overwrite the raw footage.
- **Their words:** keep their meaning, personality and way of talking. Never invent statements, results or app screenshots.
- **Their face:** keep features and proportions natural. Never cover the eyes or mouth.
- **Music:** add it only if they ask.
- **Sounds and fonts:** use only ones licensed for their use.
- **Questions:** ask only for what you can't find in the files.
