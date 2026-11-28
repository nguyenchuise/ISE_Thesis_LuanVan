# -*- coding: utf-8 -*-
"""Noi dung moi cua ban 3.2. Moi so lieu lay tu docs/SoT_v3_SoLieuChuan.md hoac van ban luan van."""

B = 'b'
I = 'i'

# ---------------------------------------------------------------- Chuong 1
P11 = [
    'Trong bối cảnh đó, dữ liệu tác nghiệp mà doanh nghiệp tích lũy hằng ngày – thời điểm tiếp nhận hồ sơ, thời gian '
    'xử lý từng khâu, giá chào và kết quả thắng thua – là một nguồn lực chưa được khai thác. Khai phá dữ liệu cho phép '
    'chuyển nguồn lực này thành công cụ hỗ trợ quyết định: dự báo một hồ sơ sẽ mất bao lâu, ước lượng khả năng thắng ở '
    'từng mức giá, và từ đó chọn mức giá cho lợi nhuận kỳ vọng cao nhất (Bertsimas & Kallus, 2020; Phillips, 2021).',
    'Luận văn đặt nghiên cứu vào bối cảnh cụ thể của một doanh nghiệp phân phối vật tư liên kết và vật tư bảo trì công '
    'nghiệp theo mô hình B2B tại Việt Nam. Mỗi yêu cầu báo giá của khách hàng đi qua bốn khâu xử lý nội bộ và phải được '
    'phản hồi trong bảy ngày làm việc, trong khi giá chào phải đủ cạnh tranh để thắng mà vẫn giữ được biên lợi nhuận. '
    'Đối tượng nghiên cứu được mô tả chi tiết ở Chương 3.',
]
P12_INTRO = ('Vấn đề nghiên cứu được mô tả ở hai mặt: vấn đề ứng dụng mà doanh nghiệp đang gặp (Mục 1.2.1), và khoảng '
             'trống trong tri thức hiện có khiến vấn đề đó chưa được giải quyết thỏa đáng (Mục 1.2.2 và 1.2.3).')
P121 = [
    'Vấn đề ứng dụng nằm ở quy trình báo giá của doanh nghiệp nghiên cứu. Trong kỳ quan sát 299 ngày, doanh nghiệp xử '
    'lý 1.500 hồ sơ yêu cầu báo giá với 8.249 dòng hàng cho 220 khách hàng, tương đương gần 39 quyết định giá mỗi ngày '
    'làm việc. Dữ liệu vận hành cho thấy ba biểu hiện cần giải quyết.',
    [('Thứ nhất, giá chào gần như không phản ứng với cạnh tranh. ', B),
     ('Hệ số markup chỉ dao động trong một dải hẹp (hệ số biến thiên 5,64%) và chỉ thay đổi 0,35 điểm phần trăm giữa '
      'nhóm cạnh tranh thấp và nhóm cạnh tranh cao, trong khi tỷ lệ thắng giảm 22,10 điểm phần trăm. Doanh nghiệp có thể '
      'đang bỏ lại biên lợi nhuận ở cơ hội ít cạnh tranh và mất cơ hội thắng ở nhóm cạnh tranh cao.', '')],
    [('Thứ hai, cam kết thời gian phản hồi bị vi phạm ở mức đáng kể. ', B),
     ('37,67% hồ sơ vượt cam kết bảy ngày làm việc; thời gian xử lý trung vị 6,20 ngày chỉ còn cách cam kết 0,80 ngày. '
      'Doanh nghiệp chưa biết biến động thời gian đến từ khâu nào, nên chưa biết nên can thiệp ở đâu.', '')],
    [('Thứ ba, hai vấn đề trên dùng chung một nguồn lực. ', B),
     ('Khâu Pricing vừa là khâu chậm nhất (trung vị 2,1 ngày) vừa là nơi ra quyết định giá. Giải riêng từng vấn đề có '
      'thể làm vấn đề kia xấu đi. Dữ liệu chứng minh chi tiết cho ba biểu hiện này được trình bày ở Chương 3 (Mục 3.2).', '')],
]
P123_END = ('Ba khoảng trống trên được đối chiếu với các nghiên cứu liên quan và định vị trên ma trận hai chiều ở '
            'Mục 2.2.4 (Bảng 2.4).')
P13_LINK = ('Mỗi câu hỏi được rút trực tiếp từ một biểu hiện của vấn đề ứng dụng (Mục 1.2.1) và một khoảng trống nghiên '
            'cứu (Mục 1.2.3). Câu hỏi của BT1 xuất phát từ việc cam kết thời gian bị vi phạm mà chưa rõ biến động đến từ '
            'khâu nào (khoảng trống 1). Câu hỏi của BT2 xuất phát từ việc giá chào không phản ứng với cạnh tranh trong khi '
            'hàm thắng/thua chưa được đặc tả (khoảng trống 2). Câu hỏi của BT3 xuất phát từ việc giá và thời gian dùng '
            'chung khâu Pricing trong khi định giá và năng lực đang được xử lý tách rời (khoảng trống 3).')
P14A = ('Mục tiêu tổng quát của luận văn là xây dựng và kiểm chứng một chuỗi mô hình dựa trên dữ liệu – dự báo thời gian '
        'xử lý, dự báo xác suất thắng và tối ưu giá báo thầu có xét năng lực xử lý – cho quy trình báo giá B2B của doanh '
        'nghiệp nghiên cứu. Mục tiêu tổng quát được cụ thể hóa thành năm mục tiêu, mỗi mục tiêu có chỉ tiêu đo lường và '
        'tiêu chí đánh giá cụ thể (Bảng 1.3).')
CAP13 = 'Bảng 1.3: Năm mục tiêu nghiên cứu, chỉ tiêu đo lường và tiêu chí đánh giá'
TBL13 = dict(
    widths=[900, 2000, 3000, 3100],
    header=['Mục tiêu', 'Nội dung', 'Chỉ tiêu đo lường', 'Tiêu chí đạt'],
    rows=[
        [[('MT1', B)], 'Dự báo thời gian xử lý hồ sơ và xác định khâu gây biến động (BT1)',
         'Sai số tuyệt đối trung bình ngoài lớp (kiểm chứng chéo 5 lớp) của thời gian tổng; R² hiệu chỉnh; p của kiểm '
         'định Breusch–Pagan; hệ số biến thiên từng khâu kèm khoảng tin cậy 95% bootstrap; tỷ trọng hiệp phương sai '
         'trong phương sai tổng',
         'Đặc tả được chọn thỏa giả định phương sai đều hoặc dùng sai số chuẩn vững; xác định được khâu có hệ số biến '
         'thiên khác biệt có ý nghĩa (khoảng tin cậy không chứa 0)'],
        [[('MT2', B)], 'Dự báo xác suất thắng của từng dòng hàng, đủ tin cậy để làm đầu vào tối ưu giá (BT2)',
         'AUC ngoài mẫu trên tập kiểm tra tách theo cụm dự án, kèm khoảng tin cậy 95%; điểm Brier; đường cong hiệu '
         'chuẩn; dấu hệ số của sáu nhóm biến',
         'AUC ngoài mẫu từ 0,70 trở lên – mức phân biệt chấp nhận được theo Hosmer và cộng sự (2013); mọi hệ số có ý '
         'nghĩa đúng dấu kỳ vọng'],
        [[('MT3', B)], 'Xây dựng chính sách giá tối ưu theo xác suất thắng và kiểm định giả thuyết giá cân bằng H1 (BT3)',
         'Uplift lợi nhuận kỳ vọng so với giá lịch sử trên tập kiểm tra, khoảng tin cậy 95% theo hồ sơ; tỷ lệ khuyến '
         'nghị bị kẹp biên; độ dốc log–log của biên giá theo số đối thủ, sai số chuẩn cụm',
         'Uplift dương, khoảng tin cậy không chứa 0, đa số khuyến nghị là nghiệm nội suy (tỷ lệ kẹp dưới 50%); H1 được '
         'ủng hộ khi chính sách cân bằng vượt best-response có ý nghĩa và khoảng tin cậy độ dốc chứa −1'],
        [[('MT4', B)], 'Đánh giá giá trị của giá bóng năng lực xử lý – giả thuyết H2 – trên dữ liệu tĩnh và trong mô '
         'phỏng liên kỳ (BT3)',
         'Chênh lệch lợi nhuận ròng so với nhánh giả dược nâng giá đồng loạt (điểm phần trăm), khoảng tin cậy 95%; tỷ lệ '
         'hồ sơ vi phạm cam kết bảy ngày',
         'H2 được ủng hộ khi chênh lệch so với giả dược dương có ý nghĩa và tỷ lệ vi phạm không tăng so với hiện trạng'],
        [[('MT5', B)], 'Thiết kế thực nghiệm có kiểm soát để kiểm chứng kết quả mô hình trong vận hành',
         'Tương quan nội cụm và hiệu ứng thiết kế; cỡ mẫu mỗi nhánh và số tháng vận hành ở α = 0,05, công suất 0,80',
         'Thiết kế có nhánh giả dược, đủ công suất phát hiện uplift của MT3 và có chỉ tiêu bảo vệ tỷ lệ thắng'],
    ])
P14B = ('Tiêu chí của MT3 và MT4 được phát biểu dưới dạng kiểm định giả thuyết, nên kết quả có thể là không đạt; luận văn '
        'báo cáo đầy đủ cả trường hợp đó. Mức độ đạt của từng mục tiêu được tổng hợp ở Mục 7.1 (Bảng 7.1).')
P16 = [
    'Báo cáo gồm bảy chương. Chương 1 giới thiệu ngữ cảnh, vấn đề, câu hỏi, mục tiêu và phạm vi nghiên cứu. Chương 2 '
    'trình bày cơ sở lý thuyết cho hai bài toán dự báo và bài toán định giá đấu thầu; tổng quan các nghiên cứu liên quan '
    'cùng ưu, nhược điểm và điểm kế thừa; và phương pháp luận của luận văn. Chương 3 mô tả đối tượng nghiên cứu – doanh '
    'nghiệp, quy trình báo giá, hệ thống dữ liệu – và dùng dữ liệu để chứng minh vấn đề, từ đó đề xuất hướng giải pháp.',
    'Chương 4 và Chương 5 giải quyết vấn đề. Chương 4 trình bày việc thu thập, chuẩn bị dữ liệu, xây dựng và kiểm chứng '
    'hai mô hình dự báo: thời gian xử lý (BT1) và xác suất thắng (BT2). Chương 5 xây dựng mô hình tối ưu giá báo thầu '
    '(BT3), kiểm định hai giả thuyết, đánh giá cơ chế điều phối bằng nghiên cứu mô phỏng có kiểm soát và thiết kế thực '
    'nghiệm A/B kiểm chứng. Chương 6 phân tích nguyên nhân của các kết quả, các hạn chế và đóng góp thực chất. Chương 7 '
    'kết luận theo câu hỏi và mục tiêu nghiên cứu, đưa ra kiến nghị và kế hoạch thực hiện. Phụ lục A–C trình bày kết '
    'quả chi tiết và mã nguồn tái lập.',
]

# ---------------------------------------------------------------- Chuong 2
P2_INTRO = ('Chương này gồm ba phần. Mục 2.1 trình bày cơ sở lý thuyết theo hai nhánh tương ứng với cấu trúc ba bài '
            'toán: nền tảng thống kê cho hai bài toán dự báo (Mục 2.1.1–2.1.6) và lý thuyết định giá đấu thầu cạnh '
            'tranh cho bài toán tối ưu giá (Mục 2.1.7–2.1.10). Mục 2.2 tổng quan các nghiên cứu liên quan, đánh giá ưu, '
            'nhược điểm, chỉ ra điểm luận văn kế thừa và đóng góp mới. Mục 2.3 trình bày phương pháp luận: khung tổ '
            'chức công việc, quy trình nghiên cứu gắn với mục tiêu, bộ chỉ số đánh giá và các lớp kiểm chứng.')
P206 = ('Nhánh lý thuyết thứ hai phục vụ bài toán thứ ba. Bốn mục 2.1.7–2.1.10 tạo thành một bậc thang: mỗi bậc nới lỏng '
        'một giả định của bậc trước, đổi lại đòi hỏi thêm dữ liệu hoặc thêm cấu trúc mô hình.')
P22_INTRO = ('Mục này tổng quan các nghiên cứu liên quan trực tiếp tới ba bài toán: các nghiên cứu ứng dụng gần đây '
             '(Mục 2.2.1) và các hướng phù hợp về khái niệm nhưng không khả thi với dữ liệu hiện có (Mục 2.2.2). '
             'Mục 2.2.3 đánh giá ưu, nhược điểm của từng hướng và chỉ ra điểm luận văn kế thừa; Mục 2.2.4 định vị luận '
             'văn và phát biểu khoảng trống; Mục 2.2.5 nêu đóng góp mới.')
P223A = ('Bảng 2.3 tổng hợp các hướng nghiên cứu ở Mục 2.1 và 2.2 theo ba tiêu chí: ưu điểm, hạn chế khi áp vào bối cảnh '
         'báo giá B2B của luận văn, và phần luận văn kế thừa. Đánh giá này là cơ sở cho việc lựa chọn phương pháp ở '
         'Mục 2.3.')
CAP23 = 'Bảng 2.3: Ưu điểm, hạn chế và điểm kế thừa của các hướng nghiên cứu liên quan'
TBL23 = dict(
    widths=[2300, 2100, 2400, 2200],
    header=['Hướng nghiên cứu', 'Ưu điểm', 'Hạn chế trong bối cảnh luận văn', 'Luận văn kế thừa'],
    rows=[
        ['Định giá best-response (Friedman, 1956)',
         'Đơn giản; chỉ cần giá chào, giá vốn và kết quả thắng thua lịch sử',
         'Coi hành vi đối thủ là ngoại sinh; không xét năng lực xử lý',
         'Hàm mục tiêu lợi nhuận kỳ vọng (p − c)·P(Win) của chính sách CBPO'],
        ['Cân bằng Bayesian Nash (Vickrey, 1961; Harsanyi, 1967; Krishna, 2009)',
         'Nội sinh hóa hành vi đối thủ; nghiệm dạng đóng cho hệ quả kiểm định được',
         'Đòi hỏi biết phân phối chi phí và số đối thủ; giả định cạnh tranh thuần giá',
         'Nghiệm dạng đóng ở cấp dòng hàng (đặc tả A, B, C) và giả thuyết H1'],
        ['Quản trị doanh thu và giá bóng (Gallego & van Ryzin, 1994; Talluri & van Ryzin, 2004)',
         'Định lượng giá trị cận biên của năng lực hữu hạn',
         'Bid-price control là quy tắc tiếp nhận, không phải quy tắc giá; cần ánh xạ sang bối cảnh báo giá',
         'Giá bóng λ(Q) của năng lực Pricing và giả thuyết H2'],
        ['Quy tắc ưu tiên hàng đợi (Cox & Smith, 1961; Vepsalainen & Morton, 1987)',
         'Có nền tảng chứng minh; dễ vận hành',
         'Không gắn với xác suất thắng và lợi nhuận của hồ sơ',
         'Cấu trúc chỉ số ưu tiên dạng ATC cho quy tắc phân luồng G2'],
        ['Hồi quy logistic và hiệu chuẩn xác suất (Hosmer và cộng sự, 2013; Niculescu-Mizil & Caruana, 2005; '
         'Chen & Guestrin, 2016)',
         'Logistic diễn giải được hệ số; mô hình cây tăng cường mạnh về phân biệt',
         'Mô hình phân loại tốt vẫn có thể cho xác suất lệch; hệ số của mô hình cây khó diễn giải',
         'Logistic có đặc tả tường minh và hiệu chuẩn; XGBoost làm đối chứng'],
        ['Định giá theo yêu cầu trong B2B (Agrawal & Ferguson, 2007; Phillips, 2021)',
         'Dùng trực tiếp dữ liệu chào giá của chính doanh nghiệp',
         'Ít báo cáo hiệu chuẩn xác suất và kiểm chứng giả dược',
         'Mô hình phản hồi giá thầu làm đầu vào BT3; bổ sung hiệu chuẩn và giả dược'],
        ['Từ dự báo đến quyết định (Bertsimas & Kallus, 2020; Elmachtoub & Grigas, 2022; Smith & Winkler, 2006)',
         'Gắn dự báo với chất lượng quyết định; cảnh báo lời nguyền của bộ tối ưu',
         'Huấn luyện gắn với bài toán tối ưu phức tạp hơn khi triển khai',
         'Cách dự báo rồi tối ưu, kèm kiểm tra độ lệch khi tối ưu và đánh giá trên cùng mô hình'],
        ['Dự báo thời gian còn lại của quy trình (Verenich và cộng sự, 2019)',
         'So sánh có hệ thống trên nhiều bộ dữ liệu thực',
         'Tập trung độ chính xác dự báo thời gian tổng, ít chẩn đoán nguồn gốc biến động',
         'Dự báo thời gian ngoài lớp (TAT_pred) và phân rã biến động theo khâu ở BT1'],
        ['Đấu giá chấm điểm (Che, 1993)',
         'Đúng về lý thuyết cho cạnh tranh đa chiều',
         'Hàm điểm của khách hàng không quan sát được',
         'Không theo đuổi; đề xuất làm hướng tiếp theo (Mục 7.4)'],
        ['Ước lượng cấu trúc phi tham số (Guerre và cộng sự, 2000)',
         'Khôi phục phân phối chi phí tiềm ẩn từ giá chào',
         'Cần giá chào của mọi bên tham gia',
         'Không theo đuổi; nêu dữ liệu cần thu thập (Mục 7.4)'],
        ['Thực nghiệm có kiểm soát và suy luận theo cụm (Cameron & Miller, 2015; Kohavi và cộng sự, 2020)',
         'Chuẩn thực hành cho suy luận nhân quả và sai số chuẩn cụm',
         'Cần thời gian vận hành và chi phí tổ chức',
         'Sai số chuẩn cụm cho H1; thiết kế A/B ba nhánh có chỉ tiêu bảo vệ'],
        ['Quy trình CRISP-DM (Wirth & Hipp, 2000)',
         'Khung chuẩn, liên tục với công trình trước của tác giả',
         'Không bao quát tối ưu, kiểm định giả thuyết và thực nghiệm',
         'Trục thứ nhất của khung phương pháp (Mục 2.3.1)'],
    ])
P223B = ('Từ đánh giá trên, luận văn kế thừa hàm mục tiêu và nghiệm dạng đóng của nhánh đấu thầu, khái niệm giá bóng của '
         'nhánh quản trị doanh thu, cấu trúc chỉ số ưu tiên của lý thuyết điều độ, và kỷ luật kiểm chứng của nhánh thực '
         'nghiệm có kiểm soát. Hai hướng đấu giá chấm điểm và ước lượng cấu trúc phi tham số không được theo đuổi vì điều '
         'kiện dữ liệu không thỏa mãn.')
P159 = ('So với các nghiên cứu ở Bảng 2.3 và khoảng trống ở Mục 2.2.4, luận văn hướng tới năm đóng góp mới, sắp theo mức '
        'độ chắc chắn giảm dần. Mức độ đứng vững của từng đóng góp sau khi có kết quả được đánh giá lại ở Mục 6.6.')
P23_INTRO = ('Phương pháp luận của luận văn gồm bốn thành phần: khung tổ chức công việc (Mục 2.3.1), quy trình nghiên '
             'cứu gắn với mục tiêu (Mục 2.3.2), bộ chỉ số đánh giá (Mục 2.3.3) và các lớp kiểm chứng (Mục 2.3.4).')
P231_FIG = ('Hình 2.1 thể hiện khung phương pháp và vị trí của từng bài toán trong báo cáo: trục thứ nhất (BT1, BT2) được '
            'triển khai ở Chương 4, trục thứ hai (BT3, nghiên cứu mô phỏng và thiết kế thực nghiệm) ở Chương 5. Thứ tự '
            'phụ thuộc được giữ xuyên suốt: đầu ra của BT1 là đầu vào của BT2, và xác suất thắng đã hiệu chuẩn của BT2 là '
            'đầu vào của BT3.')
P232 = ('Bảng 2.5 nối từng mục tiêu ở Mục 1.4 với phương pháp, dữ liệu, cách kiểm chứng và vị trí trình bày. Mỗi bước '
        'dùng đúng đơn vị phân tích của bài toán: hồ sơ yêu cầu báo giá cho BT1, dòng hàng cho BT2 và BT3.')
CAP25 = 'Bảng 2.5: Quy trình nghiên cứu – mục tiêu, phương pháp, dữ liệu, kiểm chứng và vị trí trình bày'
TBL25 = dict(
    widths=[900, 2500, 1800, 2600, 1200],
    header=['Mục tiêu', 'Phương pháp chính', 'Dữ liệu và đơn vị phân tích', 'Kiểm chứng', 'Vị trí'],
    rows=[
        [[('MT1', B)], 'Hồi quy tuyến tính theo khâu và cho thời gian tổng; chẩn đoán giả định năm bước; so sánh hệ số '
         'biến thiên; phân rã phương sai', '1.500 hồ sơ, cấp hồ sơ',
         'Kiểm chứng chéo 5 lớp; kiểm định Breusch–Pagan; bootstrap 2.000 lần', 'Mục 4.2'],
        [[('MT2', B)], 'Hồi quy logistic sáu nhóm biến; hiệu chuẩn xác suất; ablation theo nhóm biến; XGBoost đối chứng',
         '7.519 dòng hàng thuộc 1.475 hồ sơ, cấp dòng hàng',
         'Tách 80/20 theo cụm dự án; AUC kèm khoảng tin cậy bootstrap; điểm Brier; ước lượng lại trên nhãn trước đối '
         'soát', 'Mục 4.3'],
        [[('MT3', B)], 'Tối ưu giá theo xác suất thắng (CBPO); nghiệm cân bằng với ba đặc tả miền chi phí A, B, C; '
         'kiểm định H1 hai mặt', 'Tập kiểm tra 1.366 dòng hàng thuộc 295 hồ sơ',
         'Đối chiếu điều kiện bậc nhất với dò lưới; sai số chuẩn cụm; khoảng tin cậy bootstrap theo hồ sơ; phân tích '
         'độ nhạy', 'Mục 5.1–5.2'],
        [[('MT4', B)], 'Giá bóng λ(Q) của năng lực Pricing; mô phỏng rời rạc theo sự kiện với bốn cơ chế và hai quy tắc '
         'phân luồng G1, G2', 'Tập kiểm tra; 1.500 hồ sơ thực làm khung mô phỏng',
         'Nhánh giả dược; 200 lần lặp có bất định tham số; hai kịch bản hiệu chỉnh C1, C2; mặt phẳng chuyển pha',
         'Mục 5.1.4, 5.2.6, 5.3'],
        [[('MT5', B)], 'Thiết kế A/B ba nhánh, ngẫu nhiên hóa theo hồ sơ, phân tầng',
         'Tương quan nội cụm, độ lệch chuẩn lợi nhuận và nhịp tiếp nhận ước lượng từ dữ liệu',
         'Tính cỡ mẫu với công suất 0,80 và hiệu chỉnh Bonferroni', 'Mục 5.5'],
    ])
P234A = ('Để kết quả ở Chương 4 và Chương 5 đáng tin, luận văn phân biệt ba lớp kiểm chứng. Xác minh (verification) trả '
         'lời câu hỏi mô hình và mã nguồn có làm đúng điều đã đặc tả hay không. Thẩm định (validation) trả lời câu hỏi mô '
         'hình có đúng trên dữ liệu chưa dùng để ước lượng và có đứng vững trước các cách đọc khác hay không. Thí điểm '
         '(pilot) trả lời câu hỏi kết quả có lặp lại trong vận hành thực hay không. Bảng 2.7 nêu cách thực hiện từng lớp.')
CAP27 = 'Bảng 2.7: Ba lớp kiểm chứng và cách thực hiện trong luận văn'
TBL27 = dict(
    widths=[1500, 2300, 3700, 1500],
    header=['Lớp kiểm chứng', 'Câu hỏi', 'Cách thực hiện', 'Vị trí'],
    rows=[
        [[('Xác minh', B)], 'Mô hình và mã nguồn có làm đúng đặc tả?',
         'Đối chiếu nghiệm điều kiện bậc nhất với dò lưới; tái lập hiện trạng trong mô phỏng trước khi so sánh cơ chế; '
         'chạy lại toàn bộ số liệu, bảng và hình từ dữ liệu gốc bằng một lệnh', 'Mục 5.2.1, 5.3.2; Phụ lục C'],
        [[('Thẩm định', B)], 'Mô hình có đúng trên dữ liệu chưa dùng để ước lượng và vững trước cách đọc khác?',
         'Tách tập theo cụm dự án; dự báo ngoài lớp; hiệu chuẩn xác suất; khoảng tin cậy bootstrap; nhánh giả dược; '
         'phân tích độ nhạy; ước lượng lại trên nhãn trước đối soát', 'Mục 4.2, 4.3, 5.2, 5.3'],
        [[('Thí điểm', B)], 'Kết quả có lặp lại trong vận hành thực?',
         'Thiết kế A/B ba nhánh có giả dược và chỉ tiêu bảo vệ; thí điểm bộ lọc phân luồng ở chế độ xếp thứ tự – đề '
         'xuất, chưa thực hiện trong phạm vi luận văn', 'Mục 5.5, 7.5'],
    ])
P234B = ('Hai lớp đầu được thực hiện đầy đủ trong luận văn. Lớp thứ ba vượt khỏi phạm vi thời gian của luận văn nên được '
         'trình bày ở dạng thiết kế sẵn sàng triển khai; mọi con số ở Chương 4 và Chương 5 vì vậy là kết quả phản thực '
         'dựa trên mô hình, chưa phải bằng chứng nhân quả.')

# ---------------------------------------------------------------- Chuong 3
P3_INTRO = ('Chương này mô tả đối tượng nghiên cứu và dùng dữ liệu vận hành để xác định vấn đề. Mục 3.1 giới thiệu doanh '
            'nghiệp, quy trình báo giá, hệ thống dữ liệu và quy mô hoạt động. Mục 3.2 trình bày các biểu hiện của vấn đề '
            'kèm số liệu chứng minh, rồi đề xuất hướng giải pháp làm cơ sở cho Chương 4 và Chương 5. Mọi số liệu trong '
            'chương được tính từ bộ dữ liệu nghiên cứu trong kỳ quan sát 299 ngày.')
P311 = ('Với cấu trúc này, quyết định giá nằm ở cuối một chuỗi công việc nội bộ: hồ sơ chỉ vào hàng đợi Pricing sau khi '
        'đã được tiếp nhận và phân rã kỹ thuật, và thời gian hồ sơ nằm ở mỗi khâu cộng thẳng vào thời gian phản hồi '
        'khách hàng. Vì vậy luận văn xem thời gian xử lý và giá chào là hai mặt của cùng một quy trình, chứ không phải '
        'hai bài toán tách rời.')
P111 = ('Mục này xác định vấn đề của đối tượng nghiên cứu bằng dữ liệu vận hành. Hai biểu hiện được chứng minh lần lượt: '
        'quyết định giá gần như không phản ứng với cạnh tranh (Mục 3.2.1) và cam kết thời gian phản hồi bị vi phạm ở mức '
        'đáng kể (Mục 3.2.2). Mục 3.2.3 chỉ ra hai biểu hiện này ràng buộc nhau qua cùng một nguồn lực; Mục 3.2.4 đề '
        'xuất hướng giải pháp.')
P324A = ('Từ các biểu hiện trên, luận văn đề xuất giải quyết vấn đề bằng một chuỗi ba bài toán nối tiếp, trong đó đầu ra '
         'của bài toán trước là đầu vào của bài toán sau, và kết thúc bằng một thiết kế thực nghiệm để kiểm chứng trong '
         'vận hành. Bảng 3.4 nối từng vấn đề với bằng chứng, hướng giải pháp và nơi giải quyết.')
CAP34 = 'Bảng 3.4: Vấn đề, bằng chứng từ dữ liệu và hướng giải pháp đề xuất'
TBL34 = dict(
    widths=[2000, 2600, 2700, 1700],
    header=['Vấn đề', 'Bằng chứng từ dữ liệu', 'Hướng giải pháp', 'Nơi giải quyết'],
    rows=[
        ['Thời gian phản hồi vượt cam kết, chưa rõ biến động đến từ khâu nào',
         '37,67% hồ sơ vượt 7 ngày; trung vị 6,20 ngày, phân vị 90 là 9,89 ngày; Pricing chậm nhất (trung vị 2,1 ngày)',
         'Dự báo thời gian theo khâu và thời gian tổng; phân rã cấu trúc biến động (BT1)', 'Chương 4 (Mục 4.2)'],
        ['Giá chào không phản ứng với cạnh tranh',
         'Hệ số biến thiên của markup 5,64%; markup đổi 0,35 điểm % trong khi tỷ lệ thắng giảm 22,10 điểm % từ nhóm '
         'cạnh tranh thấp sang cao',
         'Mô hình xác suất thắng có đặc tả tường minh và hiệu chuẩn (BT2)', 'Chương 4 (Mục 4.3)'],
        ['Chưa có căn cứ chọn giá theo khả năng thắng',
         'Cùng bằng chứng trên; giá lịch sử gần như một hệ số nhân cố định trên giá vốn',
         'Tối ưu giá theo xác suất thắng; đối sánh nghiệm cân bằng; kiểm định H1 (BT3)', 'Chương 5 (Mục 5.1–5.2)'],
        ['Giá và thời gian dùng chung một nguồn lực',
         'Khâu Pricing vừa chậm nhất vừa là nơi ra quyết định giá',
         'Giá bóng của năng lực; kiểm định H2; mô phỏng phân luồng liên kỳ', 'Chương 5 (Mục 5.1.4, 5.3)'],
        ['Kết quả mô hình chưa phải bằng chứng nhân quả',
         'Mọi đánh giá dựa trên dữ liệu quan sát; chưa có can thiệp ngẫu nhiên hóa',
         'Thiết kế thực nghiệm A/B ba nhánh có giả dược', 'Chương 5 (Mục 5.5), Chương 7 (Mục 7.5)'],
    ])
P324B = ('Hướng giải pháp xét hai đòn bẩy mà doanh nghiệp kiểm soát được: mức giá chào và thứ tự xử lý hồ sơ. Chương 4 '
         'và Chương 5 kiểm tra bằng dữ liệu mỗi đòn bẩy tạo ra giá trị ở đâu và trong điều kiện nào; nguyên nhân của các '
         'kết quả được phân tích ở Chương 6.')

# ---------------------------------------------------------------- Chuong 4
P4_INTRO = ('Chương này giải quyết hai bài toán dự báo theo trục CRISP-DM của khung phương pháp (Hình 2.1). Mục 4.1 '
            'trình bày việc thu thập và chuẩn bị dữ liệu dùng chung cho cả luận văn. Mục 4.2 xây dựng mô hình dự báo thời '
            'gian xử lý (BT1): đặc tả, chẩn đoán giả định, rồi kết quả và cấu trúc biến động theo khâu. Mục 4.3 xây dựng '
            'mô hình xác suất thắng (BT2): đặc tả, hiệu chuẩn, rồi kết quả ngoài mẫu. Mục 4.4 tóm tắt kết quả sơ bộ và '
            'đầu ra chuyển sang Chương 5. Mọi con số trong chương được tính trực tiếp từ mã nguồn ở Phụ lục C.')
P41 = ('Dữ liệu được trích xuất từ hệ thống ERP liên kết CRM và Sourcing, với cấu trúc hai cấp đã mô tả ở Mục 3.1.2. '
       'Mục này trình bày ba bước chuẩn bị áp dụng chung cho cả ba bài toán: làm sạch và xử lý giá trị khuyết, xây dựng '
       'đặc trưng, và quy tắc phân chia dữ liệu.')
P42 = ('Mục 4.2.1–4.2.3 trình bày đặc tả mô hình, quy trình chẩn đoán và khung diễn giải được xác định trước khi xem kết '
       'quả; Mục 4.2.4–4.2.8 trình bày kết quả.')
P43 = ('Mục 4.3.1–4.3.3 trình bày đặc tả, sáu nhóm biến và quy trình hiệu chuẩn; Mục 4.3.4–4.3.7 trình bày kết quả ước '
       'lượng và kiểm chứng ngoài mẫu.')
P44 = [
    'Hai mô hình dự báo đạt tiêu chí đặt ra ở Mục 1.4. Với BT1 (MT1), thang đo gốc kèm sai số chuẩn vững HC3 được chọn '
    'sau khi biến đổi logarit bị bác bỏ; thời gian dự báo ngoài lớp có sai số tuyệt đối trung bình 0,84 ngày; Sales là '
    'khâu biến động tương đối cao nhất (hệ số biến thiên 0,760) và 47,4% phương sai của tổng thời gian bốn khâu là hiệp '
    'phương sai. Với BT2 (MT2), AUC ngoài mẫu đạt 0,781 (khoảng tin cậy 95% [0,758; 0,805]), điểm Brier 0,181, và mọi '
    'hệ số có ý nghĩa đều đúng dấu kỳ vọng.',
    'Hai đầu ra được chuyển sang Chương 5: thời gian dự báo ngoài lớp TAT_pred của BT1 – đã dùng làm biến của BT2 – và '
    'xác suất thắng đã hiệu chuẩn của BT2, đầu vào trực tiếp của bài toán tối ưu giá. Hai giới hạn đi kèm cũng được '
    'chuyển tiếp: các hệ số hàng đợi và thời gian là liên hệ có điều kiện trên dữ liệu quan sát, và chúng nhạy với cách '
    'chốt trạng thái đơn hàng (Mục 4.3.4).',
]

# ---------------------------------------------------------------- Chuong 5
P5_INTRO = ('Chương này giải quyết bài toán thứ ba theo trục thứ hai của khung phương pháp, dùng xác suất thắng đã hiệu '
            'chuẩn ở Chương 4 làm đầu vào. Mục 5.1 xây dựng mô hình tối ưu giá, nghiệm cân bằng, giá bóng của năng lực và '
            'các kiểm định. Mục 5.2 trình bày kết quả trên dữ liệu tĩnh: kiểm chứng điều kiện bậc nhất, đối sánh ba đặc '
            'tả cân bằng, kiểm định H1, H2 và phân tích độ nhạy. Mục 5.3 đánh giá cơ chế điều phối bằng nghiên cứu mô '
            'phỏng liên kỳ có kiểm soát. Mục 5.4 tổng hợp kết quả của cả ba bài toán. Mục 5.5 trình bày thiết kế thực '
            'nghiệm A/B để kiểm chứng các kết quả trong vận hành thực.')
P55 = ('Mục này trình bày lớp kiểm chứng thứ ba trong khung ở Mục 2.3.4 – thí điểm có kiểm soát: thiết kế thực nghiệm '
       '(Mục 5.5.1) và tham số cỡ mẫu ước lượng từ chính dữ liệu nghiên cứu (Mục 5.5.2). Thực nghiệm chưa được tiến hành '
       'trong phạm vi luận văn; kế hoạch thực hiện được trình bày ở Mục 7.5.')

# ---------------------------------------------------------------- Chuong 7
P71 = ('Bảng 7.1 đối chiếu kết quả với năm mục tiêu đã đặt ở Mục 1.4. MT1, MT2 và MT5 đạt; MT3 đạt ở phần chính sách giá '
       'nhưng giả thuyết H1 bị bác bỏ; MT4 cho kết quả tách đôi theo vị trí sử dụng giá bóng – không tạo giá trị khi gắn '
       'vào giá chào, tạo giá trị trong mô phỏng khi dùng làm quy tắc phân luồng.')
CAP71 = 'Bảng 7.1: Mức độ đạt của năm mục tiêu nghiên cứu'
TBL71 = dict(
    widths=[900, 4800, 3300],
    header=['Mục tiêu', 'Kết quả chính', 'Mức độ đạt'],
    rows=[
        [[('MT1', B)], 'Thang đo gốc kèm HC3 (Breusch–Pagan p = 0,609); sai số tuyệt đối trung bình ngoài lớp 0,84 ngày; '
         'Sales có hệ số biến thiên cao nhất (0,760), khác biệt có ý nghĩa; 47,4% phương sai tổng bốn khâu là hiệp '
         'phương sai', 'Đạt'],
        [[('MT2', B)], 'AUC ngoài mẫu 0,781 [0,758; 0,805]; điểm Brier 0,181; mọi hệ số có ý nghĩa đúng dấu, kể cả cạnh '
         'tranh (−0,133), hàng đợi (−0,222) và thời gian dự báo (−0,093)', 'Đạt'],
        [[('MT3', B)], 'CBPO +13,91% [9,05%; 18,99%], tỷ lệ kẹp 36,4%; độ dốc lịch sử −0,0033, độ dốc của giá tối ưu '
         '−0,37; đặc tả C thấp hơn CBPO −3,46 điểm % [−4,30; −2,72]',
         'Đạt ở phần chính sách giá; H1 bị bác bỏ'],
        [[('MT4', B)], 'Tĩnh: λ(Q) so với giả dược −0,18 điểm % [−0,27; −0,11], vi phạm không đổi. Mô phỏng: phân luồng G2 '
         'vượt giả dược +1,91 (C1) đến +6,56 điểm % (C2); vi phạm giảm từ 37,67% xuống 36,0% – 32,2%',
         'H2 bị bác bỏ ở dạng tín hiệu giá; được ủng hộ có điều kiện ở dạng quy tắc phân luồng (mô phỏng)'],
        [[('MT5', B)], 'Ba nhánh cần 382 hồ sơ mỗi nhánh, 7,5 tháng; chỉ tiêu bảo vệ 5 điểm % cần 12,3 tháng; tương quan '
         'nội cụm 0,200, hiệu ứng thiết kế 1,818', 'Đạt ở mức thiết kế; chưa triển khai'],
    ])
P75A = ('Các kiến nghị ở Mục 7.3 được sắp thành kế hoạch bốn giai đoạn theo ba nguyên tắc: xác nhận dữ liệu trước khi thử '
        'nghiệm, thử nghiệm có đối chứng trước khi triển khai rộng, và chỉ cân nhắc chế độ từ chối hồ sơ sau khi đã đo '
        'được chi phí thực của một lần vi phạm. Thời lượng ở Bảng 7.5 tính từ tham số cỡ mẫu ở Mục 5.5.2 với nhịp tiếp '
        'nhận 152,5 hồ sơ mỗi tháng.')
CAP75 = 'Bảng 7.5: Kế hoạch thực hiện theo giai đoạn'
TBL75 = dict(
    widths=[1600, 1500, 3500, 2400],
    header=['Giai đoạn', 'Thời lượng dự kiến', 'Nội dung chính', 'Đầu ra và điều kiện chuyển tiếp'],
    rows=[
        [[('1 – Chuẩn bị', B)], '1 tháng',
         'Xác nhận với doanh nghiệp thời điểm có giá mục tiêu, nguồn gốc ba trường CRM/Sourcing và quy trình đối soát '
         'trạng thái đơn hàng; huấn luyện lại BT1, BT2 trên dữ liệu mới nhất; đăng ký trước chỉ tiêu chính, chỉ tiêu bảo '
         'vệ và quy tắc dừng',
         'Tài liệu đăng ký trước. Nếu giá mục tiêu chỉ có sau khi có kết quả, ước lượng lại BT2, BT3 trước khi sang giai '
         'đoạn 2'],
        [[('2 – Thí điểm vận hành', B)], '2 tháng',
         'Thí điểm bộ lọc phân luồng G2 ở chế độ xếp thứ tự; chuẩn hóa yêu cầu kỹ thuật để giảm số lần làm rõ bản vẽ; đo '
         'chi phí thực của một lần vi phạm cam kết',
         'Tỷ lệ vi phạm và thời gian chờ của hồ sơ giá trị cao; ước lượng π_SLA'],
        [[('3 – Thực nghiệm A/B ba nhánh', B)], '7,5 tháng cho chỉ tiêu chính; tới 12,3 tháng cho chỉ tiêu bảo vệ',
         'Ngẫu nhiên hóa theo hồ sơ, phân tầng theo phân hạng khách hàng và cường độ cạnh tranh: đối chứng; định giá xác '
         'suất thắng hiệu chuẩn có neo đặc tả C; giả dược nâng giá đồng loạt. Khoảng 382 hồ sơ mỗi nhánh',
         'Phân tích chính ở tháng 7,5: uplift lợi nhuận so với giả dược. Kết luận về tỷ lệ thắng ở tháng 12,3 với biên '
         'không thua kém 5 điểm %'],
        [[('4 – Triển khai và theo dõi', B)], 'Liên tục sau giai đoạn 3',
         'Triển khai nhánh thắng; huấn luyện lại định kỳ; theo dõi chỉ số ổn định và lưu vết các lần người định giá ghi '
         'đè; chỉ cân nhắc chế độ từ chối khi chi phí vi phạm thực vượt ngưỡng hòa vốn khoảng 149 USD',
         'Quy trình vận hành chuẩn và báo cáo định kỳ'],
    ])
P75B = ('Tổng thời gian từ chuẩn bị tới kết luận về chỉ tiêu bảo vệ là khoảng 15 tháng. Thiết kế hai nhánh không có giả '
        'dược rút thời gian xuống 4,1 tháng cho chỉ tiêu chính, nhưng khi đó không tách được hiệu ứng cơ chế khỏi hiệu '
        'ứng nâng giá, nên luận văn không khuyến nghị lựa chọn này. Thực nghiệm ngẫu nhiên hóa thứ tự xử lý để nhận dạng '
        'độ nhạy thời gian của khách hàng (Hướng 3, Mục 7.4) có thể lồng vào giai đoạn 2 nếu doanh nghiệp chấp nhận xáo '
        'trộn thứ tự ở một phần hồ sơ.')

# ---------------------------------------------------------------- Tai lieu tham khao (APA 7)
def _j(authors_year_title, journal_vol, rest, doi=None):
    segs = [(authors_year_title, ''), (journal_vol, I), (rest, '')]
    if doi:
        segs.append((' https://doi.org/' + doi, ''))
    return segs


def _b(authors_year, title, rest, doi=None):
    segs = [(authors_year, ''), (title, I), (rest, '')]
    if doi:
        segs.append((' https://doi.org/' + doi, ''))
    return segs


REFS = [
    _j('Agrawal, V., & Ferguson, M. E. (2007). Bid-response models for customized pricing. ',
       'Journal of Revenue and Pricing Management, 6', '(3), 212–228.'),
    _j('Akaike, H. (1974). A new look at the statistical model identification. ',
       'IEEE Transactions on Automatic Control, 19', '(6), 716–723.', '10.1109/TAC.1974.1100705'),
    _j('Bartlett, M. S. (1937). Properties of sufficiency and statistical tests. ',
       'Proceedings of the Royal Society of London. Series A, 160', '(901), 268–282.', '10.1098/rspa.1937.0109'),
    _j('Bertsimas, D., & Kallus, N. (2020). From predictive to prescriptive analytics. ',
       'Management Science, 66', '(3), 1025–1044.', '10.1287/mnsc.2018.3253'),
    _b('Brent, R. P. (1973). ', 'Algorithms for minimization without derivatives', '. Prentice-Hall.'),
    _j('Breusch, T. S., & Pagan, A. R. (1979). A simple test for heteroscedasticity and random coefficient variation. ',
       'Econometrica, 47', '(5), 1287–1294.', '10.2307/1911963'),
    _j('Brier, G. W. (1950). Verification of forecasts expressed in terms of probability. ',
       'Monthly Weather Review, 78', '(1), 1–3.', '10.1175/1520-0493(1950)078<0001:VOFEIT>2.0.CO;2'),
    _j('Brown, M. B., & Forsythe, A. B. (1974). Robust tests for the equality of variances. ',
       'Journal of the American Statistical Association, 69', '(346), 364–367.', '10.1080/01621459.1974.10482955'),
    _j('Cameron, A. C., & Miller, D. L. (2015). A practitioner’s guide to cluster-robust inference. ',
       'Journal of Human Resources, 50', '(2), 317–372.', '10.3368/jhr.50.2.317'),
    _j('Che, Y.-K. (1993). Design competition through multidimensional auctions. ',
       'The RAND Journal of Economics, 24', '(4), 668–680.', '10.2307/2555752'),
    _b('Chen, T., & Guestrin, C. (2016). XGBoost: A scalable tree boosting system. In ',
       'Proceedings of the 22nd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining',
       ' (pp. 785–794). ACM.', '10.1145/2939672.2939785'),
    _b('Cox, D. R., & Smith, W. L. (1961). ', 'Queues', '. Methuen.'),
    _j('Efron, B. (1979). Bootstrap methods: Another look at the jackknife. ',
       'The Annals of Statistics, 7', '(1), 1–26.', '10.1214/aos/1176344552'),
    _j('Elmachtoub, A. N., & Grigas, P. (2022). Smart “predict, then optimize”. ',
       'Management Science, 68', '(1), 9–26.', '10.1287/mnsc.2020.3922'),
    _j('Friedman, L. (1956). A competitive bidding strategy. ',
       'Operations Research, 4', '(1), 104–112.', '10.1287/opre.4.1.104'),
    _j('Gallego, G., & van Ryzin, G. (1994). Optimal dynamic pricing of inventories with stochastic demand over finite '
       'horizons. ', 'Management Science, 40', '(8), 999–1020.', '10.1287/mnsc.40.8.999'),
    _j('Guerre, E., Perrigne, I., & Vuong, Q. (2000). Optimal nonparametric estimation of first-price auctions. ',
       'Econometrica, 68', '(3), 525–574.', '10.1111/1468-0262.00123'),
    _j('Harsanyi, J. C. (1967). Games with incomplete information played by “Bayesian” players, I–III. Part I. The basic '
       'model. ', 'Management Science, 14', '(3), 159–182.', '10.1287/mnsc.14.3.159'),
    _b('Hosmer, D. W., Lemeshow, S., & Sturdivant, R. X. (2013). ', 'Applied logistic regression', ' (3rd ed.). Wiley.',
       '10.1002/9781118548387'),
    _j('Jarque, C. M., & Bera, A. K. (1980). Efficient tests for normality, homoscedasticity and serial independence of '
       'regression residuals. ', 'Economics Letters, 6', '(3), 255–259.', '10.1016/0165-1765(80)90024-5'),
    _b('Kohavi, R., Tang, D., & Xu, Y. (2020). ',
       'Trustworthy online controlled experiments: A practical guide to A/B testing', '. Cambridge University Press.',
       '10.1017/9781108653985'),
    _b('Krishna, V. (2009). ', 'Auction theory', ' (2nd ed.). Academic Press.'),
    _j('Kruskal, W. H., & Wallis, W. A. (1952). Use of ranks in one-criterion variance analysis. ',
       'Journal of the American Statistical Association, 47', '(260), 583–621.', '10.1080/01621459.1952.10483441'),
    _j('MacKinnon, J. G., & White, H. (1985). Some heteroskedasticity-consistent covariance matrix estimators with '
       'improved finite sample properties. ', 'Journal of Econometrics, 29', '(3), 305–325.',
       '10.1016/0304-4076(85)90158-7'),
    _b('McFadden, D. (1974). Conditional logit analysis of qualitative choice behavior. In P. Zarembka (Ed.), ',
       'Frontiers in econometrics', ' (pp. 105–142). Academic Press.'),
    _j('Nagelkerke, N. J. D. (1991). A note on a general definition of the coefficient of determination. ',
       'Biometrika, 78', '(3), 691–692.', '10.1093/biomet/78.3.691'),
    _j('Nash, J. F. (1950). Equilibrium points in n-person games. ',
       'Proceedings of the National Academy of Sciences, 36', '(1), 48–49.', '10.1073/pnas.36.1.48'),
    _b('Niculescu-Mizil, A., & Caruana, R. (2005). Predicting good probabilities with supervised learning. In ',
       'Proceedings of the 22nd International Conference on Machine Learning', ' (pp. 625–632). ACM.',
       '10.1145/1102351.1102430'),
    _b('Phillips, R. L. (2021). ', 'Pricing and revenue optimization', ' (2nd ed.). Stanford Business Books.'),
    _j('Schwarz, G. (1978). Estimating the dimension of a model. ',
       'The Annals of Statistics, 6', '(2), 461–464.', '10.1214/aos/1176344136'),
    _j('Smith, J. E., & Winkler, R. L. (2006). The optimizer’s curse: Skepticism and postdecision surprise in decision '
       'analysis. ', 'Management Science, 52', '(3), 311–322.', '10.1287/mnsc.1050.0451'),
    _j('Stone, M. (1974). Cross-validatory choice and assessment of statistical predictions. ',
       'Journal of the Royal Statistical Society: Series B (Methodological), 36', '(2), 111–147.',
       '10.1111/j.2517-6161.1974.tb00994.x'),
    _b('Talluri, K. T., & van Ryzin, G. J. (2004). ', 'The theory and practice of revenue management', '. Springer.',
       '10.1007/b139000'),
    _j('Vepsalainen, A. P. J., & Morton, T. E. (1987). Priority rules for job shops with weighted tardiness costs. ',
       'Management Science, 33', '(8), 1035–1047.', '10.1287/mnsc.33.8.1035'),
    _j('Verenich, I., Dumas, M., La Rosa, M., Maggi, F. M., & Teinemaa, I. (2019). Survey and cross-benchmark comparison '
       'of remaining time prediction methods in business process monitoring. ',
       'ACM Transactions on Intelligent Systems and Technology, 10', '(4), Article 34.'),
    _j('Vickrey, W. (1961). Counterspeculation, auctions, and competitive sealed tenders. ',
       'The Journal of Finance, 16', '(1), 8–37.', '10.1111/j.1540-6261.1961.tb02789.x'),
    _j('White, H. (1980). A heteroskedasticity-consistent covariance matrix estimator and a direct test for '
       'heteroskedasticity. ', 'Econometrica, 48', '(4), 817–838.', '10.2307/1912934'),
    _b('Wirth, R., & Hipp, J. (2000). CRISP-DM: Towards a standard process model for data mining. In ',
       'Proceedings of the 4th International Conference on the Practical Applications of Knowledge Discovery and Data '
       'Mining', ' (pp. 29–39).'),
]
