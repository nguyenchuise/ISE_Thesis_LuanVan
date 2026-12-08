# Tạo tài liệu câu hỏi phản biện + kịch bản thuyết trình (python-docx)
import json, subprocess, sys
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn

OUT = sys.argv[1]
NAVY = RGBColor(0x16, 0x32, 0x4F)
AMBER = RGBColor(0xB0, 0x76, 0x05)
GREY = RGBColor(0x5B, 0x6B, 0x7D)

notes = json.loads(subprocess.check_output(["node", "-e", "console.log(JSON.stringify(require('./notes.js')))"]))

doc = Document()
sec = doc.sections[0]
sec.page_height, sec.page_width = Cm(29.7), Cm(21.0)
sec.left_margin = sec.right_margin = Cm(2.2)
sec.top_margin = sec.bottom_margin = Cm(2.0)

st = doc.styles["Normal"]
st.font.name = "Times New Roman"; st.font.size = Pt(12)
st.element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
st.paragraph_format.space_after = Pt(4)
st.paragraph_format.line_spacing = 1.15
for h, sz in (("Heading 1", 15), ("Heading 2", 13)):
    s = doc.styles[h]; s.font.name = "Times New Roman"; s.font.size = Pt(sz); s.font.bold = True; s.font.color.rgb = NAVY
    s.element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
    rf = s.element.rPr.rFonts
    for a in ("w:asciiTheme", "w:hAnsiTheme", "w:eastAsiaTheme", "w:cstheme"):
        if rf.get(qn(a)) is not None: del rf.attrib[qn(a)]
    rf.set(qn("w:ascii"), "Times New Roman"); rf.set(qn("w:hAnsi"), "Times New Roman")
    s.paragraph_format.space_before = Pt(14 if h == "Heading 1" else 10); s.paragraph_format.space_after = Pt(4)

def para(text, bold=False, italic=False, color=None, size=None, align=None, after=None):
    p = doc.add_paragraph()
    r = p.add_run(text); r.bold = bold; r.italic = italic
    if color: r.font.color.rgb = color
    if size: r.font.size = Pt(size)
    if align: p.alignment = align
    if after is not None: p.paragraph_format.space_after = Pt(after)
    return p

QN = [0]
def qa(q, a):
    QN[0] += 1
    p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(6); p.paragraph_format.space_after = Pt(2); p.paragraph_format.keep_with_next = True
    r = p.add_run(f"Câu {QN[0]}. "); r.bold = True; r.font.color.rgb = AMBER
    r = p.add_run(q); r.bold = True
    p = doc.add_paragraph(); p.paragraph_format.left_indent = Cm(0.6)
    r = p.add_run("Trả lời. "); r.italic = True; r.font.color.rgb = GREY
    p.add_run(a)

# ---------------- Trang đầu ----------------
para("CÂU HỎI PHẢN BIỆN DỰ KIẾN VÀ HƯỚNG TRẢ LỜI", bold=True, color=NAVY, size=17, align=WD_ALIGN_PARAGRAPH.CENTER, after=2)
para("Tài liệu chuẩn bị bảo vệ đồ án tốt nghiệp · Chu Thái Nguyên · 2470590 · tháng 12/2026", italic=True, color=GREY, size=11, align=WD_ALIGN_PARAGRAPH.CENTER, after=10)
para("Cách dùng", bold=True, color=NAVY)
for t in [
    "Mỗi câu trả lời nên gói trong 20 đến 40 giây. Mở đầu bằng con số hoặc kết luận, sau đó mới giải thích.",
    "Luôn nói rõ kết quả đến từ dữ liệu quan sát, từ mô hình, hay từ mô phỏng. Hội đồng thường hỏi dồn vào chỗ này.",
    "Nếu câu hỏi chạm vào giới hạn, thừa nhận giới hạn trước, rồi nêu cách đồ án đã kiểm soát nó và bước kiểm chứng tiếp theo.",
    "Các slide dự phòng D1 đến D5 (slide 17 đến 21) dùng để mở khi cần trả lời sâu.",
]:
    p = doc.add_paragraph(t, style="List Bullet")

# ---------------- Phần A ----------------
doc.add_heading("Phần A. Câu hỏi theo từng slide", level=1)

doc.add_heading("Slide 2-3 · Bối cảnh và vấn đề", level=2)
qa("Con số 39 quyết định giá mỗi ngày được tính thế nào?",
   "Mỗi dòng hàng trong hồ sơ là một quyết định giá. 8.249 dòng hàng chia cho số ngày làm việc trong kỳ quan sát 299 ngày cho khoảng 39 dòng mỗi ngày. Con số này chỉ dùng để mô tả nhịp độ, không đi vào mô hình.")
qa("Doanh nghiệp là ai? Dữ liệu có đáng tin không?",
   "Theo yêu cầu bảo mật, tên doanh nghiệp được ẩn danh. Dữ liệu trích từ ERP, nối với CRM và Sourcing, đã qua xử lý bảo mật có tiêm nhiễu. Vì vậy em diễn giải kết luận định tính mạnh hơn từng con số cụ thể. Toàn bộ mã nguồn để tái lập kết quả nằm ở Phụ lục C.")
qa("Markup gần như không đổi có thể chỉ là chính sách cố định của công ty. Vì sao gọi đó là vấn đề?",
   "Đúng là hành vi hiện tại là cost-plus: độ dốc log-log của markup theo số đối thủ chỉ là −0,0033 (p = 0,169). Vấn đề là tỷ lệ thắng giảm 22,10 điểm phần trăm từ tầng cạnh tranh thấp lên cao, trong khi markup chỉ đổi 0,35 điểm. Như vậy giá không phản ứng với điều kiện thắng thua. Doanh nghiệp có thể đang bỏ lại biên lợi nhuận ở cơ hội ít cạnh tranh và mất đơn ở nhóm cạnh tranh cao. Đồ án dùng dữ liệu để đo hai khả năng đó.")
qa("Cường độ cạnh tranh và số đối thủ được đo bằng gì?",
   "Số đối thủ thực tế lấy từ trường Effective_Competitors_N trên CRM: 2 ở tầng thấp, 3 ở tầng trung bình, 4 hoặc 5 ở tầng cao, trung bình 3,086. Trường này trùng với biến cường độ cạnh tranh nên mang ít thông tin độc lập. Em dùng nó như một phép kiểm tra nhất quán, không xem là bằng chứng độc lập.")
qa("Pricing chậm nhất, vậy chỉ cần thêm người ở Pricing là xong?",
   "Pricing là nút thắt về thời gian tuyệt đối (trung bình 2,39 ngày). Tuy vậy, BT1 cho thấy 47,4% phương sai tổng là hiệp phương sai giữa các khâu, tức có một yếu tố độ phức tạp chung. Thêm người giảm thời gian chờ, nhưng không giảm số lần làm rõ bản vẽ, biến mạnh nhất ở cả bốn khâu. Vì vậy kiến nghị đầu tiên là giảm làm rõ bản vẽ ngay lúc tiếp nhận.")

doc.add_heading("Slide 4 · Câu hỏi nghiên cứu và giả thuyết", level=2)
qa("Vì sao phải nối ba bài toán, không giải riêng từng bài?",
   "Vì đầu ra của bài trước là đầu vào của bài sau. Thời gian dự báo của BT1 là một biến của BT2. Xác suất thắng đã hiệu chuẩn của BT2 là thành phần P(thắng) trong hàm mục tiêu của BT3. Nếu giải riêng, BT3 sẽ không biết được thời gian phản hồi và hàng đợi ảnh hưởng thế nào tới khả năng thắng.")
qa("Hai giả thuyết đều bị bác bỏ. Vậy đồ án còn đóng góp gì?",
   "Giả thuyết được phát biểu trước để kết luận là kiểm định thật, không phải so sánh mô tả. Bác bỏ H1 xác định được ranh giới áp dụng của mô hình cân bằng thuần giá trên danh mục B2B dị chất. Bác bỏ H2 ở dạng tín hiệu giá dẫn đến phát hiện chính: giá bóng có giá trị khi dùng để xếp thứ tự hồ sơ, không phải khi cộng vào giá. Chính sách CBPO vẫn cho +13,91% lợi nhuận kỳ vọng.")
qa("Giá bóng năng lực là gì, nói ngắn gọn cho người làm vận hành?",
   "Là chi phí cơ hội khi nhận thêm một hồ sơ lúc hàng đợi đang dày. Nhận thêm hồ sơ làm các hồ sơ khác chờ lâu hơn, dễ trễ cam kết và giảm xác suất thắng. Giá bóng đo phần thiệt hại đó bằng tiền. Ý tưởng kế thừa từ nhánh Revenue Management (Gallego và van Ryzin, 1994; Talluri và van Ryzin, 2004).")

doc.add_heading("Slide 5 · Phương pháp và dữ liệu", level=2)
qa("Vì sao tách tập theo hồ sơ mà không tách ngẫu nhiên theo dòng hàng?",
   "Các dòng hàng trong cùng một hồ sơ chia sẻ khách hàng, thời điểm và kết quả. Tách theo dòng sẽ để mô hình học thuộc đặc điểm của chính hồ sơ cần dự báo, làm AUC bị thổi phồng. Em tách 80/20 theo hồ sơ: 6.153 dòng huấn luyện, 1.366 dòng kiểm tra. Đặc trưng lịch sử cũng chỉ dùng thông tin phát sinh trước thời điểm tạo hồ sơ.")
qa("Loại giá trị khuyết có làm lệch mẫu không?",
   "Sau làm sạch còn 7.519 dòng thuộc 1.475 hồ sơ, tỷ lệ khuyết dưới 5%. Tỷ lệ thắng sau làm sạch là 63,80%, gần như không đổi so với 63,41% trước đó, nên việc loại không tạo chọn lọc đáng kể.")
qa("CRISP-DM có đủ cho đồ án không? Vì sao cần trục thứ hai?",
   "CRISP-DM bao trọn hai bài toán dự báo, nhưng không có pha cho tối ưu, kiểm định giả thuyết và thiết kế thực nghiệm. Trục thứ hai dùng công cụ vận trù học và kinh tế lượng cho BT3, nhận đầu vào là đầu ra của trục một. Cách này giữ liên tục với khung quen thuộc mà không ép các việc mới vào một khung không dành cho chúng.")

doc.add_heading("Slide 6 · BT1 thời gian xử lý", level=2)
qa("Vì sao bỏ biến đổi log, trong khi log thường được dùng cho dữ liệu thời gian lệch phải?",
   "Trên thang đo gốc, Breusch-Pagan cho p = 0,609 và White cho p = 0,553, tức phương sai sai số đều. Sau khi lấy log, Breusch-Pagan cho p < 0,0001: log lại tạo ra phương sai thay đổi. Vấn đề thật của thang gốc là phần dư lệch (hệ số bất đối xứng 3,91), không phải phương sai. Em giữ thang gốc và dùng sai số chuẩn vững HC3 để bảo vệ suy luận trước vi phạm tính chuẩn. MAE nội mẫu 0,8399 ngày, kiểm chứng chéo 5 lớp 0,8437 ngày.")
qa("HC3 khác OLS thường ở đâu?",
   "HC3 không đổi hệ số ước lượng, chỉ tính lại sai số chuẩn sao cho vẫn đúng khi phương sai không đều hoặc có quan sát đòn bẩy cao. Vì vậy MAE của hai đặc tả giống hệt nhau (0,8399), chỉ khoảng tin cậy và p của hệ số thay đổi.")
qa("Sales có CV cao nhất nhưng Pricing chậm nhất. Hai kết quả có mâu thuẫn không?",
   "Không. CV là thước đo tương đối, bằng độ lệch chuẩn chia trung bình. Sales nhanh nhưng thất thường (CV 0,760, R² chỉ 0,250), còn Pricing chậm nhất về tuyệt đối. Hai thước đo chỉ ra hai vấn đề khác nhau: Sales khó dự báo, Pricing tốn thời gian.")
qa("47,4% hiệp phương sai nghĩa là gì trong thực tế?",
   "Phương sai của tổng thời gian bằng tổng phương sai từng khâu cộng hai lần các hiệp phương sai. Gần một nửa thuộc về phần hiệp phương sai, nghĩa là các khâu thường cùng chậm trên cùng một hồ sơ. Điều này phù hợp với một yếu tố độ phức tạp chung, ví dụ hồ sơ nhiều lần làm rõ bản vẽ.")

doc.add_heading("Slide 7 · BT2 xác suất thắng", level=2)
qa("Vì sao chọn logistic mà không dùng mô hình học máy mạnh hơn?",
   "XGBoost đối chứng đạt AUC 0,784, chỉ hơn 0,003, nhưng mất khả năng diễn giải hệ số. Bài toán giá cần xác suất đúng về độ lớn và hệ số có dấu hợp lý để giải thích với người định giá. Logistic đáp ứng cả hai, với mọi hệ số có ý nghĩa đúng dấu kỳ vọng.")
qa("AUC 0,781 có đủ tốt không?",
   "Theo Hosmer và cộng sự (2013), AUC từ 0,70 là mức phân biệt chấp nhận được. Mô hình đạt 0,781, khoảng tin cậy 95% [0,758; 0,805] từ 1.000 lần bootstrap, cận dưới vẫn trên 0,70. Với tối ưu giá, em quan tâm thêm hiệu chuẩn: Brier 0,181 và đường hiệu chuẩn bám đường chéo.")
qa("Hiệu chuẩn khác AUC thế nào, vì sao cần cả hai?",
   "AUC đo khả năng xếp hạng: dòng thắng có xác suất cao hơn dòng thua hay không. Hiệu chuẩn đo độ lớn: trong nhóm dự báo 70%, có đúng khoảng 70% thắng không. BT3 nhân xác suất với biên lợi nhuận, nên xác suất sai về độ lớn sẽ làm giá tối ưu sai, dù xếp hạng vẫn đúng. Mô hình hơi lạc quan, dự báo cao hơn thực tế 3,2% về số dòng thắng và 1,9% về lợi nhuận tại giá lịch sử.")
qa("Biến giá là gì? Có rò rỉ thông tin không?",
   "Biến giá là chỉ số cạnh tranh giá r = T/p, tỷ số giữa giá mục tiêu của khách và giá chào. Đồ án giả định giá mục tiêu có sẵn lúc chào giá, do khách nêu trong yêu cầu báo giá hoặc Sales ghi nhận trước khi Pricing định giá. Nếu giá mục tiêu chỉ ghi nhận sau khi có kết quả thì biến này chứa thông tin tương lai, và BT2, BT3 phải ước lượng lại. Đây là điều kiện em đưa vào giai đoạn chuẩn bị của kế hoạch triển khai.")
qa("Hệ số hàng đợi −0,222 có nghĩa hàng đợi làm khách bỏ đi không?",
   "Chưa thể nói vậy. Hệ số là liên hệ có điều kiện trên dữ liệu quan sát. Hồ sơ phức tạp có thể vừa chờ lâu vừa khó thắng vì lý do chưa đo được. Thêm nữa, biến kết quả chốt theo trạng thái sau đối soát, làm thay đổi 172 trên 7.519 dòng (2,3%), tập trung ở hồ sơ có hàng đợi sâu. Trên trạng thái trước đối soát, hệ số hàng đợi (−0,0605; p = 0,060) và thời gian dự báo (+0,0556; p = 0,089) không còn ý nghĩa ở mức 5%. Vì vậy mô phỏng quét hệ số nhân k từ 0 đến 3, kể cả k = 0 khi khách hoàn toàn không phạt thời gian.")
qa("Vì sao bỏ hết biến giá mà AUC vẫn 0,719?",
   "Vì yếu tố phi giá tự nó đã phân biệt được thắng thua: chất lượng nhà cung cấp, tồn kho cam kết giao, chứng nhận PPAP và quan hệ khách hàng. Điều này cũng là một bằng chứng cạnh tranh ở đây không thuần giá, nên mô hình cân bằng thuần giá khó áp dụng nguyên dạng.")

doc.add_heading("Slide 8 · BT3 giá chào", level=2)
qa("+13,91% là lợi nhuận thật hay lợi nhuận trên giấy?",
   "Là lợi nhuận kỳ vọng theo mô hình trên tập kiểm tra, chưa phải hiệu ứng nhân quả đã đo. So với kỳ vọng của chính mô hình tại giá lịch sử thì mức tăng là +11,74%, phần này loại bỏ độ lạc quan của mô hình. Con số chỉ trở thành bằng chứng sau thử nghiệm A/B có nhánh giả dược.")
qa("Khoảng tin cậy [9,05%; 18,99%] tính thế nào?",
   "Bootstrap 2.000 lần theo hồ sơ, tức lấy mẫu lại cả hồ sơ chứ không lấy từng dòng, để tôn trọng tương quan giữa các dòng trong cùng một hồ sơ.")
qa("Nếu tính theo số lượng đặt hàng thay vì từng dòng thì sao?",
   "Uplift được tính theo đơn vị dòng hàng. Khi nhân với số lượng đặt hàng, ước lượng điểm giảm còn +8,50% và khoảng tin cậy chứa số không. Em đã báo cáo điều này ở Mục 5.2.4 và 6.5.2. Đây là một lý do nữa để cần thử nghiệm thực tế.")
qa("Vì sao giới hạn giá trong dải P5 đến P95?",
   "Để khuyến nghị nằm trong vùng hành vi đã quan sát, nơi mô hình xác suất thắng có dữ liệu hỗ trợ. Ngoài dải này mô hình phải ngoại suy. Tỷ lệ khuyến nghị bị kẹp biên được báo cáo công khai: CBPO 36,4%, nghĩa là đa số khuyến nghị là nghiệm nội suy.")
qa("Cost-plus chỉ chênh +0,27%. Ý nghĩa quản trị là gì?",
   "Nghĩa là toàn bộ mức tinh chỉnh giá hiện nay tạo ra chưa tới 1% giá trị so với việc nhân giá vốn với một hệ số cố định. Thước đo thành công của hệ thống mới vì vậy phải là mức vượt trên một quy tắc đơn giản và trên nhánh giả dược, không chỉ vượt hiện trạng.")

doc.add_heading("Slide 9 · Kiểm định H1, H2", level=2)
qa("Vì sao độ dốc kỳ vọng của H1 là −1?",
   "Với nghiệm dạng đóng của đấu thầu giá thấp nhất, chi phí phân phối đều (Krishna, 2009), biên giá bằng (c̄ − c)/N. Lấy log hai vế thì ln(p/c − 1) giảm theo ln N với hệ số −1. Giá lịch sử có độ dốc −0,0033, giá tối ưu từ mô hình −0,37, cả hai đều xa −1.")
qa("Nash A, B, C khác nhau ở đâu? Vì sao A, B thất bại?",
   "Ba đặc tả khác nhau ở cách định nghĩa cận trên chi phí c̄. A dùng một miền tuyệt đối chung theo nhóm vật liệu, B dùng một tỷ lệ cố định. Trên danh mục dị chất, cả hai đẩy giá ra ngoài dải thực tế: 85,4% khuyến nghị của A và 100% của B bị kẹp biên, nên uplift lúc đó là sản phẩm của cơ chế kẹp. C dùng cận dự trữ cấp dòng hàng từ Sourcing và số đối thủ thực tế từ CRM, tỷ lệ kẹp về 32,4%, uplift +10,45%. Xem slide D1.")
qa("Đặc tả C có độ dốc đúng −1, sao vẫn bác bỏ H1?",
   "Vì độ dốc −1 của C là đồng nhất thức theo định nghĩa: công thức đã chia cho N. Em không dùng nó làm bằng chứng. Phép thử thật là C có vượt CBPO hay không, và C thấp hơn CBPO 3,46 điểm, khoảng tin cậy [−4,30; −2,72] không chứa 0.")
qa("Nhánh giả dược trong kiểm định H2 là gì, vì sao cần?",
   "Là chính sách nâng giá đồng loạt bằng một hằng số có cùng tác động trung bình với giá bóng. Nếu chỉ so với hiện trạng, mọi chính sách nâng giá đều có thể trông tốt. Giả dược tách hiệu ứng của cơ chế (giá bóng thay đổi theo hàng đợi) khỏi hiệu ứng nâng giá đơn thuần. Giá bóng thua giả dược 0,18 điểm, khoảng tin cậy [−0,27; −0,11].")

doc.add_heading("Slide 10 · Mô phỏng liên kỳ", level=2)
qa("Mô phỏng được xây thế nào, có đáng tin không?",
   "Mô phỏng rời rạc theo sự kiện, phát lại đúng 1.500 hồ sơ thực theo thời điểm đến. Khâu Pricing được mô hình hóa như hệ m máy phục vụ song song. Tham số được hiệu chỉnh theo hai mục tiêu: C1 lấy thời gian chờ tại Pricing (0,412 ngày, 11 kỹ sư tương đương), C2 lấy tải toàn chuỗi (1,165 ngày, 9 kỹ sư tương đương). Cả hai khớp mục tiêu với sai lệch dưới 2% và tái lập đúng tỷ lệ vi phạm hiện trạng 37,67%. Mỗi lần lặp rút lại hệ số BT2 từ phân phối ước lượng, nên kết quả phản ánh cả bất định tham số.")
qa("Vì sao C1 và C2 chênh nhau hơn ba lần?",
   "Vì hai cách hiệu chỉnh khác nhau ở dư địa điều phối. C2 giả định hàng đợi chịu tải của cả chuỗi nên có nhiều thời gian chờ để sắp xếp lại hơn. Em đọc C1 và C2 như cận dưới và cận trên của một khoảng định hướng, không phải dự báo điểm.")
qa("Quy tắc phân luồng G2 cụ thể làm gì?",
   "Khi hồ sơ xong phân rã WBS, trước khi vào hàng đợi Pricing, hệ thống tính một chỉ số ưu tiên dạng ATC (Vepsalainen và Morton, 1987) từ ba thông tin đã có: giá bóng có trọng số độ nhạy cam kết, thời gian còn lại tới hạn chót so với thời gian Pricing dự báo, và tốc độ xói mòn lợi nhuận do chờ. Hồ sơ còn kịp cam kết vào làn nhanh theo thứ tự chỉ số. Hồ sơ chắc chắn trễ được xử lý sau, kèm thông báo chủ động cho khách.")
qa("Phân luồng không giảm khối lượng việc, vậy lợi nhuận tăng từ đâu?",
   "Từ việc phân bổ lại thời gian chờ. Một phần tư hồ sơ giá trị kỳ vọng cao nhất được rút ngắn 0,25 ngày (C1) đến 0,86 ngày (C2). Một phần tư giá trị thấp nhất chờ lâu hơn 0,18 đến 0,66 ngày. Vì hệ số thời gian và hàng đợi âm, dời thời gian chờ sang hồ sơ giá trị thấp bảo vệ xác suất thắng ở nơi mỗi điểm xác suất đáng giá nhất.")
qa("Quy tắc G2 có phải được chọn sau khi thấy kết quả không?",
   "Em khai báo rõ: G1 được thiết kế trước, là ánh xạ trực tiếp của bid-price control. G2 được bổ sung sau khi chạy thử cho thấy G1 mất hiệu quả khi chi phí trễ cao. Cả hai đều được báo cáo. Trên mặt phẳng chuyển pha, G1 đổi dấu ở 15/30 ô, còn G2 dương ở 30/30 ô (slide D3). Đây là bậc tự do của người nghiên cứu, nên thử nghiệm A/B vẫn là bước bắt buộc.")

doc.add_heading("Slide 11-13 · Mục tiêu, kiến nghị, kế hoạch", level=2)
qa("Ngưỡng của các mục tiêu có được đặt trước không?",
   "Hai giả thuyết H1, H2 và khung diễn giải của BT1 được đặt từ đầu. Các ngưỡng cụ thể, như AUC 0,70 theo Hosmer và cộng sự, được viết tường minh ở bản cuối để mục tiêu đo được. Kết quả không đạt của MT3 và MT4 vẫn được báo cáo đầy đủ.")
qa("Vì sao không dùng giá bóng để từ chối hồ sơ như bid-price control?",
   "Ở mức hiệu chỉnh hiện tại, giá bóng chỉ bằng 11,8% lợi nhuận hồ sơ trung vị. Chỉ 3,1% hồ sơ có lợi nhuận dưới giá bóng, và bỏ chúng chỉ giải phóng 0,81% khối lượng. Chế độ từ chối chỉ đáng cân nhắc khi chi phí thực của một lần trễ vượt khoảng 149 USD, tức khoảng 4,2 lần biên mỗi dòng. Con số này cần doanh nghiệp xác nhận bằng số liệu kế toán (slide D5).")
qa("Vì sao A/B cần tới 15 tháng? Có cách nào nhanh hơn?",
   "Ngẫu nhiên hóa theo hồ sơ với tương quan nội cụm 0,200 cho hiệu ứng thiết kế 1,818. Ba nhánh cần 382 hồ sơ mỗi nhánh, 7,5 tháng cho chỉ tiêu lợi nhuận. Chỉ tiêu bảo vệ tỷ lệ thắng không giảm quá 5 điểm cần 12,3 tháng. Cộng giai đoạn chuẩn bị và thí điểm thì khoảng 15 tháng. Bỏ nhánh giả dược rút còn 4,1 tháng, nhưng khi đó không tách được tác động cơ chế khỏi tác động nâng giá.")
qa("Nếu uplift thật chỉ khoảng 5% thì sao?",
   "Thì thiết kế ba nhánh cần 2.998 hồ sơ mỗi nhánh, khoảng 59 tháng, không khả thi. Đây là rủi ro của thiết kế, em nêu rõ ở Bảng 5.13. Khi đó nên chạy phân tích chính ở tháng 7,5 theo quy tắc dừng đã đăng ký trước, và xem kết quả như một ước lượng có khoảng tin cậy rộng.")
qa("Người định giá có bị máy thay thế không?",
   "Không. Mô hình chỉ hỗ trợ quyết định. Người phụ trách định giá có quyền ghi đè và mọi lần ghi đè đều được ghi lại. Quy tắc phân tích và quy tắc dừng được đăng ký trước khi thử nghiệm, và mô hình được huấn luyện lại định kỳ.")

# ---------------- Phần B ----------------
doc.add_heading("Phần B. Kiến thức nền có thể bị hỏi", level=1)
qa("Bốn giả định Gauss-Markov là gì? Vi phạm thì sao?",
   "Tuyến tính theo tham số, kỳ vọng sai số bằng 0 có điều kiện trên biến độc lập, phương sai sai số không đổi, sai số không tương quan (cùng điều kiện ma trận biến độc lập đủ hạng). Khi thỏa, OLS là ước lượng tuyến tính không chệch tốt nhất. Phương sai thay đổi không làm chệch hệ số nhưng làm sai số chuẩn sai, nên dùng sai số vững như HC3. Phần dư không chuẩn ảnh hưởng chủ yếu tới suy luận trên mẫu nhỏ.")
qa("Kiểm định Breusch-Pagan kiểm tra gì?",
   "Kiểm tra phương sai sai số có phụ thuộc vào biến độc lập không, bằng cách hồi quy bình phương phần dư theo các biến độc lập. Giả thuyết không là phương sai đều. p = 0,609 nghĩa là không có bằng chứng phương sai thay đổi ở thang gốc.")
qa("So sánh mức biến động giữa các khâu bằng gì?",
   "Em dùng ba kiểm định đồng nhất phương sai (Levene dạng Brown-Forsythe, Bartlett, Kruskal-Wallis) để kết luận không phụ thuộc giả định chuẩn, và so sánh hệ số biến thiên từng cặp khâu bằng 2.000 lần bootstrap. CV được dùng vì các khâu có trung bình khác nhau.")
qa("R² hiệu chỉnh, AIC, BIC và kiểm chứng chéo khác nhau thế nào?",
   "R² luôn tăng khi thêm biến, kể cả biến nhiễu. R² hiệu chỉnh, AIC và BIC phạt số biến; BIC phạt nặng hơn. Kiểm chứng chéo đo trực tiếp sai số ngoài mẫu nên không bị thổi phồng khi thêm biến. Phụ lục A của đồ án minh họa bằng cách thêm 10 đến 40 biến nhiễu.")
qa("Brier score là gì?",
   "Trung bình bình phương chênh lệch giữa xác suất dự báo và kết quả 0/1. Càng nhỏ càng tốt. Brier đo đồng thời độ phân biệt và hiệu chuẩn, nên bổ sung cho AUC.")
qa("Best-response (Friedman, 1956) khác cân bằng Nash thế nào?",
   "Best-response coi hành vi đối thủ là cho trước, ước lượng từ dữ liệu, rồi chọn giá tối đa lợi nhuận kỳ vọng. Đây là cách CBPO làm. Cân bằng Bayesian Nash giả định mọi nhà thầu cùng tối ưu và hiểu cấu trúc trò chơi, rồi giải giá cân bằng. Cân bằng đòi hỏi giả định mạnh hơn: nhà thầu đối xứng, cạnh tranh thuần giá, biết phân phối chi phí. Dữ liệu đồ án bác bỏ giả định đối xứng (tỷ lệ thắng 74,9% ở tầng N = 2, vượt mức 1/N = 50%).")
qa("Shadow price trong quy hoạch tuyến tính liên quan gì đến giá bóng ở đây?",
   "Trong quy hoạch tuyến tính, giá bóng của một ràng buộc là mức tăng hàm mục tiêu khi nới ràng buộc thêm một đơn vị. Ở đây ràng buộc là năng lực xử lý của khâu Pricing, nên giá bóng là giá trị cận biên của một đơn vị năng lực, tương ứng ∂V/∂C trong Gallego và van Ryzin (1994).")
qa("Quy tắc ATC và quy tắc cμ là gì?",
   "Quy tắc cμ (Cox và Smith, 1961) chứng minh với chi phí chờ tuyến tính, phục vụ trước công việc có tỷ số chi phí chờ trên thời gian xử lý lớn nhất là tối ưu. ATC (Apparent Tardiness Cost, Vepsalainen và Morton, 1987) mở rộng cho trường hợp có hạn chót: ưu tiên giảm dần theo hàm mũ khi hạn chót còn xa. G2 dùng dạng ATC với trọng số là giá bóng.")
qa("Vì sao trong mô phỏng các cơ chế dùng chung chuỗi số ngẫu nhiên?",
   "Đó là kỹ thuật common random numbers. Mọi cơ chế gặp cùng một chuỗi biến động, nên chênh lệch giữa hai cơ chế phản ánh khác biệt của cơ chế chứ không phải may rủi. Phương sai của phép so sánh cặp giảm mạnh.")
qa("ICC và hiệu ứng thiết kế là gì?",
   "ICC (tương quan nội cụm) đo mức các dòng hàng trong cùng hồ sơ giống nhau. Hiệu ứng thiết kế bằng 1 + (m̄ − 1) · ICC, với m̄ = 5,10 dòng mỗi hồ sơ và ICC 0,1995 cho 1,818. Nghĩa là cần số dòng gấp khoảng 1,8 lần so với khi các dòng độc lập.")
qa("Vì sao dùng Bonferroni α/2?",
   "Thiết kế ba nhánh có hai phép so sánh với đối chứng. Chia α cho 2 giữ xác suất sai lầm loại I tổng không vượt 0,05. Cách này bảo thủ nhưng đơn giản và dễ đăng ký trước.")
qa("Chỉ tiêu bảo vệ (non-inferiority) là gì?",
   "Ngoài chỉ tiêu chính là lợi nhuận, thử nghiệm phải chứng minh tỷ lệ thắng của nhánh mới không thấp hơn đối chứng quá một biên cho trước, ở đây 5 điểm phần trăm. Mục đích là tránh tăng lợi nhuận ngắn hạn bằng cách mất khách.")
qa("Liên hệ có điều kiện khác quan hệ nhân quả thế nào?",
   "Hệ số hồi quy trên dữ liệu quan sát cho biết hai biến đi cùng nhau khi giữ các biến khác cố định. Muốn nói nhân quả, cần loại trừ yếu tố gây nhiễu chưa đo, thường bằng ngẫu nhiên hóa. Vì vậy em đề xuất thử nghiệm ngẫu nhiên hóa thứ tự xử lý để đo trực tiếp độ nhạy thời gian của khách.")

# ---------------- Phần C ----------------
doc.add_heading("Phần C. Câu hỏi về tính trung thực và giới hạn", level=1)
qa("Em có dùng AI trong đồ án không?",
   "Có, và em đã khai báo trong Lời cam đoan. Em dùng công cụ trí tuệ nhân tạo để hỗ trợ viết mã nguồn, rà soát phân tích và đánh giá văn bản. Mọi phương pháp, kết quả và kết luận em đã tự kiểm tra, chạy lại, viết lại và chịu trách nhiệm.")
qa("Dữ liệu có tiêm nhiễu, vậy các con số còn ý nghĩa không?",
   "Các con số giữ được ý nghĩa về chiều hướng và độ lớn tương đối. Em ưu tiên kết luận định tính bền vững: giá không phản ứng với cạnh tranh, phi giá chi phối, giá không điều tiết được hàng đợi, phân luồng tạo giá trị trong mô phỏng. Phần có thể khái quát chủ yếu nằm ở bộ tiêu chí chẩn đoán và quy trình kiểm chứng.")
qa("Kết quả có áp dụng được cho doanh nghiệp khác không?",
   "Không nên áp nguyên con số. Kết quả phụ thuộc ba đặc điểm: lợi thế phi giá lớn, biên mỗi dòng nhỏ so với chi phí xử lý, danh mục dị chất. Doanh nghiệp khác nên chạy lại bảng kiểm ba bước ở Mục 7.2.1 trên dữ liệu của mình trước khi dùng.")
qa("Kết luận nào trong đồ án em tin chắc nhất, và kết luận nào yếu nhất?",
   "Chắc nhất là giá chào không điều tiết được năng lực: kết quả âm nhất quán cả trên dữ liệu tĩnh (−0,18) lẫn trong mô phỏng (−0,41). Yếu nhất là độ lớn lợi ích của phân luồng, vì nó phụ thuộc hệ số hàng đợi và thời gian chưa nhận dạng nhân quả, và khoảng C1-C2 còn rộng.")

# ---------------- Phụ lục ----------------
doc.add_page_break()
doc.add_heading("Phụ lục. Kịch bản thuyết trình theo slide", level=1)
para("Khoảng 13 đến 14 phút. Thời lượng trong ngoặc vuông là ước tính cho từng slide. Nội dung này cũng nằm trong phần ghi chú (Notes) của tệp PowerPoint.", italic=True, color=GREY, size=11)
titles = {1: "Trang bìa", 2: "Bối cảnh", 3: "Vấn đề", 4: "Câu hỏi nghiên cứu", 5: "Phương pháp và dữ liệu", 6: "BT1 thời gian xử lý",
          7: "BT2 xác suất thắng", 8: "BT3 giá chào", 9: "Kiểm định H1, H2", 10: "Mô phỏng liên kỳ", 11: "Đối chiếu mục tiêu",
          12: "Kiến nghị", 13: "Kế hoạch thực hiện", 14: "Giới hạn", 15: "Kết luận", 16: "Cảm ơn"}
for i in range(1, 17):
    p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(6); p.paragraph_format.keep_with_next = True
    r = p.add_run(f"Slide {i} · {titles[i]}"); r.bold = True; r.font.color.rgb = NAVY
    doc.add_paragraph(notes[str(i)])

doc.save(OUT)
print("saved", OUT, "questions:", QN[0])
