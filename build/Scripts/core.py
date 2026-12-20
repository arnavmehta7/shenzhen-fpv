import bpy, math, random, os, json, numpy as np
from collections import defaultdict
from mathutils import Vector, Quaternion, Matrix
from math import pi, sin, cos, sqrt, hypot, radians, atan2, ceil

s = bpy.context.scene
D = bpy.data
C = D.collections
rng = random.Random(710)
u = rng.uniform
pick = rng.choice


def obj(n, data, c):
    o = D.objects.new(n, data)
    C[c].objects.link(o)
    return o


def save(n):
    bpy.context.view_layer.update()
    print("Built", n, flush=True)


def view(f):
    s.frame_set(f)
    for a in bpy.context.screen.areas if bpy.context.screen else []:
        if a.type == "VIEW_3D":
            v = a.spaces.active
            v.overlay.show_overlays = False
            v.clip_end = 48000
            v.clip_start = 0.15
            v.region_3d.view_perspective = "CAMERA"
            v.region_3d.view_camera_zoom = 4
            v.shading.color_type = "MATERIAL"
            v.shading.show_cavity = True
            v.shading.cavity_type = "WORLD"


def lin(h):
    return [
        ((int(h[i : i + 2], 16) / 255 + 0.055) / 1.055) ** 2.4 for i in (0, 2, 4)
    ] + [1.0]


def mat(name, h, metal=0, rough=0.55, emit=0, bump=0):
    if name in D.materials:
        return name
    m = D.materials.new(name)
    m.diffuse_color = lin(h)
    m.use_nodes = True
    t = m.node_tree
    p = t.nodes.get("Principled BSDF")
    p.inputs["Base Color"].default_value = lin(h)
    p.inputs["Metallic"].default_value = metal
    p.inputs["Roughness"].default_value = rough
    if emit:
        p.inputs["Emission Color"].default_value = lin(h)
        p.inputs["Emission Strength"].default_value = emit
    if bump:
        co = t.nodes.new("ShaderNodeTexCoord")
        no = t.nodes.new("ShaderNodeTexNoise")
        no.inputs["Scale"].default_value = bump
        no.inputs["Detail"].default_value = 4
        t.links.new(co.outputs["Object"], no.inputs[0])
        b = t.nodes.new("ShaderNodeBump")
        b.inputs["Strength"].default_value = 0.25
        b.inputs["Distance"].default_value = 0.024
        t.links.new(no.outputs[0], b.inputs["Height"])
        t.links.new(b.outputs[0], p.inputs["Normal"])
        mix = t.nodes.new("ShaderNodeMixRGB")
        mix.inputs[1].default_value = [v * 0.48 for v in lin(h)]
        mix.inputs[2].default_value = [v * 1.52 for v in lin(h)]
        t.links.new(no.outputs[0], mix.inputs[0])
        t.links.new(mix.outputs[0], p.inputs[0])
        co.location = (-930, 80)
        no.location = (-710, 80)
        b.location = (-380, -200)
        mix.location = (-390, 120)
    return name


class Batch:
    def __init__(self):
        self.v = []
        self.f = []
        self.m = []
        self.ids = {}

    def add(self, pts, faces, m):
        j = len(self.v)
        self.v.extend(pts)
        self.f.extend(tuple(i + j for i in face) for face in faces)
        self.m.extend([self.ids.setdefault(m, len(self.ids))] * len(faces))

    def poly(self, pts, m):
        self.add(pts, [range(len(pts))], m)

    def slab(self, pts, z, h, m, cap=None):
        n = len(pts)
        if n < 3:
            return
        if sum(x * b - y * a for (x, y), (a, b) in zip(pts, pts[1:] + pts[:1])) < 0:
            pts = pts[::-1]
        self.add(
            [(x, y, a) for a in (z, z + h) for x, y in pts],
            [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]
            + [range(n, 2 * n)],
            m,
        )
        if cap:
            self.m[-1] = self.ids.setdefault(cap, len(self.ids))

    def box(self, x, y, z, w, d, h, m, a=0):
        c = cos(a)
        q = sin(a)
        self.add(
            [
                (x + i * c - j * q, y + i * q + j * c, k)
                for k in (z, z + h)
                for i, j in [
                    (-w / 2, -d / 2),
                    (w / 2, -d / 2),
                    (w / 2, d / 2),
                    (-w / 2, d / 2),
                ]
            ],
            [
                (0, 3, 2, 1),
                (4, 5, 6, 7),
                (0, 1, 5, 4),
                (1, 2, 6, 5),
                (2, 3, 7, 6),
                (3, 0, 4, 7),
            ],
            m,
        )

    def rod(self, p, q, r, m, n=6, r2=None):
        p = Vector(p)
        q = Vector(q)
        v = (q - p).normalized()
        b = v.orthogonal().normalized()
        c = v.cross(b)
        self.add(
            [
                a + (b * cos(i * 2 * pi / n) + c * sin(i * 2 * pi / n)) * rad
                for a, rad in [(p, r), (q, r if r2 == None else r2)]
                for i in range(n)
            ],
            [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]
            + [range(n, 2 * n), range(n - 1, -1, -1)],
            m,
        )

    def strip(self, x, y, X, Y, z, w, m, h=0):
        dx = X - x
        dy = Y - y
        l = hypot(dx, dy)
        if l < 0.001:
            return
        if h:
            self.box((x + X) / 2, (y + Y) / 2, z, l, w, h, m, atan2(dy, dx))
        else:
            a = dy * w * 0.5 / l
            b = -dx * w * 0.5 / l
            self.poly(
                [
                    (x + a, y + b, z),
                    (X + a, Y + b, z),
                    (X - a, Y - b, z),
                    (x - a, y - b, z),
                ],
                m,
            )

    def build(self, name, col, smooth=False):
        if not self.f:
            return
        me = D.meshes.new(name)
        me.from_pydata(self.v, [], self.f)
        for ma in self.ids:
            me.materials.append(D.materials[ma])
        me.polygons.foreach_set("material_index", np.array(self.m, dtype=np.int32))
        if smooth:
            me.polygons.foreach_set("use_smooth", np.ones(len(self.m), dtype=bool))
        me.update()
        return obj(name, me, col)


def data():
    return json.load(open(R + "GIS/Futian.json"))


def terrain(x, y):
    return float(
        H[
            min(len(H) - 1, max(0, round((y + 21000) / 65))),
            min(len(H) - 1, max(0, round((x + 21000) / 65))),
        ]
    )


H = np.load(R + "GIS/hills.npy")
