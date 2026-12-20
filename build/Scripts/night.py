"""Futian after dark. Execute from Shenzhen_Cinematic.blend inside Blender."""

import bpy, os

R = os.path.dirname(bpy.data.filepath) + "/"
assert os.path.basename(bpy.data.filepath) == "Shenzhen_Cinematic.blend"
for f in ("core", "lane", "facades"):
    exec(compile(open(R + "Scripts/" + f + ".py").read(), f, "exec"), globals())
out = R + "Shenzhen_Night_FHD.blend"
bpy.ops.wm.save_as_mainfile(filepath=out, compress=True)
s.name = "FUTIAN   /   深圳   •   20:30"
s.render.engine = "BLENDER_EEVEE"
s.render.resolution_x = 1920
s.render.resolution_y = 1080
s.render.resolution_percentage = 100
s.render.fps = 60
s.render.fps_base = 1.0
s.frame_start = 1
s.frame_end = 2100
s.frame_step = 1
s.render.use_motion_blur = True
s.render.motion_blur_shutter = 0.32
s.eevee.use_shadows = False
s.eevee.taa_render_samples = 3
s.eevee.motion_blur_steps = 1
s.eevee.motion_blur_max = 24
s.eevee.use_raytracing = False
s.render.filepath = "//Renders/FHD/Night/SZ_"
s.render.image_settings.file_format = "JPEG"
s.render.image_settings.quality = 97
s.view_settings.exposure = 0.12
s.view_settings.look = "AgX - Medium High Contrast"
s.render.use_persistent_data = True
s.render.use_overwrite = False
w = s.world
w.name = "South China Sea • marine night"
t = w.node_tree
bg = t.nodes.get("Background")
for node in list(t.nodes):
    if node.type not in ["BACKGROUND", "OUTPUT_WORLD"]:
        t.nodes.remove(node)
tc = t.nodes.new("ShaderNodeTexCoord")
tc.location = (-1000, 120)
sep = t.nodes.new("ShaderNodeSeparateXYZ")
sep.location = (-770, 120)
grad = t.nodes.new("ShaderNodeValToRGB")
grad.location = (-500, 110)
grad.color_ramp.interpolation = "EASE"
grad.color_ramp.elements[0].position = 0.0
grad.color_ramp.elements[0].color = (0.047, 0.064, 0.132, 1)
grad.color_ramp.elements[1].position = 0.72
grad.color_ramp.elements[1].color = (0.002, 0.005, 0.018, 1)
e = grad.color_ramp.elements.new(0.24)
e.color = (0.008, 0.023, 0.075, 1)
t.links.new(tc.outputs["Normal"], sep.inputs[0])
neg = t.nodes.new("ShaderNodeMath")
neg.operation = "MULTIPLY"
neg.inputs[1].default_value = -1
neg.location = (-660, -110)
t.links.new(sep.outputs[2], neg.inputs[0])
t.links.new(neg.outputs[0], grad.inputs[0])
t.links.new(grad.outputs[0], bg.inputs[0])
bg.inputs[1].default_value = 0.92
sun = C["Lighting"].objects[0]
sun.name = "Moon • high marine fill"
sun.data.energy = 0.32
sun.data.color = (0.34, 0.58, 1.0)
sun.rotation_euler = Vector((0.42, 0.48, -0.78)).to_track_quat("-Z", "Y").to_euler()
nt = s.compositing_node_group
mix = next(n for n in nt.nodes if n.type == "MIX")
mul = next(n for n in nt.nodes if n.type == "MATH")
dest = next(n for n in nt.nodes if n.type == "GROUP_OUTPUT")
mix.inputs[7].default_value = (0.025, 0.044, 0.087, 1)
mul.inputs[1].default_value = 0.83
gl = nt.nodes.new("CompositorNodeGlare")
gl.location = (260, 50)
dest.location = (550, 50)
gl.inputs["Type"].default_value = "Fog Glow"
gl.inputs["Quality"].default_value = "Low"
gl.inputs["Threshold"].default_value = 0.66
gl.inputs["Size"].default_value = 0.49
gl.inputs["Strength"].default_value = 0.32
gl.inputs["Saturation"].default_value = 0.96
nt.links.new(mix.outputs[2], gl.inputs[0])
nt.links.new(gl.outputs["Image"], dest.inputs[0])


def pbs(n):
    return D.materials[n].node_tree.nodes.get("Principled BSDF")


def glow(n, h, st):
    p = pbs(n)
    p.inputs["Emission Color"].default_value = lin(h)
    p.inputs["Emission Strength"].default_value = st


for n, h, power in [
    ("brake", "ff2b12", 7),
    ("head", "d8edff", 9),
    ("white", "e3f5ff", 1.7),
    ("blue", "1958aa", 0.48),
    ("warm", "ffcb87", 4.2),
    ("lobby", "ffbc72", 1.4),
    ("line", "b6d6ff", 0.045),
    ("amber", "ff972e", 0.37),
    ("red", "ee3924", 0.5),
    ("gold", "ffb52e", 0.72),
    ("alu", "83b8ee", 0.047),
    ("steel", "9eb7d5", 0.017),
    ("chrome", "bed8f2", 0.062),
    ("EV plate", "2ae17b", 0.4),
    ("glass", "3f749b", 0.048),
]:
    glow(n, h, power)
for name in ["asphalt", "tarmac"]:
    p = pbs(name)
    p.inputs["Roughness"].default_value = 0.39
    p.inputs["Specular IOR Level"].default_value = 0.32
# Warm and blue-white office interiors with blinds and window silhouettes.
for i in range(12):
    n = "wall" + str(i)
    matl = D.materials[n]
    tree = matl.node_tree
    p = pbs(n)
    tex = tree.nodes.new("ShaderNodeTexImage")
    tex.location = (-690, -420)
    tex.projection = "BOX"
    tex.image = D.images.load(
        R + "Textures/Night/Occupancy_%d.png" % (i % 4 if i < 7 else 4 + i % 2),
        check_existing=True,
    )
    tex.image.pack()
    tex.image.filepath = "//Textures/Night/" + tex.image.name
    co = next(n for n in tree.nodes if n.type == "TEX_COORD")
    sc = tree.nodes.new("ShaderNodeVectorMath")
    sc.operation = "MULTIPLY"
    sc.location = (-970, -360)
    sc.inputs[1].default_value = (
        1 / (108 + i % 3 * 5),
        1 / (108 + i % 3 * 5),
        1 / (128 if i < 7 else 104),
    )
    tree.links.new(co.outputs["Object"], sc.inputs[0])
    tree.links.new(sc.outputs[0], tex.inputs[0])
    tree.links.new(tex.outputs[0], p.inputs["Emission Color"])
    p.inputs["Emission Strength"].default_value = [
        1.5,
        1.16,
        1.1,
        1.65,
        1.1,
        1.3,
        1.45,
        1.05,
        1.3,
        1,
        0.78,
        0.9,
    ][i]
# Rendered panels near the flight use their actual framing and room scale.
for i, col in enumerate(
    ["294566", "394e74", "233651", "294862", "264266", "263654", "849eb1", "f1bc7a"]
):
    glow("pane" + str(i), col, [0.15, 0.21, 0.09, 0.17, 0.13, 0.18, 0.35, 1.18][i])
for j, h in enumerate(["ffd28b", "e2efff", "8ebeee", "ffd6a0", "aaceff"]):
    mat("Office " + str(j), h, 0.32, 0.21, [0.85, 0.54, 0.44, 0.27, 0.91][j])
for o in [*C["Hero Buildings"].objects, *C["Building Details"].objects]:
    if o.type != "MESH" or not any(m.name.startswith("pane") for m in o.data.materials):
        continue
    me = o.data
    panelids = {i for i, m in enumerate(me.materials) if m.name.startswith("pane")}
    idx = len(me.materials)
    for j in range(5):
        me.materials.append(D.materials["Office " + str(j)])
    for face in me.polygons:
        if face.material_index not in panelids:
            continue
        x, y, z = face.center
        if face.area < 2.0:
            continue
        key = math.floor((x + 1.31 * y) / 6.55) + math.floor(z / 3.95) * 3941
        d = random.Random(key)
        if d.random() < 0.265:
            face.material_index = idx + d.randrange(5)
# Separate photometric emitters from visible lamp elements.
for key, h, v in [
    ("Linear • champagne", "ffce85", 2.6),
    ("Linear • cool", "99d5ff", 2.7),
    ("Linear • pearl", "e5edff", 2.9),
    ("Lantern • amber", "ffb354", 5.4),
    ("Lantern • white", "ffe5bb", 4.3),
    ("Highway • sodium", "ffac51", 0.28),
    ("Highway • minor", "ffb168", 0.108),
    ("Beacon", "ff3c1c", 6.0),
]:
    mat(key, h, 0.22, 0.28, v)


def lamp(pos, energy, r, col=(1, 0.6, 0.3), limit=28):
    d = D.lights.new("LED • arch", "POINT")
    d.energy = energy
    d.color = col
    d.shadow_soft_size = r
    d.use_shadow = False
    d.use_custom_distance = True
    d.cutoff_distance = limit
    o = obj("Illumination", d, "Lighting")
    o.location = pos
    return o


for j in [-1, 1]:
    for y in range(-325, 932, 27):
        if skip(y) or 333 < y < 551 and j < 0 or not 154 < y < 870:
            continue
        lamp(
            (axis(y) + j * 10.28, y, 11.55),
            2050,
            1.65,
            (1, 0.61, 0.29) if j < 0 else (1, 0.76, 0.51),
            34,
        )
for x in range(-728, -442, 27):
    lamp((x, side(x) + 4.4, 10.7), 2160, 1.55, (1, 0.62, 0.29), 37)
for x, y in [
    (-423, 632),
    (-377, 496),
    (-423, 710),
    (-435, 543),
    (-437, 651),
    (-439, 431),
    (-437, 706),
    (-421, 399),
    (-422, 480),
    (-422, 521),
]:
    lamp((x + 3.5, y, 4), 620, 2, (1, 0.62, 0.34), 20)
for x, y in [(-410, 585), (-407, 774), (-417, 446), (-460, 360), (-403, 633)]:
    lamp((x, y, 9), 1100, 2, (0.54, 0.75, 1), 26)
# moving lights follow real animated vehicles
for i, o in enumerate(C["Vehicles"].objects):
    if i >= 198 and i < 398:
        continue
    if i < 198 and i % 33 < 8:
        continue
    y = 5.9 if "Transit" in o.name else 2.85 if "Delivery" in o.name else 2.38
    l = lamp((0, y + 1.7, 0.89), 66, 0.85, (0.6, 0.77, 1), 8)
    l.parent = o
    if i % 2 == 0:
        l = lamp((0, -y - 0.5, 0.72), 12, 0.6, (1, 0.065, 0.016), 4)
        l.parent = o
# City-scale light ribbons and lamp heads on mapped streets.
bs, ways, parks = json.load(open(R + "GIS/blocks.json"))
b = Batch()
for oid, n, v, p, wid, bridge in ways:
    if wid < 5 or abs(p[0][0]) > 6150 or abs(p[0][1]) > 5400:
        continue
    for (x, y), (X, Y) in zip(p, p[1:]):
        dx = X - x
        dy = Y - y
        l = hypot(dx, dy)
        if l < 1.2:
            continue
        if (
            -740 < (x + X) / 2 < -345
            and 310 < (y + Y) / 2 < 878
            or n == "Yitian Road"
            and y < 1000
        ):
            continue
        main = wid > 7.5 or v in ["primary", "secondary", "trunk", "motorway"]
        b.strip(
            x,
            y,
            X,
            Y,
            -0.026,
            min(13, wid) * 0.78,
            "Highway • sodium" if main else "Highway • minor",
        )
        if l < 10:
            continue
        for side_ in [-1, 1] if main and wid >= 11 else [1]:
            for k in range(max(1, round(l / (28 if main else 43)))):
                dist = (k + 0.5) / max(1, round(l / (28 if main else 43)))
                X1 = x + dx * dist + side_ * dy / l * wid * 0.48
                Y1 = y + dy * dist - side_ * dx / l * wid * 0.48
                z = 7.5 if main else 5.4
                b.poly(
                    [
                        (X1 - 0.81, Y1 - 0.67, z),
                        (X1 + 0.81, Y1 - 0.67, z),
                        (X1 + 0.81, Y1 + 0.67, z),
                        (X1 - 0.81, Y1 + 0.67, z),
                    ],
                    "Lantern • amber" if main else "Lantern • white",
                )
b.build("Street grid • light courses", "Lighting")
b = Batch()
for y in range(-890, 1250, 25):
    for j in [-1, 1]:
        x = axis(y) + j * 11.2
        if y > 270 and y < 850:
            continue
        b.box(x, y, 9.7, 1.8, 0.75, 0.32, "Lantern • amber")
for j in [-1, 1]:
    for x in range(-1140, 800, 23):
        b.box(
            x, 278 + (x + 550) * 0.021 + 19 * j, 9.8, 0.75, 1.8, 0.4, "Lantern • amber"
        )
    for y in range(-495, 1270, 14):
        for off in (22, 115):
            x = -48 + j * off
            b.box(x, y, 2.7, 0.85, 0.85, 1.2, "Lantern • white")


# Landmark perimeter and selective skyline highlights
def pring(z, r):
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
    (1, 38),
    (63, 37),
    (120, 34),
    (407, 29.7),
    (467, 27),
    (557, 22),
    (590, 10.5),
    (599.1, 5.8),
]
for (z, r), (Z, t) in zip(levels, levels[1:]):
    for i in range(8):
        b.rod(
            pring(z, r + 1.35)[i], pring(Z, t + 1.35)[i], 0.78, "Linear • champagne", 6
        )
for z, r in levels[-4:]:
    pp = pring(z, r + 1.4)
    for i in range(8):
        b.rod(pp[i - 1], pp[i], 0.53, "Linear • pearl", 5)
b.rod((-478, -372, 599.1), (-478, -372, 600.7), 1.16, "Beacon")
for j in (-1, 1):

    def civic(i):
        return (
            -50 + 243 * i,
            697 + 77 * j + 9 * i,
            35 + 33 * math.exp(-i * i * 13) + 9 * i**6,
        )

    for k in range(-96, 96):
        b.rod(civic(k / 96), civic((k + 1) / 96), 1.27, "Linear • cool", 6)
for X, Y in [(-104, 709), (2, 710), (-159, 665), (63, 649), (-642, 437), (-660, 506)]:
    lamp((X, Y, 106 if Y > 600 else 71), 34000, 12, (1, 0.55, 0.27), 120)
for oid, n, v, p, x, y, h, z, src, k in bs:
    if (
        h < 77
        or len(p) > 28
        or hypot(x, y) > 2900
        or (-530 < x < -420 and -421 < y < -312)
        or oid in [923157986, 529086136]
    ):
        continue
    if (x + 404) ** 2 + (y - 515) ** 2 < 130**2 or oid % 5 == 1:
        tint = pick(["Linear • champagne", "Linear • cool", "Linear • pearl"])
        for (a, b1), (d, e) in zip(p, p[1:] + p[:1]):
            b.rod((a, b1, h + 1.5), (d, e, h + 1.5), 0.36, tint, 4)
        if len(p) < 8 and oid % 2 == 1:
            for a, b1 in p:
                b.rod((a, b1, 10), (a, b1, h + 1.5), 0.245, tint, 4)
    if h > 136:
        b.rod((x, y, h + 5), (x, y, h + 6.4), 0.61, "Beacon")
# SZSE terrace and fins
for X in [-664.5, -607.65]:
    for Y in [446.33, 504.02]:
        b.rod((X, Y, 65), (X, Y, 246), 0.19, "Linear • pearl", 5)
for f in (36.1, 64.45):
    p = next(p for oid, n, v, p, *_ in bs if oid == 923157986)
    for (a, b1), (d, e) in zip(p, p[1:] + p[:1]):
        b.rod((a, b1, f), (d, e, f), 0.23, "Linear • champagne", 5)
b.build("Civic axis • illuminated crowns", "Lighting")
s.frame_set(737)
s["Lighting"] = (
    "Night / warm street lamps, custom office emissive atlases, moving headlights and LED trims"
)
bpy.ops.wm.save_as_mainfile(filepath=out, compress=True)
