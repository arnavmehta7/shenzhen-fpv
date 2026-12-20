import concurrent.futures as cf, subprocess, os

url = "https://download.geofabrik.de/asia/china/guangdong/guangdong-261218.osm.pbf"
n = 177361013
os.makedirs("parts", exist_ok=True)


def get(a):
    b = min(n, a + 4000000)
    p = "parts/" + str(a)
    for i in range(4):
        if os.path.exists(p) and os.stat(p).st_size == b - a:
            return
        subprocess.run(
            ["curl", "-fsSL", "--max-time", "150", "-r", f"{a}-{b-1}", url, "-o", p]
        )
    assert os.stat(p).st_size == b - a


A = list(range(0, n, 4000000))
with cf.ThreadPoolExecutor(8) as pool:
    list(pool.map(get, A))
with open("gd.pbf", "wb") as f:
    for a in A:
        f.write(open("parts/" + str(a), "rb").read())
