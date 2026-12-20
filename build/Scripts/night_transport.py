"""Remesh the original eleven linked traffic types without touching the tracks or lights.
Requires core.py. Forward is +Y, dimensions are in metres."""

import bpy, math
from math import cos, sin, pi

for name, h, mt, r, emit in [
    ("Pearl reflector", "e3eaff", 0.65, 0.15, 0.26),
    ("Tyre wall", "121518", 0, 0.52, 0),
    ("Signal amber", "ffa132", 0.2, 0.21, 3.1),
    ("Red reflector", "b6040c", 0.3, 0.26, 0.45),
    ("Transit ivory", "c4dbd8", 0.25, 0.28, 0.06),
    ("Transit jade", "087b71", 0.4, 0.24, 0.08),
    ("Transit trim", "14282a", 0.48, 0.26, 0.075),
    ("Transit rails", "f5c755", 0.48, 0.26, 0.28),
    ("Transit fascia", "101820", 0.4, 0.2, 0.03),
    ("Transit seat", "415362", 0.15, 0.51, 0.33),
    ("Saloon trim", "161e27", 0.51, 0.26, 0.02),
    ("Passenger silhouette", "131d22", 0.04, 0.58, 0.04),
    ("Ceramic film", "294357", 0.56, 0.135, 0.043),
    ("Route display", "ffae38", 0.12, 0.23, 2.0),
]:
    mat(name, h, mt, r, emit)


def principal(name):
    return D.materials[name].node_tree.nodes["Principled BSDF"]


# Automotive laminated glass, with a shallow Fresnel reflection and a tinted view into the cab.
mat("Transit glazing", "779aa6", 0.56, 0.115)
gt = D.materials["Transit glazing"].node_tree
fr = gt.nodes.new("ShaderNodeFresnel")
fr.inputs[0].default_value = 1.5
g = gt.nodes.new("ShaderNodeBsdfTransparent")
g.inputs[0].default_value = (0.45, 0.58, 0.62, 1)
gm = gt.nodes.new("ShaderNodeMixShader")
gt.links.new(fr.outputs[0], gm.inputs[0])
gt.links.new(g.outputs[0], gm.inputs[1])
gt.links.new(principal("Transit glazing").outputs[0], gm.inputs[2])
gt.links.new(gm.outputs[0], gt.nodes["Material Output"].inputs[0])
fr.location = (-300, 410)
g.location = (-300, 210)
gm.location = (295, 180)
gt.nodes["Material Output"].location = (540, 180)
principal("brake").inputs["Emission Strength"].default_value = 4.2
principal("head").inputs["Emission Strength"].default_value = 6.7


# Section method. Radiused horizontal profiles and a shallow taper catch the street lights.
def contour(z, w, l, offset, r):
    r = min(r, w * 0.467, l * 0.446)
    return [
        (q * (w * 0.5 - r) + r * cos(a), offset + p * (l * 0.5 - r) + r * sin(a), z)
        for k, (q, p) in enumerate([(1, 1), (-1, 1), (-1, -1), (1, -1)])
        for a in [(k + j / 5) * pi / 2 for j in range(6)]
    ]


def shell(b, rows):
    old = None
    for z, w, l, y, r, m in rows:
        new = contour(z, w, l, y, r)
        if old:
            for i in range(len(new)):
                b.poly([old[i - 1], old[i], new[i], new[i - 1]], m)
        else:
            b.poly(new[::-1], m)
        old = new
    b.poly(old, rows[-1][-1])


def digits(b, X, Y, Z, T):
    for i, digit in enumerate(T):
        for j in {
            3: "abcdg",
            2: "abdeg",
            1: "bc",
            6: "acdefg",
            0: "abcdef",
            8: "abcdefg",
        }[digit]:
            x, z, dx, dz = {
                "a": (0, 2, 1.56, 0.26),
                "b": (1, 1, 0.26, 1.58),
                "c": (1, -1, 0.26, 1.58),
                "d": (0, -2, 1.56, 0.26),
                "e": (-1, -1, 0.26, 1.58),
                "f": (-1, 1, 0.26, 1.58),
                "g": (0, 0, 1.56, 0.26),
            }[j]
            b.box(
                X + i * 0.142 + 0.048 * x,
                Y,
                Z + 0.048 * z,
                0.048 * dx,
                0.014,
                0.048 * dz,
                "Route display",
            )


def coach(b, l, w):
    sh = "Transit trim"
    body = "Transit jade"
    ivory = "Transit ivory"
    gl = "Transit glazing"
    shell(
        b,
        [
            (0.19, w - 0.19, l - 0.19, 0, 0.26, sh),
            (0.27, w, l, 0, 0.25, body),
            (0.96, w, l, 0, 0.25, body),
            (1.19, w, l, 0, 0.25, ivory),
            (1.27, w, l, 0, 0.25, sh),
        ],
    )
    shell(
        b,
        [
            (2.56, w, l, 0, 0.25, sh),
            (2.76, w, l, 0, 0.25, sh),
            (2.93, w - 0.015, l - 0.055, 0, 0.24, body),
            (3.015, w - 0.112, l - 0.15, 0, 0.24, body),
            (3.065, w - 0.31, l - 0.31, 0, 0.24, ivory),
        ],
    )
    shell(
        b,
        [
            (1.26, w - 0.014, l - 0.014, 0, 0.239, gl),
            (2.56, w - 0.014, l - 0.014, 0, 0.239, gl),
        ],
    )
    b.box(0, 0, 1.06, 0.11, 8, 1.48, "Transit seat")
    for side in (-1, 1):
        for j in range(11):
            y = -5.42 + j * 1.084
            b.box(side * (w / 2 - 0.032), y, 1.25, 0.075, 0.081, 1.4, sh)
            b.box(side * 0.93, y, 1.12, 0.036, 0.037, 1.45, "Transit rails")
            if j in (10, 0, 5):
                continue
            b.box(side * 0.68, y, 1.28, 0.84, 0.143, 0.55, "Transit seat")
            if (j + side) % 3 == 0:
                continue
            b.box(side * 0.73, y + 0.16, 1.5, 0.37, 0.22, 0.41, "Passenger silhouette")
            b.rod(
                (side * 0.73, y + 0.19, 1.9),
                (side * 0.73, y + 0.19, 2.15),
                0.113,
                "Passenger silhouette",
                10,
                0.09,
            )
        for y in (-3.85, -1.2, 1.38, 3.93):
            b.box(side * 0.64, y, 2.41, 0.095, 2.33, 0.042, "Pearl tube")
            b.box(side * (w * 0.5 + 0.005), y, 0.37, 0.014, 2.34, 0.023, ivory)
            b.box(
                side * (w * 0.5 + 0.015), y, 0.58, 0.015, 0.105, 0.047, "Signal amber"
            )
        for y in (-5.57, 5.57):
            b.box(side * 1.05, y, 1.23, 0.24, 0.135, 1.45, sh)
        for y in (-0.83, 4.57):
            b.box(1.243, y, 0.32, 0.037, 1.5, 2.295, sh)
            for i in (-1, 1):
                b.box(1.266, y + i * 0.365, 0.53, 0.015, 0.58, 1.93, "Ceramic film")
            b.box(1.26, y, 0.32, 0.04, 1.5, 0.042, "Transit rails")
        b.box(side * 1.29, 5.61, 2.32, 0.5, 0.056, 0.07, sh)
        b.box(side * 1.475, 5.67, 1.92, 0.135, 0.115, 0.47, sh)
        b.box(side * 0.993, -5.775, 0.41, 0.087, 0.06, 0.57, "brake")
        b.box(side * 0.84, 5.79, 0.7, 0.352, 0.061, 0.072, "head")
        b.box(side * 0.92, 5.785, 0.49, 0.12, 0.069, 0.087, "Pearl reflector")
        for y in (-5.8, 5.8):
            b.box(side * 0.91, y, 2.82, 0.072, 0.033, 0.052, "Signal amber")
    for side in (-1, 1):
        b.box(0, side * 5.78, 2.315, 1.75, 0.06, 0.407, sh)
        digits(b, -0.74, side * 5.819, 2.53, [3, 2, 6] if side < 0 else [6, 2, 3])
        for j in range(11):
            for z in [2.478, 2.547]:
                b.box(
                    (-0.16 + j * 0.081) * -side,
                    side * 5.817,
                    z,
                    0.066,
                    0.014,
                    0.044,
                    "Route display",
                )
        b.box(0, side * 5.79, 1.218, 1.98, 0.042, 0.053, body)
    b.box(0, -5.78, 1.25, 1.91, 0.06, 1.11, body)
    for z in range(8):
        b.box(0, -5.825, 1.45 + 0.075 * z, 1.6, 0.049, 0.039, sh)
    # Recessed roof condensers and four spaced fans.
    shell(
        b,
        [
            (3.055, 1.87, 6.28, -0.15, 0.24, sh),
            (3.15, 1.83, 6.12, -0.15, 0.23, ivory),
            (3.32, 1.65, 5.76, -0.15, 0.23, ivory),
        ],
    )
    for y in (-2.13, -0.83, 0.47, 1.77):
        b.rod((0, y, 3.312), (0, y, 3.335), 0.538, sh, 32)
        for k in range(12):
            b.box(0, y, 3.338, 1.076, 0.016, 0.018, "steel", k * pi / 12)
        for k in (-1, 1):
            for j in range(9):
                b.box(
                    k * 0.683,
                    y - 0.415 + j * 0.104,
                    3.32,
                    0.172,
                    0.036,
                    0.014,
                    "Graphite",
                )
    for y in (-4.38, 4.23):
        b.box(0, y, 3.068, 0.923, 1.119, 0.074, sh)
        b.box(0, y, 3.142, 0.84, 1.043, 0.028, ivory)


def saloon(b, l, w, i, paint):
    van = i == 10
    taxi = i in (6, 7)
    suv = i in (1, 2, 5, 8)
    col = "taxi" if taxi else paint
    glass = "Ceramic film"
    trim = "Saloon trim"
    half = l / 2
    z = 1.03 if suv else 0.95
    shell(
        b,
        [
            (0.158, w - 0.26, l - 0.28, 0, 0.33, trim),
            (0.215, w - 0.18, l - 0.145, 0, 0.35, trim),
            (0.309, w - 0.076, l - 0.065, 0, 0.339, col),
            (0.48, w - 0.018, l, 0, 0.34, col),
            (0.68, w, l, 0, 0.34, col),
            (0.762, w - 0.035, l - 0.034, 0, 0.35, col),
            (z - 0.086, w - 0.069, l - 0.225, -0.068, 0.375, col),
            (z, w - 0.115, l - 0.586, -0.14, 0.38, paint),
        ],
    )
    top = 2.56 if van else 1.68 if suv else 1.476 + 0.035 * (i % 3)
    long = 4.74 if van else 0.61 * l if suv else l * (0.39 + 0.038 * (i % 3))
    base = 4.99 if van else l * (0.785 if suv else 0.736)
    yc = -0.312 if van else -0.335 if suv else -0.266
    wid = w * (0.926 if van else 0.817 if suv else 0.779)
    shell(
        b,
        [
            (z - 0.043, w - 0.135, base + 0.04, -0.223, 0.29, trim),
            (z + 0.009, w - 0.158, base, -0.223, 0.26, trim),
            (top - 0.117, wid, long, yc, 0.272, glass),
            (top - 0.079, wid - 0.017, long - 0.07, yc, 0.237, trim),
            (top - 0.023, wid - 0.146, long - 0.258, yc, 0.22, paint),
            (top, wid - 0.295, long - 0.535, yc, 0.206, paint),
        ],
    )
    if van:
        b.box(0, -1.003, 1.032, w - 0.102, 3.394, 1.454, paint)
    elif taxi:
        b.box(0, -0.364, top, 0.773, 0.295, 0.166, "white")
        b.box(0, -0.522, top + 0.03, 0.68, 0.033, 0.1, "taxi")
    elif i in (0, 1, 3, 5, 8):
        b.box(0, yc, top - 0.002, wid * 0.694, long * 0.546, 0.012, glass)
    for side in (-1, 1):
        for k in (-0.459, -0.037, 0.459):
            st = (side * (w / 2 - 0.097), -0.223 + base * k, z)
            en = (side * (wid / 2 - 0.034), yc + long * k, top - 0.06)
            b.rod(
                st,
                en,
                0.043 if k > -0.45 else 0.074,
                trim if abs(k) < 0.1 else paint,
                8,
            )
        b.rod(
            (side * (w / 2 - 0.069), -0.223 - base * 0.42, z),
            (side * (w / 2 - 0.069), -0.223 + base * 0.42, z),
            0.014,
            "chrome",
            6,
        )
        if suv:
            b.rod(
                (side * 0.584, yc - long * 0.362, top + 0.012),
                (side * 0.584, yc + long * 0.362, top + 0.012),
                0.023,
                "alu",
                6,
            )
        b.box(side * w * 0.49, 0.787, z - 0.023, 0.17, 0.105, 0.066, trim)
        b.box(
            side * (w / 2 + 0.057),
            0.805,
            z + 0.02,
            0.189,
            0.134,
            0.082,
            paint,
            0.18 * side,
        )
        b.box(
            side * (w / 2 + 0.057),
            0.873,
            z + 0.032,
            0.124,
            0.017,
            0.018,
            "Pearl reflector",
        )
        for k in (-1.156, -0.18):
            b.box(side * (w / 2 - 0.009), k, 0.76, 0.026, 0.197, 0.03, "chrome")
            b.rod(
                (side * w * 0.5, k - 0.14, 0.451),
                (side * (w / 2 - 0.053), k - 0.14, z),
                0.008,
                trim,
                5,
            )
        # Lamp housings, position lights, individual projectors and segmented LED tails.
        for j in (-1, 1):
            b.box(
                side * 0.542,
                j * (half - 0.014),
                0.571,
                0.585,
                0.049,
                0.168,
                "Red reflector" if j < 0 else trim,
            )
        b.box(side * 0.55, half + 0.013, 0.678, 0.499, 0.034, 0.022, "head")
        for k in range(2):
            b.rod(
                (side * (0.584 + k * 0.113), half - 0.031, 0.613),
                (side * (0.584 + k * 0.113), half + 0.04, 0.613),
                0.044,
                "head",
                10,
            )
        b.box(side * 0.77, half, 0.56, 0.063, 0.048, 0.038, "Signal amber")
        for k in range(5):
            b.box(
                side * (0.36 + k * 0.093),
                -half - 0.021,
                0.674 - k * 0.009 * (i % 3),
                0.082,
                0.041,
                0.045,
                "brake",
            )
        b.box(side * 0.783, -half - 0.012, 0.55, 0.049, 0.037, 0.126, "brake")
        b.box(side * 0.65, -half - 0.01, 0.314, 0.256, 0.037, 0.028, "Red reflector")
    if i % 3 != 1:
        b.box(0, -half - 0.017, 0.667, 0.672, 0.035, 0.022, "brake")
    b.box(0, half - 0.026, 0.316, w * 0.648, 0.081, 0.152, trim)
    b.box(0, -half + 0.032, 0.217, w * 0.648, 0.085, 0.108, trim)
    b.box(0, -half - 0.026, 0.756, 0.1, 0.02, 0.039, "chrome")
    for y in (-half - 0.022, half + 0.026):
        b.box(0, y, 0.485, 0.439, 0.037, 0.144, "EV plate")
        for t in range(7):
            b.box(
                -0.18 + 0.059 * t,
                y + 0.022 * (1 if y > 0 else -1),
                0.512,
                0.023,
                0.014,
                0.085,
                trim,
            )


def wheels(b, w, l, bus):
    r = 0.475 if bus else 0.343
    for side in (-1, 1):
        for Y in [-l * 0.31, l * 0.31]:
            for d, D0, R0, m in [
                (-0.239, 0.01, r, "Tyre wall"),
                (0.007, 0.026, r * 0.723, "steel"),
                (0.024, 0.03, r * 0.583, "Saloon trim"),
                (0.029, 0.055, r * 0.211, "chrome"),
            ]:
                b.rod(
                    (side * (w * 0.5 + d), Y, r),
                    (side * (w * 0.5 + D0), Y, r),
                    R0,
                    m,
                    24,
                )
            for j in range(10):
                a = j * pi / 5
                b.rod(
                    (side * (w * 0.5 + 0.051), Y, r),
                    (
                        side * (w * 0.5 + 0.036),
                        Y + r * 0.65 * cos(a),
                        r + r * 0.65 * sin(a),
                    ),
                    0.017,
                    "alu",
                    5,
                )


fleet = {
    m
    for ob in C["Vehicles"].objects
    if ob.type == "MESH"
    for m in [ob.data]
    if any(t.name.startswith("Pearl 0") or t.name == "Pearl 10" for t in m.materials)
}
print("Vehicle types", len(fleet), flush=True)
assert len(fleet) == 11
for old in sorted(fleet, key=lambda m: m.name):
    paint = next(
        t.name
        for t in old.materials
        if t.name.startswith("Pearl ") and t.name[6:].isdigit()
    )
    i = int(paint[-2:])
    bus = i == 9
    van = i == 10
    w = 2.48 if bus else 2.14 if van else 1.91
    l = 11.6 if bus else 5.8 if van else 4.5 + 0.12 * (i % 3)
    b = Batch()
    if bus:
        coach(b, l, w)
    else:
        saloon(b, l, w, i, paint)
    wheels(b, w, l, bus)
    model = b.build("Transit fleet %02d" % i, "Vehicles")
    # Bake small radii once per shared mesh rather than once per vehicle, or per frame.
    bevel = model.modifiers.new("Pressed edges", "BEVEL")
    bevel.width = 0.009 if bus else 0.011
    bevel.segments = 2
    bevel.limit_method = "ANGLE"
    bevel.angle_limit = 0.58
    bpy.context.view_layer.update()
    evaluated = model.evaluated_get(bpy.context.evaluated_depsgraph_get())
    mesh = D.meshes.new_from_object(evaluated)
    mesh.name = "Urban fleet • %02d" % i
    old.user_remap(mesh)
    D.objects.remove(model, do_unlink=True)
    p = principal(paint)
    p.inputs["Coat Weight"].default_value = 0.61
    p.inputs["Coat Roughness"].default_value = 0.104
print("Linked transport complete", flush=True)
