"""Builds catalog.json from connectors/<name>/: connector.json, logo.svg and guide.<lang>.md.

Brain reads catalog.json as its shared connector catalogue. Run it after changing a connector:

    python3 build.py
"""

import json
from pathlib import Path

ROOT = Path(__file__).parent
LANGUAGES = ("fr", "en")


def entry_of(folder: Path) -> dict:
    entry = json.loads((folder / "connector.json").read_text(encoding="utf-8"))
    logo = folder / "logo.svg"
    entry["logoSvg"] = logo.read_text(encoding="utf-8").strip() if logo.exists() else None
    guides = {lang: folder / f"guide.{lang}.md" for lang in LANGUAGES}
    if all(path.exists() for path in guides.values()):
        entry["guide"] = {lang: path.read_text(encoding="utf-8") for lang, path in guides.items()}
    else:
        entry["guide"] = None
    return entry


def main() -> None:
    folders = sorted(path for path in (ROOT / "connectors").iterdir() if path.is_dir())
    catalog = [entry_of(folder) for folder in folders]
    target = ROOT / "catalog.json"
    target.write_text(json.dumps(catalog, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"catalog.json: {len(catalog)} connectors")


if __name__ == "__main__":
    main()
