import osmium as osm, json, shapely as sh, numpy as np, math


def local(lon, lat):
    return round((lon - 114.055) * 102897, 2), round((lat - 22.54) * 110737, 2)


data = []


class Ways(osm.SimpleHandler):
    def way(self, w):
        ns = w.nodes
        if len(ns) < 2 or not ns[0].location.valid():
            return
        x, y = local(ns[0].lon, ns[0].lat)
        if abs(x) > 9600 or abs(y) > 8200:
            return
        t = dict(w.tags)
        k = next(
            (
                i
                for i in [
                    "building:part",
                    "building",
                    "highway",
                    "natural",
                    "waterway",
                    "leisure",
                    "landuse",
                    "railway",
                ]
                if i in t
            ),
            None,
        )
        if not k or t.get("tunnel") == "yes" or t.get("location") == "underground":
            return
        if (
            k == "highway"
            and t[k]
            in ("path", "steps", "footway", "service", "cycleway", "pedestrian")
            and max(abs(x), abs(y)) > 2400
        ):
            return
        pts = [local(p.lon, p.lat) for p in ns if p.location.valid()]
        if len(pts) < 2:
            return
        rec = [
            w.id,
            k,
            t[k],
            t.get("name:en", t.get("name", "")),
            pts,
            {
                i: t[i]
                for i in [
                    "name",
                    "height",
                    "building:levels",
                    "min_height",
                    "lanes",
                    "width",
                    "bridge",
                    "layer",
                    "oneway",
                    "roof:shape",
                ]
                if i in t
            },
        ]
        data.append(rec)


Ways().apply_file("GIS/gd.pbf", locations=True)
print(len(data))
json.dump(data, open("GIS/Futian.json", "w"), ensure_ascii=False, separators=(",", ":"))
