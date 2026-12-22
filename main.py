#!/usr/bin/env python3
"""One image: a cat working the night shift at a convenience store.

Three original candidates drafted for this final polish:
  1. Ladder restock -- the cat on a step-ladder shelving milk cartons under
     a crescent-moon window, one carton labelled with a fish. Sweet, but
     the joke needs a second look and the ladder fights the silhouette.
  2. Mop duty -- the cat mopping a spilled soda lake while a tiny mouse
     surfs the puddle on a cracker. Funny motion, but a mop is a thin
     diagonal that vanishes at thumbnail size.
  3. Security desk -- the cat on CCTV duty, deadpan, while every monitor
     shows mice raiding the store; the logbook reads "ALL QUIET" and the
     caption lands the lie: "NOTHING TO REPORT." Biggest silhouette,
     clearest twist, one readable sentence. CHOSEN.

The scene is drawn deterministically with PIL at 2x supersampling and
downscaled to a single 1024x1024 PNG. No external assets; the only font
dependency is a bold sans, searched in a few standard locations with a
built-in fallback.
"""

import os

from PIL import Image, ImageDraw, ImageFont

S = 2  # supersampling factor
W = H = 1024

NAVY = (11, 24, 44)
WALL = (20, 46, 70)
WALL_D = (15, 35, 56)
TEAL = (22, 138, 138)
TEAL_D = (14, 96, 104)
PINK = (255, 96, 142)
CREAM = (255, 240, 205)
PAPER = (252, 246, 226)
INK = (16, 22, 36)
CAT = (243, 148, 56)
CAT_D = (198, 99, 32)
CAT_L = (255, 190, 110)
GREY = (150, 158, 172)
GREY_D = (105, 114, 130)
SCREEN = (168, 224, 205)
SCREEN_D = (120, 196, 178)
RED = (235, 64, 64)
YELLOW = (250, 200, 60)
WOOD = (92, 58, 40)
WOOD_D = (70, 42, 28)


def font(size):
    for path in (
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
        "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf",
    ):
        if os.path.exists(path):
            return ImageFont.truetype(path, size * S)
    return ImageFont.load_default(size=size * S)


def sc(box):
    return tuple(v * S for v in box)


def text(d, xy, s, size, fill, anchor="mm"):
    d.text((xy[0] * S, xy[1] * S), s, font=font(size), fill=fill, anchor=anchor)


def rrect(d, box, rad, **kw):
    d.rounded_rectangle(sc(box), radius=rad * S, **kw)


def ell(d, box, **kw):
    d.ellipse(sc(box), **kw)


def line(d, pts, fill, width=4):
    d.line([(x * S, y * S) for x, y in pts], fill=fill, width=width * S,
           joint="curve")


def poly(d, pts, **kw):
    d.polygon([(x * S, y * S) for x, y in pts], **kw)


def mouse(d, cx, cy, s=1.0, flip=1):
    """A small grey mouse silhouette centred near (cx, cy); s ~ body radius."""
    # tail
    line(d, [(cx - flip * 34 * s, cy + 8 * s),
             (cx - flip * 58 * s, cy + 2 * s),
             (cx - flip * 70 * s, cy - 16 * s)], PINK, max(2, int(4 * s)))
    ell(d, (cx - 38 * s, cy - 22 * s, cx + 30 * s, cy + 24 * s), fill=GREY)
    hx = cx + flip * 34 * s
    ell(d, (hx - 20 * s, cy - 24 * s, hx + 20 * s, cy + 16 * s), fill=GREY)
    ell(d, (hx - flip * 16 * s - 11 * s, cy - 38 * s,
            hx - flip * 16 * s + 11 * s, cy - 16 * s), fill=GREY_D)
    ell(d, (hx - flip * 16 * s - 6 * s, cy - 33 * s,
            hx - flip * 16 * s + 6 * s, cy - 21 * s), fill=PINK)
    ex = hx + flip * 8 * s
    ell(d, (ex - 3.5 * s, cy - 10 * s, ex + 3.5 * s, cy - 3 * s), fill=INK)
    nx = hx + flip * 20 * s
    ell(d, (nx - 4 * s, cy - 2 * s, nx + 4 * s, cy + 6 * s), fill=PINK)
    # feet
    ell(d, (cx - 26 * s, cy + 18 * s, cx - 4 * s, cy + 28 * s), fill=GREY_D)
    ell(d, (cx + 8 * s, cy + 18 * s, cx + 30 * s, cy + 28 * s), fill=GREY_D)


def monitor(d, x, y, label, scene):
    w, h = 212, 176
    rrect(d, (x, y, x + w, y + h), 14, fill=INK)
    rrect(d, (x + 10, y + 10, x + w - 10, y + h - 30), 8, fill=SCREEN)
    # scanlines
    for i in range(5):
        yy = y + 30 + i * 26
        line(d, [(x + 14, yy), (x + w - 14, yy)], SCREEN_D, 2)
    # floor line
    line(d, [(x + 12, y + h - 52), (x + w - 12, y + h - 52)], TEAL_D, 3)
    cx, cy = x + w // 2, y + 92
    if scene == "cheese":
        mouse(d, cx - 38, cy + 8, 0.95, flip=-1)
        poly(d, [(cx + 16, cy + 36), (cx + 94, cy + 36), (cx + 94, cy - 34)],
             fill=YELLOW)
        for hx, hy, r in ((cx + 74, cy + 16, 9), (cx + 56, cy + 24, 6),
                          (cx + 82, cy - 2, 6)):
            ell(d, (hx - r, hy - r, hx + r, hy + r), fill=(232, 172, 40))
    elif scene == "cart":
        # shopping cart
        poly(d, [(cx - 62, cy - 6), (cx + 66, cy - 6), (cx + 50, cy + 38),
                 (cx - 46, cy + 38)], outline=TEAL_D, width=5 * S)
        for i in range(4):
            xx = cx - 44 + i * 30
            line(d, [(xx, cy - 4), (xx - 4, cy + 36)], TEAL_D, 3)
        line(d, [(cx - 56, cy + 16), (cx + 58, cy + 16)], TEAL_D, 3)
        line(d, [(cx - 62, cy - 6), (cx - 84, cy - 18)], TEAL_D, 5)
        for wx in (cx - 34, cx + 38):
            ell(d, (wx - 10, cy + 40, wx + 10, cy + 60), fill=INK)
        mouse(d, cx + 2, cy - 26, 0.9)
        ell(d, (cx - 52, cy - 34, cx - 18, cy - 4), fill=PINK)  # snack ball
    elif scene == "soda":
        # giant soda cup
        poly(d, [(cx + 18, cy - 34), (cx + 78, cy - 34), (cx + 68, cy + 44),
                 (cx + 28, cy + 44)], fill=(240, 84, 84))
        rrect(d, (cx + 12, cy - 44, cx + 84, cy - 30), 5, fill=PAPER)
        line(d, [(cx + 58, cy - 42), (cx + 82, cy - 78)], PINK, 7)
        ell(d, (cx + 34, cy - 16, cx + 62, cy + 12), fill=PAPER)
        mouse(d, cx - 44, cy + 16, 0.95)
        line(d, [(cx - 8, cy + 2), (cx + 22, cy - 26)], GREY_D, 5)  # reaching paw
    else:  # donut nap
        ell(d, (cx - 66, cy - 30, cx + 66, cy + 46), fill=(222, 158, 92))
        ell(d, (cx - 58, cy - 36, cx + 58, cy + 34), fill=PINK)
        ell(d, (cx - 22, cy - 14, cx + 22, cy + 20), fill=SCREEN)
        for sx, sy in ((-40, -18), (-14, -26), (26, -20), (42, 2), (-46, 8),
                       (8, 24), (-30, 20)):
            line(d, [(cx + sx, cy + sy), (cx + sx + 9, cy + sy - 5)],
                 CREAM, 4)
        mouse(d, cx - 6, cy - 34, 0.8)
        text(d, (cx + 48, cy - 50), "z", 30, TEAL_D)
        text(d, (cx + 66, cy - 70), "z", 22, TEAL_D)
    text(d, (x + 16, y + h - 15), label, 19, CREAM, anchor="lm")
    ell(d, (x + w - 32, y + 18, x + w - 18, y + 32), fill=RED)


def draw():
    img = Image.new("RGB", (W * S, H * S), WALL)
    d = ImageDraw.Draw(img)
    # wall panels + fridge glow strips behind the monitors
    for x in range(0, W, 128):
        line(d, [(x, 140), (x, 800)], WALL_D, 3)
    rrect(d, (528, 146, 996, 596), 18, fill=(26, 62, 88))

    # ---- top sign -----------------------------------------------------
    rrect(d, (32, 26, 992, 122), 20, fill=NAVY, outline=PINK, width=4 * S)
    ell(d, (58, 46, 106, 94), fill=YELLOW)
    ell(d, (76, 40, 118, 88), fill=NAVY)  # crescent bite
    text(d, (128, 74), "MOON MART", 54, CREAM, anchor="lm")
    text(d, (966, 74), "OPEN 24 HRS", 40, PINK, anchor="rm")

    # ---- monitors (right) ---------------------------------------------
    monitor(d, 544, 162, "CAM 1 · SNACKS", "cheese")
    monitor(d, 772, 162, "CAM 2 · AISLE 3", "cart")
    monitor(d, 544, 356, "CAM 3 · DRINKS", "soda")
    monitor(d, 772, 356, "CAM 4 · BAKERY", "donut")

    # ---- the cat (left, huge) -----------------------------------------
    # tail curling up beside the body
    poly(d, [(150, 810), (62, 740), (44, 622), (78, 528), (104, 520),
             (84, 624), (96, 726), (168, 782)], fill=CAT)
    poly(d, [(78, 528), (104, 520), (96, 566), (72, 572)], fill=CAT_D)
    line(d, [(48, 668), (88, 656)], CAT_D, 12)
    line(d, [(58, 600), (96, 592)], CAT_D, 12)
    # uniform body
    poly(d, [(128, 830), (150, 600), (230, 548), (380, 548), (462, 600),
             (486, 830)], fill=TEAL)
    poly(d, [(252, 552), (306, 640), (360, 552), (330, 540), (282, 540)],
         fill=TEAL_D)  # collar V
    ell(d, (272, 560, 340, 640), fill=CAT_L)  # chest fur
    line(d, [(306, 640), (306, 830)], TEAL_D, 5)
    for by in (680, 730, 780):
        ell(d, (296, by - 9, 316, by + 9), fill=CREAM)
    # name tag
    rrect(d, (158, 648, 272, 690), 8, fill=PAPER)
    text(d, (215, 670), "BISCUIT", 22, INK)
    # pocket + pen
    rrect(d, (392, 660, 456, 724), 6, outline=TEAL_D, width=4 * S)
    line(d, [(424, 668), (424, 700)], PINK, 8)

    # ears
    poly(d, [(150, 330), (176, 176), (286, 262)], fill=CAT)
    poly(d, [(462, 330), (436, 176), (326, 262)], fill=CAT)
    poly(d, [(182, 306), (196, 216), (254, 268)], fill=PINK)
    poly(d, [(430, 306), (416, 216), (358, 268)], fill=PINK)
    # head
    ell(d, (118, 222, 494, 598), fill=CAT)
    # forehead stripes
    for sx in (252, 306, 360):
        line(d, [(sx, 238), (sx, 292)], CAT_D, 13)
    line(d, [(150, 392), (204, 404)], CAT_D, 11)
    line(d, [(462, 392), (408, 404)], CAT_D, 11)
    # cap
    d.pieslice(sc((150, 196, 462, 420)), start=180, end=360, fill=TEAL)
    rrect(d, (190, 300, 492, 338), 18, fill=TEAL_D)  # brim, toward monitors
    ell(d, (288, 204, 324, 240), fill=PINK)  # cap button
    text(d, (306, 262), "MM", 34, CREAM)
    # muzzle
    ell(d, (212, 446, 400, 576), fill=CAT_L)
    poly(d, [(282, 472), (330, 472), (306, 500)], fill=PINK)  # nose
    line(d, [(306, 500), (306, 522)], INK, 5)
    line(d, [(262, 534), (350, 534)], INK, 6)  # flat, unimpressed mouth
    # half-lidded eyes, pupils slid toward the monitors
    for ex in (222, 390):
        ell(d, (ex - 44, 372, ex + 44, 438), fill=PAPER)
        ell(d, (ex + 6, 386, ex + 38, 424), fill=INK)
        ell(d, (ex + 24, 392, ex + 34, 402), fill=PAPER)
        # heavy lid
        d.pieslice(sc((ex - 46, 362, ex + 46, 442)), start=180, end=360,
                   fill=CAT)
        line(d, [(ex - 46, 402), (ex + 46, 402)], CAT_D, 6)
    # whiskers
    for wy, tilt in ((486, -14), (510, 0), (534, 14)):
        line(d, [(206, wy), (96, wy + tilt)], CREAM, 4)
        line(d, [(406, wy), (516, wy + tilt)], CREAM, 4)

    # framed poster filling the wall under the monitors
    rrect(d, (606, 588, 926, 776), 12, fill=NAVY, outline=YELLOW, width=5 * S)
    ell(d, (716, 618, 816, 718), fill=CAT)
    poly(d, [(726, 648), (736, 606), (772, 634)], fill=CAT)
    poly(d, [(806, 648), (796, 606), (760, 634)], fill=CAT)
    ell(d, (742, 656, 758, 672), fill=INK)
    ell(d, (774, 656, 790, 672), fill=INK)
    poly(d, [(758, 680), (774, 680), (766, 692)], fill=PINK)
    line(d, [(748, 704), (784, 704)], INK, 4)
    text(d, (766, 736), "EMPLOYEE OF THE MONTH", 20, CREAM)
    text(d, (766, 762), "14 MONTHS RUNNING", 17, PINK)

    # ---- desk ----------------------------------------------------------
    rrect(d, (0, 798, 1024, 906), 0, fill=WOOD)
    rrect(d, (0, 798, 1024, 824), 0, fill=WOOD_D)
    # arm reaching to the logbook (paw itself drawn over the page below)
    line(d, [(452, 660), (548, 806)], TEAL, 64)
    # open logbook
    poly(d, [(300, 824), (512, 806), (512, 896), (300, 896)], fill=PAPER)
    poly(d, [(512, 806), (724, 824), (724, 896), (512, 896)], fill=PAPER)
    line(d, [(512, 806), (512, 896)], GREY, 4)
    text(d, (406, 842), "3:47 AM", 34, INK)
    text(d, (602, 840), "ALL QUIET", 31, TEAL_D)
    line(d, [(596, 862), (614, 880)], TEAL, 7)  # tick
    line(d, [(614, 880), (648, 848)], TEAL, 7)
    for ly in (866, 882):
        line(d, [(330, ly), (482, ly - 4)], GREY, 4)
    # paw + pen on top of the page, mid-tick
    ell(d, (704, 826, 782, 882), fill=CAT)
    for tx in (730, 752, 768):
        line(d, [(tx, 838), (tx, 860)], CAT_D, 5)
    line(d, [(752, 796), (702, 866)], PINK, 9)  # pen
    poly(d, [(702, 866), (694, 842), (714, 850)], fill=INK)
    # coffee mug + steam
    rrect(d, (54, 812, 142, 892), 10, fill=PINK)
    d.arc(sc((128, 828, 182, 878)), start=270, end=90, fill=PINK, width=10 * S)
    ell(d, (66, 818, 130, 840), fill=(84, 50, 30))
    for sx in (84, 114):
        line(d, [(sx, 798), (sx - 8, 778), (sx + 6, 758), (sx - 4, 738)],
             CREAM, 6)
    # a donut saved for later, far right of the desk
    ell(d, (836, 824, 934, 896), fill=(222, 158, 92))
    ell(d, (844, 820, 926, 884), fill=TEAL)
    ell(d, (868, 842, 902, 868), fill=WOOD)

    # ---- caption -------------------------------------------------------
    rrect(d, (0, 906, 1024, 1024), 0, fill=NAVY)
    text(d, (512, 966), "NOTHING TO REPORT.", 62, CREAM)

    return img.resize((W, H), Image.LANCZOS)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    img = draw()
    img.save(path, "PNG", optimize=True)
    print(f"wrote {path} {img.size[0]}x{img.size[1]}")


if __name__ == "__main__":
    main()
