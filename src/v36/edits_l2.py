# -*- coding: utf-8 -*-
"""Ban 3.6 - Luot 2: bien tap van xuoi Chuong 1-5 theo cung giong van ky thuat truc dien cua Chuong 6-7.
E: (g, old, new) thay the trong doan g (giu dinh dang run).
LEAD: (g, old_prefix, new_prefix) thay phan dau doan, bo nhan in dam; chu moi mang dinh dang chu thuong."""

E = [
    # ---------------- CHUONG 1 ----------------
    (454, 'Doanh nghiệp trong ngành không cạnh tranh bằng sản phẩm độc quyền mà bằng năng lực đáp ứng: báo giá nhanh, '
          'đúng chủng loại, bảo đảm nguồn cung và giữ được mức giá hợp lý.',
          'Doanh nghiệp trong ngành hiếm khi có sản phẩm độc quyền, nên cạnh tranh chủ yếu bằng năng lực đáp ứng, gồm tốc '
          'độ báo giá, độ chính xác về chủng loại, khả năng bảo đảm nguồn cung và mức giá hợp lý.'),
    (455, 'Khai phá dữ liệu biến nguồn này thành công cụ hỗ trợ quyết định: dự báo',
          'Khai phá dữ liệu có thể biến nguồn này thành công cụ hỗ trợ quyết định, cụ thể là dự báo'),
    (462, 'vượt cam kết bảy ngày làm việc; thời gian xử lý trung vị',
          'vượt cam kết bảy ngày làm việc. Thời gian xử lý trung vị'),
    (479, 'Cả ba bài toán ở giai đoạn trước có chung một giới hạn: kết luận rút ra từ so sánh mô tả giữa các kịch bản, '
          'không từ kiểm định giả thuyết phát biểu trước khi xem kết quả. Một kết luận không thể bị bác bỏ thì không tích '
          'lũy thành tri thức.',
          'Cả ba bài toán ở giai đoạn trước có chung một giới hạn. Kết luận được rút ra từ so sánh mô tả giữa các kịch '
          'bản và chưa qua kiểm định giả thuyết phát biểu trước khi xem kết quả. Với cách làm này, dữ liệu không thể bác '
          'bỏ kết luận, nên các nghiên cứu sau khó kiểm chứng lại hay kế thừa kết luận đó.'),
    (481, 'Về mặt học thuật, bài toán là một phép thử cho việc đưa mô hình lý thuyết vào vận hành thực.',
          'Về mặt học thuật, bài toán cho phép kiểm tra khả năng áp dụng các mô hình lý thuyết đấu thầu vào vận hành thực.'),
    (481, 'giá trị lớn, ít lần lặp; phân phối công nghiệp có đặc điểm ngược lại.',
          'giá trị lớn, ít lần lặp, trong khi phân phối công nghiệp có đặc điểm ngược lại.'),
    (482, 'Muốn quyết định can thiệp ở đâu thì cần cấu trúc biến động theo khâu: nếu bốn khâu có mức biến động tương '
          'đương thì vấn đề mang tính hệ thống và thuộc về năng lực tổ chức; nếu biến động khác nhau rõ rệt giữa các khâu '
          'thì vấn đề nằm ở',
          'Muốn quyết định can thiệp ở đâu thì cần biết cấu trúc biến động theo khâu. Nếu bốn khâu có mức biến động tương '
          'đương, vấn đề mang tính hệ thống và thuộc về năng lực tổ chức. Nếu biến động khác nhau rõ rệt giữa các khâu, '
          'nguyên nhân là'),
    (532, 'nên kết quả có thể là không đạt; đồ án báo cáo', 'nên kết quả có thể là không đạt. Đồ án báo cáo'),
    (538, 'chỉ tách thành 4 hoặc 5 ở tầng cao; cận dự trữ xấp xỉ', 'chỉ tách thành 4 hoặc 5 ở tầng cao. Cận dự trữ xấp xỉ'),
    (538, 'được đọc như kiểm tra tính nhất quán, không như bằng chứng độc lập.',
          'chỉ được đọc như kiểm tra tính nhất quán và chưa phải bằng chứng độc lập.'),
    (539, 'phải được ước lượng lại; đây là điều kiện', 'phải được ước lượng lại. Đây là điều kiện'),
    (540, 'là mô phỏng phản thực dựa trên mô hình, không phải dữ liệu quan sát.',
          'là mô phỏng phản thực dựa trên mô hình và cần được phân biệt với kết quả trên dữ liệu quan sát.'),
    (542, 'cho hai bài toán dự báo và bài toán định giá đấu thầu; tổng quan các nghiên cứu liên quan cùng ưu, nhược điểm '
          'và điểm kế thừa; và phương pháp luận của đồ án.',
          'cho hai bài toán dự báo và bài toán định giá đấu thầu, tổng quan các nghiên cứu liên quan cùng ưu, nhược điểm '
          'và điểm kế thừa, rồi nêu phương pháp luận của đồ án.'),
    # ---------------- CHUONG 2 ----------------
    (547, 'cho BT1 và BT2; bốn mục sau', 'cho BT1 và BT2, còn bốn mục sau'),
    (547, 'Trọng tâm không đặt ở việc liệt kê thuật toán mà ở ba vấn đề quyết định tính hợp lệ của kết luận: các giả định',
          'Phần này tập trung vào ba vấn đề quyết định tính hợp lệ của kết luận, gồm các giả định'),
    (551, 'Đây là điểm phân biệt quan trọng: vi phạm giả định phân phối chuẩn không làm hệ số ước lượng bị chệch, nhưng',
          'Như vậy, vi phạm giả định phân phối chuẩn không làm hệ số ước lượng bị chệch nhưng'),
    (571, 'Áp dụng biến đổi khi vấn đề thực là bất đối xứng của phần dư chứ không phải phương sai thay đổi có thể làm '
          'tình trạng xấu đi thay vì tốt lên.',
          'Phép biến đổi vẫn có thể làm tình trạng xấu đi, kể cả khi vấn đề thực là bất đối xứng của phần dư, vì nó có '
          'thể tạo ra phương sai thay đổi ở nơi trước đó không có.'),
    (581, 'Hệ số xác định R² có một tính chất khiến nó không dùng được để so sánh các mô hình khác số biến: R² không bao '
          'giờ giảm khi thêm biến, kể cả biến hoàn toàn không mang thông tin. Nguyên nhân nằm ngay trong định nghĩa: thêm',
          'Hệ số xác định R² không dùng được để so sánh các mô hình khác số biến, vì R² không bao giờ giảm khi thêm biến, '
          'kể cả biến hoàn toàn không mang thông tin. Lý do nằm ngay trong định nghĩa. Thêm'),
    (582, 'không giải quyết được vấn đề: R là biến đổi đơn điệu của R², nên bị thổi phồng theo đúng cách đó. Công cụ đúng',
          'cũng không giải quyết được vấn đề, vì R là biến đổi đơn điệu của R² nên bị thổi phồng theo đúng cách đó. Công '
          'cụ phù hợp'),
    (604, 'Bốn Mục 2.1.7-2.1.10 tạo thành một bậc thang: mỗi bậc nới lỏng một giả định của bậc trước, đổi lại đòi hỏi '
          'thêm dữ liệu hoặc thêm cấu trúc mô hình.',
          'Các Mục 2.1.7-2.1.10 trình bày bốn khung lý thuyết theo thứ tự, trong đó mỗi khung nới lỏng một giả định của '
          'khung trước và đòi hỏi thêm dữ liệu hoặc thêm cấu trúc mô hình.'),
    (605, 'đặt nền móng cho định giá đấu thầu cạnh tranh bằng một ý tưởng đơn giản mà bền vững: người chào giá chọn',
          'đặt nền móng cho định giá đấu thầu cạnh tranh. Theo khung này, người chào giá chọn'),
    (607, 'Khung này có một giới hạn cấu trúc, và phần mở rộng của đồ án bắt đầu từ đó: P(Win | p, x) được ước lượng từ '
          'hành vi đối thủ trong quá khứ, với giả định ngầm rằng hành vi đó không đổi khi doanh nghiệp đổi chính sách giá. '
          'Vì vậy, môi trường cạnh tranh được xem là ngoại sinh, và đây là mô hình tối ưu một phía thay vì mô hình cân bằng.',
          'Giới hạn cấu trúc của khung này là P(Win | p, x) được ước lượng từ hành vi đối thủ trong quá khứ, với giả định '
          'ngầm rằng hành vi đó không đổi khi doanh nghiệp đổi chính sách giá. Môi trường cạnh tranh vì vậy được xem là '
          'ngoại sinh, và mô hình là tối ưu một phía. Phần mở rộng của đồ án bắt đầu từ giới hạn này.'),
    (611, 'Khác biệt so với khung Friedman nằm ở chỗ này: trong khung cân bằng, hành vi đối thủ là nội sinh, tức được '
          'suy ra từ chính bài toán tối ưu của đối thủ thay vì lấy từ dữ liệu quá khứ.',
          'So với khung Friedman, khung cân bằng coi hành vi đối thủ là nội sinh. Hành vi này được suy ra từ chính bài '
          'toán tối ưu của đối thủ thay vì lấy từ dữ liệu quá khứ.'),
    (615, 'Đây là một phép ánh xạ, trong đó mỗi dòng hàng được coi như một cuộc đấu thầu độc lập với giá trị riêng tư '
          'độc lập, chứ không phải định lý mới; Chương 5',
          'Cách làm này là một phép ánh xạ, trong đó mỗi dòng hàng được coi như một cuộc đấu thầu độc lập với giá trị '
          'riêng tư độc lập, và không tạo ra định lý mới. Chương 5'),
    (617, 'cũng cho thấy một lưu ý phương pháp quan trọng: nếu chính sách giá được sinh ra từ công thức này rồi hồi quy '
          'ngược theo N, độ dốc xấp xỉ −1 là hệ quả của định nghĩa, không phải bằng chứng thực nghiệm.',
          'cũng dẫn đến một lưu ý về phương pháp. Nếu chính sách giá được sinh ra từ công thức này rồi hồi quy ngược theo '
          'N, độ dốc xấp xỉ −1 chỉ là hệ quả của định nghĩa và không mang nội dung thực nghiệm.'),
    (619, 'phản ánh giá trị cận biên của một đơn vị năng lực còn lại, chứ không chỉ phản ánh chi phí biên của sản phẩm.',
          'phản ánh cả giá trị cận biên của một đơn vị năng lực còn lại, ngoài chi phí biên của sản phẩm.'),
    (623, 'Về mặt vận hành, cơ chế bid-price control ở dạng nguyên bản là một quy tắc về quyết định tiếp nhận: nó trả lời '
          'câu hỏi có nên nhận yêu cầu này hay không,',
          'Ở dạng nguyên bản, bid-price control là quy tắc cho quyết định tiếp nhận. Quy tắc này trả lời câu hỏi có nên '
          'nhận yêu cầu hay không,'),
    (623, 'là một bước ánh xạ phải kiểm chứng, không được mặc nhiên thừa nhận.', 'là một bước ánh xạ cần được kiểm chứng.'),
    (623, 'Một bước ánh xạ thứ hai cũng cần kiểm chứng: dùng giá bóng làm tiêu chí hoãn (xếp sau trong hàng đợi) thay vì '
          'tiêu chí từ chối. Hai hành động này khác nhau về bản chất: từ chối giải phóng năng lực, còn hoãn',
          'Bước ánh xạ thứ hai cũng cần kiểm chứng, đó là dùng giá bóng làm tiêu chí hoãn (xếp sau trong hàng đợi) thay '
          'cho tiêu chí từ chối. Từ chối giải phóng năng lực, trong khi hoãn'),
    (625, 'chỉ ra điểm đồ án kế thừa; Mục 2.2.4 định vị đồ án và phát biểu khoảng trống; Mục 2.2.5 nêu đóng góp mới.',
          'chỉ ra điểm đồ án kế thừa. Mục 2.2.4 định vị đồ án và phát biểu khoảng trống, còn Mục 2.2.5 nêu đóng góp mới.'),
    (634, 'bên thắng là bên tối đa hóa điểm chứ không phải bên có giá thấp nhất.',
          'bên thắng là bên đạt điểm cao nhất, kể cả khi giá chào không thấp nhất.'),
    (708, 'Một ô còn trống trong ma trận định vị không tự động có nghĩa là lấp ô đó sẽ cho kết quả tốt hơn.',
          'Việc ô này còn trống chưa đủ để kết luận rằng kết hợp hai nhánh lý thuyết sẽ cho kết quả tốt hơn.'),
    (720, 'Các công việc này không thuộc pha nào của CRISP-DM mà thuộc phạm vi vận trù học',
          'Các công việc này nằm ngoài các pha của CRISP-DM và thuộc phạm vi vận trù học'),
    (796, 'ở dạng thiết kế sẵn sàng triển khai; vì vậy, mọi con số', 'ở dạng thiết kế sẵn sàng triển khai. Vì vậy, mọi con số'),
    # ---------------- CHUONG 3 ----------------
    (819, 'nghĩa là các quan sát ở cấp dòng hàng không độc lập với nhau mà phân cụm theo hồ sơ.',
          'nên các quan sát ở cấp dòng hàng phân cụm theo hồ sơ và không độc lập với nhau.'),
    (850, 'Cấu trúc tần suất cao, giá trị mỗi quyết định nhỏ nhưng tổng tích lũy lớn là dạng bài toán mà hệ thống hỗ trợ '
          'ra quyết định dựa trên dữ liệu tạo ra giá trị lớn nhất.',
          'Với tần suất cao và giá trị mỗi quyết định nhỏ nhưng tổng tích lũy lớn, bài toán này phù hợp với hệ thống hỗ '
          'trợ ra quyết định dựa trên dữ liệu.'),
    (850, 'Cũng vì tần suất này mà cân nhắc thủ công từng trường hợp là không khả thi.',
          'Ở tần suất này, doanh nghiệp không thể cân nhắc thủ công từng trường hợp.'),
    (852, '(Mục 3.2.2). Mục 3.2.3 chỉ ra hai biểu hiện này ràng buộc nhau qua cùng một nguồn lực; Mục 3.2.4',
          '(Mục 3.2.2). Mục 3.2.3 chỉ ra hai biểu hiện này ràng buộc nhau qua cùng một nguồn lực, còn Mục 3.2.4'),
    (854, 'Đây là bất thường có giá trị nghiên cứu rõ rệt nhất trong dữ liệu. Nếu', 'Nếu'),
    (854, 'Dữ liệu cho thấy điều ngược lại: hệ số markup gần như bất động trong khi kết quả thắng thua biến thiên rất mạnh.',
          'Dữ liệu không cho thấy quan hệ này. Hệ số markup gần như không đổi giữa các nhóm cạnh tranh, trong khi kết quả '
          'thắng thua biến thiên rất mạnh (Bảng 3.3).'),
    (877, 'Hiện tượng này dẫn tới hai khả năng, và cả hai đều đáng được nghiên cứu.', 'Hiện tượng này gợi ra hai khả năng.'),
    (881, 'so với cam kết; phân vị 90 đạt', 'so với cam kết. Phân vị 90 đạt'),
    (882, 'và Sales (0,8 ngày); theo giá trị trung bình, thứ tự', 'và Sales (0,8 ngày). Theo giá trị trung bình, thứ tự'),
    (886, 'hội tụ thành lý do khiến bài toán này có ý nghĩa khoa học chứ không chỉ là vấn đề tác nghiệp: tốc độ phản hồi '
          'và chất lượng định giá cạnh tranh nhau trên cùng một năng lực xử lý hữu hạn. Rút ngắn thời gian bằng cách xử lý '
          'nhanh hơn có nguy cơ làm giảm chất lượng phân tích giá; ngược lại,',
          'cho thấy tốc độ phản hồi và chất lượng định giá cạnh tranh nhau trên cùng một năng lực xử lý hữu hạn. Vì vậy, '
          'bài toán có ý nghĩa khoa học bên cạnh ý nghĩa tác nghiệp. Rút ngắn thời gian bằng cách xử lý nhanh hơn có nguy '
          'cơ làm giảm chất lượng phân tích giá. Ngược lại,'),
    (915, 'ở đâu và trong điều kiện nào; nguyên nhân', 'ở đâu và trong điều kiện nào. Nguyên nhân'),
    # ---------------- CHUONG 4 ----------------
    (922, 'về tính không chọn lọc: tỷ lệ thắng trên tập sau khi loại là 63,80%, so với 63,41% trên toàn bộ dữ liệu; chênh '
          'lệch 0,38',
          'về tính không chọn lọc. Tỷ lệ thắng trên tập sau khi loại là 63,80%, so với 63,41% trên toàn bộ dữ liệu, và '
          'chênh lệch 0,38'),
    (926, 'của doanh nghiệp: hồ sơ của khách hàng chiến lược', 'của doanh nghiệp. Theo quy tắc này, hồ sơ của khách hàng chiến lược'),
    (928, 'được dùng nguyên trạng: Effective_Competitors_N', 'được dùng nguyên trạng. Effective_Competitors_N'),
    (928, '4 hoặc 5 ở tầng cao; trung bình 3,086), và Market_Reserve_Bound là cận trên giá dự trữ cấp dòng hàng từ '
          'Sourcing (trung bình 1,99 lần giá vốn; không giá chào lịch sử nào vượt cận này).',
          '4 hoặc 5 ở tầng cao, trung bình 3,086). Market_Reserve_Bound là cận trên giá dự trữ cấp dòng hàng từ Sourcing, '
          'trung bình bằng 1,99 lần giá vốn, và không giá chào lịch sử nào vượt cận này.'),
    (1032, 'Giá trị tuyệt đối và giá trị tương đối dẫn đến hai kết luận khác nhau, và cả hai đều đúng. Theo giá trị tuyệt '
           'đối, khâu Pricing là nút thắt: trung bình 2,39 ngày',
           'Thước đo tuyệt đối và thước đo tương đối chỉ ra hai khâu khác nhau. Theo giá trị tuyệt đối, khâu Pricing là '
           'nút thắt, với trung bình 2,39 ngày'),
    (1032, 'khâu Sales biến động mạnh nhất: hệ số biến thiên 0,760,', 'khâu Sales biến động mạnh nhất, với hệ số biến thiên 0,760,'),
    (1109, 'Từ số liệu Bảng 4.5 có thể rút ra ba nhận xét. Thứ nhất, khả năng giải thích khác nhau rõ rệt giữa các khâu: WBS',
           'Khả năng giải thích của mô hình khác nhau rõ rệt giữa các khâu (Bảng 4.5). WBS'),
    (1109, 'giải thích kém nhất; năm biến độc lập', 'giải thích kém nhất, và năm biến độc lập'),
    (1109, 'Thứ hai, cả bốn mô hình từng khâu đều có', 'Cả bốn mô hình từng khâu cũng đều có'),
    (1109, 'Thứ ba, số lần làm rõ bản vẽ là biến', 'Về biến giải thích, số lần làm rõ bản vẽ là biến'),
    (1109, 'Một điểm dễ gây thắc mắc: độ sâu hàng đợi Pricing có hệ số dương ở cả ba khâu diễn ra trước Pricing (Bảng A.1).',
           'Độ sâu hàng đợi Pricing có hệ số dương ở cả ba khâu diễn ra trước Pricing (Bảng A.1), điều thoạt nhìn khó giải '
           'thích.'),
    (1176, 'tương quan chặt (0,653); Sales tương quan vừa', 'tương quan chặt (0,653), còn Sales tương quan vừa'),
    (1176, 'hai lực ngược chiều triệt tiêu nhau: phần được giải thích của hai khâu tương quan 0,994, vì cùng tăng theo số '
           'cấp phê duyệt, số lần làm rõ bản vẽ và độ sâu hàng đợi; còn phần còn lại tương quan −0,58.',
           'hai lực ngược chiều triệt tiêu nhau. Phần được giải thích của hai khâu tương quan 0,994 vì cùng tăng theo số '
           'cấp phê duyệt, số lần làm rõ bản vẽ và độ sâu hàng đợi, trong khi phần còn lại tương quan −0,58.'),
    (1176, 'ẩn danh dữ liệu; đồ án không phân định', 'ẩn danh dữ liệu, và đồ án không phân định'),
    (1187, 'có thể hiệu chuẩn; đây là hai điều kiện', 'có thể hiệu chuẩn. Đây là hai điều kiện'),
    (1187, 'năng lực phân biệt; nếu chuẩn so sánh', 'năng lực phân biệt. Nếu chuẩn so sánh'),
    (1330, 'sau bước đối soát trạng thái; bước này làm thay đổi', 'sau bước đối soát trạng thái. Bước này làm thay đổi'),
    (1406, 'bị bác bỏ; thời gian dự báo ngoài lớp có sai số tuyệt đối trung bình 0,84 ngày; Sales là khâu',
           'bị bác bỏ. Thời gian dự báo ngoài lớp có sai số tuyệt đối trung bình 0,84 ngày. Sales là khâu'),
    # ---------------- CHUONG 5 ----------------
    (1435, 'Đồ án khai báo hai lựa chọn thiết kế. Thứ nhất, giá bóng được chặn trên', 'Giá bóng được chặn trên'),
    (1435, 'Thứ hai, đồ án triển khai hai dạng chính sách để so sánh: cộng thẳng giá bóng vào giá chào, và đưa',
           'Bên cạnh đó, đồ án triển khai hai dạng chính sách để so sánh, gồm cộng thẳng giá bóng vào giá chào và đưa'),
    (1441, 'bằng 1,3863; dải [P5; P95] này là biên giới hạn cho mọi chính sách ở dạng thực tế: khuyến nghị',
           'bằng 1,3863. Dải [P5; P95] này là biên giới hạn cho mọi chính sách ở dạng thực tế. Khuyến nghị'),
    (1441, 'không làm thay đổi mức giá khuyến nghị: hàm mục tiêu tách rời theo từng dòng hàng nên giá tối ưu của mỗi dòng '
           'không phụ thuộc số lượng; số lượng chỉ',
           'không làm thay đổi mức giá khuyến nghị, vì hàm mục tiêu tách rời theo từng dòng hàng nên giá tối ưu của mỗi '
           'dòng không phụ thuộc số lượng. Số lượng chỉ'),
    (1534, 'Ba đặc tả miền chi phí được hiệu chỉnh như sau:',
           'Cách hiệu chỉnh ba đặc tả miền chi phí được tóm tắt trong khung dưới đây.'),
    (1639, 'Toàn bộ mức điều chỉnh mà đội định giá đang áp dụng chỉ tạo ra khác biệt dưới 1% so với một quy tắc không có '
           'bất kỳ sự tinh vi nào. Kết quả này lặp lại phát hiện ở Mục 3.2.1 dưới dạng tiền.',
           'Nói cách khác, các điều chỉnh giá mà đội định giá đang áp dụng chỉ tạo ra khác biệt dưới 1% so với việc dùng '
           'một hệ số markup cố định. Kết quả này lặp lại phát hiện ở Mục 3.2.1, lần này quy ra tiền.'),
    (1640, 'đã hiệu chuẩn, kẹp trong dải markup lịch sử, cho', 'đã hiệu chuẩn và kẹp trong dải markup lịch sử, cho'),
    (1640, 'nằm ngoài dải; với các dòng này, chính sách chọn', 'nằm ngoài dải, và với các dòng này chính sách chọn'),
    (1641, '[10,64%; 12,97%]; phần chênh khoảng 2 điểm', '[10,64%; 12,97%], và phần chênh khoảng 2 điểm'),
    (1641, '(Smith & Winkler, 2006); giữ nguyên giá đã tối ưu nhưng đánh giá lại dưới 2.000 bộ hệ số rút ngẫu nhiên cho '
           'uplift trung bình +13,81%,',
           '(Smith & Winkler, 2006). Khi giữ nguyên giá đã tối ưu nhưng đánh giá lại dưới 2.000 bộ hệ số rút ngẫu nhiên, '
           'uplift trung bình là +13,81%,'),
    (1642, 'uplift là +12,83%; khoảng chênh đến từ việc', 'uplift là +12,83%. Khoảng chênh này đến từ việc'),
    (1643, 'thay vì cơ chế cân bằng: khi 85% khuyến nghị', 'thay vì cơ chế cân bằng. Khi 85% khuyến nghị'),
    (1643, 'hạn chế của hai đặc tả này: đặc tả A vẫn có 78,0% khuyến nghị chạm biên trên, đặc tả B có 100,0% chạm biên dưới.',
           'hạn chế của hai đặc tả này, vì đặc tả A vẫn có 78,0% khuyến nghị chạm biên trên và đặc tả B có 100,0% chạm '
           'biên dưới.'),
    (1644, 'Đặc tả C ở dạng kẹp cho uplift +10,45%; ở dạng đóng thuần túy, không kẹp, cho +11,68% với xác suất thắng 0,531; '
           'kết hợp hàm phản hồi logistic trong vùng ±5% quanh điểm neo cân bằng cho +12,85%.',
           'Ở dạng kẹp, đặc tả C cho uplift +10,45%. Dạng đóng thuần túy, không kẹp, cho +11,68% với xác suất thắng 0,531, '
           'còn khi kết hợp hàm phản hồi logistic trong vùng ±5% quanh điểm neo cân bằng thì đạt +12,85%.'),
    (1645, 'Thứ hai, đặc tả C vẫn thấp hơn CBPO Realistic 3,46 điểm phần trăm ở dạng kẹp và 1,06 điểm ở dạng lai: cân bằng',
           'Đặc tả C cũng vẫn thấp hơn CBPO Realistic 3,46 điểm phần trăm ở dạng kẹp và 1,06 điểm ở dạng lai, cho thấy cân bằng'),
    (1645, 'Thứ ba, như phân tích độ nhạy ở Mục 5.2.7 cho thấy, kết quả nhạy',
           'Ngoài ra, phân tích độ nhạy ở Mục 5.2.7 cho thấy kết quả nhạy'),
    (1690, 'sang cao; dữ liệu cho mức giảm', 'sang cao, trong khi dữ liệu cho mức giảm'),
    (1691, '(SE 0,0204): bác bỏ b = 0 với p < 0,0001,', '(SE 0,0204) và bác bỏ b = 0 với p < 0,0001,'),
    (1691, 'cũng bác bỏ b = −1: biên giá tối ưu', 'cũng bác bỏ b = −1, tức biên giá tối ưu'),
    (1692, 'tương quan âm với N; giá trị gần −1 là hệ quả của cách xây dựng, không phải bằng chứng thực nghiệm.',
           'tương quan âm với N. Giá trị gần −1 vì vậy là hệ quả của cách xây dựng và không mang nội dung thực nghiệm.'),
    (1693, 'best-response CBPO; do đó phát biểu', 'best-response CBPO. Do đó, phát biểu'),
    (1693, 'nằm hoàn toàn dưới số không: phần lợi nhuận', 'nằm hoàn toàn dưới số không. Như vậy, phần lợi nhuận'),
    (1698, 'cho kết quả cùng dạng: CBPO + λ(Q)·U đạt', 'cho kết quả cùng dạng. Cụ thể, CBPO + λ(Q)·U đạt'),
    (1698, 'một lượng cố định; phần điều tiết', 'một lượng cố định, còn phần điều tiết'),
    (1698, '(bản λ(Q)·U); cả hai nằm hoàn toàn', '(bản λ(Q)·U). Cả hai khoảng nằm hoàn toàn'),
    (1699, 'dưới mọi chính sách giá: không chính sách nào', 'dưới mọi chính sách giá, nghĩa là không chính sách nào'),
    (1699, 'trên dữ liệu quan sát; nếu một cơ chế', 'trên dữ liệu quan sát. Nếu một cơ chế'),
    (1742, 'phát lại đúng 1.500 hồ sơ thực: thời điểm tiếp nhận, thời gian Sales, WBS và Supply Chain giữ nguyên như dữ '
           'liệu; chỉ thời gian chờ',
           'phát lại đúng 1.500 hồ sơ thực. Thời điểm tiếp nhận và thời gian Sales, WBS, Supply Chain giữ nguyên như dữ '
           'liệu, chỉ thời gian chờ'),
    (1748, 'bậc tự do của người nghiên cứu: G1 được thiết kế trước; G2 được bổ sung',
           'bậc tự do của người nghiên cứu. G1 được thiết kế trước. G2 được bổ sung'),
    (1748, 'ánh xạ trực tiếp của bid-price control: hồ sơ vào làn nhanh', 'ánh xạ trực tiếp của bid-price control. Theo G1, hồ sơ vào làn nhanh'),
    (1748, 'mà nó chiếm; làn nhanh xếp theo hạn chót, làn chuẩn theo FIFO.',
           'mà nó chiếm. Làn nhanh xếp theo hạn chót, còn làn chuẩn theo FIFO.'),
    (1777, 'ở dư địa điều phối: trong C1, chỉ khoảng 0,41 ngày thời gian chờ là có thể sắp xếp lại; trong C2, con số này',
           'ở dư địa điều phối. Trong C1, chỉ khoảng 0,41 ngày thời gian chờ là có thể sắp xếp lại, còn trong C2 con số này'),
    (1828, 'Từ Bảng 5.8 có thể rút ra ba kết quả. Thứ nhất, các cơ chế chỉ tác động lên giá (P2, P3, P6) để nguyên tỷ lệ '
           'vi phạm ở 37,67%: đúng như nguyên tắc 2 của thiết kế, giá không giải phóng hàng đợi.',
           'Theo Bảng 5.8, các cơ chế chỉ tác động lên giá (P2, P3, P6) để nguyên tỷ lệ vi phạm ở 37,67%. Kết quả này '
           'đúng như nguyên tắc 2 của thiết kế, vì giá không giải phóng hàng đợi.'),
    (1828, 'Thứ hai, cơ chế đồng bộ P4 đạt lợi nhuận ròng cao nhất trong cả hai kịch bản: +19,09%',
           'Cơ chế đồng bộ P4 đạt lợi nhuận ròng cao nhất trong cả hai kịch bản, với +19,09%'),
    (1828, 'Thứ ba, mức giảm vi phạm này khiêm tốn hơn nhiều so với mức tăng lợi nhuận: điều phối lại',
           'Tuy nhiên, mức giảm vi phạm này khiêm tốn hơn nhiều so với mức tăng lợi nhuận. Điều phối lại'),
    (1866, 'trong kịch bản C2; khoảng tin cậy 95%', 'trong kịch bản C2. Khoảng tin cậy 95%'),
    (1895, 'Hai con số không mâu thuẫn: nhóm U > 1', 'Hai con số này không mâu thuẫn. Nhóm U > 1'),
    (1895, 'khi vào hàng đợi; quy tắc G2', 'khi vào hàng đợi. Quy tắc G2'),
    (1895, 'Như vậy cơ chế bảo vệ cam kết của nhóm nhạy cảm, không rút ngắn',
           'Như vậy, cơ chế bảo vệ cam kết của nhóm nhạy cảm nhưng không rút ngắn'),
    (1898, '(+0,53 điểm ở C1, π = 0,5); khi π_SLA tăng lên 2,0,', '(+0,53 điểm ở C1, π = 0,5). Khi π_SLA tăng lên 2,0,'),
    (1898, '(tỷ lệ làn nhanh giảm từ 71% xuống 60%); không như từ chối, hồ sơ bị hoãn',
           '(tỷ lệ làn nhanh giảm từ 71% xuống 60%). Khác với trường hợp từ chối, hồ sơ bị hoãn'),
    (1946, 'từ +0,17 đến +6,76 điểm; trong C2,', 'từ +0,17 đến +6,76 điểm. Trong C2,'),
    (1946, 'Lợi ích tăng gần tuyến tính theo k: tại π = 1 trong C1, từ +0,30',
           'Lợi ích tăng gần tuyến tính theo k. Tại π = 1 trong C1, lợi ích đi từ +0,30'),
    (1947, 'k cao; vùng âm ở góc', 'k cao, còn vùng âm ở góc'),
    (1982, 'khi các khâu trước chậm; BT2 cho thấy', 'khi các khâu trước chậm. BT2 cho thấy'),
    (1982, 'trên dữ liệu quan sát; BT3 cho thấy', 'trên dữ liệu quan sát. BT3 cho thấy'),
    (1982, 'sau khi việc đã phát sinh; và mô phỏng liên kỳ', 'sau khi việc đã phát sinh. Mô phỏng liên kỳ'),
    (1982, 'Kết luận chung: giá chào tác động đến biên lợi nhuận, còn điều phối tiếp nhận tác động đến năng lực; hai đòn bẩy',
           'Kết luận chung là giá chào tác động đến biên lợi nhuận, còn điều phối tiếp nhận tác động đến năng lực. Hai đòn bẩy'),
    (1991, 'cùng tác động trung bình; hai phép so sánh', 'cùng tác động trung bình. Hai phép so sánh'),
]

# Bo nhan in dam dau doan (5.2.4, 5.3.5 theo yeu cau; 5.2.5 cau dan cut "kết luận về H1 như sau")
LEAD = [
    (1639, 'Cost-Plus. Quy tắc nhân giá vốn', 'Chính sách đơn giản nhất trong Bảng 5.4 là quy tắc Cost-Plus. Quy tắc này nhân giá vốn'),
    (1640, 'CBPO Realistic. Tối ưu giá', 'Chính sách CBPO Realistic, tức tối ưu giá'),
    (1641, 'Độ bất định của các ước lượng. Các uplift trong Bảng 5.4 là ước lượng điểm trên 295 hồ sơ kiểm tra.',
           'Các uplift trong Bảng 5.4 là ước lượng điểm trên 295 hồ sơ kiểm tra, nên đồ án ước lượng thêm độ bất định '
           'của chúng.'),
    (1642, 'Trọng số theo số lượng đặt hàng. Khi cộng gộp', 'Khi tính theo trọng số số lượng, tức cộng gộp'),
    (1643, 'Đặc tả A và B suy biến theo hai hướng ngược nhau. ',
           'Chuyển sang các đặc tả cân bằng, A và B suy biến theo hai hướng ngược nhau. '),
    (1644, 'Đặc tả C phục hồi tính nội suy. ', 'Đặc tả C khắc phục được hiện tượng suy biến này. '),
    (1645, 'Đặc tả C có ba giới hạn. Thứ nhất, tỷ lệ kẹp không đồng đều theo N: 99%',
           'Tuy vậy, đặc tả C vẫn còn giới hạn. Tỷ lệ kẹp không đồng đều theo N, với 99%'),
    (1693, 'Từ ba mặt trên, kết luận về H1 như sau. Hệ quả so sánh tĩnh', 'Tổng hợp ba mặt trên, hệ quả so sánh tĩnh'),
    (1946, 'Quy tắc G2 không có ranh giới đổi dấu. ', 'Trên mặt phẳng chuyển pha, quy tắc G2 không có ranh giới đổi dấu. '),
    (1947, 'Biến thể G1 có ranh giới chuyển pha rõ rệt. G1 dương ở 15 ô và âm ở 15 ô trong C1.',
           'Biến thể G1 cho kết quả khác. Trong C1, G1 dương ở 15 ô và âm ở 15 ô, với ranh giới chuyển pha rõ rệt.'),
    (1948, 'Tín hiệu giá động không bao giờ vượt giả dược. ',
           'Cuối cùng, tín hiệu giá động không vượt giả dược ở bất kỳ ô nào. '),
]

# tham chieu moi duoc phep them (khong phai so lieu)
ALLOW_NEW = {(1748, '1'), (854, 'Bảng 3.3'), (854, '3.3'), (1639, 'Bảng 5.4'), (1639, '5.4')}
# nhan/tham chieu duoc phep bo (cau dan cut "kết luận về H1 như sau")
ALLOW_LOST = {(1693, '1'), (1693, 'H1')}
