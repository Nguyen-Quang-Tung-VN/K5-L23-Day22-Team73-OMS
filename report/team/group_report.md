# Báo cáo nhóm Day 22 OMS

**Team 73, ca sáng `class-a`.** Bản làm việc tại thời điểm đã xuất xong phần C và đối chiếu các tệp hiện có của B. Phần A và bản gộp của nhóm đang chờ bổ sung.

## Seat map và bộ dữ liệu

Nhóm dùng gói `class-a-student.zip` với 20 JPEG `d22_wa01.jpg`–`d22_wa20.jpg` (960 × 640), trong đó 8 ảnh yêu cầu pose. Lệnh `install-pack` đã đối chiếu SHA-256 của 20 ảnh và tạo `qc/pack_manifest.jsonl`. Đây là ảnh render hàng ghế sau Renault Zoe của SVIRO/DFKI, theo giấy phép CC BY-NC-SA 4.0. [Dữ liệu và giấy phép](../../docs/DATA_USAGE.md)

Camera `zoe_rear_v1` quan sát S3 bên trái ảnh, S4 ở giữa và S5 bên phải. S1 và S2 nằm ngoài trường nhìn. Mã ghế của người được xác định theo nơi hông đặt trên bệ ghế. [Hướng dẫn nhãn](../../docs/GUIDELINE.md)

## Before/after và ca khó

| Dữ liệu OMS của C | Ảnh | Box | ERROR | REVIEW |
|---|---:|---:|---:|---:|
| Prelabel được phát | 10 | 19 | 3 | 1 |
| Export `before` sau lần sửa đầu | 10 | 24 | 0 | 5 |
| Export `after` sau đối chiếu | 10 | 24 | 0 | 5 |

Ở `d22_wa13.jpg`, prelabel thiếu box trẻ trên ghế S3. Bản chính bổ sung `a227a59d85cedf62-b1` với `age=child`, `can_review=true` và `belt=unknown` vì ảnh tối ở vùng cần đọc dây. Sau đối chiếu, box ghế `a227a59d85cedf62-b2` được siết theo mép tựa nhìn thấy. Ở `d22_wa15.jpg`, box ghế trẻ S5 bắt đầu tại y≈210 để loại tựa đầu cố định của xe và box trẻ được gán riêng. [Nhật ký review](../../qc/review_log.csv)

Đối chiếu độc lập `wa08`, `wa11`, `wa13`, `wa15`, `wa17` ghép được 14/14 cặp box với IoU trung bình 0,967. Có 9 cặp khác nhau ở ít nhất một thuộc tính trước phân xử. Ở `wa08`, bản OMS `after` của B đã chuyển người lớn bên phải sang S5 và bật `can_review` cho trẻ S3. Các cặp còn lại được đối chiếu với ảnh trước khi sửa bản chính của C.

Pose khớp 4 người theo ảnh và ghế trên `wa08`, `wa13`, `wa20`. Hai lượt đồng ý trạng thái của 51/68 điểm. Trong 46 điểm C đánh `visible` và B có tọa độ, 14 điểm chênh tối đa 5 px trên mỗi trục. Các chênh lệch tập trung ở mốc mặt bị khuất và vị trí hông, gối. Ở `wa09`, skeleton `bfbfd55b1e3ce714-p1` trong bản B hiện có 5 điểm `visible` và cả 5 mốc đầu đều `outside`, chưa đủ phạm vi pose. Box người S5 và ảnh `wa09` vẫn thuộc phạm vi OMS và danh sách ảnh Pose. [Hướng dẫn phạm vi Pose](../../docs/GUIDELINE.md#pose-17)

## QC và quyết định bàn giao

**Đề xuất tạm thời cho hồ sơ nhóm là Hold.** Phiếu QC đang có bằng chứng trên 15 ảnh OMS `wa06`–`wa20`. Bản cuối của C qua checker với 0 `ERROR`. Năm cờ `R_PENDING` của C tương ứng năm box trẻ đã xác định từ ảnh và được giữ `can_review=true` theo guideline. Nhóm cần bổ sung XML của A, kiểm lại phạm vi pose `wa09` và chạy checker trên các XML đã gộp trước khi chốt bàn giao. [Phiếu QC](../../qc/qc_form.csv) · [Nhật ký review](../../qc/review_log.csv) · [Rubric](../../RUBRIC.md#release-hold-và-rework)

## Phân công và lệnh chạy lại

- A phụ trách OMS `wa01`–`wa05`, pose `wa01`, `wa03`, `wa04`, `wa05` và gộp bản nộp.
- B phụ trách OMS `wa06`–`wa10`, pose `wa08`, `wa09`, `wa13`, `wa20` và OMS độc lập trên `wa11`, `wa13`, `wa15`, `wa17`.
- C (Đỗ Quốc Học) phụ trách OMS `wa11`–`wa20`, OMS độc lập `wa08`, pose độc lập `wa08`, `wa13`, `wa20`, đối chiếu QC và tổng hợp báo cáo.

Danh sách thành viên và MSSV do nhóm trưởng tổng hợp. [TEAM.md](../../TEAM.md)

Nhóm dùng CVAT Community 2.74.1, Python 3.14.7 và `oms_lab` 1.0.0 cho phần C. Sau khi A đặt `oms.xml` và `pose.xml` của mỗi lượt vào thư mục tương ứng, chạy các lệnh sau từ gốc fork. Khi chuẩn hóa theo thư mục, mỗi lượt dùng đúng hai XML đã gộp.

```text
python -m oms_lab normalize --input exports/before --manifest work/images.jsonl --out work/before
python -m oms_lab check --input work/before --out reports/before --config config/lab.yaml
python -m oms_lab normalize --input exports/after --manifest work/images.jsonl --out work/after
python -m oms_lab check --input work/after --out reports/after --config config/lab.yaml
python -m oms_lab compare --before reports/before --after reports/after --out reports/compare
python -m oms_lab strip-metadata
python -m oms_lab verify-submission
```
