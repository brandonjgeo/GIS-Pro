# GIS Pro desktop: architecture

Status: proposal. Nothing here is built yet. Items marked **Decision** are open and listed in [decisions.md](decisions.md).

## Goal

A desktop GIS that does the everyday work of ArcGIS Pro and QGIS (load data, map it, edit it, analyze it, publish it) and is designed from the start for working alongside an AI assistant. The assistant should be able to do anything the user can do in the app, every action it takes should be visible and reversible, and every result should be reproducible as a script.

What sets it apart:

- **AI-native, not AI bolted on.** Every geoprocessing tool is a typed function the assistant can call, with the same inputs and outputs the user sees in the tool dialog.
- **Reproducible by default.** Each step, whether the user or the assistant took it, is logged as Python that can be rerun outside the app.
- **Cross-platform.** Windows, macOS and Linux. ArcGIS Pro runs only on Windows.
- **Modern formats first.** GeoPackage, GeoParquet, Cloud Optimized GeoTIFF, PMTiles and STAC, while still reading shapefiles, file geodatabases and Esri services.
- **Open core.** Built on open libraries so users are not locked into one vendor or one AI provider.

## Proposed stack

**Decision:** stack. This is the recommended default and the reasoning behind it.

| Layer | Choice | Why |
| :- | :- | :- |
| Desktop shell | [Tauri 2](https://tauri.app/) (Rust) | Small installers and low memory compared with Electron, native menus and file access, one codebase for Windows, macOS and Linux. |
| User interface | TypeScript and React | Largest pool of UI components and contributors. Runs inside the Tauri window. |
| Map rendering | [MapLibre GL JS](https://maplibre.org/) for 2D maps, [deck.gl](https://deck.gl/) for large data and 3D | GPU rendering that stays smooth with millions of features, vector tiles, and an open license (BSD and MIT). |
| Geoprocessing engine | Python 3 with GDAL/OGR, PROJ, Shapely 2, GeoPandas, Rasterio, PyProj and DuckDB Spatial | This is where the GIS ecosystem lives. Users and contributors already script in Python, and ArcPy users can move over with little relearning. |
| App to engine link | Local JSON-RPC over stdio, the engine running as a sidecar process | Keeps the UI responsive during long jobs and lets the engine crash or restart without taking the app down. |
| AI tool interface | [Model Context Protocol (MCP)](https://modelcontextprotocol.io/) server inside the engine | One tool definition serves the in-app assistant, Claude Desktop, Claude Code and any other MCP client. |
| Python packaging | [pixi](https://pixi.sh/) with conda-forge | GDAL and PROJ are hard to ship with pip wheels alone. conda-forge builds them consistently on all three platforms. |

Alternatives considered:

- **Qt with PySide6 (the QGIS approach):** mature desktop widgets and a single Python language, but map rendering and modern UI work are slower to build, and Qt's licensing needs care for a commercial product.
- **Electron:** same web UI as Tauri and a larger ecosystem, but installers are several times larger and use more memory.
- **All Rust engine (GeoRust):** fast and safe, but far fewer GIS algorithms are available than in the Python and GDAL world today. Rust can take over hot paths later.

## Components

```
+---------------------------------------------------------------+
|  Desktop shell (Tauri)                                        |
|  +----------------------+  +--------------------------------+ |
|  | Map view             |  | Assistant panel                | |
|  | MapLibre + deck.gl   |  | chat, plan preview, approvals  | |
|  +----------------------+  +--------------------------------+ |
|  | Layers, attribute table, tool dialogs, layout, history   | |
+--------------------------|------------------------------------+
                           | JSON-RPC (stdio)
+--------------------------v------------------------------------+
|  Engine (Python sidecar)                                      |
|  Tool registry -> geoprocessing tools (GDAL, GeoPandas, ...)  |
|  Data access   -> files, PostGIS, OGC and Esri services       |
|  Project store -> layers, styles, history (GeoPackage)        |
|  MCP server    -> the same tools for any AI client            |
+---------------------------------------------------------------+
```

### Engine

- **Tool registry.** Each tool is a Python function with a JSON Schema for its parameters and a description written for both people and models. The tool dialog in the app and the assistant both come from that one definition.
- **Data access.** Vector and raster through GDAL, tables through DuckDB, databases through PostGIS, and services through OGC (WMS, WMTS, WFS, OGC API) and the Esri REST API.
- **Jobs.** Long tools run as background jobs with progress, cancel and logs.
- **History.** Every tool run records its inputs, outputs and the equivalent Python, so a whole session can be exported as a script.

### Desktop shell

- Map view with layer list, symbology, labels and basemaps.
- Attribute table with filtering, selection linked to the map, and editing.
- Tool dialogs generated from the tool registry.
- Assistant panel (see below).
- Print layout and export, in a later phase.

### Project file

**Decision:** project format. The proposal is a single `.gispro` file that is a GeoPackage (SQLite) holding layer references, styles, layouts and the history log. GeoPackage is an open OGC standard, it is one file that is easy to share, and any GIS can still read the data tables inside it.

## How the AI assistant fits in

1. The user asks in plain language, for example "find parcels within 500 feet of the river and total their acreage by zoning".
2. The assistant reads the project context it is allowed to see: layer names, fields, coordinate systems and the current selection. It does not see the data rows unless the user allows it.
3. It proposes a plan as a list of tool calls. The user sees the plan, with the parameters filled in, before anything runs.
4. Approved steps run in the engine. Results appear as new layers, never as silent edits to the user's data.
5. Each step lands in the history as Python, so the user can rerun, edit or share it.

Rules the assistant works under:

- **Read freely, write with consent.** Tools that change or delete data, or publish anywhere, always need the user's approval.
- **Undo everything.** All assistant actions go through the same undo stack as the user's.
- **Provider choice.** **Decision:** AI provider. The default is the Anthropic API (Claude) with tool use, behind a small adapter so other providers and local models (for example through Ollama) can plug in. Local models matter for offline and government networks.
- **Data stays local by default.** Only the context the user allows is sent to a model, and the app says what is sent.

## How the Skill relates to the app

The two share one brain and differ in where they run:

- **The Skill** (`skills/gis-pro/SKILL.md`) is the GIS knowledge and working style: how to think about a GIS problem, which tool fits, how to write good ArcPy, PyQGIS and GDAL code. It runs anywhere a chat assistant runs.
- **The engine's MCP server** gives an assistant hands: real tools that open data and run analysis on the user's machine.
- **The desktop app** adds eyes: a map, a table and a place to review and approve what the assistant does.

In practice the app loads the Skill as the assistant's GIS instructions, and the engine's MCP server can also be used on its own from Claude Desktop or Claude Code before the app's interface exists. That gives early users something useful after the first engine milestone.

## Licensing of dependencies

GIS Pro is licensed under GPL 3.0. All the libraries proposed above use permissive or weak copyleft licenses (MIT, BSD, Apache 2.0, and LGPL for GEOS through Shapely), which are compatible with it. QGIS code would be license-compatible too, but this plan still avoids copying it and reads QGIS project files instead, so that GIS Pro can also be offered under a commercial license later. See [decisions.md](decisions.md#keeping-the-commercial-license-option-open).
