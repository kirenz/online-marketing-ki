#!/usr/bin/env python3
"""Generate slide images for a Quarto deck from image-prompt blocks.

The deck declares each image via a single HTML comment above the slide
content::

    <!-- image: profile="academic" file="hero-einstieg.png"
    A minimalist scholarly illustration with a desktop computer and
    scattered geometric shapes. No text, no people.
    -->

This script parses every such block, loads the matching profile from
``profiles/<name>.json``, calls the OpenAI Images API and writes the
result to the image directory. Existing files are kept unless ``--force`` is passed.

Usage::

    uv run python scripts/generate_images.py <deck.qmd> [--force] [--dry-run]
"""

from __future__ import annotations

import argparse
import io
import json
import os
import sys
from pathlib import Path

from dotenv import load_dotenv
from PIL import Image

from openai_images import generate_png
from qmd_utils import assemble_prompt, extract_image_prompts, find_repo_root


def load_profile(profile_dir: Path, name: str) -> dict:
    path = profile_dir / f"{name}.json"
    if not path.exists():
        raise FileNotFoundError(
            f"Profil nicht gefunden: {path}, verfügbar: "
            + ", ".join(sorted(p.stem for p in profile_dir.glob("*.json")))
        )
    return json.loads(path.read_text(encoding="utf-8"))


def generate_one(prompt: str, profile: dict, out_path: Path) -> None:
    data = generate_png(
        prompt,
        aspect=profile.get("aspect_ratio", "16:9"),
        resolution=profile.get("resolution", "2K"),
    )
    with Image.open(io.BytesIO(data)) as image:
        image.load()
        out_path.parent.mkdir(parents=True, exist_ok=True)
        if out_path.suffix.lower() in {".jpg", ".jpeg"}:
            image = image.convert("RGB")
        image.save(out_path)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("deck", type=Path, help="Pfad zum .qmd Deck")
    parser.add_argument("--force", action="store_true", help="vorhandene Bilder neu generieren")
    parser.add_argument("--dry-run", action="store_true", help="nur anzeigen, was generiert würde")
    args = parser.parse_args()

    deck_path = args.deck.resolve()
    if not deck_path.exists():
        print(f"Deck nicht gefunden: {deck_path}", file=sys.stderr)
        return 1

    repo_root = find_repo_root(deck_path)
    profile_dir = repo_root / "profiles"
    images_dir = repo_root / "images"

    try:
        specs = extract_image_prompts(deck_path.read_text(encoding="utf-8"))
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1

    if not specs:
        print(f"{deck_path.name}: keine <!-- image: --> Blöcke gefunden.")
        return 0

    if args.dry_run:
        for spec in specs:
            out = images_dir / spec["file"]
            marker = "exists" if out.exists() else "missing"
            print(f"[{marker}] {spec['profile']} -> {os.path.relpath(out, repo_root)}")
            first_line = spec["prompt"].splitlines()[0]
            print(f"  {first_line[:100]}{'...' if len(first_line) > 100 else ''}")
        return 0

    load_dotenv(repo_root / ".env")
    if repo_root.name == "slides":
        load_dotenv(repo_root.parent / ".env")

    generated = skipped = 0
    for spec in specs:
        out_path = images_dir / spec["file"]
        if out_path.exists() and not args.force:
            print(f"skip (exists): {spec['file']}")
            skipped += 1
            continue

        profile = load_profile(profile_dir, spec["profile"])
        prompt = assemble_prompt(spec["prompt"], profile)
        print(f"generate: {spec['profile']} -> {spec['file']}")
        try:
            generate_one(prompt, profile, out_path)
        except Exception as exc:
            print(f"  Fehler: {exc}", file=sys.stderr)
            return 1
        generated += 1

    print(f"\n{deck_path.name}: {generated} generiert, {skipped} übersprungen.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
