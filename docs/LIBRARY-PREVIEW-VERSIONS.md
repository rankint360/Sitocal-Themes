# Painted preview versions

The gallery stores fully painted homepage snapshots in pages/previews/. Its index.json binds each snapshot to a theme release version. A newer deployment ZIP automatically uses its own bundled assets/preview.jpg until a matching painted snapshot is provided. This prevents a previous release's central snapshot from hiding a future theme update.

Snapshot URLs include their image content hash. Builder preview metadata bypasses stale browser caches, and each Builder image URL includes its theme version and snapshot revision. Historical theme packages remain unchanged.
