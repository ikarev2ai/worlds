#!/usr/bin/env python3

import argparse
import hashlib
import json
import sys
from pathlib import Path

from build import BuildError, discover_documents, language_root


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Записать SHA-256 русских источников после рецензирования переводов."
    )
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--language", default="en")
    args = parser.parse_args()
    root = args.root.resolve()
    try:
        if args.language == "ru":
            raise BuildError("Язык перевода не может быть ru")
        russian = {item.source_key: item for item in discover_documents(root, "ru")}
        translated = {item.source_key: item for item in discover_documents(root, args.language)}
        if set(russian) != set(translated):
            raise BuildError("Дерево перевода не совпадает с русскими источниками")
        hashes = {
            key: hashlib.sha256(item.source.read_text(encoding="utf-8").encode("utf-8")).hexdigest()
            for key, item in sorted(russian.items())
        }
        destination = language_root(root, args.language) / "source-hashes.json"
        destination.write_text(
            json.dumps(hashes, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )
    except (BuildError, OSError, ValueError) as error:
        print(f"Ошибка: {error}", file=sys.stderr)
        return 1
    print(f"Обновлён {destination}; записей: {len(hashes)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
