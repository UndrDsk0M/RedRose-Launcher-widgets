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
