"""Build the Firefox (desktop and Android) package of DLook Lite and its AMO reviewer source.

Usage: python build_firefox_lite.py [--source DIR] [--output DIR] [--reviewer-source]
Standard library only (Python 3.11+). From the repository root it reads
quick-preview-extension/; from an extracted reviewer source it reads ./quick-preview-extension/.
"""

import argparse
import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

APIS = ("runtime", "tabs", "storage", "alarms", "action", "i18n")
SKIP_NAMES = {"test", "tests", "dev"}
INCLUDE = {".js", ".json", ".html", ".css", ".png", ".svg"}


def source_files(source: Path):
    for file in sorted(source.rglob("*")):
        relative = file.relative_to(source)
        if file.is_file() and file.suffix in INCLUDE and not SKIP_NAMES.intersection(relative.parts) \
                and not file.name.endswith(".test.js"):
            yield file, relative.as_posix()


def firefox_manifest(source: Path) -> dict:
    manifest = json.loads((source / "manifest.json").read_text(encoding="utf-8-sig"))
    manifest.pop("minimum_chrome_version", None)
    manifest["background"] = {"scripts": [manifest["background"]["service_worker"]]}
    # Firefox does not support dynamic web-accessible URLs; its resource URLs are already per-install.
    for entry in manifest.get("web_accessible_resources", []):
        entry.pop("use_dynamic_url", None)
    manifest["browser_specific_settings"] = {
        "gecko": {
            "id": "dlook-lite@dlook.site",
            "strict_min_version": "140.0",
            # Work numbers found on visited pages are sent to dlook.site.
            "data_collection_permissions": {"required": ["websiteContent"]},
        },
        "gecko_android": {"strict_min_version": "142.0"},
    }
    return manifest


def build(source: Path, output: Path) -> Path:
    manifest = firefox_manifest(source)
    package = output / f"dlook-lite-firefox-{manifest['version']}.zip"
    with ZipFile(package, "w", ZIP_DEFLATED, compresslevel=9) as archive:
        for file, name in source_files(source):
            content = file.read_bytes()
            if name == "manifest.json":
                content = (json.dumps(manifest, ensure_ascii=False, indent=2) + "\n").encode()
            elif file.suffix == ".js":
                code = content.decode("utf-8-sig")
                for api in APIS:
                    code = code.replace("chrome." + api + ".", "browser." + api + ".")
                content = code.encode()
            archive.writestr(name, content)
    return package


def reviewer_source(script: Path, source: Path, package: Path) -> Path:
    reviewer = package.with_name(f"{package.stem}-source.zip")
    readme = (
        "DLook Lite Firefox reviewer source\n\n"
        "Extract this archive and run python build_firefox_lite.py from the extracted directory.\n"
        "The build uses Python 3.11 or newer and its standard library.\n"
        f"The command creates {package.name}. Compare the extracted file contents.\n"
        "The script sets the Gecko manifest and uses the browser.* WebExtension namespace.\n"
        "vendor/qrcode.js is qrcode-generator 2.0.4 (MIT), unmodified.\n"
        "The package supports Firefox 140+ and Firefox for Android 142+.\n"
    )
    with ZipFile(reviewer, "w", ZIP_DEFLATED, compresslevel=9) as archive:
        archive.writestr("README.txt", readme)
        archive.write(script, "build_firefox_lite.py")
        for file, name in source_files(source):
            archive.write(file, "quick-preview-extension/" + name)
    return reviewer


def main() -> None:
    script = Path(__file__).resolve()
    root = script.parent.parent if script.parent.name == "scripts" else script.parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=root / "quick-preview-extension")
    parser.add_argument("--output", type=Path, default=root / "exports" / ('quick-preview-v' + json.loads((root / 'quick-preview-extension/manifest.json').read_text(encoding='utf-8'))['version']) if script.parent.name == "scripts" else root)
    parser.add_argument("--reviewer-source", action="store_true")
    options = parser.parse_args()
    options.output.mkdir(parents=True, exist_ok=True)
    package = build(options.source.resolve(), options.output)
    print(package)
    if options.reviewer_source:
        print(reviewer_source(script, options.source.resolve(), package))


if __name__ == "__main__":
    main()
