"""Native 1440p continuation of the faster night master. Run on a copy via Blender MCP."""

from pathlib import Path
import bpy, sys, os, json

D = bpy.data
root = Path(D.filepath).parent
s = bpy.context.scene
r = s.render
e = s.eevee
out = root / "Renders" / "QHD"
seq = out / "Night_Fast"
stills = out / "Stills"
logs = root / "Previews" / "QHD"
for d in [seq, stills, logs]:
    d.mkdir(parents=True, exist_ok=True)
arg = sys.argv[sys.argv.index("--") + 1 :]
master = root / "Shenzhen_Night_Fast_QHD.blend"
mode = arg[0]
song = s.sequence_editor.strips[0]
assert (
    song.sound.packed_file
    and song.frame_final_duration == 2100
    and song.frame_start == 1
)
assert all(i.packed_file for i in D.images if i.filepath and i.type == "IMAGE")
assert (
    s.frame_start == 1
    and s.frame_end == 2100
    and r.fps == 60
    and r.fps_base == 1
    and s.frame_step == 1
)
assert r.engine == "BLENDER_EEVEE" and not r.use_sequencer
print(
    "Loaded",
    s.name,
    "from",
    D.filepath,
    r.engine,
    r.resolution_x,
    r.resolution_y,
    e.taa_render_samples,
    r.use_motion_blur,
    r.motion_blur_shutter,
    e.use_raytracing,
    e.use_shadows,
    song.name,
    song.volume,
    flush=True,
)
if mode == "setup":
    assert Path(D.filepath).name == "Shenzhen_Night_Fast.blend"
    assert not master.exists()
    r.resolution_x, r.resolution_y, r.resolution_percentage = 2560, 1440, 100
    r.pixel_aspect_x = r.pixel_aspect_y = 1
    r.use_border = False
    r.use_motion_blur = True
    r.motion_blur_shutter = 0.32
    e.motion_blur_steps = 1
    e.motion_blur_max = 32
    e.use_shadows = False
    e.use_raytracing = False
    e.taa_render_samples = 4
    r.use_persistent_data = True
    r.image_settings.file_format = "PNG"
    r.image_settings.color_mode = "RGB"
    r.image_settings.color_depth = "8"
    r.image_settings.compression = 12
    r.filepath = "//Renders/QHD/Night_Fast/SZ_"
    r.use_placeholder = False
    r.use_overwrite = False
    s["Output"] = (
        "QHD / 2560 × 1440 60p • Night edition / original score packed • Scripts/qhd_night.py"
    )
    s.frame_set(1)
    bpy.ops.wm.save_as_mainfile(filepath=str(master), compress=True)
assert Path(D.filepath) == master
assert (r.resolution_x, r.resolution_y, r.resolution_percentage) == (2560, 1440, 100)
