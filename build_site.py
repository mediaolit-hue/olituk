#!/usr/bin/env python3
"""Build a complete static Olit site from its HTML pages, JSON data, and assets."""

import argparse
import json
import shutil
import sys
import xml.etree.ElementTree as ET
from pathlib import Path


ROOT = Path(__file__).resolve().parent
REQUIRED_PAGES = ("index.html", "world.html", "videos.html", "discussion.html")
ASSET_DIRECTORIES = ("images",)
STATIC_SUFFIXES = {".css", ".html", ".json", ".txt", ".xml", ".mp4"}


def source_files():
    files = [
        path
        for path in ROOT.iterdir()
        if path.is_file() and path.suffix.lower() in STATIC_SUFFIXES
    ]
    for directory_name in ASSET_DIRECTORIES:
        directory = ROOT / directory_name
        if directory.is_dir():
            files.extend(path for path in directory.rglob("*") if path.is_file())
    return sorted(files)


def validate_sources(files):
    missing_pages = [name for name in REQUIRED_PAGES if not (ROOT / name).is_file()]
    if missing_pages:
        raise ValueError(f"Required site pages are missing: {', '.join(missing_pages)}")

    for path in files:
        if path.suffix.lower() == ".json":
            json.loads(path.read_text(encoding="utf-8"))
        elif path.name == "sitemap.xml":
            ET.parse(path)


def output_directory(value):
    destination = Path(value)
    if not destination.is_absolute():
        destination = ROOT / destination
    destination = destination.resolve()

    if destination == ROOT or destination in ROOT.parents:
        raise ValueError("The output directory cannot be the site source or its parent.")
    if ROOT in destination.parents and destination != ROOT / "dist":
        raise ValueError("Choose dist/ or an output directory outside the site source.")
    return destination


def build(destination):
    files = source_files()
    validate_sources(files)
    destination.mkdir(parents=True, exist_ok=True)

    for source in files:
        relative_path = source.relative_to(ROOT)
        target = destination / relative_path
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, target)

    return len(files)


def main():
    parser = argparse.ArgumentParser(
        description="Generate a complete static Olit site from the current pages and data."
    )
    parser.add_argument(
        "--output",
        default="dist",
        help="Output directory (default: dist/ in the repository).",
    )
    args = parser.parse_args()

    try:
        destination = output_directory(args.output)
        file_count = build(destination)
    except (OSError, ValueError, json.JSONDecodeError, ET.ParseError) as error:
        print(f"Site build failed: {error}", file=sys.stderr)
        return 1

    print(f"Built {file_count} files in {destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
