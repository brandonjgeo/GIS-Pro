# Desktop app (planned)

The GIS Pro desktop shell: a Tauri 2 app with a TypeScript and React interface and MapLibre GL JS maps. It starts the [engine](../engine/README.md) as a sidecar process.

Planned contents, see [docs/architecture.md](../docs/architecture.md#desktop-shell) and Phase 2 of [docs/roadmap.md](../docs/roadmap.md):

```
app/
  src/            React interface: map view, layers, attribute table, tool dialogs, assistant panel
  src-tauri/      Rust shell: windows, menus, file access, engine sidecar
  package.json
```

Nothing is implemented yet.
