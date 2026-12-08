# RedRose · Widget and clock designs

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

**[Browse the expanded widget collection →](COLLECTION.md)** 54 more designs for
RedRose 1.0.4 (8): battery, activity, storage, notes, calendar, photos and combined
cards. The catalog now contains the maximum 60 entries supported by renderer 1.
Each addition includes an illustrative preview. Install up to 24 designs at once.

Contributors can run `python3 tools/validate.py` before publishing; see
[collection tooling](tools/README.md) for generation and preview details.

| Design | Preview |
| --- | --- |
| [Clear Battery](designs/clear-battery/design.json) | <img src="designs/clear-battery/preview.png" width="225" alt="Clear Battery preview"> |
| [Week Bars](designs/week-bars/design.json) | <img src="designs/week-bars/preview.png" width="225" alt="Week Bars preview"> |
| [Quiet Storage](designs/quiet-storage/design.json) | <img src="designs/quiet-storage/preview.png" width="225" alt="Quiet Storage preview"> |
| [Memory Frame](designs/memory-frame/design.json) | <img src="designs/memory-frame/preview.png" width="225" alt="Memory Frame preview"> |
| [Daily Note](designs/daily-note/design.json) | <img src="designs/daily-note/preview.png" width="225" alt="Daily Note preview"> |
| [Date Card](designs/date-card/design.json) | <img src="designs/date-card/preview.png" width="225" alt="Date Card preview"> |

## Clock styles · RedRose 1.0.4 and newer

Open **Settings → Appearance → Home/Lock screen clock → Browse GitHub clocks**,
or hold the dashboard clock to open the same picker. Select a design to save it
for that screen. A selected clock works offline after restart. Large clocks use
the existing confirmation before fading the dashboard widget area.

| Clock | Appearance | Size |
| --- | --- | --- |
| [Midnight Stack](designs/midnight-stack/design.json) | Bold rounded white numerals, stacked hours and minutes | Large |
| [Aurora Stack](designs/aurora-stack/design.json) | Light mint numerals, stacked hours and minutes | Large |
| [Editorial Time](designs/editorial-time/design.json) | Large italic serif, matching the current theme | Large |
| [Terminal Time](designs/terminal-time/design.json) | Spaced green monospace numerals | Small |
| [Amber Time](designs/amber-time/design.json) | Thin amber numerals with open spacing | Large |
| [Quiet Serif](designs/quiet-serif/design.json) | Compact serif numerals, matching the current theme | Small |

Clock documents use their own [clock format](FORMAT.md#clock-designs).
They live in `designs/<id>/design.json` on **main** and are discovered directly
from that directory. **Do not add clocks to `catalog.json`**, which is reserved
for dashboard widgets. Previews are rendered live by the app; no images or fonts
are downloaded. Each clock document is less than 1 KiB.

To add another clock, copy a clock folder, keep the folder name and JSON `id`
identical, adjust supported fields, and commit to main. Existing selections stay
saved; browse and select again to apply changes to a published clock. New clock
rendering features require an app update; these six use the shipped 1.0.4 reader.

## Floating Glass · requires a newer app build

[Floating Glass](designs/floating-glass/design.json) keeps the existing glass
clock's seven-segment numerals, highlights and soft glow, with **no background
panel, border, or full-panel backdrop blur**. Its image below has a transparent
background; the launcher wallpaper shows through behind the digits.

<img src="designs/floating-glass/preview.png" width="450" alt="Floating Glass: glass numerals without a background panel">

This design uses the new `glass` clock renderer. **The published 1.0.4 (8) app
cannot render it and safely skips it.** Renderer support is prepared in the app
source for the next build. The six font-based clocks above continue to work in
1.0.4. After installing a build with glass clock rendering, browse GitHub clocks
and select **Floating Glass**. No scripts, fonts or images are downloaded by the
app for this clock; the preview image is documentation only.

## Publish a new widget design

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

## License

This project is licensed under the [MIT License](LICENSE).
