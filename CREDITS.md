# Sources and credits

**Futian After Dark** is a film project by [Arnav Mehta](https://x.com/arnavmehta007). The repository shares the production material for inspection and rebuilding. No blanket license is granted here for the original film, score, artwork or code. Third-party terms apply separately.

## Maps and relief

Map data © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), available under the [Open Database License 1.0](https://opendatacommons.org/licenses/odbl/1-0/). The OSM extract and derived map databases in [build/GIS](build/GIS) are offered under ODbL 1.0. The [Guangdong extract](https://download.geofabrik.de/asia/china/guangdong.html) was obtained from Geofabrik. The [download script](build/Scripts/fetch.py) identifies the 18 December 2026 snapshot. The film, stills and scene use this map data.

Terrain produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA, all rights reserved. [Copernicus DEM distribution and license](https://registry.opendata.aws/copernicus-dem/). The [terrain script](build/Scripts/dem.py) resamples the relief at 65 m, smooths it, suppresses building heights and flattens the central district. The hill near the civic axis is shaped artistically. The terrain array is separate from the OSM data.

The Shenzhen municipal [Civic Center entry](https://pnr.sz.gov.cn/attachment/1/1285/1285348/10537364.pdf#page=198) informed the red square and yellow round towers. The [Book City entry](https://pnr.sz.gov.cn/attachment/1/1285/1285348/10537364.pdf#page=176) informed the adjoining gardens. No reference photos are included.

## Production

Arnav directed the project through prompts and reviews. The workflow used Codex, Blender MCP, Python and Blender Cycles. Antigravity assisted with visual reviews, concept images and the asphalt material. Claude contributed firework timing and a revision to the gold willow effect. The final geometry and timing are in [festival_cues.py](build/Scripts/festival_cues.py). The concepts served as visual references. The glass probes were captured from the 3D scene. [Futian After Dark](build/Scripts/score.py) synthesizes the stereo score.

The shareable scene uses a [Noto Sans SC](https://fonts.google.com/noto/specimen/Noto+Sans+SC) Medium subset from Google Fonts, © 2014–2021 Adobe, under the [SIL Open Font License 1.1](build/Assets/OFL-SC.txt). The original film retains its rendered signage.
