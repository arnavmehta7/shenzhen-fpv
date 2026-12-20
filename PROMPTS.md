# The production prompts

[Original brief](#original-brief) · [Follow-ups](#follow-ups) · [Artist briefs](#artist-briefs) · [Fireworks cue sheet](#fireworks-cue-sheet)

This is the production request history for [Futian After Dark](README.md). It preserves the initial 14-section brief, the 22 follow-ups through delivery and the seven saved specialist briefs. The original spelling and targets are preserved. Local paths, VM names and the remote storage root have placeholders. Referenced photos, private session logs and subsequent social copywriting are omitted.

The first brief asked for daylight. Later directions changed the time of day, accelerated the opening, added music, moved the climb to the south face of the Stock Exchange and introduced fireworks. The [evidence guide](docs/EVIDENCE.md) distinguishes the requests from the measured output. The [build instructions](docs/REBUILD.md) work offline with the included inputs and require none of the prompts or reference photos.

## Original brief

From `Shenzhen-Blender-MCP-2K.txt`.

```text
SHENZHEN — 3D CITY RECONSTRUCTION AND CINEMATIC FPV ANIMATION
Blender MCP  /  2K QHD  /  2560 × 1440  /  60 fps  /  35 seconds

You are an expert Blender 3D environment artist, geospatial reconstruction specialist, procedural modeling engineer and cinematic FPV animator.

Your task is to create a highly realistic, geographically accurate 3D reconstruction of Shenzhen, China, and produce a cinematic, high-speed flying animation through its streets and skyscrapers.

IMPORTANT — USE BLENDER MCP

Use Blender MCP to directly interact with and control Blender throughout this entire project.

Do not simply provide instructions or Python scripts. Execute the work directly inside Blender using the available Blender MCP tools.

Use Blender Python (bpy) through Blender MCP for procedural geometry generation, material creation, scene organization, camera animation, lighting, optimization and rendering.

Regularly inspect the Blender viewport through MCP, capture screenshots, evaluate the results against the reference images and iteratively improve the scene.

Continue working autonomously until the project is complete.

==================================================
1. REFERENCE IMAGES
==================================================

The visual reference images are available locally at

<WORKSPACE>/Shenzhen-Flight/

Read and visually inspect ALL six reference images before beginning.

01-Overhead.png
02-Dive.png
03-Yitian-Road.png
04-Bank.png
05-Climb.png
06-Reveal.png

Also inspect Storyboard.html for the intended animation flow.

These images define the desired cinematic composition, lighting, architectural quality, camera movement, sense of speed, atmosphere and visual storytelling.

Recreate the visual experience of these references using actual three-dimensional geometry.

Do not use the reference images as flat backgrounds, projected textures, animated photographs or substitutes for the 3D environment.

The camera must physically travel through a fully modeled three-dimensional city.

Prioritize actual geographic data whenever the reference images differ from real-world Shenzhen.

==================================================
2. PROJECT SETUP
==================================================

Create a new Blender project named Shenzhen_Cinematic.blend.

Save the project and all associated assets inside

<WORKSPACE>/Shenzhen-Cinematic/

Organize the project into these subfolders.

Assets/
Textures/
GIS/
Scripts/
References/
Renders/
Previews/
Backups/

Preserve existing Blender projects and files.

Use real-world measurements. One Blender unit equals one meter.

Organize the Blender scene into the following collections.

- Terrain
- Geographic Data
- Roads
- Road Markings
- Hero Buildings
- Secondary Buildings
- Background City
- Building Details
- Vegetation
- Street Furniture
- Vehicles
- Pedestrians
- Infrastructure
- Lighting
- Atmosphere
- Camera System

Save incremental checkpoints after each major stage.

==================================================
3. GEOGRAPHICALLY ACCURATE CITY RECONSTRUCTION
==================================================

Focus primarily on Shenzhen's Futian Central Business District.

Acquire and utilize real-world geographic information wherever available, including

- OpenStreetMap building footprints
- OpenStreetMap road networks
- Building height information
- Digital elevation models
- Publicly available GIS datasets
- Legally accessible satellite imagery
- Architectural reference photography
- Actual landmark dimensions

Use BlenderGIS, Blosm, OpenStreetMap imports, GeoJSON, Python geospatial libraries or custom procedural importers as appropriate.

Check available Blender add-ons and system capabilities before selecting the implementation method.

Ensure that all geographic datasets share a consistent coordinate system. Convert geographic coordinates to a local metric coordinate system centered around Futian to avoid floating-point precision issues.

Reconstruct the following landmarks with particular attention to accuracy.

- Ping An Finance Centre
- Shenzhen Civic Center
- Shenzhen Convention and Exhibition Center
- Shenzhen Stock Exchange
- Futian Shangri-La
- COCO Park
- Lianhuashan Park
- Shennan Boulevard
- Yitian Road
- Fuhua Road
- Jintian Road
- Surrounding commercial and residential towers

Reproduce the distinctive architecture, approximate dimensions, facade patterns, roof shapes and actual positions of these landmarks.

Use verified building heights wherever possible.

Where information is unavailable, generate believable architectural approximations based on nearby buildings and reference photography.

Do not randomly distribute generic skyscrapers across the urban environment.

The result should be recognizable as Shenzhen to someone familiar with the city.

==================================================
4. LEVEL OF DETAIL
==================================================

Implement a distance-based level-of-detail system.

ZONE A — CAMERA FLIGHT CORRIDOR

Within approximately 150 meters of the camera's flight path, create highly detailed geometry.

Include the following details.

- Individual facade panels
- Window frames and mullions
- Reflective architectural glass
- Structural columns
- Building entrances
- Retail storefronts
- Ground-floor interiors where visible
- Concrete curbs
- Sidewalk paving
- Drainage grates
- Traffic signals
- Road barriers
- Chinese and English road signage
- Lane markings
- Zebra crossings
- Bus stops
- Streetlights
- Roadside trees
- Pedestrian bridges
- Rooftop machinery
- Air conditioning equipment
- Architectural lighting

ZONE B — SURROUNDING CBD

Within approximately 2 kilometers of the camera route, create detailed building volumes, distinct facade systems, rooftop structures, roads and vegetation.

ZONE C — DISTANT CITY

Extend the city sufficiently to cover the entire visible landscape from the opening aerial shot and the final skyline reveal.

Use optimized building footprints, simplified facade materials, instanced geometry and atmospheric perspective.

Include distant mountains, waterways, parks and urban density.

Avoid visible edges, empty terrain and abrupt transitions between detail levels.

==================================================
5. ARCHITECTURAL REALISM
==================================================

Create physically believable modern architecture.

Develop multiple procedural architectural systems for the following building types.

- Blue reflective glass skyscrapers
- Silver stainless-steel skyscrapers
- Commercial office towers
- Concrete residential apartment complexes
- Shopping malls
- Mixed-use developments
- Government buildings
- Parking structures
- Elevated infrastructure

Use Geometry Nodes, procedural modeling and efficient instancing.

Buildings should have genuine architectural depth and varied silhouettes.

Avoid simple extruded rectangular blocks with flat window textures.

Create realistic PBR materials using

- Principled BSDF
- Physically plausible glass
- Metallic cladding
- Roughness variation
- Normal maps
- Concrete weathering
- Subtle surface imperfections
- Window tint variation
- Interior parallax where appropriate
- Realistic reflections
- Ambient occlusion

The glass buildings must reflect the surrounding three-dimensional environment as the camera moves.

==================================================
6. LIVING CITY ENVIRONMENT
==================================================

Make Shenzhen feel populated, active and alive.

Animate the following elements.

- Electric cars
- Taxis
- City buses
- Delivery vehicles
- Pedestrians
- Cyclists where appropriate
- Traffic lights
- Subtle vegetation movement

Vehicles should follow realistic road paths, remain within their lanes, travel on the correct side of the road and avoid collisions.

Use a variety of vehicle models and colors.

Create realistic subtropical vegetation characteristic of Shenzhen, including

- Palm trees
- Broadleaf street trees
- Manicured hedges
- Landscaped medians
- Dense urban greenery
- Public parks
- Green mountain slopes

Use efficient instancing for repeated environmental assets.

==================================================
7. CINEMATIC CAMERA ANIMATION
==================================================

Create a continuous 35-second cinematic animation.

The visual concept is a combination of Google Earth-style aerial zoom, professional FPV drone cinematography, architectural visualization and the sensation of a human flying freely through a city.

The viewer should experience an incredible sense of speed, scale, height and freedom.

There must be ONE continuous camera movement throughout the entire animation.

No cuts.
No teleportation.
No slideshow transitions.
No image morphing.

The movement must be created through an actual animated 3D camera.

Use the following reference-driven sequence.

--------------------------------------------------
SHOT 01 — THE AERIAL ESTABLISHMENT
0–5 seconds  /  Frames 1–300  /  01-Overhead.png
--------------------------------------------------

Begin approximately 6,000 meters above Shenzhen's Futian district.

Position the camera looking directly downward at a 90-degree angle.

Show the impressive scale of Shenzhen through

- Dense building clusters
- Urban road networks
- Green parks
- The central civic axis
- Surrounding terrain
- Long architectural shadows
- Atmospheric depth

Begin with an almost stationary, majestic top-down view.

Gradually accelerate downward toward the selected road corridor.

Create the feeling of zooming seamlessly into a real satellite map that becomes an immersive three-dimensional environment.

The zoom should primarily result from physical camera movement.

--------------------------------------------------
SHOT 02 — THE HIGH-SPEED DIVE
5–10 seconds  /  Frames 301–600  /  02-Dive.png
--------------------------------------------------

Rapidly dive toward the streets of Futian.

Accelerate dramatically as the camera approaches the skyscraper cluster.

Fly between tall glass office towers, creating a powerful sensation of falling through an urban canyon.

The buildings should rush past both sides of the camera.

Gradually rotate the camera from its downward orientation toward a forward-facing perspective.

Introduce controlled peripheral motion blur, realistic inertia and subtle banking.

As the ground approaches, perform a dramatic but smooth pull-out.

End approximately 5–8 meters above the road, aligned with the street.

The transition from aerial descent to street-level flight must feel seamless and exhilarating.

--------------------------------------------------
SHOT 03 — STREET-LEVEL FPV FLIGHT
10–16 seconds  /  Frames 601–960  /  03-Yitian-Road.png
--------------------------------------------------

Fly rapidly above Yitian Road or the geographically appropriate connected road corridor.

Maintain approximately 4–8 meters of altitude above the road surface.

Move at approximately 100–160 km/h where the road geometry permits.

Fly over moving vehicles and alongside

- Glass skyscrapers
- Building entrances
- Roadside trees
- Chinese street signs
- Traffic lights
- Retail storefronts
- Pedestrians
- Reflective building facades

Create strong foreground parallax.

Nearby trees, lane markings and cars should rush past the camera while distant architecture remains clearly visible.

Occasionally pitch the camera slightly upward to emphasize the enormous height of the surrounding buildings.

Introduce subtle lateral movements and realistic changes in velocity.

The camera should feel like a person flying freely through a real city.

--------------------------------------------------
SHOT 04 — THE HIGH-SPEED BANKING TURN
16–22 seconds  /  Frames 961–1320  /  04-Bank.png
--------------------------------------------------

Approach a large intersection along the flight route.

Perform a smooth, aggressive banking turn toward Shennan Boulevard or another geographically connected major avenue.

Roll the camera approximately 15–25 degrees into the turn.

Fly across zebra crossings, past buses, around landscaped road dividers and between surrounding buildings.

Maintain momentum throughout the maneuver.

Create a dramatic tilted perspective as the city rotates naturally around the viewer.

Gradually stabilize the horizon as the turn finishes.

Briefly accelerate along the boulevard before approaching the next skyscraper.

--------------------------------------------------
SHOT 05 — THE VERTICAL SKYSCRAPER CLIMB
22–30 seconds  /  Frames 1321–1800  /  05-Climb.png
--------------------------------------------------

Approach a tall reflective glass skyscraper.

Perform a dramatic upward pitching maneuver and transition from horizontal street flight into a near-vertical ascent.

Fly approximately 3–8 meters away from the building facade.

Accelerate upward alongside the skyscraper.

Show the following details.

- Individual glass panels
- Reflections of surrounding skyscrapers
- Silver structural elements
- Sunlight moving across windows
- Architectural facade details
- Streets rapidly disappearing below
- Strong perspective convergence

Introduce a controlled banking maneuver around the edge of the building.

Fly through a suitable gap between neighboring skyscrapers.

The movement should create a powerful sensation of height and vertical acceleration.

--------------------------------------------------
SHOT 06 — THE GRAND SKYLINE REVEAL
30–35 seconds  /  Frames 1801–2100  /  06-Reveal.png
--------------------------------------------------

Emerge above the surrounding rooftop level.

Gradually transition from the aggressive vertical climb into a smooth horizontal cinematic glide.

Reveal Shenzhen's expansive skyline.

Compose the final view around

- Ping An Finance Centre
- Shenzhen Civic Center
- The surrounding Futian CBD
- Dense urban development
- Distant green mountains
- Warm sunlight reflecting from glass
- Layers of atmospheric haze

Slowly decelerate.

Allow the camera to settle into a beautiful, wide architectural composition.

The final shot should communicate the enormous scale, density, sophistication and beauty of Shenzhen.

==================================================
8. CAMERA ENGINEERING
==================================================

Create a professional, editable camera rig using Blender MCP and bpy.

Use the following techniques.

- Bézier curves or equivalent smooth trajectory controls
- Quaternion-based rotation interpolation
- Independent camera orientation controls
- Smooth acceleration and deceleration curves
- Controlled camera banking
- Variable speed ramps
- Realistic inertial movement
- Subtle procedural camera movement
- Collision detection
- Continuous camera path validation

Camera settings

- 18–24 mm full-frame equivalent lens
- Minimal lens distortion
- Natural perspective
- Realistic motion blur
- Wide dynamic range
- Deep focus
- Minimal depth of field
- No fisheye distortion
- No excessive camera shake

Use a suitable shutter angle between 90 and 180 degrees depending on flight speed.

Keep the center of the image readable during fast movement.

Ensure the camera never intersects buildings, roads, vehicles, trees, streetlights or other geometry.

Validate the entire animation path using the evaluated scene geometry.

Adjust the trajectory and speed to respect actual geographical distances while maintaining the intended cinematic timing.

==================================================
9. LIGHTING AND ATMOSPHERE
==================================================

Match the lighting style of the provided reference images.

Create a beautiful late-afternoon Shenzhen environment.

Use the following lighting and color settings.

- Warm directional sunlight
- Physically realistic sky illumination
- Soft golden highlights
- Cool blue architectural reflections
- Long natural shadows
- Realistic atmospheric scattering
- Subtle urban haze
- Volumetric depth
- Distant mountain silhouettes
- Natural color grading
- AgX color management

Keep the sky, sun direction, time of day and weather consistent throughout the animation.

The environment should feel warm, sophisticated, modern and believable.

Avoid excessive orange color grading, artificial bloom, cyberpunk lighting and oversaturated colors.

==================================================
10. PERFORMANCE AND OPTIMIZATION
==================================================

Inspect the available hardware, Blender version, memory and GPU capabilities before generating the city.

Optimize the project for the current machine.

Use the following techniques.

- Geometry Nodes instancing
- Linked duplicates
- Shared materials
- Efficient mesh topology
- Spatial city tiles
- Distance-based level of detail
- Camera-frustum-aware optimization
- Optimized texture resolutions
- Simplified distant geometry
- Efficient procedural facade generation
- GPU acceleration where available

Avoid creating millions of unnecessary individual Blender objects.

Generate large environments in manageable batches through Blender MCP.

Save checkpoints frequently to avoid losing progress.

Ensure that the Blender scene remains navigable and editable.

==================================================
11. RENDER SETTINGS
==================================================

Target final output

Resolution             2K QHD, 2560 × 1440 pixels
Resolution scale       100%
Aspect ratio           16:9, square pixels
Frame rate             60 fps
Duration               35 seconds
Total frames           2100, frames 1–2100 inclusive
Final render engine    Cycles
Preview render engine  Eevee
Color management       AgX
Denoising              Enabled
Adaptive sampling      Enabled
Motion blur            Enabled

Use Metal GPU acceleration on compatible Apple Silicon hardware.

First create low-resolution previews to validate the animation before committing to expensive final rendering.

After previews, restore the final Blender settings through MCP using bpy.

scene = bpy.context.scene
scene.render.resolution_x = 2560
scene.render.resolution_y = 1440
scene.render.resolution_percentage = 100
scene.render.pixel_aspect_x = scene.render.pixel_aspect_y = 1.0
scene.render.fps = 60
scene.render.fps_base = 1.0
scene.frame_start = 1
scene.frame_end = 2100
scene.frame_step = 1

Render image sequences for reliable recovery and encode the final animation into a high-quality MP4. Verify that the final stills and MP4 are 2560 × 1440 and that the video runs at 60 fps for 35 seconds.

==================================================
12. ITERATIVE QUALITY CONTROL USING BLENDER MCP
==================================================

Use Blender MCP throughout development to inspect the actual results inside Blender.

Do not assume that generated geometry, materials or animations are correct simply because the Python code executed successfully.

Follow this workflow.

PHASE 1 — Inspect the existing Blender scene, hardware and all reference images.

PHASE 2 — Acquire geographic data and establish the correct city scale.

PHASE 3 — Generate terrain, roads and basic building geometry.

PHASE 4 — Model the major architectural landmarks.

PHASE 5 — Create the complete camera trajectory and test the animation using simplified geometry.

PHASE 6 — Generate detailed architecture, materials, vegetation and street-level objects along the validated flight corridor.

PHASE 7 — Add animated traffic, pedestrians and environmental movement.

PHASE 8 — Configure lighting, reflections and atmospheric effects.

PHASE 9 — Generate test renders corresponding to all six reference images.

PHASE 10 — Compare each test render visually against its reference and improve the result.

PHASE 11 — Render a complete low-resolution animation preview and inspect it for errors.

PHASE 12 — Optimize and produce the final project and renders.

At every major phase, perform these checks.

- Capture Blender viewport screenshots using MCP.
- Inspect the visual output.
- Identify missing details and incorrect geometry.
- Fix visible errors.
- Verify camera positioning.
- Check geographical consistency.
- Save the Blender project.

Do not stop after creating a basic city blockout or a collection of extruded building footprints.

Continue refining the scene until it reaches a professional architectural visualization standard within the available hardware and data constraints.

==================================================
13. STRICT NEGATIVE CONSTRAINTS
==================================================

Avoid the following.

- Randomly generated fictional cities
- Generic rectangular building blocks
- Low-poly architecture in foreground areas
- Flat satellite imagery pretending to be 3D
- Reference images used as animation backgrounds
- Repetitive identical skyscrapers
- Incorrect architectural proportions
- Floating buildings
- Floating vehicles
- Empty roads
- Missing road markings
- Unrealistic vegetation placement
- Cyberpunk aesthetics
- Science-fiction buildings
- Excessive bloom
- Excessive motion blur
- Camera clipping
- Sudden camera jumps
- Unnatural acceleration
- Camera teleportation
- Visible terrain boundaries
- Obvious texture repetition
- Unfinished background geometry
- Missing textures
- Artificial miniature-city appearance

==================================================
14. FINAL DELIVERABLES
==================================================

1. A complete, editable Shenzhen_Cinematic.blend file.

2. A fully animated 2,100-frame camera sequence.

3. A geographically grounded 3D reconstruction of Futian.

4. Six high-quality 2560 × 1440 rendered stills matching the reference compositions.

5. A complete low-resolution animation preview.

6. A final 2K QHD cinematic animation at 2560 × 1440 and 60 fps if rendering resources permit.

7. All Python generation scripts, textures and supporting assets.

8. A short report documenting the geographic data sources, estimated geometry, optimizations and rendering settings.

Verify that the saved Blender project can be reopened successfully with all required assets available.

==================================================
FINAL INSTRUCTION
==================================================

Begin by connecting to Blender through Blender MCP, inspecting the current Blender environment and opening all six reference images from the specified folder.

Then start constructing the actual 3D scene.

Do not respond with only a plan, conceptual explanation or standalone code.

Use Blender MCP to execute the work directly, inspect the results, correct problems and progressively build the complete cinematic experience.

The ultimate goal is to make the viewer feel as though they are genuinely flying through Shenzhen at incredible speed, descending from thousands of meters above the city, racing through its streets, soaring up its skyscrapers and emerging above one of the world's most impressive modern skylines.
```

## Follow-ups

These are the user's successive production messages. Image #1 was a photograph of the Civic Center’s north façade as seen from the park, looking south toward Ping An.

1. open it in my player?

2. Create a nbuggt version too and export in FHD

3. yes night version and that night version in FHD. Make it have fancy night lights.

4. I want the starting part to be played faster. Too slow and attention would go away. Ensure some background music there.

5. render 2K version now

6. how long will it take?

7. can you maybe rather ssh into `<VM_A>` and try rendering? but before that check specs of that machine and tell if that render would be fast?

8. stop the render and change the location from where the video starts going up, atleast show some talll building in view from which you're going up, but you're showing half sky.

9. ssh into `<GPU_VM>` and try exporting there? would that be faster? `<VOLUME>` however all files must be inside `<PROJECT_ROOT>`/ and but before export tell me what all headless software you'd need.

10. I think there's something wrong the h100 machine should've been much faster. Are you sure you're using the right codec/settings?

11. The buildings don't Look realistic enough fix it.

12. Can you offload your work in a new codex session inside the VM? and run the processing there?

13. i've freed out 2 gpus there, which you can use for processing. It should be much faster there.

14. run in a tmux session. I want things to look extremely realistic.

15. is it faster on the GPU or no?

16. make it faster i think it can be faster?

17. Can you run agy sub agents in my current macos system and pass it sample images so that you can get recommendation and ask it for new image generations so that the final output looks realistic

18. the bridge looks much better [Image #1]  you can send this to contexts as needed and then also tell claude to add fireworks too

19. open the html in my browser

20. updates?

21. what high resolution stills

22. where is this final 2k video stored

## Artist briefs

These prompts were addressed to the visual review and effects tools. A request in a brief does not establish that every requested action succeeded. Three generated concepts guided the look. The [asphalt texture](build/Textures/Night/AGY_Asphalt.jpg) is a generated surface material used in the scene. The first attempt to generate a stand-alone effects file ended in an error. The later choreography and gold willow revision contributed to [the integrated Blender code](build/Scripts/festival_cues.py). The final editor reported editing the code without viewing the requested images.

### Street lighting and traffic

`Street/Brief.txt`

> You are the Street specialist working as a local Antigravity subagent on the Shenzhen Blender FPV project. Only use your native image viewing, image generation, and file-writing tools here in this folder. No shell commands, other services, internet search or code. No changes to inputs. Inspect each provided sample visually first. The current actual Blender NIGHT renders show your shot at middle left on sequence.jpg and top left on angles.jpg. Day.png is the original daytime reference for composition and detail only. Your task is frame 557, the low street flight on Yitian Road through Futian. Keep the EXISTING camera about 6 metres high, right-hand traffic and planted median, blue bilingual direction signs, street trees, buses, Ping An tower in distance and glass office lobby on right. Focus on road, vehicles, street-scale details and how practical lighting interacts with them.
> 1. Identify three specific visible realism issues grounded in the actual night frames. Give ranked, actionable 3D Blender Cycles fixes (parameters/geometry and how to check them for a 60 fps sequence).
> 2. USE your built-in generate_image tool once to create ONE NEW high-end, photographic NIGHT visual development still for that exact shot, using the sample night image as reference where supported. Single full-bleed landscape 16:9, as if shot on a real 20mm cinema camera in humid Shenzhen, believable architectural lighting, natural exposure, subtle optical bloom. No montage, titles, watermark or annotations. Keep our camera composition and true landmarks, avoid rain, sci-fi and oversaturation. This is for art direction only, never for use as rendered footage. Return actual new file path and the compact review as final response. If native generation unavailable say so honestly and return detailed ready-to-use prompt and review. Do not simulate an image.
> Images in your current working directory: @sequence.jpg @angles.jpg @Day.png

### Tower glass and structure

`Climb/Brief.txt`

> You are the Climb specialist working as a local Antigravity subagent on the Shenzhen Blender FPV project. Only use your native image viewing, image generation, and file-writing tools here in this folder. No shell commands, other services, internet search or code. No changes to inputs. Inspect each provided sample visually first. The current actual Blender NIGHT renders show your shot at lower left on sequence.jpg, middle left and middle right on angles.jpg. Day.png is the original daytime reference for composition and detail only. Your task is frame 1361, vertical FPV climb a few metres from the south glass curtain wall of Shenzhen Stock Exchange. Preserve the EXISTING extreme upward view, converging diagonal fins occupying majority of frame at left and centre, sliver of sky at right, roofline and angle. Focus on buildable physical glass, depth, office interiors, reflections and light. Keep the tower the subject, looking up.
> 1. Identify three specific visible realism issues grounded in the actual night frames. Give ranked, actionable 3D Blender Cycles fixes (parameters/geometry and how to check them for a 60 fps sequence).
> 2. USE your built-in generate_image tool once to create ONE NEW high-end, photographic NIGHT visual development still for that exact shot, using the sample night image as reference where supported. Single full-bleed landscape 16:9, as if shot on a real 20mm cinema camera in humid Shenzhen, believable architectural lighting, natural exposure, subtle optical bloom. No montage, titles, watermark or annotations. Keep our camera composition and true landmarks, avoid rain, sci-fi and oversaturation. This is for art direction only, never for use as rendered footage. Return actual new file path and the compact review as final response. If native generation unavailable say so honestly and return detailed ready-to-use prompt and review. Do not simulate an image.
> Images in your current working directory: @sequence.jpg @angles.jpg @Day.png

### Skyline and atmosphere

`Skyline/Brief.txt`

> You are the Skyline specialist working as a local Antigravity subagent on the Shenzhen Blender FPV project. Only use your native image viewing, image generation, and file-writing tools here in this folder. No shell commands, other services, internet search or code. No changes to inputs. Inspect each provided sample visually first. The current actual Blender NIGHT renders show your shot at lower right on both sequence.jpg and angles.jpg. Day.png is the original daytime reference for composition and detail only. Your task is frame 2100, aerial finale from above Futian, with Civic Center winged roof in foreground, the civic axis, Ping An Finance Centre to right and mountain horizon. Preserve the EXISTING landmark positions, skyline silhouette, camera framing and height. Focus on believable architectural diversity, atmospheric perspective and selective, sophisticated warm gold/blue LED facade show.
> 1. Identify three specific visible realism issues grounded in the actual night frames. Give ranked, actionable 3D Blender Cycles fixes (parameters/geometry and how to check them for a 60 fps sequence).
> 2. USE your built-in generate_image tool once to create ONE NEW high-end, photographic NIGHT visual development still for that exact shot, using the sample night image as reference where supported. Single full-bleed landscape 16:9, as if shot on a real 20mm cinema camera in humid Shenzhen, believable architectural lighting, natural exposure, subtle optical bloom. No montage, titles, watermark or annotations. Keep our camera composition and true landmarks, avoid rain, sci-fi and oversaturation. This is for art direction only, never for use as rendered footage. Return actual new file path and the compact review as final response. If native generation unavailable say so honestly and return detailed ready-to-use prompt and review. Do not simulate an image.
> Images in your current working directory: @sequence.jpg @angles.jpg @Day.png

### Cross-shot review and asphalt

`Samples/Review-Brief.txt`

> You are art director for a fully 3D 35-second Shenzhen night flight, reconciling physical realism at different scales. Use Antigravity's invoke_subagent to actually launch TWO native subagents for image inspection and practical advice (define them if needed). Hand the surface specialist SZ_0557.png, the street shot, and SZ_1361.png, the vertical climb. Ask it to open both full-size renders visually and report two most telling, location-specific material issues. Hand the lighting specialist SZ_2100.png, the final aerial and Architecture_stills.jpg, the six-shot overview. Ask it to inspect both visually and identify the two most urgent lighting and atmosphere fixes that will translate well to 60fps in Cycles. Have them return ranked, targeted 3D fixes with plausible parameters. Then you or the surface specialist should use native generate_image ONCE for ONE new physically plausible, square, seamless, tileable dry slightly worn urban road asphalt base-color texture for the street shot. Straight overhead flat albedo scan of a 2 m x 2 m surface fine-grained medium charcoal grey with exposed aggregate and restrained tonal variance, entirely diffuse light, no shadows, no painted lines or markings, no distinctive cracks, no seams or borders, no perspective, no white sweeps or vignetting. It is a raw material texture, not a reference photo. Return the file location and a concise synthesis. Use ONLY native subagent tools, native image viewing and image generation. Keep inputs read-only. No shell commands, code, web research, other services or outside files. Image locations under this working directory: @SZ_0557.png @SZ_1361.png @SZ_2100.png @Architecture_stills.jpg

### Initial fireworks request

`Claude/Pyro-Brief.txt`

> You are the Claude visual effects artist on this real 3D Blender 5.3.1 Shenzhen night film. The client specifically asks Claude to ADD FIREWORKS to the reveal and shares a real photo because the Civic Center sweeping bridge roof looks much better in reality. Visually inspect all three images first: @Civic_Photo.png is their new photographic reference, @Actual_2100.png is the current 2560x1440 Cycles frame, @Look.jpg a generated mood reference. Provide 3 concise photo-specific geometry/lighting fixes for my Civic Center revision. Your main deliverable: WRITE a self-contained, executable Blender Python file "claude_fireworks.py" in THIS directory only, using native file writing. Only read the three provided images. No shell commands, external websites, additional services, scripts execution or reading other files, no other edits, no .blend access. I'll review, integrate and run it in Blender.
> Include def add_fireworks(scene): to add new collection 'Fireworks' and new objects only, no scene/time/render/camera settings changes. No import-time calls apart from definitions. Only Python standard math, random, bpy, mathutils. True 3D geometry. NO handlers, no dependencies, no drivers or addons, no sprites, no flat images. 1 unit = 1 m. 60 fps, frames 1-2100. Existing camera facing south, sees +X at screen LEFT. By frame 1900 camera ~(-175,1490,405) looking toward +.17 X,-.98 Y,-.158 Z at 22mm full frame. Existing AgX medium high contrast, motion blur .338 and gentle compositor fog glow. Keep the skyline and right-hand Ping An landmark x=-478,y=-372,z=599 unobscured. Aim for a tasteful premium photographic pyrotechnics display across the negative space above skyline. Stagger 3 or 4 bursts, visible only within frames 1790 to 2100. Art direction: first delicate warm gold burst left (approx x=940,y=-300,z=635) around frame 1840, second champagne with a few soft copper stars to right (approx x=-1020,y=-405,z=587) at 1910, final rich gold willow approx (320,-130,640) around frame 2012 with trailing embers still visible at 2100. Burst radius at peak 110-170 m. Natural radial breakup, tapered curved SPARK TRAILS that move outward, gravity, drag, varying speeds, light falloff, twinkling/dying tips, understated rising comet and flash. Realistic medium size against the city, avoid huge geometric star icons/straight lines/solid neon/persistent full circles. Efficient editable baked animation, e.g. combined tapering mesh ribbons / slender 3D tubes per burst with a few animated shape keys and per-material keyframes, limited number of objects, no stochastic re-seeding per frame, hide_render with keyframes outside active time. Use Cycles node emission not Eevee-only. Preserve continuity at 60fps, avoid blowing out sky. Ensure code is compatible with Blender 5.x. Deliver file in this folder promptly and give implementation summary.

### Firework choreography

`Timing/Cues-Brief.txt`

> Claude, please choreograph the fireworks in this night film finale. Visually inspect @Reveal.png (the new actual 3D Blender shot) and @Photo.png (user reference for the bridge). Please contribute the fireworks cue sheet as strict JSON in your response only. No writing files, no generation, no shell or external services. I am integrating your choreography into the animation. 60 fps, opening aerial already finished, final reveal frames 1790 through 2100. Three restrained and elegant 3D pyrotechnic bursts, warm champagne, rose copper and gold willow to end, with sparks falling on the last frame. Keep Ping An tower and bridge unobscured and keep the bursts inside the top. Use normalized coordinates in @Reveal.png with x from left and y from top. Give a JSON object with 'bursts', a list of three objects each with fields 'frame' as integer detonation frame (roughly 1840,1910,2010), 'x' and 'y' as normalized center fractions, 'radius' as fraction of screen width from .05 to .093, 'color' as hex, 'type' and 'life_seconds'. Add field 'roof_note' with one sentence on any remaining visible mismatch. Keep the response under 280 words.

### Gold willow revision

`Sparks/Detail-Brief.txt`

> Claude, please finish adding fireworks to our 3D Blender film. I've implemented your earlier choreography. You are allowed to edit ONLY @festival_cues.py in this isolated current folder. Please read this existing code, @SZ_2054.png and @SZ_2100.png are its actual renders, @Civic_Photo.png is the real bridge reference. Use the built-in file edit tool to make a concise targeted patch to the script improving the golden willow pyrotechnic effect (less straight trajectories with arcing droop, more persistent gold sparks through frame 2100, fine sparkle variation, modestly larger & fuller, avoid clipping the top, do not cover the tower). Preserve function name and dependencies, no added imports, no other changes. Do not run anything, no shell, no network or other files. Return the updated file path and a short summary in under 120 words. Please make the edit now.

## Fireworks cue sheet

The timing response proposed the following cues. The executed animation is defined in the Python file linked above.

```json
{
  "bursts": [
    {
      "frame": 1840,
      "x": 0.27,
      "y": 0.21,
      "radius": 0.06,
      "color": "#F3DFB0",
      "type": "peony",
      "life_seconds": 2.6
    },
    {
      "frame": 1910,
      "x": 0.56,
      "y": 0.15,
      "radius": 0.075,
      "color": "#B76E4F",
      "type": "chrysanthemum",
      "life_seconds": 3.0
    },
    {
      "frame": 2010,
      "x": 0.46,
      "y": 0.19,
      "radius": 0.093,
      "color": "#E8B84A",
      "type": "gold_willow",
      "life_seconds": 1.5
    }
  ],
  "roof_note": "The Reveal canopy still reads as a dark, flat slate roof with a thin white truss, while the Photo reference shows a lighter, warmer-lit arched roof, and the left tower's red-orange block is more saturated than the reference's softer orange and gold."
}
```
