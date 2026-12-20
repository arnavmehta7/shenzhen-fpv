"""The north face of the Civic Center, seen from Lianhuashan.
The client photograph informed this study. No composited or projected images are used.
Official city gazetteer pp. 198-199, the 84.7 m building has a square red tower and a round yellow tower:
https://pnr.sz.gov.cn/attachment/1/1285/1285348/10537364.pdf#page=198
The bridge section, the depth of the exposed truss and interior fit-out are visual estimates.
"""

from pathlib import Path
import bpy, bmesh, sys, os

root = Path(bpy.data.filepath).parent
R = str(root) + "/"
assert Path(bpy.data.filepath).name == "Shenzhen_Night_Photography_QHD.blend"
exec(compile((root / "Scripts/core.py").read_text(), "core.py", "exec"), globals())
arg = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []


def cut(ob, fn):
    me = ob.data
    bm = bmesh.new()
    bm.from_mesh(me)
    rem = [
        f
        for f in bm.faces
        if fn(me.materials[f.material_index].name, *f.calc_center_median())
    ]
    bmesh.ops.delete(bm, geom=rem, context="FACES")
    bm.to_mesh(me)
    bm.free()
    me.update()


for ob in list(s.objects):
    if ob.name.startswith(
        ("05 • 市民中心", "Civic Centre • glazed", "Civic soffit", "Lantern uplight")
    ):
        D.objects.remove(ob, do_unlink=True)
    elif ob.name.startswith(
        (
            "Lantern screens and",
            "Roof seams and screened",
            "Civic axis • illuminated crowns",
        )
    ):
        cut(ob, lambda n, x, y, z: -304 < x < 202 and 596 < y < 798 and z > 0)
    elif ob.name.startswith("Harbour lights • synchronized"):
        cut(ob, lambda n, x, y, z: n.startswith("Civic wings"))
    elif (
        ob.type == "LIGHT"
        and -201 < ob.location.x < 101
        and 606 < ob.location.y < 772
        and ob.location.z > 96
    ):
        D.objects.remove(ob, do_unlink=True)
for k, h, m, r, e in [
    ("Wing cobalt", "29415c", 0.44, 0.436, 0.27),
    ("Wing fascia", "172a41", 0.58, 0.37, 0.082),
    ("Wing seam", "43566c", 0.62, 0.32, 0.095),
    ("Soffit bronze", "c58048", 0.5, 0.34, 0.79),
    ("Soffit pearl", "e8d9b9", 0.66, 0.29, 0.68),
    ("Blade uplight", "ffac4a", 0.26, 0.28, 2.24),
    ("Ceramic red", "a92d1c", 0.22, 0.46, 0.26),
    ("Ceramic honey", "d58112", 0.28, 0.45, 0.36),
    ("Civic window", "2b4249", 0.64, 0.18, 0.09),
    ("Amber gallery", "efac69", 0.22, 0.3, 0.74),
    ("Ivory gallery", "f6dab0", 0.27, 0.36, 1.32),
    ("Screen bronze", "92562b", 0.33, 0.31, 0.49),
    ("Civic steel", "777473", 0.45, 0.4, 0.26),
    ("Court paver", "968375", 0.08, 0.5, 0.105),
    ("Portal copper", "b37f45", 0.45, 0.27, 0.54),
]:
    mat(k, h, m, r, e)
for label, hex1, hex2 in [
    ("Ceramic red", "731608", "ed5519"),
    ("Ceramic honey", "a75406", "ffc535"),
]:
    t = D.materials[label].node_tree
    geo = t.nodes.new("ShaderNodeTexCoord")
    geo.location = (-900, 260)
    split = t.nodes.new("ShaderNodeSeparateXYZ")
    split.location = (-715, 260)
    t.links.new(geo.outputs["Generated"], split.inputs[0])
    ramp = t.nodes.new("ShaderNodeValToRGB")
    ramp.location = (-489, 240)
    cr = ramp.color_ramp
    cr.elements[0].position = 0.0
    cr.elements[0].color = lin(hex1)
    cr.elements[1].position = 1
    cr.elements[1].color = lin(hex2)
    for k, h in [(0.28, hex2), (0.58, hex1)]:
        cr.elements.new(k).color = lin(h)
    t.links.new(split.outputs[2], ramp.inputs[0])
    p = t.nodes["Principled BSDF"]
    t.links.new(ramp.outputs[0], p.inputs["Emission Color"])
    p.inputs["Emission Strength"].default_value = 1.04


def spot(name, pos, dest, watt, width, rgb=(1, 0.552, 0.23)):
    lamp = D.lights.new(name, "AREA")
    lamp.energy = watt
    lamp.shape = "DISK"
    lamp.size = width
    lamp.color = rgb
    obj0 = obj(name, lamp, "Lighting")
    obj0.location = pos
    obj0.rotation_euler = (
        (Vector(dest) - Vector(pos)).to_track_quat("-Z", "Y").to_euler()
    )


def wing(i, j, bias=0):
    # A rounded arch over the central passage. Thin upturned wing tips and a subtly cambered eave.
    return (
        -50 + 243 * i,
        698 + (78 - 8 * i * i) * j + 8.6 * i,
        30.8 + 32.4 * math.exp(-9.85 * i * i) + 16.25 * i**6 + 3.85 * j * j + bias,
    )


b = Batch()
for k in range(-96, 96):
    i = k / 96
    I = (k + 1) / 96
    for q in range(-10, 10):
        j = q / 10
        J = (q + 1) / 10
        b.poly([wing(i, j), wing(I, j), wing(I, J), wing(i, J)], "Wing cobalt")
        b.poly(
            [
                wing(i, j, -4.05),
                wing(i, J, -4.05),
                wing(I, J, -4.05),
                wing(I, j, -4.05),
            ],
            "Soffit bronze",
        )
        if not k % 2:
            b.rod(wing(i, j, 0.048), wing(i, J, 0.048), 0.061, "Wing seam", 4)
            b.rod(wing(i, j, -4.12), wing(i, J, -4.12), 0.102, "Soffit pearl", 5)
        if not q % 3:
            b.rod(wing(i, j, -4.19), wing(I, j, -4.19), 0.192, "Soffit pearl")
    for j in (-1, 1):
        b.poly(
            [wing(i, j), wing(I, j), wing(I, j, -4.15), wing(i, j, -4.15)],
            "Wing fascia",
        )
        b.rod(wing(i, j, -0.14), wing(I, j, -0.14), 0.202, "Wing seam", 6)
        b.rod(wing(i, j, -3.38), wing(I, j, -3.38), 0.351, "Soffit bronze", 6)
        b.rod(wing(i, j, -4.11), wing(I, j, -4.11), 0.171, "Blade uplight", 6)
        # Recessed two-level open space frame. Tapered triangulation is visible from the north.
        for offset in (0.852, 0.935):
            p = wing(i, j * offset, -4.55)
            l = wing(I, j * offset, -4.55)
            t0 = wing(i, j * offset, -10.61)
            t1 = wing(I, j * offset, -10.61)
            b.rod(p, l, 0.356, "Soffit pearl")
            b.rod(t0, t1, 0.285, "Blade uplight" if offset > 0.9 else "Soffit pearl")
            b.rod(
                p if k % 4 < 2 else t0,
                wing((k + 2) / 96, j * offset, -10.61 if k % 4 < 2 else -4.55),
                0.36,
                "Ivory gallery",
            ) if k % 2 == 0 else None
        if k % 2 == 0:
            b.rod(
                wing(i, j * 0.852, -10.61),
                wing(i, j * 0.935, -10.61),
                0.282,
                "Soffit pearl",
            )
for j in (-1, 1):
    for q in range(-10, 10):
        p = q / 10
        P = (q + 1) / 10
        b.poly(
            [wing(j, p), wing(j, P), wing(j, P, -4.11), wing(j, p, -4.11)],
            "Wing fascia",
        )
for j in (-1, 1):
    for k in range(-90, 96, 10):
        i = k / 96
        x, y, z = wing(i, 0.887 * j, -11)
        spot("Truss wash", (x, y, z - 1.3), (x, y + 4 * j, z + 6), 2880, 8)
        if abs(k) < 20 or k % 20:
            continue
        for dx in (-5, 5):
            b.rod((x, y, 1), (x + dx, y, z + 0.45), 0.73, "Soffit pearl", 10, 0.58)
        spot("Wing downlighter", (x, y, z - 1), (x, y + 8 * j, 0), 4350, 9)
b.build("05 • 市民中心  /  Steel wings and exposed truss", "Hero Buildings")
# West cylindrical exhibition tower and east square archive tower.
b = Batch()
for X, round0 in [(-104, True), (2, False)]:
    Y = 709.5
    radius = 25.4 if round0 else 24.68
    tone = "Ceramic honey" if round0 else "Ceramic red"

    def boundary(rad, z):
        if round0:
            return [
                (X + rad * cos(k * pi / 64), Y + rad * sin(k * pi / 64), z)
                for k in range(128)
            ]
        return [
            (X + xx * rad, Y + yy * rad, z)
            for xx, yy in [(i / 16, -1) for i in range(-16, 16)]
            + [(1, i / 16) for i in range(-16, 16)]
            + [(-i / 16, 1) for i in range(-16, 16)]
            + [(-1, -i / 16) for i in range(-16, 16)]
        ]

    bot = boundary(radius, 0)
    top = boundary(radius, 84.38)
    for j in range(128):
        b.poly([bot[j - 1], bot[j], top[j], top[j - 1]], tone)
        b.rod(bot[j], top[j], 0.106, "Screen bronze", 5)
    for z in np.arange(4, 84.61, 4.015):
        pts = boundary(radius + 0.092, float(z))
        for j in range(128):
            b.rod(pts[j - 1], pts[j], 0.066, "Screen bronze", 4)
    for z in [2.8, 57.8, 84.4]:
        pts = boundary(radius + 0.13, z)
        for j in range(128):
            b.rod(
                pts[j - 1],
                pts[j],
                0.219,
                "Blade uplight" if z < 80 else "Civic steel",
                6,
            )
    b.poly(top, "Wing cobalt")
    for i in range(-5, 6):
        b.box(X + 2.4 * i, Y, 84.43, 1.41, 22, 0.25, "Civic steel")
    for j in range(8):
        a = pi * j / 4
        for z in (5.4, 62.6):
            spot(
                "Glazed tile grazer",
                (X + 40 * cos(a), Y + 40 * sin(a), z),
                (X + 20 * cos(a), Y + 20 * sin(a), z + 16),
                4600,
                12,
                (1, 0.61, 0.17) if round0 else (1, 0.28, 0.11),
            )
b.build("Civic Centre • archives and exhibition hall, 84.7 m", "Hero Buildings")
# Glass wings, illuminated galleries, main entrance and the axial paving.
b = Batch()
for X in [-200, 100]:
    b.box(X, 698, -0.14, 153, 106, 23.21, "Civic window")
    for j in (-1, 1):
        y = 698 + 53 * j
        for k in range(-19, 19):
            x = X + k * 4 + 2
            b.box(x - 2, y, 0, 0.275, 0.67, 23.13, "Civic steel")
            for h in range(5):
                z = 4.45 * h + 0.11
                if rng.random() < (0.96 if h == 0 else 0.386):
                    b.box(
                        x,
                        y + 0.061 * j,
                        z + 0.72,
                        3.642,
                        0.122,
                        3.02,
                        pick(
                            [
                                "Amber gallery",
                                "Civic window",
                                "Screen bronze",
                                "Ivory gallery" if h == 0 else "Screen bronze",
                            ]
                        ),
                    )
                b.box(
                    x,
                    y,
                    z,
                    4.04,
                    0.96,
                    0.34,
                    "Portal copper" if h == 0 else "Civic steel",
                )
        b.box(X, y, 22.13, 156, 4.33, 0.7, "Soffit bronze")
        b.box(X, y + 1.94 * j, 21.82, 156, 0.354, 0.416, "Blade uplight")
for j in (-1, 1):
    X = -50 + j * 47
    b.box(X, 735, 0.055, 38, 49, 14.25, "Civic window")
    for i in range(-7, 8):
        b.box(
            X + i * 2.46,
            759.61,
            0.122,
            2.17,
            0.24,
            11.95,
            "Amber gallery" if i % 5 else "Ivory gallery",
        )
        b.box(X + i * 2.46 + 1.18, 760, 0.14, 0.18, 0.96, 13.73, "Portal copper")
    b.box(X, 759, 13.72, 42, 14, 0.88, "Portal copper")
    b.box(X, 766, 13.54, 42, 0.37, 0.28, "Blade uplight")
    for y in (738, 758, 778, 799):
        spot("Welcome court", (X, y, 18), (X, y, 0), 7800, 11)
for j in (-1, 1):
    b.box(-50 + j * 22.5, 772, -0.11, 27, 127, 0.17, "Court paver")
    for k in range(24):
        y = 705 + k * 5.51
        b.box(-50 + j * 21.55, y, 0.069, 24, 0.138, 0.026, "Portal copper")
        b.box(-50 + j * 13.52, y, 0.11, 0.33, 0.33, 1.18, "Soffit pearl")
        b.box(-50 + j * 13.52, y, 1.24, 0.45, 0.45, 0.225, "Blade uplight")
b.build("Civic Centre • glazed galleries and podium", "Building Details")
exec(
    compile((root / "Scripts/book_gardens.py").read_text(), "book_gardens.py", "exec"),
    globals(),
)
print("CIVIC STRUCTURE READY", flush=True)

cam = s.camera
rig = cam.parent


def fcurves(o):
    ad = o.animation_data
    return list(ad.action.layers[0].strips[0].channelbag(ad.action_slot).fcurves)


def view_at(frame):
    s.frame_set(frame)
    return (rig.location.copy(), cam.rotation_quaternion.copy(), cam.data.lens)


poses = {f: view_at(f) for f in range(1710, 2101, 3)}
P0, Q0, L0 = poses[2100]
# Clear all overlapping keys after sampling the original flight. The old camera and lens
# were keyed on different frame offsets. Preserve the common pose at frame 1710.
for ob in [rig, cam, cam.data]:
    for fc in fcurves(ob):
        if fc.data_path not in ("location", "rotation_quaternion", "lens"):
            continue
        for idx in reversed(range(len(fc.keyframe_points))):
            if fc.keyframe_points[idx].co.x >= 1710:
                fc.keyframe_points.remove(fc.keyframe_points[idx], fast=True)
        fc.update()
for f, (P, Q, lens) in poses.items():
    t = (f - 1710) / 390
    w = t * t * t * (10 + t * (-15 + t * 6))
    # Very soft, accelerating and then braking glide towards the north elevation.
    pp = P + (Vector((-88, 1353, 153)) - P0) * w
    q = Quaternion((0, 0, 1), radians(-535.7)) @ Quaternion((1, 0, 0), radians(91.72))
    if Q.dot(q) < 0:
        q.negate()
    rig.location = pp
    cam.rotation_quaternion = Q.slerp(q, w)
    cam.data.lens = lens + (23.6 - L0) * w
    for ob, prop in [
        (rig, "location"),
        (cam, "rotation_quaternion"),
        (cam.data, "lens"),
    ]:
        ob.keyframe_insert(data_path=prop, frame=f)
for ob in [rig, cam, cam.data]:
    for fc in fcurves(ob):
        for k in fc.keyframe_points:
            if k.co.x >= 1710:
                k.interpolation = "LINEAR"
        fc.update()
s.frame_set(2100)
print(
    "Final view",
    list(cam.matrix_world.translation),
    list(cam.matrix_world.to_quaternion() @ Vector((0, 0, -1))),
    cam.data.lens,
    flush=True,
)
if "roof" in arg:
    output = "Shenzhen_Civic_Test.blend"
else:
    py = root / "Scripts" / "festival_cues.py"
    namespace = {"__name__": "festival_fx"}
    exec(compile(py.read_text(), str(py), "exec"), namespace)
    namespace["add_fireworks"](s)
    output = "Shenzhen_Night_Fireworks_QHD.blend"
s.name = "Futian • Lantern sky"
s["Finale"] = (
    "Civic Centre north facade, red archive and yellow exhibition tower. Wing trusses and axial plaza are modeled. Clear view of Ping An."
)
s.render.filepath = "//Renders/Fireworks/Sequence/SZ_"
s.frame_set(2054 if not "roof" in arg else 2100)
bpy.context.preferences.filepaths.save_version = 0
bpy.ops.wm.save_as_mainfile(filepath=R + output, compress=True)
print("Saved", output, flush=True)
