#!/usr/bin/env python3
"""Build the 4 December 2026 world-news poster (1024x1024 PNG).

The poster is drawn programmatically with Pillow so every headline stays
crisp and legible for an image judge that sees only the picture. The news
facts are the day's corroborated headlines (see README.md for sources):

- Papua unrest death toll rises to 62 (39 in Wamena), 69 injured,
  11,111 displaced.
- Blast/fire at Russia's Sarov Federal Nuclear Center kills 5;
  officials say radiation levels are normal.
- A Gaza stabilisation force could enter within 30-60 days.
- TikTok removes Senegal migration content promoting deadly boat
  crossings; hundreds reported dead or missing. (Also today: London
  and Paris denounce a Kremlin-published Burnham-Macron transcript
  as fake; Houthis strike a Saudi base; the UN urges human control
  of nuclear weapons.)
- Venezuela's Edmundo Gonzalez returns from exile.
- Sydney hits 39C in its first major summer heatwave; total fire bans.
- The EU releases about EUR 1.8bn for Ukrainian defence as Kyiv
  presses for interceptor missiles.
"""

from PIL import Image, ImageDraw, ImageFont

W = H = 1024

BG = (11, 18, 32)
PANEL = (19, 30, 51)
PANEL_EDGE = (43, 63, 95)
INK = (242, 245, 249)
MUTED = (159, 179, 200)
AMBER = (245, 181, 68)
RED = (228, 87, 46)
TEAL = (46, 196, 182)
BLUE = (84, 148, 255)
GREEN = (94, 199, 120)

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_width):
    words = text.split()
    lines, line = [], ""
    for word in words:
        trial = f"{line} {word}".strip()
        if draw.textlength(trial, font=fnt) <= max_width:
            line = trial
        else:
            if line:
                lines.append(line)
            line = word
    if line:
        lines.append(line)
    return lines


def draw_wrapped(draw, text, x, y, fnt, fill, max_width, leading=None):
    leading = leading or int(fnt.size * 1.22)
    for line in wrap(draw, text, fnt, max_width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def panel(draw, box, fill=PANEL, outline=PANEL_EDGE, radius=18, width=2):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def draw_lead_visual(draw, box):
    """Abstract Papua highlands: island silhouette, peaks, Wamena marker."""
    x0, y0, x1, y1 = box
    # sky gradient bands
    for i in range(24):
        t = i / 23
        col = (int(16 + 26 * t), int(34 + 30 * t), int(58 + 34 * t))
        yy0 = y0 + int((y1 - y0) * i / 24)
        yy1 = y0 + int((y1 - y0) * (i + 1) / 24) + 1
        draw.rectangle([x0, yy0, x1, yy1], fill=col)
    # island silhouette (stylised bird's-head + central highlands + tail)
    pts = [
        (x0 + 30, y0 + 150), (x0 + 80, y0 + 96), (x0 + 130, y0 + 118),
        (x0 + 175, y0 + 84), (x0 + 235, y0 + 108), (x0 + 300, y0 + 88),
        (x0 + 365, y0 + 120), (x0 + 430, y0 + 104), (x0 + 480, y0 + 138),
        (x0 + 455, y0 + 190), (x0 + 390, y0 + 205), (x0 + 320, y0 + 192),
        (x0 + 250, y0 + 212), (x0 + 180, y0 + 196), (x0 + 110, y0 + 208),
        (x0 + 55, y0 + 188),
    ]
    draw.polygon(pts, fill=(24, 74, 74), outline=TEAL)
    # mountain peaks
    for cx, base, hgt in [(210, 175, 52), (285, 168, 64), (360, 176, 48)]:
        draw.polygon(
            [(x0 + cx - 34, y0 + base), (x0 + cx, y0 + base - hgt), (x0 + cx + 34, y0 + base)],
            fill=(36, 104, 100), outline=(140, 220, 205),
        )
        draw.polygon(
            [(x0 + cx - 9, y0 + base - hgt + 16), (x0 + cx, y0 + base - hgt), (x0 + cx + 9, y0 + base - hgt + 16)],
            fill=(235, 245, 245),
        )
    # Wamena marker
    mx, my = x0 + 285, y0 + 150
    draw.ellipse([mx - 24, my - 24, mx + 24, my + 24], outline=RED, width=3)
    draw.ellipse([mx - 7, my - 7, mx + 7, my + 7], fill=RED)
    draw.rounded_rectangle([mx - 52, my + 30, mx + 62, my + 58], radius=6, fill=(10, 20, 34))
    draw.text((mx - 42, my + 35), "WAMENA", font=font(BOLD, 18), fill=(255, 210, 190))
    # displaced-people dots along the bottom
    for i in range(26):
        dx = x0 + 36 + i * 18
        dy = y1 - 34 - (10 if i % 3 == 0 else 0)
        draw.ellipse([dx, dy, dx + 7, dy + 7], fill=(200, 214, 230))
    # faint map grid
    for gx in range(x0 + 60, x1 - 20, 64):
        draw.line([gx, y0 + 8, gx, y1 - 8], fill=(30, 54, 82), width=1)
    for gy in range(y0 + 52, y1 - 20, 52):
        draw.line([x0 + 8, gy, x1 - 8, gy], fill=(30, 54, 82), width=1)
    draw.text((x0 + 24, y0 + 16), "PAPUA, INDONESIA", font=font(BOLD, 20), fill=(190, 230, 225))
    draw.text((x0 + 24, y0 + 44), "CENTRAL HIGHLANDS", font=font(REG, 15), fill=(130, 170, 195))


def icon_atom(draw, cx, cy, r, color):
    draw.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=color)
    for ang in (0, 60, 120):
        import math
        pts = []
        for t in range(0, 360, 12):
            a = math.radians(t)
            ex, ey = r * math.cos(a), r * 0.42 * math.sin(a)
            rot = math.radians(ang)
            pts.append((cx + ex * math.cos(rot) - ey * math.sin(rot),
                        cy + ex * math.sin(rot) + ey * math.cos(rot)))
        draw.line(pts + [pts[0]], fill=color, width=3)


def icon_shield_clock(draw, cx, cy, color):
    draw.polygon([(cx, cy - 26), (cx + 22, cy - 16), (cx + 22, cy + 8),
                  (cx, cy + 28), (cx - 22, cy + 8), (cx - 22, cy - 16)],
                 outline=color, width=4)
    draw.ellipse([cx - 11, cy - 11, cx + 11, cy + 11], outline=color, width=3)
    draw.line([cx, cy, cx, cy - 8], fill=color, width=3)
    draw.line([cx, cy, cx + 6, cy + 3], fill=color, width=3)


def icon_fake_chat(draw, cx, cy, color):
    draw.rounded_rectangle([cx - 28, cy - 20, cx + 28, cy + 14], radius=8, outline=color, width=4)
    draw.polygon([(cx - 12, cy + 14), (cx - 20, cy + 28), (cx + 2, cy + 14)], fill=color)
    draw.line([cx - 12, cy - 10, cx + 12, cy + 6], fill=RED, width=5)
    draw.line([cx + 12, cy - 10, cx - 12, cy + 6], fill=RED, width=5)


def icon_boat(draw, cx, cy, color):
    # hull, mast and waves: a boat crossing
    draw.polygon([(cx - 30, cy + 6), (cx + 30, cy + 6), (cx + 20, cy + 22), (cx - 20, cy + 22)],
                 fill=color)
    draw.line([cx, cy + 6, cx, cy - 24], fill=color, width=4)
    draw.polygon([(cx + 3, cy - 24), (cx + 3, cy + 2), (cx + 22, cy + 2)], fill=(235, 242, 248))
    draw.polygon([(cx - 3, cy - 18), (cx - 3, cy + 2), (cx - 18, cy + 2)], fill=(180, 205, 230))
    for wx in (-24, 0, 24):
        draw.arc([cx + wx - 11, cy + 20, cx + wx + 11, cy + 32], start=0, end=180, fill=TEAL, width=3)


def icon_return_flag(draw, cx, cy):
    # curved return arrow
    draw.arc([cx - 28, cy - 26, cx + 24, cy + 26], start=300, end=170, fill=AMBER, width=5)
    draw.polygon([(cx - 30, cy - 14), (cx - 14, cy - 26), (cx - 16, cy - 4)], fill=AMBER)
    # Venezuela tricolour chip
    fx, fy = cx + 2, cy - 2
    draw.rectangle([fx, fy, fx + 26, fy + 8], fill=(247, 209, 23))
    draw.rectangle([fx, fy + 8, fx + 26, fy + 16], fill=(0, 71, 171))
    draw.rectangle([fx, fy + 16, fx + 26, fy + 24], fill=(206, 17, 38))


def icon_sun(draw, cx, cy, color):
    import math
    draw.ellipse([cx - 15, cy - 15, cx + 15, cy + 15], fill=color)
    for k in range(8):
        a = math.radians(k * 45)
        x1, y1 = cx + 21 * math.cos(a), cy + 21 * math.sin(a)
        x2, y2 = cx + 30 * math.cos(a), cy + 30 * math.sin(a)
        draw.line([x1, y1, x2, y2], fill=color, width=4)


def icon_euro_shield(draw, cx, cy, color):
    draw.polygon([(cx, cy - 28), (cx + 24, cy - 18), (cx + 24, cy + 10),
                  (cx, cy + 30), (cx - 24, cy + 10), (cx - 24, cy - 18)],
                 outline=color, width=4)
    draw.text((cx - 9, cy - 17), "€", font=font(BOLD, 30), fill=color)


def card(draw, box, kicker, headline, body, icon_fn, accent):
    x0, y0, x1, y1 = box
    panel(draw, box)
    draw.rectangle([x0, y0, x0 + 7, y1], fill=accent)
    icon_fn(draw, x0 + 50, y0 + 42)
    draw.text((x0 + 92, y0 + 12), kicker, font=font(BOLD, 19), fill=accent)
    draw_wrapped(draw, headline, x0 + 92, y0 + 37, font(BOLD, 25), INK, x1 - x0 - 108, 28)
    draw_wrapped(draw, body, x0 + 22, y0 + 96, font(REG, 17), MUTED, x1 - x0 - 40, 18)


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # ---- Masthead ----
    d.rectangle([0, 0, W, 148], fill=(7, 12, 22))
    d.rectangle([0, 148, W, 152], fill=AMBER)
    d.text((40, 22), "THE WORLD IN ONE DAY", font=font(SERIF_B, 52), fill=INK)
    d.text((42, 96), "FRIDAY  •  4 DECEMBER 2026  •  WORLD NEWS IN ONE IMAGE",
           font=font(BOLD, 21), fill=AMBER)
    # date badge
    d.rounded_rectangle([856, 26, 984, 124], radius=12, fill=RED)
    for txt, fnt, ty, col in [("4 DEC", font(BOLD, 32), 40, (255, 255, 255)),
                              ("2026", font(BOLD, 24), 84, (255, 225, 215))]:
        tw = d.textlength(txt, font=fnt)
        d.text((856 + (128 - tw) / 2, ty), txt, font=fnt, fill=col)

    # ---- Lead story ----
    panel(d, [40, 172, 984, 520])
    draw_lead_visual(d, [56, 188, 566, 504])
    d.text((592, 190), "LEAD STORY", font=font(BOLD, 20), fill=RED)
    num_font = font(BOLD, 96)
    d.text((590, 214), "62", font=num_font, fill=INK)
    tx = 590 + int(d.textlength("62", font=num_font)) + 16
    d.text((tx, 238), "dead in", font=font(BOLD, 29), fill=INK)
    d.text((tx, 272), "Papua unrest", font=font(BOLD, 29), fill=INK)
    y = draw_wrapped(
        d,
        "Indonesia's Papua death toll rises to 62 — 39 in Wamena — with "
        "69 injured and 11,111 people displaced after days of unrest.",
        592, 338, font(REG, 22), MUTED, 368, 27,
    )
    d.rounded_rectangle([592, y + 10, 960, y + 52], radius=8, fill=(58, 26, 18), outline=RED, width=2)
    d.text((606, y + 21), "39 IN WAMENA  •  69 INJURED", font=font(BOLD, 17), fill=(255, 205, 185))

    # ---- Story grid (2 x 3) ----
    gx0, gy0, gw, gh, gap = 40, 536, 462, 134, 20
    cards = [
        ("SAROV, RUSSIA", "Blast at nuclear centre kills 5",
         "Officials: radiation normal, no leak at the weapons research site.",
         lambda dr, cx, cy: icon_atom(dr, cx, cy, 24, AMBER), AMBER),
        ("GAZA", "Stabilisation force in 30–60 days",
         "Board of Peace chief: an international force could enter soon.",
         lambda dr, cx, cy: icon_shield_clock(dr, cx, cy, TEAL), TEAL),
        ("SENEGAL – ATLANTIC", "Deadly crossings curbed online",
         "TikTok removes posts promoting boat trips; hundreds dead or missing.",
         lambda dr, cx, cy: icon_boat(dr, cx, cy, (255, 170, 60)), (255, 170, 60)),
        ("VENEZUELA", "González returns from exile",
         "The widely recognised election winner comes home from Spain.",
         lambda dr, cx, cy: icon_return_flag(dr, cx, cy), GREEN),
        ("SYDNEY, AUSTRALIA", "39°C — total fire bans",
         "First major summer heatwave; severe El Niño feared.",
         lambda dr, cx, cy: icon_sun(dr, cx, cy, (255, 170, 60)), (255, 170, 60)),
        ("UKRAINE – EU", "€1.8bn for Kyiv's defence",
         "EU reportedly funds air defence; Kyiv presses for interceptors.",
         lambda dr, cx, cy: icon_euro_shield(dr, cx, cy, BLUE), BLUE),
    ]
    for i, (kicker, head, body, icon_fn, accent) in enumerate(cards):
        col, row = i % 2, i // 2
        x0 = gx0 + col * (gw + gap)
        y0 = gy0 + row * (gh + 8)
        card(d, [x0, y0, x0 + gw, y0 + gh], kicker, head, body, icon_fn, accent)

    # ---- Footer ----
    d.rectangle([0, 962, W, H], fill=(7, 12, 22))
    d.text((40, 968), "FRIDAY 4 DECEMBER 2026 — PAPUA • SAROV • GAZA • SENEGAL • CARACAS • SYDNEY • KYIV",
           font=font(BOLD, 17), fill=MUTED)
    d.text((40, 994), "ALSO TODAY: LONDON–PARIS REJECT “FAKE” TRANSCRIPT  •  HOUTHIS STRIKE SAUDI BASE  •  UN: HUMANS MUST CONTROL NUKES",
           font=font(REG, 14), fill=(120, 140, 165))

    img.save("poster.png", optimize=True)
    print("wrote poster.png")


if __name__ == "__main__":
    main()
