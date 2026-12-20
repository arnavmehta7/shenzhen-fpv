"""A second approach to the Exchange, across the southern terrace and up the full face."""

import json, numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import gaussian_filter1d
from pathlib import Path

root = Path(__file__).resolve().parents[1]
old = np.array(json.loads((root / "GIS" / "flight.json").read_text()))[180:]
# Frame in fast edit, east, north, up, bearing, pitch, bank, lens
controls = [
    [1021, *old[1020]],
    [1051, *old[1050]],
    [1081, -535, 361, 5.25, 275, 7, 1, 19],
    [1111, -554, 360.8, 6.4, 282, 12, 5, 19],
    [1141, -573, 362, 12.5, 295, 20, 10, 19.5],
    [1171, -591, 367, 24, 310, 30, 14, 20],
    [1201, -608, 375, 43, 328, 42, 15, 20],
    [1231, -621, 387, 65, 346, 48, 10, 21.5],
    [1261, -629, 404, 82, 355, 52, 3, 23.5],
    [1291, -633, 422, 94, 366, 57, -5, 23.5],
    [1321, -634, 434.5, 106, 375, 60, -9, 22.5],
    [1351, -633.5, 439.4, 119, 381, 63, -12, 22],
    [1381, -630, 440.5, 134, 385, 65, -12, 21.5],
    [1411, -625.6, 440.2, 152, 388, 65, -10, 21],
    [1441, -621.8, 439.5, 172, 390, 62, -3, 20.5],
    [1471, -619.8, 438.1, 193, 386, 55, 5, 20],
    [1501, -619.4, 435.4, 216, 378, 44, 8, 20.5],
    [1519, -620, 434.1, 231, 373, 27, 4, 20.5],
    [1537, -620.7, 435.8, 246, 369, -1, -1, 20],
    [1555, -620, 443, 262, 370, -24, 0, 19],
    [1573, -616, 460, 277, 380, -28, 6, 18.5],
    [1591, -605, 493, 291, 395, -23, 11, 18.5],
    [1621, -563, 584, 314, 421, -18, 15, 18.5],
    [1651, -507, 704, 335, 448, -16, 12, 19],
    [1681, -443, 835, 355, 470, -14, 8, 19],
    [1711, -380, 967, 371, 487, -13, 5, 19],
    [1741, *old[1740, :3], 500, -12, 2, 19.25],
    [1771, *old[1770]],
    [1801, *old[1800]],
]
x = np.arange(1021, 1802)
p = np.array(controls)
a = gaussian_filter1d(
    PchipInterpolator(p[:, 0], p[:, 1:])(x), 5, axis=0, mode="nearest"
)
w = np.clip(np.minimum((x - 1021) / 60, (1801 - x) / 60), 0, 1)
w = (w * w * (3 - 2 * w))[:, None]
a = old[x - 1] + w * (a - old[x - 1])
result = np.column_stack([x, a]).tolist()
(root / "GIS" / "south_approach.json").write_text(json.dumps(result))
print("maximum rates", np.max(np.abs(np.diff(a, axis=0)), axis=0) * 60)
