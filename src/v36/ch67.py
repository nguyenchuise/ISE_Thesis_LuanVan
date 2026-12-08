# -*- coding: utf-8 -*-
"""Ban 3.6 - Luot 1: viet lai van xuoi Chuong 6 va Chuong 7 (giu nguyen bang 6.1-6.4, 7.1-7.5 va tieu de).
T[g] = van ban moi cua doan g (chi so toan cuc trong ban v3.5 tren Drive); toan bo doan duoc dat lai thanh chu thuong
(bo nhan dam dau doan). LIST73 / LIST74: danh sach danh so thu cong, sap theo dong chay ho so tu tiep nhan den dinh gia."""

T = {}

# ---------------- CHUONG 6 ----------------
T[2028] = (
    "Kết quả của Chương 4 và Chương 5 có cả chiều âm lẫn chiều dương. Ở tầng cân bằng, hai đặc tả thuần giá A và B "
    "suy biến với tỷ lệ kẹp biên 85% và 100%. Khi tích hợp cận dự trữ cấp dòng hàng, đặc tả C hạ tỷ lệ này xuống 32,4% "
    "và phục hồi tính nội suy. Ở tầng năng lực, giá bóng gắn trực tiếp vào giá chào chỉ đạt −0,18 điểm phần trăm so với "
    "nhánh giả dược trên dữ liệu tĩnh. Cũng giá bóng đó, khi được dùng làm tiêu chí phân luồng tại pha Sales-WBS, giúp "
    "cơ chế đồng bộ vượt nhánh giả dược từ +1,91 đến +6,56 điểm phần trăm lợi nhuận ròng trong mô phỏng liên kỳ. "
    "Ba trụ cột dưới đây lần lượt giải thích từng cặp kết quả trái chiều này, và mỗi trụ cột đều dựa trên bằng chứng "
    "từ hơn một bài toán (Bảng 6.1).")

T[2048] = (
    "Doanh nghiệp thắng 74,9% số dòng hàng ở tầng cạnh tranh thấp và 52,8% ở tầng cao. Trong cân bằng đối xứng, mỗi "
    "nhà thầu chỉ thắng với xác suất 1/N, tối đa 50% khi N = 2, trong khi số đối thủ thực tế ghi nhận từ CRM ở tầng "
    "thấp đúng bằng 2. Phép ablation ở Mục 4.3.6 cho kết quả cùng chiều. Khi loại toàn bộ biến giá, mô hình vẫn đạt "
    "AUC 0,7187. Hành vi định giá lịch sử cũng hầu như không phản ứng với số đối thủ, với độ dốc −0,0033 (p = 0,169).")

T[2049] = (
    "Ba hiện tượng trên bắt nguồn từ cùng một sai lệch đặc tả. Mô hình đấu thầu thuần giá giả định cuộc thầu được "
    "quyết định hoàn toàn bằng giá. Dữ liệu lại cho thấy một phần đáng kể quyết định mua phụ thuộc vào điểm chất lượng "
    "nhà cung cấp, tồn kho cam kết giao, chứng nhận PPAP, nhà cung cấp trong nước và quan hệ hiện hữu. Do mô hình "
    "không tính đến các lợi thế phi giá này, toàn bộ tỷ lệ thắng cao bị quy vào quyền lực định giá.")

T[2051] = (
    "Đặc tả A đặt cận trên tuyệt đối theo nhóm vật liệu. Với dòng hàng giá vốn thấp trong một nhóm có đuôi dài, khoảng "
    "cách tới cận rất lớn nên markup đề xuất vượt trần, 85% khuyến nghị chạm biên trên và trung vị trước kẹp là 1,800. "
    "Đặc tả B đặt cận tỷ lệ với δ suy từ độ phân tán chi phí giữa các nhà cung cấp (0,181). Biên giá cân bằng khi đó "
    "chỉ còn δ/N, quá nhỏ, nên mọi khuyến nghị rơi dưới sàn. Hai đặc tả cùng đo miền chi phí của đối thủ. Trong khi đó, "
    "mức giá doanh nghiệp đạt được trong thực tế là mức khách hàng chấp nhận sau khi đã tính lợi thế phi giá. Thay N lai "
    "bằng N thực tế cũng không cải thiện được A và B (tỷ lệ kẹp biên 78% và 100%). Kết quả này cho thấy sai lệch xuất "
    "phát từ cách đặt cận trên, còn số đối thủ chỉ là yếu tố thứ yếu.")

T[2053] = (
    "Đặc tả C thay cận trên bằng giá dự trữ cấp dòng hàng (Market_Reserve_Bound), đại lượng đã tích hợp giá mục tiêu và "
    "vị thế phi giá. Tỷ lệ kẹp giảm xuống 32,4%, ngang CBPO. Uplift đạt +10,45% ở dạng kẹp, +11,68% ở dạng đóng thuần "
    "túy và +12,85% khi kết hợp hàm phản hồi logistic. Về diễn giải, đặc tả C chuyển điểm tựa của cân bằng từ chi phí "
    "của đối thủ sang mức sẵn lòng trả của khách hàng, có điều chỉnh theo lợi thế phi giá. Cách đặt vấn đề này gần với "
    "tinh thần của đấu giá chấm điểm (Che, 1993) hơn đấu thầu thuần giá, dù đồ án không ước lượng hàm điểm.")

T[2054] = (
    "Kết quả phục hồi này cần được đọc thận trọng. Về cấu trúc, C vẫn là một đặc tả tỷ lệ với δ_C,i = "
    "Market_Reserve_Bound_i / c_i − 1, có trung vị 0,991 và rất ổn định (hệ số biến thiên 5,8%). Khác biệt quyết định "
    "giữa B và C do vậy chỉ là mức của δ, lớn hơn khoảng 5,5 lần. Thành công của C chứng tỏ cận trên phải được hiệu "
    "chỉnh từ phía cầu, song chưa chứng minh được rằng cơ chế cân bằng chi phối hành vi thị trường. Công thức cũng chỉ "
    "nội suy được khi N ≥ 3. Với N = 2, 99% khuyến nghị vẫn chạm biên trên. Ngay cả ở dạng tốt nhất, C vẫn thấp hơn "
    "CBPO. Quy luật 1/N chỉ xuất hiện trong giá do mô hình sinh ra (độ dốc FOC −0,370), còn hành vi quan sát không thể "
    "hiện quy luật này. Như vậy, lý thuyết Krishna (2009) vẫn đúng trong phạm vi của nó. Phép ánh xạ sang bối cảnh B2B "
    "chỉ khả thi khi miền chi phí được định nghĩa ở cấp dòng hàng và chứa thông tin phi giá.")

T[2057] = (
    "BT2 cho β_Queue = −0,2220 và β_TAT = −0,0927, cả hai có ý nghĩa ở mức 1%. Cơ chế kinh tế đằng sau khá rõ. Trong "
    "cạnh tranh B2B lặp lại, báo giá đến muộn bị so với báo giá đối thủ đã gửi trước, khi khách hàng đã có điểm neo giá "
    "và đôi khi đã chốt đơn. Thời gian phản hồi do đó là một thuộc tính phi giá của báo giá, cùng loại với tồn kho cam "
    "kết giao hay chứng nhận. Điểm này nối trụ cột II với trụ cột I.")

T[2058] = (
    "Mối quan hệ trên là liên hệ có điều kiện trên dữ liệu quan sát (conditional association in observational data) và "
    "chưa phải hiệu ứng nhân quả đã nhận dạng. Độ phức tạp không quan sát được của hồ sơ có thể đồng thời làm tăng thời "
    "gian chờ và giảm khả năng thắng. Khi đó, hệ số ước lượng sẽ phóng đại tác động thực của việc rút ngắn thời gian "
    "chờ. Kiểm tra độ vững ở Mục 4.3.4 cũng cho thấy hai hệ số này nhạy với cách chốt biến kết quả theo trạng thái đơn "
    "hàng cuối kỳ. Vì vậy, nghiên cứu mô phỏng ở Mục 5.3.5 không dùng nguyên giá trị ước lượng. Hệ số nhân k được quét "
    "từ 0,0 đến 3,0 cho |β_TAT| và |β_Queue|, kể cả trường hợp cực đoan k = 0,0, để kiểm chứng độ bền của quy tắc phân "
    "luồng G2. Hiệu ứng nhân quả chỉ có thể được nhận dạng bằng thực nghiệm ngẫu nhiên hóa.")

T[2060] = (
    "Giả thuyết H2 ở dạng tín hiệu giá dựa trên một kênh tác động ngầm. Theo kênh này, chào giá cao hơn khi hàng đợi sâu "
    "sẽ làm giảm số hồ sơ thắng và qua đó giảm tải cho đội định giá. Quy trình thực không vận hành theo cách đó. Công "
    "việc định giá phát sinh ngay khi hồ sơ vào hàng đợi và được xử lý, dù sau đó hồ sơ thắng hay thua. Quyết định giá "
    "chỉ đến sau thời điểm này. Nâng giá ở bước đó chỉ làm giảm xác suất thắng, còn khối lượng việc đã phát sinh vẫn "
    "giữ nguyên.")

T[2078] = (
    "Kết quả ở Bảng 6.2 phù hợp với bản chất của bid-price control trong Talluri và van Ryzin (2004). Trong khung này, "
    "giá bóng là ngưỡng cho quyết định tiếp nhận một yêu cầu tiêu thụ tài nguyên khan hiếm và không tham gia cấu thành "
    "giá bán. Mô phỏng ở Mục 5.3 bổ sung hai điểm mà lý thuyết gốc chưa đề cập. Điểm đầu tiên là vị trí đặt quyết định. "
    "Bộ lọc phải nằm ở pha Sales-WBS, trước khi hồ sơ vào hàng đợi Pricing, vì sau thời điểm đó không còn đòn bẩy nào "
    "tác động được đến thời gian chờ, như BT3 đã cho thấy. Điểm thứ hai là dạng của quy tắc. Trong quy trình báo giá, "
    "doanh nghiệp hiếm khi từ chối báo giá nên hành động thực tế là hoãn. Áp nguyên văn ngưỡng giá bóng cho quyết định "
    "hoãn (biến thể G1) chỉ hiệu quả khi π_SLA thấp và mất hiệu quả khi π_SLA tăng (−0,09 pp ở π = 2, C1), do hồ sơ bị "
    "hoãn vẫn phải gánh vi phạm. Quy tắc G2 dùng chỉ số ưu tiên dạng ATC với trọng số λ_U(Q) để khắc phục nhược điểm "
    "này và vượt giả dược ở mọi mức π trong bảng kết quả chính.")

T[2079] = (
    "Phép phân rã P4 − P3 thành phần phân luồng (≈ P5 − P2) và phần λ động trong giá (≈ P6 − P3) cho thấy toàn bộ giá "
    "trị ròng của cơ chế đến từ phần thứ nhất. Từ đó, mỗi đòn bẩy được giao đúng phần việc của mình. Bộ lọc phân luồng "
    "quyết định thứ tự và mức ưu tiên dựa trên giá bóng và độ nhạy cam kết. Khung định giá theo xác suất thắng quyết "
    "định mức giá trên các hồ sơ đã được xếp lịch.")

T[2100] = (
    "Theo Bảng 6.3, ở mức hiệu chỉnh hiện tại giá bóng chỉ bằng 11,8% lợi nhuận hồ sơ trung vị. Một quy tắc từ chối "
    "thuần túy vì vậy gần như không loại hồ sơ nào (3,1%), và đây là lý do đồ án khuyến nghị phân luồng thay cho từ "
    "chối. Với mục đích xếp thứ tự, độ lớn tương đối giữa các hồ sơ quan trọng hơn độ lớn tuyệt đối. Quy tắc G2 khai "
    "thác đúng các khác biệt về giá trị kỳ vọng, độ nhạy cam kết và thời gian còn lại tới hạn chót.")

T[2103] = (
    "Trong phân phối vật tư công nghiệp, giá vốn mỗi dòng hàng trải từ khoảng 16 đến khoảng 600 USD, chênh nhau gần "
    "bốn mươi lần, và mỗi hồ sơ chứa nhiều dòng hàng dị chất. Nghiệm cân bằng dạng đóng lại đòi hỏi một cận trên xác "
    "định của miền chi phí. Không có giá trị c_max nào mô tả được đồng thời hai đầu của dải này. Đặc tả A thất bại "
    "chính vì dùng một cận chung cho cả nhóm vật liệu. Mọi mô hình cân bằng cho danh mục B2B do đó cần được áp dụng ở "
    "cấp dòng hàng. Đặc tả C đáp ứng yêu cầu này nhờ trường cận dự trữ lấy từ phân hệ Sourcing.")

T[2122] = (
    "Mặt phẳng chuyển pha ở Mục 5.3.5 cho thấy giá trị của cơ chế đồng bộ phụ thuộc vào hai tham số mà dữ liệu hiện có "
    "chưa nhận dạng chắc chắn. Với quy tắc G2, lợi ích luôn dương và tăng gần tuyến tính theo k, tức độ nhạy thời gian "
    "của khách hàng. Trong kịch bản C1 tại π = 1, lợi ích tăng từ +0,30 điểm ở k = 0 lên +1,57 ở k = 1 và +4,57 ở k = 3. "
    "Lợi ích còn tăng nhanh hơn khi π_SLA vượt khoảng 3 lần biên lợi nhuận, cụ thể là tại k = 1 mức +1,50 ở π = 0,5 "
    "tăng lên +3,19 ở π = 5. Với biến thể G1, chuyển pha là đổi dấu thực sự. Có 15 trên 30 ô mang giá trị âm, tập trung "
    "ở vùng π_SLA cao và k thấp. Ngưỡng hòa vốn của giá bóng ở Bảng 6.3, khoảng 4,2 lần biên, nằm trong vùng chuyển "
    "tiếp này. Dưới ngưỡng, giá bóng chỉ đủ để xếp thứ tự. Trên ngưỡng, giá bóng bắt đầu đủ lớn để biện minh cho quyết "
    "định từ chối có lý do. Tuy nhiên, khi đó quy tắc phải tính cả chi phí vi phạm của chính hồ sơ bị hoãn để không "
    "rơi vào vùng âm của G1.")

T[2124] = (
    "Nếu thiếu nhánh giả dược, đánh giá tĩnh sẽ ghi nhận thành phần năng lực tạo thêm 1,05 điểm phần trăm lợi nhuận, "
    "trong khi toàn bộ mức này thực chất là hiệu ứng nâng giá. Trong mô phỏng, nhánh giả dược P3 cùng hai nhánh phân rã "
    "P5 và P6 cho phép xác định chính xác rằng hiệu quả đến từ phân luồng, còn λ trong giá không đóng góp. Đây là bài "
    "học phương pháp lớn nhất của đồ án. Mọi chính sách phức tạp cần được so với một phiên bản đơn giản có cùng tác động "
    "trung bình.")

T[2125] = (
    "Tương quan nội cụm của lợi nhuận theo hồ sơ là 0,200, tương ứng hiệu ứng thiết kế 1,82. ICC của xác suất thắng dự "
    "báo còn cao hơn, ở mức 0,346. Nếu ngẫu nhiên hóa ở cấp dòng hàng, phương sai sẽ bị đánh giá thấp gần một nửa và "
    "kết luận về ý nghĩa thống kê sẽ sai lệch. Thiết kế ba nhánh với ngẫu nhiên hóa theo hồ sơ, phân tầng theo phân hạng "
    "khách hàng và cường độ cạnh tranh, là điều kiện tối thiểu để các con số mô phỏng trở thành bằng chứng.")

T[2128] = (
    "Hạn chế quan trọng nhất về dữ liệu liên quan đến hai hệ số β_Queue và β_TAT. Hai hệ số này được ước lượng trên dữ "
    "liệu quan sát nên có thể chứa thành phần nội sinh từ độ phức tạp không quan sát được của hồ sơ. Biến kết quả lại "
    "được chốt theo trạng thái đơn hàng cuối kỳ sau bước đối soát. Bước đối soát thay đổi 2,3% số dòng hàng trong mẫu, "
    "tập trung ở hồ sơ có hàng đợi sâu, và trên trạng thái trước đối soát thì hai hệ số trên không có ý nghĩa ở mức 5% "
    "(Mục 4.3.4). Doanh nghiệp nên lưu hồ sơ đối soát trạng thái đơn hàng để kết luận này có thể kiểm tra lại. Một số "
    "trường liên kết cũng có giới hạn riêng. Effective_Competitors_N trùng với Competitor_Intensity ở hai tầng cạnh tranh "
    "dưới nên chỉ bổ sung thông tin ở tầng cao. Market_Reserve_Bound có tỷ số với giá vốn rất ổn định (hệ số biến thiên "
    "5,8%). Chỉ số nhạy cảm cam kết U được dẫn xuất hoàn toàn từ hai trường ERP nên chỉ dùng làm trọng số chi phí. Cuối "
    "cùng, biến giá của BT2 dựa trên giá mục tiêu của khách hàng, nên kết luận của BT2 và BT3 chỉ đứng vững nếu giá mục "
    "tiêu có sẵn tại thời điểm chào giá (Mục 1.5).")

T[2129] = (
    "Trong dữ liệu, giá chào bằng đúng tích của giá vốn với hệ số markup trên toàn bộ dòng hàng, do quy trình chuẩn hóa "
    "và ẩn danh hóa. Hệ số markup vì thế hầu như không mang thông tin về thị trường (Mục 4.3.7). Bộ dữ liệu đã qua xử lý "
    "bảo mật có tiêm nhiễu, nên các kết luận định tính bền vững hơn từng con số cụ thể.")

T[2130] = (
    "Một số hạn chế đã khai báo từ đầu vẫn còn nguyên. Đồ án không quan sát được giá chào của đối thủ. Vùng hàng đợi sâu "
    "hơn 30 chỉ chứa khoảng 1% quan sát. Kỳ quan sát 299 ngày cũng chưa đủ dài để tách hiệu ứng mùa vụ.")

T[2132] = (
    "Đặc tả A đảo dấu khi N tại tầng thấp vượt khoảng 2,5 và khi thay họ phân phối (+4,06% thành −1,06%). Đặc tả C đảo "
    "dấu khi N tăng 50%. Chính dữ liệu cũng bác bỏ giả định đối xứng giữa các nhà thầu. Với BT2, mô hình logistic hơi "
    "lạc quan, dự báo cao hơn thực tế 3,2% về số dòng hàng thắng và +1,9% về lợi nhuận tại giá lịch sử. Uplift của CBPO "
    "được tính theo đơn vị dòng hàng. Khi nhân với số lượng đặt hàng, ước lượng điểm giảm còn +8,50% và khoảng tin cậy "
    "chứa số không (Mục 5.2.4).")

T[2133] = (
    "Mô hình mô phỏng là xấp xỉ một tầng của một hệ thống nhiều khâu. Hai kịch bản hiệu chỉnh C1 và C2 cho kết quả chênh "
    "nhau hơn ba lần, và khoảng tin cậy của mô phỏng chưa bao gồm sai lệch đặc tả của mô hình hàng đợi. Các con số ở "
    "Mục 5.3 vì vậy nên được đọc như cận dưới và cận trên của một khoảng định hướng, chưa thể dùng như dự báo điểm.")

T[2135] = (
    "Toàn bộ uplift trong đồ án, kể cả kết quả mô phỏng, là lợi nhuận kỳ vọng theo mô hình trên dữ liệu quan sát. Đồ án "
    "chưa thực hiện can thiệp ngẫu nhiên hóa nào nên chưa có phát biểu nhân quả nào được chứng minh. Riêng β_TAT và "
    "β_Queue là hệ số có điều kiện trong mô hình quan sát. Nếu hồ sơ phức tạp vừa chờ lâu vừa khó thắng vì một lý do "
    "không quan sát được, mô phỏng sẽ đánh giá quá cao lợi ích của phân luồng. Thiết kế ở Mục 5.5.1 và 5.5.2 là bước "
    "duy nhất có thể chuyển các con số này thành bằng chứng.")

T[2137] = (
    "Nghiên cứu dựa trên dữ liệu của một doanh nghiệp trong một thị trường. Các đặc điểm quyết định kết quả, gồm lợi thế "
    "phi giá lớn, biên lợi nhuận mỗi dòng hàng nhỏ so với chi phí xử lý và danh mục dị chất, có thể không đúng ở doanh "
    "nghiệp khác. Phần có thể khái quát của đồ án vì vậy chủ yếu nằm ở bộ tiêu chí chẩn đoán và quy trình kiểm chứng ở "
    "Chương 7, ít dựa vào các kết quả số.")

T[2139] = "Đối chiếu lại với kết quả ở Chương 4 và Chương 5, đồ án có năm đóng góp đứng vững được."

T[2140] = (
    "Đóng góp đầu tiên là phép phân rã biến động thời gian xử lý theo khâu. Cấu trúc biến động gồm một khâu tách biệt "
    "và ba khâu tương đồng, trong đó 47,4% phương sai của tổng thời gian bốn khâu là hiệp phương sai. Tương quan gần "
    "bằng không giữa Sales và Pricing được tách thành một yếu tố chung mạnh và một quan hệ bù trừ âm. Quy trình chẩn "
    "đoán cũng đã bác bỏ biến đổi logarit và thay bằng thang đo gốc kèm sai số vững HC3.")

T[2141] = (
    "Tiếp nối BT1, đồ án xây dựng mô hình xác suất thắng có đặc tả tường minh và đã hiệu chuẩn. Mô hình đạt AUC ngoài "
    "mẫu 0,781 với sáu nhóm biến có cơ chế rõ ràng. Mọi hệ số có ý nghĩa đều đúng dấu kỳ vọng, kể cả cạnh tranh, hàng "
    "đợi và thời gian phản hồi, và giới hạn nội sinh của các hệ số năng lực xử lý được phát biểu tường minh.")

T[2142] = (
    "Trên nền mô hình đó, khung định giá theo xác suất thắng cho uplift kỳ vọng +13,91% (khoảng tin cậy 95% "
    "[9,05%; 18,99%]), tương đương +11,74% so với kỳ vọng của chính mô hình. Kết quả này đã qua kiểm chứng độ nhạy đầy "
    "đủ và không phụ thuộc vào tham số nào không nhận dạng được.")

T[2143] = (
    "Ở phía lý thuyết, phép đối sánh ba đặc tả xác định được ranh giới áp dụng của mô hình cân bằng. BNE thuần giá suy "
    "biến trên danh mục B2B và chỉ phục hồi tính nội suy khi cận trên được định nghĩa ở cấp dòng hàng từ phía cầu. Kiểm "
    "định H1 hai mặt cũng phân tách rõ hành vi cost-plus của doanh nghiệp với tính chất so sánh tĩnh của mô hình.")

T[2144] = (
    "Đóng góp cuối cùng liên quan đến vị trí sử dụng giá bóng. Trong phạm vi tài liệu đã khảo sát (Mục 2.2.1 và 2.2.4), "
    "tác giả chưa thấy công trình nào đánh giá đồng thời giá bóng của năng lực định giá ở hai dạng trên dữ liệu báo giá "
    "B2B, gồm dạng tín hiệu giá (tĩnh, có giả dược) và dạng quy tắc phân luồng (mô phỏng liên kỳ, có giả dược và phân "
    "rã). Kết quả giữa hai dạng tách bạch. Dạng thứ nhất không tạo giá trị, trong khi dạng thứ hai vượt giả dược +1,91 "
    "đến +6,56 điểm phần trăm lợi nhuận ròng trong mô phỏng.")

T[2145] = (
    "Bảng 5.4 còn cho một hàm ý quản trị dễ bị bỏ qua. Chính sách cost-plus đơn giản chỉ chênh +0,27% so với thực tế. "
    "Như vậy, toàn bộ mức tinh vi mà đội định giá đang áp dụng tạo ra chưa tới 1% giá trị so với việc nhân giá vốn với "
    "một hệ số cố định. Thước đo thành công của bất kỳ hệ thống mới nào vì vậy phải là mức vượt trên một quy tắc đơn "
    "giản và trên nhánh giả dược. Mức vượt trên hiện trạng chưa đủ để đánh giá.")

# ---------------- CHUONG 7 ----------------
T[2148] = (
    "Kết quả BT1 cho thấy biến động thời gian xử lý phân bố không đồng nhất giữa bốn khâu. Sales biến động tương đối cao "
    "nhất (hệ số biến thiên 0,760) và cũng là khâu mô hình giải thích kém nhất (R² 0,250), trong khi ba khâu còn lại tạo "
    "thành một nhóm tương đồng. Hiệp phương sai giữa các khâu chiếm 47,4% phương sai của tổng thời gian bốn khâu, cho "
    "thấy tồn tại một yếu tố độ phức tạp chung của hồ sơ. Pricing là nút thắt về thời gian tuyệt đối. Tương quan gần "
    "bằng không giữa Pricing và Sales che giấu một yếu tố chung mạnh và một quan hệ bù trừ âm (phần dư −0,58), nghĩa là "
    "khi các khâu trước chậm thì Pricing được làm nhanh hơn. Về đặc tả, quy trình chẩn đoán đã bác bỏ biến đổi logarit "
    "và xác lập thang đo gốc kèm sai số chuẩn vững HC3. Thời gian dự báo ngoài lớp được chuyển sang BT2 mà không rò rỉ. "
    "Về thực tiễn, phần có giá trị nhất của BT1 là đòn bẩy làm rõ bản vẽ (khoảng 0,6 ngày mỗi lần tại Pricing), xếp "
    "trên cả độ chính xác dự báo.")

T[2149] = (
    "Ở BT2, xác suất thắng được dự báo với AUC ngoài mẫu 0,781, chủ yếu do chỉ số cạnh tranh giá (+0,838), năng lực nhà "
    "cung cấp và quan hệ khách hàng chi phối. Cường độ cạnh tranh (−0,133), độ sâu hàng đợi (−0,222) và thời gian dự báo "
    "(−0,093) đều âm, đúng dấu kỳ vọng và có ý nghĩa ở mức 1%. Các hệ số này phản ánh liên hệ có điều kiện trên dữ liệu "
    "quan sát và chưa phải hiệu ứng nhân quả đã nhận dạng. Hệ số markup không mang tín hiệu giá. Khi loại toàn bộ biến "
    "giá, mô hình vẫn còn AUC 0,719, chứng tỏ cạnh tranh trên thị trường này không thuần giá. Kết luận về hàng đợi và "
    "thời gian phản hồi nhạy với cách chốt biến kết quả. Trên trạng thái đơn hàng trước đối soát (2,3% dòng hàng khác "
    "nhãn, tập trung ở hồ sơ có hàng đợi sâu), hai hệ số này không có ý nghĩa ở mức 5%.")

T[2150] = (
    "Với BT3, giả thuyết H1 bị bác bỏ. Hành vi lịch sử là cost-plus tĩnh (độ dốc −0,0033). Giá tối ưu từ mô hình chỉ "
    "phản ứng với N theo độ co giãn −0,37 so với mức −1 của lý thuyết. Đặc tả cân bằng tốt nhất (C) vẫn thấp hơn "
    "best-response CBPO (−3,46 điểm phần trăm, khoảng tin cậy 95% [−4,30; −2,72]). Dù vậy, phép đối sánh ba đặc tả cho "
    "một kết quả mới. A và B suy biến (kẹp 85% và 100%), còn C, với cận dự trữ cấp dòng hàng và số đối thủ thực tế, "
    "phục hồi tính nội suy (kẹp 32%, uplift +10,45%, +12,85% khi kết hợp phản hồi logistic). H2 ở dạng tín hiệu giá bị "
    "bác bỏ trên dữ liệu tĩnh, với kết quả giả dược −0,18 và −0,23 điểm phần trăm và khoảng tin cậy 95% đều nằm dưới số "
    "không. Kết quả dương bền vững nhất là khung định giá theo xác suất thắng đã hiệu chuẩn, với uplift kỳ vọng +13,91% "
    "(khoảng tin cậy 95% [9,05%; 18,99%]).")

T[2151] = (
    "Nghiên cứu mô phỏng dùng giá bóng làm tiêu chí phân luồng tại pha Sales-WBS. Với cách dùng này, cơ chế đồng bộ vượt "
    "nhánh giả dược từ +1,91 điểm phần trăm lợi nhuận ròng (kịch bản thận trọng C1) đến +6,56 điểm (C2), đồng thời giảm "
    "tỷ lệ vi phạm từ 37,67% xuống còn 36,0% và 32,2% ở hai kịch bản tương ứng. Toàn bộ giá trị này đến từ phân luồng, "
    "phần λ trong giá không đóng góp. Đây là kết quả mô phỏng có điều kiện trên mô hình và cần thực nghiệm xác nhận.")

T[2152] = (
    "Bảng 7.1 đối chiếu kết quả với năm mục tiêu đặt ra ở Mục 1.4. MT1, MT2 và MT5 đạt. MT3 đạt ở phần chính sách giá, "
    "dù giả thuyết H1 bị bác bỏ. MT4 cho kết quả tách đôi theo vị trí sử dụng giá bóng. Giá bóng không tạo giá trị khi "
    "gắn vào giá chào nhưng tạo giá trị trong mô phỏng khi được dùng làm quy tắc phân luồng.")

T[2172] = (
    "Bốn nhóm kết quả trên cùng dẫn đến một kết luận. Giá chào tác động chủ yếu lên biên lợi nhuận. Năng lực xử lý lại "
    "phụ thuộc vào cách điều phối hồ sơ ngay từ khâu tiếp nhận. Hai đòn bẩy này cần được đồng bộ, trong đó giá bóng điều "
    "khiển thứ tự xử lý và xác suất thắng đã hiệu chuẩn điều khiển mức giá. Kết luận này là nền tảng của hai khung ứng "
    "dụng dưới đây.")

T[2174] = (
    "Năm đóng góp ở Mục 6.6 được chuyển thành bốn công cụ doanh nghiệp có thể sử dụng. Mục này trình bày bảng kiểm ba "
    "bước kiểm tra mô hình cân bằng và khung định giá xác suất thắng hiệu chuẩn. Bộ lọc phân luồng theo giá bóng tại pha "
    "Sales-WBS được trình bày ở Mục 7.3, còn thiết kế thực nghiệm A/B ba nhánh đã nêu ở Mục 5.5.2.")

T[2176] = (
    "Trong nghiên cứu cân bằng, phần dẫn xuất nghiệm thường đã có sẵn trong tài liệu. Chi phí lớn nhất phát sinh khi "
    "người phân tích phát hiện quá muộn rằng giả định nền không được thỏa mãn hoặc miền chi phí bị đặc tả sai. Ba kiểm "
    "tra dưới đây có thể thực hiện trong vài giờ trên dữ liệu lịch sử. Bước 1 và 2 chẩn đoán thị trường. Bước 3 chẩn "
    "đoán đặc tả và có thể vượt qua bằng hiệu chỉnh.")

T[2202] = (
    "Khi không đạt bước 1 hoặc 2, mô hình cân bằng thuần giá chưa sẵn sàng để sử dụng. Kết quả này chưa đủ để kết luận "
    "mọi mô hình cân bằng đều vô dụng. Bước 3 lúc đó trở thành phép thử cho việc hiệu chỉnh. Một đặc tả đưa lợi thế phi "
    "giá vào miền chi phí, như C, phải kéo tỷ lệ kẹp về gần mức của chính sách best-response. Nếu không đạt, phần lớn "
    "uplift đo được là do cơ chế kẹp biên tạo ra. Trên dữ liệu đồ án, đặc tả C đạt bước 3 ở N ≥ 3 nhưng không đạt ở "
    "N = 2 (99% chạm biên trên). Đặc tả này vì vậy chỉ nên dùng làm neo tham chiếu cho cơ hội có từ ba đối thủ trở lên "
    "và không thay thế CBPO.")

T[2204] = (
    "Khung khuyến nghị gồm hai tầng. Tầng lõi là tối ưu giá theo xác suất thắng đã hiệu chuẩn (CBPO). Đây là chính sách "
    "duy nhất cho kết quả dương, bền vững qua toàn bộ phân tích độ nhạy và không phụ thuộc tham số không nhận dạng được. "
    "Tầng tham chiếu là đặc tả C. Với cơ hội có từ ba đối thủ, giá cân bằng cấp dòng hàng cho người định giá một điểm "
    "neo có diễn giải kinh tế để đối chiếu, đồng thời giúp phát hiện khuyến nghị bất thường của mô hình học máy.")

T[2224] = (
    "Con số +13,91% là lợi nhuận kỳ vọng theo mô hình trên tập kiểm tra và chưa phải hiệu ứng nhân quả đã đo. Khoảng tin "
    "cậy 95% theo hồ sơ là [9,05%; 18,99%]. So với kỳ vọng của chính mô hình tại giá lịch sử, uplift là +11,74%. Con số "
    "này chỉ trở thành bằng chứng sau thực nghiệm ngẫu nhiên hóa ở Mục 5.5.2, và thực nghiệm đó bắt buộc phải có nhánh "
    "giả dược.")

T[2226] = (
    "Kiến nghị vận hành dựa trên nguyên tắc tách riêng rồi đồng bộ hai đòn bẩy, hệ quả trực tiếp của trụ cột II. Bốn "
    "kiến nghị dưới đây được sắp theo dòng chảy của hồ sơ, từ khâu tiếp nhận và phân rã WBS đến khâu định giá.")

# 7.3: thu tu moi theo dong chay (cu: NT4 -> NT2 -> NT1 -> NT3), dat vao cac doan 2227..2230
LIST73 = [
    # (cu NT4) giam lam ro ban ve tai khau tiep nhan
    "Doanh nghiệp cần giảm số lần làm rõ bản vẽ ngay tại khâu tiếp nhận. Số lần làm rõ bản vẽ là biến có hệ số lớn nhất "
    "ở cả bốn khâu (Bảng 4.5), mạnh nhất tại Pricing với 0,619 ngày mỗi lần. Phân luồng chỉ sắp xếp lại thời gian chờ, "
    "trong khi giảm làm rõ bản vẽ cắt giảm chính khối lượng việc. Đây vì vậy là đòn bẩy duy nhất có thể kéo tỷ lệ vi "
    "phạm xuống thấp hơn mức mà mô phỏng điều phối đạt được.",
    # (cu NT2) bo loc phan luong tai Sales-WBS
    "Tại pha Sales-WBS, doanh nghiệp đặt bộ lọc phân luồng theo giá bóng. Khi hồ sơ hoàn tất phân rã WBS và trước khi "
    "vào hàng đợi Pricing, hệ thống tính chỉ số ưu tiên dạng ATC từ ba thông tin đã có lúc tiếp nhận, gồm giá bóng có "
    "trọng số độ nhạy cam kết λ_U(Q), thời gian còn lại tới hạn chót so với thời gian Pricing dự báo, và tốc độ xói mòn "
    "lợi nhuận do chờ. Hồ sơ còn kịp cam kết được đưa vào làn nhanh theo thứ tự chỉ số. Hồ sơ đã chắc chắn trễ được xử "
    "lý sau, kèm thông báo chủ động cho khách hàng. Ngưỡng giá bóng thuần túy (biến thể G1) không nên dùng để hoãn hồ "
    "sơ vì quy tắc này đổi dấu khi chi phí vi phạm lớn. Trong mô phỏng, riêng phần phân luồng tạo +2,40 đến +7,10 điểm "
    "phần trăm lợi nhuận ròng.",
    # (cu NT1) khong dung gia chao dieu tiet hang doi
    "Khi hồ sơ đến khâu Pricing, giá chào không nên được dùng để điều tiết hàng đợi kỹ thuật. Công việc định giá đã phát "
    "sinh từ lúc hồ sơ được tiếp nhận, trước khi có quyết định giá. Trên dữ liệu tĩnh, so sánh với nhánh giả dược cho "
    "−0,18 điểm. Trong mô phỏng, λ động chỉ đặt trong giá cho −0,41 điểm so với giả dược. Mọi biến thể công thức giá có "
    "gắn hệ số hàng đợi nên được loại khỏi lộ trình triển khai.",
    # (cu NT3) CBPO tren ho so da xep lich
    "Trên các hồ sơ đã được xếp lịch, khung định giá xác suất thắng hiệu chuẩn đảm nhận việc tối ưu biên lợi nhuận. Khi "
    "thứ tự xử lý đã được điều phối, bài toán giá thu về đúng phạm vi của nó là tối đa hóa biên lợi nhuận kỳ vọng. Mỗi "
    "đòn bẩy có chỉ tiêu riêng. Bộ lọc được đo bằng tỷ lệ vi phạm và thời gian chờ của hồ sơ giá trị cao, còn khung định "
    "giá được đo bằng biên lợi nhuận. Cách phân công này tránh buộc một biến quyết định phải tối ưu hai mục tiêu xung đột.",
]

T[2231] = (
    "Ở mức hiệu chỉnh hiện tại, giá bóng chỉ bằng 11,8% lợi nhuận hồ sơ trung vị nên chỉ 3,1% hồ sơ là ứng viên từ chối. "
    "Bộ lọc vì vậy nên vận hành ở chế độ xếp thứ tự. Chế độ từ chối có lý do chỉ nên kích hoạt sau khi doanh nghiệp xác "
    "định được chi phí thực của một lần vi phạm, với ngưỡng hòa vốn khoảng 149 USD, tương đương 4,2 lần biên lợi nhuận "
    "mỗi dòng hàng.")

T[2257] = (
    "Bên cạnh các bước ở Bảng 7.4, việc triển khai cần ba nguyên tắc tổ chức. Mô hình chỉ giữ vai trò hỗ trợ quyết định, "
    "người phụ trách định giá được quyền ghi đè và mọi lần ghi đè đều được ghi nhận. Quy tắc phân tích và quy tắc dừng "
    "phải được đăng ký trước khi bắt đầu thực nghiệm. Hệ thống được huấn luyện lại định kỳ, theo dõi bằng chỉ số ổn định, "
    "có lưu vết và kiểm tra định kỳ dữ liệu trạng thái đơn hàng.")

INTRO74 = (
    "Kết quả và hạn chế ở Chương 6 mở ra năm hướng nghiên cứu tiếp theo. Các hướng này cũng được sắp theo dòng chảy của "
    "hồ sơ, từ khâu tiếp nhận đến khâu định giá.")

# 7.4: thu tu moi (cu: H3 -> H2 -> H5 -> H4 -> H1), dat vao cac doan 2259..2263
LIST74 = [
    # (cu H3)
    "Độ nhạy thời gian của khách hàng cần được nhận dạng nhân quả. Do β_TAT và β_Queue là liên hệ có điều kiện trên dữ "
    "liệu quan sát và có thể chứa thành phần nội sinh, một thực nghiệm ngẫu nhiên hóa thứ tự xử lý (không ngẫu nhiên "
    "hóa giá) sẽ nhận dạng trực tiếp k. Đây là tham số chi phối độ lớn lợi ích của phân luồng.",
    # (cu H2)
    "Mô hình mô phỏng hiện chỉ có một tầng. Khi mô hình hóa nhân sự dùng chung giữa các khâu, khoảng cách giữa hai kịch "
    "bản C1 và C2 sẽ được thu hẹp. Tham số của chỉ số ưu tiên tại pha Sales-WBS cũng có thể được tối ưu bằng học tăng "
    "cường, thay cho việc cố định trước.",
    # (cu H5)
    "Tỷ trọng hiệp phương sai 47,4% gợi ý một mô hình nhân tố chung cho thời gian xử lý của bốn khâu. Ở đầu ra của quy "
    "trình, tối ưu giá ở cấp giỏ hàng, tức cấp hồ sơ có ràng buộc, sẽ gần thực tế thương mại hơn định giá từng dòng hàng "
    "độc lập.",
    # (cu H4)
    "Nếu doanh nghiệp ghi nhận được giá chào của đối thủ qua phản hồi khách hàng sau khi trượt thầu, phân phối chi phí "
    "có thể được ước lượng phi tham số và N có thể được nhận dạng trực tiếp thay cho hiệu chỉnh.",
    # (cu H1)
    "Đặc tả C cho thấy cận trên phải được hiệu chỉnh từ phía cầu. Bước tiếp theo là khung đấu giá chấm điểm của "
    "Che (1993), trong đó cân bằng được giải lại trên không gian điểm thay vì không gian giá, với hàm điểm rút gọn ước "
    "lượng từ dữ liệu thắng thua và bộ đặc trưng phi giá.",
]

T[2265] = (
    "Các kiến nghị ở Mục 7.3 được sắp thành kế hoạch bốn giai đoạn. Kế hoạch đi theo trình tự xác nhận dữ liệu, thử "
    "nghiệm có đối chứng rồi mới triển khai rộng. Chế độ từ chối hồ sơ chỉ được cân nhắc sau khi doanh nghiệp đo được chi "
    "phí thực của một lần vi phạm. Thời lượng ở Bảng 7.5 được tính từ tham số cỡ mẫu ở Mục 5.5.2 với nhịp tiếp nhận "
    "152,5 hồ sơ mỗi tháng.")

T[2287] = (
    "Tổng thời gian từ khâu chuẩn bị tới khi có kết luận về chỉ tiêu bảo vệ là khoảng 15 tháng. Thiết kế hai nhánh không "
    "có giả dược rút thời gian xuống 4,1 tháng cho chỉ tiêu chính. Tuy nhiên, thiết kế đó không tách được hiệu ứng cơ chế "
    "khỏi hiệu ứng nâng giá nên đồ án không khuyến nghị. Thực nghiệm ngẫu nhiên hóa thứ tự xử lý nhằm nhận dạng độ nhạy "
    "thời gian của khách hàng (hướng thứ nhất ở Mục 7.4) có thể lồng vào giai đoạn 2 nếu doanh nghiệp chấp nhận xáo trộn "
    "thứ tự ở một phần hồ sơ.")

T[2289] = (
    "Đồ án kiểm định hai giả thuyết mở rộng, và cả H1 lẫn H2 ở dạng tín hiệu giá đều bị bác bỏ. Mô hình cân bằng thuần "
    "giá suy biến trên danh mục B2B dị chất và chỉ nội suy được khi miền chi phí được xác định ở cấp dòng hàng "
    "từ phía cầu. Giá bóng của năng lực định giá không tạo thêm lợi nhuận khi cộng vào giá chào. Khi được dùng để sắp "
    "thứ tự hồ sơ tại pha Sales-WBS, giá bóng tạo giá trị dương trong mô phỏng.")

T[2290] = (
    "Mỗi kết luận đều kèm bằng chứng định lượng, điều kiện đảo chiều và chỉ rõ nguồn là dữ liệu quan sát hay mô "
    "phỏng. Mức uplift +13,91% của khung định giá theo xác suất thắng vẫn là ước lượng của mô hình. Doanh "
    "nghiệp cần một thực nghiệm A/B có nhánh giả dược để kiểm chứng con số này trước khi triển khai rộng.")
