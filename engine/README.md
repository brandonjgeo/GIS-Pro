# Engine (planned)

The Python geoprocessing engine for GIS Pro desktop. It runs as a sidecar process next to the app and also as a standalone MCP server.

Planned contents, see [docs/architecture.md](../docs/architecture.md#engine) and Phase 1 of [docs/roadmap.md](../docs/roadmap.md):

```
engine/
  pyproject.toml / pixi.toml   environment with GDAL, PROJ, GeoPandas, Rasterio, DuckDB
  src/gispro_engine/
    tools/        geoprocessing tools, one module per family
    registry.py   tool definitions with JSON Schema parameters
    jobs.py       background jobs with progress and cancel
    history.py    log of every run as reproducible Python
    rpc.py        JSON-RPC server for the desktop app
    mcp.py        MCP server for AI clients
  tests/
```

Nothing is implemented yet.
