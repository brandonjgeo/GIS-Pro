# Open decisions

Each item has a recommended default so work can start. Change any of them here, and note the date and reason.

| # | Decision | Recommended default | Why | Status |
| :- | :- | :- | :- | :- |
| 1 | License for the skill and the app | Apache 2.0 for both | Permissive like MIT, adds an explicit patent grant, and keeps the door open to a commercial edition. Choose GPL 3.0 instead if you want every fork to stay open source. | Open |
| 2 | Desktop stack | Tauri 2, TypeScript and React, MapLibre and deck.gl, Python engine | See [architecture.md](architecture.md#proposed-stack). | Open |
| 3 | Default AI provider | Anthropic API (Claude) behind an adapter, plus local models | Strong tool use for multi-step GIS work, with a local option for offline networks. | Open |
| 4 | Project file format | `.gispro` file that is a GeoPackage | Open standard, one file, readable by other GIS. | Open |
| 5 | Product name | Keep "GIS Pro" for now | It is the name users already know from the GPT. Because "ArcGIS Pro" is an Esri product name, a trademark search before a public app launch is worth doing. | Open |
| 6 | Open source or open core | Open source engine and app, with room for paid hosted features later | Builds trust and contributors, which matters against two established tools. | Open |
