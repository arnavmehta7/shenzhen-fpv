# Cantilever the exit panel from outside the slip road
st = next(o for o in C["Street Furniture"].objects if o.name.startswith("Signals"))
for v in st.data.vertices:
    x, y, z = v.co
    if abs(y - 402) < 0.23 and abs(x - (axis(402) - 14)) < 0.223:
        v.co.x -= 7.9
st.data.update()
# position frontage traffic on the quarter bend before reaching straight
for i, o in enumerate(list(C["Vehicles"].objects)[398:]):
    start = -438 - 31 * i + 9 * 18
    if i < 5:
        o.animation_data_clear()
        for f in list(range(1, 2101, 12)) + [2100]:
            t = (f - 1) / 60
            distance = start + 448 - 9 * t
            if distance <= 0:
                x = -448 + distance
                y = side(x) + 2.22
                a = pi / 2 + 0.022
            elif distance < 50.6:
                theta = pi / 2 - distance / 32.3
                x = -448 + 31.22 * cos(theta)
                y = 397.59 - 32.22 * sin(theta)
                a = pi - theta
            else:
                x = -416.78
                y = 397.59 + distance - 50.6
                a = pi
            o.location = (x, y, 0.037)
            o.rotation_euler.z = a
            o.keyframe_insert(data_path="location", frame=f)
            o.keyframe_insert(data_path="rotation_euler", frame=f)
        o.hide_render = False
# enforce preview viewport setting on all Layout viewports
view(737)
