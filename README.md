# GIS Pro

GIS Pro is a GIS expert assistant for ArcGIS, QGIS, Python, GDAL, PostGIS and spatial analysis. It started as a custom GPT and now ships as an open **Agent Skill** (`SKILL.md`) that works in Claude, Claude Code, the Gemini app and other tools that read the skill format.

## What the skill does

- **GIS guidance:** step-by-step help from basic mapping to advanced spatial analysis.
- **Code help:** writes, explains, debugs and speeds up Python (ArcPy, PyQGIS, GDAL, GeoPandas) and SQL (PostGIS).
- **Problem solving:** asks clarifying questions when a request is ambiguous, then demonstrates the answer in code.
- **Best practices:** version compatibility, error handling, testing, PEP 8 formatting and documented scripts.

The full instructions are in [skills/gis-pro/SKILL.md](skills/gis-pro/SKILL.md).

## Install the skill

### Claude Code

Copy `skills/gis-pro/` into `~/.claude/skills/` (all projects) or `.claude/skills/` inside one project.

### Claude (web, desktop and mobile)

1. Make `gis-pro.zip`: zip the `skills/gis-pro` folder, so the zip holds a `gis-pro` folder with `SKILL.md` inside.
2. Open **Plugins** in the sidebar, choose **Add**, then **Upload plugin**, and pick the zip. On older layouts this is **Customize > Skills > + > Create skill > Upload a skill**.
3. Code execution must be on: **Settings > Capabilities**.

### Gemini app

1. Open **Customize**, then **Skills**.
2. Choose **Create**, then **Upload**, and pick `gis-pro.zip` or `skills/gis-pro/SKILL.md`.
3. Review it and choose **Create**.

### ChatGPT

The original custom GPT is still in the GPT Store: [GIS Pro](https://chat.openai.com/g/g-rBNN9ZZSy-gis-pro).

## Repository layout

```
skills/gis-pro/        The skill itself (SKILL.md)
```

## Contributing

Contributions are welcome: open an issue or a pull request to suggest changes to the skill.

## License

GIS Pro is licensed under the [MIT License](LICENSE). You can use, change and share it, including commercially, as long as you keep the copyright and license notice.

## Contact

For questions or feedback, contact [Brandon George](https://github.com/brandonjgeo).
