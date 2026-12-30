"""Validate Codex v2 pet spritesheets and generate README preview assets.

Usage:
    python -I tools/gen_previews.py [--pet <id>] [--check]

Requires Pillow and NumPy (development tool only; build_release.py uses stdlib only).
"""
import argparse
import json
from pathlib import Path
import re
import struct
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
PETS_DIR = ROOT / 'pets'
IMAGES_DIR = ROOT / 'docs' / 'images'

CELL_W = 192
CELL_H = 208
COLS = 8
ROWS = 11
SHEET_W = CELL_W * COLS  # 1536
SHEET_H = CELL_H * ROWS  # 2288

ROW_SPECS = [
    ('idle', 6, [1680, 660, 660, 840, 840, 1920]),
    ('running-right', 8, [120, 120, 120, 120, 120, 120, 120, 220]),
    ('running-left', 8, [120, 120, 120, 120, 120, 120, 120, 220]),
    ('waving', 4, [140, 140, 140, 280]),
    ('jumping', 5, [140, 140, 140, 140, 280]),
    ('failed', 8, [140, 140, 140, 140, 140, 140, 140, 240]),
    ('waiting', 6, [150, 150, 150, 150, 150, 260]),
    ('running', 6, [120, 120, 120, 120, 120, 220]),
    ('review', 6, [150, 150, 150, 150, 150, 280]),
    ('look-9', 8, []),
    ('look-10', 8, []),
]

PREVIEW_ROWS = {
    'idle': 0,
    'jumping': 4,
    'running': 7,
    'review': 8,
}

ID_RE = re.compile(r'^[a-z0-9][a-z0-9-]{1,62}$')


def validate_pet(pet_dir: Path) -> tuple[dict, Image.Image]:
    manifest_path = pet_dir / 'pet.json'
    sheet_path = pet_dir / 'spritesheet.webp'
    if not manifest_path.is_file() or not sheet_path.is_file():
        raise ValueError(f'{pet_dir.name}: missing pet.json or spritesheet.webp')

    manifest = json.loads(manifest_path.read_text(encoding='utf-8'))
    pet_id = manifest.get('id')
    if not isinstance(pet_id, str) or not ID_RE.fullmatch(pet_id) or pet_id != pet_dir.name:
        raise ValueError(f'{pet_dir.name}: invalid or mismatched id ({pet_id!r})')
    if manifest.get('spriteVersionNumber') != 2 or manifest.get('spritesheetPath') != 'spritesheet.webp':
        raise ValueError(f'{pet_id}: invalid spriteVersionNumber or spritesheetPath')
    if not manifest.get('displayName') or not manifest.get('description'):
        raise ValueError(f'{pet_id}: displayName and description must be non-empty')

    raw = sheet_path.read_bytes()
    if len(raw) < 25 or raw[:4] != b'RIFF' or raw[8:16] != b'WEBPVP8L' or raw[20] != 0x2F:
        raise ValueError(f'{pet_id}: spritesheet.webp must be a static lossless VP8L WebP')
    if struct.unpack_from('<I', raw, 4)[0] + 8 != len(raw):
        raise ValueError(f'{pet_id}: invalid WebP RIFF container length')
    bits = struct.unpack_from('<I', raw, 21)[0]
    w, h = 1 + (bits & 0x3FFF), 1 + ((bits >> 14) & 0x3FFF)
    if (w, h) != (SHEET_W, SHEET_H):
        raise ValueError(f'{pet_id}: expected {SHEET_W}x{SHEET_H}, got {w}x{h}')

    img = Image.open(sheet_path).convert('RGBA')
    arr = np.array(img)
    active_count = 0
    empty_count = 0
    for r, (name, count, _) in enumerate(ROW_SPECS):
        for c in range(COLS):
            cell = arr[r * CELL_H : (r + 1) * CELL_H, c * CELL_W : (c + 1) * CELL_W]
            alpha = cell[:, :, 3]
            nonzero = int((alpha > 0).sum())
            if c < count:
                if nonzero < 200:
                    raise ValueError(f'{pet_id}: row {r} ({name}) col {c} appears empty ({nonzero} px)')
                active_count += 1
            else:
                if nonzero != 0:
                    raise ValueError(f'{pet_id}: row {r} ({name}) col {c} should be fully transparent ({nonzero} px)')
                empty_count += 1

    if (active_count, empty_count) != (73, 15):
        raise ValueError(f'{pet_id}: expected 73 active / 15 empty cells, got {active_count} / {empty_count}')
    return manifest, img


def build_contact_sheet(img: Image.Image, out_path: Path) -> None:
    label_w = 130
    pad_x = 16
    pad_y = 28
    top_margin = 20
    canvas_w = label_w + COLS * (CELL_W + pad_x) + pad_x
    canvas_h = top_margin + ROWS * (CELL_H + pad_y) + 16
    bg = Image.new('RGBA', (canvas_w, canvas_h), (242, 239, 247, 255))
    draw = ImageDraw.Draw(bg)
    try:
        font = ImageFont.truetype('arial.ttf', 15)
    except OSError:
        font = ImageFont.load_default()

    for r, (name, count, _) in enumerate(ROW_SPECS):
        y0 = top_margin + r * (CELL_H + pad_y)
        draw.text((16, y0 + CELL_H // 2 - 8), name, fill=(75, 65, 95, 255), font=font)
        for c in range(count):
            x0 = label_w + c * (CELL_W + pad_x)
            cell = img.crop((c * CELL_W, r * CELL_H, (c + 1) * CELL_W, (r + 1) * CELL_H))
            bg.alpha_composite(cell, (x0, y0))
            if r >= 9:
                deg = ((r - 9) * 8 + c) * 22.5
                caption = f'{deg:.1f} deg'
            else:
                caption = str(c)
            bbox = draw.textbbox((0, 0), caption, font=font)
            tw = bbox[2] - bbox[0]
            draw.text((x0 + (CELL_W - tw) // 2, y0 + CELL_H + 3), caption, fill=(95, 85, 115, 255), font=font)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    bg.convert('RGB').save(out_path, format='JPEG', quality=92, optimize=True)


def generate_previews(pet_id: str, img: Image.Image) -> None:
    out_dir = IMAGES_DIR / pet_id
    out_dir.mkdir(parents=True, exist_ok=True)
    for name, row_idx in PREVIEW_ROWS.items():
        _, count, durations = ROW_SPECS[row_idx]
        frames = [
            img.crop((c * CELL_W, row_idx * CELL_H, (c + 1) * CELL_W, (row_idx + 1) * CELL_H))
            for c in range(count)
        ]
        frames[0].save(
            out_dir / f'{name}.webp',
            format='WEBP',
            save_all=True,
            append_images=frames[1:],
            duration=durations,
            loop=0,
            lossless=True,
            method=6,
        )
    build_contact_sheet(img, out_dir / 'contact-sheet.jpg')


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--pet', help='Process only a specific pet id')
    parser.add_argument('--check', action='store_true', help='Validate only without writing preview files')
    args = parser.parse_args()

    pet_dirs = sorted(p for p in PETS_DIR.iterdir() if p.is_dir())
    if args.pet:
        pet_dirs = [p for p in pet_dirs if p.name == args.pet]
        if not pet_dirs:
            print(f'Pet not found: {args.pet}', file=sys.stderr)
            return 1

    for pet_dir in pet_dirs:
        manifest, img = validate_pet(pet_dir)
        print(f'[OK] {manifest["id"]} ({manifest["displayName"]}): 1536x2288 VP8L, 73 active + 15 empty frames')
        if not args.check:
            generate_previews(manifest['id'], img)
            print(f'     Generated previews in docs/images/{manifest["id"]}/')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
