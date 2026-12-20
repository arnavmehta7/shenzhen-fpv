# reinforce landscape, river and bridges
b = Batch()
for i, k, v, n, p, t in data():
    if len(p) < 3:
        continue
    if (
        v in ("golf_course", "nature_reserve", "wetland", "grassland", "mud")
        and p[0] == p[-1]
    ):
        b.poly(
            [(x, y, -0.145) for x, y in p[:-1]],
            "woods" if v in ("wetland", "nature_reserve") else "park",
        )
    if k == "waterway" and v in ("river", "canal"):
        for (x, y), (X, Y) in zip(p, p[1:]):
            b.strip(x, y, X, Y, -0.088, 49 if "Sham" in n else 12, "water")
b.build("Sham Chun • estuary • wetlands & golf", "Terrain")
# merge lawn underlay into the same concrete tone around the CBD
m = D.materials["base"]
p = m.node_tree.nodes.get("Principled BSDF")
p.inputs[0].default_value = lin("858a82")
for no in D.materials["plaza"].node_tree.nodes:
    if no.type == "MIX_RGB":
        no.inputs[1].default_value = lin("747871")
        no.inputs[2].default_value = lin("969c94")
# urban greenspace and hedging
b = Batch()
for x in [-375, -425]:
    for y in range(420, 788, 20):
        if skip(y):
            continue
        if x == -425 and y < 550:
            continue
        b.box(x, y, 0.16, 2, 16, 0.4, "concrete")
        b.box(x, y, 0.56, 1.86, 15.8, 0.66, "leaf3")
for x in range(-585, -440, 2):
    for j in (-1, 1):
        for k in range(12):
            X = x + u(-1, 1)
            Y = side(x) + j * u(5.65, 7.14)
            z = u(0.78, 1.14)
            for i in range(3):
                b.poly(
                    [
                        (X - 0.19, Y, z - 0.08),
                        (X, Y - 0.19, z),
                        (X + 0.19, Y, z + 0.1),
                        (X, Y + 0.16, z + 0.2),
                    ],
                    pick(["leaf2", "leaf4", "leaf3", "leaf", "flowers"]),
                )
# gesture of a pedestrian overpass south of the route
for y in (124, -543):
    b.box(-390, y, 7.75, 67, 4.5, 1.15, "tile")
    for j in [-1, 1]:
        b.box(-390 + j * 21, y, 0, 1.8, 3, 8, "concrete")
        b.box(-390, y + j * 2.1, 8.91, 67, 0.16, 1.3, "glass")
        b.box(-390, y + j * 2.1, 10.2, 67, 0.16, 0.15, "alu")
        for i in range(24):
            b.box(-390 + j * 32, y - i * 0.43, i * 0.37, 3, 0.55, 0.4, "concrete")
b.build("Flower beds • plaza planters • footbridges", "Infrastructure")
# eastern sunlight highlights for shaded facades, golden SW key
sun = C["Lighting"].objects[0]
sun.rotation_euler = Vector((0.375, 0.86, -0.46)).to_track_quat("-Z", "Y").to_euler()
sun.data.energy = 7.5
sun.data.color = (1, 0.73, 0.46)
s.world.node_tree.nodes.get("Sky Texture").sun_rotation = radians(156)
s.world.node_tree.nodes["Background"].inputs[1].default_value = 0.23
s.view_settings.exposure = -0.24
nt = s.compositing_node_group
for no in nt.nodes:
    if no.type == "MATH":
        no.inputs[1].default_value = 0.39
    if no.type == "MIX":
        no.inputs[7].default_value = (0.57, 0.87, 1.25, 1.0)
# add blue zenith to environmental lighting
w = s.world.node_tree
sky = w.nodes["Sky Texture"]
t = w.nodes.new("ShaderNodeMixRGB")
t.blend_type = "MULTIPLY"
t.inputs[0].default_value = 0.67
t.inputs[2].default_value = (0.57, 0.79, 1.05, 1)
t.location = (-340, 0)
w.links.new(sky.outputs[0], t.inputs[1])
w.links.new(t.outputs[0], w.nodes["Background"].inputs[0])
for i in range(8):
    p = D.materials["pane" + str(i)].node_tree.nodes.get("Principled BSDF")
    p.inputs["Metallic"].default_value = 0.88
    p.inputs["Roughness"].default_value = 0.065 + 0.009 * (i % 3)
    p.inputs["Coat Weight"].default_value = 0.44
    p.inputs["Coat Roughness"].default_value = 0.055
# retain lightweight animated nursery for the preview; detailed leaves for beauty passes
for j in ("Ficus", "Camphor"):
    tree = next(
        o for o in C["Vegetation"].objects if j in o.name and "nursery" in o.name
    )
    tree.data.name = j + " • proxy"
    tree.data.use_fake_user = True
    b = Batch()
    b.rod((0, 0, -0.31), (0.1, 0, 4.66), 0.24, "bark", 10, 0.13)
    for k in range(17):
        a = k * 2.4
        r = u(1.5, 3.75)
        x = r * cos(a)
        y = r * sin(a)
        z = u(6.3, 9.2) - r * 0.45
        b.rod(
            (0.07, 0, u(2.9, 4.32)),
            (x * 0.66, y * 0.66, z - 1.2),
            0.112,
            "bark",
            7,
            0.06,
        )
        for l in range(6):
            X = x + u(-1.2, 1.2)
            Y = y + u(-1.2, 1.2)
            Z = z + u(-0.8, 1.4)
            b.rod((x * 0.66, y * 0.66, z - 1.2), (X, Y, Z), 0.057, "bark", 5, 0.017)
            for _ in range(42):
                X1 = X + u(-0.96, 0.96)
                Y1 = Y + u(-0.96, 0.96)
                Z1 = Z + u(-0.78, 0.78)
                aa = u(0, 6.28)
                c = cos(aa)
                q = sin(aa)
                for w1 in (-1, 1, 0):
                    l1 = u(0.18, 0.41)
                    xx = X1 + c * l1 - w1 * 0.26 * q
                    yy = Y1 + q * l1 + w1 * 0.26 * c
                    h = u(-0.27, 0.36)
                    b.poly(
                        [
                            (X1, Y1, Z1),
                            (xx - q * 0.157, yy + c * 0.157, Z1 + h * 0.76),
                            (2 * xx - X1, 2 * yy - Y1, Z1 + h),
                            (xx + q * 0.143, yy - c * 0.143, Z1 + h * 0.61),
                        ],
                        pick(["leaf", "leaf", "leaf2", "leaf3", "leaf4", "leaf5"]),
                    )
    ob = b.build(j + " • branching", "Vegetation")
    tree.data = ob.data
    D.objects.remove(ob, do_unlink=True)
    tree.shape_key_add(name="Still")
    key = tree.shape_key_add(name="Canopy")
    for v in key.data:
        v.co.x += max(0, v.co.z - 3) * 0.033
    for f in range(1, 2200, 95):
        key.value = int(f / 95) % 2
        key.keyframe_insert(data_path="value", frame=f)
# retain proxy only in viewport for performance through modifier switch when needed
view(740)
save("10 Light and foliage")
