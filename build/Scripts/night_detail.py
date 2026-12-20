import bpy, os, bmesh

R = os.path.dirname(bpy.data.filepath) + "/"
for f in ("core", "lane", "facades"):
    exec(compile(open(R + "Scripts/" + f + ".py").read(), f, "exec"), globals())
assert D.filepath.endswith("Shenzhen_Night_FHD.blend")
# Remove distant roadway proxy emission within the detailed street section.
ob = next(o for o in C["Lighting"].objects if o.name.startswith("Street grid"))
bm = bmesh.new()
bm.from_mesh(ob.data)
remove = []
for face in bm.faces:
    x, y, z = face.calc_center_median()
    if (
        (-520 < x < -269 and 146 < y < 975)
        or (-820 < x < -295 and 220 < y < 575)
        or (-564 < x < -195 and -414 < y < 320)
    ):
        remove.append(face)
bmesh.ops.delete(bm, geom=remove, context="FACES")
bm.to_mesh(ob.data)
bm.free()
ob.data.update()


# physically visible luminaire arms at the park and elevated frontage
def flood(x, y, z, energy, co=(1, 0.65, 0.36), rad=2, lim=35):
    d = D.lights.new("Uplight", "POINT")
    d.energy = energy
    d.color = co
    d.shadow_soft_size = rad
    d.use_shadow = False
    d.use_custom_distance = True
    d.cutoff_distance = lim
    l = obj("Promenade", d, "Lighting")
    l.location = (x, y, z)


for x, y in [
    (-423, 459),
    (-422, 400),
    (-432, 386),
    (-448, 374),
    (-488, 352),
    (-555, 365),
    (-401, 813),
    (-368, 629),
]:
    flood(x, y, 6.45, 1100, (1, 0.58, 0.31))
for x in range(-286, 195, 47):
    flood(x, 701, 58, 63000, (0.45, 0.6, 1), 17, 68)
for j in (-1, 1):
    for y in range(332, 812, 37):
        flood(-48 + j * 103, y, 8, 4200, (1, 0.46, 0.22))
for i in [-1, 1]:
    for y in range(303, 879, 28):
        if i == -1 and y < 560:
            continue
        flood(
            axis(y) + i * 16,
            y,
            3,
            300,
            (0.55, 0.75, 1) if y % 3 else (1, 0.57, 0.24),
            1,
            12,
        )
# Roofline lighting provides scale in the 6000 m opening.
bs, ways, parks = json.load(open(R + "GIS/blocks.json"))
b = Batch()
for oid, n, v, p, x, y, h, z, src, k in bs:
    if (
        h < 28
        or len(p) > 32
        or hypot(x, y) > 5220
        or (-530 < x < -420 and -421 < y < -312)
        or k == "building:part"
        or oid in [923157986, 529086136, 146862823]
        or (-330 < x < 220 and 600 < y < 800)
    ):
        continue
    if oid % 4 != 0 and h < 59:
        continue
    if (x + 405) ** 2 + (y - 530) ** 2 < 260**2:
        continue
    hue = pick(
        ["Lantern • amber", "Linear • pearl", "Linear • champagne", "Linear • cool"]
    )
    if h > 102 or oid % 9 == 1:
        for (a, bb), (c, d) in zip(p, p[1:] + p[:1]):
            if hypot(a - c, bb - d) > 6:
                b.strip(a, bb, c, d, h + 1.81, 0.79, hue)
    elif oid % 2 == 1:
        b.box(x, y, h + 4.9, 1.9, 1.23, 0.31, hue)
for j in [-1, 1]:
    for x in range(-275, 220, 55):
        for i in range(9):
            a = i / 9
            c = (i + 1) / 9
            y = -854 + 171 * (j > 0) + 52
            b.rod(
                (x + a * 55, y, 24.4 + 9 * sin(pi * a)),
                (x + c * 55, y, 24.4 + 9 * sin(pi * c)),
                0.6,
                "Linear • pearl",
                4,
            )
    for i in range(13):
        y = 341 + i * 20
        b.box(-48 + j * 86, y, 1.1, 28, 0.48, 0.12, "Linear • champagne")
b.build("Roof beacons and precinct washes", "Lighting")
# spandrels and ceiling strips in illuminated office bays
b = Batch()
mat("Frosted blind", "b6a895", 0.2, 0.38, 0.15)
mat("Pendant", "ffefcf", 0.1, 0.24, 2.35)
mat("Room shadow", "312e33", 0.12, 0.4, 0.024)
mat("Office trim", "0c1d2d", 0.4, 0.29, 0.05)
for o in [*C["Hero Buildings"].objects, *C["Building Details"].objects]:
    if o.type != "MESH":
        continue
    mid = {
        i
        for i, m in enumerate(o.data.materials)
        if m.name
        in [
            "pane7",
            "pane6",
            "Office 0",
            "Office 1",
            "Office 2",
            "Office 3",
            "Office 4",
        ]
    }
    if not mid:
        continue
    for f in o.data.polygons:
        if f.material_index not in mid or len(f.vertices) != 4 or f.area < 2:
            continue
        x, y, z = f.center
        if not (-825 < x < -346 and 230 < y < 912):
            continue
        a, e, q, t = [o.data.vertices[v].co.copy() for v in f.vertices]
        if abs(a.z - e.z) > 0.05 or t.z - a.z < 2:
            continue
        N = f.normal * 0.019

        def band(l, r, bot, top, m, depth=1):
            def pt(i, j):
                return a + (e - a) * i + (t - a) * j + N * depth

            b.poly([pt(l, bot), pt(r, bot), pt(r, top), pt(l, top)], m)

        band(0, 1, 0.035, 0.2, "Office trim")
        band(
            0.08,
            0.95,
            0.83,
            0.865,
            pick(["Pendant", "Frosted blind", "Linear • pearl"]),
        )
        band(0, 1, 0.93, 0.99, "Frosted blind")
        if rng.random() < 0.42:
            band(0.01, 0.99, 0.62, 0.94, "Frosted blind", 1.21)
            for ii in range(6):
                band(
                    0.01, 0.99, 0.62 + 0.05 * ii, 0.633 + 0.05 * ii, "Office trim", 1.4
                )
        if rng.random() < 0.54:
            l = u(0.06, 0.42)
            band(l, l + 0.38, 0.2, u(0.31, 0.47), "Room shadow", 1.22)
        if rng.random() < 0.25:
            band(0.13, 0.2, 0.13, 0.98, "Office trim", 1.48)
b.build("Clerestories • blinds and office silhouettes", "Building Details")
for n in s.compositing_node_group.nodes:
    if n.type == "GLARE":
        n.inputs["Strength"].default_value = 0.46
    if n.type == "MATH":
        n.inputs[1].default_value = 0.65
for k in ["Highway • minor", "Highway • sodium"]:
    D.materials[k].node_tree.nodes.get("Principled BSDF").inputs[
        "Emission Strength"
    ].default_value *= 0.75
s.view_settings.exposure = 0.26
s.frame_set(737)
bpy.ops.wm.save_as_mainfile(filepath=D.filepath, compress=True)
