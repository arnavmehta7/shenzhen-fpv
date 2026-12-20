mat("brake", "ff1c0c", 0, 0.24, 2.6)
mat("head", "fff1cd", 0, 0.2, 3)
mat("EV plate", "4ead79")
mat("taxi", "1680c7", 0.4, 0.23)
mat("coach", "22ada8", 0.4, 0.26)
cars = []
for idx, h in enumerate(
    [
        "e6e9e7",
        "434d58",
        "102338",
        "9e2931",
        "838f9d",
        "0e4e65",
        "f5f2e7",
        "edece0",
        "17202a",
        "27988d",
        "d4d7d2",
    ]
):
    b = Batch()
    paint = mat("Pearl %02d" % idx, h, 0.58, 0.19)
    taxi = idx in (6, 7)
    bus = idx == 9
    van = idx == 10
    l = 11.6 if bus else 5.8 if van else 4.5 + 0.12 * (idx % 3)
    w = 2.48 if bus else 2.14 if van else 1.91
    r = 0.48 if bus else 0.35

    # forward +Y
    def ring(z, w, l, shift=0):
        return [
            (a * w / 2, j * l / 2 + shift, z)
            for a, j in [
                (-0.78, -1),
                (0.78, -1),
                (1, -0.91),
                (1, 0.89),
                (0.73, 1),
                (-0.73, 1),
                (-1, 0.89),
                (-1, -0.91),
            ]
        ]

    def skin(p, q, m):
        for i in range(8):
            b.poly([p[i - 1], p[i], q[i], q[i - 1]], m)

    p = ring(0.18, w * 0.9, l * 0.96)
    q = ring(0.46, w, l)
    skin(p, q, paint)
    p = q
    q = ring(0.95, w * 0.97, l * 0.98)
    skin(p, q, "taxi" if taxi else paint)
    b.poly(q, paint)
    if bus or van:
        b.box(0, 0, 0.98, w * 0.98, l * 0.98, 2.12 if bus else 1.68, paint)
        if bus:
            b.box(0, 0, 1.24, w + 0.02, l, 1.44, "obsidian")
            for k in range(11):
                b.box(0, k - 5, 1.26, w + 0.04, 0.055, 1.43, "steel")
            b.box(0, 0, 3.09, 1.86, 6, 0.33, "tile")
            b.box(0, -l * 0.5, 2.26, 1.2, 0.06, 0.34, "black")
            for j in range(5):
                b.box(-0.45 + 0.2 * j, -l * 0.5 - 0.04, 2.35, 0.09, 0.03, 0.13, "warm")
        else:
            b.box(0, 1.81, 1.18, w, 2.14, 1.04, "obsidian")
    else:
        q = ring(0.94, w * 0.956, l * 0.728, -0.22)
        p = ring(1.48 + idx % 2 * 0.1, w * 0.81, l * 0.423, -0.38)
        skin(q, p, "obsidian")
        b.poly(p, paint)
        for i in [0, 2, 3, 4, 5, 6, 7]:
            b.rod(q[i], p[i], 0.055, paint)
        for j in [-1, 1]:
            b.rod(
                (j * w * 0.486, -0.28, 0.95),
                (j * w * 0.404, -0.38, p[0][2]),
                0.054,
                "black",
            )
            b.box(j * w * 0.534, 0.82, 1.03, 0.24, 0.18, 0.14, paint)
            for k in (-1, 0.12):
                b.box(j * w * 0.498, k, 0.82, 0.04, 0.24, 0.046, "chrome")
        if taxi:
            b.box(0, -0.35, p[0][2], 0.84, 0.32, 0.24, "white")
            b.box(0, -0.52, p[0][2] + 0.04, 0.77, 0.02, 0.14, "taxi")
    for j in [-1, 1]:
        b.box(j * w * 0.29, -l * 0.497, 0.69, w * 0.32, 0.12, 0.15, "brake")
        b.box(j * w * 0.29, l * 0.494, 0.68, w * 0.31, 0.14, 0.13, "head")
        for k in (-1, 1):
            Y = l * 0.312 * k
            b.rod(
                (j * (w * 0.5 - 0.23), Y, r),
                (j * (w * 0.5 + 0.026), Y, r),
                r,
                "rubber",
                16,
            )
            b.rod(
                (j * (w * 0.5 + 0.02), Y, r),
                (j * (w * 0.5 + 0.047), Y, r),
                r * 0.68,
                "alu",
                16,
            )
            b.rod(
                (j * (w * 0.5 + 0.048), Y, r),
                (j * (w * 0.5 + 0.055), Y, r),
                r * 0.38,
                "steel",
                12,
            )
    b.box(0, -l / 2, 0.55, 0.5, 0.035, 0.19, "EV plate")
    for j in range(6):
        b.box(-0.18 + 0.066 * j, -l / 2 - 0.018, 0.59, 0.028, 0.023, 0.098, "black")
    b.box(0, -l / 2, 0.28, w * 0.74, 0.05, 0.09, "rubber")
    ob = b.build(
        "BYD • taxi"
        if taxi
        else "Transit"
        if bus
        else "Delivery"
        if van
        else "EV • saloon",
        "Vehicles",
    )
    cars.append(ob)


def move(o, start, end, a):
    o.rotation_euler.z = a
    for f, xyz in [(1, start), (2100, end)]:
        o.location = xyz
        o.keyframe_insert(data_path="location", frame=f)
    for fc in (
        o.animation_data.action.layers[0]
        .strips[0]
        .channelbag(o.animation_data.action_slot)
        .fcurves
    ):
        for k in fc.keyframe_points:
            k.interpolation = "LINEAR"


used = set()


def duplicate(proto):
    if proto.name not in used:
        used.add(proto.name)
        return proto
    return obj(proto.name.split(".")[0], proto.data, proto.users_collection[0].name)


for j in (-1, 1):
    for lane in range(3):
        v = [14, 12.4, 10.2][lane] * j
        for k in range(-16, 17):
            proto = cars[(k + 16) % 11] if lane == 2 else cars[rng.randrange(9)]
            if lane == 2 and k == 1:
                proto = cars[9]
            o = duplicate(proto)
            y0 = 550 + k * 37 + u(-7, 7) - v * 13
            off = j * (3.36 + 3.51 * lane)

            def at(t):
                return (axis(y0 + v * t) + off, y0 + v * t, 0.018)

            move(o, at(0), at(35), 0.012 + pi * (j < 0))
for j in [-1, 1]:
    for lane in range(4):
        v = -j * (12 + lane)
        for k in range(-12, 13):
            o = duplicate(pick(cars))
            x0 = -420 + k * 45 + u(-8, 8) - v * 18

            def at(t):
                return (
                    x0 + v * t,
                    278 + (x0 + v * t + 550) * 0.021 + j * (6.55 + lane * 3.61),
                    0.025,
                )

            move(o, at(0), at(35), j * pi / 2 + 0.021)
for k in range(14):
    x0 = -438 - 31 * k + 9 * 18
    # traffic confined to westbound frontage lane
    o = duplicate(cars[9] if k == 2 else pick(cars[:9]))

    def at(t):
        return (x0 - 9 * t, side(x0 - 9 * t) + 2.22, 0.035)

    move(o, at(16 + k * 0 if k == 0 else max(0, 16 - k * 3.44)), at(35), pi / 2 + 0.022)
    # maintain lateral separation from the through lanes by starting motion on frontage
    f0 = max(1, int((x0 + 451) / 9 * 60))
    if f0 > 1:
        for fc in (
            o.animation_data.action.layers[0]
            .strips[0]
            .channelbag(o.animation_data.action_slot)
            .fcurves
        ):
            fc.keyframe_points[0].co.x = f0
        o.hide_render = True
        o.keyframe_insert(data_path="hide_render", frame=f0 - 1)
        o.hide_render = False
        o.keyframe_insert(data_path="hide_render", frame=f0)
# animated crossing beacons
p = D.materials["green signal"].node_tree.nodes.get("Principled BSDF")
for f, val in [(1, 0), (299, 0), (300, 5), (1420, 5), (1421, 0), (2100, 0)]:
    p.inputs["Emission Strength"].default_value = val
    p.inputs["Emission Strength"].keyframe_insert(data_path="default_value", frame=f)
view(740)
save("08 Traffic")
