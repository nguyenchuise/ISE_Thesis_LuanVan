# Nhật ký biên tập bản 3.6

Nguồn: bản v3.5 tác giả đã chỉnh trên Drive. Dựng lại bằng:
`python src/v36/v36.py <v3.5.docx> <v3.6.docx> src/v36/pages_v36.json`

## Phần A (7 mục)
- 2.3.1: "công trình nghiên cứu trước đó" đổi thành "giai đoạn nghiên cứu tiền kỳ".
- 5.1.3: xóa đoạn "Kiểm định gốc (giữ lại để so sánh)".
- Bảng 4.4: thêm ghi chú MAE nội mẫu, kèm MAE kiểm chứng chéo 0,8437 (Mục 4.2.6).
- Bảng 4.5: cột cuối đổi thành "Hệ số chưa chuẩn hóa (ngày/lần)" và nới độ rộng cột (tổng độ rộng giữ nguyên). Thêm ghi chú so với Bảng A.1 (chuẩn hóa theo độ lệch chuẩn của biến giải thích; tỷ số giữa hai bảng ≈ 0,91 ở cả bốn khâu).
- 5.2.3 (khung công thức) và 5.5.2: chú giải 5,10 dòng/hồ sơ và 35,01 USD (7.519 dòng của 1.475 hồ sơ), phân biệt với 5,50 dòng và 34,92 USD trên 8.249 dòng ở Bảng 3.2.
- Bảng B.1 và Bảng C.1: thêm ghi chú theo nguyên văn tác giả.

## Lượt 2: Chương 1-5 (`edits_l2.py`)
Sửa theo từng câu. Mỗi câu được kiểm tra tự động để số liệu và trích dẫn không đổi.
- Chương 1: câu 1.2.2 "Một kết luận không thể bị bác bỏ..."; tách các câu dùng ";" (1.2.1, 1.4, 1.5, 1.6); 1.2.3.
- Chương 2: bỏ "bậc thang" (2.1.7), "Khác biệt so với khung Friedman nằm ở chỗ này:" (2.1.8), "Một ô còn trống trong ma trận định vị..." (2.2.4); bỏ các cấu trúc "chứ không phải" (2.1.2, 2.1.9, 2.1.10, 2.2.2).
- Chương 3: câu mở 3.2.1; 3.1.3; 3.2.2; 3.2.3; 3.2.4.
- Chương 4: câu mở 4.2.4; "Từ số liệu Bảng 4.5 có thể rút ra ba nhận xét"; giảm ":"/";" ở 4.1, 4.2.7, 4.3.1, 4.3.4, 4.4.
- Chương 5: "Đồ án khai báo hai lựa chọn thiết kế"; "Từ Bảng 5.8 có thể rút ra ba kết quả"; câu cost-plus ở 5.2.4; bỏ 7 nhãn đậm đầu đoạn ở 5.2.4, 3 nhãn ở 5.3.5 và câu dẫn "kết luận về H1 như sau"; giảm ":"/";" ở 5.2-5.5.

## Phần B: Chương 6-7 (`ch67.py`)
Viết lại toàn bộ văn xuôi, giữ nguyên bảng và tiêu đề. Đưa 7.3 và 7.4 về dạng danh sách đánh số theo dòng chảy hồ sơ. Viết lại 7.6 (159 từ).

## Kiểm tra
- 57 bảng: nội dung giữ nguyên, trừ tiêu đề cột Bảng 4.5.
- 66 chú thích hình/bảng giữ nguyên. 13 hình (Hình 2.1-5.5): tệp ảnh giữ nguyên.
- Số liệu mất trong toàn văn: chỉ nhãn "Hướng 3" (2 lần). Số liệu thêm vào: các số trong ghi chú Phần A và các số nhắc lại ở 6.1 và 7.6.
- Mục lục 138 đề mục. Số trang đã đối chiếu qua hai lần dựng, kết quả khớp. Tệp hợp lệ về cấu trúc (thứ tự pPr, bookmark, trường).
