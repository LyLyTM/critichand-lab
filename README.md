# critichand-lab

Census kiểm chứng headline của arXiv:2612.43640 (*Video Diffusion Models
as Critics: Learning 3D Hand Reconstruction from Unlabeled Video*,
Liang/Wang/Ouyang/Pan, nộp 27/12/2026) bằng số học hữu tỉ (`Fraction`),
thư viện chuẩn thuần. Không chạy hệ gốc.

Abstract in: với **một giờ** video egocentric không nhãn, CriticHand cải
thiện các model tái tạo tay 3D off-the-shelf tốt nhất hiện nay, giảm lỗi
tay 3D camera-space **33–74%**, đồng thời cải thiện trên domain chưa thấy
khi thích ứng; huấn luyện chung với dữ liệu có nhãn cải thiện thêm trên
domain không nhãn và "largely preserving" độ chính xác trên domain có
nhãn. Abstract không in lỗi tuyệt đối hai phía (đơn vị gì), đầu nào của
khoảng ứng model/domain nào, tên model bị cải thiện và tên video
diffusion critic, tên benchmark/domain, n frame/video/người trong một
giờ và n mẫu test, mức cải thiện trên domain unseen, mức "largely
preserving", seed/CI.

## Phát hiện chính

- **Khoảng 33–74% rất rộng và không neo**: phần lỗi còn lại 67% xuống
  26%, tức baseline gấp 1,4925x tới 3,8462x lỗi sau thích ứng; đầu cao
  gấp 2,2424x đầu thấp, phần còn lại chênh 2,5769x. Cùng một khoảng:
  baseline 100 giảm 74% còn 26 — vẫn thua baseline 30 chỉ giảm 33% còn
  20,1. Model yếu nhất được cải thiện nhiều nhất theo % vẫn có thể là
  model tệ nhất sau thích ứng; baseline yếu gấp hơn 3,8462x baseline
  mạnh thì giảm 74% vẫn thua model mạnh *chưa* thích ứng. Lỗi tuyệt đối
  hai phía không được in nên không xếp hạng được gì từ headline.
- **Mean của khoảng phụ thuộc số model/domain k không in**: nếu cả hai
  cực trị đều đạt, k=2 thì mean đúng 53,50%, k=3 mean trong
  [46,67%; 60,33%], k=5 trong [41,20%; 65,80%], k=10 trong
  [37,10%; 69,90%]. Abstract chỉ nói "models" số nhiều — không biết
  khoảng này là 2 model hay 10 ô model×domain, và đầu 74% có thể là
  một ô duy nhất.
- **Làm tròn nguyên**: 33% thật là [32,5; 33,5)%, 74% là [73,5; 74,5)% —
  phần còn lại thật (66,5; 67,5]% và (25,5; 26,5]%.
- **"Một giờ" không phải mẫu số**: 86.400–216.000 frame tại 24–60 fps,
  nhưng frame liên tiếp tương quan mạnh — khử tương quan 1/5/30 giây
  thì tối đa 3.600/720/120 mẫu độc lập. Một giờ của một người/một cảnh
  hay nhiều người/nhiều cảnh cũng không được in, nên độ đa dạng dữ liệu
  thích ứng không khôi phục được.
- **Camera-space có thể là sửa bias vị trí, không phải khớp hình tay**:
  nếu lỗi RMS phân rã thành bias camera-space cố định + phần còn lại
  vuông góc và chỉ bias được sửa, giảm 74% đòi bias ban đầu chiếm ít
  nhất 96,56% lỗi RMS, giảm 33% đòi ít nhất 74,24%. Tức headline tương
  thích với việc chủ yếu sửa lệch vị trí/độ sâu toàn cục trong khi hình
  dạng tay gần như không đổi — abstract không in lỗi root-aligned hay
  phân rã thành phần để loại trừ khả năng này.
- **Ba tuyên bố định tính không con số**: domain unseen "improving",
  huấn luyện chung "further improves", "largely preserving" — cải thiện
  epsilon và suy giảm tới sát ngưỡng "largely" đều khớp nguyên văn.
  Ba tuyên bố cùng thuận lợi, kể cả độc lập, sign p = 1/8 = 0,125.
- **n cho z=1,96 phụ thuộc độ phân tán không in**: giảm 33% cần n≈8,8
  cặp ghép nếu SD chênh = 0,5×lỗi baseline, n≈35,3 nếu SD = 1,0×;
  giảm 74% cần n≈1,8–7,0. n mẫu test và độ phân tán đều trống.

## Chạy

```bash
python3 -m unittest -v   # 14 test
python3 benchmark.py     # 6 bảng census
```

## English summary

Exact-arithmetic census of arXiv:2612.43640 (CriticHand). The 33–74%
camera-space 3D hand error reduction is unanchored: remaining error
67%→26% (1.4925x–3.8462x), and a baseline of 100 cut by 74% (26) still
loses to a baseline of 30 cut by 33% (20.1). The mean over k models or
domains is only pinned at k=2 (53.50%) and widens to [37.10%, 69.90%]
at k=10, with k unprinted. "One hour" is 86,400–216,000 frames but at
most 120–3,600 decorrelated samples, and under an orthogonal RMS
decomposition a 74% cut is compatible with fixing a fixed camera-space
bias that initially made up at least 96.56% of the error. The unseen-
domain and "largely preserving" claims carry no numbers. Pure standard
library, 14 tests.
