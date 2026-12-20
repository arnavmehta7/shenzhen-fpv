"""Create a self-contained, portable copy without changing the source file."""

import bpy
from pathlib import Path
import sys

D = bpy.data
repo = Path(__file__).resolve().parents[1]
src, dst = (
    Path(t).expanduser().resolve() for t in sys.argv[sys.argv.index("--") + 1 :]
)
if not bpy.app.background or D.filepath or dst.exists() or dst.suffix != ".blend":
    raise ValueError("Use factory startup and a new .blend destination")
bpy.ops.wm.open_mainfile(filepath=str(src), load_ui=False, use_scripts=False)
s = bpy.context.scene
D.use_autopack = False
assert s.name == "Futian • Lantern sky"
old = [f for f in D.fonts if f.packed_file]
assert len(old) == 1
font = D.fonts.load(str(repo / "build/Assets/Signs.ttf"))
font.pack()
font.filepath = "//Assets/Signs.ttf"
old[0].user_remap(font)
D.fonts.remove(old[0])
for snd in D.sounds:
    assert snd.packed_file
    snd.filepath = "//Assets/" + Path(snd.filepath).name
for img in D.images:
    if img.type == "IMAGE" and img.filepath:
        assert img.packed_file
        name = Path(img.filepath).name
        (match,) = (repo / "build/Textures").rglob(name)
        img.filepath = "//" + match.relative_to(repo / "build").as_posix()
        for entry in img.packed_files:
            entry.filepath = img.filepath
for strip in s.sequence_editor.strips:
    if strip.type == "SOUND" and hasattr(strip, "directory"):
        strip.directory = "//Assets/"
for block in D.texts:
    if block.name.startswith("Source • "):
        block.clear()
        block.write((repo / "build/Scripts" / block.name.split(" • ")[1]).read_text())
for name, source in [
    ("FUTIAN • read me", "scene/NOTES.txt"),
    ("OFL • Noto Sans SC", "build/Assets/OFL-SC.txt"),
]:
    t = D.texts.get(name) or D.texts.new(name)
    t.clear()
    t.write((repo / source).read_text())
s.render.filepath = "//Renders/Fireworks/Sequence/SZ_"
s.cycles.device = "CPU"
s.cycles.denoiser = "OPENIMAGEDENOISE"
s.frame_set(2054)
for screen in D.screens:
    for area in screen.areas:
        if area.type == "VIEW_3D":
            space = area.spaces.active
            space.clip_end = 48000
            space.clip_start = 0.1
            space.region_3d.view_perspective = "CAMERA"
            space.overlay.show_overlays = False
            space.shading.type = "SOLID"
            space.shading.color_type = "MATERIAL"
bpy.ops.wm.save_as_mainfile(filepath=str(dst), compress=True, relative_remap=False)
