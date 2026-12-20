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


def plant(b, pts, name, lo, hi, wind=False):
    if not pts:
        return
    tree = b.build(name + " • nursery", "Vegetation", True)
    tree.location = (0, 0, -120)
    if wind:
        tree.shape_key_add(name="Basis")
        key = tree.shape_key_add(name="Sea breeze")
        for v in key.data:
            v.co.x += max(0, v.co.z - 3) * 0.029
        for f in range(1, 2200, 101):
            key.value = u(0.6, 1) if int(f / 101) % 2 else 0
            key.keyframe_insert(data_path="value", frame=f)
    me = D.meshes.new(name)
    me.from_pydata(pts, [], [])
    o = obj(name, me, "Vegetation")
    g = D.node_groups.new(name, "GeometryNodeTree")
    for io in ["INPUT", "OUTPUT"]:
        g.interface.new_socket(
            name="Geometry", in_out=io, socket_type="NodeSocketGeometry"
        )
    src = g.nodes.new("NodeGroupInput")
    out = g.nodes.new("NodeGroupOutput")
    t = g.nodes.new("GeometryNodeObjectInfo")
    t.inputs["Object"].default_value = tree
    inst = g.nodes.new("GeometryNodeInstanceOnPoints")
    g.links.new(src.outputs[0], inst.inputs["Points"])
    g.links.new(t.outputs["Geometry"], inst.inputs["Instance"])
    g.links.new(inst.outputs["Instances"], out.inputs[0])
    rn = g.nodes.new("FunctionNodeRandomValue")
    rn.data_type = "FLOAT"
    rn.inputs[0].default_value = lo
    rn.inputs[1].default_value = hi
    g.links.new(rn.outputs[0], inst.inputs["Scale"])
    rot = g.nodes.new("FunctionNodeRandomValue")
    rot.data_type = "FLOAT_VECTOR"
    rot.inputs[0].default_value = (0, 0, 0)
    rot.inputs[1].default_value = (0, 0, 6.28)
    g.links.new(rot.outputs[0], inst.inputs["Rotation"])
    src.location = (-400, 230)
    t.location = (-440, 0)
    rn.location = (-200, -340)
    rot.location = (-460, -340)
    out.location = (270, 0)
    o.modifiers.new("Canopy • true instances", "NODES").node_group = g


g, _ = json.load(open(R + "GIS/landscape.json"))
groups = [[], [], [], [], [], []]
for i, (x, y) in enumerate(g):
    dist = hypot(x, y)
    if dist > 2800 and i % 5 != 0 or dist <= 2800 and i % 2 != 0:
        continue
    if -460 < x < -340 and -450 < y < 1000:
        continue
    if abs(x + 54) < 142 and 100 < y < 630:
        continue
    groups[i % 3].append((x, y, terrain(x, y) - 0.25))
for j in range(3):
    b = Batch()
    cloud(b, 0, 0, 5.4, 4.7, 4.4, 4.8, ["leaf", "leaf3", "leaf4"][j], 5)
    plant(b, groups[j], "Futian • crown %d" % j, 0.64, 1.55)
for j in (-1, 1):
    for y in range(-530, 1060, 9):
        if skip(y) or j < 0 and 345 < y < 559:
            continue
        groups[pick([3, 3, 4, 5])].append((axis(y) + j * u(16, 19), y + u(-1, 1), 0.15))
    for y in range(312, 604, 7):
        groups[3].append((-51 + j * 124, y, 0))
    for x in range(-924, -432, 10):
        if -606 < x < -561 and j == 1:
            continue
        groups[pick([3, 4, 5])].append((x, side(x) + j * 9.5, 0))
    for x in range(-1050, 600, 11):
        if abs(x + 400) < 30:
            continue
        groups[4].append((x, 278 + 0.021 * (x + 550) + j * 22, 0))
for y in range(411, 542, 8):
    groups[3].append((-423, y, 0))
for j in range(3, 6):
    b = Batch()
    if j < 5:
        b.rod((0, 0, -0.25), (0.22, 0.08, 5.7), 0.29, "bark", 9, 0.12)
        for k in range(14):
            a = k * 2.4
            r = u(1.8, 3.6)
            x = r * cos(a)
            y = r * sin(a)
            z = u(6.3, 8.9) - r * 0.38
            b.rod((0.1, 0, u(2.6, 4.3)), (x, y, z), 0.115, "bark", 6, 0.025)
            for l in range(6):
                X = x + u(-1, 1)
                Y = y + u(-1, 1)
                Z = z + u(-1, 1.4)
                cloud(
                    b,
                    X,
                    Y,
                    Z,
                    u(0.74, 1.56),
                    u(0.76, 1.48),
                    u(0.72, 1.35),
                    pick(
                        ["leaf", "leaf2", "leaf4", "leaf3"]
                        if j == 3
                        else ["leaf2", "leaf", "leaf4", "leaf5"]
                    ),
                    5,
                )
                for _ in range(8):
                    X1 = X + u(-1.1, 1.1)
                    Y1 = Y + u(-1.1, 1.1)
                    b.poly(
                        [
                            (X1 - 0.23, Y1, Z),
                            (X1, Y1 - 0.24, Z + 0.23),
                            (X1 + 0.25, Y1 + 0.05, Z + 0.38),
                            (X1, Y1 + 0.25, Z + 0.28),
                        ],
                        pick(["leaf", "leaf4", "leaf5"]),
                    )
    else:
        b.rod((0, 0, -0.35), (0, 0, 9.5), 0.26, "bark", 10, 0.15)
        for k in range(22):
            a = k * 2.4
            r = u(2, 4)
            dz = u(0.9, 3.2)

            def frond(t, j):
                return (
                    cos(a) * r * t - j * sin(a),
                    sin(a) * r * t + j * cos(a),
                    9.3 + dz * t - 3.72 * t * t - abs(j) * 0.52,
                )

            for i in range(12):
                f = i / 12
                b.rod(frond(f, 0), frond(f + 0.086, 0), 0.046, "leaf4", 4)
                for j1 in [-1, 1]:
                    d = 0.65 * j1 * sin(pi * (f + 0.034)) ** 0.56
                    b.poly(
                        [
                            frond(f, 0),
                            frond(f + 0.13, d),
                            frond(f + 0.19, d),
                            frond(f + 0.082, 0),
                        ],
                        pick(["leaf", "leaf2", "leaf4"]),
                    )
    plant(
        b,
        groups[j],
        ["Ficus • avenue", "Camphor • promenade", "Palm • fan"][j - 3],
        0.79,
        1.27,
        True,
    )
view(801)
save("07 Botanical")
