a = Batch()
b = Batch()
c = Batch()
d = Batch()


def axis(y):
    return -398 - 0.012 * (y - 480)


def side(y):
    return 361.5 + (y + 523) * 0.022


def skip(y):
    return any(abs(y - k) < 19 for k in (806, 594, 283, 49, -60, -282))


def tape(p, w, z, m, b):
    for (x, y), (X, Y) in zip(p, p[1:]):
        b.strip(x, y, X, Y, z, w, m)


def path(off):
    return [(axis(y) + off, y) for y in (-940, 1310)]


for j in (-1, 1):
    tape(path(j * 7), 12, 0, "asphalt", a)
    for i in range(-910, 1300, 8):
        if skip(i):
            continue
        for k in (5.15, 8.75):
            x = axis(i) + j * k
            b.strip(x, i, x - 0.04, i + 3.15, 0.018, 0.15, "line")
    for k in (1.6, 12.4):
        tape(path(k * j), 0.15, 0.019, "line" if k > 5 else "amber", b)
    for i in range(-920, 1300, 5):
        if skip(i):
            continue
        x = axis(i) + j * 13.15
        if j < 0 and 340 < i < 555:
            continue
        c.box(x, i, 0, 0.38, 5, 0.23, "concrete", 0.012)
        d.box(x + j * 4.6, i, -0.10, 9, 4.98, 0.29, "plaza", 0.012)
        if i % 25 == 0:
            for k in range(7):
                c.box(x - j * 0.48, i + k * 0.113, 0.014, 0.44, 0.07, 0.02, "black")
for y in range(-910, 1300, 4):
    if skip(y):
        continue
    x = axis(y)
    c.box(x, y, -0.05, 2.5, 4, 0.35, "tile", 0.012)
    c.box(x, y, 0.3, 2.14, 4, u(0.62, 0.86), "leaf", 0.012)
for y in (593, 806, 279, 50, -280):
    a.box(axis(y), y, -0.033, 135, 24, 0.034, "asphalt")
    for j in (-1, 1):
        for i in range(-13, 14):
            b.box(axis(y) + i, y + j * 15, 0.023, 0.54, 5, 0.012, "line")
        b.box(axis(y) + j * 7, y - j * 19, 0.022, 11.7, 0.53, 0.013, "line")
        for k in [-3.5, -7, -10.5]:
            x = axis(y) + k
            for Y in (y + 29, y + 72):
                b.box(x, Y, 0.022, 0.23, 4, 0.008, "line")
                b.poly(
                    [
                        (x - 1, Y - 1, 0.033),
                        (x, Y - 3.25, 0.033),
                        (x + 1, Y - 1, 0.033),
                    ],
                    "line",
                )
# Shennan • 4+4 lanes
for y in [290, 266]:
    a.strip(-1120, y - 12, 680, y + 26, 0.004, 15, "asphalt")
    for i in range(-1100, 675, 8):
        if abs(i + 400) < 20:
            continue
        for k in (-3.65, 0, 3.65):
            b.strip(
                i,
                y + (i + 550) * 0.0211 + k,
                i + 3.5,
                y + (i + 550) * 0.0211 + k + 0.074,
                0.025,
                0.15,
                "line",
            )
# turn
curve = (
    [(-404.6, 539.3), (-413, 502.5), (-414.1, 479), (-414.56, 397.59)]
    + [
        (-448 + 33.44 * cos(j * pi / 48), 397.59 - 34.44 * sin(j * pi / 48))
        for j in range(1, 25)
    ]
    + [(-747, 356.6), (-860, 354)]
)
for i, ((x, y), (X, Y)) in enumerate(zip(curve, curve[1:])):
    l = hypot(X - x, Y - y)
    dx = (Y - y) / l
    dy = (x - X) / l
    a.strip(x, y, X, Y, 0.009, 10.3, "asphalt")
    a.slab(circ(x, y, 5.16, 5.16, 20), -0.08, 0.088, "asphalt")
    for j in [-1, 1]:
        if i < 2 or (j == -1 and i == 2):
            continue
        b.strip(
            x + j * dx * 4.7,
            y + j * dy * 4.7,
            X + j * dx * 4.7,
            Y + j * dy * 4.7,
            0.027,
            0.16,
            "line",
        )
        c.strip(
            x + j * dx * 5.26,
            y + j * dy * 5.26,
            X + j * dx * 5.26,
            Y + j * dy * 5.26,
            0.008,
            0.52,
            "tile",
            0.22,
        )
        c.strip(
            x + j * dx * 6.4,
            y + j * dy * 6.4,
            X + j * dx * 6.4,
            Y + j * dy * 6.4,
            0.009,
            1.72,
            "leaf",
            0.82,
        )
        if i > 26:
            for k in range(int(l / 8)):
                b.strip(
                    x - k * 8,
                    y - k * 0.175,
                    x - k * 8 - 3.5,
                    y - k * 0.175 - 0.077,
                    0.025,
                    0.145,
                    "line",
                )
for X, Y in [(-414, 406), (-455, 363), (-518, 362)]:
    for i in range(-5, 6):
        b.box(
            X + i * (X == -414),
            Y + i * (X != -414),
            0.03,
            0.49 if X == -414 else 4.2,
            4.2 if X == -414 else 0.49,
            0.009,
            "line",
        )
for j in range(300):
    x = u(-573, -443)
    y = side(x) + pick([-1, 1]) * u(5.85, 7.1)
    c.box(x, y, u(0.81, 0.88), 0.27, 0.29, 0.23, pick(["flowers", "red", "leaf2"]))
a.build("Yitian • Shennan • exit radius 34 m", "Roads")
b.build("Thermoplastic paint • crossings and direction arrows", "Road Markings")
c.build("Curbs, trench drains & planted median", "Infrastructure")
d.build("Stone promenade modules", "Roads")
font = D.fonts.load(R + "Assets/Signs.ttf")
font.pack()


def label(x, y, z, txt, h, m="white", a=pi):
    cu = D.curves.new(txt, "FONT")
    cu.body = txt
    cu.font = font
    cu.align_x = "CENTER"
    cu.align_y = "CENTER"
    cu.size = h
    cu.extrude = 0.012
    cu.materials.append(D.materials[m])
    o = obj(txt, cu, "Street Furniture")
    o.location = (x, y, z)
    o.rotation_euler = (pi / 2, 0, a)


b = Batch()
for y in (561, 402, 180, -92):
    x = axis(y) - 14
    b.rod((x, y, 0.15), (x, y, 9.6), 0.2, "steel", 12)
    for z in [7.85, 9.27]:
        b.rod((x, y, z), (x + 10, y, z), 0.1, "alu")
    cx = x + 5.7
    b.box(cx, y, 7.21, 9.1, 0.32, 3.12, "tile")
    b.box(cx, y + 0.17, 7.28, 8.92, 0.08, 2.98, "blue")
    label(cx + 2.25, y + 0.23, 9.42, "益田路", 1)
    label(cx + 2.25, y + 0.23, 8.55, "Yitian Rd", 0.52)
    label(cx + 2.25, y + 0.23, 7.86, "↑", 0.85)
    label(cx - 2.1, y + 0.23, 9.42, "深南大道", 0.92)
    label(cx - 2.1, y + 0.23, 8.54, "Shennan Blvd", 0.47)
    label(cx - 2.1, y + 0.23, 7.86, "→", 0.84)
    b.box(cx, y + 0.22, 7.4, 0.04, 0.035, 2.71, "white")
mat("green signal", "16ff87", 0, 0.2, 4)
mat("stop", "ff2916", 0, 0.2, 4)
for y in (571, 783, 251, 23, -305):
    for j in [-1, 1]:
        x = axis(y) + 14 * j
        b.rod((x, y, 0), (x, y, 7.7), 0.17, "steel")
        b.rod((x, y, 7.5), (x - j * 10, y, 7.5), 0.11, "steel")
        for off in (4, 8):
            X = x - j * off
            b.box(X, y, 6.48, 0.58, 0.56, 1.76, "black")
            for k in range(3):
                z = 6.83 + k * 0.54
                b.rod(
                    (X, y, z),
                    (X, y + 0.32, z),
                    0.198,
                    "green signal" if k == 0 else "shadow",
                    12,
                )
for j in [-1, 1]:
    for y in range(-325, 932, 27):
        if skip(y) or 333 < y < 551 and j < 0:
            continue
        x = axis(y) + j * 14.75
        b.rod((x, y, 0.14), (x, y, 10), 0.135, "steel", 8, 0.086)
        b.rod((x, y, 10), (x - 4 * j, y, 11.8), 0.093, "alu", 8)
        b.box(x - 4.47 * j, y, 11.78, 1.42, 0.46, 0.22, "steel")
        b.box(x - 4.47 * j, y, 11.72, 1.18, 0.37, 0.07, "warm")
for x in range(-728, -442, 27):
    y = side(x) + 7.7
    b.rod((x, y, -0.2), (x, y, 10), 0.14, "steel", 8, 0.078)
    b.rod((x, y, 10), (x, y - 3, 11), 0.08, "alu")
    b.box(x, y - 3.3, 11, 0.48, 1.3, 0.18, "white")
for x, y in [(-423, 632), (-377, 496), (-423, 710)]:
    b.box(x, y, 0.14, 0.22, 12, 3.35, "obsidian")
    b.box(x + 1.1, y, 3.48, 3, 12.5, 0.19, "steel")
    b.box(x + 1.1, y, 3.43, 3.05, 12.55, 0.08, "warm")
    b.box(x + 0.65, y, 0.56, 0.57, 9, 0.16, "alu")
    for k in range(-5, 6, 2):
        b.box(x + 0.2, y + k, 0.14, 0.2, 0.16, 3.4, "chrome")
    label(x + 0.48, y, 2.67, "益田路  Yitian Rd    公交站", 0.56, "white", pi / 2)
# arcade commercial edge
for x, y, txt in [
    (-435, 543, "中国银行    BANK OF CHINA"),
    (-437, 651, "咖啡     COFFEE"),
    (-439, 431, "深圳证券     SHENZHEN"),
    (-437, 706, "地铁    METRO"),
]:
    b.box(x - 5, y, -0.18, 12, 32, 6.9, "obsidian")
    b.box(x + 1.4, y, 5.12, 0.43, 32, 1.43, "steel")
    label(x + 1.65, y, 5.81, txt, 0.94, "warm", pi / 2)
    for j in range(-15, 16, 2):
        b.box(x + 1.12, y + j, 0, 0.3, 0.16, 5.2, "alu")
        b.box(
            x + 1.09,
            y + j + 0.96,
            0.33,
            0.11,
            1.73,
            4.5,
            pick(["lobby", "obsidian", "glass"]),
        )
        b.box(x + 1.15, y + j + 0.96, 4.53, 0.14, 1.78, 0.09, "warm")
    b.box(x + 2, y, 5, 3.5, 32, 0.21, "alu")
b.build("Signals • street lamps • transit • retail", "Street Furniture")
view(707)
save("06 Yitian")
