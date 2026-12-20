"""Detailed night edition. Preserve source and rebuild the occupied façades as room bays."""

import os, sys, bpy, bmesh, time
from pathlib import Path

R = os.path.dirname(bpy.data.filepath) + "/"
assert bpy.data.filepath.endswith("Shenzhen_Night_South_QHD.blend")


def run(k):
    exec(compile(open(R + "Scripts/" + k + ".py").read(), k, "exec"), globals())


run("core")
run("facades")
run("route")
rng.seed(49412)
bs, ways, parks = json.load(open(R + "GIS/blocks.json"))
foot = {r[0]: r[3] for r in bs}
ids = {529086136, 923157986, 269895565, 269895573, 304053233, 529086137}
clock = time.monotonic
start = clock()


def drop(o, condition):
    m = o.data
    bm = bmesh.new()
    bm.from_mesh(m)
    faces = [f for f in bm.faces if condition(m.materials[f.material_index].name, f)]
    print("Updating", o.name, len(faces), flush=True)
    bmesh.ops.delete(bm, geom=faces, context="FACES")
    bm.to_mesh(m)
    bm.free()
    m.update()


def change(k, v):
    D.materials[k].node_tree.nodes["Principled BSDF"].inputs[
        "Emission Strength"
    ].default_value = v


def glossy(k, h, metal, rough, level):
    mat(k, h, metal, rough, level)
    return k


for k, h, mt, ro, em in [
    ("Isolator", "0a1521", 0.25, 0.32, 0.11),
    ("Graphite", "223546", 0.62, 0.19, 0.13),
    ("Anodized", "7490a8", 0.83, 0.18, 0.12),
    ("Satin zinc", "b2bdd1", 0.83, 0.28, 0.2),
    ("Brass edge", "f0bd79", 0.64, 0.2, 0.45),
    ("Frit", "465e73", 0.4, 0.22, 0.18),
    ("Slab", "1c2731", 0.5, 0.35, 0.12),
    ("Veneer", "9a6843", 0.14, 0.27, 0.25),
    ("Screen", "83c8fb", 0.4, 0.26, 1.3),
    ("Leather", "3e4856", 0.12, 0.55, 0.19),
    ("Graphite desk", "5c6671", 0.15, 0.51, 0.28),
    ("Tungsten", "ffbc73", 0.15, 0.26, 2.2),
    ("Pearl tube", "eedec4", 0.23, 0.18, 2.7),
    ("Cabinet", "725e48", 0.12, 0.37, 0.4),
    ("Leaf indoor", "437357", 0.1, 0.4, 0.22),
    ("Linen", "a79b86", 0.1, 0.7, 0.39),
    ("Oak", "ae835a", 0.1, 0.37, 0.4),
    ("Monitor", "0c1923", 0.4, 0.24, 0.05),
    ("Blind fabric", "c4c7c2", 0.18, 0.62, 0.31),
    ("Blade shadow", "313944", 0.3, 0.45, 0.29),
    ("Cool rib", "9cc4dc", 0.58, 0.29, 0.55),
    ("Step light", "ffc37b", 0.25, 0.25, 2.4),
    ("Steel tread", "535f65", 0.41, 0.28, 0.135),
    ("Parapet", "3e5668", 0.44, 0.32, 0.17),
]:
    glossy(k, h, mt, ro, em)
for k, v in [
    ("Blade • pearl edge", 0.25),
    ("Blade • cool rim", 0.55),
    ("Blade • warm inlay", 0.64),
    ("Ribbon • soft gold", 1.68),
    ("Linear • pearl", 1.85),
    ("Linear • champagne", 1.92),
    ("Linear • cool", 2.1),
]:
    change(k, v)
# Lighting zones for the individual offices. The ceiling rolls off into shadow between luminaires.
palette = [
    "c3dcf1",
    "f4cca0",
    "e7e1d1",
    "f7e6cc",
    "b0c8dc",
    "718499",
    "314459",
    "4c6677",
]
for idx, h in enumerate(palette):
    for typ, energy in [
        ("wall", 0.52),
        ("ceiling", 0.9),
        ("lamp", 3.0),
        ("shade", 0.34),
    ]:
        k = f"Fitout {typ} {idx}"
        mat(
            k,
            h,
            0.08,
            0.47,
            energy * [0.85, 0.83, 1.15, 0.49, 0.54, 0.28, 0.13, 0.17][idx],
        )
        if typ in ["wall", "ceiling", "shade"]:
            tree = D.materials[k].node_tree
            p = tree.nodes.get("Principled BSDF")
            co = tree.nodes.new("ShaderNodeTexCoord")
            co.location = (-1000, 280)
            v = tree.nodes.new("ShaderNodeVectorMath")
            v.operation = "MULTIPLY"
            v.location = (-810, 280)
            v.inputs[1].default_value = (0.32, 0.32, 0.74)
            tree.links.new(co.outputs["Object"], v.inputs[0])
            n = tree.nodes.new("ShaderNodeTexNoise")
            n.inputs["Scale"].default_value = 1.1
            n.inputs["Detail"].default_value = 2
            n.location = (-600, 280)
            tree.links.new(v.outputs[0], n.inputs[0])
            c = tree.nodes.new("ShaderNodeValToRGB")
            c.location = (-375, 280)
            for el, f, x in zip(c.color_ramp.elements, [0.16, 1.13], [0.25, 0.73]):
                el.position = x
                el.color = [v0 * f for v0 in lin(h)[:3]] + [1.0]
            tree.links.new(n.outputs[0], c.inputs[0])
            tree.links.new(c.outputs[0], p.inputs["Emission Color"])
# Real reflections from HDR captures in this model. A Fresnel term increases reflectance at grazing angles.
images = {}
for name in ["Terrace", "Upper", "Yitian"]:
    im = D.images.load(R + "Textures/Glass/" + name + "_16.exr", check_existing=True)
    im.pack()
    im.filepath = "//Textures/Glass/" + name + "_16.exr"
    images[name] = im


def glass(key, probe, transmit, power, tint, offset):
    m = D.materials.new(key)
    m.use_nodes = True
    m.surface_render_method = "BLENDED"
    m.use_transparency_overlap = False
    m.use_backface_culling = True
    m.diffuse_color = (*tint, 0.48)
    t = m.node_tree
    t.nodes.clear()

    def node(k, x, y):
        n = t.nodes.new("ShaderNode" + k)
        n.location = (x, y)
        return n

    link = t.links.new
    geo = node("NewGeometry", -1460, 120)
    incoming = node("VectorMath", -1200, 190)
    incoming.operation = "SCALE"
    incoming.inputs["Scale"].default_value = -1
    link(geo.outputs["Incoming"], incoming.inputs[0])
    noise = node("TexNoise", -1270, -110)
    noise.inputs["Scale"].default_value = 0.36
    noise.inputs["Detail"].default_value = 2.7
    noise.inputs["Roughness"].default_value = 0.49
    link(geo.outputs["Position"], noise.inputs[0])
    warp = node("VectorMath", -1030, -180)
    warp.operation = "MULTIPLY_ADD"
    warp.inputs[1].default_value = (0.046, 0.046, 0.045)
    warp.inputs[2].default_value = (-0.023, -0.023, -0.0225)
    link(noise.outputs["Color"], warp.inputs[0])
    normal = node("VectorMath", -840, -110)
    normal.operation = "ADD"
    link(geo.outputs["Normal"], normal.inputs[0])
    link(warp.outputs[0], normal.inputs[1])
    ref = node("VectorMath", -625, 200)
    ref.operation = "REFLECT"
    link(incoming.outputs[0], ref.inputs[0])
    link(normal.outputs[0], ref.inputs[1])
    rot = node("VectorMath", -430, 190)
    rot.operation = "ADD"
    link(ref.outputs[0], rot.inputs[0])
    rot.inputs[1].default_value = offset
    tex = node("TexEnvironment", -250, 200)
    tex.image = images[probe]
    tex.interpolation = "Linear"
    link(rot.outputs[0], tex.inputs[0])
    co = node("MixRGB", 60, 190)
    co.blend_type = "ADD"
    co.inputs[0].default_value = 1
    co.inputs[2].default_value = (*tint, 1)
    link(tex.outputs[0], co.inputs[1])
    em = node("Emission", 320, 190)
    em.inputs["Strength"].default_value = power
    link(co.outputs[0], em.inputs[0])
    tr = node("BsdfTransparent", 320, 390)
    tr.inputs[0].default_value = (0.67, 0.77, 0.82, 1)
    fr = node("Fresnel", -270, -260)
    fr.inputs[0].default_value = 1.54
    mul = node("Math", 40, -130)
    mul.operation = "MULTIPLY_ADD"
    mul.inputs[1].default_value = transmit * 0.81
    mul.inputs[2].default_value = 1 - transmit
    link(fr.outputs[0], mul.inputs[0])
    blend = node("MixShader", 550, 280)
    link(mul.outputs[0], blend.inputs[0])
    link(tr.outputs[0], blend.inputs[1])
    link(em.outputs[0], blend.inputs[2])
    link(blend.outputs[0], node("OutputMaterial", 770, 260).inputs[0])
    return key


glass("Low E • Exchange", "Terrace", 0.69, 1.32, (0.014, 0.033, 0.058), (0, 0, 0))
glass("Low E • Sky", "Upper", 0.72, 1.46, (0.022, 0.051, 0.079), (0, 0, 0))
glass("Low E • Boulevard", "Yitian", 0.69, 1.34, (0.006, 0.018, 0.036), (0, 0, 0))
glass("Low E • Vestibule", "Yitian", 0.81, 0.91, (0.012, 0.023, 0.034), (0, 0, 0))
# Remove the original flush front panels on just these towers, leaving the structure and crown intact.
for ob in list(C["Hero Buildings"].objects) + list(C["Building Details"].objects):
    if ob.name.startswith("Clerestories"):
        drop(
            ob,
            lambda k, f: -725 < f.calc_center_median().x < -420
            and 385 < f.calc_center_median().y < 755,
        )
    elif ob.name.startswith("02 • Shenzhen Stock") or any(
        ob.name.endswith(str(i)) for i in ids
    ):
        drop(
            ob,
            lambda k, f: k.startswith(("wall", "pane", "Office "))
            or k in ["lobby", "obsidian", "glass"],
        )
for obj0 in C["Street Furniture"].objects:
    if obj0.name.startswith("Signals • street"):
        drop(
            obj0,
            lambda k, f: any(
                X - 11.12 < f.calc_center_median().x < X + 1.19
                and abs(f.calc_center_median().y - Y) < 17
                and f.calc_center_median().z < 6.83
                and k in ["lobby", "glass", "obsidian", "warm"]
                for X, Y in [(-435, 543), (-437, 651), (-439, 431), (-437, 706)]
            ),
        )
print("Prepared", clock() - start, flush=True)
run("studio_interiors")
if os.path.exists(R + "Scripts/studio_city.py"):
    run("studio_city")
s["Architecture"] = (
    "Recessed offices and transoms, camera-dependent glass, site-specific HDR probes, occupied lobbies, lantern screens and illuminated mechanical floors"
)
s.name = "FUTIAN / After Dark • Architectural detail"
s.render.filepath = "//Renders/Architecture/Frames/SZ_"
s.frame_set(1361)
print(
    "Final faces",
    sum(len(m.polygons) for m in D.meshes),
    "time",
    clock() - start,
    flush=True,
)
bpy.ops.wm.save_as_mainfile(
    filepath=R + "Shenzhen_Night_Architecture_QHD.blend", compress=True
)
