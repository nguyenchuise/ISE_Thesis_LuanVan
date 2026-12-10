# Bản 3.7 (bản nộp): nhật ký biên tập

Nguồn: tệp v3.6 thầy hướng dẫn đã sửa và nhận xét trên Google Drive (8 nhận xét).
Kết quả: `ChuThaiNguyen_DoAnTotNghiep_v3.7.docx` (126 trang khi dựng bằng LibreOffice).

Nội dung, văn phong và dấu câu của bản thầy sửa được giữ nguyên. Chỉ có các thay đổi dưới đây.
Đối chiếu tự động: ngoài 27 khung công thức, mọi đoạn văn khác bản thầy sửa đều khớp với một dòng
trong nhật ký `v37.py` (107 sửa chữ), trừ 190 số trang ở mục lục và danh mục do trường PAGEREF tự cập nhật.

## 1. Nhận xét của thầy

| Vị trí | Nhận xét | Cách xử lý |
| --- | --- | --- |
| Hình 2.1 | Gỡ bỏ màu, tăng size chữ lên 14 | Vẽ lại đen trắng bằng mã (`figs_ch1_ch3.py`), tên ô 14 pt, chữ phụ 11 pt; hình chiếm trọn một trang cùng chú thích |
| Hình 3.1 | Gỡ bỏ màu, tăng size chữ | Đen trắng, chữ in 9-10,5 pt ở khổ 15,24 cm |
| Hình 3.2 | Gỡ bỏ màu, tăng size chữ | Đen trắng; nhãn trung vị dời sang bên phải để không đè cột |
| Hình 3.2 | (nhận xét trống) | Không có nội dung để sửa |
| Khung công thức Mục 4.2.1 | Convert sang | Chuyển sang phương trình Word, cùng cách với 26 khung còn lại |
| Mục 5.5.2 | Format Vietnamese? (ở "22,40") | 22.40 USD và 23.57 USD |
| Bảng 5.13 | Format US (ở "2.476") | Bỏ dấu chấm hàng nghìn: 2476, 2998, 1434, 1737 (khớp cách viết "1171" sẵn có trong bảng) |
| Bảng 6.3 | (nhận xét trống) | Không có nội dung để sửa |

Sau khi xử lý, toàn bộ nhận xét được gỡ khỏi tệp (mốc trong văn bản, `comments*.xml`, `people.xml`).

## 2. Khung công thức

- 27 khung chuyển sang phương trình Word (OMML), viết từ LaTeX qua pandoc 3.1.3 rồi chuẩn hóa (`eqbox.py`).
  Phân số dùng dạng tử/mẫu; giữ nền xanh nhạt và viền trái của khung cũ.
- Mỗi khung là một bảng 1 ô (viền trái xanh đậm, nền xanh nhạt, rộng đúng vùng chữ). Bản trước dùng viền
  đoạn văn; Word vẽ viền theo từng đoạn nên dòng công thức và dòng chữ bị lệch mép. Bảng 1 ô vẽ một khối nên mép thẳng.
- Chữ tiếng Việt trong khung giữ nguyên từng từ (đã đối chiếu tự động 27/27 khung).
- Dấu trừ trong biểu thức là dấu trừ toán học (−) như Word tự đổi khi gõ phương trình;
  dấu "-" trong chữ (Gauss-Markov, Z-score, các nhãn "... - ...") giữ nguyên.
- Thập phân kiểu Việt trong công thức (1,3870; 0,25) là một khối số, không bị chèn khoảng sau dấu phẩy;
  khoảng [0, 1] giữ dấu phẩy liệt kê.
- Tệp đạt kiểm tra lược đồ OOXML (thứ tự phần tử OMML đúng chuẩn; dấu sao mũ dùng ∗ như Word).
- Các phương trình thầy đã tự chuyển trong 4 khung được thay bằng bản dựng chung để thống nhất kiểu chữ.

## 3. Định dạng số tiền

- Số tiền USD viết kiểu Mỹ: 22.40 USD, 0.0022 USD, 30,283.5 USD, 33.31-1,215.50 USD.
- Bảng 5.1, 5.3, 5.4: cột tiền đổi sang kiểu Mỹ; cột hệ số markup, xác suất, phần trăm giữ kiểu Việt.
- Bảng 5.8 (chi phí SLA, số nguyên): bỏ dấu phân cách (24427) để không đọc nhầm thành thập phân.
- Mọi số khác (số hồ sơ, số dòng hàng, hệ số, phần trăm) giữ kiểu Việt như bản thầy sửa.

## 4. Thuật ngữ tiếng Anh trong ngoặc (lần xuất hiện đầu trong thân bài)

closed-form; priority routing; counterfactual; homoskedasticity; residual; robust standard error; log-odds;
calibration; out-of-sample; cross-validation; data leakage; homogeneity of variance; covariance;
independent private values; reverse auction; scoring auction; discrimination; phase diagram;
variance decomposition; post hoc; first-order condition, FOC; grid search; clipping; design effect;
intra-class correlation, ICC. Trong khung Breusch-Pagan/White: heteroskedasticity.
Danh mục ký hiệu: λ(Q) thêm "Capacity shadow price".

## 5. Hình

- 12 hình vẽ lại đen trắng (thang xám, gạch chéo, chấm, kiểu đường) bằng `MaNguon_Python/scripts/bw_style.py`,
  khổ 6,0 inch = 15,24 cm đúng độ rộng in, nên cỡ chữ khai báo là cỡ chữ in ra.
- Hình 5.5 (bản đồ nhiệt) giữ thang màu theo góp ý.
- Số liệu không đổi: các tệp kết quả JSON/PKL chạy lại trùng khớp với bản cũ.
- Hình 2.1 nay sinh bằng mã (`figs_ch1_ch3.py`), nên Phụ lục C cập nhật dòng `figs_ch1_ch3.py`
  thành "Hình 2.1, 3.1, 3.2" và "FIG_1_1, FIG_1_2, FIG_3_1". Bản tương tác cũ vẫn ở `docs/archify/`.

## 6. Tái lập

```bash
cd MaNguon_Python && python run_all.py
cd ../src/v37 && python v37.py <v3.6_thay_sua.docx> v3.7.docx ../../MaNguon_Python/outputs/figures pages_v37.json
```

`pages_v37.json` là số trang của các đích tham chiếu (dựng hai lượt, lượt hai không đổi).
Tệp bật `updateFields`, nên Word sẽ hỏi cập nhật trường khi mở để tính lại số trang theo máy in.

## 7. Lưu ý khi xem

- LibreOffice hiển thị vài ký hiệu OMML khác Word (dấu | điều kiện nghiêng, ngoặc trong chữ có dấu \ ).
  Word hiển thị đúng; nên xuất PDF nộp từ Word.
- Hai đoạn ở Mục 5.2.4 (khoảng tin cậy bootstrap, trọng số số lượng) đang chữ màu xanh lá từ bản 3.4.
  Bản này giữ nguyên màu như yêu cầu không đổi định dạng ngoài các mục đã nêu.
