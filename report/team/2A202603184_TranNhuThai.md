# Báo cáo cá nhân Day 22 OMS

- **Họ tên**: Trần Như Thái
- **MSSV**: 2A202603184
- **Nhóm**: Team 73 (Ca sáng `class-a`)

## Phần việc phụ trách

- **Gán nhãn chính**:
  - OMS: `d22_wa06.jpg` – `d22_wa10.jpg` (box `person`, `seat` thuộc `S3/S4/S5`, `age`, `belt`, `can_review`).
  - Pose: `d22_wa08.jpg`, `d22_wa09.jpg`, `d22_wa13.jpg`, `d22_wa20.jpg` (17 keypoints ID `1–17`, `seat` khớp OMS).
- **Gán nhãn độc lập (Overlap)**:
  - OMS độc lập trên `d22_wa11.jpg`, `d22_wa13.jpg`, `d22_wa15.jpg`, `d22_wa17.jpg`.

## Đóng góp và kiểm chéo

- Hoàn thành gán nhãn OMS (`wa06–10`) và Pose (`wa08, wa09, wa13, wa20`) với `0 ERROR`.
- Tham gia đối chiếu Overlap OMS với Member C trên `wa11, wa13, wa15, wa17` (xử lý sai lệch `belt` trên `wa11`, `wa13`; khớp 100% trên `wa15`, `wa17`).

## Bằng chứng

- Bản gộp cuối: `exports/before/{oms,pose}.xml`, `exports/after/{oms,pose}.xml`.
- Kết quả QC: `qc/qc_form.csv`, `qc/review_log.csv`, `report/team/group_report.md`.
