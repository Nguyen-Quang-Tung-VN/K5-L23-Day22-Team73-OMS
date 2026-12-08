# Báo cáo cá nhân Day 22 OMS

- **Họ tên**: Nguyễn Quang Tùng
- **MSSV**: 2A202603080
- **Nhóm**: Team 73 (Ca sáng `class-a`)

## Phần việc phụ trách

- **Trưởng nhóm**: điều phối phân công 3 thành viên, thiết lập môi trường `.venv`, chạy `preflight`, gộp bản nộp 20 ảnh OMS / 8 ảnh Pose và gắn tag bàn giao `day22-submission`.
- **Gán nhãn chính**:
  - OMS: `d22_wa01.jpg` – `d22_wa05.jpg` (box `person`, `child_seat`, `item`, `seat` thuộc `S3/S4/S5`, `age`, `belt`, `can_review`).
  - Pose: `d22_wa01.jpg`, `d22_wa03.jpg`, `d22_wa04.jpg`, `d22_wa05.jpg` (17 keypoints ID `1–17`, `seat` khớp OMS).
- **Kỹ thuật & Bonus (`src/`)**:
  - Xây dựng `scripts/merge_cvat_xml.py` gộp XML từ nhiều thành viên theo thứ tự `work/images.jsonl`.
  - Xây dựng `src/overlap_audit.py` đối chiếu Overlap tự động (OMS IoU/seat/age/belt và Pose 17 keypoints) kèm unit tests (`tests/test_overlap_audit.py`).

## Đóng góp và kiểm chéo

- Hoàn thành gộp 4 tệp chuẩn `exports/{before,after}/{oms,pose}.xml`, làm sạch metadata CVAT (`strip-metadata`) và dọn các XML lẻ trong `exports/`.
- Phối hợp review chéo bản gộp 20 ảnh với thành viên B và C: xử lý ca ảnh tối `d22_wa05.jpg` (bổ sung box `person` trẻ sơ sinh và `child_seat` ở S3, ghi nhận ngoài phạm vi Pose), bật `occluded=1` cho `child_seat` S3 tại `d22_wa04.jpg`, chỉnh điểm vai/tai `occluded` của người S3 tại `d22_wa03.jpg`, và chạy `src/overlap_audit.py` đối chiếu bản chốt với bản độc lập của C (OMS `d22_wa08.jpg`: 0 findings; Pose `wa08/13/20`: phát hiện và lọc các điểm `outside` khi phân xử).

## Bằng chứng

- Ảnh phụ trách: `d22_wa01.jpg`–`d22_wa05.jpg` (OMS, gồm ca sửa `ccd364e53932983f-b1` và `ccd364e53932983f-b2` tại `d22_wa05.jpg`), `d22_wa01/03/04/05.jpg` (Pose).
- Công cụ: `scripts/merge_cvat_xml.py`, `src/overlap_audit.py`, `tests/test_overlap_audit.py` (`pytest -q` PASS 35/35).
- Hồ sơ bàn giao cuối: `exports/before/{oms,pose}.xml`, `exports/after/{oms,pose}.xml` (`0 ERROR`, 41 box, 8 skeleton `IN_SCOPE`), `qc/qc_form.csv`, `qc/review_log.csv`, `report/team/group_report.md`.
