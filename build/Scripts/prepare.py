import numpy as np, json, shapely as sh, random, math, re
from collections import Counter

random.seed(145)


def num(x, d=0):
    try:
        return float(re.search(r"[\d.]+", str(x))[0])
    except:
        return d


def xy(geom):
    return [[round(x, 2), round(y, 2)] for x, y in geom.coords]


data = json.load(open("GIS/Futian.json"))
ways = []
bs = []
parks = []
for oid, k, v, n, p, t in data:
    x, y = p[0]
    r = math.hypot(x, y)
    if k == "highway":
        if v in [
            "steps",
            "corridor",
            "elevator",
            "construction",
            "proposed",
            "platform",
        ]:
            continue
        if t.get("layer", "") in ("-1", "-2", "-3"):
            continue
        w = (
            num(t.get("width"))
            or num(t.get("lanes")) * 3.25
            or dict(
                primary=11,
                secondary=9,
                trunk=12,
                motorway=12,
                tertiary=8,
                residential=6,
                footway=2,
                path=1.5,
                cycleway=2,
                service=4,
            ).get(v, 5)
        )
        if v in ("primary", "trunk", "secondary") and t.get("oneway") != "yes":
            w = max(15, w)
        if r > 3000 and w < 4:
            continue
        ways.append(
            [
                oid,
                n,
                v,
                xy(sh.LineString(p).simplify(0.45 if r < 1800 else 2)),
                min(w, 36),
                t.get("bridge") == "yes",
            ]
        )
        continue
    if len(p) < 4 or p[0] != p[-1]:
        continue
    b = sh.Polygon(p)
    if not b.is_valid:
        b = b.buffer(0)
    if b.geom_type != "Polygon" or b.is_empty:
        continue
    x, y = b.centroid.coords[0]
    r = math.hypot(x, y)
    if k in ["landuse", "natural", "leisure", "waterway"]:
        if (
            v
            in [
                "park",
                "grass",
                "forest",
                "wood",
                "garden",
                "scrub",
                "meadow",
                "water",
                "riverbank",
                "reservoir",
                "basin",
                "recreation_ground",
                "pitch",
                "village_green",
            ]
            and b.area > 80
        ):
            parks.append([v, xy(b.simplify(1.5).exterior)[:-1]])
        continue
    if (
        not k.startswith("building")
        or v in ("roof", "underground", "construction", "ruins", "no")
        or b.area < (34 if r < 3000 else 65)
    ):
        continue
    if k == "building:part" and r > 2500:
        continue
    if r > 8100 and b.area < 200:
        continue
    h = num(t.get("height")) or num(t.get("building:levels")) * (
        3.9 if v in ["commercial", "office"] else 3.16
    )
    if not h:
        if v in ["garage", "garages", "hut", "shed", "service", "kiosk"]:
            h = 4
        elif b.area > 5000:
            h = random.choice([12, 18, 24, 27])
        elif b.area < 300:
            h = random.choice([6, 9, 12, 15, 21, 24])
        elif v == "apartments" or (
            r < 2200 and b.area > 550 and v not in ["school", "hospital", "retail"]
        ):
            h = random.choice([33, 48, 60, 78, 90, 105])
        else:
            h = random.choice([12, 18, 21, 27, 30, 39, 45, 60])
        source = "estimate"
    else:
        source = "height" if t.get("height") else "levels"
    if h > 660 or h < 2:
        continue
    if r > 2200:
        b = b.simplify(2 if r < 4000 else 3.5)
    else:
        b = b.simplify(0.42)
    if b.is_empty:
        continue
    q = b.representative_point()
    bs.append(
        [
            oid,
            n,
            v,
            xy(b.exterior)[:-1],
            round(q.x, 2),
            round(q.y, 2),
            h,
            num(t.get("min_height")),
            source,
            k,
        ]
    )
print(len(bs), len(ways), len(parks), Counter(a[8] for a in bs))
json.dump(
    [bs, ways, parks],
    open("GIS/blocks.json", "w"),
    ensure_ascii=False,
    separators=(",", ":"),
)
