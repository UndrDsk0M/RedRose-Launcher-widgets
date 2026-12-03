# RedRose Launcher · Widget catalog

Data-only designs for RedRose Launcher. The app downloads JSON and raster assets,
validates them, and caches installed designs for offline use. It never downloads
or executes widget code from this repository.

## Use in the app

Open **Add widget → Widget catalog**, install a design, then choose **Add to dashboard**.
Pull down to refresh the catalog. Installed designs work offline; **Update** applies
a newer design when you choose it. **Remove** deletes its downloaded design and
removes it from the dashboard, while your saved photos and note remain local.

Requires an app build with catalog renderer **1**. Older builds without the catalog
need a normal Play Store app update first.

## Starter designs

| Design | Preview |
| --- | --- |
| [Clear Battery](designs/clear-battery/design.json) | <img src="designs/clear-battery/preview.png" width="225" alt="Clear Battery preview"> |
| [Week Bars](designs/week-bars/design.json) | <img src="designs/week-bars/preview.png" width="225" alt="Week Bars preview"> |
| [Quiet Storage](designs/quiet-storage/design.json) | <img src="designs/quiet-storage/preview.png" width="225" alt="Quiet Storage preview"> |
| [Memory Frame](designs/memory-frame/design.json) | <img src="designs/memory-frame/preview.png" width="225" alt="Memory Frame preview"> |
| [Daily Note](designs/daily-note/design.json) | <img src="designs/daily-note/preview.png" width="225" alt="Daily Note preview"> |
| [Date Card](designs/date-card/design.json) | <img src="designs/date-card/preview.png" width="225" alt="Date Card preview"> |

## Publish a new design

1. Copy a starter `designs/<id>/design.json` into a new folder. Use a stable, unique
   lowercase ID such as `soft-battery`, and make its JSON `id` match.
2. Adjust the layout, colors and typography using [FORMAT.md](FORMAT.md).
3. Add a PNG/JPEG/WebP preview. Optional images go in `assets/` or the design folder.
4. Calculate SHA-256 for the JSON, preview, and each asset, for example:
   `sha256sum designs/soft-battery/design.json designs/soft-battery/preview.png`.
5. Add an entry to `catalog.json`. `design.path` and `preview.path` are relative to
   this repository; `sha256` values must match the committed file bytes exactly.
6. Commit all files to **main**. Refresh the catalog in RedRose.

For an update, retain the same ID, increase the integer `version`, update checksums,
and commit the changed files together. Installed versions remain usable until the
user chooses Update. Do not change a published ID to represent a different widget.

The app reads:
`https://raw.githubusercontent.com/UndrDsk0M/RedRose-Launcher-widgets/refs/heads/main/catalog.json`

## Limits

- Schema version: `1`; renderer version: `1`.
- Catalog: 60 entries, 128 KiB. Design JSON: 24 KiB.
- Layout: 48 nodes, depth 6, 8 children per row/column.
- Four raster assets per design, 2 MiB per image, 6 MiB per design.
- Images: maximum side 4096 pixels and maximum total area 8 megapixels.
- Preview: 512 KiB. Device caches: 24 installed designs / 32 MiB of designs,
  with a separate 12 MiB preview cache.
- No SVG, HTML, scripts, expressions, downloadable fonts, external URLs, or new
  device APIs. New rendering capabilities need an app update through Play.

Checksums detect incomplete or modified downloads; HTTPS and this fixed repository
are the trust boundary. The app rejects unknown fields and unsupported nodes.
Photos, notes and phone statistics are not sent to GitHub. GitHub receives ordinary
request metadata when users browse or download designs.

