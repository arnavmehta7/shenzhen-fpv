b = Batch()
mat("Vermilion enamel", "c53221", 0.48, 0.26, 0.53)
for j in range(128):
    a = j * pi / 64
    b.box(
        -104 + 22.36 * cos(a),
        709 + 22.36 * sin(a),
        30,
        0.91,
        0.28,
        62,
        "Vermilion enamel" if j % 8 else "Brass edge",
        a,
    )
for j in range(4):
    a = j * pi / 2
    c = cos(a)
    q = sin(a)
    d = 21.45 + 0.5 * (j % 2)
    for i in range(-20, 21):
        b.box(
            2 + d * c - i * q,
            710 + d * q + i * c,
            30,
            0.67,
            0.27,
            62,
            "Brass edge" if i % 5 == 0 else "Veneer",
            a,
        )
for z in range(32, 93, 3):
    b.slab(
        circ(-104, 709, 22.95, 22.95, 96),
        z,
        0.27,
        "Graphite" if z % 2 else "Vermilion enamel",
    )
    b.box(2, 710, z, 44, 45, 0.24, "Brass edge")
for x, y in [(-104, 709), (2, 710)]:
    for j in range(13):
        b.box(x - 12 + 2 * j, y, 91.55, 1.4, 22, 1.48, "Parapet")
for z, r in [(120, 34), (407, 29.7), (467, 27), (557, 22)]:
    for j in range(8):
        a = j * pi / 4
        for k in range(5):
            d = r * (1.01 if j % 2 == 0 else 1.12) + 0.34
            b.box(
                -478 + d * cos(a),
                -372 + d * sin(a),
                z + k * 0.54,
                0.54,
                r * (1.12 if j % 2 == 0 else 0.59),
                0.24,
                "Cool rib" if k == 0 else "Anodized",
                a,
            )
b.build("Lantern screens and plant floors", "Building Details")
s.render.image_settings.color_depth = "8"
b = Batch()


def skin(i, j):
    return (
        -50 + 243 * i,
        697 + 77 * j + 9 * i,
        31.25 + 33 * math.exp(-i * i * 13) + 9 * i**6 + 4 * j * j,
    )


for k in range(-48, 48):
    for j in range(-7, 8):
        b.rod(
            skin(k / 48, j / 8),
            skin((k + 1) / 48, j / 8),
            0.13,
            "Anodized" if j % 4 else "Frit",
            4,
        )
for x, y in [(-104, 709), (2, 710)]:
    for j in range(4):
        a = j * pi / 2
        for t in range(-5, 6):
            b.box(
                x + 14 * cos(a) - t * 2.5 * sin(a),
                y + 14 * sin(a) + t * 2.5 * cos(a),
                91.58,
                0.75,
                2.2,
                2.2,
                "Graphite",
                a,
            )
        b.box(x + 14 * cos(a), y + 14 * sin(a), 93.82, 1, 29, 0.24, "Brass edge", a)
for oid, _, _, p, x, y, h, z, *rest in bs:
    if oid in ids or not (95 < h < 260 and -620 < x < -280 and 350 < y < 820):
        continue
    if min(hypot(X - x, Y - y) for X, Y in p) < 14:
        continue
    for j in range(4):
        b.box(x - 6 + j * 4, y + 7, h + 0.05, 3.6, 4, 2.3, "Parapet")
        b.rod(
            (x - 6 + j * 4, y + 7, h + 2.35),
            (x - 6 + j * 4, y + 7, h + 2.62),
            1.46,
            "Isolator",
            12,
        )
b.build("Roof seams and screened cooling banks", "Building Details")
