# Nhật ký biên tập bản 3.5

Bản 3.5 dựng từ bản 3.4 trên Drive (đã gồm phần Tóm tắt và Lời cam đoan tác giả sửa), theo 5 lượt quét trong hướng dẫn. Mỗi dòng là một cụm được thay; phần còn lại giữ nguyên.
Script `v35.py` kiểm tra rằng mỗi cụm thay thế không thêm, không bớt con số, số mục/bảng/hình hay trích dẫn (ngoại lệ duy nhất: thêm "Bảng 3.3" khi thay "Đọc dòng cuối của bảng"). Ngoài bảng dưới, script đổi 30 chỗ "mục 1.2" thành "Mục 1.2" (giữ "các mục 5.1–5.4") và đưa bookmark mục lục của tiêu đề ABSTRACT về đúng tiêu đề.

```bash
python src/v35/v35.py v3.4.docx pass1.docx
soffice --headless --convert-to pdf pass1.docx
python src/v32/pages.py pass1.pdf pass1.docx.targets.json pages.json
python src/v35/v35.py v3.4.docx ChuThaiNguyen_DoAnTotNghiep_v3.5.docx pages.json
```

Chỉ số đoạn là thứ tự toàn cục của đoạn (w:p) trong document.xml của bản 3.4 trên Drive.

| # | Đoạn | Trước | Sau |
|---|---|---|---|
| 1 | 100 | Tại doanh nghiệp phân phối vật tư liên kết, phụ trợ (C-parts) và vật tư bảo trì công nghiệp – tiêu hao (B2B) được khảo sát, | Tại doanh nghiệp B2B được khảo sát, chuyên phân phối vật tư liên kết, phụ trợ (C-parts) và vật tư bảo trì, tiêu hao công nghiệp (MRO), |
| 2 | 101 | Kết quả phân tích thời gian xử lý thấy rằng | Kết quả phân tích thời gian xử lý cho thấy |
| 3 | 102 | chưa đủ cơ sở minh chứng khẳng định quan hệ nhân quả | chưa đủ cơ sở khẳng định quan hệ nhân quả |
| 4 | 103 | biên độ giá tiền lịch sử | biên độ giá lịch sử |
| 5 | 103 | tại mức giá cũ trước đó) | tại mức giá cũ) |
| 6 | 104 | 7,5-12,3 | 7,5–12,3 |
| 7 | 104 | dữ liệu lịch sử đã dấu kín | dữ liệu lịch sử đã ẩn danh |
| 8 | 453 | hằng ngày – thời điểm tiếp nhận hồ sơ, thời gian xử lý từng khâu, giá chào và kết quả thắng thua – vẫn | hằng ngày (thời điểm tiếp nhận hồ sơ, thời gian xử lý từng khâu, giá chào và kết quả thắng thua) vẫn |
| 9 | 459 | đang bỏ lại biên lợi nhuận ở | chưa khai thác hết biên lợi nhuận ở |
| 10 | 463 | công trình nghiên cứu độc lập trước đó của tác giả | giai đoạn nghiên cứu tiền kỳ của tác giả |
| 11 | 504 | dựa trên dữ liệu – dự báo thời gian xử lý, dự báo xác suất thắng và tối ưu giá báo thầu có xét năng lực xử lý – cho quy trình báo giá B2B của doanh nghiệp nghiên cứu. | dựa trên dữ liệu cho quy trình báo giá B2B của doanh nghiệp nghiên cứu, gồm dự báo thời gian xử lý, dự báo xác suất thắng và tối ưu giá báo thầu có xét năng lực xử lý. |
| 12 | 517 | trở lên – mức phân biệt | trở lên, là mức phân biệt |
| 13 | 523 | xử lý – giả thuyết H2 – trên | xử lý (giả thuyết H2) trên |
| 14 | 524 | nhánh giả dược nâng giá | nhánh giả dược (placebo) nâng giá |
| 15 | 533 | đều là hiệu chỉnh chứ không phải nhận dạng. | đều là hiệu chỉnh, chưa đạt mức nhận dạng. |
| 16 | 535 | Do đó các kết luận định tính – thứ tự các khâu, dấu của hệ số, cấu trúc biến động – bền vững hơn từng con số tuyệt đối cụ thể. | Do đó, các kết luận định tính (thứ tự các khâu, dấu của hệ số, cấu trúc biến động) bền vững hơn từng con số tuyệt đối. |
| 17 | 536 | hai trường bổ sung – số đối thủ | hai trường bổ sung là số đối thủ |
| 18 | 536 | từ Sourcing) – cùng một | từ Sourcing), cùng một |
| 19 | 536 | Vì vậy các kết quả | Vì vậy, các kết quả |
| 20 | 537 | thời điểm chào giá – khách hàng nêu | thời điểm chào giá, tức là khách hàng đã nêu |
| 21 | 540 | đối tượng nghiên cứu – doanh nghiệp, quy trình báo giá, hệ thống dữ liệu – và dùng | đối tượng nghiên cứu (doanh nghiệp, quy trình báo giá, hệ thống dữ liệu) và dùng |
| 22 | 573 | có ngoại lai – thời gian xử lý tối đa 24,66 ngày so với trung vị 6,20 ngày – nên | có ngoại lai (thời gian xử lý tối đa 24,66 ngày so với trung vị 6,20 ngày), nên |
| 23 | 579 | Nguyên nhân nằm trong định nghĩa – thêm | Nguyên nhân nằm ngay trong định nghĩa: thêm |
| 24 | 582 | Với dữ liệu phân cụm – nhiều dòng hàng cùng thuộc một hồ sơ RFQ – phải chia tập theo cụm dự án chứ không chia ngẫu nhiên theo dòng hàng. | Với dữ liệu phân cụm, khi nhiều dòng hàng cùng thuộc một hồ sơ RFQ, cần chia tập theo cụm dự án thay vì chia ngẫu nhiên theo dòng hàng. |
| 25 | 598 | độ lệch chuẩn tuyệt đối không phải thước đo phù hợp | độ lệch chuẩn tuyệt đối không phù hợp làm thước đo |
| 26 | 605 | Môi trường cạnh tranh vì vậy là ngoại sinh. Đây là mô hình tối ưu một phía, không phải mô hình cân bằng. | Vì vậy, môi trường cạnh tranh được xem là ngoại sinh, và đây là mô hình tối ưu một phía thay vì mô hình cân bằng. |
| 27 | 609 | là nội sinh – nó được suy ra từ chính bài toán tối ưu của đối thủ, chứ không lấy từ dữ liệu quá khứ. | là nội sinh, tức được suy ra từ chính bài toán tối ưu của đối thủ thay vì lấy từ dữ liệu quá khứ. |
| 28 | 613 | Cách vận hành hóa tự nhiên | Cách cụ thể hóa tự nhiên |
| 29 | 613 | phép ánh xạ – mỗi dòng hàng được coi như một cuộc đấu thầu độc lập với giá trị riêng tư độc lập – chứ không | phép ánh xạ, trong đó mỗi dòng hàng được coi như một cuộc đấu thầu độc lập với giá trị riêng tư độc lập, chứ không |
| 30 | 615 | xây dựng từ công thức – tức giá lịch sử, hoặc | xây dựng từ công thức, tức giá lịch sử hoặc |
| 31 | 619 | Khi quyết định không phải nhận hay từ chối mà là xử lý hồ sơ nào trước, | Khi câu hỏi chuyển từ nhận hay từ chối sang xử lý hồ sơ nào trước, |
| 32 | 621 | Điểm quan trọng về mặt vận hành: cơ chế bid-price control ở dạng nguyên bản là một quy tắc về quyết định tiếp nhận, không phải quy tắc về mức giá. Nó trả lời câu hỏi có nên nhận yêu cầu này hay không, chứ không trả lời câu hỏi nên chào bao nhiêu. | Về mặt vận hành, cơ chế bid-price control ở dạng nguyên bản là một quy tắc về quyết định tiếp nhận: nó trả lời câu hỏi có nên nhận yêu cầu này hay không, nhưng không cho biết nên chào giá bao nhiêu. |
| 33 | 621 | khác nhau về bản chất – từ chối giải phóng năng lực, còn hoãn chỉ dời chi phí chờ sang chính hồ sơ bị hoãn – và Mục 5.3 | khác nhau về bản chất: từ chối giải phóng năng lực, còn hoãn chỉ dời chi phí chờ sang chính hồ sơ bị hoãn. Mục 5.3 |
| 34 | 626 | (customized pricing) – tình huống | (customized pricing), tức tình huống |
| 35 | 626 | vận hành hóa trực tiếp hướng tiếp cận này, đồng thời bổ sung yêu cầu hiệu chuẩn xác suất và kiểm chứng giả dược. | cụ thể hóa trực tiếp hướng tiếp cận này, đồng thời bổ sung yêu cầu hiệu chuẩn xác suất và kiểm định đối chứng giả lập (placebo test, trong đồ án gọi gọn là nhánh giả dược). |
| 36 | 629 | đặt kỷ luật kiểm chứng – giả dược, tách tập theo cụm, khoảng tin cậy – ở mọi bước nối. | áp dụng các bước kiểm chứng (nhánh giả dược, tách tập theo cụm, khoảng tin cậy) ở mọi bước nối. |
| 37 | 632 | và việc ước lượng nó là một đề tài riêng. | và ước lượng hàm điểm là một đề tài riêng. |
| 38 | 663 | kiểm chứng giả dược | kiểm định đối chứng giả lập |
| 39 | 686 | liên tục với công trình trước của tác giả | liên tục với giai đoạn nghiên cứu tiền kỳ của tác giả |
| 40 | 706 | đòi hỏi – nhất là biết phân phối chi phí và số đối thủ – có thể không thỏa mãn | đòi hỏi, nhất là phải biết phân phối chi phí và số đối thủ, có thể không được thỏa mãn |
| 41 | 706 | Vì vậy đồ án | Vì vậy, đồ án |
| 42 | 712 | kiểm chứng giả dược | kiểm định đối chứng giả lập (placebo) |
| 43 | 712 | phân phối công nghiệp – gồm việc đối sánh | phân phối công nghiệp, bao gồm đối sánh |
| 44 | 713 | vùng tham số – độ nhạy thời gian của khách hàng và chi phí vi phạm cam kết – trong đó | vùng tham số (độ nhạy thời gian của khách hàng và chi phí vi phạm cam kết) trong đó |
| 45 | 718 | Bốn công việc cốt lõi của bài toán thứ ba – dẫn xuất nghiệm cân bằng, xây dựng giá bóng của năng lực, đánh giá phản thực giữa các chính sách giá, và thiết kế thực nghiệm có kiểm soát – không thuộc bất kỳ pha nào của CRISP-DM. Chúng thuộc phạm vi vận trù học và kinh tế lượng ứng dụng. | Bốn công việc cốt lõi của bài toán thứ ba gồm dẫn xuất nghiệm cân bằng, xây dựng giá bóng của năng lực, đánh giá phản thực giữa các chính sách giá và thiết kế thực nghiệm có kiểm soát. Các công việc này không thuộc pha nào của CRISP-DM mà thuộc phạm vi vận trù học và kinh tế lượng ứng dụng. |
| 46 | 719 | Vì vậy đồ án | Vì vậy, đồ án |
| 47 | 719 | trục thứ nhất – xác suất thắng – là | trục thứ nhất (xác suất thắng) là |
| 48 | 719 | tính liên tục với công trình trước, | tính liên tục với giai đoạn nghiên cứu tiền kỳ, |
| 49 | 792 | xếp thứ tự – đề xuất, chưa thực hiện trong phạm vi đồ án | xếp thứ tự (đề xuất, chưa thực hiện trong phạm vi đồ án) |
| 50 | 794 | mọi con số ở Chương 4 và Chương 5 vì vậy là | vì vậy, mọi con số ở Chương 4 và Chương 5 là |
| 51 | 799 | vật tư bảo trì – sửa chữa – vận hành (MRO) | vật tư bảo trì, sửa chữa và vận hành (MRO) |
| 52 | 800 | Mỗi hồ sơ RFQ vì vậy đồng thời là | Vì vậy, mỗi hồ sơ RFQ đồng thời là |
| 53 | 801 | Vì vậy đồ án xem thời gian xử lý và giá chào là hai mặt của cùng một quy trình, chứ không phải hai bài toán tách rời. | Vì vậy, đồ án xem thời gian xử lý và giá chào là hai mặt của cùng một quy trình thay vì hai bài toán tách rời. |
| 54 | 817 | không độc lập với nhau – chúng phân cụm theo hồ sơ. | không độc lập với nhau mà phân cụm theo hồ sơ. |
| 55 | 819 | Quyết định định giá trong phân phối công nghiệp không phải quyết định chiến lược hiếm gặp mà là quyết định tác nghiệp tần suất cao. | Quyết định định giá trong phân phối công nghiệp là quyết định tác nghiệp có tần suất cao, khác với các quyết định chiến lược hiếm gặp. |
| 56 | 819 | 220 khách hàng – trung bình | 220 khách hàng, trung bình |
| 57 | 848 | Cấu trúc này – tần suất cao, giá trị mỗi quyết định nhỏ, tổng tích lũy lớn – là | Cấu trúc tần suất cao, giá trị mỗi quyết định nhỏ nhưng tổng tích lũy lớn là |
| 58 | 848 | kỳ 299 ngày – tương đương khoảng 10.100 quyết định mỗi năm – trở thành | kỳ 299 ngày (tương đương khoảng 10.100 quyết định mỗi năm) trở thành |
| 59 | 874 | Đọc dòng cuối của bảng: khi | Số liệu ở hàng cuối Bảng 3.3 cho thấy khi |
| 60 | 874 | còn biến quyết định – mức giá – gần như đứng yên. | còn biến quyết định là mức giá thì gần như đứng yên. |
| 61 | 875 | đang bỏ lại biên lợi nhuận trên bàn ở | chưa khai thác hết biên lợi nhuận ở |
| 62 | 879 | nhưng 565 trên 1.500 hồ sơ – tương đương 37,67% – vượt | nhưng 565/1.500 hồ sơ (37,67%) vượt |
| 63 | 880 | Nguồn lực khan hiếm về thời gian và nguồn lực ra quyết định giá vì vậy là một. | Vì vậy, nguồn lực khan hiếm về thời gian cũng là nguồn lực ra quyết định giá. |
| 64 | 920 | trên toàn bộ dữ liệu – chênh lệch 0,38 điểm phần trăm cho thấy việc khuyết dữ liệu | trên toàn bộ dữ liệu; chênh lệch 0,38 điểm phần trăm cho thấy dữ liệu khuyết |
| 65 | 921 | các kết luận định tính – thứ tự các khâu, dấu của hệ số, cấu trúc biến động, chiều của tương quan – bền vững hơn | các kết luận định tính (thứ tự các khâu, dấu của hệ số, cấu trúc biến động, chiều của tương quan) bền vững hơn |
| 66 | 934 | so với công trình trước là | so với giai đoạn nghiên cứu tiền kỳ là |
| 67 | 965 | Áp dụng biến đổi cho một vấn đề không phải của nó có thể làm kết quả xấu đi. | Áp dụng một biến đổi cho vấn đề mà nó không được thiết kế để xử lý có thể làm kết quả xấu đi. |
| 68 | 968 | Hướng thứ nhất –  | Hướng thứ nhất:  |
| 69 | 968 | việc so sánh độ lệch chuẩn | so sánh độ lệch chuẩn |
| 70 | 969 | Hướng thứ hai –  | Hướng thứ hai:  |
| 71 | 970 | Hướng thứ ba –  | Hướng thứ ba:  |
| 72 | 1030 | Hai thước đo cho hai kết luận khác nhau, và cả hai đều đúng. | Giá trị tuyệt đối và giá trị tương đối dẫn đến hai kết luận khác nhau, và cả hai đều đúng. |
| 73 | 1030 | Nghĩa là Pricing tiêu tốn nhiều thời gian nhất, nhưng Sales là khâu mà thời gian xử lý khó đoán nhất so với mức trung bình của chính nó. | Như vậy, Pricing tiêu tốn nhiều thời gian nhất, còn Sales có độ phân tán tương đối cao nhất so với mức trung bình của chính nó. |
| 74 | 1066 | bác bỏ lựa chọn của công trình trước. | bác bỏ lựa chọn của giai đoạn nghiên cứu tiền kỳ. |
| 75 | 1066 | p = 0,553 – giả định | p = 0,553, nghĩa là giả định |
| 76 | 1066 | Biến đổi logarit – vốn được chọn ở giai đoạn trước để ổn định phương sai – thực chất | Biến đổi logarit, vốn được chọn ở giai đoạn trước để ổn định phương sai, thực chất |
| 77 | 1067 | Vấn đề thật của mô hình không nằm ở phương sai mà ở phân phối phần dư: | Vấn đề thật của mô hình xuất phát từ phân phối phần dư thay vì phương sai: |
| 78 | 1067 | Logarit khắc phục được điều này – bất đối xứng giảm còn 0,199 – nhưng với cái giá là vi phạm giả định khác. | Logarit khắc phục được điều này (bất đối xứng giảm còn 0,199) nhưng lại vi phạm một giả định khác. |
| 79 | 1107 | Ba quan sát từ Bảng 4.5. | Từ số liệu Bảng 4.5 có thể rút ra ba nhận xét. |
| 80 | 1107 | giải thích kém nhất – biến động của Sales phần lớn không được năm biến độc lập nắm bắt. | giải thích kém nhất; năm biến độc lập không nắm bắt được phần lớn biến động của Sales. |
| 81 | 1107 | (0,619 ngày mỗi lần làm rõ) – một đòn bẩy | (0,619 ngày mỗi lần làm rõ). Đây là một đòn bẩy |
| 82 | 1107 | lúc hồ sơ vào, không phải tác động trực tiếp | lúc hồ sơ vào, thay vì tác động trực tiếp |
| 83 | 1108 | bốn khâu – chênh lệch 0,77% | bốn khâu, tức chênh lệch 0,77% |
| 84 | 1108 | nằm ở chẩn đoán cấu trúc biến động, không nằm ở dự báo. | chủ yếu nằm ở chẩn đoán cấu trúc biến động thay vì dự báo. |
| 85 | 1108 | giá trị của BT1 cũng không nằm ở biến TAT dự báo chuyển sang BT2: | giá trị của BT1 cũng ít đến từ biến TAT dự báo chuyển sang BT2: |
| 86 | 1108 | đòn bẩy vận hành cụ thể – số lần làm rõ bản vẽ – yếu tố | đòn bẩy vận hành cụ thể là số lần làm rõ bản vẽ, yếu tố |
| 87 | 1170 | Cấu trúc biến động vì vậy không phải bốn mức khác nhau, mà là một khâu tách biệt và ba khâu tương đồng. | Vì vậy, cấu trúc biến động gồm một khâu tách biệt và ba khâu tương đồng, thay vì bốn mức khác nhau. |
| 88 | 1171 | Phần còn lại – 47,4% – đến từ | Phần còn lại (47,4%) đến từ |
| 89 | 1171 | không thuộc về bất kỳ khâu riêng lẻ nào, mà thuộc về xu hướng đồng biến động: | không thuộc về khâu riêng lẻ nào mà xuất phát từ xu hướng đồng biến động: |
| 90 | 1174 | xử lý nhanh hơn – phù hợp | xử lý nhanh hơn, phù hợp |
| 91 | 1177 | Mức biến động khác nhau rõ rệt giữa các khâu – tình huống thứ hai. | Tình huống thứ hai: mức biến động khác nhau rõ rệt giữa các khâu. |
| 92 | 1178 | Hiệp phương sai chiếm tỷ trọng lớn – tình huống thứ ba. | Tình huống thứ ba: hiệp phương sai chiếm tỷ trọng lớn. |
| 93 | 1178 | Can thiệp cục bộ ở một khâu – kể cả khâu Pricing là nút thắt về thời gian tuyệt đối – sẽ chỉ chạm tới một phần biến thiên, | Can thiệp cục bộ ở một khâu, kể cả khâu Pricing là nút thắt về thời gian tuyệt đối, chỉ tác động đến một phần biến thiên; |
| 94 | 1179 | Hai khâu gần như không tương quan – tình huống thứ tư chỉ đúng ở bề mặt. | Tình huống thứ tư (hai khâu gần như không tương quan) chỉ đúng ở bề mặt. |
| 95 | 1179 | chứ không phải hai khâu vận hành độc lập. | thay vì hai khâu vận hành độc lập. |
| 96 | 1179 | Khung diễn giải ở Bảng 4.2 vì vậy không được | Vì vậy, khung diễn giải ở Bảng 4.2 không nên được |
| 97 | 1179 | (độ sâu hàng đợi), không phải tương quan gần bằng không. | (độ sâu hàng đợi), không dựa vào tương quan gần bằng không. |
| 98 | 1185 | có thể hiệu chuẩn – hai điều kiện | có thể hiệu chuẩn; đây là hai điều kiện |
| 99 | 1218 | Đây là cơ chế khiến BT1 trở thành đầu vào bắt buộc của BT2 chứ không phải một bài toán song song độc lập. | Cơ chế này khiến BT1 trở thành đầu vào bắt buộc của BT2 thay vì một bài toán song song độc lập. |
| 100 | 1324 | chỉ số cạnh tranh giá – tức chào rẻ hơn tương đối so với giá mục tiêu – có | chỉ số cạnh tranh giá (tức chào rẻ hơn tương đối so với giá mục tiêu) có |
| 101 | 1325 | Phát hiện quan trọng.  | (xóa) |
| 102 | 1325 | quan hệ khách hàng, cường độ cạnh tranh và nhóm | quan hệ khách hàng, cả cường độ cạnh tranh và nhóm |
| 103 | 1326 | nhân với 0,730 – giảm | nhân với 0,730, tức giảm |
| 104 | 1327 | Phát biểu đúng mức theo phương pháp luận kinh tế lượng. | Giới hạn diễn giải theo kinh tế lượng. |
| 105 | 1327 | của độ phức tạp – số cấp phê duyệt, số lần làm rõ bản vẽ thông qua TAT dự báo – nhưng | của độ phức tạp (số cấp phê duyệt, số lần làm rõ bản vẽ thông qua TAT dự báo) nhưng |
| 106 | 1328 | Kết luận về kênh thời gian phản hồi vì vậy nhạy với cách chốt biến kết quả, và đây là lý do thứ hai – bên cạnh nội sinh – để | Vì vậy, kết luận về kênh thời gian phản hồi nhạy với cách chốt biến kết quả. Đây là lý do thứ hai, bên cạnh nội sinh, để |
| 107 | 1352 | so với 853 thực tế – dự báo cao hơn 3,16% | so với 853 thực tế, tức cao hơn 3,16% |
| 108 | 1355 | trên cùng tập kiểm tra – cao hơn | trên cùng tập kiểm tra, cao hơn |
| 109 | 1386 | AUC 0,7187 – cao hơn | AUC 0,7187, cao hơn |
| 110 | 1387 | xác suất thắng thấp hơn – một liên hệ có hệ quả | xác suất thắng thấp hơn; liên hệ này có hệ quả |
| 111 | 1405 | TAT_pred của BT1 – đã dùng làm biến của BT2 – và | TAT_pred của BT1 (đã dùng làm biến của BT2) và |
| 112 | 1410 | được vận hành hóa trên | được cụ thể hóa trên |
| 113 | 1416 | trên miền giá khảo sát – hàm lồi | trên miền giá khảo sát: hàm lồi |
| 114 | 1423 | bốn phương pháp độc lập – phương pháp mô-men | bốn phương pháp độc lập: phương pháp mô-men |
| 115 | 1424 | của H1 – kiểm định đối chiếu hai mặt. | của H1: kiểm định đối chiếu hai mặt. |
| 116 | 1426 | kết quả có nội dung – nhưng là nội dung về mô hình, không phải về thị trường. | kết quả có nội dung, nhưng nội dung đó nói về mô hình thay vì về thị trường. |
| 117 | 1427 | (giữ nguyên từ bản trước để so sánh) | (giữ lại để so sánh) |
| 118 | 1433 | Hai lựa chọn thiết kế cần khai báo. Thứ nhất, | Đồ án khai báo hai lựa chọn thiết kế. Thứ nhất, |
| 119 | 1433 | và nội sinh hóa giá bóng vào chi phí | và đưa giá bóng vào chi phí |
| 120 | 1435 | không thể quy công cho cơ chế được thiết kế. | không thể khẳng định tác động đến từ cơ chế được thiết kế. |
| 121 | 1436 | Đồ án áp dụng kiểm chứng giả dược theo | Đồ án áp dụng kiểm định đối chứng giả lập (placebo test) theo |
| 122 | 1437 | Đây là yêu cầu bắt buộc, không phải bước kiểm tra tùy chọn. | Đồ án coi đây là yêu cầu bắt buộc. |
| 123 | 1439 | dải [P5; P95] này là biên kẹp cho mọi chính sách ở dạng thực tế. | dải [P5; P95] này là biên giới hạn cho mọi chính sách ở dạng thực tế: khuyến nghị nằm ngoài dải được đưa về biên trên hoặc biên dưới gần nhất, gọi gọn là kẹp biên. |
| 124 | 1534 | δ_C ≈ 0,99 – lớn hơn | δ_C ≈ 0,99, lớn hơn |
| 125 | 1534 | Đây là kênh qua đó lợi thế phi giá được nội sinh hóa vào đặc tả cân bằng. | Qua kênh này, lợi thế phi giá được đưa vào đặc tả cân bằng. |
| 126 | 1556 | mỗi dòng hàng – tương đương 5,9% | mỗi dòng hàng, tương đương 5,9% |
| 127 | 1556 | Ở mức hiệu chỉnh này giá bóng | Ở mức hiệu chỉnh này, giá bóng |
| 128 | 1634 | Mọi uplift dưới đây vì vậy có | Vì vậy, mọi uplift dưới đây có |
| 129 | 1638 | nằm ngoài dải – với các dòng này, | nằm ngoài dải; với các dòng này, |
| 130 | 1639 | hệ số BT2 – mỗi lần lặp rút lại bộ hệ số từ phân phối chuẩn nhiều chiều với ma trận hiệp phương sai ước lượng – khoảng tin cậy | hệ số BT2 (mỗi lần lặp rút lại bộ hệ số từ phân phối chuẩn nhiều chiều với ma trận hiệp phương sai ước lượng), khoảng tin cậy |
| 131 | 1639 | tại giá lịch sử – thay vì lợi nhuận thực nhận – uplift | tại giá lịch sử (thay vì lợi nhuận thực nhận), uplift |
| 132 | 1640 | Đồ án vì vậy giữ | Vì vậy, đồ án giữ |
| 133 | 1641 | ra ngoài dải – trung vị markup đề xuất trước khi kẹp là 1,800, so với P95 lịch sử 1,3863 – nên bị kẹp trần. | ra ngoài dải (trung vị markup đề xuất trước khi kẹp là 1,800, so với P95 lịch sử 1,3863) nên chạm biên trên. |
| 134 | 1641 | xuống dưới sàn – trung vị 1,076, thấp hơn P5 lịch sử – và | xuống dưới sàn (trung vị 1,076, thấp hơn P5 lịch sử) và |
| 135 | 1641 | không phải sản phẩm của cơ chế cân bằng mà của cơ chế kẹp: | chủ yếu đến từ cơ chế kẹp biên thay vì cơ chế cân bằng: |
| 136 | 1641 | Thay N lai bằng N thực tế không cứu được hai đặc tả này: đặc tả A còn kẹp 78,0%, đặc tả B kẹp 100,0%. Thất bại nằm ở cách xác định cận trên, không ở số đối thủ. | Thay N lai bằng N thực tế cũng không khắc phục được hạn chế của hai đặc tả này: đặc tả A vẫn có 78,0% khuyến nghị chạm biên trên, đặc tả B có 100,0% chạm biên dưới. Thất bại xuất phát từ cách xác định cận trên, ít phụ thuộc vào số đối thủ. |
| 137 | 1642 | bằng giá dự trữ – tích hợp vị thế phi giá và giá mục tiêu – tỷ lệ | bằng giá dự trữ (tích hợp vị thế phi giá và giá mục tiêu), tỷ lệ |
| 138 | 1643 | có 2 đối thủ bị kẹp trần | có 2 đối thủ chạm biên trên |
| 139 | 713 | và mặt phẳng chuyển pha. | và mặt phẳng chuyển pha (bản đồ phân vùng tham số). |
| 140 | 1688 | Mặt (1) – hành vi | Mặt (1): hành vi |
| 141 | 1689 | Mặt (2a) – mức giá | Mặt (2a): mức giá |
| 142 | 1689 | với p < 0,0001 – mức giá tối ưu | với p < 0,0001, nghĩa là mức giá tối ưu |
| 143 | 1689 | Tuy nhiên độ dốc | Tuy nhiên, độ dốc |
| 144 | 1689 | Phát biểu đúng mức: khung tối ưu | Xét trong giới hạn dữ liệu, khung tối ưu |
| 145 | 1690 | Mặt (2b) – đặc tả C | Mặt (2b): đặc tả C |
| 146 | 1690 | để minh bạch chứ không tính nó vào kết luận kiểm định. | để minh bạch và không tính vào kết luận kiểm định. |
| 147 | 1691 | Kết luận kiểm định H1. | Từ ba mặt trên, kết luận về H1 như sau. |
| 148 | 1695 | có xét năng lực – cộng giá bóng λ(Q) vào giá vốn trước khi tối ưu – cho | có xét năng lực (cộng giá bóng λ(Q) vào giá vốn trước khi tối ưu) cho |
| 149 | 1695 | 2,05 USD – đúng giá trị trung bình của λ(Q) trên tập kiểm tra – và | 2,05 USD, đúng bằng giá trị trung bình của λ(Q) trên tập kiểm tra, và |
| 150 | 1697 | Kết luận kiểm định trên dữ liệu tĩnh: hệ quả | Trên dữ liệu tĩnh, hệ quả |
| 151 | 1697 | chạm được vào chỉ tiêu thứ hai của hàm mục tiêu hai chiều đã nêu ở mục 5.5.1. | cải thiện được chỉ tiêu thứ hai của hàm mục tiêu hai chiều sẽ trình bày ở Mục 5.5.1. |
| 152 | 1697 | Đánh giá tĩnh vì vậy tính đủ | Vì vậy, đánh giá tĩnh tính đủ |
| 153 | 1697 | trên dữ liệu quan sát – tức nếu | trên dữ liệu quan sát; nếu |
| 154 | 1734 | phân phối tam giác – nó không có | phân phối tam giác, nên không có |
| 155 | 1737 | trong quy trình – tại pha Sales-WBS, nơi quyết định hồ sơ nào được Pricing xử lý trước – thì | trong quy trình (tại pha Sales-WBS, nơi quyết định hồ sơ nào được Pricing xử lý trước) thì |
| 156 | 1739 | Khung này có một điểm mù cấu trúc – quyết định | Khung này có một hạn chế về cấu trúc: quyết định |
| 157 | 1739 | Vì vậy nó không thể đo | Vì vậy, khung tĩnh không thể đo |
| 158 | 1746 | do chờ – tính từ | do chờ, tính từ |
| 159 | 1826 | Ba kết quả đọc được ngay từ Bảng 5.8. | Từ Bảng 5.8 có thể rút ra ba kết quả. |
| 160 | 1826 | tác động lên giá – P2, P3, P6 – để nguyên | tác động lên giá (P2, P3, P6) để nguyên |
| 161 | 1826 | khối lượng việc – chẳng hạn số lần làm rõ bản vẽ – chứ không chỉ sắp xếp lại thứ tự. | khối lượng việc (chẳng hạn số lần làm rõ bản vẽ) thay vì chỉ sắp xếp lại thứ tự. |
| 162 | 1865 | cách hiệu chỉnh) – âm, đúng như kết quả tĩnh ở Mục 5.2.6, vì | cách hiệu chỉnh). Kết quả âm này khớp với kết quả tĩnh ở Mục 5.2.6, vì |
| 163 | 1865 | giá của λ – cùng loại | giá của λ, cùng loại |
| 164 | 1865 | Kết luận: giá bóng tạo giá trị khi nó điều khiển thứ tự tiếp nhận, không khi nó điều khiển mức giá. | Như vậy, giá bóng tạo giá trị khi điều khiển thứ tự tiếp nhận, nhưng không tạo giá trị khi điều khiển mức giá. |
| 165 | 1896 | van Ryzin (2004) – nhận vào làn nhanh khi giá trị vượt giá bóng của suất xử lý – nhưng | van Ryzin (2004), tức nhận vào làn nhanh khi giá trị vượt giá bóng của suất xử lý, nhưng |
| 166 | 1896 | vẫn chịu vi phạm – tức chi phí | vẫn chịu vi phạm, nên chi phí |
| 167 | 1943 | Để đọc đúng mặt phẳng chuyển pha, | Để diễn giải mặt phẳng chuyển pha cho đúng, |
| 168 | 1943 |  Ba kết quả nổi bật. | (xóa) |
| 169 | 1944 | hàng k = 0 – trường hợp cực đoan khi khách hàng hoàn toàn không phạt phản hồi chậm – G2 | hàng k = 0 (trường hợp cực đoan khi khách hàng hoàn toàn không phạt phản hồi chậm), G2 |
| 170 | 1945 | Diễn giải: khi chi phí | Nguyên nhân là khi chi phí |
| 171 | 1947 | Hệ quả cho đồ án: vì β_TAT | Vì β_TAT |
| 172 | 1947 | của khách hàng – chỉ nhận dạng được bằng thực nghiệm – và | của khách hàng (chỉ nhận dạng được bằng thực nghiệm) và |
| 173 | 1949 | Bốn giới hạn được khai báo. Thứ nhất, | Thứ nhất, |
| 174 | 1949 | mô hình hàng đợi – các khoảng tin cậy hẹp ở Bảng 5.9 vì vậy không được đọc như | mô hình hàng đợi; vì vậy, các khoảng tin cậy hẹp ở Bảng 5.9 không nên được hiểu là |
| 175 | 1980 | Các kết quả không rời rạc mà khớp vào nhau. | Các kết quả khớp vào nhau thành một chuỗi. |
| 176 | 1980 | Kết luận hợp nhất: giá chào là đòn bẩy cho biên lợi nhuận, còn điều phối tiếp nhận là đòn bẩy cho năng lực – và hai đòn bẩy cần được đồng bộ chứ không thay thế cho nhau. | Kết luận chung: giá chào tác động đến biên lợi nhuận, còn điều phối tiếp nhận tác động đến năng lực; hai đòn bẩy này cần chạy đồng bộ thay vì thay thế cho nhau. |
| 177 | 1982 | ở Mục 2.3.4 – thí điểm có kiểm soát: thiết kế | ở Mục 2.3.4 (thí điểm có kiểm soát), gồm thiết kế |
| 178 | 1988 | trước khi chạy – chỉ tiêu bảo vệ (guardrail metric) theo cách hiểu của | trước khi chạy, theo khái niệm chỉ tiêu bảo vệ (guardrail metric) của |
| 179 | 2023 | Thiết kế ba nhánh – đối chứng, can thiệp và giả dược nâng giá đều – cần | Thiết kế ba nhánh (đối chứng, can thiệp và giả dược nâng giá đều) cần |
| 180 | 2026 | nhưng đặc tả C – khi nội sinh hóa cận dự trữ cấp dòng hàng – phục hồi tính nội suy. | nhưng đặc tả C phục hồi tính nội suy khi tích hợp cận dự trữ cấp dòng hàng. |
| 181 | 2035 | phải được nội sinh hóa vào miền chi phí | phải được đưa vào miền chi phí |
| 182 | 2046 | Ba mảnh bằng chứng độc lập | Ba bằng chứng độc lập |
| 183 | 2046 | xác suất 1/N – tối đa 50% khi N = 2, và | xác suất 1/N (tối đa 50% khi N = 2), và |
| 184 | 2049 | vượt trần (85% bị kẹp, | vượt trần (85% chạm biên trên, |
| 185 | 2049 | chỉ còn δ/N – quá nhỏ – và mọi | chỉ còn δ/N, quá nhỏ, nên mọi |
| 186 | 2049 | Thay N lai bằng N thực tế không cứu được A và B (kẹp 78% và 100%), xác nhận rằng vấn đề nằm ở cận trên chứ không ở số đối thủ. | Thay N lai bằng N thực tế cũng không khắc phục được hạn chế của A và B (tỷ lệ kẹp biên 78% và 100%), cho thấy vấn đề xuất phát từ cận trên thay vì số đối thủ. |
| 187 | 2051 | cấp dòng hàng – Market_Reserve_Bound – là đại lượng | cấp dòng hàng (Market_Reserve_Bound), đại lượng |
| 188 | 2051 | lợi thế phi giá" – gần với | lợi thế phi giá", gần với |
| 189 | 2052 | Sự phục hồi này cần đọc đúng mức, vì ba lý do. | Sự phục hồi này cần được diễn giải thận trọng vì ba lý do. |
| 190 | 2052 | Thành công của C vì vậy là | Vì vậy, thành công của C là |
| 191 | 2052 | 99% khuyến nghị vẫn bị kẹp trần. | 99% khuyến nghị vẫn chạm biên trên. |
| 192 | 2052 | (độ dốc FOC −0,370) chứ không trong hành vi quan sát. | (độ dốc FOC −0,370), còn hành vi quan sát thì không thể hiện quy luật này. |
| 193 | 2055 | Thời gian phản hồi vì vậy là | Vì vậy, thời gian phản hồi là |
| 194 | 2055 | hay chứng nhận – và nó nối trực tiếp | hay chứng nhận; điểm này nối trực tiếp |
| 195 | 2056 | \|β_Queue\| – bao gồm cả trường hợp cực đoan k = 0,0 – để | \|β_Queue\|, bao gồm cả trường hợp cực đoan k = 0,0, để |
| 196 | 2058 | được xử lý – bất kể | được xử lý, bất kể |
| 197 | 2071 | không chạm được vào hàng đợi | không tác động đến hàng đợi |
| 198 | 2076 | Đây đúng là bản chất | Điều này phù hợp với bản chất |
| 199 | 2076 | hàng đợi Pricing – vì sau đó, như BT3 cho thấy, không còn đòn bẩy nào chạm được vào thời gian chờ. | hàng đợi Pricing, vì sau thời điểm đó, như BT3 cho thấy, không còn đòn bẩy nào tác động được đến thời gian chờ. |
| 200 | 2076 | Quy tắc G2 – chỉ số ưu tiên dạng ATC với trọng số λ_U(Q) – khắc phục | Quy tắc G2, chỉ số ưu tiên dạng ATC với trọng số λ_U(Q), khắc phục |
| 201 | 2098 | giữa các hồ sơ – và chính khác biệt về giá trị kỳ vọng, độ nhạy cam kết và thời gian còn lại tới hạn chót là thứ quy tắc G2 khai thác. | giữa các hồ sơ. Quy tắc G2 khai thác chính khác biệt về giá trị kỳ vọng, độ nhạy cam kết và thời gian còn lại tới hạn chót. |
| 202 | 2101 | 600 USD – chênh nhau | 600 USD, chênh nhau |
| 203 | 2101 | phải được vận hành ở cấp dòng hàng – điều mà đặc tả C làm được nhờ | phải được áp dụng ở cấp dòng hàng, và đặc tả C làm được điều này nhờ |
| 204 | 2120 | theo k – độ nhạy thời gian của khách hàng: trong | theo k (độ nhạy thời gian của khách hàng): trong |
| 205 | 2120 | từ chối có lý do – nhưng khi đó, quy tắc phải tính | từ chối có lý do. Tuy nhiên, khi đó quy tắc phải tính |
| 206 | 2122 | Không có nhánh giả dược, đánh giá tĩnh sẽ kết luận rằng thành phần năng lực tạo thêm 1,05 điểm phần trăm lợi nhuận – trong khi toàn bộ là hiệu ứng nâng giá. | Nếu không có nhánh giả dược, đánh giá tĩnh sẽ kết luận rằng thành phần năng lực tạo thêm 1,05 điểm phần trăm lợi nhuận, trong khi toàn bộ mức này là hiệu ứng nâng giá. |
| 207 | 2122 | cho phép quy công chính xác cho phân luồng thay vì cho λ trong giá. | cho phép xác định chính xác rằng hiệu quả đến từ phân luồng thay vì từ λ trong giá. |
| 208 | 2133 | Toàn bộ uplift trong đồ án – kể cả kết quả mô phỏng – là | Toàn bộ uplift trong đồ án, kể cả kết quả mô phỏng, là |
| 209 | 2135 | Đặc điểm quyết định kết quả – lợi thế phi giá lớn, biên lợi nhuận mỗi dòng hàng nhỏ so với chi phí xử lý, danh mục dị chất – có thể | Các đặc điểm quyết định kết quả (lợi thế phi giá lớn, biên lợi nhuận mỗi dòng hàng nhỏ so với chi phí xử lý, danh mục dị chất) có thể |
| 210 | 2135 | Vì vậy đóng góp khái quát được của đồ án không phải kết quả số, mà là bộ tiêu chí chẩn đoán và quy trình kiểm chứng ở Chương 7. | Vì vậy, đóng góp có thể khái quát của đồ án chủ yếu là bộ tiêu chí chẩn đoán và quy trình kiểm chứng ở Chương 7, ít dựa vào các kết quả số. |
| 211 | 2143 | trên nhánh giả dược, chứ không phải mức vượt trên hiện trạng. | trên nhánh giả dược, thay vì mức vượt trên hiện trạng. |
| 212 | 2146 | giữa các khâu – tồn tại một yếu tố | giữa các khâu, cho thấy tồn tại một yếu tố |
| 213 | 2146 | (khoảng 0,6 ngày mỗi lần tại Pricing), không phải độ chính xác dự báo. | (khoảng 0,6 ngày mỗi lần tại Pricing) hơn là độ chính xác dự báo. |
| 214 | 2147 | đúng dấu kỳ vọng – là liên hệ | đúng dấu kỳ vọng; đây là liên hệ |
| 215 | 2147 | Hệ số markup không phải tín hiệu giá; | Hệ số markup không mang tín hiệu giá; |
| 216 | 2148 | còn C – cận dự trữ cấp dòng hàng và số đối thủ thực tế – phục hồi | còn C (cận dự trữ cấp dòng hàng và số đối thủ thực tế) phục hồi |
| 217 | 2149 | từ 37,67% xuống 36,0% – 32,2%. | từ 37,67% xuống còn 36,0% và 32,2% ở hai kịch bản. |
| 218 | 2150 | sử dụng giá bóng – không tạo giá trị khi gắn vào giá chào, tạo giá trị | sử dụng giá bóng: không tạo giá trị khi gắn vào giá chào, nhưng tạo giá trị |
| 219 | 2170 | phải được đồng bộ – giá bóng điều khiển thứ tự xử lý, xác suất thắng | phải được đồng bộ: giá bóng điều khiển thứ tự xử lý, còn xác suất thắng |
| 220 | 2172 | cổng ba bước kiểm tra | bảng kiểm ba bước kiểm tra |
| 221 | 2173 | Cổng ba bước | Bảng kiểm ba bước |
| 222 | 2175 | Cổng ba bước | Bảng kiểm ba bước |
| 223 | 244 | Cổng ba bước | Bảng kiểm ba bước |
| 224 | 439 | Cổng ba bước | Bảng kiểm ba bước |
| 225 | 2174 | không nằm ở dẫn xuất nghiệm – phần đó có sẵn trong tài liệu – mà ở việc phát hiện | thường không đến từ dẫn xuất nghiệm (phần này có sẵn trong tài liệu) mà từ việc phát hiện |
| 226 | 2200 | Quy tắc sử dụng được điều chỉnh so với bản trước. | Quy tắc sử dụng bảng kiểm như sau. |
| 227 | 2200 | chưa sẵn sàng – nhưng không | chưa sẵn sàng, nhưng không |
| 228 | 2200 | một đặc tả nội sinh hóa lợi thế phi giá | một đặc tả đưa lợi thế phi giá |
| 229 | 2200 | mọi uplift đo được là sản phẩm của cơ chế kẹp. | mọi uplift đo được chủ yếu do cơ chế kẹp biên tạo ra. |
| 230 | 2200 | nhưng không ở N = 2 (kẹp 99%), nên nó nên được dùng làm neo tham chiếu cho cơ hội có từ ba đối thủ trở lên, không thay thế CBPO. | nhưng không đạt ở N = 2 (99% chạm biên trên), nên chỉ nên dùng làm neo tham chiếu cho cơ hội có từ ba đối thủ trở lên và không thay thế CBPO. |
| 231 | 2202 | (CBPO) – chính sách duy nhất | (CBPO), chính sách duy nhất |
| 232 | 2222 | Con số +13,91% cần đọc đúng mức: đây là lợi nhuận kỳ vọng theo mô hình trên tập kiểm tra, không phải hiệu ứng nhân quả đã đo. | Con số +13,91% cần được diễn giải thận trọng: đây là lợi nhuận kỳ vọng theo mô hình trên tập kiểm tra, chưa phải hiệu ứng nhân quả đã đo. |
| 233 | 2227 | hai chỉ tiêu riêng – bộ lọc đo bằng tỷ lệ vi phạm và thời gian chờ của hồ sơ giá trị cao, khung định giá đo bằng biên lợi nhuận – thay vì | hai chỉ tiêu riêng (bộ lọc đo bằng tỷ lệ vi phạm và thời gian chờ của hồ sơ giá trị cao, khung định giá đo bằng biên lợi nhuận) thay vì |
| 234 | 2228 | Khác với phân luồng – vốn chỉ sắp xếp lại thời gian chờ – giảm | Khác với phân luồng (vốn chỉ sắp xếp lại thời gian chờ), giảm |
| 235 | 2229 | Bộ lọc vì vậy nên vận hành | Vì vậy, bộ lọc nên vận hành |
| 236 | 2229 | một lần vi phạm – ngưỡng hòa vốn khoảng 149 USD, | một lần vi phạm; ngưỡng hòa vốn là khoảng 149 USD, |
| 237 | 2259 | trực tiếp k – tham số | trực tiếp k, tham số |
| 238 | 2287 | kết thúc với một bức tranh có điều kiện hơn nhưng hữu ích hơn. | kết thúc với các kết luận có điều kiện rõ ràng hơn nhưng hữu ích hơn. |
| 239 | 2288 | Đóng góp bền vững nhất nằm ở kỷ luật phương pháp: | Đóng góp bền vững nhất là các nguyên tắc phương pháp: |
| 240 | 2288 | đối chứng bằng giả dược trước khi quy công cho cơ chế | đối chứng bằng nhánh giả dược trước khi quy kết hiệu quả cho cơ chế |
