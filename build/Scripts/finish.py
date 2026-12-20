# Greenery, crenellated hedgerow edge and surfaced lanes for close-up camera
b = Batch()
for y in range(390, 787, 2):
    if skip(y):
        continue
    for i in range(50):
        x = axis(y) + u(-1.19, 1.19)
        Y = y + u(-0.92, 0.95)
        h = u(0.97, 1.28) - 0.14 * abs(x - axis(y))
        a = u(0, pi)
        r = u(0.103, 0.21)
        b.poly(
            [
                (x - r * cos(a), Y - r * sin(a), h - 0.11),
                (x + 0.105 * sin(a), Y - 0.105 * cos(a), h),
                (x + r * cos(a), Y + r * sin(a), h + 0.11),
                (x - 0.1 * sin(a), Y + 0.1 * cos(a), h + 0.04),
            ],
            pick(["leaf", "leaf4", "leaf3", "leaf2"]),
        )


def point(t, r, z):
    return (-448 + (33.44 + r) * cos(t), 397.59 - (34.44 + r) * sin(t), z)


for j in range(54):
    a = j * pi / 108
    d = (j + 1) * pi / 108
    b.poly(
        [
            point(a, -5.1, 0.02),
            point(d, -5.1, 0.02),
            point(d, 5.1, 0.02),
            point(a, 5.1, 0.02),
        ],
        "asphalt",
    )
    for side_ in [-1, 1]:
        for i in range(35):
            x, y, z = point(u(a, d), side_ * u(5.53, 7.24), u(0.75, 1.23))
            m = pick(["leaf2", "leaf", "flowers", "leaf3", "leaf4"])
            b.poly(
                [
                    (x - 0.23, y, z - 0.08),
                    (x, y - 0.22, z),
                    (x + 0.22, y, z + 0.22),
                    (x, y + 0.18, z + 0.08),
                ],
                m,
            )
b.build("Median • clipped privet / bougainvillea", "Vegetation")
# breaks between paving slabs, bollards and protected trunks
b = Batch()
for j in [-1, 1]:
    for y in range(414, 793, 3):
        if skip(y) or (y < 555 and j < 0):
            continue
        x = axis(y)
        b.box(x + j * 17.7, y, 0.191, 8.6, 0.034, 0.005, "roof", 0.012)
        if y % 6 == 0:
            b.rod((x + j * 13.9, y, 0.19), (x + j * 13.9, y, 0.9), 0.084, "steel", 9)
            b.rod((x + j * 13.9, y, 0.77), (x + j * 13.9, y, 0.86), 0.09, "white", 9)
# central fountains & steps
for y in [197, 455]:
    for j in [-1, 1]:
        for i in range(5):
            b.box(-48 + j * (17 + i), y, 0.02 + 0.123 * i, 1.12, 84, 0.13, "concrete")
        b.box(-48 + j * 30, y, 0.02, 17, 83, 0.66, "water")
        for x in (-4, 4):
            for k in range(12):
                X = -48 + j * 30 + x
                Y = y - 37 + 6 * k
                b.rod((X, Y, 0.62), (X, Y, u(1.7, 3.3)), 0.18, "white", 6, 0.06)
for sign in [-1, 1]:
    for k in range(5):
        y = sign * (106 + k * 26)
        b.box(-55, y, -0.02, 122, 21, 0.12, "park")
        for j in [-1, 1]:
            b.box(-55 + j * 38, y, 0.1, 39, 13, 0.05, "lawn")
b.build("Street bollards • Civic plaza gardens", "Infrastructure")


# improve surface contrast beyond the central area
def texture(k, c1, c2, scale):
    m = D.materials[k]
    nt = m.node_tree
    p = nt.nodes.get("Principled BSDF")
    co = nt.nodes.new("ShaderNodeTexCoord")
    co.location = (-1150, 480)
    noise = nt.nodes.new("ShaderNodeTexNoise")
    noise.location = (-910, 440)
    noise.inputs["Scale"].default_value = scale
    noise.inputs["Detail"].default_value = 6
    noise.inputs["Roughness"].default_value = 0.67
    mix = nt.nodes.new("ShaderNodeValToRGB")
    mix.location = (-600, 480)
    mix.color_ramp.elements[0].position = 0.22
    mix.color_ramp.elements[0].color = lin(c1)
    mix.color_ramp.elements[1].position = 0.74
    mix.color_ramp.elements[1].color = lin(c2)
    nt.links.new(co.outputs["Object"], noise.inputs[0])
    nt.links.new(noise.outputs[0], mix.inputs[0])
    nt.links.new(mix.outputs[0], p.inputs[0])


texture("base", "314c37", "89907a", 0.011)
texture("park", "26492a", "739146", 0.051)
texture("hill", "122c23", "4a6938", 0.02)
texture("roof", "3c4a51", "a3a9a5", 0.21)
texture("plaza", "6d746e", "a7a29b", 0.08)
texture("asphalt", "262931", "565759", 4)
# body trim
import bmesh

for me in {o.data for o in C["Vehicles"].objects}:
    if me.name.startswith("Transit"):
        continue
    bm = bmesh.new()
    bm.from_mesh(me)
    bmesh.ops.remove_doubles(bm, verts=list(bm.verts), dist=0.0001)
    edges = [
        e
        for e in bm.edges
        if e.is_manifold and e.calc_length() > 0.42 and e.calc_face_angle(0) > 0.24
    ]
    if edges:
        bmesh.ops.bevel(
            bm, geom=edges, offset=0.038, segments=3, affect="EDGES", clamp_overlap=True
        )
    bm.to_mesh(me)
    bm.free()
    me.update()
# enhanced appearance of silver trim
for k in ["alu", "chrome", "steel"]:
    p = D.materials[k].node_tree.nodes.get("Principled BSDF")
    p.inputs["Roughness"].default_value = 0.198
# softer mist at horizon
for no in s.compositing_node_group.nodes:
    if no.type == "MATH":
        no.inputs[1].default_value = 0.55
    if no.type == "MIX":
        no.inputs[7].default_value = (0.54, 0.785, 1.05, 1)
view(750)
save("13 Streetscape")
