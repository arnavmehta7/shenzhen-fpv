for i in range(12):
    m = D.materials["wall" + str(i)]
    t = m.node_tree
    p = t.nodes.get("Principled BSDF")
    co = t.nodes.new("ShaderNodeTexCoord")
    mp = t.nodes.new("ShaderNodeVectorMath")
    mp.operation = "MULTIPLY"
    mp.inputs[1].default_value = (1 / 49, 1 / 49, 1 / 64 if i < 7 else 1 / 52)
    tex = t.nodes.new("ShaderNodeTexImage")
    tex.projection = "BOX"
    tex.image = D.images.load(
        R + "Textures/facade%d.png" % (i % 2 + 2 * (i >= 7)), check_existing=True
    )
    tex.image.pack()
    tex.image.colorspace_settings.name = "Non-Color"
    mix = t.nodes.new("ShaderNodeMixRGB")
    mix.blend_type = "MULTIPLY"
    mix.inputs[0].default_value = 1
    mix.inputs[1].default_value = m.diffuse_color
    t.links.new(co.outputs["Object"], mp.inputs[0])
    t.links.new(mp.outputs[0], tex.inputs[0])
    t.links.new(tex.outputs[0], mix.inputs[2])
    t.links.new(mix.outputs[0], p.inputs[0])
    co.location = (-1150, 0)
    mp.location = (-950, 0)
    tex.location = (-710, 0)
    mix.location = (-380, 0)
