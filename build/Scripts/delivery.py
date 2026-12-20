import bpy, os

scene = bpy.context.scene
scene.render.resolution_x = 2560
scene.render.resolution_y = 1440
scene.render.resolution_percentage = 100
scene.render.pixel_aspect_x = scene.render.pixel_aspect_y = 1.0
scene.render.fps = 60
scene.render.fps_base = 1.0
scene.frame_start = 1
scene.frame_end = 2100
scene.frame_step = 1
scene.render.engine = "CYCLES"
scene.render.use_motion_blur = True
scene.render.motion_blur_shutter = 0.32
scene.render.image_settings.file_format = "PNG"
scene.render.image_settings.color_mode = "RGB"
scene.render.image_settings.color_depth = "8"
scene.render.use_overwrite = False
scene.render.use_placeholder = False
scene.render.use_persistent_data = True
scene.render.filepath = "//Renders/Sequence/SZ_"
scene.cycles.device = "GPU"
scene.cycles.samples = 32
scene.cycles.use_adaptive_sampling = True
scene.cycles.use_denoising = True
scene.view_settings.view_transform = "AgX"
scene.camera.data.dof.use_dof = False
for im in [*bpy.data.images, *bpy.data.fonts]:
    if im.packed_file:
        im.filepath = (
            "//"
            + ("Textures/" if isinstance(im, bpy.types.Image) else "Assets/")
            + os.path.basename(im.filepath)
        )
for code in ["flight", "rig"]:
    name = "Source • " + code + ".py"
    doc = bpy.data.texts.get(name) or bpy.data.texts.new(name)
    doc.clear()
    doc.write(open(R + "Scripts/" + code + ".py").read())
doc = bpy.data.texts.get("FUTIAN • read me") or bpy.data.texts.new("FUTIAN • read me")
doc.clear()
doc.write("""SHENZHEN   /   FUTIAN    •    35 s   /   60 fps

Open camera view with Numpad 0. Timeline markers identify the six movements.
Select 01 • Flight carriage to edit XYZ position. The child camera controls
quaternion aim and roll. Focal length is keyed separately on its data.
For coarse retiming use the P and A tables in Scripts/flight.py.
Position is measured in metres east, north and up relative to the CBD origin.
The six stills use the same camera. Reference images are outside the scene.
All four facade atlases and the sign typeface are packed.

Source geometry © OpenStreetMap contributors, ODbL
https://www.openstreetmap.org/copyright
Relief derived from Copernicus GLO-30. See Report.md for provenance,
scale, assumptions, render settings and limitations.
""")
for p in bpy.context.screen.areas if bpy.context.screen else []:
    if p.type == "VIEW_3D":
        v = p.spaces.active
        v.region_3d.view_perspective = "CAMERA"
        v.region_3d.view_camera_zoom = 22
        v.overlay.show_overlays = False
        v.shading.type = "SOLID"
        v.shading.color_type = "MATERIAL"
        v.shading.show_cavity = False
scene.frame_set(737)
bpy.ops.wm.save_as_mainfile(filepath=R + "Shenzhen_Cinematic.blend", compress=True)
