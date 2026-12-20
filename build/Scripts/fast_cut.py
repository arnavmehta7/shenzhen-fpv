"""First 3 seconds cover 6 seconds of the original move. Native end extension."""

import bpy, os, math, json
from mathutils import Quaternion, Vector

D = bpy.data
s = bpy.context.scene
R = os.path.dirname(D.filepath) + "/"
assert D.filepath.endswith("Shenzhen_Night_FHD.blend")


def source(frame):
    t = min(max((frame - 1) / 180, 0), 1)
    return frame + 180 * (1 - (1 - t) ** 6)


cam = s.camera
rig = cam.parent


def axes(q):
    return list(
        q.animation_data.action.layers[0]
        .strips[0]
        .channelbag(q.animation_data.action_slot)
        .fcurves
    )


camera_curves = axes(rig) + axes(cam) + axes(cam.data)
intro = {fc: [fc.evaluate(source(f)) for f in range(1, 181)] for fc in camera_curves}
for action in list(D.actions):
    for layer in action.layers:
        for strip in layer.strips:
            for slot in strip.channelbags:
                for fc in slot.fcurves:
                    for point in fc.keyframe_points:
                        point.co_ui.x -= 180
                    fc.update()
for fc, values in intro.items():
    for point in list(fc.keyframe_points)[::-1]:
        if point.co.x < 181:
            fc.keyframe_points.remove(point, fast=True)
    for f, v in enumerate(values, 1):
        k = fc.keyframe_points.insert(f, v, options={"FAST"})
        k.interpolation = "LINEAR"
    fc.update()
s.frame_set(1920)
P = rig.location.copy()
Q = cam.rotation_quaternion.copy()
lens = cam.data.lens
for f in range(1923, 2101, 3):
    t = (f - 1920) / 180
    a = 1 - (1 - t) ** 1.65
    rig.location = P + Vector((22, 47.0, 3.5)) * a
    cam.rotation_quaternion = Quaternion((0, 0, 1), math.radians(-0.95 * a)) @ Q
    cam.data.lens = lens + 0.68 * a
    for o, key in [(rig, "location"), (cam, "rotation_quaternion"), (cam.data, "lens")]:
        o.keyframe_insert(data_path=key, frame=f)
for fc in camera_curves:
    for k in fc.keyframe_points:
        if k.co.x >= 1920:
            k.interpolation = "LINEAR"
    fc.update()
# Continue the animated night lighting across the extra skyline time
for m in D.materials:
    if not m.node_tree:
        continue
    for node in m.node_tree.nodes:
        if node.label != "Time / phase":
            continue
        s.frame_set(1920)
        v = node.inputs[1].default_value
        for frame, delta in [(1955, 0.55), (2028, 3.29), (2088, 6.0), (2100, 6.15)]:
            node.inputs[1].default_value = v - delta
            node.inputs[1].keyframe_insert(data_path="default_value", frame=frame)
for marker in s.timeline_markers:
    if marker.frame > 1:
        marker.frame -= 180
s.timeline_markers.new("Crown • coda", frame=1921)
s.frame_start = 1
s.frame_end = 2100
s.frame_step = 1
s.render.filepath = "//Renders/FHD/Night_Fast/SZ_"
s.name = "FUTIAN  /  Night flight • fast opening"
poses = {}
for f in [1, 30, 61, 121, 180, 181, 421, 557, 1752, 1920, 1971, 2100]:
    s.frame_set(f)
    poses[f] = [list(cam.matrix_world.translation), cam.data.lens]
print(poses, flush=True)
assert (
    abs(poses[1][0][2] - 6000) < 1
    and 4 < poses[421][0][2] < 8
    and abs(poses[1920][0][0] + 177.71) < 1
)
json.dump(poses, open(R + "Previews/FHD/fast_poses.json", "w"))
s.frame_set(1)
bpy.ops.wm.save_as_mainfile(filepath=R + "Shenzhen_Night_Fast.blend", compress=True)
