# Layout and PDFs

The scripts are in this skill's `scripts/` folder. Run them from the book's folder. The fonts are included: Andika for the story, made for people learning to read, and DynaPuff for titles.

## Set up once

```
python3 -m venv .venv
.venv/bin/pip install reportlab pillow numpy pypdfium2
.venv/bin/pip install torch torchvision spandrel
```

On Windows, use `.venv\Scripts\pip` and `.venv\Scripts\python`. The second install is large and only needed for enlarging. Installing, and downloading the enlarging model the first time, need network access, so ask for permission.

## 1. Try the layout

Copy `assets/templates/book.json` into the book's folder and edit it. Then build a draft straight from the approved art:

- Set `"art": "art/approved"`.
- `python <skill>/scripts/build_book.py book.json --draft`
- `python <skill>/scripts/preview.py output/*-DRAFT.pdf --guides`

Look at every picture it makes. Red lines are where the paper is cut and folded; blue is the barcode.

## 2. Final files

- `python <skill>/scripts/upscale.py art/approved art/print`. It can take from seconds to a few minutes per picture.
- Set `"art": "art/print"`.
- `python <skill>/scripts/build_book.py book.json`
- `python <skill>/scripts/preview.py output/*.pdf`

Fix every `FIX` line. Look into every `CHECK` line. Then look at the pictures again, in both languages, and compare the words with the story files.

Upload only files without `DRAFT` in the name.

## book.json

| Key | Meaning |
|---|---|
| `slug`, `author` | File name and author |
| `trim` | Page size in inches. Square 8.5 x 8.5 is the tested one |
| `paper` | `premium-color` (needs 24 pages) or `standard-color` (needs 72). It sets the spine width, so it must match the choice in KDP |
| `editions` | Which languages go in each book. Two books: `{"es": ["es"], "en": ["en"]}`. One book with both: `{"bilingual": ["es", "en"]}`; the first language is on top |
| `scenes` | One entry per scene, in order |
| `box` | Where the text goes: `[left, top, right, bottom]`, from 0 to 1 of the open double page. The fold is at 0.5 |
| `text_color` | `dark` (default) or `light`, for night scenes |
| `panel` | `true` puts a soft cream shape behind the text, for busy art |
| `text_size` | Largest story text, in points. Text shrinks to fit, down to 14 |
| `title_art` | Optional picture for the title page |
| `colors` | Optional: `dark`, `light`, `title`, `accent`, `page` |
| `fonts` | Optional: `regular`, `bold`, `italic`, `title`, as paths to .ttf files licensed for print |

Cover options: `image`, `title_box`, `back_box` (from 0 to 1 of the front or back page), `title_color`, `subtitle_color`, `text_color`, `back_text_color` (names from `colors`), `title_panel` and `back_panel`.

Text boxes must stay half an inch from the fold and the edges: left page 0.036 to 0.471, right page 0.529 to 0.964, height 0.071 to 0.929. More air looks better: try 0.85 inches from the outer edge.

## Pages

Title, copyright, dedication, two pages per scene, glossary: 4 + 2 x scenes. Twelve scenes make 28 pages, and KDP's minimum is 24, so 10 scenes is the shortest book. There's no text on the spine because KDP only allows it from 79 pages.

## If the text doesn't fit

In this order: enlarge the box, shorten the text in both languages, or edit the art to leave more room. Don't go below 14 points.
