# Format · renderer 1

The app is the final validator. JSON must contain data only.

## Catalog

```json
{"schemaVersion":1,"designs":[{
  "id":"example","name":"Example","description":"A short description",
  "version":1,"minRenderer":1,
  "design":{"path":"designs/example/design.json","sha256":"<64 lowercase hex digits>"},
  "preview":{"path":"designs/example/preview.png","sha256":"<64 lowercase hex digits>"}
}]}
```

`preview` is optional. The other entry fields are required. Names have at most 64
characters, descriptions 160. IDs start with a lowercase letter and use lowercase
letters, digits and hyphens only. Versions are positive integers.

## Design document

Required: `schemaVersion: 1`, matching `id`, `sources`, `style`, `layout`.
Optional: `assets` and `background`. Unknown keys are rejected.

`sources` is a unique list drawn from `photos`, `battery`, `activity`, `storage`,
`calendar`, and `note`. Declare every source used by bindings, charts and actions.
Usage Access remains optional. The activity design shows an enable action when needed.

### Style

- `primary`, `secondary`, `accent`: `#RRGGBB` or `#AARRGGBB`.
- `fontFamily`: `system`, `serif`, or `mono` (fonts bundled in the app).
- `fontWeight`: 300, 400, 500, 600, or 700.
- `padding`: 0–28; `radius`: 12–36; `blur`: 0–24; `opacity`: 0–0.25.

All style fields are optional. Default material is neutral frosted glass.

### Layout nodes

Each row/column divides its available space between children according to their
integer `flex` weights (1–8, default 1). The widget has the dashboard's fixed card
size, so use relative slots and avoid dense layouts.

- `row`, `column`: `children` (1–8 nodes).
- `text`: either literal `text` (maximum 160 characters) or `binding`. Optional
  `size` (8–56), `weight`, `color` (color token or hex), `align` (`left`, `center`, `right`).
- `spacer`: empty space, with optional `flex`.
- `chart`: `source` is `battery` or `activity`.
- `ring`: `source` is `storage`; shows the actual used percentage.
- `image`: `asset` names a declared raster asset, or `source: "photos"` uses the
  current local Photo Memory. Optional `action: "photos"` opens photo management.

Actions on any node are limited to `refresh`, `photos`, `note`, and `calendar`.
Editing and external actions require an unlocked phone. No arbitrary intent, URL,
method name, script, or permission can be supplied by JSON.

Bindings:

| Binding | Source |
| --- | --- |
| `battery.level`, `battery.status` | battery |
| `storage.free`, `storage.total`, `storage.used` | storage |
| `activity.today` | activity |
| `note.text` | note |
| `date.label`, `date.day` | calendar |

### Raster assets

```json
"assets":{"mist":{"path":"assets/mist.png","sha256":"<64 lowercase hex digits>"}},
"background":"mist"
```

Asset IDs use the same slug format as design IDs. Only PNG/JPEG/WebP are accepted.
Paths cannot contain empty segments, dot-prefixed segments, percent escapes,
absolute paths, query strings or URLs. Images and previews are checked for size,
dimensions and checksum before use. No downloaded content is executable.

## Clock designs

Clock designs are separate from the widget renderer above. Supported by RedRose
1.0.4 and newer, they are discovered from `designs/<id>/design.json` on main.
Do not add them to the widget `catalog.json`. Required fields:

```json
{
  "schemaVersion": 1,
  "type": "clock",
  "id": "quiet-serif",
  "name": "Quiet Serif",
  "fontFamily": "serif",
  "fontSize": 52,
  "fontWeight": 400,
  "letterSpacing": 1,
  "layout": "inline",
  "large": false
}
```

The ID must match the folder: a lowercase letter followed by lowercase letters,
digits or hyphens, at most 64 characters. Name must be nonempty, at most 64
characters. Unknown clock fields are rejected.

| Optional field | Values | Default |
| --- | --- | --- |
| fontFamily | system, rounded, serif, mono | system |
| fontSize | 24–96 | 54 |
| fontWeight | integer 300, 400, 500, 600, 700, 800, 900 | 400 |
| italic | boolean | false |
| letterSpacing | -6–12 | -2 |
| color | #RRGGBB | current theme text |
| layout | inline, stacked | inline |
| large | boolean | false |

Use `large: true` for large or stacked clocks so the app reserves dashboard space.
The launcher supplies live 24-hour time. Fonts are bundled or system fonts.
Clock documents contain only these fields: no `sources`, `style`, `layout` node
trees, assets, images, scripts, expressions, downloadable fonts, or URLs. The
`layout` value for a clock is the string `inline` or `stacked`.

Clock directory loading is explicit, limited to 128 entries / 256 KiB, and uses
four concurrent downloads with a 15-second limit per request. Each design is
limited to 24 KiB. Selecting a clock stores its validated document separately for
home and lock screens, so it works offline after restart. Unselected clocks are
fetched again on demand. Browsing again and selecting an updated design applies
the update; existing saved selections are not silently changed.

### Glass clock renderer · newer app builds

The glass renderer is not supported by the 1.0.4 reader. Older builds skip this
clock document and keep the compatible font-based designs available.

```json
{
  "schemaVersion": 1,
  "type": "clock",
  "id": "floating-glass",
  "name": "Floating Glass",
  "renderer": "glass",
  "background": false,
  "large": true
}
```

`renderer` defaults to `text` for the six 1.0.4 designs. New builds also accept
`glass`, using the glass clock drawing code shipped inside the app.
For `glass`, `background` is an optional boolean (default true). Setting it false
removes the background panel, its border and full-panel backdrop blur while
preserving the translucent segmented digits and their highlights/glow.
Glass clocks always reserve the large-clock area and use the normal confirmation.

Glass documents allow only `schemaVersion`, `type`, `id`, `name`, `renderer`,
`background`, and `large`. Text typography/layout/color fields are not accepted
for glass clocks. `background` is not accepted for text clocks. Unknown renderers
or fields are rejected. The renderer cannot download or execute code.

## First-page tools (renderer 2)

Declare a root layout with exactly three fields: `{"type":"tool","tool":"mini-calendar","variant":"b"}`. The collection index lists the published titles; tool identifiers are lowercase with hyphen-separated words. The three variants are `a`, `b` and `c`. Set the catalog entry's `minRenderer` to 2. Each tool's data and interactions are provided by the installed launcher. Existing renderer-1 layouts keep their original format.
