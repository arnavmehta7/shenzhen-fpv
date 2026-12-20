def cloud(b, x, y, z, w, d, h, m, n=6):
    p = [(x, y, z - h)]
    for j in range(1, 4):
        for i in range(n):
            a = (i + 0.5 * (j % 2)) * 2 * pi / n
            t = j * pi / 4
            p.append(
                (
                    x + w * cos(a) * sin(t) * u(0.73, 1.19),
                    y + d * sin(a) * sin(t) * u(0.77, 1.19),
                    z - h * cos(t) * u(0.85, 1.24),
                )
            )
    p.append((x, y, z + h))
    faces = []
    for i in range(n):
        q = 1 + i
        r = 1 + (i + 1) % n
        faces.extend(
            [
                (0, r, q),
                (q, r, r + n, q + n),
                (q + n, r + n, r + 2 * n, q + 2 * n),
                (q + 2 * n, r + 2 * n, len(p) - 1),
            ]
        )
    b.add(p, faces, m)
