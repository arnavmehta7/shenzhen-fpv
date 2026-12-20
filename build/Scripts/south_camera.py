from pathlib import Path
import os, bpy, sys

R = os.path.dirname(bpy.data.filepath) + "/"
exec(compile(open(R + "Scripts/core.py").read(), "core.py", "exec"), globals())
assert D.filepath.endswith("Shenzhen_Night_Fast_QHD.blend")
target = "Shenzhen_Night_South_QHD.blend"
cam = s.camera
rig = cam.parent


def curves(o):
    return list(
        o.animation_data.action.layers[0]
        .strips[0]
        .channelbag(o.animation_data.action_slot)
        .fcurves
    )


data = json.load(open(R + "GIS/south_approach.json"))
s.frame_set(1021)
prev = cam.rotation_quaternion.copy()
for f, x, y, z, yaw, tilt, roll, lens in data:
    f = int(f)
    if f % 3 != 1 or f in (1021, 1801):
        continue
    t = (f + 180) / 60
    edge = min(1, max(0, (1700 - 180 - f) / 60))
    z += 0.021 * sin(t * 5) * edge
    roll += 0.13 * sin(t * 6) * edge
    q = (
        Quaternion((0, 0, 1), radians(-yaw))
        @ Quaternion((1, 0, 0), radians(90 + tilt))
        @ Quaternion((0, 0, 1), radians(-roll))
    )
    if q.dot(prev) < 0:
        q.negate()
    rig.location = (x, y, z)
    cam.rotation_quaternion = q
    cam.data.lens = lens
    for ob, prop in [
        (rig, "location"),
        (cam, "rotation_quaternion"),
        (cam.data, "lens"),
    ]:
        ob.keyframe_insert(data_path=prop, frame=f)
    prev = q
for ob in (rig, cam, cam.data):
    for fc in curves(ob):
        for k in fc.keyframe_points:
            if 1021 <= k.co.x <= 1801:
                k.interpolation = "LINEAR"
        fc.update()
s.frame_set(1801)
assert (
    abs(prev.dot(cam.rotation_quaternion)) > 0.998
    and prev.dot(cam.rotation_quaternion) > 0
)
s.name = "FUTIAN / South approach • Night QHD"
s["Climb"] = (
    "South elevation of the Shenzhen Stock Exchange, across the cantilever, close vertical pass, crest and skyline sweep"
)
s.render.filepath = "//Renders/QHD/South/SZ_"
s.render.use_overwrite = False
s.timeline_markers.new("05A / South terrace", frame=1250)
s.timeline_markers.new("05B / Crest", frame=1537)
for m in s.timeline_markers:
    if m.name.startswith("06 /"):
        m.frame = 1615
if os.path.isfile(R + "Scripts/south_detail.py"):
    exec(
        compile(open(R + "Scripts/south_detail.py").read(), "south_detail.py", "exec"),
        globals(),
    )
s.frame_set(1381)
bpy.ops.wm.save_as_mainfile(filepath=R + target, compress=True)
