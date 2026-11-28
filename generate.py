#!/usr/bin/env python3
"""Front page summing up Friday 27 November 2026 world news in one image.

Generator for the make.fun news-image-20261127 bounty.
Reads stories.json (researched, sourced stories dated 27 Nov 2026)
and draws a deterministic 1024x1024 PNG at assets/entry.png.
Run ahead of grading: python3 generate.py. The grader itself runs
main.py, which copies the stored picture to the output directory.
"""
import json
import os
import textwrap

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W = H = 1024

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"

NAVY = (13, 32, 64)
RED = (178, 24, 32)
CREAM = (250, 246, 236)
INK = (24, 22, 20)
GREY = (105, 100, 92)
GOLD = (214, 164, 32)
TEAL = (0, 110, 110)
SKY = (135, 190, 225)
NIGHT = (28, 38, 78)

BADGE_COLORS = {
    "CONFIRMED": (20, 120, 60),
    "OFFICIAL": (13, 32, 64),
    "REPORTED": (120, 90, 20),
    "CLAIM": (150, 60, 30),
    "FORECAST": (90, 60, 140),
    "ONGOING": (0, 110, 110),
}

REGION_COLORS = {
    "N America": (38, 92, 168), "S America": (46, 140, 90),
    "Europe": (200, 90, 30), "Africa": (160, 120, 30),
    "Middle East": (150, 40, 90), "S Asia": (190, 60, 50),
    "E Asia": (40, 140, 140), "SE Asia": (110, 160, 60),
    "Oceania": (90, 90, 170), "Global": (80, 80, 80),
    "C Asia": (140, 110, 160),
}


def font(path, size):
    return ImageFont.truetype(path, size)


def fit_font(draw, text, path, max_w, start):
    size = start
    while size > 8:
        f = font(path, size)
        if draw.textlength(text, font=f) <= max_w:
            return f
        size -= 2
    return font(path, 8)


def wrap(draw, text, f, max_w, max_lines=3):
    words = text.split()
    lines, cur = [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if draw.textlength(t, font=f) <= max_w or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w_
            if len(lines) >= max_lines:
                break
    if cur and len(lines) < max_lines:
        lines.append(cur)
    return lines[:max_lines]


def draw_lines(draw, x, y, lines, f, fill, leading):
    for ln in lines:
        draw.text((x, y), ln, font=f, fill=fill)
        y += leading
    return y


def scene(draw, box, kind, seed):
    """Tiny original drawn panel: simple shapes, no photos."""
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    # sky
    draw.rectangle(box, fill=SKY if kind not in ("night", "war") else NIGHT)
    # sun/moon
    sx = x0 + w - max(14, w // 6)
    draw.ellipse([sx - 9, y0 + 6, sx + 9, y0 + 24],
                 fill=(250, 210, 60) if kind not in ("night", "war") else (240, 235, 200))
    # ground
    draw.rectangle([x0, y1 - h // 5, x1, y1], fill=(70, 60, 50))
    if kind == "city" or kind == "night" or kind == "war":
        bw = max(10, w // 7)
        for i in range(5):
            bh = h // 3 + ((seed * (i + 3)) % max(6, h // 3))
            bx = x0 + 6 + i * (bw + 4)
            draw.rectangle([bx, y1 - h // 5 - bh, bx + bw, y1 - h // 5],
                           fill=(40, 45, 70) if kind != "war" else (60, 50, 50))
            for wy in range(3):
                draw.rectangle([bx + 3, y1 - h // 5 - bh + 4 + wy * 7,
                                bx + bw - 3, y1 - h // 5 - bh + 8 + wy * 7],
                               fill=(250, 220, 120))
        if kind == "war":
            draw.polygon([(x0 + w // 3, y0 + 8), (x0 + w // 3 + 8, y0 + 22),
                          (x0 + w // 3 - 8, y0 + 22)], fill=(230, 120, 40))
    elif kind == "ship":
        draw.rectangle([x0, y1 - h // 4, x1, y1], fill=(30, 90, 160))
        draw.polygon([(x0 + w // 5, y1 - h // 3), (x1 - w // 6, y1 - h // 3),
                      (x1 - w // 4, y1 - h // 5), (x0 + w // 3, y1 - h // 5)],
                     fill=(180, 40, 40))
        draw.rectangle([x0 + w // 2 - 4, y1 - h // 2, x0 + w // 2 + 4, y1 - h // 3],
                       fill=(240, 240, 240))
    elif kind == "shop":
        draw.rectangle([x0 + 8, y0 + h // 3, x1 - 8, y1 - h // 5], fill=(240, 235, 220))
        for i in range(4):
            cx = x0 + 12 + i * max(10, (w - 24) // 4)
            draw.polygon([(cx, y0 + h // 3), (cx + 10, y0 + h // 4),
                          (cx + 20, y0 + h // 3)], fill=RED)
        draw.rectangle([x0 + w // 2 - 12, y1 - h // 5 - 16, x0 + w // 2 + 12, y1 - h // 5],
                       fill=NAVY)
    elif kind == "chart":
        pts = [(x0 + 8, y1 - h // 3), (x0 + w // 3, y0 + h // 3),
               (x0 + 2 * w // 3, y0 + h // 2), (x1 - 8, y1 - h // 2)]
        draw.line(pts, fill=RED, width=4)
        for px, py in pts:
            draw.ellipse([px - 4, py - 4, px + 4, py + 4], fill=NAVY)
    elif kind == "scales":
        cx = x0 + w // 2
        draw.line([(cx, y0 + 8), (cx, y1 - h // 4)], fill=(90, 70, 30), width=4)
        draw.line([(x0 + 10, y0 + 16), (x1 - 10, y0 + 16)], fill=(90, 70, 30), width=3)
        for ex in (x0 + 14, x1 - 14):
            draw.polygon([(ex - 12, y0 + h // 2), (ex + 12, y0 + h // 2), (ex, y0 + 16)],
                         outline=(90, 70, 30))
            draw.arc([ex - 12, y0 + h // 2 - 6, ex + 12, y0 + h // 2 + 10], 0, 180,
                     fill=(90, 70, 30), width=3)
    elif kind == "ballot":
        draw.rectangle([x0 + w // 4, y0 + h // 3, x1 - w // 4, y1 - h // 5], fill=(245, 245, 245))
        draw.rectangle([x0 + w // 4, y0 + h // 3, x1 - w // 4, y0 + h // 3 + 10], fill=RED)
        draw.line([(x0 + w // 3, y0 + h // 2), (x0 + w // 2 - 4, y1 - h // 3),
                   (x1 - w // 4 - 6, y0 + h // 3 + 16)], fill=(20, 120, 60), width=5)
    elif kind == "chess":
        sq = max(8, w // 6)
        for r in range(3):
            for c in range(6):
                col = (240, 235, 220) if (r + c) % 2 == 0 else (50, 50, 50)
                draw.rectangle([x0 + 6 + c * sq, y0 + 8 + r * sq,
                                x0 + 6 + (c + 1) * sq, y0 + 8 + (r + 1) * sq], fill=col)
        draw.ellipse([x0 + w // 2 - 7, y1 - h // 3 - 12, x0 + w // 2 + 7, y1 - h // 3 + 2],
                     fill=(240, 240, 240), outline=INK)
    elif kind == "storm":
        draw.ellipse([x0 + w // 5, y0 + 6, x0 + w // 2, y0 + h // 3], fill=(90, 95, 110))
        draw.ellipse([x0 + w // 3, y0 + 4, x1 - w // 6, y0 + h // 3], fill=(110, 115, 130))
        draw.polygon([(x0 + w // 2, y0 + h // 3), (x0 + w // 2 - 8, y0 + h // 2),
                      (x0 + w // 2 + 2, y0 + h // 2), (x0 + w // 2 - 6, y1 - h // 4)],
                     fill=(250, 210, 60))
    elif kind == "sport":
        draw.rectangle([x0, y1 - h // 3, x1, y1], fill=(60, 140, 70))
        draw.ellipse([x0 + w // 2 - 12, y1 - h // 3 + 4, x0 + w // 2 + 12, y1 - h // 3 + 28],
                     outline=(255, 255, 255), width=3)
        draw.ellipse([x0 + w - 26, y0 + h // 3, x0 + w - 10, y0 + h // 3 + 16],
                     fill=(255, 255, 255), outline=INK)
    elif kind == "plane":
        draw.polygon([(x0 + 8, y0 + h // 2), (x1 - 8, y0 + h // 3),
                      (x1 - 20, y0 + h // 2), (x0 + 16, y0 + 2 * h // 3)], fill=(240, 240, 240))
        draw.polygon([(x0 + w // 2, y0 + h // 2), (x0 + w // 2 - 10, y1 - h // 5),
                      (x0 + w // 2 + 8, y0 + h // 2)], fill=(200, 200, 210))
    else:  # generic: flag + skyline
        draw.rectangle([x0 + 10, y0 + 8, x0 + 14, y1 - h // 5], fill=INK)
        draw.rectangle([x0 + 14, y0 + 8, x0 + 14 + w // 3, y0 + 8 + h // 4], fill=RED)
        draw.rectangle([x1 - w // 3, y1 - h // 5 - h // 3, x1 - 8, y1 - h // 5],
                       fill=(40, 45, 70))


def badge(draw, x, y, text):
    f = font(SANS_B, 11)
    tw = draw.textlength(text, font=f)
    col = BADGE_COLORS.get(text, GREY)
    draw.rectangle([x, y, x + tw + 10, y + 16], fill=col)
    draw.text((x + 5, y + 2), text, font=f, fill=(255, 255, 255))
    return x + tw + 10


def main():
    data = json.load(open(os.path.join(HERE, "stories.json"), encoding="utf-8"))
    heroes = data["heroes"]
    small = data["small"]
    oneliners = data["oneliners"]
    numbers = data["numbers"]
    timeline = data["timeline"]
    datecheck = data["datecheck"]
    total = len(heroes) + len(small) + len(oneliners)
    drawn = len(heroes) + len(small)
    regions = {}
    fields = {}
    sources = set()
    for s in heroes + small + oneliners:
        regions[s["region"]] = regions.get(s["region"], 0) + 1
        fields[s["field"]] = fields.get(s["field"], 0) + 1
        sources.add(s["source"])

    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    M = 18
    y = 0

    # Top bar
    d.rectangle([0, 0, W, 30], fill=NAVY)
    top = (f"THE WORLD IN ONE DAY  •  {total} STORIES  •  {len(regions)} REGIONS  •  "
           f"{len(sources)} SOURCES  •  {drawn} DRAWN SCENES  •  EVERY ONE DATED FRIDAY 27 NOVEMBER 2026")
    f = fit_font(d, top, SANS_B, W - 2 * M, 15)
    d.text(((W - d.textlength(top, font=f)) / 2, 7), top, font=f, fill=(255, 255, 255))
    y = 36

    # Masthead
    mast = "Friday 27 November 2026"
    f = fit_font(d, mast, SERIF_B, W - 2 * M, 72)
    d.text(((W - d.textlength(mast, font=f)) / 2, y), mast, font=f, fill=INK)
    y += 66

    # Red strap: 3 hero headlines
    strap = "  •  ".join(h["strap"] for h in heroes)
    f = fit_font(d, strap, SERIF_B, W - 2 * M, 19)
    d.text(((W - d.textlength(strap, font=f)) / 2, y), strap, font=f, fill=RED)
    y += 26

    # UTC timeline strip
    d.rectangle([M, y, W - M, y + 34], fill=(235, 240, 248), outline=NAVY)
    tl = "THE DAY IN UTC   " + "   •   ".join(timeline)
    f = fit_font(d, tl, SANS_B, W - 2 * M - 12, 12)
    lines = wrap(d, tl, f, W - 2 * M - 12, 2)
    draw_lines(d, M + 6, y + 3, lines, f, NAVY, 14)
    y += 38

    # Numbers strip
    nw = (W - 2 * M) // len(numbers)
    for i, (fig, cap) in enumerate(numbers):
        x = M + i * nw
        d.rectangle([x, y, x + nw - 4, y + 52], outline=GREY, fill=(255, 255, 255))
        f1 = fit_font(d, fig, SERIF_B, nw - 12, 26)
        d.text((x + 6, y + 3), fig, font=f1, fill=RED)
        f2 = font(SANS_B, 9)
        draw_lines(d, x + 6, y + 32, wrap(d, cap.upper(), f2, nw - 12, 2), f2, INK, 10)
    y += 56

    # Region chips + fields
    x = M
    f = font(SANS_B, 11)
    d.text((x, y + 2), "REGIONS", font=f, fill=INK)
    x += d.textlength("REGIONS", font=f) + 8
    for rname, cnt in sorted(regions.items(), key=lambda kv: -kv[1]):
        label = f"{rname} {cnt}"
        tw = d.textlength(label, font=f)
        d.rectangle([x, y, x + tw + 12, y + 18], fill=REGION_COLORS.get(rname, GREY))
        d.text((x + 6, y + 3), label, font=f, fill=(255, 255, 255))
        x += tw + 16
    y += 21
    fl = f"{len(fields)} FIELDS   " + "  •  ".join(
        f"{k} {v}" for k, v in sorted(fields.items(), key=lambda kv: -kv[1]))
    f = fit_font(d, fl, SANS_B, W - 2 * M, 11)
    d.text((M, y), fl, font=f, fill=GREY)
    y += 16

    # Heroes
    hw = (W - 2 * M - 12) // 3
    hh = 216
    for i, s in enumerate(heroes):
        x = M + i * (hw + 6)
        d.rectangle([x, y, x + hw, y + hh], outline=INK, fill=(255, 255, 255))
        scene(d, [x + 3, y + 3, x + hw - 3, y + 80], s.get("scene", "city"), i + 2)
        # number badge
        d.ellipse([x + 6, y + 84, x + 26, y + 104], fill=RED)
        d.text((x + 11, y + 87), str(i + 1), font=font(SANS_B, 12), fill=(255, 255, 255))
        kick = f"{s['place'].upper()}  •  {s['field'].upper()}"
        d.text((x + 30, y + 87), kick, font=font(SANS_B, 10), fill=GREY)
        badge(d, x + hw - 92, y + 84, s["badge"])
        yy = y + 106
        fh = font(SERIF_B, 19)
        yy = draw_lines(d, x + 6, yy, wrap(d, s["headline"], fh, hw - 12, 2), fh, INK, 21)
        fs = font(SERIF, 12)
        yy = draw_lines(d, x + 6, yy + 2, wrap(d, s["summary"], fs, hw - 12, 3), fs, INK, 14)
        fw = font(SERIF_I, 11)
        yy = draw_lines(d, x + 6, yy + 2,
                        wrap(d, "WHY IT MATTERS  " + s["why"], fw, hw - 12, 2), fw, RED, 13)
        d.text((x + 6, yy + 3), f"— {s['source']}", font=font(SANS_B, 10), fill=GREY)
    y += hh + 8

    # Small illustrated: 7 x 2
    cols = 7
    rows = (len(small) + cols - 1) // cols
    sw = (W - 2 * M - (cols - 1) * 4) // cols
    sh = 132
    for idx, s in enumerate(small):
        r, c = divmod(idx, cols)
        x = M + c * (sw + 4)
        yy0 = y + r * (sh + 5)
        d.rectangle([x, yy0, x + sw, yy0 + sh], outline=GREY, fill=(255, 255, 255))
        scene(d, [x + 2, yy0 + 2, x + sw - 2, yy0 + 46], s.get("scene", "generic"), idx + 5)
        num = len(heroes) + idx + 1
        d.ellipse([x + 4, yy0 + 49, x + 20, yy0 + 65], fill=NAVY)
        d.text((x + 7, yy0 + 51), str(num), font=font(SANS_B, 10), fill=(255, 255, 255))
        d.text((x + 23, yy0 + 51), s["place"].upper()[:12], font=font(SANS_B, 8), fill=GREY)
        fh = font(SERIF_B, 12)
        yy = draw_lines(d, x + 5, yy0 + 67, wrap(d, s["headline"], fh, sw - 10, 3), fh, INK, 13)
        fs = font(SERIF, 9)
        draw_lines(d, x + 5, yy + 1, wrap(d, s["summary"], fs, sw - 10, 3), fs, INK, 10)
        d.text((x + 5, yy0 + sh - 26), s["source"][:18], font=font(SANS_B, 8), fill=GREY)
        badge(d, x + 5, yy0 + sh - 17, s["badge"])
    y += rows * (sh + 5) + 4

    # Make.fun strip
    d.rectangle([M, y, W - M, y + 20], fill=NAVY)
    strip = "MAKE.FUN  •  Today: $100 for the 50 best front pages of Friday 27 November  •  An AI judge picks the winner  •  Entries open at 00:00 UTC"
    f = fit_font(d, strip, SANS_B, W - 2 * M - 12, 11)
    d.text(((W - d.textlength(strip, font=f)) / 2, y + 4), strip, font=f, fill=(255, 255, 255))
    y += 24

    # Map + also-today
    map_w = 330
    d.rectangle([M, y, M + map_w, y + 134], outline=GREY, fill=(255, 255, 255))
    d.text((M + 6, y + 4), "WHERE IT HAPPENED", font=font(SANS_B, 11), fill=INK)
    d.text((M + 150, y + 4), "Pins match story numbers.", font=font(SERIF_I, 9), fill=GREY)
    # dotted continents (rough blobs of dots)
    blobs = [(70, 70, 55, 28), (105, 118, 26, 34), (185, 62, 34, 20),
             (200, 100, 30, 30), (255, 66, 60, 26), (285, 112, 30, 18)]
    for bx, by, bw, bh in blobs:
        for gy in range(0, bh, 7):
            for gx in range(0, bw, 7):
                if ((gx - bw / 2) ** 2) / (bw / 2) ** 2 + ((gy - bh / 2) ** 2) / (bh / 2) ** 2 < 1:
                    d.ellipse([M + bx + gx, y + by + gy, M + bx + gx + 3, y + by + gy + 3],
                              fill=(190, 180, 160))
    all_stories = heroes + small
    for i, s in enumerate(all_stories):
        px, py = s.get("pin", [50 + (i * 37) % 260, 60 + (i * 23) % 90])
        d.ellipse([M + px - 8, y + py - 8, M + px + 8, y + py + 8], fill=RED)
        d.text((M + px - 4, y + py - 6), str(i + 1), font=font(SANS_B, 9), fill=(255, 255, 255))

    ax = M + map_w + 10
    aw = W - M - ax
    d.text((ax, y + 2), f"ALSO ON FRIDAY 27 NOVEMBER — {len(oneliners)} MORE STORIES",
           font=font(SANS_B, 12), fill=INK)
    half = (len(oneliners) + 1) // 2
    for col in range(2):
        cx = ax + col * (aw // 2)
        yy = y + 20
        for j, s in enumerate(oneliners[col * half:(col + 1) * half]):
            num = len(heroes) + len(small) + col * half + j + 1
            d.rectangle([cx, yy, cx + 18, yy + 12], fill=NAVY)
            d.text((cx + 3, yy + 1), str(num), font=font(SANS_B, 9), fill=(255, 255, 255))
            txt = f"{s['place']} — {s['headline']} — {s['source']}"
            f = font(SERIF, 8)
            while d.textlength(txt, font=f) > aw // 2 - 24 and len(txt) > 20:
                txt = txt[:-2]
            d.text((cx + 21, yy), txt, font=f, fill=INK)
            yy += 10
    y += 138

    # Date check
    d.rectangle([M, y, W - M, y + 66], outline=RED, fill=(255, 250, 245))
    d.text((M + 6, y + 4), "DATE CHECK — NOT 27 NOVEMBER (left out on purpose)",
           font=font(SANS_B, 11), fill=RED)
    for ci, item in enumerate(datecheck):
        cx = M + 8 + (ci // 3) * ((W - 2 * M) // 2)
        yy = y + 20 + (ci % 3) * 13
        d.text((cx, yy), "×  " + item, font=font(SERIF, 10), fill=INK)
    y += 66

    # Footer
    foot = ("Every story here happened, or was first reported, on Friday 27 November 2026. "
            "Disputed claims are attributed, not stated as fact.  •  "
            "HOW WE CHECKED — CONFIRMED = 2+ outlets  •  OFFICIAL = on the record  •  "
            "REPORTED = one outlet  •  CLAIM = one side's account  •  FORECAST = scheduled for today  •  "
            "Pictures and map: original, drawn in code.")
    f = font(SERIF, 9)
    draw_lines(d, M, y, wrap(d, foot, f, W - 2 * M, 3), f, GREY, 11)

    os.makedirs(os.path.join(HERE, "assets"), exist_ok=True)
    out = os.path.join(HERE, "assets", "entry.png")
    img.save(out, format="PNG")
    print(f"wrote {out}: {total} stories, {drawn} drawn scenes, "
          f"{len(regions)} regions, {len(sources)} sources")


if __name__ == "__main__":
    main()
