#!/usr/bin/env python3
"""World News in One Image — Friday 27 November 2026.

make.fun bounty: "Sum up 27 November's world news in one image"
(https://make.fun/bounty/news-image-20261127)
$100, 50 places paid. Ends 2026-11-29 08:00 Beijing (Nov 29, 2026 00:00 UTC).

The program draws one 1024x1024 PNG newspaper front page with Pillow and
the system DejaVu fonts. No network, no randomness, no clock: running it
twice writes identical bytes.

Usage:
    python3 main.py                # writes /output/entry.png
    python3 main.py output/entry.png
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 241, 222)
INK = (26, 26, 26)
RED = (163, 22, 33)
BLUE = (31, 78, 121)
GOLD = (176, 132, 24)
GREY = (90, 84, 70)
RULE = (26, 26, 26)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, max_w, text, fnt, fill=INK, leading=1.28):
    lines = wrap(draw, text, fnt, max_w)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += int(fnt.size * leading)
    return y


def headline(draw, x, y, max_w, text, fnt, fill=INK, leading=1.06):
    lines = wrap(draw, text, fnt, max_w)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += int(fnt.size * leading)
    return y


def kicker(draw, x, y, text):
    f = font(SANS_B, 15)
    draw.text((x, y), text.upper(), font=f, fill=RED)
    return y + 22


def rule(draw, x, y, x2, width=2):
    draw.line([(x, y), (x2, y)], fill=RULE, width=width)


def story(draw, x, y, w, kick, head, head_size, body, body_size=19):
    y = kicker(draw, x, y, kick)
    y = headline(draw, x, y, w, head, font(SERIF_B, head_size)) + 8
    y = para(draw, x, y, w, body, font(SANS, body_size))
    return y


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    m = 44  # margin

    # ---- masthead ----
    d.rectangle([0, 0, W, 118], fill=INK)
    d.text((m, 14), "THE WORLD IN ONE DAY", font=font(SERIF_B, 58), fill=(247, 241, 222))
    d.text((m, 82), "FRIDAY 27 NOVEMBER 2026", font=font(SANS_B, 20), fill=(245, 179, 1))
    _rt = "SIX STORIES THAT DEFINED THE DAY"
    _rf = font(SANS_B, 15)
    d.text((W - m - d.textlength(_rt, font=_rf), 86), _rt, font=_rf, fill=(247, 241, 222))
    d.text((m, 126), "A front page of the day's world news — checked against reports dated 26–27 November 2026.",
           font=font(SANS, 16), fill=GREY)

    # ---- lead story ----
    y = 152
    y = kicker(d, m, y, "Lead story  ·  Gulf security")
    y = headline(d, m, y, W - 2 * m, "Drones kill two Italians in Kuwait as Gulf tensions flare",
                 font(SERIF_B, 38)) + 6
    y = para(d, m, y, W - 2 * m,
             "Two Italian technicians were killed when drones struck a military air-defence site in Kuwait "
             "on Thursday. Italy and Kuwait blame Iran; Tehran denies involvement and calls the incident "
             "suspicious. The same day a projectile hit Saudi Arabia's Jazan refinery, killing a Nepali "
             "worker, as oil prices climbed towards $97 a barrel.",
             font(SANS, 20)) + 4
    rule(d, m, y + 8, W - m)

    # ---- where it happened (schematic, labelled dots by longitude) ----
    y += 22
    d.text((m, y), "WHERE IT HAPPENED", font=font(SANS_B, 15), fill=BLUE)
    band_y = y + 30
    d.rectangle([m, band_y, W - m, band_y + 30], outline=BLUE, width=2)
    places = [("KUWAIT CITY", 0.62), ("KYIV", 0.55), ("BRUSSELS", 0.47),
              ("NEW YORK", 0.18), ("WELLINGTON", 0.93)]
    for name, frac in places:
        cx = int(m + frac * (W - 2 * m))
        d.ellipse([cx - 6, band_y + 9, cx + 6, band_y + 21], fill=RED)
        d.text((cx - 42, band_y + 34), name, font=font(SANS_B, 11), fill=INK)
    y = band_y + 52
    rule(d, m, y, W - m)

    # ---- two-column middle ----
    y += 10
    col_w = (W - 2 * m - 28) // 2
    x2 = m + col_w + 28
    y_left = story(d, m, y, col_w, "Ukraine",
                   "Zelensky warns of a new Russian mass strike",
                   25,
                   "Russia fired 155 drones at Ukraine overnight, hitting energy sites and killing six "
                   "people. President Zelensky warned a bigger strike on the power grid is imminent, as "
                   "President Trump said he pressed President Putin to pull back.", 18)
    y_right = story(d, x2, y, col_w, "Europe",
                    "EU summit ends with no deal on €45bn Ukraine loan",
                    25,
                    "After more than 12 hours in Brussels, EU leaders failed to agree the 2028–2034 "
                    "budget or a €45bn loan for Ukraine. Twenty-four of 27 members backed the loan; "
                    "leaders will try again in December.", 18)
    y = max(y_left, y_right) + 10
    rule(d, m, y, W - m)

    # ---- bottom grid: 3 stories ----
    y += 14
    gw = (W - 2 * m - 56) // 3
    xs = [m, m + gw + 28, m + 2 * (gw + 28)]
    stories = [
        ("United States", "Thanksgiving storm cuts power to nearly a million",
         "High winds and flooding hit the US East Coast; more than 900,000 homes and businesses lost "
         "power and hundreds of flights were cancelled. New York postponed the Macy's parade for the "
         "first time."),
        ("New Zealand", "Hung parliament after final count",
         "Final results gave Prime Minister Christopher Luxon's centre-right coalition 65 of 130 seats — "
         "one short of a majority — leaving New Zealand with a hung parliament."),
        ("Africa & aid", "Niger attack kills 13 soldiers; hunger warning",
         "At least 13 soldiers were killed and 20 wounded in an attack on their National Guard compound "
         "in Sanam, Niger, the Defence Ministry said. The UN warns hunger will worsen in 16 hotspots, "
         "with famine risk in Sudan and South Sudan."),
    ]
    y_end = y
    for x, (kick, head, body) in zip(xs, stories):
        y_end = max(y_end, story(d, x, y, gw, kick, head, 21, body, 15))
    y = y_end + 8

    # ---- also on this day ----
    rule(d, m, y, W - m)
    y += 8
    d.text((m, y), "ALSO ON 27 NOVEMBER", font=font(SANS_B, 15), fill=BLUE)
    y += 20
    y = para(d, m, y, W - 2 * m,
             "Spain ends campaigning before Sunday's snap election  •  Chinese stocks post their biggest "
             "daily rise in about two years  •  Trial of former Philippine president Rodrigo Duterte opens "
             "Monday at the ICC in The Hague.",
             font(SANS, 16), leading=1.3)
    y += 6
    d.text((m, y), "Sources: Reuters (via NBC News / AP), ANSA, Daily Summary of World, 27 Nov 2026.",
           font=font(SANS, 12), fill=GREY)
    return img


def main():
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.png")
    out.parent.mkdir(parents=True, exist_ok=True)
    img = build()
    img.save(out, format="PNG", optimize=True)
    print(f"wrote {out} ({img.size[0]}x{img.size[1]}, {out.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
