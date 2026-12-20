bs, ways, parks = json.load(open(R + "GIS/blocks.json"))
foot = {i: p for i, n, v, p, *a in bs}


def finish(name):
    global b
    ob = b.build(name, "Hero Buildings")
    b = Batch()
    return ob


b = Batch()
x, y = -478, -372


def ring(z, r):
    a = r * 0.57
    return [
        (x + i, y + j, z)
        for i, j in [
            (-a, -r),
            (a, -r),
            (r, -a),
            (r, a),
            (a, r),
            (-a, r),
            (-r, a),
            (-r, -a),
        ]
    ]


levels = [
    (-0.2, 38),
    (63, 37),
    (120, 34),
    (407, 29.7),
    (467, 27),
    (557, 22),
    (590, 10.5),
    (599.1, 5.8),
]
for (z, r), (Z, t) in zip(levels, levels[1:]):
    p = ring(z, r)
    q = ring(Z, t)
    for i in range(8):
        j = (i + 1) % 8
        b.poly([p[i], p[j], q[j], q[i]], "wall3" if i % 2 == 0 else "wall1")
        b.rod(
            p[i], q[i], 1.9 if z < 500 else 1.12, "chrome", 8, 1.15 if z < 500 else 0.75
        )
        for k in range(1, 9):
            f = k / 9
            b.rod(
                Vector(p[i]).lerp(Vector(p[j]), f),
                Vector(q[i]).lerp(Vector(q[j]), f),
                0.27 if i % 2 == 0 else 0.17,
                "alu",
                4,
            )
    for zz in np.arange(z + 4.5, Z, 4.5):
        pp = ring(zz, r + (t - r) * (zz - z) / (Z - z))
        for i in range(8):
            b.rod(pp[i - 1], pp[i], 0.19, "steel", 4)
b.poly(ring(599.1, 5.8), "chrome")
finish("01 • Ping An Finance Centre  /  599.1 m")
curtain(b, foot[529086136], 0, 245.8, 1, True)
curtain(b, foot[923157986], 36, 64, 3, True, False)
for x in (-705, -675, -595, -565):
    for y in (437, 490):
        b.box(x, y, -0.1, 3.8, 4, 36.1, "steel")
for x in np.arange(-717, -612, 9):
    b.rod((x, 397.4, 36), (x + 9, 397.4, 63), 0.38, "alu")
    b.rod((x + 9, 397.4, 36), (x, 397.4, 63), 0.38, "alu")
b.box(-635, 475, 246, 40, 38, 1, "steel")
for i in range(8):
    b.box(-650 + i * 4.3, 470, 247, 3.5, 10, 2, "concrete")
    b.rod((-650 + i * 4.3, 470, 249), (-650 + i * 4.3, 470, 249.3), 1.52, "shadow", 16)
finish("02 • Shenzhen Stock Exchange  /  raised podium")
curtain(b, foot[269974974], -0.1, 15, 4)
curtain(b, foot[237818420], 15, 191, 2, False, False)
finish("03 • Futian Shangri-La")
curtain(b, foot[238825588], -0.15, 18, 4)
b.slab(circ(-575, -446, 32, 32), 18, 6, "glass", "steel")
b.slab(circ(-575, -446, 28, 28), 24, 2, "glass")
finish("04 • 星河 COCO Park")
# Undulating civic roof, cylindrical red drum and square gold tower
for x in [-200, 100]:
    curtain(b, rect(x, 697, 150, 115), -0.2, 27, 4)
for x in (-285, -250, -180, -145, -88, -50, -12, 45, 80, 150, 185):
    for y in (640, 744):
        b.rod((x, y, -0.1), (x, y, 31), 1.65, "tile", 12)
b.slab(circ(-104, 709, 22, 22, 64), 0, 91.5, "red")
b.box(2, 710, 0, 42, 43, 91.5, "gold")
for j in range(43):
    z = 3 + 2 * j
    b.box(2, 710, z, 42.35, 43.35, 0.2, "amber")
    b.slab(circ(-104, 709, 22.1, 22.1, 48), z, 0.16, "red")


def wing(i, j):
    x = -50 + 243 * i
    y = 697 + 77 * j + 9 * i
    z = 31 + 33 * math.exp(-i * i * 13) + 9 * i**6 + 4 * j * j
    return (x, y, z)


for i in range(-96, 96):
    a = i / 96
    c = (i + 1) / 96
    for j in range(-8, 8):
        t = j / 8
        d = (j + 1) / 8
        b.poly([wing(a, t), wing(c, t), wing(c, d), wing(a, d)], "steel")
        if i % 2 == 0:
            b.rod(wing(a, t), wing(a, d), 0.17, "alu", 4)
    for j in (-1, 1):
        b.rod(wing(a, j), wing(c, j), 1.1, "chrome", 6)
finish("05 • 市民中心  /  Civic Centre 486 m wings")
curtain(b, foot[146862823], -0.3, 23, 0)
for j in range(2):
    for k in range(9):
        x = -275 + k * 55
        y = -854 + j * 171
        for i in range(16):
            a = i / 16
            c = (i + 1) / 16

            def arc(t, d):
                return (x + t * 55, y + d, 24 + 9 * sin(pi * t))

            b.poly(
                [arc(a, 0), arc(c, 0), arc(c, 104), arc(a, 104)],
                "alu" if i not in (7, 8) else "glass",
            )
            for d in [0, 26, 52, 78, 104]:
                b.rod(arc(a, d), arc(c, d), 0.24, "chrome", 4)
b.box(-25, -716, 23, 530, 65, 13, "glass")
for x in range(-289, 240, 8):
    b.box(x, -716, 36, 0.6, 66, 0.55, "alu")
finish("06 • Convention & Exhibition Center")
# central axis, gardens and ornamental reflecting pools
for y, length in [(440, 244), (117, 229), (905, 75)]:
    for sign in [-1, 1]:
        for j in range(4):
            b.box(
                -48 + sign * 63,
                y + length * ((j + 0.5) / 4 - 0.5),
                -0.132,
                96,
                length / 4 - 5,
                0.12,
                "lawn" if j % 2 == 0 else "park",
            )
        b.box(-48 + sign * 18, y, -0.025, 5, length, 0.02, "water")
    b.box(-48, y, -0.13, 24, length, 0.11, "tile")
b.build("Civic axis • parterre", "Terrain")
view(1)
save("03 Landmarks")
