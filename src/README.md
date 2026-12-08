# Mã bài làm

Đặt mã công cụ hoặc thí nghiệm bonus trong thư mục này nếu nhóm thực hiện. Ghi lệnh chạy, đầu vào và kết quả có thể tái hiện trong báo cáo.

## Overlap Audit (`src/overlap_audit.py`)

Đối chiếu tự động Overlap giữa 2 annotator cho OMS (`IoU`, `seat`, `age`, `belt`) và Pose (`17 keypoints`, `seat`):

```bash
# OMS overlap
python -m src.overlap_audit --mode oms --xml-a path/to/oms_a.xml --xml-b path/to/oms_b.xml --images d22_wa08.jpg d22_wa11.jpg --out work/overlap_oms.csv

# Pose overlap
python -m src.overlap_audit --mode pose --xml-a path/to/pose_a.xml --xml-b path/to/pose_b.xml --images d22_wa08.jpg d22_wa13.jpg d22_wa20.jpg --out work/overlap_pose.csv

# Chạy unit tests
python -m pytest -q tests/test_overlap_audit.py
```
