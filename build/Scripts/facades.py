def curtain(b, p, z, h, style=0, close=False, ground=True):
    if sum(x * b1 - y * a for (x, y), (a, b1) in zip(p, p[1:] + p[:1])) < 0:
        p = p[::-1]

    def trim(i):
        return ["alu", "steel", "chrome", "shadow", "concrete"][i % 5]

    lobby = min(7, (h - z) * 0.39) if ground else 0
    top = z + lobby
    b.slab(p, z, h - z, "wall" + str(style % 7), "roof")
    nf = max(1, round((h - top) / 4.1))
    dz = (h - top) / nf
    for (x, y), (X, Y) in zip(p, p[1:] + p[:1]):
        l = hypot(X - x, Y - y)
        if l < 0.35:
            continue
        a = atan2(Y - y, X - x)
        c = cos(a)
        q = sin(a)

        def bar(i, j, k, w, d, h1, m):
            b.box(x + i * c + j * q, y + i * q - j * c, k, w, d, h1, m, a)

        def panel(i, j, k, w, h1, m):
            xx = x + i * c + j * q
            yy = y + i * q - j * c
            b.poly(
                [
                    (xx, yy, k),
                    (xx + w * c, yy + w * q, k),
                    (xx + w * c, yy + w * q, k + h1),
                    (xx, yy, k + h1),
                ],
                m,
            )

        nw = max(1, round(l / (1.68 if close else 3.4)))
        dx = l / nw
        if lobby > 0:
            for i in range(nw):
                panel(
                    i * dx,
                    0.034,
                    z,
                    dx,
                    lobby,
                    pick(["obsidian", "lobby", "glass", "obsidian"]),
                )
                bar(i * dx, 0.13, z, 0.13, 0.22, lobby, "alu")
                if i % 3 == 0:
                    bar(i * dx, 0.85, z, 0.56, 0.62, lobby, "chrome")
                bar((i + 0.5) * dx, 0.18, top - 1.7, dx - 0.13, 0.12, 0.076, "warm")
            bar(l * 0.5, 1.08, top - 0.43, l + 0.5, 2.3, 0.47, trim(style))
            bar(l * 0.5, 1.6, top - 0.56, l + 0.1, 0.26, 0.105, "warm")
        for i in range(nw + 1):
            major = i % 4 == 0
            w = 0.27 if major else 0.076
            bar(
                i * dx,
                0.155 if major else 0.085,
                top,
                w,
                0.44 if major else 0.165,
                h - top,
                trim(style) if major or style % 2 == 0 else "shadow",
            )
        for j in range(nf):
            zz = top + j * dz
            if close:
                for i in range(nw):
                    ma = pick(
                        [
                            [0, 0, 1, 0, 2, 3],
                            [1, 3, 1, 6, 0],
                            [4, 4, 5, 2, 0],
                            [2, 2, 0, 5],
                            [3, 6, 1, 3],
                        ][style % 5]
                    )
                    panel(
                        i * dx,
                        0.042 + u(0, 0.012),
                        zz,
                        dx,
                        dz,
                        "pane" + str(ma if rng.random() > 0.026 else 7),
                    )
                    if rng.random() < 0.22:
                        panel(i * dx, 0.06, zz + dz * 0.71, dx, dz * 0.29, "pane6")
            bar(l / 2, 0.09, zz, l, 0.175, 0.5 if style % 2 else 0.31, "shadow")
            bar(
                l / 2,
                0.14,
                zz + 0.04,
                l,
                0.18,
                0.08 if style != 4 else 0.39,
                trim(style),
            )
            if j % 14 == 13:
                bar(l / 2, 0.26, zz + 0.46, l, 0.58, 0.51, "steel")
        bar(l * 0.5, 0.07, h - 0.48, l + 0.3, 0.6, 1.27, trim(style))


def rect(x, y, w, d):
    return [
        (x + i * w * 0.5, y + j * d * 0.5)
        for i, j in [(-1, -1), (1, -1), (1, 1), (-1, 1)]
    ]


def circ(x, y, r, ry, n=32):
    return [
        (x + r * cos(i * 2 * pi / n), y + ry * sin(i * 2 * pi / n)) for i in range(n)
    ]
