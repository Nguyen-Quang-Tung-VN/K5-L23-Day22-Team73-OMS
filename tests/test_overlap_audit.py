"""Unit tests for src/overlap_audit.py."""

from pathlib import Path
from src.overlap_audit import audit_oms_overlap, audit_pose_overlap


def _write_xml(path: Path, body: str) -> Path:
    path.write_text(f'<?xml version="1.0" encoding="utf-8"?>\n<annotations>{body}</annotations>', encoding="utf-8")
    return path


def test_oms_overlap_clean_and_mismatch(tmp_path: Path) -> None:
    xml_a = _write_xml(
        tmp_path / "a.xml",
        """
        <image name="d22_wa08.jpg" width="640" height="480">
          <box label="person" xtl="10" ytl="10" xbr="110" ybr="210">
            <attribute name="seat">S3</attribute>
            <attribute name="age">adult</attribute>
            <attribute name="belt">buckled</attribute>
          </box>
        </image>
        """,
    )
    xml_b_clean = _write_xml(
        tmp_path / "b_clean.xml",
        """
        <image name="d22_wa08.jpg" width="640" height="480">
          <box label="person" xtl="12" ytl="12" xbr="112" ybr="212">
            <attribute name="seat">S3</attribute>
            <attribute name="age">adult</attribute>
            <attribute name="belt">buckled</attribute>
          </box>
        </image>
        """,
    )
    assert audit_oms_overlap(xml_a, xml_b_clean) == []

    xml_b_diff = _write_xml(
        tmp_path / "b_diff.xml",
        """
        <image name="d22_wa08.jpg" width="640" height="480">
          <box label="person" xtl="10" ytl="10" xbr="110" ybr="210">
            <attribute name="seat">S4</attribute>
            <attribute name="age">child</attribute>
            <attribute name="belt">unbuckled</attribute>
          </box>
        </image>
        """,
    )
    issues = {f["issue"] for f in audit_oms_overlap(xml_a, xml_b_diff)}
    assert issues == {"SEAT_MISMATCH", "AGE_MISMATCH", "BELT_MISMATCH"}


def test_pose_overlap_clean_and_kp_diff(tmp_path: Path) -> None:
    pts_a = "\n".join(
        f'<points label="{i}" points="{100 + i},{100 + i}"/>' for i in range(1, 18)
    )
    pts_b_diff = "\n".join(
        f'<points label="{i}" points="{150 if i == 1 else 100 + i},{150 if i == 1 else 100 + i}"/>'
        for i in range(1, 18)
    )
    xml_a = _write_xml(
        tmp_path / "pa.xml",
        f'<image name="d22_wa08.jpg"><skeleton label="person"><attribute name="seat">S3</attribute>{pts_a}</skeleton></image>',
    )
    xml_b = _write_xml(
        tmp_path / "pb.xml",
        f'<image name="d22_wa08.jpg"><skeleton label="person"><attribute name="seat">S3</attribute>{pts_b_diff}</skeleton></image>',
    )
    assert audit_pose_overlap(xml_a, xml_a) == []
    findings = audit_pose_overlap(xml_a, xml_b, kp_dist_threshold=25.0)
    assert len(findings) == 1
    assert findings[0]["issue"] == "KP_DIST_HIGH"
