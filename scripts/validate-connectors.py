"""Validate connector manifests and generate the Store catalog."""

import argparse
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

from jsonschema import Draft202012Validator
from jsonschema.exceptions import SchemaError

ROOT = Path(__file__).resolve().parents[1]
CONNECTORS = ROOT / "connectors"
PACKAGES = CONNECTORS / "packages"
VERSION = re.compile(r"(?:0|[1-9][0-9]*)(?:\.(?:0|[1-9][0-9]*)){2}")
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
PACKAGE_LIMIT = 64 * 1024
MANIFEST_FIELDS = {"version", "minimumAppVersion", "author", "description"}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, f"duplicate JSON property {key!r}")
        result[key] = value
    return result


def read_json(path, data=None):
    try:
        payload = path.read_bytes() if data is None else data
        return json.loads(payload.decode("utf-8"), object_pairs_hook=unique_object)
    except (OSError, ValueError) as exc:
        raise ValueError(f"{path.relative_to(ROOT)}: {exc}") from exc


def version_tuple(value, field):
    require(isinstance(value, str) and VERSION.fullmatch(value), f"{field}: expected a three-part version")
    return tuple(map(int, value.split(".")))


def load_connector(folder, schema):
    connector_id = folder.name
    require(len(connector_id) <= 64 and SLUG.fullmatch(connector_id) and folder.resolve() == folder,
            f"{folder.relative_to(ROOT)}: invalid package directory")
    manifest_path = folder / "manifest.json"
    require(not manifest_path.is_symlink(), f"{connector_id}: manifest must be a regular file")
    manifest = read_json(manifest_path)
    require(isinstance(manifest, dict) and MANIFEST_FIELDS <= set(manifest) <= MANIFEST_FIELDS | {"maximumAppVersion"},
            f"{connector_id}: invalid Store manifest fields")
    version = manifest["version"]
    version_tuple(version, f"{connector_id}.version")
    minimum = version_tuple(manifest["minimumAppVersion"], f"{connector_id}.minimumAppVersion")
    if "maximumAppVersion" in manifest:
        maximum = version_tuple(manifest["maximumAppVersion"], f"{connector_id}.maximumAppVersion")
        require(minimum <= maximum, f"{connector_id}: maximum app version precedes minimum")
    for field, limit in (("author", 80), ("description", 500)):
        value = manifest[field]
        require(isinstance(value, str) and value.strip() and len(value) <= limit
                and not any(ord(char) < 32 or 127 <= ord(char) <= 159 for char in value),
                f"{connector_id}.{field}: expected nonblank text up to {limit} characters")

    path = folder / f"{version}.json"
    relative = path.relative_to(CONNECTORS).as_posix()
    require(not path.is_symlink() and path.is_file(), f"{relative}: versioned package not found")
    data = path.read_bytes()
    require(len(data) <= PACKAGE_LIMIT and b"\r" not in data,
            f"{relative}: packages must use LF line endings and fit in 64 KiB")
    package = read_json(path, data)
    error = next(schema.iter_errors(package), None)
    if error is not None:
        location = "/".join(map(str, error.absolute_path))
        raise ValueError(f"{relative} {location}: {error.message}")
    require(package["id"] == connector_id and package["version"] == version,
            f"{relative}: package ID and version must match the folder and manifest")
    kinds = [kind["id"] for kind in package["mediaKinds"]]
    require(len(kinds) == len(set(kinds)), f"{relative}: duplicate media kind")

    entry = {
        "id": connector_id,
        "displayName": package["displayName"],
        "author": manifest["author"],
        "description": manifest["description"],
        "mediaKinds": kinds,
        "version": version,
        "minimumAppVersion": manifest["minimumAppVersion"],
        "packageUrl": relative,
        "sha256": hashlib.sha256(data).hexdigest(),
    }
    if "maximumAppVersion" in manifest:
        entry["maximumAppVersion"] = manifest["maximumAppVersion"]
    return entry


def check_published_packages(base_ref):
    changes = subprocess.check_output(
        ["git", "diff", "--name-only", "--diff-filter=MT", "--no-renames", base_ref, "--", "connectors/packages/"],
        cwd=ROOT,
        text=True,
    ).splitlines()
    changes = [path for path in changes if VERSION.fullmatch(Path(path).stem)]
    require(not changes, "Existing package versions are immutable. Add a new version for: " + ", ".join(changes))


def write_catalog(entries):
    output = json.dumps({"schemaVersion": 1, "connectors": entries}, ensure_ascii=False, indent=2) + "\n"
    (CONNECTORS / "catalog.json").write_text(output, encoding="utf-8", newline="\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="Generate catalog.json.")
    parser.add_argument("--base-ref", help="Reject modifications to published package versions relative to this Git ref.")
    args = parser.parse_args()
    try:
        if args.base_ref:
            check_published_packages(args.base_ref)
        definition = read_json(ROOT / "schemas" / "connector.schema.json")
        Draft202012Validator.check_schema(definition)
        schema = Draft202012Validator(definition)
        folders = sorted(path for path in PACKAGES.iterdir() if path.is_dir())
        require(len(folders) <= 300, "The Store supports up to 300 connectors")
        entries = [load_connector(folder, schema) for folder in folders]
        if args.write:
            write_catalog(entries)
    except (OSError, ValueError, SchemaError, subprocess.CalledProcessError) as exc:
        print(f"Connector validation failed: {exc}", file=sys.stderr)
        return 1

    print(f"{'Generated the Store catalog for' if args.write else 'Validated'} {len(entries)} connectors.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
