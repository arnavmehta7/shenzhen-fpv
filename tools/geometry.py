"""Show the geometry with neutral Workbench shading. The open file is never saved."""

import bpy
import sys
from pathlib import Path
from mathutils import Vector

if not bpy.app.background or not bpy.data.filepath:
    raise RuntimeError("Load the scene in a new background Blender process")
out = Path(sys.argv[sys.argv.index("--") + 1]).resolve()
out.mkdir(parents=True, exist_ok=False)
scene = bpy.context.scene
r = scene.render
r.engine = "BLENDER_WORKBENCH"
r.resolution_percentage = 50
r.image_settings.file_format = "PNG"
r.use_motion_blur = False
r.use_compositing = False
r.use_sequencer = False
scene.view_settings.view_transform = "Standard"
scene.view_settings.look = "None"
scene.view_settings.exposure = 0
shading = scene.display.shading
shading.light = "STUDIO"
shading.color_type = "SINGLE"
shading.single_color = (0.65, 0.68, 0.72)
shading.show_cavity = True
shading.cavity_type = "BOTH"
shading.show_specular_highlight = False
shading.show_object_outline = False
for frame in [557, 1361, 2054]:
    scene.frame_set(frame)
    r.filepath = str(out / f"geometry_{frame:04}.png")
    bpy.ops.render.render(write_still=True)
    assert Path(r.filepath).is_file()
scene.frame_set(557)
cam = scene.camera
original = cam.matrix_world.copy()
# Freeze the camera for a second view of the SAME frame, then move it across the street.
new = cam.copy()
new.animation_data_clear()
new.parent = None
scene.collection.objects.link(new)
new.matrix_world = original
new.location += Vector((8, 0, 9))
target = original @ Vector((0, 0, -55))
new.rotation_quaternion = (target - new.location).to_track_quat("-Z", "Y")
scene.camera = new
r.filepath = str(out / "geometry_offset.png")
bpy.ops.render.render(write_still=True)
