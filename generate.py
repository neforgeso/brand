#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Generates the neforgeso brand kit: master SVGs, PNG exports, favicon.ico and the website's head icons.

The mark is a tree whose crown is a cloud. Its trunk is three book spines; the blue one in the middle is the stem of the
large forget-me-not in the crown. A ring joins four small ones: the people who keep the copies. All gaps are real (SVG
masks), so any background shows through. The wordmark is Vollkorn Bold (SIL OFL) turned into outlines here, with a small
forget-me-not in both o's, so it needs no font where it is shown.

Needs rsvg-convert (Homebrew: librsvg) and uharfbuzz (pip install uharfbuzz). Run from anywhere:
    python3 generate.py
Edit this file, not the exports.
"""
import math
import os
import re

import uharfbuzz as hb

from brandkit import export, svg, write

HERE = os.path.dirname(os.path.abspath(__file__))
NAME = "neforgeso"
CLAIM = "The library that does not forget."

NIGHT = "#0D1117"         # near-black – backgrounds
PAPER = "#E6EDF3"         # trunk and text on dark
INK = "#14202B"           # trunk and text on light
BLUE = "#6F88FF"          # forget-me-not, the one accent – on dark
BLUE_DARK = "#4F68E8"     # the accent on light backgrounds
CLOUD = "#CBD8F7"         # the crown on dark
CLOUD_LIGHT = "#C3D0F2"   # the crown on light
YELLOW = "#FFD84D"        # the eye of the flower (shapes only)
YELLOW_LIGHT = "#FFC61A"  # the same on light
REED = "#8B949E"          # muted text
GRID = "#1C232B"          # faint grid on dark
MONO = "ui-monospace, 'SF Mono', Menlo, 'DejaVu Sans Mono', Consolas, monospace"

DARK = dict(face=PAPER, crown=CLOUD, bloom=BLUE, petal="#FFFFFF", eye=YELLOW)
LIGHT = dict(face=INK, crown=CLOUD_LIGHT, bloom=BLUE_DARK, petal=BLUE_DARK, eye=YELLOW_LIGHT)

# --- mark (drawn around a 100×100 box) -------------------------------------------------------------------------------

MARK_BOX = (-5, -5.5, 110)       # x, y, size of the square that holds the mark
SMALL_BOX = (0, -0.75, 100)      # … and the small mark
CENTRE, BIG = (48, 18), 5.2      # the large flower: centre and petal radius
LOBES = ((11, 33, 9.5), (24, 24, 12), (47, 17, 15.5), (69, 20, 13), (83, 28, 11), (91, 36, 7.5),
         (20, 39, 8), (36, 41, 8.5), (52, 41, 9), (68, 41, 8.5), (81, 39, 7.5))
CORE = "M11,33 L24,20 L69,16 L91,36 L81,42 H20 Z"
RING = (52, 11, 50, 29, -7)      # rx, ry, cx, cy, tilt in degrees
NODES = (153, 115, 66, 27)       # where the four small flowers sit on the ring, in degrees
GAP = 1.6                        # width of a gap


def dot(x, y, r, color):
    return f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="{color}"/>'


def bar(x, y, w, h, color):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{color}"/>'


def line(d, color, width):
    return f'<path d="M{d}" fill="none" stroke="{color}" stroke-width="{width}"/>'


def petals(x, y, r, color, turn=0, grow=0):
    """Five petals of radius r around (x, y)."""
    out = ""
    for i in range(5):
        a = math.radians(turn - 90 + 72 * i)
        out += dot(x + r * 1.75 * math.cos(a), y + r * 1.75 * math.sin(a), r + grow, color)
    return out


def flower(x, y, r, color, eye, turn=0):
    return petals(x, y, r, color, turn) + dot(x, y, r * 0.66, eye)


def crown(color, grow=0):
    return "".join(dot(x, y, r + grow, color) for x, y, r in LOBES) + f'<path d="{CORE}" fill="{color}"/>'


def on_ring(t):
    rx, ry, cx, cy, tilt = RING
    x, y, a = rx * math.cos(math.radians(t)), ry * math.sin(math.radians(t)), math.radians(tilt)
    return cx + x * math.cos(a) - y * math.sin(a), cy + x * math.sin(a) + y * math.cos(a)


RING_PATH = " L".join("%.2f,%.2f" % on_ring(5 + 170 * i / 40) for i in range(41))
HALOS = "".join(petals(*on_ring(t), 2.5, "#000", i * 20, 1.3) + dot(*on_ring(t), 3, "#000")
                for i, t in enumerate(NODES))


def mask(key, black):
    return (f'<mask id="{key}" maskUnits="userSpaceOnUse" x="-10" y="-10" width="120" height="120">'
            f'<rect x="-10" y="-10" width="120" height="107" fill="#fff"/>{black}</mask>')


def masked(key, body):
    return f'<g mask="url(#{key})">{body}</g>'


def trunk(p, width=8):
    """Three book spines: the outer ones become branches and roots."""
    return (line("22,44 L40.6,63 V87 L24,103", p["face"], width) + line("78,44 L59.4,63 V87 L76,103", p["face"], width)
            + line("50,40 V98", p["bloom"], width))


LABELS = bar(36, 68, 8.8, 2.2, "#000") + bar(45.6, 64, 8.8, 2.2, "#000") + bar(45.6, 68, 8.8, 2.2, "#000") + \
    bar(55.2, 72, 8.8, 2.2, "#000")


def mark(p=DARK, flat=False):
    """The full mark. flat: one colour – the large flower is cut out of the crown, its eye stays."""
    hole = petals(*CENTRE, BIG, "#000") if flat else ""
    parts = mask("t", crown("#000", GAP) + LABELS + HALOS) + mask("c", line(RING_PATH, "#000", 5.4) + HALOS + hole)
    parts += (f'<clipPath id="k">{crown("#000")}</clipPath>' + mask("r", HALOS)
              + masked("t", trunk(p)) + masked("c", crown(p["crown"]))
              + masked("r", f'<g clip-path="url(#k)">{line(RING_PATH, p["bloom"], 2.2)}</g>'))
    parts += dot(*CENTRE, BIG * 0.66, p["eye"]) if flat else flower(*CENTRE, BIG, p["bloom"], p["eye"])
    for i, t in enumerate(NODES):
        x, y = on_ring(t)
        parts += petals(x, y, 2.5, p["petal"], i * 20) + (dot(x, y, 1.1, p["eye"]) if flat else
                                                          dot(x, y, 2.5 * 0.66, p["eye"]))
    return parts


def flat_mark(color):
    return mark(dict.fromkeys(DARK, color), flat=True)


def small_mark(p=DARK):
    """16–48 px: no ring, no labels, a larger flower."""
    return (mask("t", crown("#000", GAP * 1.4)) + masked("t", trunk(p, 8.6)) + crown(p["crown"])
            + flower(49.5, 26, 8, p["bloom"], p["eye"]))


def box(b):
    return f"{b[0]} {b[1]} {b[2]} {b[2]}"


def placed(body, cx, cy, width, b=MARK_BOX):
    k = width / b[2]
    return (f'<g transform="translate({cx} {cy}) scale({k:.4f}) translate({-b[0] - b[2] / 2} {-b[1] - b[2] / 2})">'
            f'{body}</g>')


def icon(rounded=True, small=False):
    r = 160 if rounded else 0
    body = placed(small_mark(), 512, 512, 860, SMALL_BOX) if small else placed(mark(), 512, 512, 820)
    return svg("0 0 1024 1024", f'<rect width="1024" height="1024" rx="{r}" fill="{NIGHT}"/>' + body)


# --- wordmark (Vollkorn Bold as outlines, 100 px, baseline at y = 80) ------------------------------------------------

SIZE = 100
FONT = os.path.join(HERE, "fonts", "Vollkorn-Bold.ttf")


def glyphs():
    """The name shaped with HarfBuzz (kerning): (path, x, extents) per letter, and the scale to SIZE."""
    font = hb.Font(hb.Face(hb.Blob.from_file_path(FONT)))
    buf = hb.Buffer()
    buf.add_str(NAME)
    buf.guess_segment_properties()
    hb.shape(font, buf, {"kern": True, "liga": False})
    out, x = [], 0
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        d, draw = [], hb.DrawFuncs()
        draw.set_move_to_func(lambda x1, y1, _: d.append(f"M{x1:g} {y1:g}"))
        draw.set_line_to_func(lambda x1, y1, _: d.append(f"L{x1:g} {y1:g}"))
        draw.set_quadratic_to_func(lambda x1, y1, x2, y2, _: d.append(f"Q{x1:g} {y1:g} {x2:g} {y2:g}"))
        draw.set_cubic_to_func(lambda x1, y1, x2, y2, x3, y3, _:
                               d.append(f"C{x1:g} {y1:g} {x2:g} {y2:g} {x3:g} {y3:g}"))
        draw.set_close_path_func(lambda _: d.append("Z"))
        font.draw_glyph(info.codepoint, draw)
        out.append((" ".join(d), x + pos.x_offset, font.get_glyph_extents(info.codepoint)))
        x += pos.x_advance
    return out, SIZE / font.face.upem


def counter(d):
    """The inside of an o: the bounds of the smaller of its two contours."""
    bounds = []
    for part in d.split("Z"):
        n = [float(v) for v in re.findall(r"-?\d+(?:\.\d+)?", part)]
        if n:
            bounds.append((min(n[::2]), max(n[::2]), min(n[1::2]), max(n[1::2])))
    return min(bounds, key=lambda b: b[1] - b[0])


def wordmark_body(p=DARK, flowers=True):
    """The name, with a small forget-me-not in both o's. Returns the body and its width; the ink starts at x = 0."""
    letters, k = glyphs()
    left = letters[0][1] + letters[0][2].x_bearing
    body = ""
    for ch, (d, x, _) in zip(NAME, letters):
        x -= left
        body += f'<path transform="translate({x * k:.2f} 80) scale({k:.4f} {-k:.4f})" d="{d}" fill="{p["face"]}"/>'
        if flowers and ch == "o":
            x0, x1, y0, y1 = counter(d)
            r = min(x1 - x0, y1 - y0) / 2 * k * 0.86 / 2.75
            body += flower((x + (x0 + x1) / 2) * k, 80 - (y0 + y1) / 2 * k, r, p["bloom"], p["eye"])
    d, x, e = letters[-1]
    return body, (x - left + e.x_bearing + e.width) * k


def wordmark(p=DARK, flowers=True):
    body, width = wordmark_body(p, flowers)
    return svg(f"-6 -2 {width + 12:.0f} 112", body)


def lockup(p=DARK):
    body, width = wordmark_body(p)
    return svg(f"0 0 {width + 142:.0f} 120", placed(mark(p), 60, 60, 120) + f'<g transform="translate(134 4)">{body}</g>')


def small_lockup(p=DARK):
    """For headers below about 200 px: the small mark, no flowers in the name."""
    body, width = wordmark_body(p, flowers=False)
    return svg(f"0 0 {width + 134:.0f} 116",
               placed(small_mark(p), 58, 58, 112, SMALL_BOX) + f'<g transform="translate(126 4)">{body}</g>')


def social():
    """1280×640: GitHub social preview, link previews."""
    body, _ = wordmark_body(DARK)
    grid = "".join(f'<line x1="{x}" y1="0" x2="{x}" y2="640" stroke="{GRID}"/>' for x in range(0, 1281, 64)) + \
           "".join(f'<line x1="0" y1="{y}" x2="1280" y2="{y}" stroke="{GRID}"/>' for y in range(0, 641, 64))
    return svg("0 0 1280 640", f'<rect width="1280" height="640" fill="{NIGHT}"/>{grid}'
               + placed(mark(), 270, 320, 380) +
               f'<text x="520" y="190" font-family="{MONO}" font-size="26" fill="{REED}">$ {NAME} --about</text>'
               f'<g transform="translate(518 208) scale(1.4)">{body}</g>'
               f'<text x="520" y="430" font-family="{MONO}" font-size="28" fill="{PAPER}">{CLAIM}</text>'
               f'<text x="520" y="476" font-family="{MONO}" font-size="24" fill="{REED}">// free software · a falkOSS project</text>',
               (1280, 640))


def favicon():
    """The small mark, transparent: for dark tabs, and with the colours for light grounds on light ones."""
    keys = dict(face="f", crown="c", bloom="b", eye="y")
    rules = lambda p: "".join(f'.{c}{{--c:{p[k]}}}' for k, c in keys.items())
    style = (f'<style>.f,.b{{stroke:var(--c)}}.c,.b,.y{{fill:var(--c)}}path.b{{fill:none}}circle.b{{stroke:none}}{rules(DARK)}'
             f'@media (prefers-color-scheme: light){{{rules(LIGHT)}}}</style>')
    body = small_mark()
    for k, c in keys.items():
        for attribute in ("fill", "stroke"):
            body = body.replace(f'{attribute}="{DARK[k]}"', f'class="{c}" {attribute}="{DARK[k]}"')
    return svg(box(SMALL_BOX), style + body)


def main():
    kit = {
        "icon": icon(),
        "icon-square": icon(rounded=False),
        "icon-small": icon(small=True),
        "mark-on-dark": svg(box(MARK_BOX), mark(DARK)),
        "mark-on-light": svg(box(MARK_BOX), mark(LIGHT)),
        "mark-black": svg(box(MARK_BOX), flat_mark("#000000")),
        "mark-white": svg(box(MARK_BOX), flat_mark("#FFFFFF")),
        "wordmark-on-dark": wordmark(DARK),
        "wordmark-on-light": wordmark(LIGHT),
        "lockup-on-dark": lockup(DARK),
        "lockup-on-light": lockup(LIGHT),
        "social": social(),
        "favicon": favicon(),
    }
    export(HERE, NAME, kit, NIGHT)
    for ground, p in (("dark", DARK), ("light", LIGHT)):
        write(os.path.join(HERE, "svg", f"{NAME}-lockup-small-on-{ground}.svg"), small_lockup(p))


if __name__ == "__main__":
    main()
