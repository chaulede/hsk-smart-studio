#!/usr/bin/env python3
"""Zero-dependency manifest generator for HSK Smart Studio.

Scans `lessons/` for lesson files (.txt, .md) and image files
(.jpg, .jpeg, .png, .webp, .gif), writing `lessons/manifest.json` with
full relative paths sorted in natural numeric order.
"""

from __future__ import annotations

import json
import re
from datetime import datetime, timezone
from pathlib import Path

LESSON_EXTS = {".txt", ".md"}
IMAGE_EXTS = {".jpg", ".jpeg", ".png", ".webp", ".gif"}
SKIP_NAMES = {"readme.md", "manifest.json"}


def natural_key(value: str):
    return [int(tok) if tok.isdigit() else tok.lower() for tok in re.split(r"(\d+)", value)]


def build_manifest(root: Path | None = None) -> dict:
    base = (root or Path.cwd()).resolve()
    lessons_dir = base / "lessons"
    lessons: list[str] = []
    images: list[str] = []

    if lessons_dir.exists():
        for p in lessons_dir.rglob("*"):
            if not p.is_file():
                continue
            name_lower = p.name.lower()
            if name_lower in SKIP_NAMES:
                continue
            rel = p.relative_to(base).as_posix()
            suffix = p.suffix.lower()
            if suffix in LESSON_EXTS:
                lessons.append(rel)
            elif suffix in IMAGE_EXTS:
                images.append(rel)

    lessons.sort(key=natural_key)
    images.sort(key=natural_key)

    return {
        "generatedAt": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "lessons": lessons,
        "images": images,
    }


def main() -> None:
    manifest = build_manifest()
    out_path = Path("lessons/manifest.json")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(
        f"Updated {out_path} ({len(manifest['lessons'])} lessons, {len(manifest['images'])} images)"
    )


if __name__ == "__main__":
    main()
