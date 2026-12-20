import numpy as np, rasterio
from scipy.ndimage import gaussian_filter, map_coordinates

f = rasterio.open("GIS/dem.tif")
x, y = np.meshgrid(np.arange(-21000, 21001, 65.0), np.arange(-21000, 21001, 65.0))
lon, lat = x / 102897 + 114.055, y / 110737 + 22.54
tx, ty = (~f.transform) * (lon, lat)
z = map_coordinates(
    f.read(1).astype(float), [ty - 0.5, tx - 0.5], order=1, mode="reflect"
)
g = rasterio.open("GIS/west.tif")
tx, ty = (~g.transform) * (lon, lat)
z[lon < 114] = map_coordinates(
    g.read(1).astype(float),
    [ty[lon < 114] - 0.5, tx[lon < 114] - 0.5],
    order=1,
    mode="nearest",
)
z = gaussian_filter(z, 1.2)
# suppress urban canopy and building returns
z = np.maximum(0, z - 45) * np.clip((z - 58) / 27, 0, 1)
z *= np.clip((np.hypot(x, y) - 2300) / 850, 0, 1)
z += np.exp(-((x - 350) ** 2 / 430**2 + (y - 2340) ** 2 / 340**2)) * 75
print(z.max())
np.save("GIS/hills.npy", z.astype("f"))
