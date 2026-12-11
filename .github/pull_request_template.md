## Submission Type

- [ ] **Overlay** (in `overlays/<overlay-id>/`)
- [ ] **Theme** (in `themes/<theme-id>/`)
- [ ] **Connector** (in `connectors/packages/<connector-id>/<version>.json`)

---

## Author Checklist

- [ ] Folder name matches the `id` field in the manifest / JSON file.
- [ ] For themes and overlays, the `author` in JSON files matches my GitHub username.
- [ ] This is my own original creation, or I am the repository owner updating an existing entry.
- [ ] All assets and text contain no obscene, offensive, or NSFW content.
- [ ] I tested the creation locally in FoliCon before submitting.

### For Themes:
- [ ] Total theme assets size is under **10 MB** (FoliCon limit).
- [ ] Includes `preview.png` (800×140 recommended, under 2 MB).
- [ ] `baseTheme` is specified as `"Dark"` or `"Light"`.
- [ ] All hex colors conform to valid `#RRGGBB` or `#AARRGGBB` format.

### For Overlays:
- [ ] Total overlay package size is under **5 MB**.
- [ ] Includes `preview.png` (256×256 PNG).
- [ ] Both `overlay.json` and `manifest.json` are present with matching IDs and author.

---

### For Connectors

- [ ] Added or updated the connector’s `manifest.json` and ran `python scripts/validate-connectors.py`.
- [ ] Added a link to the provider API documentation and checked its usage and attribution requirements.
- [ ] Declared public HTTPS origins and kept credentials out of the package.
- [ ] Verified search, cover selection, and saved-ID lookup on a compatible FoliCon build.

## Screenshots / Previews

Please attach screenshots showing the overlay or theme in action:

- [ ] Screenshot 1: Overview / in FoliCon interface
- [ ] Screenshot 2: Active appearance or detail view

---

## Description

For a theme or overlay, describe the design choices. For a connector, include the FoliCon build, media kinds, and test cases.
