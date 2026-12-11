# Collection tooling

Run `python3 tools/validate.py` to check the entire widget catalog using Python
3.10+ and the standard library. This checks renderer-1 schema limits, references,
SHA-256 hashes, file budgets, and PNG dimensions. The app is the final validator.
The PNG-only image check deliberately fails for JPEG/WebP; extend it with a decoder
before publishing those supported formats.

`add_collection.py` records the 42 collection designs and generates their previews.
It requires Pillow (`python3 -m pip install Pillow`) and Liberation fonts under
`/usr/share/fonts/liberation/`. Run from any directory:

```sh
python3 tools/add_collection.py
python3 tools/validate.py
```

Only use this generator for this version-1 collection. It replaces these 42 IDs
with their original definitions and leaves the five starter entries untouched.
For a published update, edit the source definition, bump the catalog version and
regenerate hashes; do not reset an installed design's version to 1. Preview pixels
may differ across Pillow/font versions; always hash the exact committed output.

`preview.py` mirrors the supported flex slots for documentation illustrations.
It uses fictional sample readings, the empty photo placeholder and a dark backdrop;
it does not run Flutter, access phone data or claim pixel-exact app screenshots.
It covers the asset-free collection additions; it does not render raster assets
or backgrounds used by the starter designs. Actual wallpaper, glass compositing,
font metrics and chart history are supplied by the launcher.

The released reader accepts at most 60 catalog entries. Additions beyond that
need a separate, explicitly chosen catalog strategy or a future app release.
