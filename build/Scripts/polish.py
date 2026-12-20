# bring a streak of sun down Yitian
sun = C["Lighting"].objects[0]
sun.rotation_euler = Vector((0.13, 0.9, -0.5)).to_track_quat("-Z", "Y").to_euler()
s.world.node_tree.nodes["Sky Texture"].sun_rotation = radians(172)
sun.data.color = (1, 0.685, 0.43)
sun.data.energy = 8
# diffuse grading
s.view_settings.exposure = -0.12
s.view_settings.use_curve_mapping = False
s.frame_set(1)
bs, ways, parks = json.load(open(R + "GIS/blocks.json"))
# spandrels, vertical strips, facade reveals for mid-field commercial high-rises
b = Batch()
for oid, n, v, p, x, y, h, z, src, k in bs:
    if (
        oid in omit
        or hero(x, y)
        or inroute(x, y) < 155
        or h < 74
        or hypot(x, y) > 1730
        or len(p) > 28
    ):
        continue
    for (X, Y), (U, V) in zip(p, p[1:] + p[:1]):
        l = hypot(U - X, V - Y)
        if l < 9:
            continue
        if oid % 3:
            for j in range(0, int(l), 6 if oid % 2 else 4):
                f = j / l
                b.box(
                    X + f * (U - X),
                    Y + f * (V - Y),
                    z,
                    0.6,
                    0.6,
                    h - z + 0.5,
                    "steel" if oid % 4 else "alu",
                )
        for zz in np.arange(z + 4, h, 4.25 if oid % 3 == 0 else 15):
            b.strip(X, Y, U, V, zz, 0.65, "alu" if oid % 2 else "shadow", 0.49)
        b.strip(X, Y, U, V, h, 0.88, "chrome", 1.58)
b.build("CBD • secondary fins & spandrels", "Building Details")
# country park and hill tone
ob = C["Terrain"].objects[0]
for k in range(len(ob.data.materials)):
    if ob.data.materials[k].name in ("hill2", "woods"):
        ob.data.materials[k] = D.materials["hill"]
for o in C["Vegetation"].objects:
    if "Futian" not in o.name or "nursery" not in o.name:
        continue
    b = Batch()
    j = int(o.name.split("crown ")[1][0])
    for i in range(8):
        a = i * 2.4
        cloud(
            b,
            2.1 * cos(a),
            2.1 * sin(a),
            u(4.7, 7.3),
            u(2, 3.1),
            u(2, 3.25),
            u(2.3, 3.6),
            pick(
                ["leaf", "leaf3", "leaf", "leaf4"]
                if j != 1
                else ["leaf4", "leaf2", "leaf3"]
            ),
            5,
        )
    b.rod((0, 0, -0.26), (0, 0, 5.7), 0.25, "bark", 5)
    tmp = b.build("Clustered canopy " + str(j), "Vegetation", True)
    o.data.use_fake_user = True
    o.data = tmp.data
    D.objects.remove(tmp, do_unlink=True)
# eliminate intersecting flows at grade by stacking cross-axis vehicles at the hold lines
s.frame_set(1)
for index, o in enumerate(list(C["Vehicles"].objects)[198:398]):
    j = -1 if index < 100 else 1
    lane = (index % 100) // 25
    k = index % 25
    x = -401 + j * (39 + 18 * k)

    def pose(x):
        return (x, 278 + (x + 550) * 0.021 + j * (6.55 + lane * 3.61), 0.026)

    move(o, pose(x + j * min(k * 13, 190)), pose(x), j * pi / 2 + 0.021)
# avoid queueing outside frontage limits
for o in list(C["Vehicles"].objects)[398:]:
    for frame in [1, 2100]:
        s.frame_set(frame)
        if o.location.x < -838:
            fc = (
                o.animation_data.action.layers[0]
                .strips[0]
                .channelbag(o.animation_data.action_slot)
                .fcurves[0]
            )
            if fc.evaluate(1) < -835:
                o.hide_render = True
                o.keyframe_insert(data_path="hide_render", frame=1)
            else:
                stop = next((f for f in range(2, 2101) if fc.evaluate(f) < -843), 2100)
                o.hide_render = False
                o.keyframe_insert(data_path="hide_render", frame=stop - 1)
                o.hide_render = True
                o.keyframe_insert(data_path="hide_render", frame=stop)
# continuous pedestrian paths on the promenade
s.frame_set(1)
for i, o in enumerate(C["Pedestrians"].objects):
    j = 1 if i >= 60 else -1
    bike = "Bicycle" in o.name
    d = j if bike else (-1 if i % 2 else 1)
    v = d * (3.7 if bike else 1.12)
    y = 454 + (i % 60) * 6.3

    def at(t):
        Y = y + v * t
        return (
            axis(Y)
            + j
            * (
                (23.2 if bike else 25.5 + d * 0.6)
                if j == -1
                else (15.6 if bike else 19.8 + d * 0.78)
            ),
            Y,
            0.18,
        )

    move(o, at(0), at(35), pi * (d < 0) + 0.012)
view(727)
s.render.filepath = "//Renders/Sequence/SZ_"
save("12 Detail pass")
