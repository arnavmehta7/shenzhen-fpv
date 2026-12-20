"""Check a loaded scene against the production camera trace. Run in background Blender."""

import bpy
import hashlib
import json
import math
import sys
from pathlib import Path

repo = Path(__file__).resolve().parents[1]
trace = json.loads((repo / "evidence/fireworks_clearance.json").read_text())
D = bpy.data
s = bpy.context.scene
r = s.render
assert bpy.app.background and D.filepath and not D.libraries
assert (s.frame_start, s.frame_end, s.frame_step, r.fps, r.fps_base) == (
    1,
    2100,
    1,
    60,
    1.0,
)
assert (r.resolution_x, r.resolution_y, r.resolution_percentage) == (2560, 1440, 100)
assert (
    len(trace) == 2100
    and r.engine == "CYCLES"
    and s.camera.parent
    and s.unit_settings.scale_length == 1
)
assets = {}
for block in [*D.images, *D.sounds, *D.fonts]:
    if (
        block.filepath
        and not block.filepath.startswith("<")
        and block.filepath != "<builtin>"
    ):
        assert block.packed_file, block.name
        assets[Path(block.filepath).name] = hashlib.sha256(
            block.packed_file.data
        ).hexdigest()
assert len(assets) == 16
assert s.sequence_editor.strips[0].frame_final_duration == 2100
samples = {}
errors = []
orient = hashlib.sha256()
for idx, (_, frame, _, xyz) in enumerate(trace, 1):
    assert idx == frame
    s.frame_set(frame)
    camera = s.camera.evaluated_get(bpy.context.evaluated_depsgraph_get())
    m = camera.matrix_world
    errors.append(math.dist(m.translation, xyz))
    angles = [round(v, 6) for v in m.to_quaternion()] + [round(camera.data.lens, 5)]
    orient.update(json.dumps(angles).encode())
    if frame in (1, 347, 557, 908, 1361, 1383, 1941, 2054, 2100):
        samples[frame] = {
            "xyz_m": [round(x, 4) for x in m.translation],
            "lens_mm": angles[-1],
        }
    if idx % 300 == 0:
        print("Frame", frame, "max delta", max(errors), flush=True)
assert max(errors) < 0.01, max(errors)
report = {
    "blender": bpy.app.version_string,
    "scene": s.name,
    "objects": len(s.objects),
    "mesh_datablocks": sum(m.users > 0 for m in D.meshes),
    "stored_polygons": sum(len(m.polygons) for m in D.meshes if m.users),
    "collections": {c.name: len(c.objects) for c in s.collection.children},
    "render_engine": r.engine,
    "camera_parent": s.camera.parent.name,
    "world_position_checks": len(errors),
    "max_position_error_m": max(errors),
    "orientation_and_lens_sha256": orient.hexdigest(),
    "samples": samples,
    "packed_sha256": assets,
}
print(json.dumps(report, indent=2))
if "--" in sys.argv:
    path = Path(sys.argv[sys.argv.index("--") + 1])
    with path.open("x") as out:
        print(json.dumps(report, indent=2, ensure_ascii=False), file=out)
