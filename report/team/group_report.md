# Báo cáo nhóm Day 22 OMS

**Team 73, Level L2, ca sáng `class-a` (3 thành viên).** Bản nộp hoàn chỉnh đã gộp đủ 20 ảnh OMS và 8 ảnh Pose, đối chiếu độc lập, rà soát trực quan toàn bộ 20 ảnh và xử lý các ca khó trước khi chốt bàn giao.

## Seat map và bộ dữ liệu

Nhóm dùng gói `class-a-student.zip` gồm 20 JPEG bài làm `d22_wa01.jpg`–`d22_wa20.jpg` (960 × 640), trong đó 8 ảnh yêu cầu pose (`wa01`, `wa03`, `wa04`, `wa05`, `wa08`, `wa09`, `wa13`, `wa20`) và 10 ảnh (`wa11`–`wa20`) khởi tạo từ prelabel có lỗi `data/prelabels/work_noisy.xml`. Lệnh `python -m oms_lab install-pack` đã xác thực SHA-256 của toàn bộ 20 ảnh, sinh `work/images.jsonl` và giữ nguyên `qc/pack_manifest.jsonl`. Dữ liệu là ảnh render tổng hợp hàng ghế sau Renault Zoe thuộc bộ SVIRO/DFKI, tuân thủ giấy phép **CC BY-NC-SA 4.0** (ghi công nguồn, phi thương mại, không tải JPEG lớp lên fork public). [Dữ liệu và giấy phép](../../docs/DATA_USAGE.md)

Seat map áp dụng là `config/seat_maps/zoe_rear.json` (`zoe_rear_v1`): `S1` và `S2` có trạng thái `not_present` (ngoài trường nhìn camera hàng sau); `S3` (trái ảnh), `S4` (giữa băng sau, trống trong bộ này) và `S5` (phải ảnh) là `observable`. Mã ghế được xác định theo vị trí hông đặt trên bệ ghế, không gán phần cố định của xe làm `item`. [Hướng dẫn nhãn](../../docs/GUIDELINE.md)

## Before/after và ca khó

| Bộ dữ liệu | Ảnh OMS / Pose | Box | Skeleton | ERROR | REVIEW |
|---|---:|---:|---:|---:|---:|
| Prelabel `work_noisy.xml` (`wa11`–`wa20`) | 10 / 0 | 19 | 0 | 3 | 1 |
| Bản gộp `exports/before/` (`wa01`–`wa20`) | 20 / 8 | 40 | 9 | 0 | 8 |
| Bản gộp `exports/after/` (`wa01`–`wa20`) | 20 / 8 | 41 | 8 | 0 | 8 |

- **Khác biệt `before` → `after`:** Trong `before`, checker báo `8 REVIEW` gồm `6 R_PENDING`, `1 R_CHILD_REVIEW_FLAG` và `1 R_DUP_SEAT` (đều tại `d22_wa08.jpg`). Sau review, `exports/after/` xử lý dứt điểm `R_DUP_SEAT` và `R_CHILD_REVIEW_FLAG`, bổ sung trẻ sơ sinh + ghế sơ sinh ở `wa05` (`40 → 41` box), loại bỏ 1 skeleton `OUT_OF_SCOPE` ở `wa09` (`9 → 8` skeleton, 8/8 skeleton đạt `IN_SCOPE`), còn `0 ERROR` và đúng `8 R_PENDING` tương ứng 8 box trẻ đã xác nhận `can_review=true` (`wa04`, `wa05`, `wa08`, `wa13`, `wa15`, `wa17`, `wa18`, `wa20`).
- **Ca khó nổi bật đã xử lý:**
  - `d22_wa05.jpg` *(OMS & Pose)*: Ảnh rất tối nên lượt gán đầu gán nhầm một box `item` ở S3. Sau khi tăng sáng vùng S3 thấy rõ ghế trẻ sơ sinh ngược chiều có trẻ sơ sinh mặc đồ hồng và đi tất trắng nằm bên trong (tương tự `d22_wa18.jpg`). Bản cuối thay bằng `person` (`ccd364e53932983f-b1`, `age=child`, `can_review=true`, `belt=unknown`, `occluded=1`) và `child_seat` (`ccd364e53932983f-b2`, `occluded=1`). Về Pose, vùng đầu và thân trên của trẻ tối gần như đen (90% pixel vùng đầu ≤ 2/255), không định vị được mốc mặt ID 1–5 và dưới 6 điểm `visible` → **chưa đủ phạm vi Pose**, giữ thẻ `<image name="d22_wa05.jpg">` trống skeleton trong `exports/after/pose.xml` và giữ đầy đủ box OMS.
  - `d22_wa09.jpg` *(OMS & Pose)*: Người lớn S5 cúi gập sang phía cửa phải che vùng ngực vai–hông nên đổi `belt` trên `bfbfd55b1e3ce714-b2` từ `not_fastened` sang `unknown`. Skeleton `bfbfd55b1e3ce714-p1` ở bản `before` chỉ có 5 điểm `visible`, toàn bộ ID 1–5 `outside` (`OUT_OF_SCOPE`) và ID 10 đặt nhầm lên bệ cửa → đã loại khỏi `exports/after/pose.xml`, giữ thẻ ảnh `d22_wa09.jpg` và giữ box OMS.
  - `d22_wa03.jpg`, `d22_wa04.jpg`: Chỉnh ID 4 (tai phải ảnh dưới tóc) và ID 7 (vai trái ảnh bị đặt lệch ra nền ghế) của người S3 trên `wa03` về trạng thái `occluded` đúng vị trí giải phẫu (giữ 6 điểm `visible` → `IN_SCOPE`); bật `occluded=1` cho `child_seat` S3 trên `wa04` (`7fceb871ac636a18-b2`).
  - `d22_wa13.jpg`, `d22_wa15.jpg`, `d22_wa17.jpg`, `d22_wa18.jpg`, `d22_wa20.jpg`: Khôi phục đủ 4 box trẻ bị prelabel bỏ sót (`wa13`, `wa17`, `wa18`, `wa20`), sửa tuổi trẻ ở `wa15` kèm siết mép trên ghế trẻ từ `y=210` (loại tựa đầu xe ở `y≈158`), đổi 3 box đồ vật bị gán nhầm thành `person` (`wa12`, `wa16`, `wa19`) sang `item`, và xóa box trùng `R_DUP_SEAT` ở `wa14`.
- **Đối chiếu gán độc lập (Overlap B–C):**
  - 5 ảnh OMS (`wa08`, `wa11`, `wa13`, `wa15`, `wa17`) ghép khớp **14/14 cặp box** với IoU trung bình **0,967** ([overlap_B_C.json](../../handoff/member-c/overlap_B_C.json)). Toàn bộ 9 cặp chênh thuộc tính trước phân xử (ghế S3/S5 và `can_review` ở `wa08`, `belt` ở `wa11`/`wa13`, cờ `occluded` khi chạm biên ảnh) đã được đối chiếu ảnh gốc và chốt vào `exports/after/oms.xml`.
  - 3 ảnh Pose (`wa08`, `wa13`, `wa20`) khớp **4/4 skeleton**; hai lượt đồng ý trạng thái 51/68 điểm. Các bất đồng mở ở mặt/hông trẻ `wa08` S3 (ID 1, 2, 5, 12, 13), đầu gối `wa08` S5 (ID 14, 15), mắt trái ảnh `wa13` (ID 3), và hông/gối `wa20` (ID 13, 15) đã được zoom 2× đối chiếu trực tiếp và chốt vào `exports/after/pose.xml`. [Nhật ký review](../../qc/review_log.csv)

## QC và quyết định bàn giao

- **Quyết định đề xuất của nhóm: Release** (trên cơ sở hoàn tất đủ 8/8 mục phiếu QC 4, `0 ERROR` trên cả OMS và Pose, không bỏ sót trẻ sau rà soát ảnh tối `wa05`, tất cả 8 box trẻ bật `can_review=true`, 8/8 skeleton bản cuối đạt `IN_SCOPE` và 2 ca chưa đủ scope Pose là `wa05`, `wa09` đã ghi rõ nguyên nhân cùng bằng chứng).
- **Lưu ý gửi Coach khi duyệt bàn giao:**
  1. **Quy mô nhóm 3 thành viên:** Team 73 gồm 3 sinh viên ([TEAM.md](../../TEAM.md)), nên `python -m oms_lab verify-submission` dừng ở kiểm tra số hàng 4–5 thành viên của `TEAM.md`. Nhóm giữ nguyên mã `oms_lab/submission.py` của starter; toàn bộ các kiểm tra còn lại trong `verify-submission` (`REQUIRED_FILES`, `qc/pack_manifest.jsonl`, `qc/qc_form.csv`, `qc/review_log.csv`, 4 XML sạch `<meta>`, schema OMS/Pose và liên kết skeleton–box) đều **PASS**.
  2. **Giới hạn dữ liệu SVIRO:** Ảnh tổng hợp (`real_child_support=0`) và `belt` không có gold adjudicated từ nguồn; Coach đối chiếu `n_bad/n` cùng bằng chứng dây an toàn với gold ca `class-a`. [Phiếu QC](../../qc/qc_form.csv) · [Nhật ký review](../../qc/review_log.csv) · [Rubric](../../RUBRIC.md#release-hold-và-rework)

## Phân công, công cụ bonus và lệnh chạy lại

- **Nguyễn Quang Tùng (`2A202603080`, A — Trưởng nhóm):** OMS `wa01`–`wa05`, Pose `wa01`, `wa03`, `wa04`, `wa05`, script gộp [scripts/merge_cvat_xml.py](../../scripts/merge_cvat_xml.py), công cụ bonus [src/overlap_audit.py](../../src/overlap_audit.py) + test [tests/test_overlap_audit.py](../../tests/test_overlap_audit.py).
- **Trần Như Thái (`2A202603184`, B):** OMS `wa06`–`wa10`, Pose `wa08`, `wa09`, `wa13`, `wa20`, gán OMS độc lập `wa11`, `wa13`, `wa15`, `wa17`.
- **Đỗ Quốc Học (`2A202603175`, C):** Sửa OMS `wa11`–`wa20`, gán OMS độc lập `wa08`, Pose độc lập `wa08`, `wa13`, `wa20`, rà soát trực quan 20 ảnh, hoàn thiện phiếu QC, nhật ký review và báo cáo nhóm.

### Công cụ bonus (`src/overlap_audit.py`)

Công cụ đối chiếu tự động hai bản gán độc lập cho OMS (`COUNT_MISMATCH`, `LOW_IOU`, `SEAT/AGE/BELT_MISMATCH`) và Pose (`KP_DIST_HIGH`), có unit test tại `tests/test_overlap_audit.py` (`pytest -q`: **35/35 pass**). Khi chạy trên bản chốt `exports/after/oms.xml` so với `handoff/member-c/oms_overlap_C.xml` tại `d22_wa08.jpg`, công cụ báo **0 findings**. Khi chạy chế độ Pose trên `wa08`, `wa13`, `wa20`, công cụ báo 9 điểm lệch > 25 px; khi người review đối chiếu ảnh gốc ghi nhận **giới hạn**: `overlap_audit.py` hiện vẫn tính khoảng cách Euclid trên các điểm mang cờ `outside="1"` (tọa độ neo giả khác nhau giữa CVAT và script, ví dụ ID 16–17 của `wa08` S5 lệch ~500 px), do đó reviewer cần lọc trạng thái `outside` trước khi phân xử trên ảnh.

### Lệnh chạy lại

Môi trường kiểm thử: Python 3.14 (`.venv`), `oms_lab` 1.0.0, CVAT Community / app.cvat.ai. Chạy từ gốc repo:

```powershell
python -m pytest -q
python -m oms_lab preflight --config config/lab.yaml
python -m oms_lab normalize --input exports/before --manifest work/images.jsonl --out work/before
python -m oms_lab check --input work/before --out reports/before --config config/lab.yaml
python -m oms_lab normalize --input exports/after --manifest work/images.jsonl --out work/after
python -m oms_lab check --input work/after --out reports/after --config config/lab.yaml
python -m oms_lab compare --before reports/before --after reports/after --out reports/compare
python -m oms_lab strip-metadata
python -m oms_lab verify-submission
python -m src.overlap_audit --mode oms --xml-a exports/after/oms.xml --xml-b handoff/member-c/oms_overlap_C.xml --images d22_wa08.jpg --out work/overlap_oms_wa08.json
python -m src.overlap_audit --mode pose --xml-a exports/after/pose.xml --xml-b handoff/member-c/pose_overlap_C.xml --images d22_wa08.jpg d22_wa13.jpg d22_wa20.jpg --out work/overlap_pose_after.json
```
