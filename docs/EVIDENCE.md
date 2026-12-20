# What the files establish

[Back to the project](../README.md) · [Run the checks](REBUILD.md) · [Read the prompts](../PROMPTS.md)

## Inspect the geometry yourself

These images were made for this repository by reopening the portable scene with automatic script execution disabled. The left column uses four Cycles samples on CPU at 640 × 360. The right column uses Blender Workbench with a single neutral material. Both views use the animated camera. The original full-resolution Cycles stills are in the [release](https://github.com/arnavmehta7/shenzhen-fpv/releases/tag/v1.0.0).

| CPU check | Solid geometry |
|---|---|
| ![Street render](../evidence/proof/proof_0557.png) | ![Street geometry](../evidence/proof/geometry_0557.png) |
| ![Facade render](../evidence/proof/proof_1361.png) | ![Facade geometry](../evidence/proof/geometry_1361.png) |
| ![Skyline render](../evidence/proof/proof_2054.png) | ![Skyline geometry](../evidence/proof/geometry_2054.png) |

The [offset view](../evidence/proof/geometry_offset.png) freezes frame 557 and moves the camera across the road. You can inspect the bus roofs and trees that were occluded in the original composition. The [script](../tools/geometry.py) applies the offset in memory.

## What the geography represents

The origin is 114.055° E, 22.540° N. The scripts use a local linear approximation in metres with X east, Y north and Z up. This is the conversion in [extract.py](../build/Scripts/extract.py).

```python
x = (longitude - 114.055) * 102897
y = (latitude - 22.540) * 110737
```

The input contains 62,458 selected OSM ways. [prepare.py](../build/Scripts/prepare.py) produced 19,130 building and 169 building-part records, 12,349 road and path records and 6,510 park, natural or water records. A way can describe part of a structure or street. These counts describe inputs. The generators omit some outlines and replace others with custom architecture.

| Check | Archived data | Source feature |
|---|---|---|
| Stock Exchange climb | Building part 529086136, 245.8 m | [OSM way](https://www.openstreetmap.org/way/529086136) |
| Ping An in the reveal | Building 535860513, 599.1 m | [OSM way](https://www.openstreetmap.org/way/535860513) |
| Yitian Road | Primary road segment 25529686 | [OSM way](https://www.openstreetmap.org/way/25529686) |
| Shennan Boulevard | Primary road segment 25482589 | [OSM way](https://www.openstreetmap.org/way/25482589) |

Current OSM records can change. The frozen geometry is in [blocks.json](../build/GIS/blocks.json). Its three arrays are buildings, ways and areas. Each building row stores the way ID, name, use, footprint, representative X/Y point, height, minimum height, height source and feature type. Height sources are 411 tagged values, 6,990 floor-count conversions and 11,898 estimates. A tagged height still carries the uncertainty of its source.

[landscape.py](../build/Scripts/landscape.py) also prepared 8,575 synthetic infill footprints on selected land-use polygons outside the core, excluding mapped obstacles. Their positions, facade details, office occupancy, street activity and illumination are artistic approximations. [heroes.py](../build/Scripts/heroes.py) creates the first landmark pass. [civic_festival.py](../build/Scripts/civic_festival.py) revises the Civic Center roof, trusses and tower shapes. The glass uses scene-derived environment captures as well as reflective shading. The animated camera travels through geometry. The reference photographs and visual-development stills are absent from the build inputs.

## Camera and scene lineage

The [recorded trace](../evidence/fireworks_clearance.json) contains a row for every frame in the original clearance test. Each row stores a distance capped at 25 m, frame number, nearest tested object and camera XYZ. At frame 557 the camera is 5.3723 m above scene zero. At frame 1383 the nearest tested detail is an Exchange facade element 5.9364 m away. The [original test](../evidence/production/fireworks_clearance.py) filters static geometry spatially and approximates moving objects with bounds. It does not guarantee clearance from every animated surface at every subframe.

Three [new audit reports](../evidence/audits) were generated while preparing this release.

| Report | File opened in Blender 5.3.1 |
|---|---|
| [Original](../evidence/audits/original.json) | Preserved local production file |
| [Packaged](../evidence/audits/packaged.json) | Portable release copy of the local file |
| [Rebuilt](../evidence/audits/rebuilt.json) | Fresh output of the offline build pipeline |

All three matched the archived XYZ trace at every frame, with a maximum measured deviation of 0 m on the test machine. They agree on the digest of the rounded orientation and focal length at every frame, 385 used mesh datablocks, 1,852,428 stored polygons before instancing and 1,507 scene objects. These comparisons do not establish pixel identity. The original font hash differs as expected. The other 15 packed resources agree.

The Linux preview and approval records contain the same production scene hash. The Linux file, local file and packaged scene are separate serializations. The [source hashes](../evidence/source_hashes.json) record the original local file and unredacted log digests. The [release checksums](../evidence/SHA256SUMS) apply to the four downloadable artifacts. The public scene has a replacement typeface, updated notes, relative paths, cleared local directory metadata and CPU defaults.

## GPU records

| Worker | OptiX device in the log | Movie frames | Additional stills |
|---|---|---:|---:|
| [0](../evidence/logs/movie-0.log) | H100 NVL · 0000:01:00 | 532 | 2 |
| [1](../evidence/logs/movie-1.log) | H100 NVL · 0000:e1:00 | 512 | 2 |
| [2](../evidence/logs/movie-2.log) | H100 NVL · 0000:01:00 | 512 | 2 |
| [3](../evidence/logs/movie-3.log) | H100 NVL · 0000:e1:00 | 544 | 2 |

The [queue script](../evidence/production/festival_queue.py) sets GPU visibility per process. The [worker](../evidence/production/festival_gpu.py) selects one OptiX device, prints its name and ID, then claims 32-frame blocks with file locks. Workers 0 and 2 share one device. Workers 1 and 3 share the other. The HIP library warning is retained in the logs. The selected devices are listed on the following line.

The worker used a maximum of 24 Cycles samples for the sequence, adaptive minimum 8, threshold 0.021, OptiX denoising and motion blur. Eight separate stills used up to 48 samples. The README images are scaled JPEGs of these stills. The video was encoded with FFmpeg using CPU libx264 at CRF 14 and AAC stereo at 48 kHz. GPU rendering and video encoding are separate steps. [FFprobe record](../evidence/video.json).

## Time and authorship

All times below are UTC on 19 December 2026. [Local checkpoint modification times](../evidence/checkpoints.json) and the [Linux queue log](../evidence/logs/movie_queue.log) are separate sources.

| Time | Recorded event |
|---|---|
| 13:47:54 | Earliest retained local basin checkpoint |
| 16:05:29 | Local fireworks project saved |
| 16:06:31 | [Linux look tests ready](../evidence/logs/test_queue.log) |
| 16:59:38 | First final sequence status at 0 of 2,100, after waiting for an earlier cut |
| 18:26:59 | Encoding begins |
| 18:28:24 | Completion and verification logged |

The first zero-frame status to encoding spans 87 min 21 s. Including encoding and verification gives 88 min 46 s. The two local saves are 2 h 17 min 35 s apart. File timestamps cannot measure earlier work, active labor or the complete elapsed project time. The logs and checksums are project records supplied by the author. They are useful for cross-checking, but provide no independent hardware attestation.

The workflow included Blender MCP and additional tools identified in [Credits](../CREDITS.md). The model label changed in the original social thread. Neither numbered Astra label can be authenticated from these artifacts. The [brief and follow-ups](../PROMPTS.md) document multiple rounds of direction. They describe intent and do not establish which tool executed each instruction.

For privacy, the shared worker and queue logs replace the absolute project root with `./`. The PNGs omit Blender’s embedded source file path. Their compressed pixel data is unchanged. The archived queue script replaces its machine-specific working-directory guard with a placeholder. Counts, GPU device lines, timestamps and warnings are preserved. There are no credentials, raw chat sessions or private reference images in the release.
