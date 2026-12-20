# Open, inspect and rebuild

Use Blender **5.3.1** for the closest match. The downloadable file and the offline builder both work without Blender MCP. MCP controlled Blender during production. No AI calls, accounts, network requests or extra Blender add-ons are required once the files are downloaded.

## Get the files

The Git checkout contains the scripts, map inputs, textures, sign typeface, score and evidence. The large binary outputs live in [Releases](https://github.com/arnavmehta7/shenzhen-fpv/releases/tag/v1.0.0). Download just the [scene](https://github.com/arnavmehta7/shenzhen-fpv/releases/download/v1.0.0/Shenzhen_Futian.blend) if you want to explore it in Blender. To reproduce all checks, use the GitHub CLI or place the four release files in `out/assets/` manually.

```sh
git clone https://github.com/arnavmehta7/shenzhen-fpv.git
cd shenzhen-fpv
mkdir -p out/assets
gh release download v1.0.0 --dir out/assets
python3 tools/verify.py
python3 tools/verify.py --assets out/assets
```

The basic verification needs only Python 3.10+ and the standard library. The full check reads the downloaded assets and requires FFprobe on PATH to decode and count all movie frames. For a single MP4 use `python3 tools/verify.py --film path/to/Shenzhen_Night_Fireworks_1440p60.mp4`.

## Explore the scene

Open the scene with automatic Python execution disabled. Use Solid shading for navigation. The soundtrack is packed as a sound strip. The production movie was muxed separately. Toggle the following in the Outliner or inspect their data.

| Selection | What to look for |
|---|---|
| Camera System → 01 • Flight carriage | Position keys, child camera quaternion keys and animated lens |
| Hero Buildings and Building Details | Towers, curtain walls and the Civic Center canopy |
| Vehicles and Pedestrians | Animated road traffic and pedestrians |
| Background City and Secondary Buildings | Combined geographic tiles |
| Fireworks | The modeled bursts in the last seconds |

## Recheck camera positions and render small proofs

In a POSIX shell, set `BLENDER` to the executable. On macOS use `BLENDER=/Applications/Blender.app/Contents/MacOS/Blender` if Blender is outside PATH. Run the following from the repo root in a fresh output directory.

```sh
BLENDER=blender
SCENE=out/assets/Shenzhen_Futian.blend
"$BLENDER" -b --factory-startup --disable-autoexec "$SCENE" --python-exit-code 1 -P tools/audit_scene.py
"$BLENDER" -b --factory-startup --disable-autoexec "$SCENE" --python-exit-code 1 -P tools/proof.py -- out/cpu
"$BLENDER" -b --factory-startup --disable-autoexec "$SCENE" --python-exit-code 1 -P tools/geometry.py -- out/solid
```

The audit reads the evaluated world transform for every frame and fails if the camera position differs from the recorded trace by 1 cm or more. It prints a JSON report. Append `-- out/my-audit.json` to the first Blender command to save that report to a new file. The lens and quaternion digest is a comparison aid. Small floating-point differences between platforms can change it. Compare the output with [the release audit](../evidence/audits/packaged.json).

The second command uses CPU Cycles and OpenImageDenoise, with four samples at one-quarter resolution per dimension. The third creates neutral Workbench views, including the translated camera. Workbench needs a supported graphics context. You can skip that command on a server without one. The [reference checks](../evidence/proof) are supplied. Proof directories must be new.

## Rebuild from the repository alone

The [builder](../tools/rebuild.py) uses the NumPy bundled with Blender. It copies the [frozen inputs](../build) into a new directory, creates a blank scene, runs the geometry stages and reloads checkpoints for the night revisions. Keep approximately 2 GB free for intermediate scenes. No release downloads are needed for this step.

```sh
BLENDER=blender
"$BLENDER" -b --factory-startup --disable-autoexec --python-exit-code 1 -P tools/rebuild.py -- out/rebuilt
REBUILT=out/rebuilt/Shenzhen_Night_Fireworks_QHD.blend
"$BLENDER" -b --factory-startup --disable-autoexec "$REBUILT" --python-exit-code 1 -P tools/audit_scene.py
```

Choose a new path on subsequent runs. The builder refuses existing targets. It retains several revisions including the initial daylight project, the faster night cut and the revised south approach. To make a portable CPU copy of a newly built scene, run the following command with a new output filename.

```sh
"$BLENDER" -b --factory-startup --disable-autoexec --python-exit-code 1 -P tools/package_scene.py -- "$REBUILT" out/my_Futian.blend
```

The code is formatted for reading. The portable pipeline removes the original Metal-only initialization, skips redundant early checkpoint writes, handles background mode, normalizes the architecture stage filename and ends the QHD setup before the old preview job. The shareable font replaces the system font. Blender saves local directory metadata, which was additionally scrubbed from the published file. Rebuilding aims to reproduce the scene and camera. Hardware, floating point, packed lettering and sample settings affect the pixels.

## Change the shot

| Goal | Relevant code |
|---|---|
| Understand how the map became meshes | [Extraction](../build/Scripts/extract.py), [classification](../build/Scripts/prepare.py), [terrain](../build/Scripts/dem.py), [infill](../build/Scripts/landscape.py), [city tiles](../build/Scripts/mass.py) |
| Adjust the original route | [Flight controls](../build/Scripts/flight.py), [rig](../build/Scripts/rig.py), [retiming](../build/Scripts/fast_cut.py) |
| Revise the close pass | [South approach](../build/Scripts/south_path.py), [camera keys](../build/Scripts/south_camera.py), [facade](../build/Scripts/south_detail.py) |
| Change architecture and night lighting | [Studio](../build/Scripts/studio.py), [interiors](../build/Scripts/studio_interiors.py), [look development](../build/Scripts/night_photography.py) |
| Modify the ending | [Final camera and Civic Center](../build/Scripts/civic_festival.py), [fireworks](../build/Scripts/festival_cues.py) |
| Edit the music | [Score synthesis](../build/Scripts/score.py), [sound strip](../build/Scripts/score_attach.py) |

The builder reads the prepared JSON arrays and texture files. If editing the upstream camera control tables, work on a separate checkout, install NumPy and SciPy for system Python, then run `python3 Scripts/flight.py` followed by `python3 Scripts/south_path.py` from `build/` to regenerate the two input arrays before rebuilding. The archived camera trace is tied to the original path, so intentional edits will change the audit result.

The optional [preprocessing dependencies](../build/requirements.txt) record the original external environment. The raw provincial PBF and full terrain GeoTIFFs are omitted. Their processed derivatives are included. The [production scripts](../evidence/production) document the historical Linux GPU run, including the encoder settings. The queue supervisor depends on the original VM layout and has a redacted path guard. Use the Blender commands above for local work.
