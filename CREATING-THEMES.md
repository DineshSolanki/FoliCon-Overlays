# Creating FoliCon Themes — A Complete Guide

FoliCon features a composable, JSON-driven living theming engine. Community themes let you completely transform the look, feel, palette, materials, and artwork of the FoliCon application without writing a single line of C# or XAML.

---

## Table of Contents

- [How FoliCon Theming Works](#how-folicon-theming-works)
- [Quick Start](#quick-start)
- [Theme Directory Structure](#theme-directory-structure)
- [theme.json Complete Reference](#themejson-complete-reference)
  - [Metadata](#metadata)
  - [Color Palette (`colors`)](#color-palette-colors)
  - [Materials & Acrylic (`materials`)](#materials--acrylic-materials)
  - [Effects & Glows (`effects`)](#effects--glows-effects)
  - [Shapes & Corner Radii (`shapes`)](#shapes--corner-radii-shapes)
  - [Typography (`typography`)](#typography-typography)
  - [Custom Artwork & Assets (`assets`)](#custom-artwork--assets-assets)
- [Preview Image Specifications](#preview-image-specifications)
- [Packaging (`.folicontheme`)](#packaging-folicontheme)
- [Testing Locally in FoliCon](#testing-locally-in-folicon)
- [Deep Links](#deep-links)
- [Validation & Limits](#validation--limits)
- [Submitting Your Theme to the Community](#submitting-your-theme-to-the-community)

---

## How FoliCon Theming Works

FoliCon applies themes in three composable layers:

1. **Base Archetype (`baseTheme`)**: `"Dark"` or `"Light"`. Establishes base contrast, typography standards, and foundational control templates.
2. **Dynamic Tokens**: Tokenized palette brushes, material surfaces, blur/acrylic opacities, corner radii, and glow parameters defined in `theme.json`.
3. **Immersive Assets**: Full-window ambient backdrops, custom illustrated search mode cards, and icon badges.

When a theme is active, FoliCon swaps dynamic brushes and textures at runtime across all windows, dialogs, and controls.

---

## Quick Start

### 1. Create your theme folder

Create a new directory under `themes/` using your unique theme slug:

```
themes/my-neon-theme/
  theme.json
  preview.png
  backdrop.jpg          (optional)
  card_movie.png        (optional)
  card_tv.png           (optional)
  card_game.png         (optional)
  card_auto.png         (optional)
```

### 2. Write a minimal `theme.json`

```json
{
  "$schema": "../../schemas/theme-v1.json",
  "id": "my-neon-theme",
  "name": "My Neon Theme",
  "author": "YourGitHubUsername",
  "version": "1.0.0",
  "baseTheme": "Dark",
  "description": "High contrast electric neon palette for night owls.",
  "tags": ["Community", "Neon", "Cyberpunk"],
  "colors": {
    "background": "#0B0C10",
    "cardSurface": "#14161F",
    "elevatedSurface": "#1F2232",
    "primary": "#00FFA3",
    "primaryHover": "#33FFB5",
    "primaryPressed": "#00CC82",
    "accent": "#FF007F",
    "border": "#282B3E",
    "primaryText": "#FFFFFF",
    "secondaryText": "#A0A5BA",
    "thirdText": "#606478",
    "success": "#00FFA3",
    "warning": "#FFB800",
    "error": "#FF3366"
  }
}
```

---

## Theme Directory Structure

A complete theme folder looks like this:

| File | Status | Description |
|---|---|---|
| `theme.json` | **Required** | The JSON manifest defining metadata, tokens, and asset references. |
| `preview.png` | **Required** | 800×140 card preview image displayed in the FoliCon Theme Store and README. |
| `backdrop.jpg` / `.png` | *Optional* | Scenic ambient backdrop image displayed across the main window (1920×1080 recommended). |
| `card_movie.png` | *Optional* | Custom illustration for the Movie search mode card. |
| `card_tv.png` | *Optional* | Custom illustration for the TV Shows search mode card. |
| `card_game.png` | *Optional* | Custom illustration for the Games search mode card. |
| `card_auto.png` | *Optional* | Custom illustration for the Auto search mode card. |
| `<id>.folicontheme` | *Auto-generated* | Compressed ZIP package created automatically by CI. |

---

## theme.json Complete Reference

### Metadata

```json
{
  "$schema": "https://raw.githubusercontent.com/DineshSolanki/FoliCon-Overlays/main/schemas/theme-v1.json",
  "id": "emerald-abyssal",
  "name": "Emerald Abyssal",
  "author": "DineshSolanki",
  "version": "1.0.0",
  "baseTheme": "Dark",
  "minAppVersion": "5.3.1",
  "description": "Deep oceanic greens paired with calm emerald accents.",
  "tags": ["Nature", "Emerald", "Dark"]
}
```

- **`id`** *(string, required)*: Unique lowercase identifier using alphanumeric characters and hyphens. **Must match the folder name**.
- **`name`** *(string, required)*: Display name in FoliCon's theme picker.
- **`author`** *(string, required)*: Your GitHub username.
- **`version`** *(string, required)*: Semver formatted version (e.g. `1.0.0`).
- **`baseTheme`** *(string, required)*: `"Dark"` or `"Light"`.
- **`minAppVersion`** *(string)*: Minimum supported FoliCon version (`5.3.1` or higher).
- **`description`** *(string)*: Short summary of the theme aesthetic (max 200 characters).
- **`tags`** *(array of strings)*: Categories for filtering in the store.

---

### Color Palette (`colors`)

Every color is specified in standard hexadecimal format (`#RGB`, `#RRGGBB`, or `#AARRGGBB`).

```json
"colors": {
  "background": "#0D1117",
  "cardSurface": "#161B22",
  "elevatedSurface": "#21262D",
  "primary": "#238636",
  "primaryHover": "#2EA043",
  "primaryPressed": "#1B692A",
  "accent": "#58A6FF",
  "border": "#30363D",
  "primaryText": "#F0F6FC",
  "secondaryText": "#8B949E",
  "thirdText": "#6E7681",
  "success": "#3FB950",
  "warning": "#D29922",
  "error": "#F85149"
}
```

| Token | Description |
|---|---|
| `background` | Primary application window canvas color. |
| `cardSurface` | Background for standard cards, panels, and group sections. |
| `elevatedSurface` | Popups, dropdowns, hovered items, and elevated cards. |
| `primary` | Primary action button color (e.g. *Make Icons*), active tab indicator. |
| `primaryHover` | Primary button hover state. |
| `primaryPressed` | Primary button pressed/active state. |
| `accent` | Secondary highlights, focused ring borders, and badges. |
| `border` | Subtle dividing lines and card outlines. |
| `primaryText` | Main titles, button labels, and high-contrast text. |
| `secondaryText` | Subtitles, field labels, metadata descriptions. |
| `thirdText` | Disabled text, subtle hints, placeholder text. |
| `success` | Success notifications and completion checkmarks. |
| `warning` | Warning badges and alerts. |
| `error` | Failure indicators, destructive prompts. |

---

### Materials & Acrylic (`materials`)

Configures backdrop blur and acrylic transparency effects:

```json
"materials": {
  "acrylicTintColor": "#0D1117",
  "acrylicOpacity": 0.85,
  "noiseTextureOpacity": 0.02,
  "enableBlurBehind": true
}
```

- **`acrylicTintColor`** *(hex string)*: Color tint blended over window background.
- **`acrylicOpacity`** *(number, 0.0 – 1.0)*: Opacity of the tint layer.
- **`noiseTextureOpacity`** *(number, 0.0 – 0.1)*: Subtle film grain / noise intensity.
- **`enableBlurBehind`** *(boolean)*: Enables Windows 11 / 10 Mica and Acrylic blur behind the window.

---

### Effects & Glows (`effects`)

```json
"effects": {
  "glowPrimary": "#00FFA3",
  "glowIntensity": 0.35,
  "windowShadowColor": "#000000",
  "windowShadowBlur": 24.0
}
```

- **`glowPrimary`** *(hex string)*: Accent glow color applied around interactive call-to-actions and active states.
- **`glowIntensity`** *(number, 0.0 – 1.0)*: Intensity multiplier for glow shaders.
- **`windowShadowColor`** *(hex string)*: Drop shadow color around floating windows and flyouts.
- **`windowShadowBlur`** *(number)*: Radius of the window drop shadow.

---

### Shapes & Corner Radii (`shapes`)

Control curvature across all FoliCon UI elements:

```json
"shapes": {
  "windowCornerRadius": 10.0,
  "cardCornerRadius": 8.0,
  "buttonCornerRadius": 6.0,
  "badgeCornerRadius": 12.0
}
```

---

### Typography (`typography`)

```json
"typography": {
  "fontFamily": "Segoe UI Variable Display, Segoe UI, sans-serif",
  "scaleFactor": 1.0
}
```

---

### Custom Artwork & Assets (`assets`)

Reference relative image files bundled in your theme folder:

```json
"assets": {
  "backdrop": "backdrop.jpg",
  "modeCards": {
    "movie": "card_movie.png",
    "tv": "card_tv.png",
    "game": "card_game.png",
    "auto": "card_auto.png"
  }
}
```

> [!NOTE]
> All asset paths are relative to the theme folder. Keep filenames lowercase and avoid special characters.

---

## Preview Image Specifications

The `preview.png` is displayed in FoliCon's in-app Theme Store and the repository gallery:

- **Dimensions**: `800 × 140` pixels (or 16:9 ratio, min 400×200).
- **Format**: PNG only.
- **Size Limit**: Maximum 2 MB.
- **Visual**: Showcase your palette, button styling, and background artwork clearly.

---

## Packaging (`.folicontheme`)

A `.folicontheme` file is a standard ZIP archive containing:
1. `theme.json` at the root of the archive.
2. All referenced image assets (`preview.png`, `backdrop.jpg`, etc.) placed at the root or relative to `theme.json`.

```
my-neon-theme.folicontheme
├── theme.json
├── preview.png
├── backdrop.jpg
├── card_movie.png
├── card_tv.png
├── card_game.png
└── card_auto.png
```

> [!TIP]
> You do **not** need to manually zip your theme when submitting a Pull Request! The GitHub Actions pipeline in this repository automatically packages your files into `.folicontheme`, verifies package integrity, and calculates SHA256 checksums upon merge.

---

## Testing Locally in FoliCon

You can test your theme locally before submitting:

1. Open File Explorer and navigate to:
   ```
   %AppData%\FoliCon\Themes\
   ```
2. Create a folder matching your theme `id` (e.g. `my-neon-theme`).
3. Copy your `theme.json`, `preview.png`, and assets into that folder.
4. Launch **FoliCon**.
5. Click **Theme** in the top navigation bar or go to **Settings → Themes**.
6. Select your theme from the dropdown — changes apply instantly!

---

## Deep Links

FoliCon supports one-click deep link installations:

```
folicon://theme/install?id=<theme-id>
```

When clicked, FoliCon opens the Theme Store, downloads the specified `.folicontheme` package from this repository, verifies its SHA256 checksum, and applies it immediately.

---

## Validation & Limits

Every submitted theme must pass automated continuous integration:

- **Package Size**: Maximum **10 MB** (10,485,760 bytes) uncompressed total.
- **Preview Image**: Max **2 MB**, valid PNG.
- **Schema Validation**: Must conform strictly to [`schemas/theme-v1.json`](schemas/theme-v1.json).
- **Author Identity**: `author` in `theme.json` must match your GitHub username.
- **Content Moderation**: Free of obscene, profane, or NSFW names and descriptions.

---

## Submitting Your Theme to the Community

1. **Fork** this repository: [`DineshSolanki/FoliCon-Overlays`](https://github.com/DineshSolanki/FoliCon-Overlays).
2. Create a branch: `git checkout -b theme/my-neon-theme`.
3. Add your folder under `themes/my-neon-theme/`.
4. Commit your changes and push to your fork.
5. Open a **Pull Request** against `main`.
6. Our automated PR validator will check your schema, sizes, and palette. Once approved and merged, GitHub Actions will automatically generate the download package, compute checksums, update the store catalog, and publish your theme to all FoliCon users worldwide!
