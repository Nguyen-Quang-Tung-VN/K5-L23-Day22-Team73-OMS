# Day 22 OMS · Team 73 · Thành viên C

Đỗ Quốc Học · MSSV `2A202603175` · Gói `class-a`

## XML để A gộp và đối chiếu

| Tệp | Phạm vi |
|---|---|
| `oms_C_before.xml` | OMS `wa11`–`wa20` sau lần sửa prelabel đầu, 24 box. |
| `oms_C_after.xml` | OMS `wa11`–`wa20` sau đối chiếu, 24 box. |
| `oms_overlap_C.xml` | Gán OMS độc lập `wa08`, 3 box. |
| `pose_overlap_C.xml` | Gán pose độc lập `wa08`, `wa13`, `wa20`, 4 skeleton. |

A dùng hai XML OMS chính ở hai lượt gộp tương ứng. Hai XML `overlap` là bằng chứng cho bước đối chiếu. Bốn XML đã xuất từ CVAT ở định dạng `CVAT for images 1.1` và đã bỏ metadata task.

## Kết quả cần A và B xử lý khi gộp

| Ảnh | Kết quả review |
|---|---|
| `wa08` OMS | B đã sửa ghế người lớn bên phải thành S5 và bật `can_review` cho trẻ S3 trong XML `after`. |
| `wa08` Pose | Trẻ cúi đầu, mốc mũi và mắt phải ảnh cần rà trạng thái `visible`/`occluded`. Gối người lớn nằm sát biên dưới, cần xác nhận tọa độ hoặc chọn `outside` nếu thiếu căn cứ. |
| `wa09` OMS | Người S5 cúi về phía cửa, vùng vai–hông chưa đủ rõ để kết luận về dây. Đề xuất B đổi `belt` từ `not_fastened` sang `unknown` sau khi xác nhận trên ảnh gốc. |
| `wa09` Pose | Skeleton S5 có 5 điểm `visible` và cả ID 1–5 đều `outside`, chưa đủ scope. B xác nhận trên ảnh rồi loại skeleton nếu kết luận này giữ nguyên. Giữ ảnh `wa09` trong XML Pose và giữ box OMS của người này. |
| `wa13` OMS/Pose | Bản C đã thêm trẻ S3 và siết box ghế. Ở pose, mắt phía xa của trẻ thiếu dấu hiệu rõ. B kiểm lại trạng thái của ID 3. |
| `wa15` OMS | Dùng box ghế trẻ C bắt đầu gần y=210. Phần từ y≈158 trong box độc lập B là tựa đầu của xe. |
| `wa20` Pose | Đối chiếu lại hông trái ảnh (ID 13) dưới bàn tay và gối trái ảnh (ID 15) tại chỗ gập của ống quần. |

Phần kiểm hiện có 15 ảnh OMS `wa06`–`wa20`. A bổ sung OMS `wa01`–`wa05`, pose `wa01`, `wa03`, `wa04`, `wa05` và kết quả checker của bản gộp trước khi nhóm chốt QC. Tệp `qc/pack_manifest.jsonl` là manifest gói `class-a` do toolkit sinh ra.

[Phiếu QC](../../qc/qc_form.csv) · [Nhật ký review](../../qc/review_log.csv) · [Báo cáo nhóm](../../report/team/group_report.md) · [Báo cáo cá nhân C](../../report/team/2A202603175_Do_Quoc_Hoc.md) · [Đối chiếu B/C](overlap_B_C.json)
