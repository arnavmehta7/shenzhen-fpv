import bpy
from pathlib import Path

D = bpy.data
R = Path(D.filepath).parent / "Textures" / "Glass"
s = bpy.context.scene
r = s.render.image_settings
r.file_format = "OPEN_EXR"
r.color_depth = "16"
r.color_mode = "RGB"
r.exr_codec = "ZIP"
for key in ["Yitian", "Terrace", "Upper"]:
    im = D.images.load(str(R / (key + ".exr")))
    im.save_render(str(R / (key + "_16.exr")), scene=s)
for o in [
    *D.collections["Building Details"].objects,
    *D.collections["Hero Buildings"].objects,
]:
    if o.type == "MESH" and (
        "SZSE" in o.name
        or "Stock Exchange" in o.name
        or "Clerestories" in o.name
        or o.name[-9:] in ["529086137", "269895565", "269895573", "304053233"]
    ):
        print(
            o.name,
            list(o.location),
            [m.name for m in o.data.materials],
            len(o.data.polygons),
        )
