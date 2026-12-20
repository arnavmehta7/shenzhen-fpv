"""Cross-check production records. Optional release checks use FFprobe and SHA-256."""

import argparse
from collections import Counter
from datetime import datetime
import hashlib
import json
from pathlib import Path
import re
import subprocess
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
EV = ROOT / "evidence"
LOGS = EV / "logs"
GIS = ROOT / "build/GIS"
STILLS = [1, 347, 557, 908, 1361, 1941, 2054, 2100]
FILM = "Shenzhen_Night_Fireworks_1440p60.mp4"


def require(ok, msg):
    if not ok:
        raise SystemExit("FAIL: " + msg)


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def sha(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for piece in iter(lambda: f.read(1024 * 1024), b""):
            h.update(piece)
    return h.hexdigest()


def workers():
    frames = []
    stills = []
    devices = Counter()
    for n in range(4):
        txt = (LOGS / f"movie-{n}.log").read_text()
        ids = re.findall(
            r"^Using NVIDIA H100 NVL .+_(\w{4}:\w{2}:\w{2})_OptiX$", txt, re.M
        )
        require(len(ids) == 1 and f"FESTIVAL SUCCESS movie {n}" in txt, f"worker {n}")

        def saved(folder):
            return [
                int(f)
                for f in re.findall(
                    r"Saved: '[^'\n]*/" + folder + r"/SZ_(\d{4})\.png'", txt
                )
            ]

        seq = saved("Sequence")
        devices[ids[0]] += len(seq)
        frames.extend(seq)
        stills.extend(saved("Stills"))
        print(f"Worker {n}  H100 NVL {ids[0]}  {len(seq):4d} frames")
    require(
        len(devices) == 2 and sorted(frames) == list(range(1, 2101)),
        "expected two PCI addresses and each frame exactly once",
    )
    require(sorted(stills) == STILLS, "eight stills")
    print("2,100 unique sequence saves, eight separate stills")
    queue = (LOGS / "movie_queue.log").read_text().splitlines()

    def stamp(mark):
        return datetime.strptime(
            next(l for l in queue if mark in l)[:19], "%Y-%m-%d %H:%M:%S"
        )

    start = stamp("1440 • 0/2100")
    mux = stamp("Encoding 2100")
    end = stamp("Complete and verified")
    require(start < mux < end, "event order")
    print("First 0/2100 to encode", mux - start, " |  to completion", end - start)
    approved = (LOGS / "approved.sha256").read_text().strip()
    require(
        approved == (LOGS / "preview.sha256").read_text().strip()
        and approved in (LOGS / "test_queue.log").read_text(),
        "preview/approval digests",
    )
    sources = read(EV / "source_hashes.json")
    for k in (
        "production/festival_gpu.py",
        "production/fireworks_clearance.py",
        "logs/approved.sha256",
        "logs/preview.sha256",
        "logs/test_queue.log",
        "logs/base_queue.log",
    ):
        require(sha(EV / k) == sources[k], k)


def inputs():
    b, w, p = read(GIS / "blocks.json")
    c = Counter(r[8] for r in b)
    require(
        c == {"estimate": 11898, "levels": 6990, "height": 411},
        "height provenance counts",
    )
    require(
        {r[0]: r[6] for r in b if r[0] in (529086136, 535860513)}
        == {529086136: 245.8, 535860513: 599.1},
        "landmark heights",
    )
    print(
        f"Map inputs  {len(b):,} buildings/parts, {len(w):,} ways, {len(p):,} green/water records"
    )
    print("Height sources", dict(c))
    trace = read(EV / "fireworks_clearance.json")
    require([row[1] for row in trace] == list(range(1, 2101)), "camera trace order")
    reports = [
        read(EV / "audits" / (name + ".json"))
        for name in ("packaged", "rebuilt", "original")
    ]
    ref = reports[0]
    for rep in reports:
        require(
            rep["world_position_checks"] == 2100 and rep["max_position_error_m"] < 0.01,
            "audit coverage",
        )
        for k in (
            "objects",
            "mesh_datablocks",
            "stored_polygons",
            "orientation_and_lens_sha256",
            "samples",
            "collections",
        ):
            require(ref[k] == rep[k], "audit mismatch on " + k)
        for f, row in rep["samples"].items():
            require(
                [round(v, 4) for v in trace[int(f) - 1][3]] == row["xyz_m"],
                "sample " + f,
            )
    for label, digest in ref["packed_sha256"].items():
        (path,) = (ROOT / "build").rglob(label)
        require(
            sha(path) == digest and reports[1]["packed_sha256"][label] == digest, label
        )
        if label != "Signs.ttf":
            require(
                reports[2]["packed_sha256"][label] == digest, label + " in original"
            )
    print(
        f"Three saved audits agree on the trajectory samples, lens/aim hash and {ref['stored_polygons']:,} stored polygons"
    )


def inspect_movie(path):
    data = json.loads(
        subprocess.check_output(
            [
                "ffprobe",
                "-v",
                "error",
                "-count_frames",
                "-show_entries",
                "stream=codec_name,width,height,avg_frame_rate,duration,nb_read_frames,sample_rate,channels:format=duration,size",
                "-of",
                "json",
                str(path),
            ]
        )
    )
    meta = read(EV / "video.json")
    for actual, record in zip(data["streams"], meta["streams"]):
        require(all(actual.get(k) == v for k, v in record.items()), "stream metadata")
    require(
        len(data["streams"]) == 2 and data["format"] == meta["format"], "film container"
    )
    print("Decoded 2,100 frames at 2560 × 1440, 60 fps, 35 s, stereo AAC")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--assets", type=Path, help="folder with all four downloaded assets"
    )
    parser.add_argument("--film", type=Path, help="just the full 1440p MP4")
    args = parser.parse_args()
    workers()
    inputs()
    hashes = {
        name: digest
        for digest, name in (
            s.split() for s in (EV / "SHA256SUMS").read_text().splitlines()
        )
    }
    require(
        hashes[FILM] == read(EV / "video.json")["sha256"], "film digest in manifest"
    )
    if args.assets:
        for name, digest in hashes.items():
            require(sha(args.assets / name) == digest, name)
        with ZipFile(args.assets / "Futian_Stills_1440p.zip") as z:
            require(
                z.testzip() is None
                and sorted(z.namelist()) == [f"SZ_{f:04}.png" for f in STILLS],
                "PNG archive",
            )
            for name in z.namelist():
                with z.open(name) as f:
                    require(
                        f.read(24)[16:24] == bytes.fromhex("00000a00000005a0"),
                        "PNG dimensions",
                    )
        print("All four release hashes and eight QHD stills match")
        inspect_movie(args.assets / FILM)
    elif args.film:
        require(sha(args.film) == hashes[FILM], "film digest")
        inspect_movie(args.film)
    print(
        "PASS. Checks establish internal consistency. Hardware, elapsed labor and model identity are not independently authenticated."
    )


if __name__ == "__main__":
    main()
