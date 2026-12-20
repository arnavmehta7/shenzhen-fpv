if not s.world:
    s.world = D.worlds.new("Pearl River • clear afternoon")
w = s.world
w.use_nodes = True
t = w.node_tree
sky = t.nodes.get("Sky Texture") or t.nodes.new("ShaderNodeTexSky")
sky.sky_type = "MULTIPLE_SCATTERING"
sky.sun_elevation = radians(23)
sky.sun_rotation = radians(108)
sky.sun_disc = False
sky.aerosol_density = 0.7
sky.air_density = 1.2
sky.location = (-600, 0)
bg = t.nodes["Background"]
bg.inputs["Strength"].default_value = 0.27
t.links.new(sky.outputs[0], bg.inputs[0])
sun = obj("16:40  /  WSW", D.lights.new("Golden hour", "SUN"), "Lighting")
sun.data.energy = 5.2
sun.data.angle = 0.018
sun.data.color = (1, 0.764, 0.52)
sun.rotation_euler = Vector((0.89, 0.29, -0.43)).to_track_quat("-Z", "Y").to_euler()
s.view_settings.look = "AgX - Medium High Contrast"
s.view_settings.exposure = -0.6
s.view_layers[0].use_pass_mist = True
mist = w.mist_settings
mist.start = 55
mist.falloff = "LINEAR"
for f, d in [
    (1, 37000),
    (290, 25000),
    (410, 10200),
    (550, 6400),
    (1450, 6400),
    (2100, 9100),
]:
    mist.depth = d
    mist.keyframe_insert(data_path="depth", frame=f)
nt = D.node_groups.new("Marine layer • aerial perspective", "CompositorNodeTree")
s.compositing_node_group = nt
nt.interface.new_socket(name="Image", in_out="OUTPUT", socket_type="NodeSocketColor")
rl = nt.nodes.new("CompositorNodeRLayers")
out = nt.nodes.new("NodeGroupOutput")
mix = nt.nodes.new("ShaderNodeMix")
mix.data_type = "RGBA"
mix.inputs[7].default_value = (0.78, 1.02, 1.35, 1)
mul = nt.nodes.new("ShaderNodeMath")
mul.operation = "MULTIPLY"
mul.inputs[1].default_value = 0.76
nt.links.new(rl.outputs["Mist"], mul.inputs[0])
nt.links.new(mul.outputs[0], mix.inputs[0])
nt.links.new(rl.outputs["Image"], mix.inputs[6])
nt.links.new(mix.outputs[2], out.inputs[0])
rl.location = (-520, 140)
mul.location = (-240, -200)
out.location = (300, 0)
obj("Haze • world mist + compositing", None, "Atmosphere")
