#!/usr/bin/env python3
"""Build print-ready KDP paperback PDFs (interior and cover) from story files and art.

Usage: python build_book.py book.json [--edition es] [--draft]

Exits with an error, and marks the files DRAFT, when a problem would show up in print.
--draft allows low-resolution art, to check the layout before enlarging it.
Needs: pip install reportlab pillow numpy
"""
import argparse
import json
import re
import sys
from io import BytesIO
from pathlib import Path

import numpy as np
from PIL import Image, ImageOps
from reportlab.lib.colors import HexColor
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph

IN = 72
BLEED = 0.125
SAFE = 0.5       # text stays this far from the trim edge and from the fold, in inches
MIN_PT = 14      # smallest story text
SPINE = {"premium-color": 0.002347, "standard-color": 0.002252, "white": 0.002252, "cream": 0.0025}
MIN_PAGES = {"standard-color": 72}
FONTS = Path(__file__).resolve().parent.parent / "assets" / "fonts"
IMAGE_TYPES = (".png", ".jpg", ".jpeg", ".webp")

errors, warnings = [], []


def load_fonts(custom, base):
    names = {"regular": "Andika-Regular.ttf", "bold": "Andika-Bold.ttf", "italic": "Andika-Italic.ttf", "title": "DynaPuff-Bold.ttf"}
    for key, default in names.items():
        path = base / custom[key] if key in custom else FONTS / default
        pdfmetrics.registerFont(TTFont(key, str(path)))
    pdfmetrics.registerFontFamily("regular", normal="regular", bold="bold", italic="italic", boldItalic="bold")


def read_story(path):
    """Split a story file into {heading: text}. HTML comments are notes and are ignored."""
    raw = re.sub(r"<!--.*?-->", "", path.read_text(encoding="utf-8"), flags=re.S)
    parts = re.split(r"^## +(.+?)\s*$", raw, flags=re.M)
    story = {}
    for heading, body in zip(parts[1::2], parts[2::2]):
        key = heading.strip().lower()
        if key in story:
            errors.append(f"{path.name}: the heading '{heading}' appears twice")
        story[key] = body.strip()
    for key in ("title", "author line", "copyright", "back cover"):
        if not story.get(key):
            errors.append(f"{path.name}: '## {key.capitalize()}' is missing or empty")
    for key, body in story.items():
        if re.search(r"\[[^\]]+\]", body):
            errors.append(f"{path.name}: '{key}' still has a [placeholder]")
        for ch in sorted(set(body) - set("\n\r\t")):
            font = "title" if key in ("title", "subtitle", "glossary title") else "regular"
            if ord(ch) not in pdfmetrics.getFont(font).face.charToGlyph:
                errors.append(f"{path.name}: the font has no '{ch}' (in '{key}')")
    return story


def markup(text):
    text = text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    text = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text)
    return re.sub(r"\*(.+?)\*", r"<i>\1</i>", text)


def lines(text):
    """One paragraph per non-empty line."""
    return [markup(l.strip()) for l in text.splitlines() if l.strip()]


def draw_text(c, blocks, box, size, where, minimum=MIN_PT, lead=1.38, gap=0.38, middle=True):
    """Draw [(html, color, font, align)] in box=(x, y_bottom, w, h) in points, shrinking until it fits."""
    x, y, w, h = box
    while True:
        items = []
        for html, color, font, align in blocks:
            style = ParagraphStyle("t", fontName=font, fontSize=size, leading=size * lead, textColor=color, alignment=align)
            p = Paragraph(html, style)
            items.append((p, p.wrap(w, 1e5)[1], p))
        total = sum(i[1] for i in items) + gap * size * (len(items) - 1)
        widest = max((pdfmetrics.stringWidth(word, font, size) for html, _, font, _ in blocks
                      for word in re.sub(r"<[^>]+>", " ", html).split()), default=0)
        if total <= h and widest <= w:
            break
        if size <= minimum and lead > 1.26:
            lead, gap = 1.25, min(gap, 0.22)      # last resort: tighter lines
            continue
        if size <= minimum:
            errors.append(f"{where}: the text doesn't fit at {minimum} pt. Shorten it or enlarge its box.")
            break
        size -= 0.5
    top = y + h - ((h - total) / 2 if middle else 0)
    for p, height, _ in items:
        p.drawOn(c, x, top - height)
        top -= height + gap * size
    return size


class Book:
    def __init__(self, config, draft):
        self.base = config.resolve().parent
        self.cfg = json.loads(config.read_text(encoding="utf-8"))
        self.draft = draft
        self.tw, self.th = self.cfg.get("trim", [8.5, 8.5])
        self.paper = self.cfg.get("paper", "premium-color")
        if self.paper not in SPINE:
            sys.exit(f"paper must be one of: {', '.join(SPINE)}")
        self.scenes = self.cfg["scenes"]
        self.pages = 4 + 2 * len(self.scenes)
        low = MIN_PAGES.get(self.paper, 24)
        if self.pages < low:
            errors.append(f"The book has {self.pages} pages and KDP needs at least {low} with this paper.")
        self.pw, self.ph = self.tw + BLEED, self.th + 2 * BLEED     # one interior page
        self.sw = 2 * self.pw                                       # one open spread
        self.spine = self.pages * SPINE[self.paper]
        self.cw = 2 * self.tw + 2 * BLEED + self.spine
        self.art = self.base / self.cfg.get("art", "art/print")
        self.out = self.base / self.cfg.get("output", "output")
        self.colors = {"dark": "#3A2417", "light": "#FFF8E7", "title": "#C8452F", "accent": "#1E7F7A", "page": "#FFF8E7", **self.cfg.get("colors", {})}
        self.col = {k: HexColor(v) for k, v in self.colors.items()}
        load_fonts(self.cfg.get("fonts", {}), self.base)
        self.cache, self.jpegs = {}, {}

    def image(self, name, w, h):
        """Center-crop (never stretch) to w x h inches and check the resolution."""
        if name in self.cache:
            return self.cache[name]
        path = next((p for p in (self.art / (Path(name).stem + e) for e in IMAGE_TYPES) if p.exists()), None)
        if path is None:
            errors.append(f"Art not found: {self.art / Path(name).stem}")
            im = Image.new("RGB", (round(w * 30), round(h * 30)), "#cccccc")
        else:
            im = ImageOps.exif_transpose(Image.open(path)).convert("RGB")
            sx, sy = im.width / w, im.height / h
            dpi, lost = min(sx, sy), 1 - min(sx, sy) / max(sx, sy)
            if dpi < 295:
                (warnings if self.draft else errors).append(f"{path.name}: {dpi:.0f} DPI, print needs 300. Enlarge it with upscale.py.")
            if lost > 0.08:
                warnings.append(f"{path.name}: {lost:.0%} is cropped to fit the page. Check that nothing important is cut.")
            im = ImageOps.fit(im, (round(w * min(dpi, 300)), round(h * min(dpi, 300))), Image.LANCZOS)
        self.cache[name] = im
        return im

    def place(self, c, name, im, x, y, w, h, half=None):
        """Draw a picture (or its left/right half), encoding it only once for all editions."""
        if (name, half) not in self.jpegs:
            if half is not None:
                m = im.width // 2
                im = im.crop((half * m, 0, half * m + m, im.height))
            b = BytesIO()
            im.save(b, "JPEG", quality=93, subsampling=0)
            self.jpegs[name, half] = b.getvalue()
        c.drawImage(ImageReader(BytesIO(self.jpegs[name, half])), x, y, w, h)

    def contrast(self, im, box, color, panel, where, need=4.5):
        """Compare the text color with the art behind it; a few hard spots are enough to warn."""
        x0, y0, x1, y1 = (round(v * s) for v, s in zip(box, (im.width, im.height) * 2))
        a = np.asarray(im.crop((x0, y0, x1, y1)).resize((200, 100))).astype(float) / 255
        if panel:
            a = a * 0.18 + np.array(Image.new("RGB", (1, 1), self.colors["page"])).astype(float) / 255 * 0.82
        lum = lambda v: (np.where(v <= 0.03928, v / 12.92, ((v + 0.055) / 1.055) ** 2.4) * [0.2126, 0.7152, 0.0722]).sum(-1)
        text = float(lum(np.array(Image.new("RGB", (1, 1), color)).astype(float) / 255).max())
        back = lum(a)
        ratios = (np.maximum(back, text) + 0.05) / (np.minimum(back, text) + 0.05)
        if (ratios < need).mean() > 0.025:
            warnings.append(f"{where}: the text may be hard to read over the art. Move the box, change text_color or set \"panel\": true.")

    def panel(self, c, x, y, w, h):
        c.saveState()
        c.setFillColor(self.col["page"])
        c.setFillAlpha(0.82)
        c.roundRect(x - 10, y - 8, w + 20, h + 16, 16, stroke=0, fill=1)
        c.restoreState()

    def blocks(self, stories, key, color, align=0):
        out = []
        for i, s in enumerate(stories):
            tint = color if i == 0 or color == self.col["light"] else self.col["accent"]
            out += [(l, tint, "regular", align) for l in lines(s.get(key, ""))]
        return out

    def check_box(self, box, where):
        """Return the page side of a box given as fractions of the open spread."""
        x0, y0, x1, y1 = box
        if not (0 <= x0 < x1 <= 1 and 0 <= y0 < y1 <= 1):
            errors.append(f"{where}: box must be [left, top, right, bottom], each from 0 to 1")
            return 0
        side = 0 if (x0 + x1) / 2 < 0.5 else 1
        edge, tol = BLEED + SAFE, 0.005
        left, right = (edge, self.pw - SAFE) if side == 0 else (self.pw + SAFE, self.sw - edge)
        if x0 * self.sw < left - tol or x1 * self.sw > right + tol or y0 * self.ph < edge - tol or y1 * self.ph > self.ph - edge + tol:
            errors.append(f"{where}: the text box is too close to the fold or an edge. Stay within x {left / self.sw:.3f}-{right / self.sw:.3f}, "
                          f"y {edge / self.ph:.3f}-{1 - edge / self.ph:.3f}.")
        return side

    def start(self, path, w, h, story):
        c = canvas.Canvas(str(path), pagesize=(w * IN, h * IN), initialFontName="regular")
        c.setTitle(story.get("title", ""))
        c.setAuthor(self.cfg.get("author", ""))
        return c

    def interior(self, path, stories):
        first, W, H = stories[0], self.pw * IN, self.ph * IN
        c = self.start(path, self.pw, self.ph, first)
        size = self.cfg.get("text_size", 20)
        used = []

        def plain():
            c.setFillColor(self.col["page"])
            c.rect(0, 0, W, H, stroke=0, fill=1)

        def area(right, top, height, inset=0.75):
            """Box centered on the visible page; top and height are fractions of the page."""
            x = inset if right else BLEED + inset
            return x * IN, H * (1 - top - height), (self.tw - 2 * inset) * IN, H * height

        def titles(box_top):
            draw_text(c, [(" / ".join(markup(s.get("title", "")) for s in stories), self.col["title"], "title", 1)], area(True, box_top, 0.2), 60, "title page", 18, 1.12)
            sub = [(markup(s["subtitle"]), self.col["accent"], "title", 1) for s in stories if s.get("subtitle")]
            if sub:
                draw_text(c, sub, area(True, box_top + 0.21, 0.14), 26, "title page subtitle", 14, 1.2)

        plain()
        title_art = self.cfg.get("title_art")
        titles(0.08 if title_art else 0.25)
        if title_art:
            im = self.image(title_art, 3.6, 3.6)
            self.place(c, title_art, im, W / 2 - BLEED / 2 * IN - 1.8 * IN, H * 0.14, 3.6 * IN, 3.6 * IN)
        draw_text(c, self.blocks(stories, "author line", self.col["dark"], 1), area(True, 0.87, 0.06), 16, "author line", 10, 1.2, 0.1)
        c.showPage()

        plain()
        draw_text(c, self.blocks(stories, "copyright", self.col["dark"], 1), area(False, 0.5, 0.42), 11, "copyright page", 8)
        c.showPage()

        plain()
        if any(s.get("dedication") for s in stories):
            draw_text(c, self.blocks(stories, "dedication", self.col["accent"], 1), area(True, 0.2, 0.6, 1.2), 22, "dedication")
        c.showPage()

        for n, scene in enumerate(self.scenes, 1):
            where = f"{path.stem}, scene {n}"
            im = self.image(scene["image"], self.sw, self.ph)
            side = self.check_box(scene["box"], where)
            color = scene.get("text_color", "dark")
            self.contrast(im, scene["box"], self.colors[color], scene.get("panel"), where)
            for page in (0, 1):
                self.place(c, scene["image"], im, 0, 0, W, H, page)
                if page == side:
                    x0, y0, x1, y1 = scene["box"]
                    box = (x0 * self.sw * IN - page * W, H * (1 - y1), (x1 - x0) * self.sw * IN, H * (y1 - y0))
                    if scene.get("panel"):
                        self.panel(c, *box)
                    text = self.blocks(stories, f"scene {n}", self.col[color])
                    if text:
                        used.append(draw_text(c, text, box, size, where))
                c.showPage()

        plain()
        if any(s.get("glossary") for s in stories):
            heads = " / ".join(markup(s.get("glossary title", "Glossary")) for s in stories)
            draw_text(c, [(heads, self.col["title"], "title", 1)], area(False, 0.08, 0.1), 30, "glossary title", 14, 1.15)
            text = [(re.sub(r"^- *", "", l), t, f, a) for l, t, f, a in self.blocks(stories, "glossary", self.col["dark"])]
            draw_text(c, text, area(False, 0.2, 0.72, 0.9), 15, "glossary", 11, 1.35, 0.5)
        c.showPage()
        c.save()
        if used and min(used) < size:
            print(f"  {path.stem}: story text goes from {min(used)} to {max(used)} pt")

    def cover(self, path, stories):
        cv = self.cfg["cover"]
        W, H = self.cw * IN, self.ph * IN
        c = self.start(path, self.cw, self.ph, stories[0])
        im = self.image(cv["image"], self.cw, self.ph)
        self.place(c, cv["image"], im, 0, 0, W, H)
        fx, edge = BLEED + self.tw + self.spine, BLEED + SAFE

        def on_page(box, x, where):
            """Cover boxes are fractions of the front (or back) trimmed page."""
            x0, y0, x1, y1 = box
            m = SAFE / self.tw - 0.001
            if not (m <= x0 < x1 <= 1 - m and m <= y0 < y1 <= 1 - m):
                errors.append(f"{where}: keep the box between {m + 0.001:.3f} and {1 - m - 0.001:.3f}")
            pts = ((x + x0 * self.tw) * IN, H - (BLEED + y1 * self.th) * IN, (x1 - x0) * self.tw * IN, (y1 - y0) * self.th * IN)
            frac = [(x + x0 * self.tw) / self.cw, (BLEED + y0 * self.th) / self.ph, (x + x1 * self.tw) / self.cw, (BLEED + y1 * self.th) / self.ph]
            return pts, frac

        name = path.stem
        (x, y, w, h), frac = on_page(cv.get("title_box", [0.06, 0.06, 0.94, 0.36]), fx, f"{name}, title_box")
        self.contrast(im, frac, self.colors[cv.get("title_color", "title")], cv.get("title_panel"), f"{name}, title", 3)
        if cv.get("title_panel"):
            self.panel(c, x, y, w, h)
        subs = [(markup(s["subtitle"]), self.col[cv.get("subtitle_color", "accent")], "title", 1) for s in stories if s.get("subtitle")]
        cut = 0.5 if subs else 0.8
        draw_text(c, [(" / ".join(markup(s.get("title", "")) for s in stories), self.col[cv.get("title_color", "title")], "title", 1)],
                  (x, y + h * (1 - cut), w, h * cut), 84, f"{name}, title", 24, 1.08)
        if subs:
            draw_text(c, subs, (x, y + h * 0.18, w, h * 0.3), 30, f"{name}, subtitle", 14, 1.18, 0.15)
        draw_text(c, [(markup(s.get("author line", "")), self.col[cv.get("text_color", "dark")], "bold", 1) for s in stories],
                  (x, y, w, h * 0.16), 18, f"{name}, author line", 11, 1.15, 0.1)

        box = cv.get("back_box", [0.12, 0.1, 0.88, 0.7])
        (x, y, w, h), frac = on_page(box, BLEED, f"{name}, back_box")
        # KDP prints its barcode in the lower right corner of the back cover.
        if box[2] > 1 - 2.45 / self.tw and box[3] > 1 - 1.65 / self.th:
            errors.append(f"{name}, back_box: it covers the barcode corner. End it at {1 - 1.65 / self.th:.2f} or higher.")
        self.contrast(im, frac, self.colors[cv.get("back_text_color", "dark")], cv.get("back_panel"), f"{name}, back text")
        if cv.get("back_panel"):
            self.panel(c, x, y, w, h)
        draw_text(c, self.blocks(stories, "back cover", self.col[cv.get("back_text_color", "dark")]), (x, y, w, h), 17, f"{name}, back text", 11, 1.45, 0.7)
        c.showPage()
        c.save()

    def build(self, only):
        self.out.mkdir(parents=True, exist_ok=True)
        stories = {}
        for lang, file in self.cfg["stories"].items():
            s = stories[lang] = read_story(self.base / file)
            numbers = sorted(int(m[1]) for k in s if (m := re.fullmatch(r"scene (\d+)", k)))
            if numbers != list(range(1, len(self.scenes) + 1)):
                errors.append(f"{file}: scenes are {numbers}, but book.json has {len(self.scenes)}")
        self.story_errors = bool(errors)
        editions = self.cfg.get("editions") or {lang: [lang] for lang in stories}
        if only and only not in editions:
            sys.exit(f"Unknown edition '{only}'. Choose from: {', '.join(editions)}")
        for name, langs in editions.items():
            if only and name != only:
                continue
            chosen = [stories[l] for l in langs]
            tag = f"{self.cfg.get('slug', 'book')}-{name.upper()}"
            suffix = "-DRAFT" if self.draft else ""
            before = len(errors)
            made = [self.out / f"{tag}-interior{suffix}.pdf", self.out / f"{tag}-cover{suffix}.pdf"]
            self.interior(made[0], chosen)
            self.cover(made[1], chosen)
            if not self.draft:
                # A file with problems never keeps the name of a final file.
                old = [m.with_name(m.stem + "-DRAFT.pdf") for m in made]
                if len(errors) > before or self.story_errors:
                    made = [m.replace(o) for m, o in zip(made, old)]
                else:
                    for o in old:
                        o.unlink(missing_ok=True)
            for m in made:
                print(f"  {m} ({m.stat().st_size / 1e6:.1f} MB)")
        print(f"Interior: {self.pages} pages of {self.pw:.3f} x {self.ph:.3f} in. Cover: {self.cw:.3f} x {self.ph:.3f} in (spine {self.spine:.3f}).")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("config", type=Path)
    p.add_argument("--edition")
    p.add_argument("--draft", action="store_true")
    a = p.parse_args()
    Book(a.config, a.draft).build(a.edition)
    for title, items in (("CHECK", warnings), ("FIX", errors)):
        for m in dict.fromkeys(items):
            print(f"{title}: {m}")
    if errors:
        sys.exit("Not ready to print: fix the lines above and build again.")
    print("Draft built. Don't upload it." if a.draft else "Ready for the KDP previewer.")


if __name__ == "__main__":
    main()
