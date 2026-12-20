"""Physical mullion caps, terrace edge, crown and rooftop detail along the new approach."""

bs, _, _ = json.load(open(R + "GIS/blocks.json"))
p = next(rec[3] for rec in bs if rec[0] == 529086136)
(x, y), (X, Y) = p[:2]
L = hypot(X - x, Y - y)
a = atan2(Y - y, X - x)
c = cos(a)
q = sin(a)
b = Batch()


def trim(i, j, z, w, d, h, m):
    b.box(x + i * c + j * q, y + i * q - j * c, z, w, d, h, m, a)


def light(n, hex, power):
    mat(n, hex, 0.36, 0.235, power)


light("Brushed champagne", "c4ab94", 0.17)
light("Blade • pearl edge", "acd5fc", 0.46)
light("Blade • warm inlay", "ffcf91", 1.03)
light("Ribbon • soft gold", "ffcd86", 2.65)
light("Blade • cool rim", "8bc9ff", 1.35)
light("Plant deck • grille", "536783", 0.075)
light("Plant deck • aluminium", "99aec3", 0.105)
light("Plant deck • gasket", "182942", 0.029)
n = round(L / 1.68)
dx = L / n
for j in range(n + 1):
    d = j * dx
    if j % 4 == 0 or j == n:
        trim(d, 0.392, 64.0, 0.31, 0.205, 181.9, "Brushed champagne")
        trim(d, 0.493, 64.0, 0.198, 0.023, 181.9, "Blade • pearl edge")
        trim(d - 0.114, 0.512, 64, 0.044, 0.032, 181.9, "Blade • warm inlay")
        for k in range(13):
            trim(
                d + 0.092, 0.516, 65 + 13.9 * k, 0.039, 0.042, 13.48, "Blade • cool rim"
            )
    else:
        trim(d, 0.177, 64, 0.042, 0.026, 181.7, "Plant deck • aluminium")
nf = round((245.8 - 7) / 4.1)
dz = (245.8 - 7) / nf
for floor in range(14, nf):
    z = 7 + floor * dz
    trim(L / 2, 0.198, z + 0.497, L, 0.06, 0.048, "Plant deck • aluminium")
    if floor % 14 == 13:
        trim(L / 2, 0.58, z + 0.72, L, 0.12, 0.087, "Blade • warm inlay")
        trim(L / 2, 0.59, z + 0.93, L, 0.11, 0.041, "Blade • pearl edge")
    for j in range(0, n, 3):
        d = dx * j
        if rng.random() < 0.24:
            trim(
                d + dx * 0.5,
                0.088,
                z + dz * 0.81,
                dx * 0.85,
                0.05,
                0.066,
                "Blade • warm inlay",
            )
trim(L / 2, 0.352, 245.97, L + 0.6, 0.264, 0.81, "Plant deck • aluminium")
trim(L / 2, 0.522, 246.065, L + 0.78, 0.09, 0.185, "Ribbon • soft gold")
trim(L / 2, 0.532, 246.64, L + 0.78, 0.075, 0.07, "Blade • cool rim")
for j in range(n + 1):
    trim(j * dx, 0, 246.64, 0.052, 0.053, 0.57, "Blade • pearl edge")
trim(L / 2, 0, 247.21, L, 0.052, 0.061, "Plant deck • aluminium")
for j in range(8):
    X = -650 + j * 4.3
    for off in [-3.2, 0, 3.2]:
        for k in range(7):
            b.box(
                X, 464.92, 247.1 + 0.239 * k, 3.34, 0.15, 0.084, "Plant deck • grille"
            )
        b.rod(
            (X, 470 + off, 249.02),
            (X, 470 + off, 249.33),
            1.46,
            "Plant deck • gasket",
            32,
        )
        for k in range(8):
            b.box(
                X,
                470 + off,
                249.35,
                2.9,
                0.037,
                0.038,
                "Plant deck • aluminium",
                k * pi / 8,
            )
        for rad in [0.4, 0.92, 1.39]:
            for k in range(18):
                phase = k * pi / 9
                b.rod(
                    (X + rad * cos(phase), 470 + off + rad * sin(phase), 249.39),
                    (
                        X + rad * cos(phase + pi / 9),
                        470 + off + rad * sin(phase + pi / 9),
                        249.39,
                    ),
                    0.018,
                    "Plant deck • aluminium",
                    4,
                )
for y1 in [458.2, 459.05, 460.1]:
    b.rod((-651, y1, 247.24), (-617, y1, 247.24), 0.255, "Plant deck • aluminium", 16)
    for X in range(-651, -615, 3):
        b.box(X, y1, 247, 0.17, 0.68, 0.57, "Plant deck • grille")
for j in range(16):
    b.box(-654 + j * 2.43, 456.12, 247.02, 1.55, 0.105, 0.037, "Blade • warm inlay")
for X in [-654.2, -616.8]:
    for Y in [456.4, 492.5]:
        b.box(X, Y, 247, 0.24, 0.23, 1.46, "Plant deck • grille")
        b.rod((X, Y, 248.46), (X, Y, 248.79), 0.16, "Beacon", 10)
b.build("SZSE • south fins, crown rail and roof plant", "Building Details")
