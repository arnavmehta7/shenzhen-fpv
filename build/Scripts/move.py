def move(o, start, end, a):
    o.rotation_euler.z = a
    for f, xyz in [(1, start), (2100, end)]:
        o.location = xyz
        o.keyframe_insert(data_path="location", frame=f)
    for fc in (
        o.animation_data.action.layers[0]
        .strips[0]
        .channelbag(o.animation_data.action_slot)
        .fcurves
    ):
        for k in fc.keyframe_points:
            k.interpolation = "LINEAR"


used = set()


def duplicate(proto):
    if proto.name not in used:
        used.add(proto.name)
        return proto
    return obj(proto.name.split(".")[0], proto.data, proto.users_collection[0].name)
