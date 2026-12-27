#!/usr/bin/env python3
"""Enlarge approved art for print while keeping the detail.

Usage: python upscale.py art/approved art/print [--width 5250] [--model file.pth] [--simple]

Uses Real-ESRGAN (needs: pip install torch torchvision spandrel). The model is
downloaded once from its official GitHub release. --simple uses a plain resize
instead: it needs nothing extra but looks softer in print.
"""
import argparse
import hashlib
import sys
import time
import urllib.request
from pathlib import Path

import numpy as np
from PIL import Image, ImageOps

URL = "https://github.com/xinntao/Real-ESRGAN/releases/download/v0.2.5.0/realesr-general-x4v3.pth"
SHA256 = "8dc7edb9ac80ccdc30c3a5dca6616509367f05fbc184ad95b731f05bece96292"
CACHE = Path.home() / ".cache" / "bilingual-picture-book" / "realesr-general-x4v3.pth"
TILE, PAD = 448, 16


def get_model(path):
    import torch
    from spandrel import ModelLoader

    if path is None:
        path = CACHE
        if not path.exists():
            print("Downloading the upscaling model (about 5 MB)...")
            path.parent.mkdir(parents=True, exist_ok=True)
            data = urllib.request.urlopen(URL, timeout=120).read()
            if hashlib.sha256(data).hexdigest() != SHA256:
                sys.exit("The downloaded model doesn't match the expected file. Nothing was saved.")
            path.write_bytes(data)
    device = "cuda" if torch.cuda.is_available() else "mps" if torch.backends.mps.is_available() else "cpu"
    return ModelLoader(device).load_from_file(str(path)).eval(), device


def enlarge(image, model, device):
    import torch

    a = np.asarray(image)
    h, w, _ = a.shape
    out = np.zeros((h * 4, w * 4, 3), np.uint8)
    for y in range(0, h, TILE):
        for x in range(0, w, TILE):
            y0, x0 = max(0, y - PAD), max(0, x - PAD)
            y1, x1 = min(h, y + TILE + PAD), min(w, x + TILE + PAD)
            t = torch.from_numpy(a[y0:y1, x0:x1].copy()).permute(2, 0, 1)[None].float().to(device) / 255
            with torch.inference_mode():
                r = model(t)[0].clamp(0, 1).permute(1, 2, 0).cpu().numpy()
            r = (r * 255 + 0.5).astype(np.uint8)
            ye, xe = min(h, y + TILE), min(w, x + TILE)
            out[y * 4:ye * 4, x * 4:xe * 4] = r[(y - y0) * 4:(ye - y0) * 4, (x - x0) * 4:(xe - x0) * 4]
    return Image.fromarray(out)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("source", type=Path)
    p.add_argument("target", type=Path)
    p.add_argument("--width", type=int, default=5250, help="final width in pixels (default 5250)")
    p.add_argument("--model", type=Path)
    p.add_argument("--simple", action="store_true")
    a = p.parse_args()
    files = sorted(f for f in a.source.iterdir() if f.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp"})
    if not files:
        sys.exit(f"No images in {a.source}")
    a.target.mkdir(parents=True, exist_ok=True)
    model = device = None
    if not a.simple:
        try:
            model, device = get_model(a.model)
        except ImportError:
            sys.exit("Missing packages. Run: pip install torch torchvision spandrel\nOr add --simple for a plain, softer resize.")
    for f in files:
        out = a.target / (f.stem + ".jpg")
        if out.exists() and out.stat().st_mtime > f.stat().st_mtime:
            print(f"{f.name}: already done")
            continue
        start = time.time()
        image = ImageOps.exif_transpose(Image.open(f)).convert("RGB")
        size = image.size
        if image.width < a.width and model is not None:
            image = enlarge(image, model, device)
        image = image.resize((a.width, round(image.height * a.width / image.width)), Image.LANCZOS)
        image.save(out, quality=95, subsampling=0, dpi=(300, 300))
        print(f"{f.name}: {size[0]}x{size[1]} -> {image.width}x{image.height} ({time.time() - start:.0f}s)", flush=True)


if __name__ == "__main__":
    main()
