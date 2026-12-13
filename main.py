#!/usr/bin/env python3
"""The Cat Is Innocent — one frame, one clue, no caption.

Draws a flat geometric poster with PIL shapes only (deterministic, no assets).
Final scene writes output/entry.png (1024x1024). Two developed concepts can be
sketched with --sketch a (paint-trail loaf) or --sketch b (toilet-paper veil).
"""
import argparse
import math
import os

from PIL import Image, ImageDraw

S = 1024  # canvas edge, px

# palette
CREAM = (250, 243, 226)
INK = (38, 36, 48)        # near-black cat
INK_SOFT = (62, 58, 78)
TEAL = (0, 168, 168)      # paint
TEAL_DARK = (0, 128, 134)
PINK = (244, 150, 160)
ORANGE = (240, 140, 60)
ORANGE_DARK = (205, 105, 38)
ROOM = (23, 94, 104)      # deep teal room
ROOM_FLOOR = (16, 70, 80)
WHITE = (252, 252, 250)
GREY = (205, 208, 210)


def pawprint(size, color):
    """One pawprint on a transparent tile: big pad + four toe beans."""
    t = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(t)
    u = size / 100.0
    # main pad
    d.ellipse([22 * u, 46 * u, 78 * u, 92 * u], fill=color + (255,))
    # toes, fanned
    for cx, cy, r in [(14, 40, 11), (36, 24, 12), (62, 24, 12), (85, 40, 11)]:
        d.ellipse([(cx - r) * u, (cy - r * 1.25) * u,
                   (cx + r) * u, (cy + r * 1.25) * u], fill=color + (255,))
    return t


def stamp(img, tile, cx, cy, angle):
    r = tile.rotate(angle, expand=True, resample=Image.BICUBIC)
    img.paste(r, (int(cx - r.width / 2), int(cy - r.height / 2)), r)


def closed_eye(d, cx, cy, w, color, width=9):
    """Serene closed eye: a shallow downward arc."""
    d.arc([cx - w, cy - w * 0.62, cx + w, cy + w * 0.62],
          start=15, end=165, fill=color, width=width)


def cat_face(d, cx, cy, r, fur, muzzle, line):
    """Round head, triangle ears, closed eyes, tiny nose, whiskers."""
    # ears
    for sgn in (-1, 1):
        ex = cx + sgn * r * 0.62
        d.polygon([(ex - r * 0.34, cy - r * 0.55),
                   (ex + sgn * r * 0.10, cy - r * 1.28),
                   (ex + r * 0.42, cy - r * 0.42)], fill=fur)
        d.polygon([(ex - r * 0.16, cy - r * 0.60),
                   (ex + sgn * r * 0.06, cy - r * 1.05),
                   (ex + r * 0.24, cy - r * 0.50)], fill=PINK)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fur)
    # muzzle patch
    d.ellipse([cx - r * 0.46, cy + r * 0.18, cx + r * 0.46, cy + r * 0.86],
              fill=muzzle)
    closed_eye(d, cx - r * 0.42, cy - r * 0.05, r * 0.20, line, width=max(6, int(r * 0.07)))
    closed_eye(d, cx + r * 0.42, cy - r * 0.05, r * 0.20, line, width=max(6, int(r * 0.07)))
    # nose + calm mouth
    d.polygon([(cx - r * 0.11, cy + r * 0.34), (cx + r * 0.11, cy + r * 0.34),
               (cx, cy + r * 0.50)], fill=PINK)
    d.arc([cx - r * 0.20, cy + r * 0.40, cx, cy + r * 0.66],
          start=20, end=160, fill=line, width=max(5, int(r * 0.05)))
    d.arc([cx, cy + r * 0.40, cx + r * 0.20, cy + r * 0.66],
          start=20, end=160, fill=line, width=max(5, int(r * 0.05)))
    # whiskers
    for sgn in (-1, 1):
        for i, dy in enumerate((-0.02, 0.16, 0.34)):
            y0 = cy + r * (0.30 + dy * 0.5)
            d.line([cx + sgn * r * 0.55, y0,
                    cx + sgn * r * 1.28, y0 + r * (dy - 0.16)],
                   fill=line, width=max(4, int(r * 0.035)))


def scene_a():
    """The Loaf Alibi: paint pawprints vanish under a perfect loaf."""
    img = Image.new("RGB", (S, S), CREAM)
    d = ImageDraw.Draw(img)
    # floor band + rug ellipse
    d.rectangle([0, 760, S, S], fill=(238, 222, 192))
    d.ellipse([90, 700, 934, 940], fill=(232, 205, 168))

    # tipped paint tin, top-left, mouth toward the trail
    tin = Image.new("RGBA", (340, 260), (0, 0, 0, 0))
    td = ImageDraw.Draw(tin)
    td.rounded_rectangle([60, 40, 300, 220], radius=18, fill=(210, 214, 218, 255))
    td.rectangle([60, 96, 300, 164], fill=TEAL + (255,))          # label stripe
    td.ellipse([268, 40, 332, 220], fill=(170, 176, 182, 255))    # rim
    td.ellipse([282, 58, 326, 202], fill=TEAL_DARK + (255,))      # paint inside
    stamp(img, tin, 215, 205, -24)
    d = ImageDraw.Draw(img)
    # spill puddle under the tin mouth
    d.ellipse([300, 268, 520, 352], fill=TEAL)
    d.ellipse([452, 322, 540, 366], fill=TEAL)

    # pawprint trail: from puddle, arcing right and down, ending under loaf
    trail = [(470, 430, -30), (610, 400, 18), (735, 470, 55),
             (800, 600, 95), (745, 725, 140), (620, 800, 175)]
    for x, y, a in trail:
        stamp(img, pawprint(150, TEAL), x, y, a)
    d = ImageDraw.Draw(img)

    # loaf cat, centre-left, paws tucked away (that is the alibi)
    cx, cy = 430, 640
    d.ellipse([cx - 285, cy + 118, cx + 285, cy + 178], fill=(214, 186, 146))  # shadow
    # tail curled round the front
    d.arc([cx - 300, cy - 30, cx + 300, cy + 190], start=8, end=172,
          fill=INK, width=52)
    # body: one calm loaf
    d.rounded_rectangle([cx - 272, cy - 120, cx + 272, cy + 150],
                        radius=150, fill=INK)
    # chest patch
    d.ellipse([cx - 92, cy + 18, cx + 92, cy + 152], fill=CREAM)
    # back stripes, subtle
    for i, dx in enumerate((-170, -95, 95, 170)):
        d.arc([cx + dx - 42, cy - 128, cx + dx + 42, cy - 30],
              start=200, end=340, fill=INK_SOFT, width=16)
    cat_face(d, cx, cy - 150, 148, INK, CREAM, CREAM)
    return img


def scene_b():
    """The Veil of Innocence: toilet-paper river, sheet worn over the ears.

    Chosen over the paint-trail loaf after a 128px thumbnail test: the white
    roll + sheet river + veiled cat read instantly, pawprints blob out.
    """
    img = Image.new("RGB", (S, S), ROOM)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 770, S, S], fill=ROOM_FLOOR)
    # soft halo behind the cat: poster focus, nothing to decode
    d.ellipse([430, 60, 1010, 640], fill=(30, 112, 122))

    # unrolled sheet: a white river zig-zagging from roll to cat
    river = [(185, 620), (375, 520), (340, 685), (545, 600),
             (520, 765), (690, 705), (735, 830)]
    d.line(river, fill=WHITE, width=126, joint="curve")
    for x, y in river:
        d.ellipse([x - 63, y - 63, x + 63, y + 63], fill=WHITE)
    # perforation dots down the middle of the sheet
    for (x1, y1), (x2, y2) in zip(river, river[1:]):
        steps = max(2, int(math.hypot(x2 - x1, y2 - y1) / 46))
        for i in range(1, steps):
            px = x1 + (x2 - x1) * i / steps
            py = y1 + (y2 - y1) * i / steps
            d.ellipse([px - 6, py - 6, px + 6, py + 6], fill=GREY)

    # the roll itself, mostly spent, cardboard core showing
    d.rounded_rectangle([48, 452, 222, 678], radius=30, fill=WHITE)
    d.ellipse([48, 420, 222, 500], fill=WHITE)
    d.ellipse([92, 436, 178, 484], fill=(196, 160, 110))
    d.ellipse([112, 446, 158, 474], fill=(160, 124, 80))
    d.arc([60, 470, 210, 540], start=20, end=160, fill=GREY, width=7)

    # sitting orange cat, right side, perfectly prim, paws together
    cx, base = 730, 918
    d.ellipse([cx - 225, base - 36, cx + 225, base + 34], fill=(12, 56, 64))
    d.arc([cx - 252, base - 205, cx + 252, base + 16], start=8, end=172,
          fill=ORANGE_DARK, width=50)                       # tail round front
    d.polygon([(cx - 182, base), (cx - 118, base - 360),
               (cx + 118, base - 360), (cx + 182, base)], fill=ORANGE)
    d.ellipse([cx - 182, base - 150, cx + 182, base + 8], fill=ORANGE)
    d.ellipse([cx - 128, base - 415, cx + 128, base - 265], fill=ORANGE)  # shoulders
    d.ellipse([cx - 60, base - 310, cx + 60, base - 4], fill=CREAM)       # chest
    for sgn in (-1, 1):                                     # front legs + paws
        d.rounded_rectangle([cx + sgn * 66 - 32, base - 225,
                             cx + sgn * 66 + 32, base - 10], radius=30, fill=ORANGE)
        d.ellipse([cx + sgn * 66 - 46, base - 50, cx + sgn * 66 + 46, base + 4],
                  fill=ORANGE)
        for t in (-16, 16):                                  # toe lines
            d.line([cx + sgn * 66 + t, base - 34, cx + sgn * 66 + t, base - 8],
                   fill=ORANGE_DARK, width=6)
    cat_face(d, cx, base - 492, 150, ORANGE, CREAM, INK)

    # sheet end tucked under the front paws: the trail terminates at the cat
    d.rounded_rectangle([cx - 205, base - 26, cx + 150, base + 26],
                        radius=24, fill=WHITE)
    for px in range(cx - 160, cx + 120, 46):
        d.ellipse([px - 6, base - 6, px + 6, base + 6], fill=GREY)
    for sgn in (-1, 1):                                     # paws back on top
        d.ellipse([cx + sgn * 66 - 46, base - 50, cx + sgn * 66 + 46, base + 4],
                  fill=ORANGE)
        for t in (-16, 16):
            d.line([cx + sgn * 66 + t, base - 34, cx + sgn * 66 + t, base - 8],
                   fill=ORANGE_DARK, width=6)

    # the veil: one sheet draped over the ears, long sides, wavy hem,
    # perforation line across it; one ear tip escapes at the side
    top = base - 492 - 208
    # bonnet shape: long side flaps, centre hem lifted clear of the eyes
    veil = [(cx - 196, top + 310), (cx - 190, top + 90), (cx - 120, top + 18),
            (cx - 40, top - 8), (cx + 70, top - 8), (cx + 150, top + 26),
            (cx + 192, top + 110), (cx + 196, top + 330),
            (cx + 142, top + 262), (cx + 88, top + 196), (cx + 30, top + 168),
            (cx - 30, top + 196), (cx - 88, top + 168), (cx - 142, top + 262)]
    d.polygon(veil, fill=WHITE)
    for px in range(cx - 150, cx + 160, 44):                # perforations
        d.ellipse([px - 6, top + 118, px + 6, top + 130], fill=GREY)
    # escaped ear tip, poking out under the veil's left flap
    d.polygon([(cx - 192, top + 292), (cx - 242, top + 214),
               (cx - 166, top + 232)], fill=ORANGE)
    d.polygon([(cx - 188, top + 276), (cx - 220, top + 226),
               (cx - 174, top + 240)], fill=PINK)
    return img


SCENES = {"a": scene_a, "b": scene_b}
FINAL = "b"  # chosen after sketch review; see CONCEPTS.md


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sketch", choices=["a", "b"], help="render a concept sketch")
    ap.add_argument("--out", default=None, help="output PNG path")
    args = ap.parse_args()

    img = SCENES[args.sketch or FINAL]()
    out = args.out or os.path.join("output", "entry.png")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    img.save(out, "PNG", optimize=True)
    print(f"wrote {out} {img.width}x{img.height} {os.path.getsize(out)} bytes")


if __name__ == "__main__":
    main()
