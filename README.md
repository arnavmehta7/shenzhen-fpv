# Futian After Dark · 深圳

**A 35-second Blender flight through Futian, Shenzhen** by [Arnav Mehta](https://x.com/arnavmehta007) · 2560 × 1440 · 60 fps · 2,100 frames

[**Download the editable scene**](https://github.com/arnavmehta7/shenzhen-fpv/releases/download/v1.0.0/Shenzhen_Futian.blend) · [**Watch the 540p preview**](https://github.com/arnavmehta7/shenzhen-fpv/releases/download/v1.0.0/Shenzhen_Night_Fireworks_540p60.mp4) · [**Full 1440p film**](https://github.com/arnavmehta7/shenzhen-fpv/releases/download/v1.0.0/Shenzhen_Night_Fireworks_1440p60.mp4) · [**Eight PNG stills**](https://github.com/arnavmehta7/shenzhen-fpv/releases/download/v1.0.0/Futian_Stills_1440p.zip)

[![Frame 2054. Fireworks above the Civic Center with Ping An on the right.](media/2054.jpg)](https://github.com/arnavmehta7/shenzhen-fpv/releases/tag/v1.0.0)

[Prompts and follow-ups](PROMPTS.md) · [Build from source](docs/REBUILD.md) · [Evidence and limits](docs/EVIDENCE.md) · [Render logs](evidence/logs) · [Checksums](evidence/SHA256SUMS) · [Credits](CREDITS.md)

## Try moving the camera

Open **Shenzhen_Futian.blend** in Blender 5.3.1. The scene opens at frame 2054. Enter **557** in the timeline, press **Numpad 0** if needed to enter camera view, then orbit out of the shot with the middle mouse button. Hide **Vehicles** or **Building Details** in the Outliner to see what sits behind them.

| Frame 557 · Street sequence still | Same frame, neutral materials and a different camera position |
|---|---|
| ![Yitian Road with two buses](media/0557.jpg) | ![Workbench view moved 8 metres east and 9 metres up](evidence/proof/geometry_offset.png) |

The second view moves the camera 8 metres east and 9 metres up while time stays fixed. [Recreate both viewpoints](tools/geometry.py) or compare the [original angle in solid shading](evidence/proof/geometry_0557.png). The downloadable file packs the textures, typeface and score. It opens without a GPU, an add-on or an AI account.

## Follow the flight

| 0001 · Opening at 6,000 m | 0347 · Diving to Yitian Road | 0908 · Banking onto Shennan Boulevard |
|---|---|---|
| ![Overhead](media/0001.jpg) | ![Dive](media/0347.jpg) | ![Banking turn](media/0908.jpg) |
| **1361 · Stock Exchange climb** | **1941 · Civic axis** | **2100 · Last frame** |
| ![Close pass](media/1361.jpg) | ![Fireworks](media/1941.jpg) | ![End](media/2100.jpg) |

![North-up route drawn from the 2100 recorded positions over the supplied OSM data](media/route.svg)

The camera climbs the south face of the **Shenzhen Stock Exchange**. **Ping An Finance Centre** is the taller landmark on the right in the final shot. The [map script](tools/route_map.py) draws the flight directly from the recorded camera coordinates. Map data © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), ODbL.

## What can be checked

- **Scope.** The flight focuses on Futian and uses simplified surroundings. The map input contains 19,299 building and building-part records. Of those, 411 carry a height, 6,990 use floor counts and 11,898 use estimates. The model adds procedural infill, custom landmarks, facades, vehicles, lighting and fireworks.
- **Editability.** The scene has 1,507 objects and 1,852,428 stored mesh polygons. Buildings share tiled meshes and repeated assets use instances. The camera, street traffic, fireworks and materials can be edited. Some individual buildings require editing a mesh or changing a generator.
- **Rendering.** Four [worker logs](evidence/logs) identify two NVIDIA H100 NVL devices using OptiX. Each frame number occurs exactly once in the sequence saves. The [queue](evidence/logs/movie_queue.log) records **1 h 28 min 46 s** from the first zero-frame status through encoding and verification. This interval covers the final pass only.
- **Attribution.** This was an iterative project using Blender MCP, Python and several AI tools. The [production prompts](PROMPTS.md) show how it changed. The files cannot authenticate a particular Astra version, establish total hands-on time, or support a claim of a complete survey of Shenzhen.

## Check the records locally

```sh
git clone https://github.com/arnavmehta7/shenzhen-fpv.git
cd shenzhen-fpv
python3 tools/verify.py
```

This checks the logs, map counts, saved Blender reports and source asset hashes. The [rebuild guide](docs/REBUILD.md) includes commands to open a fresh Blender process, evaluate all 2,100 camera positions, render three CPU test frames, rebuild the scene and decode the movie.

The release copy replaces the original system typeface with Noto Sans SC and defaults to CPU rendering. The film is the original export. The eight original stills have their source-path metadata removed. See [sources, attribution and terms](CREDITS.md).
