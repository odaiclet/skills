#!/usr/bin/env python3
"""Make pictures of the finished PDFs, to look at before uploading.

Usage: python preview.py output/book-ES-interior.pdf [output/book-ES-cover.pdf ...] [--guides]

Interiors become open spreads, as the reader sees them; covers become one picture.
--guides draws the trim line and the fold (red) and KDP's barcode corner (blue).
Needs: pip install pypdfium2 pillow
"""
import argparse
from pathlib import Path

import pypdfium2 as pdfium
from PIL import Image, ImageDraw

DPI, BLEED = 80, 0.125


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("pdfs", nargs="+", type=Path)
    p.add_argument("--guides", action="store_true")
    a = p.parse_args()
    for path in a.pdfs:
        pages = [pg.render(scale=DPI / 72).to_pil().convert("RGB") for pg in pdfium.PdfDocument(str(path))]
        out = path.parent / "preview" / path.stem
        out.mkdir(parents=True, exist_ok=True)
        for old in out.glob("*.jpg"):
            old.unlink()
        w, h = pages[0].size
        b = round(BLEED * DPI)
        cover = len(pages) == 1
        # Page 1 is alone on the right; the last page is alone on the left.
        groups = [(0,)] if cover else [(None, 0)] + [(i, i + 1 if i + 1 < len(pages) else None) for i in range(1, len(pages), 2)]
        for g in groups:
            sheet = Image.new("RGB", (w * len(g), h), "#777777")
            for k, i in enumerate(g):
                if i is not None:
                    sheet.paste(pages[i], (k * w, 0))
            if a.guides:
                d = ImageDraw.Draw(sheet)
                d.rectangle((b, b, sheet.width - b, h - b), outline="red", width=2)
                if cover:
                    trim = h - 2 * b
                    spine = sheet.width - 2 * b - 2 * trim if abs(sheet.width - 2 * b - 2 * trim) < DPI else 0
                    mid = sheet.width / 2
                    for x in (mid - spine / 2, mid + spine / 2):
                        d.line((x, 0, x, h), fill="red", width=1)
                    x1, y1 = mid - spine / 2 - 0.25 * DPI, h - b - 0.25 * DPI
                    d.rectangle((x1 - 2 * DPI, y1 - 1.2 * DPI, x1, y1), outline="blue", width=2)
                else:
                    d.line((w, 0, w, h), fill="red", width=2)
            name = "cover" if cover else "pages-" + "-".join(f"{i + 1:02}" for i in g if i is not None)
            sheet.save(out / f"{name}.jpg", quality=88)
        print(f"{len(groups)} pictures in {out}")


if __name__ == "__main__":
    main()
