cam = s.camera
cam.animation_data_clear()
cam.data.animation_data_clear()
rig = D.objects.get("01 • Flight carriage") or obj(
    "01 • Flight carriage", None, "Camera System"
)
rig.animation_data_clear()
cam.parent = rig
cam.location = (0, 0, 0)
cam.rotation_mode = "QUATERNION"
prev = None
frames = json.load(open(R + "GIS/flight.json"))
for f, (x, y, z, heading, elev, roll, lens) in enumerate(frames, 1):
    t = f / 60
    if 600 < f < 1700:
        e = min(1, (f - 600) / 60, (1700 - f) / 60)
        roll += 0.13 * sin(t * 6) * e
        z += 0.021 * sin(t * 5) * e
    q = (
        Quaternion((0, 0, 1), radians(-heading))
        @ Quaternion((1, 0, 0), radians(90 + elev))
        @ Quaternion((0, 0, 1), radians(-roll))
    )
    if prev and prev.dot(q) < 0:
        q.negate()
    prev = q
    if f % 3 == 1 or f == 2100:
        rig.location = (x, y, z)
        rig.keyframe_insert(data_path="location", frame=f)
        cam.rotation_quaternion = q
        cam.keyframe_insert(data_path="rotation_quaternion", frame=f)
    if f % 12 == 1 or f == 2100:
        cam.data.lens = lens
        cam.data.keyframe_insert(data_path="lens", frame=f)
for o in (cam, rig, cam.data):
    for fc in (
        o.animation_data.action.layers[0]
        .strips[0]
        .channelbag(o.animation_data.action_slot)
        .fcurves
    ):
        for k in fc.keyframe_points:
            k.interpolation = "LINEAR"
s.timeline_markers.clear()
for n, f in zip(
    [
        "01 / Overhead",
        "02 / Dive",
        "03 / Yitian Road",
        "04 / Shennan • west",
        "05 / SZSE",
        "06 / Futian",
    ],
    [1, 301, 601, 961, 1321, 1801],
):
    s.timeline_markers.new(n, frame=f)
view(1550)
if "04 Camera.blend" not in os.listdir(R + "Backups"):
    save("04 Camera")
