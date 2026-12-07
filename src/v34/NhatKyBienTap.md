# Nhật ký biên tập bản 3.4

Bản 3.4 dựng từ bản 3.3 trên Drive (đã gồm các chỉnh sửa của tác giả). Mỗi dòng dưới đây là một cụm chữ được thay; mọi phần khác giữ nguyên.
Script `v34.py` tự kiểm tra rằng mỗi cụm thay thế không thêm và không bớt con số, số mục/bảng/hình hay trích dẫn (Tác giả, năm).

Dựng lại (hai lượt, lượt 2 ghi số trang):

```bash
python src/v34/v34.py v3.3.docx pass1.docx
soffice --headless --convert-to pdf pass1.docx
python src/v32/pages.py pass1.pdf pass1.docx.targets.json pages.json
python src/v34/v34.py v3.3.docx ChuThaiNguyen_DoAnTotNghiep_v3.4.docx pages.json
```

| # | Đoạn | Trước | Sau |
|---|---|---|---|
| 1 | 103 | Việc khai báo này nhằm minh bạch quá trình thực hiện đồ án. | Khai báo này giúp minh bạch quá trình thực hiện đồ án. |
| 2 | 186 | Trong bối cảnh đó, dữ liệu tác nghiệp mà doanh nghiệp tích lũy hằng ngày – thời điểm tiếp nhận hồ sơ, thời gian xử lý từng khâu, giá chào và kết quả thắng thua – là một nguồn lực chưa được khai thác. Khai phá dữ liệu cho phép chuyển nguồn lực này thành công cụ hỗ trợ quyết định: dự báo một hồ sơ sẽ mất bao lâu, ước lượng khả năng thắng ở từng mức giá, và từ đó chọn | Dữ liệu tác nghiệp mà doanh nghiệp tích lũy hằng ngày – thời điểm tiếp nhận hồ sơ, thời gian xử lý từng khâu, giá chào và kết quả thắng thua – vẫn chưa được khai thác. Khai phá dữ liệu biến nguồn này thành công cụ hỗ trợ quyết định: dự báo một hồ sơ sẽ mất bao lâu, ước lượng khả năng thắng ở từng mức giá, rồi chọn |
| 3 | 187 | Đồ án đặt nghiên cứu vào bối cảnh cụ thể của một doanh nghiệp | Đồ án nghiên cứu trường hợp một doanh nghiệp |
| 4 | 196 | Việc phân định rạch ròi phần đã có và phần mở rộng là nguyên tắc xuyên suốt của đồ án này. | Đồ án giữ rõ ranh giới giữa phần kế thừa và phần mở rộng ở mọi bước. |
| 5 | 199 | Cần nêu rõ một giới hạn chung của cả ba bài toán ở giai đoạn trước: kết luận được rút ra bằng cách so sánh mô tả giữa các kịch bản, không phải bằng kiểm định giả thuyết được phát biểu trước khi xem kết quả. Một kết luận không thể bị bác bỏ thì không tạo ra tri thức tích lũy. Việc chuyển từ so sánh mô tả sang kiểm định giả thuyết là thay đổi phương pháp luận quan trọng nhất của đồ án so với nền tảng đã có. | Cả ba bài toán ở giai đoạn trước có chung một giới hạn: kết luận rút ra từ so sánh mô tả giữa các kịch bản, không từ kiểm định giả thuyết phát biểu trước khi xem kết quả. Một kết luận không thể bị bác bỏ thì không tích lũy thành tri thức. Chuyển từ so sánh mô tả sang kiểm định giả thuyết là thay đổi phương pháp luận lớn nhất của đồ án so với nền tảng đã có. |
| 6 | 201 | Về mặt học thuật, bài toán còn có giá trị ở chỗ nó là một trường hợp kiểm nghiệm cho việc chuyển giao các mô hình lý thuyết sang bối cảnh vận hành thực. Tài liệu về định giá đấu thầu cạnh tranh đã có nền tảng vững từ Friedman (1956), nhưng phần lớn nghiên cứu thực nghiệm tập trung vào các cuộc thầu giá trị lớn, ít lần lặp, trong khi bối cảnh phân phối công nghiệp có đặc điểm ngược hẳn. Việc kiểm chứng ranh giới áp dụng của các mô hình này trong bối cảnh tần suất cao, giá trị nhỏ, cạnh tranh đa chiều là đóng góp có tính khái quát. | Về mặt học thuật, bài toán là một phép thử cho việc đưa mô hình lý thuyết vào vận hành thực. Định giá đấu thầu cạnh tranh có nền tảng vững từ Friedman (1956), nhưng phần lớn nghiên cứu thực nghiệm xét các cuộc thầu giá trị lớn, ít lần lặp; phân phối công nghiệp có đặc điểm ngược lại. Kiểm chứng ranh giới áp dụng của các mô hình này khi tần suất cao, giá trị nhỏ và cạnh tranh đa chiều là phần đóng góp có thể khái quát. |
| 7 | 202 | Trong khi đó, chính cấu trúc biến động theo khâu mới là thông tin cần thiết để quyết định can thiệp ở đâu: | Muốn quyết định can thiệp ở đâu thì cần cấu trúc biến động theo khâu: |
| 8 | 204 | Chưa có nghiên cứu nào trên bối cảnh này đặt hai bài toán vào cùng một hàm mục tiêu. | Trong phạm vi tài liệu đã khảo sát, chưa có nghiên cứu nào trong bối cảnh này đặt hai bài toán vào cùng một hàm mục tiêu. |
| 9 | 211 | , nhằm chuyển việc đánh giá khung định giá mở rộng từ so sánh mô tả sang kiểm định thống kê chính thức. |  để đánh giá khung định giá mở rộng bằng kiểm định thống kê thay vì so sánh mô tả. |
| 10 | 213 | Việc đưa giá bóng (shadow price) của năng lực xử lý vào giá chào | Đưa giá bóng (shadow price) của năng lực xử lý vào giá chào sẽ |
| 11 | 226 | Việc khái quát hóa sang doanh nghiệp khác cần được kiểm tra lại bằng chính bộ tiêu chí chẩn đoán mà đồ án đề xuất. | Muốn khái quát hóa sang doanh nghiệp khác, cần kiểm tra lại bằng chính bộ tiêu chí chẩn đoán mà đồ án đề xuất. |
| 12 | 246 | Điểm cần nhấn mạnh về mặt phương pháp luận: hai nhóm biện pháp đầu không thay thế được nhau. | Hai nhóm biện pháp đầu không thay thế được nhau. |
| 13 | 246 | Đồ án sẽ kiểm chứng điểm này bằng dữ liệu thực tại Chương 4. | Chương 4 kiểm chứng điểm này trên dữ liệu thực. |
| 14 | 250 | Trong bối cảnh dữ liệu vận hành có ngoại lai – thời gian xử lý tối đa đạt 24,66 ngày so với trung vị 6,20 ngày – phép co giãn Min–Max sẽ dồn đại đa số quan sát vào một khoảng rất hẹp và làm mất khả năng phân biệt. | Dữ liệu vận hành có ngoại lai – thời gian xử lý tối đa 24,66 ngày so với trung vị 6,20 ngày – nên phép co giãn Min–Max sẽ dồn đại đa số quan sát vào một khoảng rất hẹp và mất khả năng phân biệt. |
| 15 | 257 | Cần nói rõ một điểm kỹ thuật thường bị bỏ qua: hệ số tương quan bội R = √R² là biến đổi đơn điệu của R², nên R bị thổi phồng đúng theo cùng một cách và không khắc phục được thiên lệch này. | Hệ số tương quan bội R = √R² không giải quyết được vấn đề: R là biến đổi đơn điệu của R², nên bị thổi phồng theo đúng cách đó. |
| 16 | 259 | Trong bối cảnh dữ liệu có cấu trúc phân cụm – nhiều dòng hàng cùng thuộc một hồ sơ RFQ – việc phân chia phải thực hiện theo cụm dự án thay vì ngẫu nhiên theo dòng hàng, nếu không thông tin của cùng một hồ sơ sẽ xuất hiện đồng thời ở tập huấn luyện và tập kiểm tra, gây rò rỉ dữ liệu và làm chỉ số tốt lên một cách giả tạo. | Với dữ liệu phân cụm – nhiều dòng hàng cùng thuộc một hồ sơ RFQ – phải chia tập theo cụm dự án chứ không chia ngẫu nhiên theo dòng hàng. Nếu không, thông tin của cùng một hồ sơ xuất hiện ở cả tập huấn luyện lẫn tập kiểm tra, gây rò rỉ dữ liệu và làm chỉ số tốt lên giả tạo. |
| 17 | 271 | Giới hạn cấu trúc của khung này cần được nêu rõ vì nó là điểm khởi đầu cho toàn bộ phần mở rộng của đồ án: P(Win \| p, x) được ước lượng từ hành vi đối thủ đã quan sát trong quá khứ và mặc nhiên coi hành vi đó bất biến trước chính sách giá mới của doanh nghiệp. Nói cách khác, môi trường cạnh tranh được xử lý như ngoại sinh. | Khung này có một giới hạn cấu trúc, và phần mở rộng của đồ án bắt đầu từ đó: P(Win \| p, x) được ước lượng từ hành vi đối thủ trong quá khứ, với giả định ngầm rằng hành vi đó không đổi khi doanh nghiệp đổi chính sách giá. Môi trường cạnh tranh vì vậy là ngoại sinh. |
| 18 | 279 | Cần nói rõ đây là phép ánh xạ – mỗi dòng hàng được coi như một cuộc đấu thầu độc lập với giá trị riêng tư độc lập – chứ không phải một định lý mới; tính hợp lệ của phép ánh xạ là điều đồ án kiểm tra bằng dữ liệu ở Chương 5. | Đây là một phép ánh xạ – mỗi dòng hàng được coi như một cuộc đấu thầu độc lập với giá trị riêng tư độc lập – chứ không phải định lý mới; Chương 5 kiểm tra tính hợp lệ của phép ánh xạ này bằng dữ liệu. |
| 19 | 281 | được SINH RA từ công thức | được sinh ra từ công thức |
| 20 | 287 | là một quy tắc về quyết định TIẾP NHẬN, không phải | là một quy tắc về quyết định tiếp nhận, không phải |
| 21 | 287 | Việc chuyển khái niệm giá bóng từ biến quyết định tiếp nhận sang biến quyết định giá là một bước ánh xạ cần được kiểm chứng chứ không được mặc nhiên thừa nhận. Giả thuyết H2 ở mục 1.3 chính là phát biểu kiểm định được của bước ánh xạ này. | Chuyển khái niệm giá bóng từ biến quyết định tiếp nhận sang biến quyết định giá là một bước ánh xạ phải kiểm chứng, không được mặc nhiên thừa nhận. Giả thuyết H2 ở mục 1.3 là phát biểu kiểm định được của bước này. |
| 22 | 287 | tiêu chí HOÃN (xếp sau trong hàng đợi) thay vì tiêu chí TỪ CHỐI. | tiêu chí hoãn (xếp sau trong hàng đợi) thay vì tiêu chí từ chối. |
| 23 | 297 | Việc khai báo tường minh nhằm xác định rõ ranh giới phạm vi nghiên cứu. | Khai báo tường minh hai hướng này giúp xác định ranh giới phạm vi nghiên cứu. |
| 24 | 309 | Phát biểu chính xác khoảng trống, tách thành ba mệnh đề tương ứng ba bài toán. | Khoảng trống được phát biểu thành ba mệnh đề, mỗi mệnh đề ứng với một bài toán. |
| 25 | 310 | Việc phân rã biến động theo từng khâu và diễn giải cấu trúc biến động đó như một chỉ báo về mức độ ổn định của tổ chức và độ phức tạp của hồ sơ chưa được khai thác trong bối cảnh quy trình báo giá B2B. | Phân rã biến động theo từng khâu, rồi đọc cấu trúc biến động đó như chỉ báo về mức độ ổn định của tổ chức và độ phức tạp của hồ sơ, là hướng chưa được khai thác cho quy trình báo giá B2B. |
| 26 | 313 | Cần phát biểu thận trọng về kỳ vọng. Việc một ô còn trống trong ma trận định vị không tự động có nghĩa là lấp ô đó sẽ cho kết quả tốt hơn. Điều kiện dữ liệu mà mỗi nhánh lý thuyết đòi hỏi – đặc biệt là việc biết phân phối chi phí và số đối thủ – có thể không được thỏa mãn trong bối cảnh nghiên cứu. Đồ án vì vậy đặt hai giả thuyết H1 và H2 ở dạng kiểm định được, chứ không giả định trước rằng chúng đúng. | Một ô còn trống trong ma trận định vị không tự động có nghĩa là lấp ô đó sẽ cho kết quả tốt hơn. Điều kiện dữ liệu mà mỗi nhánh lý thuyết đòi hỏi – nhất là biết phân phối chi phí và số đối thủ – có thể không thỏa mãn trong trường hợp nghiên cứu. Vì vậy đồ án phát biểu H1 và H2 ở dạng kiểm định được, không giả định trước rằng chúng đúng. |
| 27 | 325 | Cần nêu rõ một giới hạn về phạm vi áp dụng của quy trình này. CRISP-DM được thiết kế cho chu trình khai phá dữ liệu, phù hợp trọn vẹn với BT1 và BT2. Tuy nhiên bốn công việc | Quy trình này có giới hạn về phạm vi áp dụng. CRISP-DM được thiết kế cho chu trình khai phá dữ liệu, nên khớp trọn vẹn với BT1 và BT2. Bốn công việc |
| 28 | 349 | và yêu cầu giữ biên lợi nhuận trong bối cảnh khách hàng luôn có phương án so sánh từ nhà cung cấp khác. | và yêu cầu giữ biên lợi nhuận khi khách hàng luôn có báo giá của nhà cung cấp khác để so sánh. |
| 29 | 360 | – chính là dạng bài toán mà | – là dạng bài toán mà |
| 30 | 360 | Ngược lại, chính tần suất này khiến việc cân nhắc thủ công từng trường hợp là bất khả thi trên thực tế. | Cũng vì tần suất này mà cân nhắc thủ công từng trường hợp là không khả thi. |
| 31 | 367 | Nói cách khác, kết quả thắng thua thay đổi mạnh theo cạnh tranh trong khi biến quyết định – mức giá – gần như đứng yên. | Kết quả thắng thua thay đổi mạnh theo cạnh tranh, còn biến quyết định – mức giá – gần như đứng yên. |
| 32 | 368 | Việc phân định hai khả năng này bằng dữ liệu là một trong những mục tiêu của đồ án. | Đồ án dùng dữ liệu để phân định hai khả năng này. |
| 33 | 373 | Đáng chú ý, đây cũng chính là khâu thực hiện quyết định định giá. Nghĩa là nguồn lực khan hiếm về thời gian và nguồn lực ra quyết định về giá là cùng một nguồn lực. | Pricing cũng là khâu ra quyết định giá. Nguồn lực khan hiếm về thời gian và nguồn lực ra quyết định giá vì vậy là một. |
| 34 | 378 | sẽ không mô tả đúng đánh đổi mà doanh nghiệp thực sự đối mặt. Đây chính là khoảng trống mà đồ án hướng tới: | sẽ không mô tả đúng đánh đổi mà doanh nghiệp đang gặp. Đồ án nhắm vào khoảng trống này: |
| 35 | 391 | Hệ quả cần nêu rõ ở mọi phát biểu định lượng: | Hệ quả áp dụng cho mọi phát biểu định lượng: |
| 36 | 407 | Hai đường tính thời gian tổng không nhằm mục đích chọn ra đường tốt hơn, mà nhằm kiểm tra tính nhất quán. | Hai đường tính thời gian tổng dùng để kiểm tra tính nhất quán, không để chọn đường tốt hơn. |
| 37 | 412 | Điểm cần nêu trước về mặt phương pháp: bước 3 được thiết kế để phân biệt hai vấn đề thường bị đồng nhất. | Bước 3 tách hai vấn đề thường bị đồng nhất. |
| 38 | 412 | Kết quả của bước kiểm tra này được trình bày tại mục 4.2.5. | Mục 4.2.5 trình bày kết quả của bước này. |
| 39 | 416 | Việc dùng cả ba nhằm bảo đảm kết luận không phụ thuộc vào giả định phân phối chuẩn, | Dùng cả ba để kết luận không phụ thuộc vào giả định phân phối chuẩn, |
| 40 | 438 | Việc cộng gộp bốn khâu đã che mất hiện tượng này, | Cộng gộp bốn khâu đã che mất hiện tượng này, |
| 41 | 438 | Cũng cần giải thích một điểm dễ gây thắc mắc: | Một điểm dễ gây thắc mắc: |
| 42 | 439 | Đồng thời, cần phát biểu thẳng: tách theo khâu không cải thiện độ chính xác dự báo thời gian tổng một cách đáng kể. Giá trị của việc tách theo khâu | Tách theo khâu không cải thiện đáng kể độ chính xác dự báo thời gian tổng. Giá trị của cách tách theo khâu |
| 43 | 449 | Nói cách khác, sau khi tính đến độ phức tạp của hồ sơ, hồ sơ nào đã chậm ở các khâu trước thì khâu Pricing được làm nhanh hơn | Sau khi tính đến độ phức tạp của hồ sơ, hồ sơ nào đã chậm ở các khâu trước thì được khâu Pricing xử lý nhanh hơn |
| 44 | 459 | Đây là điểm cần nêu rõ vì hai lớp bài toán này đòi hỏi phương pháp và chỉ số đánh giá hoàn toàn khác nhau. | Phân biệt này quan trọng vì hai lớp bài toán đòi hỏi phương pháp và chỉ số đánh giá khác hẳn nhau. |
| 45 | 463 | Việc đưa một biến vào mô hình cần có lý do kinh tế, không chỉ vì biến đó sẵn có trong dữ liệu. | Mỗi biến đưa vào mô hình phải có lý do kinh tế, không chỉ vì sẵn có trong dữ liệu. |
| 46 | 466 | thời gian xử lý DỰ BÁO từ BT1 | thời gian xử lý dự báo từ BT1 |
| 47 | 476 | Không chỉ nhóm giá, năng lực nhà cung cấp và quan hệ khách hàng có ý nghĩa thống kê đúng dấu kỳ vọng, mà cả cường độ cạnh tranh và nhóm năng lực xử lý cũng mang dấu âm và có ý nghĩa thống kê ở mức 1%: | Ngoài nhóm giá, năng lực nhà cung cấp và quan hệ khách hàng, cường độ cạnh tranh và nhóm năng lực xử lý cũng mang dấu âm và có ý nghĩa ở mức 1%: |
| 48 | 476 | Cả ba khớp dấu kỳ vọng đã nêu trước ở Bảng 4.8. Tổng cộng 10 trên 13 hệ số có ý nghĩa ở mức 5%, và toàn bộ đúng dấu kỳ vọng. | Cả ba khớp dấu kỳ vọng nêu trước ở Bảng 4.8. Có 10 trên 13 hệ số có ý nghĩa ở mức 5%, và tất cả đều đúng dấu kỳ vọng. |
| 49 | 495 | mới là tín hiệu giá thực sự. | mới là tín hiệu giá mang thông tin. |
| 50 | 509 | Trả lời câu hỏi về dạng hàm: hàm mục tiêu là phi tuyến theo giá. | Hàm mục tiêu phi tuyến theo giá. |
| 51 | 509 | Kết quả kiểm chứng trình bày tại mục 5.2.1. | Mục 5.2.1 trình bày kết quả kiểm chứng. |
| 52 | 511 | Việc triển khai đòi hỏi hai tham số không quan sát trực tiếp được: | Triển khai nghiệm này cần hai tham số không quan sát trực tiếp được: |
| 53 | 516 | Việc dùng bốn phương pháp không nhằm chọn ra phương pháp đúng mà nhằm đo độ rộng của khoảng bất định: | Bốn phương pháp dùng để đo độ rộng của khoảng bất định, không để chọn ra phương pháp đúng: |
| 54 | 519 | Cần đọc đúng nội dung thông tin của từng mặt. | Mỗi mặt mang một loại thông tin khác nhau. |
| 55 | 522 | việc nhận thêm một hồ sơ vào hàng đợi làm tăng | nhận thêm một hồ sơ vào hàng đợi làm tăng |
| 56 | 529 | Chênh lệch kết quả giữa hai nhánh chính là đóng góp riêng | Chênh lệch kết quả giữa hai nhánh là đóng góp riêng |
| 57 | 536 | và việc dò lưới cho kết quả đúng | và dò lưới cho kết quả đúng |
| 58 | 543 | Điểm cần thấy ngay từ hiệu chỉnh: đặc tả B và đặc tả C cùng là dạng tỷ lệ theo giá vốn, nhưng khác nhau về MỨC của cận. | Hiệu chỉnh cho thấy ngay một điểm: đặc tả B và đặc tả C cùng là dạng tỷ lệ theo giá vốn, nhưng khác nhau về mức của cận. |
| 59 | 561 | Ba giới hạn của đặc tả C cần nêu cùng lúc. | Đặc tả C có ba giới hạn. |
| 60 | 574 | Kết luận này cần được đặt đúng phạm vi. Trong đánh giá tĩnh một kỳ, quyết định giá được đưa ra SAU khi | Kết luận này giới hạn trong khung đánh giá tĩnh. Trong đánh giá tĩnh một kỳ, quyết định giá được đưa ra sau khi |
| 61 | 574 | bằng đúng 40,68% dưới MỌI chính sách giá | bằng đúng 40,68% dưới mọi chính sách giá |
| 62 | 582 | là kết quả MÔ PHỎNG phản thực | là kết quả mô phỏng phản thực |
| 63 | 585 | quyết định giá diễn ra SAU khi | quyết định giá diễn ra sau khi |
| 64 | 586 | cộng chênh lệch vào giá trị QUAN SÁT: | cộng chênh lệch vào giá trị quan sát: |
| 65 | 586 | và mô phỏng chỉ đóng vai trò tạo ra chênh lệch phản thực. | và mô phỏng chỉ tạo ra chênh lệch phản thực. |
| 66 | 588 | phần thời gian TỔNG quy được | phần thời gian tổng quy được |
| 67 | 592 | đóng vai trò trọng số của chi phí vi phạm | làm trọng số của chi phí vi phạm |
| 68 | 606 | khi nó điều khiển THỨ TỰ tiếp nhận, không khi nó điều khiển MỨC giá. | khi nó điều khiển thứ tự tiếp nhận, không khi nó điều khiển mức giá. |
| 69 | 610 | việc dời thời gian chờ từ hồ sơ giá trị thấp sang hồ sơ giá trị cao bảo vệ xác suất thắng ở nơi mỗi điểm xác suất đáng giá nhất – đây là nguồn chính của mức tăng lợi nhuận. | dời thời gian chờ từ hồ sơ giá trị thấp sang hồ sơ giá trị cao giúp bảo vệ xác suất thắng ở nơi mỗi điểm xác suất đáng giá nhất; đây là nguồn chính của mức tăng lợi nhuận. |
| 70 | 611 | kết quả tinh tế hơn và cần phát biểu chính xác. | kết quả cần đọc kỹ hơn. |
| 71 | 611 | thời gian chờ TRUNG BÌNH của nhóm | thời gian chờ trung bình của nhóm |
| 72 | 611 | cơ chế bảo vệ CAM KẾT của nhóm nhạy cảm | cơ chế bảo vệ cam kết của nhóm nhạy cảm |
| 73 | 614 | cho quyết định HOÃN thay vì TỪ CHỐI. | cho quyết định hoãn thay vì từ chối. |
| 74 | 620 | theo lợi nhuận GỘP kỳ vọng | theo lợi nhuận gộp kỳ vọng |
| 75 | 622 | việc hoãn hồ sơ theo ngưỡng giá bóng tạo thêm vi phạm nhiều hơn lợi nhuận nó bảo vệ. | hoãn hồ sơ theo ngưỡng giá bóng tạo thêm vi phạm nhiều hơn phần lợi nhuận nó bảo vệ. |
| 76 | 624 | bền vững về DẤU trên toàn dải k | bền vững về dấu trên toàn dải k |
| 77 | 624 | Về ĐỘ LỚN, lợi ích | Về độ lớn, lợi ích |
| 78 | 630 | để quyết định THỨ TỰ xử lý | để quyết định thứ tự xử lý |
| 79 | 635 | và việc áp hai chính sách giá khác nhau cho các dòng hàng trong cùng một hồ sơ là không khả thi về mặt vận hành. | và áp hai chính sách giá khác nhau cho các dòng hàng trong cùng một hồ sơ là không khả thi về vận hành. |
| 80 | 647 | Chương 4 và Chương 5 đưa tới một bức tranh có cả kết quả âm lẫn kết quả dương, và giá trị của chương này nằm ở việc giải thích vì sao chúng cùng đúng. | Chương 4 và Chương 5 cho cả kết quả âm lẫn kết quả dương; chương này giải thích vì sao chúng cùng đúng. |
| 81 | 647 | mỗi trụ cột được chống đỡ bởi bằng chứng từ nhiều hơn một bài toán. | mỗi trụ cột dựa trên bằng chứng từ nhiều hơn một bài toán. |
| 82 | 655 | chúng đo miền chi phí của ĐỐI THỦ, trong khi mức giá mà doanh nghiệp đạt được trong thực tế phản ánh mức giá mà KHÁCH HÀNG chấp nhận | chúng đo miền chi phí của đối thủ, trong khi mức giá mà doanh nghiệp đạt được trong thực tế phản ánh mức giá mà khách hàng chấp nhận |
| 83 | 658 | Cần phát biểu đúng mức về sự phục hồi này, vì ba lý do. | Sự phục hồi này cần đọc đúng mức, vì ba lý do. |
| 84 | 658 | nói cách khác, sự khác biệt quyết định giữa B và C là MỨC của δ, | tức khác biệt quyết định giữa B và C là mức của δ, |
| 85 | 662 | Tuy vậy, cần phát biểu đúng mức: đây là mối liên hệ | Đây là mối liên hệ |
| 86 | 662 | Chính vì giới hạn nội sinh này, | Vì giới hạn nội sinh này, |
| 87 | 668 | hành động thực tế là HOÃN chứ không phải TỪ CHỐI. | hành động thực tế là hoãn chứ không phải từ chối. |
| 88 | 682 | Bài học phương pháp quan trọng nhất của đồ án được củng cố, chứ không bị thay thế, bởi kết quả mô phỏng. | Kết quả mô phỏng củng cố bài học phương pháp lớn nhất của đồ án. |
| 89 | 697 | Định vị lại một cách trung thực, năm đóng góp sau đứng vững. | Sau khi có kết quả, năm đóng góp sau vẫn đứng vững. |
| 90 | 713 | Tổng hợp lại, bốn mảng kết quả hội tụ về một kết luận: | Bốn mảng kết quả hội tụ về một kết luận: |
| 91 | 720 | mô hình cân bằng THUẦN GIÁ chưa sẵn sàng | mô hình cân bằng thuần giá chưa sẵn sàng |
| 92 | 725 | Cần phát biểu đúng mức về con số +13,91%: | Con số +13,91% cần đọc đúng mức: |
| 93 | 732 | vận hành ở chế độ XẾP THỨ TỰ, | vận hành ở chế độ xếp thứ tự, |
| 94 | 274 | Mỗi bên tối ưu ĐỒNG THỜI trước | Mỗi bên tối ưu đồng thời trước |
| 95 | 478 | Nguồn nội sinh (endogeneity) chính là độ phức tạp | Nguồn nội sinh (endogeneity) là độ phức tạp |
| 96 | 508 | Việc hai cách cho cùng nghiệm là bằng chứng rằng | Hai cách cho cùng nghiệm là bằng chứng rằng |
| 97 | 557 | phần chênh khoảng 2 điểm chính là độ lạc quan | phần chênh khoảng 2 điểm tương ứng với độ lạc quan |
| 98 | 673 | Nhưng để xếp THỨ TỰ, | Nhưng để xếp thứ tự, |
| 99 | 732 | Giới hạn cần nêu thẳng: | Giới hạn: |
