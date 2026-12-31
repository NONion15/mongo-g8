#!/usr/bin/env python3
"""
Adds clean, student-style red highlight boxes and short callout labels to
our genuine local terminal screenshots so key outputs stand out clearly
in the assignment documentation.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

SHOTS = Path(__file__).resolve().parent / "screenshots"
ANNOT = SHOTS / "annotated"
ANNOT.mkdir(exist_ok=True)

RED = (220, 38, 38)
WHITE = (255, 255, 255)


def get_font(size=18):
    for p in [
        "/usr/share/fonts/TTF/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/liberation/LiberationSans-Bold.ttf",
    ]:
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def add_callout(draw, box, label, label_pos="top-right", font=None):
    x1, y1, x2, y2 = box
    draw.rectangle([x1, y1, x2, y2], outline=RED, width=4)
    if not label:
        return
    font = font or get_font(18)
    tb = draw.textbbox((0, 0), label, font=font)
    tw, th = tb[2] - tb[0], tb[3] - tb[1]
    pad_x, pad_y = 10, 5
    bw, bh = tw + 2 * pad_x, th + 2 * pad_y

    if label_pos == "top-right":
        lx = max(8, x2 - bw)
        ly = max(8, y1 - bh - 6)
    elif label_pos == "bottom-right":
        lx = max(8, x2 - bw)
        ly = y2 + 6
    elif label_pos == "right":
        lx = x2 + 10
        ly = y1 + max(0, (y2 - y1 - bh) // 2)
    else:
        lx = x1
        ly = max(8, y1 - bh - 6)

    draw.rounded_rectangle([lx, ly, lx + bw, ly + bh], radius=5, fill=RED)
    draw.text((lx + pad_x, ly + pad_y - 1), label, fill=WHITE, font=font)


def annotate(filename, callouts):
    src = SHOTS / filename
    if not src.exists():
        print(f"Skip missing: {src}")
        return
    img = Image.open(src).convert("RGB")
    draw = ImageDraw.Draw(img)
    font = get_font(18)
    w, h = img.size
    for rel_box, label, pos in callouts:
        box = (
            int(rel_box[0] * w),
            int(rel_box[1] * h),
            int(rel_box[2] * w),
            int(rel_box[3] * h),
        )
        add_callout(draw, box, label, pos, font)
    out = ANNOT / filename
    img.save(out)
    print(f"Annotated {out.name} ({w}x{h})")


def main():
    # Coordinates tuned carefully to our 1229x790 Alacritty captures
    annotate("01_version_check.png", [
        ((0.01, 0.01, 0.34, 0.07), "1. MongoDB Community Server v9.0.9", "right"),
        ((0.01, 0.49, 0.36, 0.55), "2. Python Client Driver Verified", "right"),
    ])
    annotate("02_config_setup.png", [
        ((0.01, 0.45, 0.72, 0.89), "mongod.conf: dbPath, logPath & port 27017", "top-right"),
    ])
    annotate("03_server_start.png", [
        ((0.01, 0.01, 0.82, 0.06), "1. mongod Running in Background", "bottom-right"),
        ((0.01, 0.46, 0.84, 0.52), "2. Listening on 127.0.0.1:27017", "top-right"),
    ])
    annotate("04_mongosh_connect.png", [
        ((0.01, 0.01, 0.72, 0.35), "Connected + Ping { ok: 1.0 } Verified", "bottom-right"),
    ])
    annotate("05_db_and_collections.png", [
        ((0.01, 0.05, 0.68, 0.16), "1. Five Records Inserted per Collection", "right"),
        ((0.01, 0.19, 0.76, 0.32), "2. All 3 Collections Verified (Count = 5)", "bottom-right"),
    ])
    annotate("06_crud_create.png", [
        ((0.01, 0.05, 0.45, 0.20), "1. insertOne() Acknowledged (M006)", "right"),
        ((0.01, 0.22, 0.62, 0.56), "2. New Document Verified in Database", "right"),
    ])
    annotate("07_crud_read.png", [
        ((0.01, 0.01, 0.78, 0.48), "Filtered Results: Roads in Poor Condition", "top-right"),
        ((0.01, 0.50, 0.78, 0.92), "Filtered Results: Cost > $15,000 ($gt)", "top-right"),
    ])
    annotate("08_crud_update.png", [
        ((0.01, 0.05, 0.48, 0.24), "1. matchedCount: 1, modifiedCount: 1", "right"),
        ((0.01, 0.27, 0.62, 0.62), "2. Updated status & cost_usd Confirmed", "right"),
    ])
    annotate("09_crud_delete.png", [
        ((0.01, 0.05, 0.45, 0.19), "1. deletedCount: 1 (M006 Removed)", "right"),
        ((0.01, 0.21, 0.66, 0.37), "2. findOne() = null & Count Back to 5", "bottom-right"),
    ])
    annotate("10_extra_lookup.png", [
        ((0.02, 0.58, 0.55, 0.88), "$lookup Joined road_details Array", "right"),
    ])
    annotate("11_extra_ops.png", [
        ((0.01, 0.34, 0.50, 0.85), "createIndex() & getIndexes() Output", "right"),
    ])


if __name__ == "__main__":
    main()
