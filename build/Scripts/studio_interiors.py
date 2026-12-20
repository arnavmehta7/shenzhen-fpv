def fit(p, base, h, kind):
    b = Batch()
    if sum(x * Y - y * X for (x, y), (X, Y) in zip(p, p[1:] + p[:1])) < 0:
        p = p[::-1]
    top = base if base == 36 else base + 7
    n = max(1, round((h - top) / 4.1))
    floors = (
        [] if h == top else [(top + i * (h - top) / n, (h - top) / n) for i in range(n)]
    )
    if top > base:
        floors.insert(0, (base, 7))
    for (x, y), (X, Y) in zip(p, p[1:] + p[:1]):
        L = hypot(X - x, Y - y)
        a = atan2(Y - y, X - x)
        c = cos(a)
        q = sin(a)

        def box(i, d, z, w, t, H, m):
            b.box(x + i * c - d * q, y + i * q + d * c, z, w, t, H, m, a)

        def pane(d, z, H, m):
            b.poly(
                [
                    (x + i * c - d * q, y + i * q + d * c, Z)
                    for i, Z in [(0, z), (L, z), (L, z + H), (0, z + H)]
                ],
                m,
            )

        N = max(1, round(L / 1.68))
        dx = L / N
        close = (kind == "Exchange" and c > 0.8) or (kind != "Exchange" and q > 0.8)
        for z, H in floors:
            lobby = H > 6
            pane(
                -0.046,
                z,
                H,
                "Low E • "
                + (
                    "Vestibule"
                    if lobby
                    else "Sky"
                    if kind == "Exchange" and z > 148
                    else kind
                ),
            )
            box(L / 2, -0.08, z + H - 0.74, L, 0.15, 0.082, "Anodized")
            box(L / 2, 2.5, z, L, 5, 0.18, "Slab")
            lit = u(0, 1) < 0.63
            for j in range(0, N, 4):
                w = min(4, N - j) * dx
                i = j * dx + w / 2
                k = (
                    pick([1, 2, 3])
                    if lobby
                    else pick([0, 2, 3, 4, 5, 6] if lit else [4, 5, 6, 6, 7])
                )

                def tone(t):
                    return f"Fitout {t} {k}"

                box(i, 4.85, z, w, 0.12, H, tone("wall"))
                box(i, 2.46, z + H - 0.35, w, 4.9, 0.14, tone("ceiling"))
                box(i - w / 2, 0.41, z, 0.31, 0.63, H, "Frit")
                if j and rng.random() < 0.58:
                    box(i - w / 2, 2.6, z, 0.12, 4.4, H, tone("shade"))
                if k < 5:
                    for d in (1.24, 3.6):
                        box(i, d, z + H - 0.39, w * 0.73, 0.18, 0.045, tone("lamp"))
                if not close and not lobby:
                    continue
                if not lobby and rng.random() < 0.47:
                    fall = u(0.55, H - 0.57)
                    box(i, 0.24, z + H - fall, w - 0.34, 0.04, fall, tone("shade"))
                    for t in np.arange(0.41, fall, 0.17):
                        box(i, 0.19, z + H - t, w - 0.34, 0.085, 0.022, "Blade shadow")
                elif rng.random() < 0.4:
                    for t in range(9):
                        box(
                            i - w / 2 + 0.29 + t * 0.11,
                            0.22 + 0.06 * (t % 2),
                            z + 0.2,
                            0.115,
                            0.12,
                            H - 0.43,
                            "Linen" if k < 4 else "Graphite",
                        )
                if w < 3:
                    continue
                box(i, 4.2, z + 0.18, w * 0.7, 0.7, 1.15, "Cabinet")
                layout = (
                    pick(["meeting", "studio", "library", "studio", "lounge"])
                    if not lobby
                    else "service"
                )
                if layout == "library":
                    for t in range(6):
                        box(i, 3.53, z + 0.52 + 0.45 * t, w * 0.74, 0.5, 0.055, "Oak")
                        for v in range(5):
                            box(
                                i + w * (v - 2) * 0.132,
                                3.51,
                                z + 0.58 + 0.45 * t,
                                u(0.14, 0.55),
                                0.33,
                                u(0.18, 0.37),
                                pick(["Linen", "Leather", "Veneer"]),
                            )
                    continue
                if layout == "lounge":
                    box(i, 2.2, z + 0.2, 2.86, 0.84, 0.44, "Leather")
                    box(i, 2.5, z + 0.64, 2.86, 0.22, 0.51, "Leather")
                    box(i, 1.25, z + 0.22, 1.28, 0.54, 0.36, "Oak")
                    box(i + 1.63, 2, z + 0.2, 0.04, 0.04, 1.58, "Brass edge")
                    box(i + 1.63, 2, z + 1.72, 0.41, 0.41, 0.33, "Pearl tube")
                    continue
                box(
                    i,
                    1.85,
                    z + 0.94,
                    w * 0.66,
                    0.84,
                    0.09,
                    "Oak" if lobby else "Graphite desk",
                )
                for side in (-1, 1):
                    m = i + w * 0.21 * side
                    box(m, 1.85, z + 0.18, 0.1, 0.68, 0.76, "Graphite")
                    if layout == "meeting" or rng.random() < 0.24:
                        box(m, 1.04, z + 0.58, 0.5, 0.45, 0.72, "Leather")
                        box(m, 2.69, z + 0.58, 0.5, 0.45, 0.72, "Leather")
                        continue
                    m += u(-0.32, 0.32)
                    box(m, 1.63, z + 1.03, 0.08, 0.08, 0.31, "Monitor")
                    box(m, 1.63, z + 1.23, 0.73, 0.09, 0.43, "Monitor")
                    box(
                        m,
                        1.68,
                        z + 1.26,
                        0.68,
                        0.02,
                        0.36,
                        "Screen" if k < 4 else "Graphite",
                    )
                    box(m, 2.59, z + 0.59, 0.53, 0.47, 0.73, "Leather")
                if lobby:
                    box(i, 1.32, z + 0.18, w * 0.67, 0.24, 0.84, "Veneer")
                    box(i, 1.18, z + 0.25, w * 0.65, 0.05, 0.05, "Step light")
                    for t in range(18):
                        box(
                            i - w * 0.43 + t * w * 0.05,
                            4.64,
                            z + 0.2,
                            0.09,
                            0.15,
                            5,
                            "Oak",
                        )
            if lobby:
                for j in range(N + 1):
                    box(j * dx, -0.09, z, 0.09, 0.16, H, "Satin zinc")
    b.build("Occupied floors • " + kind, "Building Details")


for oid, _, _, p, x, y, h, z, *rest in bs:
    if oid in ids:
        if oid == 529086136:
            fit(p, 0, 245.8, "Exchange")
        elif oid == 923157986:
            fit(p, 36, 64, "Exchange")
        else:
            fit(p, -0.16, 23 if oid == 304053233 else h, "Boulevard")
for X, Y in [(-435, 543), (-437, 651), (-439, 431), (-437, 706)]:
    fit(rect(X - 5, Y, 12, 32), 0, 7, "Vestibule")
