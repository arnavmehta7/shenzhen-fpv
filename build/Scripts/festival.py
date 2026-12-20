"""A synchronized architectural light sequence, activated as the climb clears the skyline."""

import bpy, os

R = os.path.dirname(bpy.data.filepath) + "/"
for f in ("core", "lane", "route", "facades"):
    exec(compile(open(R + "Scripts/" + f + ".py").read(), f, "exec"), globals())
assert D.filepath.endswith("Shenzhen_Night_FHD.blend")


def led(name, vector, times, palette, level, phase=0.0):
    m = D.materials.new(name)
    m.use_nodes = True
    m.diffuse_color = lin(palette[-1][1])
    t = m.node_tree
    t.nodes.clear()

    def node(k, x, y):
        n = t.nodes.new(k)
        n.location = (x, y)
        return n

    def mathop(op, x, y):
        nd = node("ShaderNodeMath", x, y)
        nd.operation = op
        return nd

    pos = node("ShaderNodeNewGeometry", -1340, 10)
    dot = node("ShaderNodeVectorMath", -1120, 20)
    dot.operation = "DOT_PRODUCT"
    dot.inputs[1].default_value = vector
    t.links.new(pos.outputs["Position"], dot.inputs[0])
    shift = mathop("ADD", -915, 0)
    shift.label = "Time / phase"
    t.links.new(dot.outputs["Value"], shift.inputs[0])
    for frame, value in times:
        shift.inputs[1].default_value = phase + value
        shift.inputs[1].keyframe_insert(data_path="default_value", frame=frame)
    wave = mathop("SINE", -710, 0)
    t.links.new(shift.outputs[0], wave.inputs[0])
    bias = mathop("MULTIPLY_ADD", -525, 0)
    bias.inputs[1].default_value = 0.5
    bias.inputs[2].default_value = 0.5
    t.links.new(wave.outputs[0], bias.inputs[0])
    col = node("ShaderNodeValToRGB", -315, 10)
    cr = col.color_ramp
    cr.interpolation = "EASE"
    cr.elements.remove(cr.elements[1])
    cr.elements[0].color = lin(palette[0][1])
    for key, h in palette[1:]:
        e = cr.elements.new(key)
        e.color = lin(h)
    t.links.new(bias.outputs[0], col.inputs[0])
    em = node("ShaderNodeEmission", -29, 0)
    t.links.new(col.outputs[0], em.inputs[0])
    for frame, k in [
        (1752, 0.0),
        (1820, 0.17),
        (1900, 0.72),
        (2015, 1.0),
        (2100, 0.92),
    ]:
        em.inputs[1].default_value = k * level
        em.inputs[1].keyframe_insert(data_path="default_value", frame=frame)
    out = node("ShaderNodeOutputMaterial", 190, 0)
    t.links.new(em.outputs[0], out.inputs[0])
    return m.name


timing = [
    (1752, 6.2),
    (1840, 3.65),
    (1915, 0.4),
    (2005, -3.7),
    (2070, -6.9),
    (2100, -7.6),
]
bay = [
    (0, "0c2149"),
    (0.2, "1c5389"),
    (0.47, "45bbdc"),
    (0.65, "205797"),
    (0.82, "162e68"),
    (0.945, "ffac51"),
    (1, "ffebac"),
]
amber = [
    (0, "2a2331"),
    (0.24, "685343"),
    (0.62, "f2933e"),
    (0.79, "ffc474"),
    (0.96, "fff5ce"),
    (1, "fff8e4"),
]
pearl = [
    (0, "11233d"),
    (0.34, "283c67"),
    (0.55, "2469b4"),
    (0.81, "32caea"),
    (0.965, "defbff"),
    (1, "ffefd6"),
]
aqua = led("Harbour lights • silk", (0.009, 0.002, 0.036), timing, bay, 2.85)
gilt = led("Harbour lights • gold", (0.009, 0.002, 0.036), timing, amber, 1.95)
azure = led("Harbour lights • blue", (0.009, 0.002, 0.036), timing, pearl, 2.75)
civic = led("Civic wings • pearl", (0.018, 0.0, 0.018), timing, pearl, 1.55)
crown = led(
    "Ping An • ascent",
    (0.001, 0.0001, 0.013),
    [(1752, 2.5), (1880, 1.4), (1950, 0.1), (2030, -3.75), (2080, -5.42), (2100, -5.7)],
    amber,
    4.3,
)
b = Batch()
count = 0
bs, ways, parks = json.load(open(R + "GIS/blocks.json"))
for oid, n, v, p, x, y, h, z, src, k in bs:
    if (
        not (-1230 < x < 910 and -1500 < y < 905)
        or h < 88
        or len(p) > 26
        or oid in omit
        or hero(x, y)
        or h > 480
    ):
        continue
    if h < 136 and oid % 4:
        continue
    matkey = [aqua, aqua, gilt, azure, azure][oid % 5]
    if sum(X * V - Y * U for (X, Y), (U, V) in zip(p, p[1:] + p[:1])) < 0:
        p = p[::-1]
    for (X, Y), (U, V) in zip(p, p[1:] + p[:1]):
        L = hypot(U - X, V - Y)
        if L < 3.5:
            continue
        dx = (U - X) / L
        dy = (V - Y) / L
        if -dx < -0.7:
            continue
        m = max(1, round(L / 3.45))
        start = max(10, z + 0.2, h * 0.18)
        for j in range(m):
            along = (j + 0.5) * L / m
            cx = X + dx * along + 0.47 * dy
            cy = Y + dy * along - 0.47 * dx
            r = 0.39 if j % 3 else 0.52
            b.poly(
                [
                    (cx + sgn * dx * r, cy + sgn * dy * r, H)
                    for sgn, H in [(-1, start), (1, start), (1, h - 0.8), (-1, h - 0.8)]
                ],
                matkey,
            )
    count += 1


def ring(z, r):
    a = r * 0.57
    return [
        (-478 + i, -372 + j, z)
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
    (40, 37.7),
    (63, 37),
    (120, 34),
    (407, 29.7),
    (467, 27),
    (557, 22),
    (590, 10.5),
    (599.1, 5.8),
]
for (z, r), (Z, t) in zip(levels, levels[1:]):
    p = ring(z, r + 0.72)
    q = ring(Z, t + 0.72)
    for i in range(8):
        for m in range(1, 8):
            a = Vector(p[i - 1]).lerp(Vector(p[i]), m / 8)
            e = Vector(q[i - 1]).lerp(Vector(q[i]), m / 8)
            b.rod(
                a, e, 0.51 if m in (1, 7) else 0.37, crown, 4, 0.27 if Z > 540 else 0.44
            )
for sign in [-1, 1]:
    for k in range(-96, 96):

        def arc(i):
            x = -50 + 243 * i
            return (
                x,
                697 + 78 * sign + 9 * i,
                35 + 33 * math.exp(-i * i * 13) + 9 * i**6,
            )

        for offset in [2.2, 4.7]:
            p = Vector(arc(k / 96))
            q = Vector(arc((k + 1) / 96))
            p.z -= offset
            q.z -= offset
            b.rod(p, q, 0.45, civic, 5)
o = b.build("Harbour lights • synchronized facade LEDs", "Lighting")
o["towers"] = count
for f, v in [(1, True), (1751, True), (1752, False), (2100, False)]:
    o.hide_render = v
    o.keyframe_insert(data_path="hide_render", frame=f)
    o.hide_viewport = v
    o.keyframe_insert(data_path="hide_viewport", frame=f)
s.frame_set(737)
bpy.ops.wm.save_as_mainfile(filepath=D.filepath, compress=True)
