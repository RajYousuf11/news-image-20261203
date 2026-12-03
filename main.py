#!/usr/bin/env python3
"""Render the front page for THE WORLD IN ONE DAY - Thursday 3 December 2026.

A newspaper front page, 1024 x 1024, drawn with Pillow only. No network,
no randomness, no clock reads: the same input always yields the same bytes.

Six verified stories from 3 December 2026 (sources: AP, Reuters, AFP,
The Manila Times, Times Now):
  1. Kim Jong Un meets Xi Jinping in Beijing - first state visit in 15 years
  2. US Senate passes Epstein Files Transparency Act II, sending it to Trump
  3. Trump authorises US military aid to Syria
  4. EU naval force boards a vessel in the Indian Ocean (shadow-fleet crackdown)
  5. Nvidia chief Jensen Huang grilled in Congress over AI chips reaching China
  6. India's Lok Sabha passes delimitation and women's reservation bills
Plus an "also today" strip: Germany's space defence plan, the Los Angeles
wildlife crossing, and Haiti's new public hospital.

Usage: python3 main.py [output-path]
  Defaults to $MAKEFUN_OUTPUT_DIR/entry.png, else out/entry.png.
"""

import math
import os
import sys

from PIL import Image, ImageDraw, ImageFont

WIDTH = 1024
HEIGHT = 1024
MARGIN = 40

INK = (20, 20, 20)
PAPER = (250, 246, 236)
PANEL = (255, 252, 244)
RED = (176, 32, 26)
BLUE = (22, 58, 104)
GREY = (94, 90, 82)
LINE = (196, 190, 174)
GOLD = (176, 132, 32)
TEAL = (18, 96, 88)
NAVY = (28, 44, 84)
BODY = (58, 56, 50)


def load_font(bold, size):
    """Pick a readable system font; fall back to Pillow's built-in face."""
    serif = "/usr/share/fonts/truetype/dejavu/DejaVuSerif"
    sans = "/usr/share/fonts/truetype/dejavu/DejaVuSans"
    candidates = [
        (serif + "-Bold.ttf") if bold else (serif + ".ttf"),
        (sans + "-Bold.ttf") if bold else (sans + ".ttf"),
    ]
    for path in candidates:
        if os.path.exists(path):
            try:
                return ImageFont.truetype(path, size)
            except Exception:
                continue
    return ImageFont.load_default()


def wrap(draw, text, font, width):
    """Greedy word wrap of one paragraph to a pixel width."""
    words = text.split()
    lines = []
    current = ""
    for word in words:
        trial = word if not current else current + " " + word
        if draw.textlength(trial, font=font) <= width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_wrapped(draw, x, y, text, font, width, fill, spacing=3):
    """Draw wrapped text; return the y just below the last line."""
    for line in wrap(draw, text, font, width):
        draw.text((x, y), line, font=font, fill=fill)
        y += font.size + spacing
    return y


def draw_star(draw, cx, cy, r, fill):
    """A five-pointed star centred at (cx, cy)."""
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.42
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    draw.polygon(pts, fill=fill)


# ------------------------------------------------------------------ icons

def icon_flags(draw, x, y, w, h):
    """China and North Korea flags on poles, gold star above, Beijing skyline."""
    draw.rectangle([x, y, x + w, y + h], fill=(232, 222, 200))
    # Skyline silhouette.
    draw.rectangle([x + 8, y + h - 46, x + 30, y + h - 8], fill=(120, 108, 88))
    draw.rectangle([x + 36, y + h - 66, x + 56, y + h - 8], fill=(120, 108, 88))
    draw.polygon([(x + 36, y + h - 66), (x + 46, y + h - 86),
                  (x + 56, y + h - 66)], fill=(120, 108, 88))
    draw.rectangle([x + 62, y + h - 38, x + 84, y + h - 8], fill=(120, 108, 88))
    # Poles.
    draw.line([x + 108, y + 22, x + 108, y + h - 8], fill=GOLD, width=3)
    draw.line([x + 178, y + 22, x + 178, y + h - 8], fill=GOLD, width=3)
    # China flag.
    draw.rectangle([x + 108, y + 22, x + 168, y + 62], fill=(222, 32, 24))
    draw_star(draw, x + 120, y + 34, 8, (255, 222, 0))
    draw_star(draw, x + 138, y + 28, 4, (255, 222, 0))
    draw_star(draw, x + 146, y + 38, 4, (255, 222, 0))
    draw_star(draw, x + 138, y + 48, 4, (255, 222, 0))
    # North Korea flag.
    draw.rectangle([x + 178, y + 22, x + 238, y + 62], fill=(210, 210, 210))
    draw.rectangle([x + 178, y + 26, x + 238, y + 32], fill=(0, 60, 160))
    draw.rectangle([x + 178, y + 34, x + 238, y + 50], fill=(222, 32, 24))
    draw.rectangle([x + 178, y + 52, x + 238, y + 58], fill=(0, 60, 160))
    draw.ellipse([x + 198, y + 32, x + 218, y + 52], fill=(255, 255, 255))
    draw_star(draw, x + 208, y + 42, 8, (222, 32, 24))
    draw_star(draw, x + w // 2, y + 78, 12, GOLD)


def icon_court(draw, x, y, w, h):
    """Courthouse: pediment, columns, steps, on a blue-grey field."""
    draw.rectangle([x, y, x + w, y + h], fill=(214, 224, 234))
    cx = x + w // 2
    draw.polygon([(cx - 52, y + 22), (cx + 52, y + 22), (cx, y + 4)],
                 fill=(90, 100, 116))
    draw.rectangle([x + 12, y + 22, x + w - 12, y + 30], fill=(90, 100, 116))
    for ox in (-38, -13, 12, 37):
        draw.rectangle([cx + ox - 5, y + 32, cx + ox + 5, y + 62],
                       fill=(245, 245, 240))
    draw.rectangle([x + 8, y + 62, x + w - 8, y + 68], fill=(90, 100, 116))
    draw.rectangle([x + 4, y + 68, x + w - 4, y + 73], fill=(70, 80, 96))
    draw.rectangle([x + 14, y + 40, x + w - 14, y + 56], fill=(250, 250, 246))
    draw.rectangle([cx - 14, y + 40, cx + 14, y + 56], fill=(60, 70, 88))


def icon_ship(draw, x, y, w, h):
    """A naval vessel on waves, EU blue field with gold stars."""
    draw.rectangle([x, y, x + w, y + h], fill=(30, 58, 130))
    for sx, sy in ((x + 8, y + 6), (x + 26, y + 12), (x + 62, y + 6),
                   (x + 44, y + 16)):
        draw_star(draw, sx, sy, 3, (255, 210, 0))
    # Hull.
    draw.polygon([(x + 8, y + 48), (x + w - 8, y + 48), (x + w - 18, y + 64),
                  (x + 18, y + 64)], fill=(200, 205, 210))
    draw.rectangle([x + 26, y + 34, x + 52, y + 48], fill=(225, 228, 232))
    draw.line([x + 38, y + 14, x + 38, y + 34], fill=(225, 228, 232), width=3)
    draw.polygon([(x + 38, y + 14), (x + 56, y + 24), (x + 38, y + 24)],
                 fill=(255, 210, 0))
    # Waves.
    for wy in (y + 70, y + 76):
        for wx in range(x + 4, x + w - 4, 12):
            draw.arc([wx, wy, wx + 12, wy + 8], 180, 360, fill=(160, 200, 235),
                     width=2)


def icon_chip(draw, x, y, w, h):
    """A microchip with pins on a dark field."""
    draw.rectangle([x, y, x + w, y + h], fill=(24, 26, 34))
    cx, cy = x + w // 2, y + h // 2
    for i in range(5):
        px = x + 14 + i * 13
        draw.line([px, y + 6, px, y + 20], fill=(190, 195, 205), width=2)
        draw.line([px, y + h - 20, px, y + h - 6], fill=(190, 195, 205),
                  width=2)
    for i in range(4):
        py = y + 16 + i * 16
        draw.line([x + 6, py, x + 20, py], fill=(190, 195, 205), width=2)
        draw.line([x + w - 20, py, x + w - 6, py], fill=(190, 195, 205),
                  width=2)
    draw.rectangle([x + 20, y + 20, x + w - 20, y + h - 20],
                   fill=(52, 110, 72), outline=(120, 200, 140), width=2)
    draw.rectangle([cx - 14, cy - 14, cx + 14, cy + 14],
                   fill=(24, 26, 34), outline=(120, 200, 140), width=2)
    draw.text((cx - 7, cy - 8), "AI", font=load_font(True, 15),
              fill=(150, 230, 160))


def icon_syria(draw, x, y, w, h):
    """The Syrian flag: red, white and black bands, two green stars."""
    draw.rectangle([x, y, x + w, y + h], fill=(238, 226, 198))
    draw.rectangle([x + 8, y + 14, x + w - 8, y + 30], fill=(206, 17, 38))
    draw.rectangle([x + 8, y + 30, x + w - 8, y + 46], fill=(255, 255, 255))
    draw.rectangle([x + 8, y + 46, x + w - 8, y + 62], fill=(20, 20, 20))
    draw_star(draw, x + 28, y + 38, 6, (0, 122, 61))
    draw_star(draw, x + w - 28, y + 38, 6, (0, 122, 61))
    draw.line([x + 10, y + 14, x + 10, y + 70], fill=GOLD, width=3)
    draw.line([x + w - 10, y + 14, x + w - 10, y + 70], fill=GOLD, width=3)


def icon_parliament(draw, x, y, w, h):
    """A parliament dome on a warm field."""
    draw.rectangle([x, y, x + w, y + h], fill=(238, 226, 198))
    cx = x + w // 2
    draw.rectangle([x + 8, y + 58, x + w - 8, y + 66], fill=(140, 110, 70))
    draw.rectangle([x + 14, y + 46, x + w - 14, y + 58], fill=(250, 246, 236))
    draw.pieslice([cx - 26, y + 12, cx + 26, y + 64], 180, 360,
                  fill=(176, 132, 32))
    draw.rectangle([cx - 3, y + 4, cx + 3, y + 14], fill=(176, 132, 32))
    for ox in (-30, -10, 10, 30):
        draw.rectangle([cx + ox - 4, y + 50, cx + ox + 4, y + 58],
                       fill=(140, 110, 70))
    draw.rectangle([x + 4, y + 66, x + w - 4, y + 71], fill=(140, 110, 70))
    draw.rectangle([x + 16, y + 30, x + 30, y + 46], fill=(250, 246, 236))
    draw.rectangle([x + w - 30, y + 30, x + w - 16, y + 46],
                   fill=(250, 246, 236))


# ------------------------------------------------------------------ layout

def draw_panel(draw, box, tag, title, body, accent, icon_fn):
    """One story panel: icon at top right, tag, headline, standfirst."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=PANEL, outline=LINE, width=1)
    draw.rectangle([x0, y0, x1, y0 + 5], fill=accent)
    ix, iy, iw, ih = x1 - 100, y0 + 16, 84, 84
    icon_fn(draw, ix, iy, iw, ih)
    inner = x0 + 18
    width = x1 - x0 - 36 - 96
    draw.text((inner, y0 + 18), tag, font=load_font(True, 14), fill=accent)
    y = y0 + 42
    y = draw_wrapped(draw, inner, y, title, load_font(True, 25), width, INK, 2)
    y += 6
    draw_wrapped(draw, inner, y, body, load_font(False, 16),
                 x1 - x0 - 36, BODY, 3)


def draw_masthead(draw):
    """Red rule, nameplate, date line and tagline."""
    draw.rectangle([0, 0, WIDTH, 10], fill=RED)
    title_font = load_font(True, 62)
    title = "THE WORLD IN ONE DAY"
    tw = draw.textlength(title, font=title_font)
    draw.text(((WIDTH - tw) / 2, 22), title, font=title_font, fill=INK)
    draw.line([MARGIN, 100, WIDTH - MARGIN, 100], fill=INK, width=2)
    draw.line([MARGIN, 104, WIDTH - MARGIN, 104], fill=INK, width=1)
    sub_font = load_font(True, 21)
    sub = "THURSDAY  3  DECEMBER  2026"
    sw = draw.textlength(sub, font=sub_font)
    draw.text(((WIDTH - sw) / 2, 112), sub, font=sub_font, fill=RED)
    tag_font = load_font(False, 16)
    tag = "Six stories that defined the day — from Beijing to Washington"
    tgw = draw.textlength(tag, font=tag_font)
    draw.text(((WIDTH - tgw) / 2, 142), tag, font=tag_font, fill=GREY)


def draw_lead(draw):
    """The lead story: Kim meets Xi, with the flags illustration."""
    lx0, ly0, lx1, ly1 = MARGIN, 176, WIDTH - MARGIN, 420
    draw.rectangle([lx0, ly0, lx1, ly1], fill=(255, 252, 244), outline=INK,
                   width=2)
    draw.rectangle([lx0, ly0, lx1, ly0 + 6], fill=RED)
    draw.text((lx0 + 22, ly0 + 20), "CHINA  •  NORTH KOREA  —  THE LEAD",
              font=load_font(True, 15), fill=RED)
    y = draw_wrapped(draw, lx0 + 22, ly0 + 48,
                     "Kim meets Xi in Beijing on first state visit in 15 years",
                     load_font(True, 40), lx1 - lx0 - 300, INK, 2)
    y += 10
    draw_wrapped(draw, lx0 + 22, y,
                 "North Korea's leader arrived in Beijing for his first "
                 "state visit to China in fifteen years. Xi Jinping and Kim "
                 "Jong Un agreed to deepen cooperation, in a warm welcome "
                 "that papers over strains on Russia and Trump.",
                 load_font(False, 18), lx1 - lx0 - 300, BODY, 4)
    icon_flags(draw, lx1 - 268, ly0 + 48, 246, 172)


def draw_panels(draw):
    """Four story panels in a 2 x 2 grid."""
    col_w = (WIDTH - 2 * MARGIN - 24) // 2
    row_h = 204
    panels = [
        (MARGIN, 432, "UNITED STATES",
         "Senate passes Epstein files bill; decision now with Trump",
         "The Senate unanimously passed the Epstein Files Transparency "
         "Act II, letting victims, states and Congress sue the Justice "
         "Department over withheld records. The House passed it 419–4.",
         RED, icon_court),
        (MARGIN + col_w + 24, 432, "MIDDLE EAST",
         "Trump clears US military aid to Syria",
         "The president authorised military assistance to Damascus, the "
         "latest step toward normalising ties after years of isolation "
         "and sanctions.",
         TEAL, icon_syria),
        (MARGIN, 432 + row_h + 14, "EUROPE  •  THE SEAS",
         "EU navy boards ship in Indian Ocean shadow-fleet swoop",
         "An EU naval force boarded a vessel in the Indian Ocean as the "
         "crackdown widens on Russia's shadow fleet of sanctions-evading "
         "tankers.",
         BLUE, icon_ship),
        (MARGIN + col_w + 24, 432 + row_h + 14, "TECHNOLOGY",
         "Nvidia chief grilled in Congress over chips reaching China",
         "Jensen Huang returned to Capitol Hill as lawmakers pressed how "
         "the firm's coveted AI chips ended up in China; its top lawyer "
         "was questioned too.",
         NAVY, icon_chip),
    ]
    for (px, py, tag, title, body, accent, icon_fn) in panels:
        draw_panel(draw, (px, py, px + col_w, py + row_h), tag, title, body,
                   accent, icon_fn)


def draw_bottom_strip(draw):
    """India story on the left, 'also today' items on the right."""
    # Panels end at 432 + 2*204 + 14 = 854. Strip runs 868-1000.
    by0 = 868
    bx0, bx1 = MARGIN, WIDTH - MARGIN
    draw.rectangle([bx0, by0, bx1, by0 + 132], fill=PANEL, outline=LINE, width=1)
    draw.rectangle([bx0, by0, bx1, by0 + 5], fill=GOLD)
    mid = (bx0 + bx1) // 2
    draw.line([mid, by0 + 14, mid, by0 + 118], fill=LINE, width=1)
    # Left: India.
    icon_parliament(draw, bx0 + 14, by0 + 18, 76, 68)
    ix = bx0 + 104
    draw.text((ix, by0 + 16), "INDIA", font=load_font(True, 14), fill=GOLD)
    draw_wrapped(draw, ix, by0 + 38,
                 "Lok Sabha passes bills to expand parliament to 850 seats "
                 "and reserve a third of them for women.",
                 load_font(True, 19), mid - ix - 16, INK, 2)
    # Right: also today.
    ax = mid + 18
    draw.text((ax, by0 + 16), "ALSO TODAY", font=load_font(True, 14), fill=RED)
    ay = by0 + 40
    for item in ("Germany plans a €6.7bn space defence package",
                 "Los Angeles opens the world's largest wildlife crossing",
                 "Haiti opens a new public hospital"):
        draw.text((ax, ay), "•  " + item, font=load_font(False, 15),
                  fill=BODY)
        ay += 26


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        os.environ.get("MAKEFUN_OUTPUT_DIR", "out"), "entry.png")
    img = Image.new("RGB", (WIDTH, HEIGHT), PAPER)
    d = ImageDraw.Draw(img)

    draw_masthead(d)
    draw_lead(d)
    draw_panels(d)
    draw_bottom_strip(d)

    src = "Sources: AP, Reuters, AFP, The Manila Times, Times Now — 3 December 2026"
    src_font = load_font(False, 13)
    sw = d.textlength(src, font=src_font)
    d.text((WIDTH - MARGIN - sw, HEIGHT - 22), src,
           font=src_font, fill=GREY)

    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    img.save(out, format="PNG")
    print(f"wrote {out} ({os.path.getsize(out)} bytes)")


if __name__ == "__main__":
    main()
