"""Build animated geometry to the cue sheet delivered by Claude via agy.
No external files, callback functions or drivers. Diameter is in metres and time is in seconds."""

import bpy, random, math
from mathutils import Vector
from math import pi, sin, cos, exp, sqrt


def key(o, path, v, f):
    setattr(o, path, v)
    o.keyframe_insert(data_path=path, frame=f)


def visibility(ob, first, last):
    for f, flag in [
        (1, True),
        (first - 1, True),
        (first, False),
        (last, False),
        (last + 1, True),
    ]:
        for prop in ("hide_render", "hide_viewport"):
            key(ob, prop, flag, f)


def material(name, col, power, curve):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    t = m.node_tree
    t.nodes.clear()
    out = t.nodes.new("ShaderNodeOutputMaterial")
    e = t.nodes.new("ShaderNodeEmission")
    e.location = (-245, 0)
    e.inputs[0].default_value = (*col, 1.0)
    t.links.new(e.outputs[0], out.inputs[0])
    for frame, v in curve:
        key(e.inputs[1], "default_value", v * power, frame)
    if hasattr(m, "cycles"):
        m.cycles.emission_sampling = "NONE"
    return m


def animate(collection, label, center, verts, faces, materials, ids):
    # Each time sample contains the trajectory of all tubes in a single shape key.
    mesh = bpy.data.meshes.new(label)
    mesh.from_pydata(verts[0][1], [], faces)
    for m in materials:
        mesh.materials.append(m)
    mesh.polygons.foreach_set("material_index", ids)
    mesh.update()
    ob = bpy.data.objects.new(label, mesh)
    collection.objects.link(ob)
    ob.location = center
    ob.visible_shadow = False
    ob.visible_diffuse = False
    ob.shape_key_add(name="Basis")
    for j, (f, points) in enumerate(verts[1:], 1):
        k = ob.shape_key_add(name="t + %03d" % (f - verts[0][0]), from_mix=False)
        k.data.foreach_set("co", [u for p in points for u in p])
        key(k, "value", 0, verts[j - 1][0])
        key(k, "value", 1, f)
        if j + 1 < len(verts):
            key(k, "value", 0, verts[j + 1][0])
    ad = mesh.shape_keys.animation_data
    for channel in ad.action.layers[0].strips[0].channelbag(ad.action_slot).fcurves:
        for p in channel.keyframe_points:
            p.interpolation = "LINEAR"
    visibility(ob, verts[0][0], verts[-1][0])
    return ob


def add_fireworks(scene):
    C = bpy.data.collections.new("Fireworks")
    scene.collection.children.link(C)
    rand = random.Random(19194)
    uni = rand.uniform
    # Timing from the AGY Claude cue sheet. Locations account for the camera's moving perspective.
    seq = [
        ("Champagne peony", 1840, (938, -384, 641), 142, 2.6, (1, 0.753, 0.398), 91),
        (
            "Copper chrysanthemum",
            1910,
            (-84, -594, 697),
            174,
            3,
            (1, 0.334, 0.121),
            105,
        ),
        ("Golden willow", 2010, (208, -135, 545), 192, 2.45, (1, 0.59, 0.128), 128),
    ]
    for index, (name, f, origin, rad, life, col, nstars) in enumerate(seq):
        scene.timeline_markers.new(name, frame=f)
        white = (1, 0.898, 0.663)
        end = round(60 * life)
        # Rise from behind a roofline. The fuse becomes a point, then fades into the core flash.
        shell = material(
            name + " • ascending star",
            col,
            13,
            [(f - 45, 0), (f - 36, 1), (f - 1, 1.25), (f + 2, 0)],
        )
        vv = []
        sides = 5
        for t in range(-45, 4, 3):
            points = []
            for i in range(10):
                dz = -(1 - i / 9) * 36
                w = 0.18 + 0.54 * (i / 9) ** 4
                for j in range(sides):
                    a = 2 * pi * j / sides
                    points.append(
                        (
                            t * 0.29 + dz * 0.026 + w * cos(a),
                            w * sin(a),
                            7.2 * t - 0.024 * t * t + dz,
                        )
                    )
            vv.append((f + t, points))
        faces = [
            (
                i * sides + j,
                i * sides + (j + 1) % sides,
                (i + 1) * sides + (j + 1) % sides,
                (i + 1) * sides + j,
            )
            for i in range(9)
            for j in range(sides)
        ]
        animate(C, name + " • lift", origin, vv, faces, [shell], [0] * len(faces))
        # Two open, translucent-looking layers of moving sparks. Shell rays differ in speed, burn duration and curl.
        for layer, count in enumerate([nstars, nstars // 2]):
            r0 = rad * (1 if layer == 0 else 0.57)
            finish = int(end * (1 if layer == 0 else 0.71))
            curve = [
                (f, 0),
                (f + 2, 2.85),
                (f + 6, 1.53),
                (f + 18, 1.0),
                (f + int(finish * 0.57), 0.91 if index < 2 else 1.1),
                (f + int(finish * 0.81), 0.45 if index < 2 else 0.8),
                (f + finish, 0),
            ]
            palette = [
                material(name + " • %d / %d" % (layer, k), tone, power, curve)
                for k, (tone, power) in enumerate(
                    [
                        (col, 1.65),
                        (col, 4.1),
                        (col, 8.5),
                        (col, 14.5),
                        (white, 22.0),
                        (white, 8.5),
                    ]
                )
            ]
            rays = []
            for j in range(count):
                a = uni(0, 2 * pi)
                c = uni(-1, 1)
                s = sqrt(1 - c * c)
                unit = Vector((s * cos(a), s * sin(a), c))
                speed = uni(0.78, 1.1) if index < 2 else uni(0.62, 0.98)
                if index == 2 and unit.z > 0:
                    unit.z *= 0.7
                    unit.normalize()
                # Random orthogonal basis for the trail cross section.
                axis = unit.orthogonal().normalized()
                right = axis.cross(unit).normalized()
                span = (
                    uni(0.17, 0.46)
                    if index == 0
                    else uni(0.48, 0.78)
                    if index == 1
                    else uni(0.72, 1.11)
                )
                rays.append(
                    (
                        unit * r0 * speed,
                        axis,
                        right,
                        span,
                        uni(0.71, 1.02) if index < 2 else uni(0.92, 1.2),
                        uni(0.61, 1.14),
                        uni(0, pi * 2),
                        uni(1.34, 2.18),
                    )
                )
            steps = 13
            ring = 4
            faces = []
            ids = []
            for j in range(count):
                stripe = rand.randrange(6)
                for k in range(steps - 1):
                    m = (
                        0
                        if k < 3
                        else 1
                        if k < 7
                        else 2
                        if k < 10
                        else 3
                        if k == 10
                        else 4
                    )
                    if stripe % 3 and k == 11:
                        m = 3
                    if rand.random() < 0.19 and 2 < k < 10:
                        m = 0
                    if stripe == 4 and 6 <= k <= 10:
                        m = 5
                    v = (j * steps + k) * ring
                    for l in range(ring):
                        h = v + l
                        g = v + (l + 1) % ring
                        faces.append((h, g, g + ring, h + ring))
                        ids.append(m)
            keys = sorted(
                set([0, 2, 5, 9, 14, 20, 26, finish] + list(range(32, finish, 7)))
            )
            vv = []
            for tick in keys:
                t = tick / 60
                points = []
                for direction, U, V, span, lifetime, width, phi, kd in rays:
                    burn = max(0, min(1, (lifetime - tick / finish) * 5.15))
                    for k in range(steps):
                        pct = k / (steps - 2)
                        tau = max(0.0001, t - min(t * 0.97, span) * (1 - min(pct, 1)))
                        if k == steps - 1:
                            tau += 0.011
                        dist = 1 - exp(-kd * tau)
                        drop = (27 if index == 2 else 8.2) * (tau - dist / kd) + (
                            5.5 * tau * tau * dist if index == 2 else 0
                        )
                        P = direction * dist + Vector((tau * tau * 3.25, 0, -drop))
                        P += U * (sin(phi + tau * 5) * 0.67 * dist) + V * (
                            sin(phi + tau * 7.2) * 0.55 * dist
                        )
                        size = (
                            width
                            * burn
                            * (
                                0.04 + 0.42 * pct
                                if k < steps - 2
                                else 1.005
                                if k == steps - 2
                                else 0.045
                            )
                        )
                        size *= 0.81 + 0.18 * sin(phi + tick * 0.46 + k * 0.66)
                        if index == 2:
                            size *= 0.88 + 0.12 * sin(phi * 3 + tick * 1.3 + k * 1.7)
                        if tick == 0:
                            size = 0.0001
                        points.extend(
                            [P + U * size, P + V * size, P - U * size, P - V * size]
                        )
                vv.append((f + tick, points))
            animate(
                C,
                name + (" • outer sparks" if layer == 0 else " • inner sparks"),
                origin,
                vv,
                faces,
                palette,
                ids,
            )
        # Physical spherical flash with a short decay. A transient light glances off nearby crowns.
        flare = material(
            name + " • flash",
            white,
            54,
            [(f - 1, 0), (f + 1, 1), (f + 4, 0.37), (f + 10, 0.023), (f + 17, 0)],
        )
        import bmesh

        b = bmesh.new()
        bmesh.ops.create_icosphere(b, subdivisions=2, radius=1.0)
        me = bpy.data.meshes.new(name + " core")
        b.to_mesh(me)
        b.free()
        me.materials.append(flare)
        flash = bpy.data.objects.new(me.name, me)
        C.objects.link(flash)
        flash.location = origin
        flash.visible_shadow = False
        for ff, w in [
            (f - 1, 0.01),
            (f + 1, 7.95),
            (f + 4, 5.5),
            (f + 10, 1.1),
            (f + 17, 0.01),
        ]:
            key(flash, "scale", (w,) * 3, ff)
        visibility(flash, f - 1, f + 17)
        lt = bpy.data.lights.new(name + " • reflected flash", "POINT")
        lt.color = col
        lt.shadow_soft_size = 32
        source = bpy.data.objects.new(lt.name, lt)
        C.objects.link(source)
        source.location = origin
        for ff, e in [(f - 1, 0), (f + 1, 8700000), (f + 5, 2950000), (f + 28, 0)]:
            key(lt, "energy", e, ff)
        visibility(source, f - 1, f + 28)
