"""Generates assets/memphis.svg - a seamless Memphis-style tile.

Shapes are laid out in a W x H tile and drawn 9 times (offset by +-W/+-H)
so anything crossing an edge wraps around and the tile repeats seamlessly.
Run:  python3 tools/make_bg.py
"""
import math
import random
from pathlib import Path

W, H = 930, 960

BG = "#fcefdf"
BLUE = "#3ec0ec"
YELLOW = "#fdc51a"
PINK = "#f7279c"
ROSE = "#ea3f7d"
ORANGE = "#f8792a"
GREEN = "#1eb05a"
PURPLE = "#5a3ed6"
ZIG = "#3b48e0"

rnd = random.Random(7)


def poly(points, fill, extra=""):
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    return f'<polygon points="{pts}" fill="{fill}"{extra}/>'


def zigzag(x0, y0, x1, y1, teeth, amp, width=7):
    dx, dy = x1 - x0, y1 - y0
    length = math.hypot(dx, dy)
    ux, uy = dx / length, dy / length
    nx, ny = -uy, ux
    pts = []
    for i in range(teeth * 2 + 1):
        t = i / (teeth * 2)
        s = amp if i % 2 else -amp
        pts.append((x0 + dx * t + nx * s, y0 + dy * t + ny * s))
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return (f'<path d="{d}" fill="none" stroke="{ZIG}" stroke-width="{width}" '
            f'stroke-linejoin="miter" stroke-miterlimit="10"/>')


def confetti(cx, cy, rx, ry, n):
    out = []
    for _ in range(n):
        # denser towards the middle, ragged edge
        a = rnd.uniform(0, 2 * math.pi)
        r = math.sqrt(rnd.random()) * rnd.uniform(0.85, 1.05)
        x, y = cx + math.cos(a) * rx * r, cy + math.sin(a) * ry * r
        ang = rnd.choice([rnd.uniform(-20, 20), rnd.uniform(70, 110), rnd.uniform(0, 180)])
        L = rnd.uniform(11, 17)
        out.append(
            f'<rect x="{x - L / 2:.1f}" y="{y - 1.8:.1f}" width="{L:.1f}" height="3.6" rx="1.8" '
            f'fill="{PURPLE}" transform="rotate({ang:.0f} {x:.1f} {y:.1f})"/>')
    return "\n".join(out)


# ---------------------------------------------------------------- shapes
s = []

# Dot fields (drawn first, shapes sit on top). Dots on a slightly rotated grid.
dot_regions = [
    [(0, 0), (95, 0), (235, 150), (235, 330), (60, 590), (0, 590)],          # left column
    [(505, 300), (575, 105), (830, 215), (935, -20), (1140, 50),
     (1120, 170), (960, 305)],                                                # top centre band
    [(0, 680), (120, 690), (330, 830), (310, 900), (0, 900)],                # bottom left band
    [(620, 760), (880, 680), (1015, 790), (1010, 935), (630, 935)],          # bottom centre band
    [(460, 560), (560, 520), (560, 700), (470, 700)],                        # under the card
]
dots_layer = ('<g clip-path="url(#dotclip)"><rect x="-%d" y="-%d" width="%d" height="%d" '
              'fill="url(#dots)"/></g>' % (W, H, W * 3, H * 3))

# A. Blue circle with yellow shadow, pink band and zigzag (crosses the top/bottom edge)
cx, cy, r = 285, 945, 168
s.append('<g clip-path="url(#bandclip)">'
         f'<circle cx="{cx + 28}" cy="{cy + 14}" r="{r}" fill="{YELLOW}"/>'
         f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{BLUE}"/></g>')
s.append(poly([(150, 790), (485, 1012), (482, 1050), (148, 830)], PINK))
s.append(zigzag(352, 1052, 560, 862, 6, 11))

# B. Prism (top centre / bottom right, crosses the top edge)
s.append(poly([(560, -60), (800, 85), (826, 205), (574, 42)], BLUE))
s.append(poly([(560, -60), (935, -198), (800, 85)], YELLOW))
s.append(poly([(935, -198), (1010, -110), (826, 205), (800, 85)], ROSE))

# C. Pyramid (left)
s.append(poly([(80, 115), (33, 447), (150, 340)], YELLOW))
s.append(poly([(80, 115), (150, 340), (282, 410)], ORANGE))
s.append(poly([(33, 447), (150, 340), (282, 410), (165, 527)], PINK))

# D. Pink half disc with yellow shadow
s.append('<g clip-path="url(#halfclip)">'
         f'<circle cx="438" cy="262" r="118" fill="{YELLOW}"/>'
         f'<circle cx="430" cy="290" r="118" fill="{PINK}"/></g>')

# E. Green half disc with yellow ring (mostly behind the card)
s.append(f'<circle cx="690" cy="392" r="160" fill="{YELLOW}"/>')
s.append(f'<circle cx="690" cy="410" r="158" fill="{GREEN}"/>')

# F. Triangle block below the card
s.append(poly([(548, 545), (720, 545), (548, 728)], ORANGE))
s.append(poly([(560, 737), (885, 737), (885, 700), (730, 560), (560, 730)], YELLOW))
s.append(poly([(745, 545), (885, 545), (885, 737)], PINK))

# G. Cube (bottom left)
s.append(poly([(215, 655), (312, 528), (387, 680), (290, 806)], BLUE))
s.append(poly([(312, 528), (470, 548), (536, 690), (387, 680)], PINK))
s.append(poly([(387, 680), (536, 690), (447, 816), (290, 806)], YELLOW))

# Confetti cloud over pyramid base and cube
s.append(confetti(255, 520, 200, 210, 300))
s.append(confetti(370, 650, 120, 95, 70))

# Zigzag below the card
s.append(zigzag(442, 806, 668, 676, 8, 11))
# small zigzag peeking at the card's bottom edge
s.append(zigzag(770, 640, 820, 612, 2, 9))

shapes = "\n".join(s)

offsets = [(dx, dy) for dx in (-W, 0, W) for dy in (-H, 0, H)]
# clipPath may only contain shapes, so the offsets are baked into the points
dot_clip_all = "\n".join(
    "<polygon points=\"%s\"/>" % " ".join(f"{x + dx},{y + dy}" for x, y in reg)
    for reg in dot_regions for dx, dy in offsets)

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>
  <pattern id="dots" width="33" height="33" patternUnits="userSpaceOnUse" patternTransform="rotate(-28)">
    <circle cx="16" cy="16" r="5.2" fill="{PURPLE}"/>
  </pattern>
  <clipPath id="dotclip">{dot_clip_all}</clipPath>
  <!-- circle A is cut off along the upper side of the pink band -->
  <clipPath id="bandclip"><polygon points="100,800 600,1135 600,1300 0,1300 0,800"/></clipPath>
  <!-- half disc D is cut along a diagonal -->
  <clipPath id="halfclip"><polygon points="495,170 360,402 200,402 200,100 495,100"/></clipPath>
  <g id="tile">
{shapes}
  </g>
</defs>
<rect width="{W}" height="{H}" fill="{BG}"/>
{dots_layer}
''' + "\n".join(f'<use href="#tile" xlink:href="#tile" x="{dx}" y="{dy}"/>' for dx, dy in offsets if (dx, dy) != (0, 0)) + \
    '\n<use href="#tile" xlink:href="#tile"/>\n</svg>\n'

out = Path(__file__).resolve().parent.parent / "assets" / "memphis.svg"
out.parent.mkdir(exist_ok=True)
out.write_text(svg)
print(f"wrote {out} ({len(svg) // 1024} KB)")
