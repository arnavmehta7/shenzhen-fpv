"""Render three modest CPU checks from the loaded file. No saved project changes."""

from pathlib import Path
import bpy
import sys

if not bpy.app.background or not bpy.data.filepath:
    raise RuntimeError("Use a background Blender process with the scene loaded")
out = Path(sys.argv[sys.argv.index("--") + 1]).resolve()
out.mkdir(parents=True, exist_ok=False)
s = bpy.context.scene
r = s.render
s.cycles.device = "CPU"
s.cycles.denoiser = "OPENIMAGEDENOISE"
s.cycles.use_denoising = True
s.cycles.samples = 4
s.cycles.adaptive_min_samples = 2
r.engine = "CYCLES"
r.resolution_percentage = 25
r.use_persistent_data = True
r.image_settings.file_format = "PNG"
r.use_overwrite = False
r.threads_mode = "FIXED"
r.threads = 6
for frame in (557, 1361, 2054):
    s.frame_set(frame)
    r.filepath = str(out / f"proof_{frame:04d}.png")
    bpy.ops.render.render(write_still=True)
    assert Path(r.filepath).is_file()
