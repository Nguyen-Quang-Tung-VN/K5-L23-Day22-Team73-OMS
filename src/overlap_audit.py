#!/usr/bin/env python3
"""Automated Overlap Audit tool for Team 73 (OMS boxes & Pose 17 keypoints)."""

from __future__ import annotations

import argparse
import csv
import json
import math
import sys
import xml.etree.ElementTree as ET
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Any


@dataclass
class BoxAnn:
    label: str
    xtl: float
    ytl: float
    xbr: float
    ybr: float
    seat: str = ""
    age: str = ""
    belt: str = ""


@dataclass
class PoseAnn:
    seat: str
    keypoints: dict[int, tuple[float, float]]


def compute_iou(a: BoxAnn, b: BoxAnn) -> float:
    """Compute Intersection over Union between two bounding boxes."""
    ix1 = max(a.xtl, b.xtl)
    iy1 = max(a.ytl, b.ytl)
    ix2 = min(a.xbr, b.xbr)
    iy2 = min(a.ybr, b.ybr)
    iw = max(0.0, ix2 - ix1)
    ih = max(0.0, iy2 - iy1)
    inter = iw * ih
    if inter <= 0.0:
        return 0.0
    area_a = max(0.0, a.xbr - a.xtl) * max(0.0, a.ybr - a.ytl)
    area_b = max(0.0, b.xbr - b.xtl) * max(0.0, b.ybr - b.ytl)
    union = area_a + area_b - inter
    return inter / union if union > 0.0 else 0.0


def _read_attrs(el: ET.Element) -> dict[str, str]:
    return {
        attr.attrib["name"]: (attr.text or "").strip()
        for attr in el.findall("attribute")
        if "name" in attr.attrib
    }


def parse_oms_xml(xml_path: Path) -> dict[str, list[BoxAnn]]:
    """Parse CVAT 1.1 XML into {image_name: [BoxAnn, ...]}."""
    tree = ET.parse(xml_path)
    root = tree.getroot()
    result: dict[str, list[BoxAnn]] = {}
    for img in root.findall("image"):
        name = img.attrib.get("name", "")
        boxes: list[BoxAnn] = []
        for box in img.findall("box"):
            attrs = _read_attrs(box)
            boxes.append(
                BoxAnn(
                    label=box.attrib.get("label", ""),
                    xtl=float(box.attrib["xtl"]),
                    ytl=float(box.attrib["ytl"]),
                    xbr=float(box.attrib["xbr"]),
                    ybr=float(box.attrib["ybr"]),
                    seat=attrs.get("seat", ""),
                    age=attrs.get("age", ""),
                    belt=attrs.get("belt", ""),
                )
            )
        result[name] = boxes
    return result


def parse_pose_xml(xml_path: Path) -> dict[str, list[PoseAnn]]:
    """Parse CVAT 1.1 XML into {image_name: [PoseAnn, ...]}."""
    tree = ET.parse(xml_path)
    root = tree.getroot()
    result: dict[str, list[PoseAnn]] = {}
    for img in root.findall("image"):
        name = img.attrib.get("name", "")
        poses: list[PoseAnn] = []
        for skel in img.findall("skeleton"):
            attrs = _read_attrs(skel)
            kps: dict[int, tuple[float, float]] = {}
            for pt in skel.findall("points"):
                label = pt.attrib.get("label", "")
                if not label.isdigit():
                    continue
                kp_id = int(label)
                coords = (pt.attrib.get("points") or "").split(";")[0].split(",")
                if len(coords) == 2:
                    kps[kp_id] = (float(coords[0]), float(coords[1]))
            poses.append(PoseAnn(seat=attrs.get("seat", ""), keypoints=kps))
        result[name] = poses
    return result


def audit_oms_overlap(
    xml_a: Path,
    xml_b: Path,
    images: list[str] | None = None,
    iou_threshold: float = 0.5,
) -> list[dict[str, Any]]:
    """Compare OMS annotations between two annotators."""
    data_a = parse_oms_xml(xml_a)
    data_b = parse_oms_xml(xml_b)
    target_images = images if images is not None else sorted(set(data_a) & set(data_b))
    findings: list[dict[str, Any]] = []

    for img_name in target_images:
        boxes_a = data_a.get(img_name, [])
        boxes_b = data_b.get(img_name, [])
        if len(boxes_a) != len(boxes_b):
            findings.append(
                {
                    "image": img_name,
                    "type": "oms",
                    "issue": "COUNT_MISMATCH",
                    "detail": f"A={len(boxes_a)}, B={len(boxes_b)}",
                }
            )
        used_b: set[int] = set()
        for idx_a, ba in enumerate(boxes_a):
            best_iou = -1.0
            best_idx = -1
            for idx_b, bb in enumerate(boxes_b):
                if idx_b in used_b:
                    continue
                iou = compute_iou(ba, bb)
                if iou > best_iou:
                    best_iou = iou
                    best_idx = idx_b
            if best_idx == -1:
                continue
            used_b.add(best_idx)
            bb = boxes_b[best_idx]
            if best_iou < iou_threshold:
                findings.append(
                    {
                        "image": img_name,
                        "type": "oms",
                        "issue": "LOW_IOU",
                        "detail": f"box[{idx_a}] iou={best_iou:.3f} < {iou_threshold}",
                    }
                )
            for field in ("seat", "age", "belt"):
                va, vb = getattr(ba, field), getattr(bb, field)
                if va != vb:
                    findings.append(
                        {
                            "image": img_name,
                            "type": "oms",
                            "issue": f"{field.upper()}_MISMATCH",
                            "detail": f"box[{idx_a}] A={va!r} vs B={vb!r}",
                        }
                    )
    return findings


def audit_pose_overlap(
    xml_a: Path,
    xml_b: Path,
    images: list[str] | None = None,
    kp_dist_threshold: float = 25.0,
) -> list[dict[str, Any]]:
    """Compare Pose 17-keypoint annotations between two annotators."""
    data_a = parse_pose_xml(xml_a)
    data_b = parse_pose_xml(xml_b)
    target_images = images if images is not None else sorted(set(data_a) & set(data_b))
    findings: list[dict[str, Any]] = []

    for img_name in target_images:
        poses_a = data_a.get(img_name, [])
        poses_b = data_b.get(img_name, [])
        if len(poses_a) != len(poses_b):
            findings.append(
                {
                    "image": img_name,
                    "type": "pose",
                    "issue": "COUNT_MISMATCH",
                    "detail": f"A={len(poses_a)}, B={len(poses_b)}",
                }
            )
            continue
        by_seat_b = {p.seat: p for p in poses_b}
        for pa in poses_a:
            pb = by_seat_b.get(pa.seat)
            if pb is None:
                findings.append(
                    {
                        "image": img_name,
                        "type": "pose",
                        "issue": "SEAT_MISMATCH",
                        "detail": f"A seat={pa.seat!r} missing in B",
                    }
                )
                continue
            for kp_id in range(1, 18):
                in_a = kp_id in pa.keypoints
                in_b = kp_id in pb.keypoints
                if in_a != in_b:
                    findings.append(
                        {
                            "image": img_name,
                            "type": "pose",
                            "issue": "KP_PRESENCE_MISMATCH",
                            "detail": f"seat={pa.seat} kp={kp_id} A={in_a} B={in_b}",
                        }
                    )
                elif in_a and in_b:
                    ax, ay = pa.keypoints[kp_id]
                    bx, by = pb.keypoints[kp_id]
                    dist = math.hypot(ax - bx, ay - by)
                    if dist > kp_dist_threshold:
                        findings.append(
                            {
                                "image": img_name,
                                "type": "pose",
                                "issue": "KP_DIST_HIGH",
                                "detail": f"seat={pa.seat} kp={kp_id} dist={dist:.1f}px",
                            }
                        )
    return findings


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Overlap audit for OMS and Pose CVAT XMLs.")
    parser.add_argument("--mode", choices=["oms", "pose"], required=True)
    parser.add_argument("--xml-a", type=Path, required=True)
    parser.add_argument("--xml-b", type=Path, required=True)
    parser.add_argument("--images", nargs="*", default=None, help="Optional image names to audit")
    parser.add_argument("--iou-threshold", type=float, default=0.5)
    parser.add_argument("--kp-dist-threshold", type=float, default=25.0)
    parser.add_argument("--out", type=Path, default=None, help="Optional JSON/CSV output path")
    args = parser.parse_args(argv)

    if args.mode == "oms":
        findings = audit_oms_overlap(args.xml_a, args.xml_b, args.images, args.iou_threshold)
    else:
        findings = audit_pose_overlap(args.xml_a, args.xml_b, args.images, args.kp_dist_threshold)

    if args.out is not None:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        if args.out.suffix.lower() == ".csv":
            with args.out.open("w", newline="", encoding="utf-8") as f:
                writer = csv.DictWriter(f, fieldnames=["image", "type", "issue", "detail"])
                writer.writeheader()
                writer.writerows(findings)
        else:
            args.out.write_text(json.dumps(findings, indent=2), encoding="utf-8")

    print(f"Overlap audit ({args.mode}): {len(findings)} findings")
    return 0 if len(findings) == 0 else 2


if __name__ == "__main__":
    raise SystemExit(main())
