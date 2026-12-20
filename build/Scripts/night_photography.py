"""Non-destructive Cycles look development. Run using Blender -b Shenzhen_Night_Architecture_QHD.blend -P Scripts/night_photography.py.
The source blend, original path, animation keys and all production frame directories stay intact."""

import bpy, sys, os
from pathlib import Path

root = Path(bpy.data.filepath).parent
R = str(root) + "/"
assert Path(bpy.data.filepath).name == "Shenzhen_Night_Architecture_QHD.blend"


def load_module(name):
    path = root / "Scripts" / (name + ".py")
    exec(compile(path.read_text(), str(path), "exec"), globals())


load_module("core")
load_module("lane")
load_module("night_transport")


def nd(t, kind, x, y):
    n = t.nodes.new("ShaderNode" + kind)
    n.location = (x, y)
    return n


def ramp(t, pos, x, y, lo, hi, a=0.15, b=0.82):
    n = nd(t, "ValToRGB", x, y)
    for el, col, k in zip(n.color_ramp.elements, [lo, hi], [a, b]):
        el.position = k
        el.color = col
    t.links.new(pos, n.inputs[0])
    return n.outputs[0]


def scalar(k):
    return (k, k, k, 1)


def noise(t, vec, scale, x, y, detail=4.0):
    n = nd(t, "TexNoise", x, y)
    n.inputs["Scale"].default_value = scale
    n.inputs["Detail"].default_value = detail
    n.inputs["Roughness"].default_value = 0.625
    t.links.new(vec, n.inputs[0])
    return n.outputs[0]


def rgb(t, one, two, k, x, y, op="MIX"):
    n = nd(t, "MixRGB", x, y)
    n.blend_type = op
    n.inputs[0].default_value = k
    t.links.new(one, n.inputs[1])
    t.links.new(two, n.inputs[2])
    return n.outputs[0]


def scale(t, sock, vec, x, y):
    n = nd(t, "VectorMath", x, y)
    n.operation = "MULTIPLY"
    n.inputs[1].default_value = vec
    t.links.new(sock, n.inputs[0])
    return n.outputs[0]


def area_at(name, p, target, size, power, col):
    lamp = D.lights.new(name, "AREA")
    lamp.energy = power
    lamp.shape = "DISK"
    lamp.size = size
    lamp.color = col
    o = obj(name, lamp, "Lighting")
    o.location = p
    o.rotation_euler = (Vector(target) - Vector(p)).to_track_quat("-Z", "Y").to_euler()
    return o


def glow(key, n):
    principal(key).inputs["Emission Strength"].default_value = n


# Bind the texture by world metric scale. Do not feed any concept images into the scene.
texture = next(iter(sorted((root / "Textures" / "Night").glob("AGY_Asphalt.*"))), None)
img = None
if texture:
    img = D.images.load(str(texture), check_existing=True)
    img.pack()
    img.filepath = bpy.path.relpath(str(texture))
for key in ["asphalt", "tarmac", "line", "amber"]:
    paint = key in {"line", "amber"}
    t = D.materials[key].node_tree
    p = principal(key)
    link = t.links.new
    geo = nd(t, "NewGeometry", -1860, 550)
    v = geo.outputs["Position"]
    if img and not paint:
        uv = scale(t, v, (0.5, 0.5, 0.5), -1530, 640)
        tex = nd(t, "TexImage", -1290, 640)
        tex.image = img
        tex.interpolation = "Linear"
        link(uv, tex.inputs[0])
        grain = tex.outputs[0]
    else:
        grain = noise(t, v, 67, -1330, 510, 3.4)
    macro = noise(t, v, 0.398, -1330, 85, 5.5)
    long = scale(t, v, (2.33, 0.088, 0.14), -1540, -350)
    ruts = noise(t, long, 1.24, -1290, -325, 3.2)
    factor = rgb(t, macro, ruts, 0.33, -1030, -110)
    if paint:
        color = ramp(
            t,
            grain,
            -820,
            640,
            lin("554a38" if key == "amber" else "46484d"),
            lin("fbb225" if key == "amber" else "eae6dd"),
            0.28,
            0.575,
        )
        albedo = rgb(t, color, factor, 0.47, -445, 420, "MULTIPLY")
        glow(key, 0.022 if key == "line" else 0.094)
    else:
        substrate = ramp(
            t, factor, -740, 385, lin("1e1f21"), lin("66635e"), 0.275, 0.717
        )
        if img:
            albedo = rgb(t, substrate, grain, 0.61, -415, 355, "MIX")
        else:
            albedo = rgb(t, substrate, grain, 0.45, -415, 355, "MULTIPLY")
    link(albedo, p.inputs["Base Color"])
    rough = ramp(
        t,
        factor,
        -710,
        12,
        scalar(0.28 if not paint else 0.415),
        scalar(0.64 if not paint else 0.78),
        0.286,
        0.724,
    )
    link(rough, p.inputs["Roughness"])
    p.inputs["Specular IOR Level"].default_value = 0.43
    bump = nd(t, "Bump", -400, -380)
    bump.inputs["Strength"].default_value = 0.33
    bump.inputs["Distance"].default_value = 0.009 if img else 0.0016
    link(grain, bump.inputs["Height"])
    link(bump.outputs[0], p.inputs["Normal"])
# Remove false contact shadows beneath thin thermoplastic paint.
for ob in C["Road Markings"].objects:
    if not ob.name.startswith("Thermoplastic"):
        continue
    ob.visible_shadow = False
    for v in ob.data.vertices:
        if 0.014 < v.co.z < 0.05:
            v.co.z = 0.011 + (v.co.z - 0.014) * 0.17
    ob.data.update()
# Raise the first gantry above the signal heads, matching lamp reach and avoiding occlusion.
for ob in C["Street Furniture"].objects:
    if ob.type == "FONT" and abs(ob.location.y - 561.23) < 0.1:
        ob.location.z += 2.05
    if ob.type == "MESH" and ob.name.startswith("Signals • street"):
        for v in ob.data.vertices:
            if abs(v.co.y - 561) < 0.29 and v.co.z > 7 and -417 < v.co.x < -397:
                v.co.z += 2.05
        ob.data.update()
b = Batch()
glow("blue", 0.18)
glow("white", 1.0)
for y in (561, 402, 180, -92):
    z = 10.72 if y == 561 else 8.67
    x = axis(y) - 14
    for j in range(10):
        a = (x + j, y - 0.04, z + (-1) ** j * 0.68)
        q = (x + j + 1, y - 0.04, z - (-1) ** j * 0.68)
        b.rod(a, q, 0.047, "alu")
    for xx in [x + 3.38, x + 7.83]:
        b.box(xx, y + 0.58, z + 1.66, 0.08, 1.16, 0.09, "steel")
        b.box(xx, y + 1.12, z + 1.62, 0.91, 0.17, 0.13, "Graphite")
        area_at(
            "Sign wash",
            (xx, y + 1.17, z + 1.59),
            (xx, y + 0.2, z - 0.35),
            1.02,
            42,
            (0.77, 0.855, 1),
        )
# Lamp guards and soft pavement-edge pools.
for Y in [571, 783, 251, 23, -305]:
    for side in (-1, 1):
        for k in (4, 8):
            X = axis(Y) + side * (14 - k)
            for l in range(3):
                z = 6.83 + 0.54 * l
                b.box(X, Y + 0.431, z + 0.22, 0.493, 0.32, 0.036, "black")
                for sig in (-1, 1):
                    b.box(
                        X + sig * 0.231,
                        Y + 0.442,
                        z - 0.029,
                        0.028,
                        0.28,
                        0.255,
                        "black",
                    )
for x, y in [(-435, 543), (-437, 651), (-439, 431), (-437, 706)]:
    for j in (-12, -6, 0, 6, 12):
        b.box(x + 3.29, y + j, 4.971, 0.17, 0.82, 0.024, "Pearl tube")
        area_at(
            "Canopy downlight",
            (x + 2.87, y + j, 4.84),
            (x + 4.3, y + j, 0.17),
            1.08,
            142,
            (1, 0.643, 0.32),
        )
b.build("Gantry cross braces, canopy lights and signal hoods", "Street Furniture")
# Urban skyglow in camera space and glossy rays. A stationary fractal cloud veil in world coordinates.
t = s.world.node_tree
bg = next(n for n in t.nodes if n.type == "BACKGROUND")
vec = next(n for n in t.nodes if n.type == "TEX_COORD")
old = next(n for n in t.nodes if n.type == "VALTORGB")
for el, k, rgb1 in zip(
    old.color_ramp.elements,
    [0, 0.175, 0.785],
    [(0.163, 0.124, 0.128, 1), (0.025, 0.055, 0.126, 1), (0.002, 0.005, 0.016, 1)],
):
    el.position = k
    el.color = rgb1
cloud = noise(
    t, scale(t, vec.outputs["Normal"], (1, 1, 2.75), -870, -310), 4.18, -648, -300, 6
)
mist = ramp(t, cloud, -405, -280, scalar(0.62), scalar(1.46), 0.32, 0.7)
sky = rgb(t, old.outputs[0], mist, 0.73, -119, -127, "MULTIPLY")
t.links.new(sky, bg.inputs[0])
bg.location = (95, 80)
nt = s.compositing_node_group
mix = next(n for n in nt.nodes if n.type == "MIX")
mul = next(n for n in nt.nodes if n.type == "MATH")
mul.inputs[1].default_value = 0.67
mix.inputs[7].default_value = (0.035, 0.051, 0.089, 1)
gl = next(n for n in nt.nodes if n.type == "GLARE")
gl.inputs["Threshold"].default_value = 1.035
gl.inputs["Strength"].default_value = 0.295
gl.inputs["Quality"].default_value = "High"
s.render.dither_intensity = 1.1

# Integrate direct Cycles reflections with the existing site HDR captures.
# A pane index comes from the stock exchange survey line and measured storey rhythm.
buildings = json.load(open(R + "GIS/blocks.json"))[0]
(x0, y0), (x1, y1) = next(rec[3] for rec in buildings if rec[0] == 529086136)[:2]
L = hypot(x1 - x0, y1 - y0)
a0 = atan2(y1 - y0, x1 - x0)
cc = cos(a0)
ss = sin(a0)
bay = L / round(L / 1.68)
dz = (245.8 - 7) / round((245.8 - 7) / 4.1)
for key in ("Exchange", "Sky", "Boulevard", "Vestibule"):
    t = D.materials["Low E • " + key].node_tree
    link = t.links.new
    geo = next(n for n in t.nodes if n.type == "NEW_GEOMETRY")
    output = next(n for n in t.nodes if n.type == "OUTPUT_MATERIAL")
    old = output.inputs[0].links[0].from_socket
    oldnoise = next(n for n in t.nodes if n.type == "TEX_NOISE")
    warp = next(
        n for n in t.nodes if n.type == "VECT_MATH" and n.operation == "MULTIPLY_ADD"
    )
    warp.inputs[1].default_value = (0.014, 0.014, 0.014)
    warp.inputs[2].default_value = (-0.007, -0.007, -0.007)
    local = nd(t, "VectorMath", -1340, -555)
    local.operation = "SUBTRACT"
    local.inputs[1].default_value = (x0, y0, 7)
    link(geo.outputs["Position"], local.inputs[0])
    rot = nd(t, "VectorRotate", -1150, -555)
    rot.rotation_type = "Z_AXIS"
    rot.inputs["Angle"].default_value = -a0
    link(local.outputs[0], rot.inputs[0])
    tile = scale(t, rot.outputs[0], (1 / bay, 1 / bay, 1 / dz), -960, -610)
    cell = nd(t, "VectorMath", -760, -675)
    cell.operation = "FLOOR"
    link(tile, cell.inputs[0])
    shift = nd(t, "TexWhiteNoise", -574, -655)
    link(cell.outputs[0], shift.inputs[0])
    perturb = nd(t, "VectorMath", -326, -660)
    perturb.operation = "MULTIPLY_ADD"
    perturb.inputs[1].default_value = (0.005, 0.005, 0.005)
    perturb.inputs[2].default_value = (-0.0025, -0.0025, -0.0025)
    link(shift.outputs["Color"], perturb.inputs[0])
    normal = nd(t, "VectorMath", -71, -650)
    normal.operation = "ADD"
    link(geo.outputs["Normal"], normal.inputs[0])
    link(perturb.outputs[0], normal.inputs[1])
    dielectric = nd(t, "BsdfAnisotropic", 450, -511)
    dielectric.inputs["Color"].default_value = (0.79, 0.897, 0.97, 1)
    dielectric.inputs["Roughness"].default_value = 0.027
    link(normal.outputs[0], dielectric.inputs["Normal"])
    fres = nd(t, "Fresnel", 179, -778)
    fres.inputs["IOR"].default_value = 1.53
    link(normal.outputs[0], fres.inputs["Normal"])
    coat = nd(t, "Math", 414, -813)
    coat.operation = "MULTIPLY_ADD"
    coat.inputs[1].default_value = 0.48
    coat.inputs[2].default_value = 0.115
    link(fres.outputs[0], coat.inputs[0])
    layer = nd(t, "MixShader", 826, 80)
    output.location = (1096, 100)
    link(coat.outputs[0], layer.inputs[0])
    link(old, layer.inputs[1])
    link(dielectric.outputs[0], layer.inputs[2])
    link(layer.outputs[0], output.inputs[0])
for j in range(8):
    for k in ["wall", "shade", "ceiling", "lamp"]:
        if "Fitout %s %s" % (k, j) not in D.materials:
            continue
        p = principal("Fitout %s %s" % (k, j))
        p.inputs["Emission Strength"].default_value *= [
            0.93,
            1.31,
            0.82,
            1.07,
            0.82,
            0.62,
            0.39,
            0.31,
        ][j]
        if k == "lamp" and j in [1, 3]:
            p.inputs["Emission Color"].default_value = lin("ffbd73")
mat("EPDM", "171d23", 0.08, 0.55, 0.04)
b = Batch()
p = principal("Brushed champagne")
p.inputs["Metallic"].default_value = 0.89
p.inputs["Roughness"].default_value = 0.246
if "Anisotropic" in p.inputs:
    p.inputs["Anisotropic"].default_value = 0.37


def edge(d, off, z, w, depth, h, m):
    b.box(x0 + cc * d + ss * off, y0 + ss * d - cc * off, z, w, depth, h, m, a0)


for j in range(round(L / bay) + 1):
    d = j * bay
    edge(d, 0.075, 64.12, 0.118, 0.049, 181.46, "EPDM")
    if not (j % 4 == 0 or j == round(L / bay)):
        continue
    for k in range(14, 58):
        z = 7 + k * dz
        edge(d, 0.413, z + 0.13, 0.34, 0.257, 0.042, "EPDM")
        edge(d, 0.414, z + 0.18, 0.336, 0.256, 0.022, "Satin zinc")
        edge(d, 0.219, z + 0.095, 0.253, 0.226, 0.385, "Anodized")
        for sgn in (-1, 1):
            edge(d + sgn * 0.105, 0.535, z + 0.263, 0.035, 0.034, 0.035, "Satin zinc")
for k in range(14, 58):
    z = 7 + k * dz
    edge(L / 2, 0.083, z + 0.06, L, 0.054, 0.127, "EPDM")
    edge(L / 2, 0.092, z + 0.21, L, 0.101, 0.057, "Anodized")
b.build("Exchange • EPDM caps, anchors and thermal joints", "Building Details")
# Quiet the highest intensity roof elements and spread the LED show across selected bays.
glow("Vermilion enamel", 0.22)
glow("red", 0.256)
glow("gold", 0.33)
glow("Brass edge", 0.21)
for name in [
    "Harbour lights • silk",
    "Harbour lights • gold",
    "Harbour lights • blue",
    "Ping An • ascent",
    "Civic wings • pearl",
]:
    t = D.materials[name].node_tree
    link = t.links.new
    em = next(n for n in t.nodes if n.type == "EMISSION")
    color = em.inputs[0].links[0].from_socket
    pos = next(n for n in t.nodes if n.type == "NEW_GEOMETRY")
    if name.startswith("Harbour"):
        low = noise(
            t,
            scale(t, pos.outputs["Position"], (0.008, 0.008, 0.0001), -949, -523),
            1.27,
            -671,
            -522,
            1.0,
        )
        var = ramp(t, low, -393, -362, scalar(0.19), scalar(0.97), 0.308, 0.695)
        output = rgb(t, color, var, 1, -29, -162, "MULTIPLY")
    else:
        dim = nd(t, "MixRGB", -36, -262)
        dim.blend_type = "MULTIPLY"
        dim.inputs[0].default_value = 1
        dim.inputs[2].default_value = scalar(0.376 if name.startswith("Ping") else 0.62)
        link(color, dim.inputs[1])
        output = dim.outputs[0]
    em.location = (198, 18)
    link(output, em.inputs[0])
    next(n for n in t.nodes if n.type == "OUTPUT_MATERIAL").location = (438, 33)
mat("Civic gold wash", "ffbb70", 0.5, 0.31, 1.55)
mat("Civic glazing", "58728c", 0.6, 0.165, 0.165)
mat("Civic brass", "cfab77", 0.65, 0.28, 0.217)
b = Batch()


def roof(i, j, d=0):
    return (
        -50 + 243 * i,
        697 + 77 * j + 9 * i,
        31 + 33 * math.exp(-i * i * 13) + 9 * i**6 + 4 * j * j + d,
    )


for side in (-1, 1):
    for k in range(-48, 48):
        u0 = k / 48
        u1 = (k + 1) / 48
        for h in [-1.78, -5.33]:
            b.rod(
                roof(u0, side * 0.968, h),
                roof(u1, side * 0.968, h),
                0.26,
                "Civic gold wash",
                6,
            )
        b.rod(
            roof(u0, side * 0.969, -1.72 if k % 2 else -5.36),
            roof(u1, side * 0.969, -5.36 if k % 2 else -1.72),
            0.264,
            "Civic brass",
            6,
        )
        if k % 4 == 0 and (abs(k) > 16 or k == 0):
            X, Y, Z = roof(u0, side * 0.916, -4.96)
            area_at(
                "Civic soffit",
                (X, Y, Z),
                (X, Y + side * 12, 0),
                7,
                6700,
                (1, 0.652, 0.352),
            )
for offset in (-0.787, -0.527, 0.527, 0.787):
    for k in range(-4, 4):
        u0 = offset + k * 0.011
        u1 = u0 + 0.011
        for j in range(-6, 6):
            v0 = j * 0.065
            v1 = v0 + 0.065
            point = lambda u, v: roof(u, v, 0.68 + 1.77 * (1 - abs(v) / 0.39))
            b.poly(
                [point(u0, v0), point(u1, v0), point(u1, v1), point(u0, v1)],
                "Civic glazing" if (k + j) % 4 else "Civic brass",
            )
            b.rod(
                point(u0, v0),
                point(u1, v0),
                0.139,
                "Civic gold wash" if j in [-6, 0, 5] else "Anodized",
                5,
            )
            b.rod(
                point(u0, v0),
                point(u0, v1),
                0.153,
                "Civic brass" if k not in (-4, 3) else "Civic gold wash",
                5,
            )
for x, y in [(-104, 709), (2, 710)]:
    for j in range(4):
        aa = j * pi / 2
        area_at(
            "Lantern uplight",
            (x + 32 * cos(aa), y + 32 * sin(aa), 68),
            (x, y, 86),
            6,
            3200,
            (1, 0.678, 0.364),
        )
for Y in range(330, 566, 12):
    for X in [-139, -98, -72, -24, 2, 43]:
        b.box(X, Y, 0.08, 0.57, 0.57, 0.95, "Graphite")
        b.box(X, Y, 1.04, 0.61, 0.61, 0.441, "Civic gold wash")
b.build("Civic Centre • glazed ridges, trusses and garden lanterns", "Building Details")
s["Art direction"] = (
    "AGY review • revised fleet, jointed curtain wall, real glossy rays, lit civic roof, skyglow, 2 m asphalt"
)
s.name = "Futian • Night photography"
s.frame_start = 1
s.frame_end = 2100
s.frame_step = 1
r = s.render
r.engine = "CYCLES"
r.resolution_x = 2560
r.resolution_y = 1440
r.resolution_percentage = 100
r.pixel_aspect_x = r.pixel_aspect_y = 1.0
r.fps = 60
r.fps_base = 1.0
r.use_motion_blur = True
r.motion_blur_shutter = 0.338
r.filepath = "//Renders/Photography/Sequence/SZ_"
r.image_settings.file_format = "PNG"
r.image_settings.color_mode = "RGB"
r.image_settings.color_depth = "8"
r.use_overwrite = False
r.use_placeholder = False
r.use_persistent_data = True
c = s.cycles
c.device = "GPU"
c.use_denoising = True
c.denoiser = "OPENIMAGEDENOISE"
c.samples = 32
c.adaptive_min_samples = 8
c.adaptive_threshold = 0.019
c.use_adaptive_sampling = True
c.max_bounces = 7
c.glossy_bounces = 4
c.diffuse_bounces = 2
c.transparent_max_bounces = 9
c.blur_glossy = 0.6
c.sample_clamp_indirect = 5
s.frame_set(557)
print(
    "Data",
    len(s.objects),
    len(D.meshes),
    len(D.materials),
    img.name if img else "no generated asphalt",
    flush=True,
)
assert img and img.packed_file and s.sequence_editor.strips[0].sound.packed_file
bpy.context.preferences.filepaths.save_version = 0
bpy.ops.wm.save_as_mainfile(
    filepath=R + "Shenzhen_Night_Photography_QHD.blend", compress=True
)
print("SAVED PHOTOGRAPHY", flush=True)
