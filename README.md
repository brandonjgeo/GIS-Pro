# GIS Pro

GIS Pro is a GIS expert assistant for ArcGIS, QGIS, Python, GDAL, PostGIS and spatial analysis. It started as a custom GPT and now ships as an open **Agent Skill** (`SKILL.md`) that works in Claude, Claude Code, the Gemini app and other tools that read the skill format.

This repository is also the home of the **GIS Pro desktop app**, a planned AI-first desktop GIS for the jobs people do today in ArcGIS Pro and QGIS. See [docs/architecture.md](docs/architecture.md) and [docs/roadmap.md](docs/roadmap.md).

## What the skill does

- **GIS guidance:** step-by-step help from basic mapping to advanced spatial analysis.
- **Code help:** writes, explains, debugs and speeds up Python (ArcPy, PyQGIS, GDAL, GeoPandas) and SQL (PostGIS).
- **Problem solving:** asks clarifying questions when a request is ambiguous, then demonstrates the answer in code.
- **Best practices:** version compatibility, error handling, testing, PEP 8 formatting and documented scripts.

The full instructions are in [skills/gis-pro/SKILL.md](skills/gis-pro/SKILL.md).

## Install the skill

### Claude Code

```
/plugin install gis-pro --marketplace brandonjgeo/GIS-Pro
```

On older Claude Code versions, add the marketplace first:

```
/plugin marketplace add brandonjgeo/GIS-Pro
/plugin install gis-pro@gis-pro
```

To install it by hand instead, copy `skills/gis-pro/` into `~/.claude/skills/` (all projects) or `.claude/skills/` inside one project.

### Claude (web, desktop and mobile)

1. Build `gis-pro.zip` with `python3 scripts/package_skill.py` (it needs only Python 3 and writes `dist/gis-pro.zip`).
2. Open **Plugins** in the sidebar, choose **Add**, then **Upload plugin**, and pick the zip. On older layouts this is **Customize > Skills > + > Create skill > Upload a skill**.
3. Code execution must be on: **Settings > Capabilities**.

### Gemini app

1. Open **Customize**, then **Skills**.
2. Choose **Create**, then **Upload**, and pick `gis-pro.zip` or `skills/gis-pro/SKILL.md`.
3. Review it and choose **Create**.

### ChatGPT

The original custom GPT is still in the GPT Store: [GIS Pro](https://chat.openai.com/g/g-rBNN9ZZSy-gis-pro).

## Try it

Some prompts to start with are in [examples/prompts.md](examples/prompts.md).

## Repository layout

```
skills/gis-pro/        The skill itself (SKILL.md)
.claude-plugin/        Claude Code marketplace listing for the skill
scripts/               Packaging and validation for the skill zip
examples/              Example prompts
docs/                  Desktop app architecture, roadmap and open decisions
engine/                Planned: Python geoprocessing engine and MCP server
app/                   Planned: desktop app shell and map interface
```

## Contributing

Contributions are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) for how to suggest changes to the skill or the app.

## License

GIS Pro is licensed under the [GNU General Public License v3.0](LICENSE). You can use, change and share it, including commercially, as long as anything you distribute that is based on it is also released under the GPL with its source code.

## Contact

For questions or feedback, contact [Brandon George](https://github.com/brandonjgeo).
