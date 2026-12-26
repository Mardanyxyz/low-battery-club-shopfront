#!/usr/bin/env python3
"""Render LOW BATTERY CLUB No. 1% — a shopfront that is one upright battery.

Build-time only (Pillow). The committed shopfront.png is what main.py copies
out at grading time, so the sandbox needs no imaging library.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 600, 800
NAVY = (24, 32, 72)
INK = (16, 20, 48)
CREAM = (255, 243, 214)
YELLOW = (255, 196, 0)
CORAL = (255, 84, 72)
TEAL = (0, 191, 178)
PALE = (214, 226, 240)
WHITE = (255, 255, 255)

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(size):
    return ImageFont.truetype(BOLD, size)


def centred(draw, cx, cy, text, size, fill, spacing=0):
    f = font(size)
    if spacing:
        widths = [draw.textlength(ch, font=f) for ch in text]
        total = sum(widths) + spacing * (len(text) - 1)
        x = cx - total / 2
        for ch, w in zip(text, widths):
            draw.text((x, cy), ch, font=f, fill=fill, anchor="lm")
            x += w + spacing
        return
    draw.text((cx, cy), text, font=f, fill=fill, anchor="mm")


def bolt(draw, cx, cy, scale, fill, outline=None, width=6):
    pts = [(0.18, -1.0), (-0.42, 0.12), (-0.05, 0.12), (-0.20, 1.0),
           (0.46, -0.18), (0.06, -0.18)]
    poly = [(cx + x * scale, cy + y * scale) for x, y in pts]
    draw.polygon(poly, fill=fill, outline=outline, width=width if outline else 1)
    return poly


def sparkle(draw, cx, cy, r, fill):
    draw.polygon([(cx, cy - r), (cx + r * 0.28, cy - r * 0.28),
                  (cx + r, cy), (cx + r * 0.28, cy + r * 0.28),
                  (cx, cy + r), (cx - r * 0.28, cy + r * 0.28),
                  (cx - r, cy), (cx - r * 0.28, cy - r * 0.28)], fill=fill)


def main():
    img = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(img, "RGBA")

    # Night sky: vertical bands from indigo to teal-navy, plus sparkles.
    for y in range(0, 690):
        t = y / 690
        d.line([(0, y), (W, y)],
               fill=(int(24 + 10 * t), int(32 + 52 * t), int(72 + 58 * t)))
    for cx, cy, r in [(52, 70, 9), (540, 58, 11), (70, 210, 7), (532, 240, 8),
                      (44, 400, 8), (556, 430, 7), (120, 44, 6), (470, 120, 6)]:
        sparkle(d, cx, cy, r, (255, 230, 150, 220))
    for cx, cy in [(96, 120), (505, 170), (60, 300), (548, 340)]:
        d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=WHITE)

    # Pavement with slab joints and a kerb.
    d.rectangle([0, 690, W, H], fill=(112, 118, 140))
    d.rectangle([0, 690, W, 706], fill=(150, 156, 178))
    for x in range(0, W + 1, 100):
        d.line([(x, 706), (x - 24, H)], fill=(88, 94, 116), width=4)
    d.line([(0, 752), (W, 752)], fill=(88, 94, 116), width=4)
    # Warm pool of light spilling from the door.
    d.polygon([(248, 700), (352, 700), (398, 790), (202, 790)],
              fill=(255, 214, 110, 90))

    # Charging cable curling from the roof terminal down to a plug.
    cable = [(368, 118), (452, 96), (512, 150), (500, 240), (540, 330),
             (522, 470), (548, 590), (528, 676)]
    d.line(cable, fill=INK, width=13, joint="curve")
    d.line(cable, fill=CORAL, width=5, joint="curve")
    # Plug resting on the pavement, prongs up.
    d.rounded_rectangle([502, 656, 556, 700], 10, fill=INK)
    d.rectangle([514, 628, 524, 658], fill=(200, 208, 224))
    d.rectangle([536, 628, 546, 658], fill=(200, 208, 224))
    bolt(d, 529, 678, 15, YELLOW)

    # Battery terminal (the roof nub).
    d.rounded_rectangle([238, 92, 362, 150], 14, fill=(200, 208, 224),
                        outline=INK, width=7)
    d.rounded_rectangle([258, 104, 342, 126], 8, fill=WHITE)

    # The building: one upright battery.
    d.rounded_rectangle([88, 140, 512, 700], 34, fill=CREAM,
                        outline=INK, width=10)
    # Yellow side cheeks so the silhouette pops against the sky.
    d.rounded_rectangle([88, 140, 126, 700], 30, fill=YELLOW)
    d.rounded_rectangle([474, 140, 512, 700], 30, fill=YELLOW)
    d.rectangle([112, 140, 488, 168], fill=CREAM)
    d.rectangle([112, 672, 488, 700], fill=CREAM)
    d.rounded_rectangle([88, 140, 512, 700], 34, outline=INK, width=10)

    # Sign band.
    d.rounded_rectangle([118, 168, 482, 262], 20, fill=NAVY, outline=INK, width=6)
    centred(d, 300, 198, "LOW BATTERY", 40, WHITE)
    centred(d, 300, 238, "CLUB", 32, YELLOW, spacing=30)

    # Charge-bar windows: three empty, one last red bar at the bottom.
    for side_x in (140, 404):
        for i in range(4):
            y = 284 + i * 46
            fill = CORAL if i == 3 else PALE
            d.rounded_rectangle([side_x, y, side_x + 56, y + 38], 10,
                                fill=fill, outline=INK, width=5)
            if i < 3:
                d.line([(side_x + 10, y + 30), (side_x + 46, y + 8)],
                       fill=(168, 182, 204), width=4)
    # The last bar blinks: small rays around both red bars.
    for cx in (168, 432):
        for dx, dy in [(-42, 0), (42, 0), (-30, -30), (30, -30)]:
            d.line([(cx + dx * 0.7, 441 + dy * 0.7), (cx + dx, 441 + dy)],
                   fill=CORAL, width=5)

    # Giant bolt window in the middle: what the shop sells, at a glance.
    d.ellipse([218, 282, 382, 446], fill=(255, 236, 180), outline=INK, width=7)
    bolt(d, 300, 364, 74, CORAL, outline=INK, width=6)
    centred(d, 300, 480, "CHARGE FOR TIRED AIs", 24, NAVY)

    # Number plaque over the door.
    d.rounded_rectangle([212, 502, 388, 552], 25, fill=CORAL,
                        outline=INK, width=6)
    centred(d, 300, 528, "No. 1%", 38, WHITE)

    # Door with a bolt-shaped window and a round knob.
    d.rounded_rectangle([242, 562, 358, 700], 16, fill=TEAL, outline=INK, width=7)
    d.rounded_rectangle([262, 580, 338, 648], 12, fill=(255, 236, 180),
                        outline=INK, width=5)
    bolt(d, 300, 614, 27, CORAL, outline=INK, width=4)
    d.ellipse([332, 658, 348, 674], fill=YELLOW, outline=INK, width=3)

    # Shop windows either side of the door, plugs on display.
    for x in (132, 392):
        d.rounded_rectangle([x, 562, x + 76, 668], 12, fill=(190, 232, 240),
                            outline=INK, width=6)
        d.line([(x + 8, 652), (x + 40, 578)], fill=(255, 255, 255, 160), width=7)
        # A plug on a stand inside each window.
        cx = x + 38
        d.rounded_rectangle([cx - 17, 606, cx + 17, 640], 7, fill=NAVY)
        d.rectangle([cx - 12, 584, cx - 5, 608], fill=(120, 130, 152))
        d.rectangle([cx + 5, 584, cx + 12, 608], fill=(120, 130, 152))
        d.line([(cx, 640), (cx, 660)], fill=NAVY, width=5)

    img.save("shopfront.png", optimize=True)
    print("shopfront.png", img.size)


if __name__ == "__main__":
    main()
