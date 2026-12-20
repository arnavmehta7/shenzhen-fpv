"""Run the complete scene build in a fresh Blender 5.3.1 background process."""

from pathlib import Path
import shutil
import sys

import bpy

repo = Path(__file__).resolve().parents[1]
src = repo / "build"
args = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []
if not bpy.app.background or bpy.data.filepath or len(args) != 1:
    raise RuntimeError(
        "Use blender -b --factory-startup --python-exit-code 1 -P tools/rebuild.py -- NEW_DIRECTORY"
    )
target = Path(args[0]).expanduser().resolve()
if target.exists() or src in target.parents:
    raise FileExistsError("Choose a new directory outside build/")
shutil.copytree(src, target)
for sub in ["Backups", "Previews/FHD", "Previews/QHD", "Renders", "References"]:
    (target / sub).mkdir(parents=True, exist_ok=True)


def stage(group):
    print("Building", group, flush=True)
    scope = {"__name__": "__main__", "R": str(target) + "/"}
    for name in group.split():
        path = target / "Scripts" / (name + ".py")
        scope["__file__"] = str(path)
        exec(compile(path.read_text(), str(path), "exec"), scope)


for step in [
    "init",
    "core surfaces wrap",
    "core ground",
    "core light",
    "core route mass",
    "core facades heroes",
    "core rig",
    "core route facades corridor",
    "core facades roads",
    "core lane trees",
    "core lane traffic",
    "core lane move people",
    "core lane refine",
    "core route move lane cloud polish",
    "core lane finish",
    "core lane clear",
    "delivery",
]:
    stage(step)

# Each night pass originally opened the previous checkpoint in a new Blender process.
for step in [
    "night",
    "night_detail",
    "festival",
    "fast_cut",
    "score_attach",
    "qhd_night",
    "south_camera",
    "studio",
    "night_photography",
    "civic_festival",
]:
    bpy.ops.wm.open_mainfile(
        filepath=bpy.data.filepath, load_ui=False, use_scripts=False
    )
    bpy.context.preferences.filepaths.save_version = 0
    sys.argv[:] = ["blender", "--", "setup"]
    stage(step)
print("Rebuilt", bpy.data.filepath, flush=True)
