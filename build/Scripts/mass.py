bs, ways, parks = json.load(open(R + "GIS/blocks.json"))
tiles = defaultdict(Batch)
acc = Batch()
count = defaultdict(int)
for oid, n, v, p, x, y, h, z, source, k in bs:
    if oid in omit or hero(x, y) or len(p) < 3:
        continue
    r = hypot(x, y)
    if r < 2100 and inroute(x, y) < 155 and h > 15:
        continue
    count[source] += 1
    off = terrain(x, y)
    z = z or -0.38
    if h <= z:
        continue
    m = "wall" + str(
        pick(
            range(7)
            if (
                h >= 100
                or v in ["office", "commercial", "hotel"]
                or (r < 1400 and h > 34)
            )
            else range(7, 12)
        )
    )
    b = tiles[(int(x // 1150), int(y // 1150))]
    b.slab(p, z + off, h - z, m, pick(["roof", "concrete", "roof", "tile", "base"]))
    if r < 2300 and h > 18:
        size = min(
            13,
            max(
                2,
                math.sqrt(
                    abs(
                        sum(a * d - bb * c for (a, bb), (c, d) in zip(p, p[1:] + p[:1]))
                        * 0.5
                    )
                )
                * 0.25,
            ),
        )
        acc.box(x, y, h + off, size, size * 0.85, u(2, 5), "concrete")
        for i in range(3):
            acc.box(
                x + (i - 1) * size * 0.3,
                y - size * 0.66,
                h + off,
                size * 0.22,
                size * 0.26,
                1.3,
                "steel",
            )
        if h > 90:
            for (a, bb), (c, d) in zip(p, p[1:] + p[:1]):
                acc.strip(a, bb, c, d, h + off, 0.45, "alu", 1.2)
            acc.rod((x, y, h + off), (x, y, h + off + u(8, 19)), 0.23, "chrome")
for (i, j), b in tiles.items():
    b.build(
        "OSM  /  %02d  %02d" % (i, j),
        "Background City"
        if max(abs(i + 0.5), abs(j + 0.5)) > 2
        else "Secondary Buildings",
    )
acc.build("Parapets • chillers • communication masts", "Building Details")
s["OSM counts"] = str(dict(count))
del tiles, acc, b
b = Batch()
for v, p in parks:
    if len(p) < 3:
        continue
    m = (
        "water"
        if v in ("water", "riverbank", "reservoir", "basin")
        else pick(["park", "woods", "lawn", "park"])
    )
    b.poly(
        [
            (x, y, -0.121 + (0.025 if m == "water" else 0) + 0.01 * rng.random())
            for x, y in p
        ],
        m,
    )
b.build("Park & water polygons", "Terrain")
b = Batch()
a = Batch()
for oid, n, v, p, w, bridge in ways:
    if oid in skipway:
        continue
    z = -0.065 + min(w, 25) * 0.001 + u(0, 0.005)
    for (x, y), (X, Y) in zip(p, p[1:]):
        if inroute((x + X) / 2, (y + Y) / 2) < 18 and (w < 4 or n in route_names):
            continue
        b.strip(x, y, X, Y, z, w, "tarmac" if w >= 4 else "tile")
        if w >= 7 and abs(x) < 2700 and abs(y) < 2700:
            for side in [-1, 1]:
                l = max(0.01, hypot(X - x, Y - y))
                dx = side * (Y - y) * w * 0.46 / l
                dy = side * (x - X) * w * 0.46 / l
                a.strip(x + dx, y + dy, X + dx, Y + dy, z + 0.004, 0.15, "line")
b.build("Street network • Futian", "Roads")
a.build("CBD • shoulders", "Road Markings")
del a, b
view(1)
save("02 District")
