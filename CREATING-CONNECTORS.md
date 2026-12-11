# Creating FoliCon Connectors

Connectors teach FoliCon how to search a public metadata provider and turn its results into folder artwork. A connector is a declarative JSON file. FoliCon manages requests, credentials, search results, and the artwork picker.

## Choose a reference package

| Connector | Features illustrated |
|---|---|
| [Open Library](connectors/packages/open-library/1.0.0.json) | Public REST API, book search, paging, lookup by work ID, and cover IDs |
| [Comic Vine](connectors/packages/comic-vine/1.0.0.json) | API-key binding, offset paging, Find options, title patterns, and issue variants |
| [AniList](connectors/packages/anilist/1.0.0.json) | Read-only GraphQL, Anime and Manga routes, and YouTube trailers |
| [MangaDex](connectors/packages/mangadex/1.0.0.json) | Relationship-based cover mapping and original-size artwork previews |

Use the [connector JSON schema](schemas/connector.schema.json) in your editor. It is a snapshot of the FoliCon app schema. Use a FoliCon build that supports the fields in your package when testing.

## Build the definition

1. Copy a reference package and set a unique lowercase, hyphenated `id`, a `displayName`, and `version` to `1.0.0` for a new connector. Use a shared media-kind ID such as `manga` or `book` when the providers serve the same workflow. FoliCon groups connectors that share a media kind in its provider picker.
2. Set `apiOrigin` to the public HTTPS API origin and list image origins under `artworkOrigins`. Set `auth` to `{"type":"none"}` for an anonymous API. For a provider key, describe the header or query placement as in Comic Vine and enter your key through **Settings → Connector credentials**. Keep keys and tokens out of packages, examples, and screenshots.
3. Define `operations.search` and `operations.lookupById`. Search maps a results array through `itemsPointer`. Lookup returns the single record for the saved provider ID, optionally selected by `resultPointer`. Map both responses to the same stable item ID and the title needed in Search Results. Use `operationsByKind` for media kinds that need different operations.
4. Map cover art and optional metadata. Use `posterUrl` for image URLs already present in a response, or `poster` to build URLs from provider data. An optional `poster.original` template supplies the file for **Preview Full Size**. A lookup can also provide a synopsis, a YouTube trailer, or alternate artwork when the API exposes it.
5. Enable pagination if the API supports it. Declare the page or offset parameter and page size. Use `totalPointer` or `nextPagePointer` when the provider supplies the information. AniList shows how a named, read-only GraphQL query can use title, ID, and paging variables.

For REST lookups, put `{id}` in the relative lookup path. JSON Pointers such as `/data/results` select fields, and numeric segments select array elements. A literal slash in a key uses `~1` and a literal tilde uses `~0`. Review the provider’s usage and attribution requirements before submitting.

## Test locally in FoliCon

Copy the package to `%LocalAppData%\FoliCon\Connectors\<connector-id>\connector.json` and restart FoliCon. Use a disposable media folder and select the new media type in **Poster** mode. If FoliCon already has a Store installation for that same ID, use a test profile or remove the Store installation during testing so FoliCon loads your local definition.

Check a title with a known result, an unmatched title, cover preview and selection, and icon generation. Reprocess the generated test folder with **Include Already Processed** enabled to verify saved-ID lookup. If the connector supports paging, scroll to load another page. Also exercise any trailer, alternate artwork, or Find options you added. For a key-based API, check the configuration prompt before adding your own key.

## Submit a package

1. Add the manifest as `connectors/packages/<id>/<version>.json`. Save it as UTF-8 without a BOM, with LF line endings. A package can be up to 64 KiB.
2. Add or update `connectors/packages/<id>/manifest.json`. It selects the active package version and supplies the Store card’s author and description. Set the first `minimumAppVersion` that supports your package fields. Add `maximumAppVersion` only when there is a known upper compatibility bound.

   ```json
   {
     "version": "1.0.0",
     "minimumAppVersion": "5.4.2",
     "author": "Your GitHub username",
     "description": "A short explanation of what this connector finds."
   }
   ```

3. Run the commands below from the repository root with Python 3.12. Submit the manifest and the versioned package in your pull request.

```sh
python -m pip install jsonschema==4.25.1
python scripts/validate-connectors.py
```

Open a pull request with the provider’s API documentation, the app build you tested, and the media kinds and workflows you verified. Include a screenshot when it helps reviewers reproduce a UI result. The connector validation workflow checks the manifests, selected packages, compatibility fields, and published package immutability. Reviewers also check provider terms and the public API and artwork origins.

## Publish or update a connector

The Store reads one catalog from `main`. After a connector change merges, GitHub Actions generates and commits [catalog.json](connectors/catalog.json) from the manifests and packages. It includes the author credit, description, and exact package digest. You can preview the generated catalog locally with `python scripts/validate-connectors.py --write`.

For an update, add a new versioned file and set that version in `manifest.json`. A published file keeps its original bytes because its URL and checksum identify it. Keep the connector ID and saved provider item IDs stable. To list an earlier package in the Store, set the manifest back to its existing version. An already-installed newer version can use FoliCon’s **Roll Back** control if the previous version is available locally.

Use `folicon://connector/install?id=<connector-id>` for an install link after the package appears in the Store. Check the link with a compatible FoliCon build.

When the app schema gains connector fields, refresh [the Store schema](schemas/connector.schema.json) from the matching FoliCon source and record the app version in the connector’s `manifest.json`.
