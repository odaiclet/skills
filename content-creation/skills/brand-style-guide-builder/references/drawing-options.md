# Drawing the options

Copy [../assets/options.html](../assets/options.html) once per question. Each copy becomes one picture with 3 or 4 choices.

## Questions to ask

| Video or creator brand | Shop or service |
|---|---|
| Title font | Logo style |
| Colors | Colors |
| Cover layout | Fonts |
| Subtitles | Post layout |
| Photo or video mood | Photo style |

## Rules

- **One change at a time:** in the font picture, only the font changes.
- **Include today's look** as one option, labeled "Today", if they have one.
- **Real content:** use their photo and a real title. If they have no photo, keep the template's plain background and say it's a placeholder.
- **Clear differences:** if two options look alike at phone size, replace one.
- **Free fonts:** choose fonts with an open license, such as those on Google Fonts. Check that they include the accents the person's language needs.
- **Photos:** use only photos they have the right to use. Leave faces and bodies as they are.
- **Filters:** show them only in the mood question. If a photo may already have one, don't add another.

## Make the pictures

1. **Edit** the settings at the top of the script in the template.
2. **Render** each page to PNG with a headless browser. If you can't, give them the HTML files.
3. **Look** at each one. Fix text that overlaps, is cut off, covers a face or is hard to read.

## Cut-out covers

To put a title behind someone's head, stack the photo, then the title, then a cut-out of the person at the same size and position. This needs a background-removal tool; without one, skip the option.

For a sticker look, add this to the cut-out:

```css
filter: drop-shadow(3px 0 #fff) drop-shadow(-3px 0 #fff) drop-shadow(0 3px #fff) drop-shadow(0 -3px #fff);
```
