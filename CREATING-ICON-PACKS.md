# Creating FoliCon Icon Packs

Open **Store → Icon Packs** to find packs or choose **Download for offline use**. In the main window, select **Icon Packs** in **Search Mode**, choose a parent folder, and click **Make Icons**. FoliCon searches the child-folder names. It can apply unique exact matches automatically, or show candidates in Search Results for review.

To contribute, submit a JSON file under `icon-packs/definitions/` using [Custom Fluent Folder Icons](icon-packs/definitions/custom-fluent-folder-icons.json) as the example. The file name must match the lowercase pack ID. The source specifies a public GitHub repository, a branch, an SVG directory, and paths to its license and credits. Use artwork whose license permits downloading and conversion. An optional filename prefix is removed from the displayed names.

Store CI validates the source and generates the lightweight Store catalog. The catalog includes a last verified file listing as a fallback when GitHub limits directory requests. FoliCon resolves the current source revision once per batch, downloads artwork as needed, and converts SVGs into complete Windows folder icons locally. **Download for offline use** saves one revision with its original SVGs, credits, and license. **Update offline copy** refreshes it from upstream.

Run `node scripts/icon-packs/generate.cjs` from the Store root to validate the definitions and regenerate the catalog locally. Pass `--gh` to use an authenticated GitHub CLI session.
