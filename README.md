# FoliCon Store

Official community catalog for [FoliCon](https://github.com/DineshSolanki/FoliCon) — the ultimate media folder icon generator for Windows.

This repository powers the **Overlays**, **Themes**, and **Connectors** tabs in the FoliCon Store. Browse and install community packages in the app.

---

## 🎨 Themes Gallery

Immersive living themes featuring custom palettes, mica/acrylic blur effects, ambient backdrops, and card artwork. Auto-generated from [`themes/catalog.json`](themes/catalog.json).

<!-- THEME_GALLERY:START -->
| Preview | Theme | Author | Version | Base Theme | Tags |
|---|---|---|---|---|---|
| <img src="https://raw.githubusercontent.com/DineshSolanki/FoliCon-Overlays/main/themes/cinema-35mm/preview.png" width="160" alt="Cinema 35mm"> | **Cinema 35mm** | FoliCon Team | 1.0.0 | Dark | Community, Cinematic, Warm |
| <img src="https://raw.githubusercontent.com/DineshSolanki/FoliCon-Overlays/main/themes/corporate/preview.png" width="160" alt="Corporate Modern"> | **Corporate Modern** | FoliCon Team | 1.0.0 | Dark | Community, Minimal, Productivity |
| <img src="https://raw.githubusercontent.com/DineshSolanki/FoliCon-Overlays/main/themes/crimson-noir/preview.png" width="160" alt="Crimson Noir"> | **Crimson Noir** | FoliCon Community | 1.0.0 | Dark | Community, Noir, Crimson |
| <img src="https://raw.githubusercontent.com/DineshSolanki/FoliCon-Overlays/main/themes/love/preview.png" width="160" alt="Love"> | **Love** | FoliCon Team | 1.0.0 | Dark | Community, Romantic, Neon, Love, Living |
| <img src="https://raw.githubusercontent.com/DineshSolanki/FoliCon-Overlays/main/themes/mica-dark-obsidian/preview.png" width="160" alt="Mica Dark Obsidian"> | **Mica Dark Obsidian** | FoliCon Team | 1.0.0 | Dark | Community, Obsidian, Amethyst |
| <img src="https://raw.githubusercontent.com/DineshSolanki/FoliCon-Overlays/main/themes/nordic-pine/preview.png" width="160" alt="Nordic Pine"> | **Nordic Pine** | FoliCon Team | 1.0.0 | Dark | Community, Nature, Calm |
| <img src="https://raw.githubusercontent.com/DineshSolanki/FoliCon-Overlays/main/themes/tokyo-neon/preview.png" width="160" alt="Tokyo Neon"> | **Tokyo Neon** | FoliCon Team | 1.0.0 | Dark | Community, Cyberpunk, Neon |
<!-- THEME_GALLERY:END -->

---

## 🖼️ Overlays Gallery

Custom poster icon frames, mockup jewel cases, rating badges, and layer compositions. Auto-generated from [`catalog.json`](catalog.json).

<!-- OVERLAY_GALLERY:START -->
| Preview | Overlay | Author | Version | Tags |
|---|---|---|---|---|
| <img src="https://raw.githubusercontent.com/DineshSolanki/FoliCon-Overlays/main/overlays/doraemon-dream-pocket/preview.png" width="80" alt="Doraemon Dream Pocket"> | **Doraemon Dream Pocket** | [DineshSolanki](https://github.com/DineshSolanki) | 1.0.0 | doraemon, pocket, custom |
<!-- OVERLAY_GALLERY:END -->

---

## 🚀 Creating & Contributing

Contribute an overlay, theme, or connector using JSON. Connectors add searchable media providers and cover art to Poster mode.

### 🎨 Creating a Theme
**📖 Read the full guide: [Creating FoliCon Themes](CREATING-THEMES.md)**

1. Fork this repository.
2. Create a folder under `themes/<theme-id>/`.
3. Add your `theme.json` ([Schema](schemas/theme-v1.json)) and an 800×140 `preview.png`.
4. Optionally bundle a scenic 1080p `backdrop.jpg` and mode card artwork.
5. Submit a Pull Request.

### 🖼️ Creating an Overlay
**📖 Read the full guide: [Creating FoliCon Overlays](CREATING-OVERLAYS.md)**

1. Fork this repository.
2. Create a folder under `overlays/<overlay-id>/`.
3. Add your `overlay.json` ([Schema](schemas/overlay-schema.json)), `manifest.json`, and `preview.png`.
4. Include any PNG frame/glass layers.
5. Submit a Pull Request.

---

### Creating a Connector

Read the [connector authoring guide](CREATING-CONNECTORS.md) and browse the [published connectors](connectors/catalog.json). Start with an existing package and test your definition in FoliCon. Submit the versioned JSON package and its `manifest.json` together.

---

## 🔗 Deep Link Installation

FoliCon supports one-click install deep links:

- **Theme installation**: `folicon://theme/install?id=<theme-id>`
- **Overlay installation**: `folicon://overlay/install?id=<overlay-id>`
- **Connector installation**: `folicon://connector/install?id=<connector-id>`

---

## 🛡️ Validation & Submission Limits

All Pull Requests run automated GitHub Actions validation:

| Requirement | Overlays | Themes |
|---|---|---|
| **Max Image Size** | 2 MB per image | 2 MB per image |
| **Max Package Size** | 5 MB total | 10 MB total (10,485,760 bytes) |
| **Preview Size** | 256×256 PNG | 800×140 PNG |
| **Schema Validation** | `schemas/overlay-schema.json` | `schemas/theme-v1.json` |
| **Author Check** | Must match PR GitHub username | Must match PR GitHub username |
| **Content Moderation** | Automated NSFW/profanity filter | Automated NSFW/profanity filter |

---

Connector pull requests run a separate check for the [connector schema](schemas/connector.schema.json), package size, manifest compatibility fields, author credits, and changes to existing published versions. Use [the local validator](CREATING-CONNECTORS.md#submit-a-package) before opening a PR.

---

## Catalogs

- [`catalog.json`](catalog.json) (Root): Overlays catalog consumed by FoliCon's Overlay Manager.
- [`themes/catalog.json`](themes/catalog.json): Themes catalog consumed by FoliCon's Theme Engine.

GitHub Actions regenerates the overlay and theme catalogs and README galleries when those packages change on `main`.

- [Connector catalog](connectors/catalog.json) lists the active packages, minimum FoliCon versions, author credits, and descriptions shown in the Store.

GitHub Actions generates the connector catalog after a change reaches `main`. Each package’s `manifest.json` selects the active version and supplies the author and description. The catalog records the SHA-256 digest of the selected package. Submit changes to the source package and manifest.

---

## 📄 License

By contributing, you agree that your overlays, themes, and connector definitions will be distributed under the same open-source license as FoliCon.

## Icon Packs

Install complete folder icons from the FoliCon Store. See [Creating Icon Packs](CREATING-ICON-PACKS.md) to contribute a pack.
