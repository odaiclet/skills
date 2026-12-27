# Illustrating with Codex

Use the built-in image generation (the `$imagegen` skill). It needs no API key. Make one picture per call. To use a photo or an earlier picture as a reference, attach it or open it with `view_image` first, so it's visible in the conversation.

Generated pictures are saved in Codex's own folder. Copy each approved one to `art/approved/` right away. Never overwrite an approved picture; save the new one as `scene-05-v2.png` until the author picks.

## 1. Character sheet

Ask for photos of each real person or pet: natural light, no filters, one per character. Then:

```
Character sheet for a printed children's picture book, ages [age].
Style: [for example: warm watercolor with paper texture, soft lines, colors: ...]. A drawing, not a realistic photo.
Input images: Image 1: [name], use for face, hair and skin tone. Image 2: ...
Don't copy the clothes or background from the photos.
Characters, full body, front and side, on plain white:
1. [Name], [age]: [skin tone, hair, eye color, clothes, the object they always carry]
2. ...
Also show [main character]'s face happy, sad and surprised.
Keep each person's real skin tone on face, neck, arms, hands and legs. Don't lighten it. Keep natural noses and lips.
The same colors and features in every view. Five fingers on each hand. No text.
```

Look closely before showing it. Common mistakes: lighter skin than the photo, and eyes that change color between the full body and the faces.

Once approved, describe each character in `characters.md`, with exact words you'll repeat in every prompt:

```
MAIN CHARACTER, child: [skin], [hair and hairstyle], [eye color] eyes. Scenes 1-2: [clothes]. Scenes 3-7: [clothes]. Always has [object].
```

If the main character grows up in the story, write one entry per age.

## 2. Scene list

Before drawing, fill in this table in `book.md`. It prevents most repeats.

| Scene | Action | Who | Place, season, time | Clothes | Text goes |
|---|---|---|---|---|---|

Vary where the text goes: right, left, top. Decide it before drawing, because the art has to leave room.

## 3. Scene prompt

Attach the approved character sheet, and scene 1 once it's approved.

```
Double-page illustration for a printed children's picture book, ages [age].
Input images: Image 1: approved character sheet; match faces, hair, skin, eyes and clothes exactly. Image 2: approved scene 1; match style, light and color.
Scene: [one action, in one or two sentences]
Characters: [paste their lines from characters.md]
Place: [place, season, time of day, what's seen through windows]
Composition: wide horizontal picture, about 2:1, filling the whole image with no frame or border. The book folds in the vertical center, so keep faces, hands and important objects away from it and from the edges. Leave a calm, smooth, [light/dark] area at the [top right], at least one third of the width and one third of the height, for text added later.
Style: [the same words as the character sheet].
No text, letters, numbers, logos or brands anywhere, including on signs, screens, books and clothes. Five fingers on each hand.
```

Ask for the highest resolution available, and note the real size you get. It will be smaller than print needs; step 8 enlarges it. Don't stretch it.

## 4. Check every scene

Open each picture and look at it at full size before showing it:

- [ ] Skin, hair and eyes match the sheet
- [ ] Right clothes and object for this scene
- [ ] Hands have five fingers, and no gesture can be misread
- [ ] Nothing important in the center fold or within 10% of the edges
- [ ] No thin vertical line or join near the center
- [ ] The text area is really calm and big enough
- [ ] The place is right: plants, houses and weather belong to that country
- [ ] No letters or invented writing
- [ ] It matches what both language versions say

Fix problems yourself first. Show the author pictures that passed, with one line on anything you're unsure about.

## 5. Corrections

Edit; don't start over. Change as little as possible:

```
Edit this picture. Change only this:
1. [change]
Keep everything else the same: characters, faces, poses, colors, light and text area.
```

- If a mistake shows up in two scenes, it comes from the sheet or from `characters.md`. Fix it there first, get it approved, then fix the scenes.
- If two edits don't solve it, make the scene again with a simpler composition.
- If the author doesn't like an idea, change the text and picture together.

## 6. Cover

One picture for the whole cover, about 2:1:

```
Wraparound cover for the same book. Match the style and characters of the attached pictures.
Right half (front cover): [main character and companions], large and centered in the lower two thirds of that half, with calm [sky/wall] above for the title.
Left half (back cover): the same place continues, simple and calm, with no characters. Keep the lower right corner of the left half plain, for a barcode.
Nothing important in the vertical center. No text.
```

Optional: a small square portrait of the main character on a plain background in the page color (`#FFF8E7`), saved as `portrait.png`, for the title page.
