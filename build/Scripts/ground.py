b = Batch()
# DEM mesh, sampling coarser grid beyond 10 km
idx = [i for i in range(len(H)) if abs(i - 323) < 153 or i % 3 == 0]
n = len(idx)
b.v = [
    (j * 65 - 21000, i * 65 - 21000, float(H[i, j]) - 0.30) for i in idx for j in idx
]
for i in range(n - 1):
    for j in range(n - 1):
        a = i * n + j
        b.f.append((a, a + 1, a + n + 1, a + n))
        x, y, z = b.v[a]
        m = (
            pick(["hill", "hill", "hill2", "woods"])
            if z > 0.1
            else ("base" if abs(x) < 9400 and abs(y) < 7900 else "woods")
        )
        b.m.append(b.ids.setdefault(m, len(b.ids)))
b.build("Futian basin • Copernicus GLO-30", "Terrain", True)
b = Batch()
b.box(0, 0, -6, 95000, 95000, 1, "water")
b.box(0, 0, -0.29, 4600, 4500, 0.12, "plaza")
b.build("Delta • datum & CBD pavement", "Terrain")
o = obj("WGS84 114.055° E   22.540° N", None, "Geographic Data")
o.empty_display_type = "ARROWS"
o.empty_display_size = 25
cam = obj("A / FUTIAN • 35s", D.cameras.new("24×36 / FPV"), "Camera System")
s.camera = cam
cam.location = (0, 0, 6000)
cam.data.lens = 23
cam.data.clip_end = 44000
cam.data.clip_start = 0.18
view(1)
save("01 Basin")
