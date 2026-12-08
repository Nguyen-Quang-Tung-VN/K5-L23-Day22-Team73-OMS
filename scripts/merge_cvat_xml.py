#!/usr/bin/env python3
"""Merge multiple CVAT for images 1.1 XML exports into one sorted XML matching work/images.jsonl."""

from __future__ import annotations

import argparse
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path


def load_manifest(manifest_path: Path) -> list[str]:
    """Load ordered image names from work/images.jsonl."""
    names: list[str] = []
    with manifest_path.open("r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            row = json.loads(line)
            name = row.get("name") or row.get("file_name") or Path(row["path"]).name
            names.append(name)
    return names


def merge_cvat_xmls(
    input_paths: list[Path],
    manifest_path: Path,
    output_path: Path,
    expected_count: int,
) -> None:
    """Merge CVAT 1.1 XMLs, validate against manifest and expected_count, and write sorted XML."""
    manifest_names = load_manifest(manifest_path)
    manifest_index = {name: idx for idx, name in enumerate(manifest_names)}

    seen_images: dict[str, ET.Element] = {}
    base_root: ET.Element | None = None
    base_meta: ET.Element | None = None

    for xml_path in input_paths:
        tree = ET.parse(xml_path)
        root = tree.getroot()
        if base_root is None:
            base_root = ET.Element(root.tag, root.attrib)
            version_el = root.find("version")
            if version_el is not None:
                base_root.append(version_el)
            meta_el = root.find("meta")
            if meta_el is not None:
                base_meta = meta_el
                base_root.append(base_meta)

        for img_el in root.findall("image"):
            name = img_el.attrib.get("name", "")
            if not name:
                raise ValueError(f"Image element missing 'name' attribute in {xml_path}")
            if name not in manifest_index:
                raise ValueError(f"Image '{name}' from {xml_path} not found in {manifest_path}")
            if name in seen_images:
                raise ValueError(f"Duplicate image '{name}' found in {xml_path}")
            seen_images[name] = img_el

    if base_root is None:
        raise ValueError("No valid XML input files provided.")

    if len(seen_images) != expected_count:
        raise ValueError(
            f"Expected {expected_count} images, got {len(seen_images)} "
            f"(missing or extra images)."
        )

    sorted_names = sorted(seen_images.keys(), key=lambda n: manifest_index[n])
    for idx, name in enumerate(sorted_names):
        img_el = seen_images[name]
        img_el.set("id", str(idx))
        base_root.append(img_el)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    out_tree = ET.ElementTree(base_root)
    ET.indent(out_tree, space="  ")
    out_tree.write(output_path, encoding="utf-8", xml_declaration=True)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Merge multiple CVAT 1.1 XML files.")
    parser.add_argument("--inputs", nargs="+", required=True, type=Path, help="Input CVAT XML files")
    parser.add_argument("--manifest", required=True, type=Path, help="Path to work/images.jsonl")
    parser.add_argument("--output", required=True, type=Path, help="Output merged XML path")
    parser.add_argument(
        "--expected-count",
        required=True,
        type=int,
        help="Exact expected image count (e.g., 20 for oms.xml, 8 for pose.xml)",
    )
    args = parser.parse_args(argv)
    try:
        merge_cvat_xmls(args.inputs, args.manifest, args.output, args.expected_count)
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    print(f"Merged {args.expected_count} images -> {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
