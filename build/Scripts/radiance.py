"""Bake HDR reflection maps from six physical views of the actual model at each site."""

import bpy, os, numpy as np, time
from pathlib import Path
from mathutils import Matrix, Vector

D = bpy.data
root = Path(D.filepath).parent
s = bpy.context.scene
r = s.render
dest = root / "Textures" / "Glass"
dest.mkdir(parents=True, exist_ok=True)
s.frame_set(1171)
cam = D.objects.new("Capture camera", D.cameras.new("Reflection capture"))
s.collection.objects.link(cam)
s.camera = cam
cam.data.lens = 18
cam.data.sensor_width = 36
cam.data.sensor_fit = "HORIZONTAL"
cam.data.clip_start = 0.45
cam.data.clip_end = 28000
s.eevee.taa_render_samples = 5
r.resolution_x = r.resolution_y = 1024
r.resolution_percentage = 100
r.use_motion_blur = False
r.use_compositing = False
r.use_overwrite = True
r.image_settings.file_format = "OPEN_EXR"
r.image_settings.color_mode = "RGB"
r.image_settings.color_depth = "16"
r.image_settings.exr_codec = "ZIP"
r.film_transparent = False
w, h = 3072, 1536
a = ((0.5 - (np.arange(w) + 0.5) / w) * np.pi * 2).astype("f")
b = (((np.arange(h) + 0.5) / h - 0.5) * np.pi).astype("f")
b = b[:, None]
rays = np.stack(
    [np.cos(a) * np.cos(b), np.sin(a) * np.cos(b), np.broadcast_to(np.sin(b), (h, w))],
    axis=-1,
)
which = np.abs(rays).argmax(axis=-1)
for name, pos in [
    ("Terrace", (-636, 421, 77)),
    ("Yitian", (-434, 533, 23)),
    ("Upper", (-637, 436, 154)),
]:
    env = np.empty((h, w, 4), dtype="f")
    env[:, :, 3] = 1.0
    for j in range(6):
        axis = j // 2
        sign = 1 if j % 2 else -1
        v = Vector((0.0, 0.0, 0.0))
        v[axis] = sign
        rot = v.to_track_quat("-Z", "Y").to_matrix()
        cam.matrix_world = Matrix.Translation(pos) @ rot.to_4x4()
        path = dest / "Capture.exr"
        r.filepath = str(path)
        bpy.ops.render.render(write_still=True)
        img = D.images.load(str(path), check_existing=False)
        buf = np.empty(1024 * 1024 * 4, dtype="f")
        img.pixels.foreach_get(buf)
        buf = buf.reshape(1024, 1024, 4)
        mask = (which == axis) & (rays[:, :, axis] * sign > 0)
        camera = rays[mask] @ np.array(rot, dtype="f")
        coords = np.clip(
            (camera[:, :2] / (-camera[:, 2:]) + 1) * 512 - 0.5, 0, 1022.999
        )
        x, y = coords.astype(np.int32).T
        u = coords[:, 0:1] - x[:, None]
        v0 = coords[:, 1:2] - y[:, None]
        rgb = (1 - v0) * ((1 - u) * buf[y, x, :3] + u * buf[y, x + 1, :3]) + v0 * (
            (1 - u) * buf[y + 1, x, :3] + u * buf[y + 1, x + 1, :3]
        )
        env[mask, :3] = np.clip(rgb, 0, 12)
        D.images.remove(img)
    target = D.images.new(name, width=w, height=h, float_buffer=True, alpha=False)
    target.pixels.foreach_set(env.ravel())
    target.update()
    target.filepath_raw = str(dest / (name + ".exr"))
    target.file_format = "OPEN_EXR"
    target.save()
    print(
        "Reflection", name, "mean", np.mean(env[:, :, :3]), "max", env.max(), flush=True
    )
    D.images.remove(target)
