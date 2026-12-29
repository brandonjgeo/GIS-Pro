# Open decisions

Each item has a recommended default so work can start. Change any of them here, and note the date and reason.

| # | Decision | Recommended default | Why | Status |
| :- | :- | :- | :- | :- |
| 1 | License for the skill and the app | GPL 3.0 for both | Keeps GIS Pro and every distributed fork open source, while still allowing it to be sold. Brandon chose it on 2026-12-29. | Decided |
| 2 | Desktop stack | Tauri 2, TypeScript and React, MapLibre and deck.gl, Python engine | See [architecture.md](architecture.md#proposed-stack). | Open |
| 3 | Default AI provider | Anthropic API (Claude) behind an adapter, plus local models | Strong tool use for multi-step GIS work, with a local option for offline networks. | Open |
| 4 | Project file format | `.gispro` file that is a GeoPackage | Open standard, one file, readable by other GIS. | Open |
| 5 | Product name | Keep "GIS Pro" for now | It is the name users already know from the GPT. Because "ArcGIS Pro" is an Esri product name, a trademark search before a public app launch is worth doing. | Open |
| 6 | Open source or open core | GPL open source engine and app, with the option of a separate commercial license later, plus paid support, training or hosting | Builds trust and contributors, which matters against two established tools. | Open |

## Keeping the commercial license option open

GIS Pro is GPL 3.0, and Brandon may later also sell a separate commercial license to companies that want to keep their changes private. That only works while one owner holds the rights to all of the code. So before the project accepts outside code contributions:

- Add a contributor license agreement (CLA) that gives the project owner the right to relicense contributions, and a check that each contributor has signed it.
- Until then, keep outside contributions to issues, ideas and documentation suggestions.
- Do not copy code from GPL projects such as QGIS, even though the licenses match, because code owned by someone else can't be included in a commercial license.

No CLA has been added yet.
