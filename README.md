# FoliCon Overlays & Themes

Official community catalog for [FoliCon](https://github.com/DineshSolanki/FoliCon) — the ultimate media folder icon generator for Windows.

This repository powers FoliCon's in-app **Overlay Store** and **Theme Store**, allowing users to browse, preview, and install community creations with a single click.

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

Anyone can design and contribute overlays and themes! Everything is JSON-driven with zero C# code required.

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

## 🔗 Deep Link Installation

FoliCon supports one-click install deep links:

- **Theme installation**: `folicon://theme/install?id=<theme-id>`
- **Overlay installation**: `folicon://overlay/install?id=<overlay-id>`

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

## 🔄 Auto-generated Catalogs

- [`catalog.json`](catalog.json) (Root): Overlays catalog consumed by FoliCon's Overlay Manager.
- [`themes/catalog.json`](themes/catalog.json): Themes catalog consumed by FoliCon's Theme Engine.

Both catalogs, checksums, package bundles, and README galleries are regenerated automatically by GitHub Actions on every push to `main`. **Do not edit catalogs manually.**

---

## 📄 License

By contributing, you agree that your overlays and themes will be distributed under the same open-source license as FoliCon.
