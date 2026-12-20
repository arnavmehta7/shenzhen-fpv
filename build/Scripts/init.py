import bpy, os

assert not bpy.data.filepath and len(bpy.data.objects) == 3
bpy.ops.wm.read_homefile(use_empty=True, use_factory_startup=True)
s = bpy.context.scene
s.name = "FUTIAN   /   深圳"
s.unit_settings.system = "METRIC"
s.unit_settings.scale_length = 1.0
for name in "Terrain|Geographic Data|Roads|Road Markings|Hero Buildings|Secondary Buildings|Background City|Building Details|Vegetation|Street Furniture|Vehicles|Pedestrians|Infrastructure|Lighting|Atmosphere|Camera System".split(
    "|"
):
    s.collection.children.link(bpy.data.collections.new(name))
s["Origin WGS84"] = "114.055 E, 22.540 N • X east, Y north, Z up"
s["Cartography"] = "© OpenStreetMap contributors · ODbL"
s.render.engine = "CYCLES"
s.render.resolution_x, s.render.resolution_y = 2560, 1440
s.render.resolution_percentage = 100
s.render.fps = 60
s.render.fps_base = 1.0
s.frame_start, s.frame_end, s.frame_step = 1, 2100, 1
s.render.pixel_aspect_x = s.render.pixel_aspect_y = 1.0
s.view_settings.view_transform = "AgX"
s.cycles.samples = 32
s.cycles.max_bounces = 4
s.cycles.diffuse_bounces = 1
s.cycles.glossy_bounces = 2
s.cycles.use_denoising = s.cycles.use_adaptive_sampling = True
s.cycles.device = "CPU"
s.render.use_motion_blur = True
s.render.motion_blur_shutter = 0.32
s.render.image_settings.file_format = "PNG"
s.render.image_settings.color_mode = "RGB"
s.render.filepath = "//Renders/Sequence/SZ_"
bpy.ops.wm.save_as_mainfile(filepath=R + "Shenzhen_Cinematic.blend", compress=True)
