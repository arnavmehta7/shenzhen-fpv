"""Measured OSM outline. Approximate gardens, skylights and rooftop promenade.
Reference: https://pnr.sz.gov.cn/attachment/1/1285/1285348/10537364.pdf#page=176
"""

exec(compile((root / "Scripts/cloud.py").read_text(), "cloud.py", "exec"), globals())
outline = next(
    row[3] for row in json.load(open(R + "GIS/blocks.json"))[0] if row[0] == 925221215
)
ob = next(o for o in C["Secondary Buildings"].objects if o.name == "OSM  /  -1  00")
F = next(
    f
    for f in ob.data.polygons
    if len(f.vertices) == len(outline)
    and -80 < f.center.x < -20
    and 900 < f.center.y < 1180
    and abs(f.center.z - 27) < 0.1
)
ob.data.materials.append(D.materials["lawn"])
F.material_index = len(ob.data.materials) - 1
for ch in C["Building Details"].objects:
    if ch.name.startswith("Parapets • chillers"):
        cut(
            ch,
            lambda n, x, y, z: -68 < x < -41
            and 1026 < y < 1058
            and z >= 26.95
            and z < 36,
        )
b = Batch()
rng.seed(183019557)
for p, q in zip(outline, outline[1:] + outline[:1]):
    b.rod((*p, 27.34), (*q, 27.34), 0.351, "Portal copper", 5)
    b.rod((*p, 28.02), (*q, 28.02), 0.114, "Blade uplight", 5)
for k in range(88):
    y = 854.9 + 4 * k
    X = -50.64 - 0.014 * (y - 854)
    b.box(
        X, y, 27.025, 25, 3.93, 0.168, "Court paver" if k % 5 else "Civic steel", 0.014
    )
    for j in [-1, 1]:
        x = X + j * 12.7
        b.box(x, y, 27.14, 0.53, 4, 0.224, "Portal copper", 0.014)
        if k % 2 == 0:
            b.box(x, y, 27.26, 0.4, 0.4, 1.44, "Civic steel")
            b.box(x, y, 28.68, 0.66, 0.66, 0.29, "Ivory gallery")
        if k % 7 == 1:
            spot("Promenade lantern", (x, y, 31), (x - j * 4, y, 27), 340, 2.25)
        if 1020 < y < 1064:
            continue
        m = X + j * 25
        for sign in (-1, 1):
            p = (m + sign * 3.15, y - 1.982, 27.26)
            q = (m + sign * 3.15, y + 1.982, 27.26)
            a = (m, y - 1.982, 28.92)
            a1 = (m, y + 1.982, 28.92)
            b.poly(
                [p, q, a1, a],
                pick(
                    ["Amber gallery", "Screen bronze", "Civic window", "Amber gallery"]
                ),
            )
            b.rod(p, a, 0.134, "Wing seam", 5)
            b.rod(p, q, 0.16, "Soffit pearl", 5)
            b.rod(a, a1, 0.115, "Blade uplight", 5)
        for col in [17.64, 35.2, 41.56]:
            tx = X + j * col + u(-1, 1)
            ty = y + u(-0.55, 0.55)
            h = u(2.7, 5.6)
            b.rod((tx, ty, 27), (tx, ty, 27 + h), 0.209, "bark", 6)
            for q in range(5):
                cloud(
                    b,
                    tx + 1.65 * cos(q * 2.45),
                    ty + 1.63 * sin(q * 2.45),
                    27 + h + u(0.35, 2.3),
                    2.73,
                    2.89,
                    2.94,
                    pick(["leaf3", "leaf4", "leaf", "leaf2"]),
                    6,
                )
        if k % 6 == 0:
            spot(
                "Garden pools",
                (m + j * 9, y, 36.41),
                (m + j * 10, y, 27.11),
                1840,
                3.6,
                (1, 0.764, 0.425),
            )
for Y in [877, 938, 997, 1084, 1134, 1182]:
    for j in (-1, 1):
        x = -51 - 0.014 * (Y - 854) + j * 31.45
        b.box(x, Y, 27.07, 8, 7, 4.23, "Civic window")
        b.box(x, Y, 31.26, 8.63, 7.67, 0.22, "Portal copper")
        b.box(x, Y + 3.57, 29.67, 7.75, 0.124, 1.11, "Amber gallery")
        for i in range(-3, 4):
            b.box(x + i, Y + 3.65, 27.1, 0.11, 0.133, 4.22, "Civic steel")
for x in [-176, 77]:
    for y in [833, 844, 856, 873, 886]:
        spot("Plaza trees", (x, y, 11), (x, y, 0), 2207, 5.8)
b.build(
    "Shenzhen Book City • 25 m path, roof gardens and skylights", "Building Details"
)
