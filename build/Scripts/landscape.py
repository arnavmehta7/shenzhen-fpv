import shapely as sh, numpy as np, json, random, math

rng = random.Random(2864)
bs, ways, parks = json.load(open("GIS/blocks.json"))
data = json.load(open("GIS/Futian.json"))
obs = [sh.Polygon(p).buffer(1) for i, n, v, p, *a in bs if len(p) >= 3]
obs.extend([sh.LineString(p).buffer(w / 2 + 0.8) for i, n, v, p, w, b in ways])
idx = sh.STRtree(obs)
trees = []
infill = []
used = set()


def tree(x, y):
    if -460 < x < -350 and 295 < y < 846 or -745 < x < -400 and 325 < y < 410:
        return
    if math.hypot(x, y) > 6800:
        return
    key = round(x / 6), round(y / 6)
    if key in used:
        return
    if len(idx.query(sh.Point(x, y), predicate="intersects")):
        return
    trees.append((round(x, 2), round(y, 2)))
    used.add(key)


for v, p in parks:
    if v in ["water", "riverbank", "basin", "reservoir", "pitch"] or len(p) < 3:
        continue
    g = sh.Polygon(p).buffer(0)
    if g.is_empty:
        continue
    a, b, c, d = g.bounds
    if abs(a) > 6500 or abs(b) > 6100:
        continue
    sh.prepare(g)
    for i in range(min(9500, int(g.area / (100 if abs(a) < 3000 else 380)))):
        x, y = rng.uniform(a, c), rng.uniform(b, d)
        if sh.contains_xy(g, x, y):
            tree(x, y)
for i, n, v, p, w, b in ways:
    if w < 5 or abs(p[0][0]) > 5000 or abs(p[0][1]) > 4200:
        continue
    for (x, y), (X, Y) in zip(p, p[1:]):
        dx = X - x
        dy = Y - y
        l = math.hypot(dx, dy)
        if l < 2:
            continue
        for side in [-1, 1]:
            for f in np.arange(4, l, 12 if abs(x) < 2400 else 21):
                j = side * (w / 2 + 3.4) / l
                tree(x + dx * f / l + dy * j, y + dy * f / l - dx * j)
for i, k, v, n, p, t in data:
    if (
        k != "landuse"
        or v not in ["commercial", "residential", "industrial", "retail"]
        or len(p) < 4
    ):
        continue
    g = sh.Polygon(p).buffer(0)
    if g.area < 2400 or g.area > 1800000:
        continue
    x, y = g.centroid.coords[0]
    if math.hypot(x, y) < 1360:
        continue
    a, b, *_ = list(g.minimum_rotated_rectangle.exterior.coords)
    theta = math.atan2(b[1] - a[1], b[0] - a[0]) % (math.pi / 2)
    if theta > math.pi / 4:
        theta -= math.pi / 2
    c = math.cos(theta)
    s = math.sin(theta)
    r = math.sqrt(g.area)
    w, d, h = (
        rng.choice(
            [(28, 15, 27), (37, 15, 33), (24, 17, 45), (46, 18, 54), (18, 15, 21)]
        )
        if v == "residential"
        else (45, 31, 15 if v == "industrial" else 29)
    )
    sh.prepare(g)
    for dx in np.arange(-r, r, w + 13):
        for dy in np.arange(-r, r, d + 17):
            X = x + dx * c - dy * s
            Y = y + dy * c + dx * s
            if not sh.contains_xy(g, X, Y):
                continue
            q = sh.Polygon(
                [
                    (X + a * c - b * s, Y + a * s + b * c)
                    for a, b in [
                        (-w / 2, -d / 2),
                        (w / 2, -d / 2),
                        (w / 2, d / 2),
                        (-w / 2, d / 2),
                    ]
                ]
            )
            if g.contains(q) and not len(idx.query(q, predicate="intersects")):
                infill.append([list(q.exterior.coords)[:-1], h, X, Y])
print(len(trees), len(infill))
json.dump([trees, infill], open("GIS/landscape.json", "w"))
