bs, ways, parks = json.load(open(R + "GIS/blocks.json"))
for oid, n, v, p, x, y, h, z, source, k in bs:
    if oid in omit or hero(x, y) or inroute(x, y) >= 155 or h <= 15:
        continue
    b = Batch()
    if oid == 304053233:
        h = 23
    close = inroute(x, y) < 95 and len(p) <= 10
    curtain(b, p, z or -0.16, h, oid % 5, close)
    b.box(x, y, h, 14, 11, 3.5, "steel")
    for i in range(3):
        for j in range(2):
            X = x - 5 + 5 * i
            Y = y + 2.6 - 5 * j
            b.box(X, Y, h + 3.5, 4.6, 4.2, 1.5, "concrete")
            b.rod((X, Y, h + 5), (X, Y, h + 5.2), 1.64, "shadow", 16)
            for k in range(6):
                b.box(X, Y, h + 5.25, 3.2, 0.06, 0.07, "alu", k * pi / 6)
    b.build((n or "Tower") + " • " + str(oid), "Building Details")
# other mapped blocks on actual developed parcels
g, extra = json.load(open(R + "GIS/landscape.json"))
tiles = defaultdict(Batch)
for p, h, x, y in extra:
    if terrain(x, y) > 5:
        continue
    b = tiles[int(x // 2200), int(y // 2200)]
    b.slab(
        p,
        -0.36,
        h,
        "wall" + str(pick(range(7, 12))),
        pick(["base", "concrete", "roof"]),
    )
for key, b in tiles.items():
    b.build("Land-use estimates " + str(key), "Background City")
del tiles
D.materials["plaza"].diffuse_color = lin("868a81")
for no in D.materials["plaza"].node_tree.nodes:
    if no.type == "MIX_RGB":
        no.inputs[1].default_value = lin("73756d")
        no.inputs[2].default_value = lin("979e96")
view(805)
save("05 Curtain walls")
