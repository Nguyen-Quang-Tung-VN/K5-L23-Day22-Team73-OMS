# Báo cáo cá nhân Day 22 OMS

- **Họ tên**: Nguyễn Quang Tùng
- **MSSV**: 2A202603080
- **Nhóm**: Team 73 (Ca sáng `class-a`)

## Phần việc phụ trách

- **Trưởng nhóm**: điều phối phân công 3 thành viên, thiết lập môi trường `.venv`, chạy `preflight` và pipeline kiểm tra.
- **Gán nhãn chính**:
  - OMS: `d22_wa01.jpg` – `d22_wa05.jpg` (box `person`, `seat` thuộc `S3/S4/S5`, `age`, `belt`).
  - Pose: `d22_wa01.jpg`, `d22_wa03.jpg`, `d22_wa04.jpg`, `d22_wa05.jpg` (17 keypoints ID `1–17`, `seat` khớp OMS).
- **Kỹ thuật & Bonus (`src/`)**:
  - Xây dựng `scripts/merge_cvat_xml.py` gộp XML từ nhiều thành viên theo `work/images.jsonl`.
  - Xây dựng `src/overlap_audit.py` đối chiếu Overlap tự động (OMS IoU/seat/age/belt và Pose 17 keypoints) kèm unit tests (`tests/test_overlap_audit.py`).

## Đóng góp và kiểm chéo

- Tự kiểm tra XML của Member A (`oms_A.xml.xml`, `pose_A.xml.xml`) trước khi gộp.
- *[Chờ cập nhật số liệu QC tổng hợp & ca xử lý Overlap ở Phase 4]*.

## Bằng chứng

- Ảnh phụ trách: `d22_wa01..05.jpg` (OMS), `d22_wa01/03/04/05.jpg` (Pose).
- Công cụ: `scripts/merge_cvat_xml.py`, `src/overlap_audit.py`, `tests/test_overlap_audit.py` (`pytest -q` PASS 35/35).
- *[Chờ bổ sung `qc/qc_form.csv`, `qc/review_log.csv`, `exports/after/{oms,pose}.xml` ở Phase 4]*.
