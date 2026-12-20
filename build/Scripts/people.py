def person(i, cycle):
    b = Batch()
    shirt = mat(
        "Cloth " + str(i),
        ["364454", "caa288", "e2dcca", "526d87", "d24b41", "1e2531"][i],
    )
    skin = mat("Sunlit skin", "cb9272")
    h = 0.21 if cycle else 0
    b.rod((0, 0, 0.85 + h), (0, 0.09, 1.39 + h), 0.163, shirt, 8, 0.206)
    b.rod((0, 0.1, 1.39 + h), (0, 0.12, 1.48 + h), 0.079, skin)
    b.rod((0, 0.12, 1.46 + h), (0, 0.12, 1.68 + h), 0.117, skin, 9, 0.128)
    b.rod((0, 0.1, 1.61 + h), (0, 0.1, 1.74 + h), 0.136, "black", 9, 0.102)
    for j in (-1, 1):
        b.rod(
            (j * 0.195, 0.066, 1.35 + h),
            (j * 0.24, 0.15 if cycle else -0.08 * j, 1.1 + h),
            0.068,
            shirt,
        )
        b.rod(
            (j * 0.24, 0.15 if cycle else -0.08 * j, 1.1 + h),
            (j * 0.244, 0.54 if cycle else -0.21 * j, 0.91 + h),
            0.05,
            skin,
        )
        b.rod(
            (j * 0.104, 0, 0.91 + h),
            (j * 0.115, 0.31 if cycle else 0.14 * j, 0.49 + h),
            0.092,
            "shadow",
        )
        b.rod(
            (j * 0.115, 0.31 if cycle else 0.14 * j, 0.49 + h),
            (j * 0.114, 0.1 if cycle else 0.24 * j, 0.083 + h),
            0.077,
            "shadow",
        )
        b.box(
            j * 0.114,
            0.14 if cycle else 0.24 * j + 0.05,
            0.008 + h,
            0.146,
            0.28,
            0.12,
            "black",
        )
    if cycle:
        for y in (-0.49, 0.54):
            for k in range(16):

                def rim(t):
                    return (
                        0,
                        y + 0.326 * cos(t * pi / 8),
                        0.35 + 0.326 * sin(t * pi / 8),
                    )

                b.rod(rim(k), rim(k + 1), 0.025, "rubber")
                b.rod((0, y, 0.35), rim(k), 0.006, "alu", 3)
            b.rod((0, y, 0.35), (0, 0, 1), 0.038, "gold")
            b.rod((0, y, 0.35), (0, 0, 0.38), 0.034, "gold")
        b.rod((0, 0.54, 0.35), (0, 0.54, 1.17), 0.03, "steel")
        b.rod((-0.3, 0.54, 1.17), (0.3, 0.54, 1.17), 0.026, "black")
    o = b.build("Bicycle" if cycle else "Walker", "Pedestrians", True)
    if not cycle:
        o.shape_key_add(name="Step L")
        k = o.shape_key_add(name="Step R")
        for v in k.data:
            if v.co.z < 0.94:
                v.co.y -= (1 if v.co.x > 0 else -1) * (0.94 - v.co.z) * 0.545
        for f in range(1 + i, 2160, 30 + i):
            k.value = int((f - 1 - i) / (30 + i)) % 2
            k.keyframe_insert(data_path="value", frame=f)
    return o


models = [person(i, i >= 5) for i in range(6)]
for j in [-1, 1]:
    for k in range(60):
        bike = k % 9 == 0
        o = duplicate(models[5 if bike else k % 5])
        d = j if bike else pick([-1, 1])
        y = 338 + k * 7 + u(-1, 1)
        v = d * (4.6 if bike else u(0.95, 1.42))

        def at(t):
            Y = y + (t - 13) * v
            return (axis(Y) + j * (15.24 if bike else 19.74 + d * 0.78), Y, 0.19)

        move(o, at(0), at(35), pi * (d < 0) + 0.012)
view(1090)
save("09 Street life")
