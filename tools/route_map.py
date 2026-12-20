"""Draw a north-up map of the camera track and archived map inputs, without network access."""

from pathlib import Path
import json

root = Path(__file__).resolve().parents[1]
buildings, ways, areas = json.loads((root / "build/GIS/blocks.json").read_text())
track = json.loads((root / "evidence/fireworks_clearance.json").read_text())
svg = [
    '<svg xmlns="http://www.w3.org/2000/svg" width="1340" height="760" viewBox="0 0 1340 760" font-family="Helvetica, Arial, sans-serif">',
    "<title>Futian flight route, with six positions from the Blender camera</title>",
    '<rect width="1340" height="760" fill="#101d2b"/>',
    '<defs><clipPath id="m"><rect width="760" height="760"/></clipPath></defs>',
    '<g clip-path="url(#m)"><rect width="760" height="760" fill="#172936"/>',
]


def xy(p):
    return 449 + 0.35 * p[0], 558 - 0.35 * p[1]


def line(points, color, width=1, fill="none", close=False):
    d = "M" + " ".join(f"{x:.1f},{y:.1f}" for x, y in points) + ("Z" if close else "")
    svg.append(
        f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}" stroke-linejoin="round"/>'
    )


def draw(pts, *args):
    pts = list(map(xy, pts))
    if pts and any(-120 < x < 880 and -120 < y < 880 for x, y in pts):
        line(pts, *args)


def label(x, y, words, size=16, tone="#e0edf5", weight=400, edge=False, anchor="start"):
    halo = (
        'paint-order="stroke" stroke="#10202d" stroke-width="5" stroke-linejoin="round"'
        if edge
        else ""
    )
    svg.append(
        f'<text x="{x}" y="{y}" text-anchor="{anchor}" {halo} font-size="{size}" fill="{tone}" font-weight="{weight}">{words}</text>'
    )


def badge(x, y, index, tone):
    svg.append(
        f'<circle cx="{x}" cy="{y}" r="15" fill="{tone}" stroke="#101d2b" stroke-width="2"/>'
    )
    label(x, y + 5, str(index), 16, "#101d2b", 700, anchor="middle")


for typ, p in areas:
    draw(
        p,
        "none",
        0,
        "#194356" if typ in ("water", "riverbank", "reservoir", "basin") else "#234942",
        True,
    )
for _, _, _, p, w, _ in ways:
    draw(p, "#567381" if w >= 7 else "#334a59", round(max(0.65, w * 0.26), 1))
for k, _, _, p, *_ in buildings:
    draw(
        p,
        "#172936",
        0.65,
        "#cef4f8" if k in (529086136, 535860513) else "#607b89",
        True,
    )
for col, width in [("#0c1b27", 9), ("#ffba66", 4.5)]:
    line([xy(row[3]) for row in track], col, width)
svg.append("</g>")
for number, (frame, title, detail) in enumerate(
    [
        (1, "Over Futian", "Opening descent"),
        (347, "Yitian Road", "Approach"),
        (557, "Above traffic", "Street flight"),
        (908, "Shennan Boulevard", "Banking west"),
        (1361, "Shenzhen Stock Exchange", "South facade"),
        (2054, "Civic Center reveal", "Looking south"),
    ],
    1,
):
    pt = track[frame - 1][3]
    tone = "#ffd29c"
    badge(*xy(pt), number, tone)
    y = 153 + (number - 1) * 85
    badge(823, y, number, tone)
    label(861, y + 1, title, 23, "#f3f6fa", 600)
    label(861, y + 29, detail, 17, "#9fb5c5")
    label(1287, y, f"F {frame:04}", 17, "#ffca89", 500, anchor="end")
    label(1287, y + 29, f"{pt[2]:,.1f} m", 17, "#cedce6", 400, anchor="end")
label(441, 285, "Civic Center", 18, edge=True)
label(301, 694, "Ping An Finance Centre", 18, edge=True)
label(458, 60, "Lianhuashan Park", 17, "#c6e6cd", edge=True)
label(32, 43, "N", 17, weight=700, edge=True, anchor="middle")
line([(25, 69), (32, 51), (39, 69)], "#f3f6fa", 2, "#f3f6fa", True)
line([(37, 703), (37, 710), (212, 710), (212, 703)], "#e0edf5", 3)
label(38, 694, "500 m", 16, edge=True)
label(807, 62, "Futian, Shenzhen", 36, "#f2f7f9", 600)
label(808, 94, "Camera track  /  Frame and elevation in metres", 17, "#b1c6d5")
line([(808, 651), (1288, 651)], "#30485a")
label(808, 688, "East / north in metres from 114.055° E, 22.540° N", 17, "#b1c6d5")
label(808, 721, "Map data © OpenStreetMap contributors, ODbL 1.0", 16, "#b1c6d5")
svg.append("</svg>")
(root / "media/route.svg").write_text("\n".join(svg) + "\n")
