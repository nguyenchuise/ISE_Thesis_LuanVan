# Tài liệu cấp tốc: kế hoạch 30 phút, hiểu bài bằng ví dụ đời thường, kịch bản trọn vẹn
import sys
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = sys.argv[1]
NAVY = RGBColor(0x16, 0x32, 0x4F); AMBER = RGBColor(0xB0, 0x76, 0x05); GREY = RGBColor(0x5B, 0x6B, 0x7D)
doc = Document()
sec = doc.sections[0]
sec.page_height, sec.page_width = Cm(29.7), Cm(21.0)
sec.left_margin = sec.right_margin = Cm(2.0); sec.top_margin = sec.bottom_margin = Cm(1.8)
st = doc.styles["Normal"]; st.font.name = "Times New Roman"; st.font.size = Pt(13)
st.element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
st.paragraph_format.space_after = Pt(4); st.paragraph_format.line_spacing = 1.2
for h, sz in (("Heading 1", 16), ("Heading 2", 14)):
    s = doc.styles[h]; s.font.size = Pt(sz); s.font.bold = True; s.font.color.rgb = NAVY
    rf = s.element.rPr.rFonts
    for a in ("w:asciiTheme", "w:hAnsiTheme", "w:eastAsiaTheme", "w:cstheme"):
        if rf.get(qn(a)) is not None: del rf.attrib[qn(a)]
    for a in ("w:ascii", "w:hAnsi", "w:eastAsia"): rf.set(qn(a), "Times New Roman")
    s.paragraph_format.space_before = Pt(14 if h == "Heading 1" else 10); s.paragraph_format.space_after = Pt(4)

def para(text, bold=False, italic=False, color=None, size=None, align=None, after=None):
    p = doc.add_paragraph(); r = p.add_run(text); r.bold = bold; r.italic = italic
    if color: r.font.color.rgb = color
    if size: r.font.size = Pt(size)
    if align is not None: p.alignment = align
    if after is not None: p.paragraph_format.space_after = Pt(after)
    return p

def rich(parts, style=None, indent=None):
    p = doc.add_paragraph(style=style)
    if indent: p.paragraph_format.left_indent = Cm(indent)
    for t, b in parts:
        r = p.add_run(t); r.bold = b
    return p

def box(lines, fill="F2F4F7"):
    t = doc.add_table(rows=1, cols=1); c = t.rows[0].cells[0]
    tcPr = c._tc.get_or_add_tcPr(); sh = OxmlElement("w:shd")
    sh.set(qn("w:val"), "clear"); sh.set(qn("w:color"), "auto"); sh.set(qn("w:fill"), fill); tcPr.append(sh)
    c.text = ""
    for i, (t_, b) in enumerate(lines):
        p = c.paragraphs[0] if i == 0 else c.add_paragraph()
        p.paragraph_format.space_after = Pt(3)
        r = p.add_run(t_); r.bold = b
    doc.add_paragraph().paragraph_format.space_after = Pt(0)

# ================= Bìa =================
para("BẢN CẤP TỐC: HIỂU BÀI VÀ THUYẾT TRÌNH", bold=True, color=NAVY, size=18, align=WD_ALIGN_PARAGRAPH.CENTER, after=2)
para("Đọc theo thứ tự từ trên xuống. Không cần hiểu mọi công thức, chỉ cần nắm được câu chuyện.", italic=True, color=GREY, size=12, align=WD_ALIGN_PARAGRAPH.CENTER, after=10)

# ================= Phần 1 =================
doc.add_heading("Phần 1. Kế hoạch 30 phút", level=1)
for t, d in [
    ("Phút 0-5. ", "Đọc Phần 2 (câu chuyện bằng ví dụ đời thường). Mục tiêu: kể lại được bằng lời của mình, không cần số."),
    ("Phút 5-10. ", "Mở sơ đồ quy trình (QuyTrinh_DoAn.html). Chỉ tay vào từng ô và tự nói: ô này nhận gì, cho ra gì, để làm gì."),
    ("Phút 10-12. ", "Học thuộc 6 con số trong Phần 3. Chỉ 6 con số, không hơn."),
    ("Phút 12-25. ", "Đọc to kịch bản ở Phần 4 một lượt, vừa đọc vừa bấm slide. Đọc chậm, chỗ nào vấp thì đánh dấu."),
    ("Phút 25-30. ", "Đọc Phần 5 (8 câu hỏi hay gặp nhất). Khi bị hỏi câu khó, dùng câu thoát hiểm ở cuối Phần 5."),
]:
    rich([(t, True), (d, False)], style="List Bullet")

# ================= Phần 2 =================
doc.add_heading("Phần 2. Hiểu bài trong 5 phút", level=1)
para("Ý cơ bản của cả đồ án, nói như kể chuyện:", bold=True)
box([
    ("Một công ty bán vật tư công nghiệp. Khách gửi yêu cầu báo giá, công ty phải làm hồ sơ qua 4 bước rồi gửi giá cho khách trong 7 ngày.", False),
    ("Công ty gặp hai chuyện: (1) gần 4/10 hồ sơ bị trễ quá 7 ngày; (2) giá chào gần như luôn bằng giá vốn nhân một hệ số cố định, dù có nhiều đối thủ hay ít đối thủ, nên thua thầu nhiều hơn khi cạnh tranh gắt.", False),
    ("Em dùng dữ liệu cũ để trả lời ba câu, nối tiếp nhau:", True),
    ("BT1: hồ sơ chậm ở đâu, vì sao?  →  BT2: điều gì làm mình thắng hay thua?  →  BT3: nên chào giá bao nhiêu?", True),
    ("Kết luận: giá dùng để kiếm thêm lợi nhuận; còn muốn bớt trễ thì phải sắp xếp thứ tự làm hồ sơ cho khéo, không thể dùng giá để giải quyết chuyện trễ.", False),
])

doc.add_heading("Từng bước, giải thích bằng ví dụ đời thường", level=2)
steps = [
    ("BT1 - Thời gian xử lý (hồi quy tuyến tính)",
     "Giống như ước lượng một chuyến đi mất bao lâu dựa vào quãng đường, kẹt xe, thời tiết. Ở đây em ước lượng một hồ sơ mất bao nhiêu ngày dựa vào đặc điểm của nó.",
     "Hồ sơ phức tạp thì khâu nào cũng chậm theo. Nguyên nhân lớn nhất là phải hỏi lại khách về bản vẽ kỹ thuật (\"làm rõ bản vẽ\"). Mô hình đoán lệch trung bình 0,84 ngày.",
     "Biết phải giảm việc hỏi lại bản vẽ ngay từ đầu. Thời gian dự báo được đưa sang BT2."),
    ("BT2 - Xác suất thắng (hồi quy logistic)",
     "Giống dự báo thời tiết nói \"70% khả năng mưa\". Mô hình nói \"dòng hàng này có 65% khả năng thắng\".",
     "Giá so với mức khách mong đợi là yếu tố mạnh nhất. Nhưng chất lượng nhà cung cấp, tồn kho, quan hệ khách hàng cũng rất mạnh. Hồ sơ chờ lâu thì khả năng thắng giảm. Độ chính xác xếp hạng AUC = 0,781 (khá tốt).",
     "Có một con số xác suất đủ tin cậy để đưa vào bài toán chọn giá."),
    ("BT3 - Chọn giá (tối ưu)",
     "Bán đắt thì mỗi đơn lời nhiều nhưng dễ mất đơn; bán rẻ thì dễ thắng nhưng lời ít. Em chọn giá sao cho (tiền lời mỗi đơn) × (khả năng thắng) là lớn nhất.",
     "Cách này cho lợi nhuận kỳ vọng cao hơn giá công ty đang dùng 13,91% (tính trên mô hình).",
     "Dư địa tăng lợi nhuận nằm ở chỗ định giá theo khả năng thắng."),
    ("Kiểm định hai giả thuyết H1, H2",
     "Giống thử thuốc: muốn biết thuốc có tác dụng thật không, phải so với nhóm uống viên đường (giả dược). Ở đây \"giả dược\" là tăng giá đồng loạt một mức như nhau.",
     "H1: dùng công thức lý thuyết trò chơi để định giá có tốt hơn không? Không. H2: cộng thêm \"giá bóng\" (cái giá của việc hàng đợi đang dài) vào giá có giúp bớt trễ không? Không, còn thua giả dược.",
     "Lý do: khi đến lúc ra giá thì hồ sơ đã nằm trong hàng đợi rồi, giá không làm hàng đợi ngắn đi."),
    ("Mô phỏng",
     "Giống phòng khám đông bệnh nhân: thêm một người thì mọi người phải chờ lâu hơn (đó là \"giá bóng\"). Thay vì thu thêm tiền, phòng khám xếp người sắp trễ hẹn và quan trọng lên trước.",
     "Em cho máy tính chạy lại 1.500 hồ sơ thật với cách xếp thứ tự mới. Lợi nhuận cao hơn giả dược 1,91 đến 6,56 điểm phần trăm, tỷ lệ trễ giảm từ 37,67% xuống còn 36,0% đến 32,2%.",
     "Giá bóng có ích khi dùng để xếp thứ tự hồ sơ, không phải khi cộng vào giá."),
    ("Kiến nghị và thử nghiệm A/B",
     "Giống thử nghiệm lâm sàng: chia hồ sơ thật ngẫu nhiên vào 3 nhóm: làm như cũ, giá mới, và tăng giá đồng loạt (giả dược).",
     "Cần khoảng 382 hồ sơ mỗi nhóm, tổng lộ trình khoảng 15 tháng.",
     "Biến con số của mô hình thành bằng chứng thật trước khi áp dụng rộng."),
]
for title, vd, kq, yn in steps:
    para(title, bold=True, color=AMBER, after=2)
    rich([("Ví dụ: ", True), (vd, False)], indent=0.5)
    rich([("Kết quả: ", True), (kq, False)], indent=0.5)
    rich([("Ý nghĩa: ", True), (yn, False)], indent=0.5)

doc.add_heading("Bốn từ khó, hiểu một câu", level=2)
for t, d in [
    ("AUC 0,781: ", "lấy một đơn thắng và một đơn thua bất kỳ, 78% trường hợp mô hình đoán đúng đơn nào dễ thắng hơn. 0,5 là đoán bừa."),
    ("Giá bóng (shadow price): ", "thiệt hại khi nhận thêm một hồ sơ lúc hàng đợi đang dài, vì mọi hồ sơ khác phải chờ thêm."),
    ("Giả dược (placebo): ", "nhánh so sánh chỉ tăng giá đồng loạt, để biết phần \"thông minh\" của chính sách có giá trị thật hay không."),
    ("Điểm phần trăm: ", "hiệu của hai tỷ lệ. 74,94% xuống 52,84% là giảm 22,10 điểm phần trăm."),
]:
    rich([(t, True), (d, False)], style="List Bullet")

# ================= Phần 3 =================
doc.add_heading("Phần 3. Sáu con số phải thuộc", level=1)
box([
    ("1.500 hồ sơ  ·  dữ liệu thật trong 299 ngày", True),
    ("37,67%  ·  hồ sơ bị trễ quá 7 ngày", True),
    ("0,781  ·  AUC của mô hình xác suất thắng", True),
    ("+13,91%  ·  lợi nhuận kỳ vọng khi định giá theo xác suất thắng", True),
    ("+1,91 đến +6,56 điểm %  ·  lợi ích của việc xếp thứ tự hồ sơ trong mô phỏng", True),
    ("15 tháng, 3 nhánh  ·  thử nghiệm A/B đề xuất", True),
], fill="FFF4DE")

# ================= Phần 4 =================
doc.add_heading("Phần 4. Kịch bản thuyết trình trọn vẹn (khoảng 13 phút)", level=1)
para("Lời lẽ đơn giản, đọc to được ngay. Mỗi slide có một câu \"nếu quên hết thì nói câu này\".", italic=True, color=GREY, size=12)
script = [
    ("Slide 1 · Trang bìa", "Em là ai, đề tài nói về gì.",
     "Kính thưa Quý Thầy Cô trong Hội đồng. Em là Chu Thái Nguyên, học viên ngành Kỹ thuật Công nghiệp. Đề tài của em dùng dữ liệu báo giá thật của một công ty phân phối vật tư công nghiệp để trả lời ba câu hỏi rất thực tế: hồ sơ báo giá chậm ở đâu, điều gì làm công ty thắng hay thua thầu, và nên chào giá bao nhiêu. Em xin trình bày trong khoảng mười ba phút."),
    ("Slide 2 · Bối cảnh", "Mỗi hồ sơ qua 4 khâu, phải trả lời trong 7 ngày.",
     "Khi khách gửi yêu cầu báo giá, công ty xử lý qua bốn khâu. Sales nhận yêu cầu, WBS phân tích kỹ thuật, Pricing tính giá, Supply Chain kiểm tra nguồn hàng. Công ty cam kết trả lời khách trong bảy ngày. Em có dữ liệu của 1.500 hồ sơ, gồm 8.249 dòng hàng, của 220 khách hàng trong 299 ngày. Tính ra mỗi ngày làm việc có khoảng 39 lần phải quyết định giá. Mỗi lần giá trị không lớn, nhưng cộng lại thì đáng kể."),
    ("Slide 3 · Vấn đề", "Hồ sơ trễ nhiều, và giá không thay đổi theo đối thủ.",
     "Dữ liệu cho thấy hai vấn đề. Thứ nhất, 37,67 phần trăm hồ sơ bị trễ quá bảy ngày, và khâu Pricing là khâu chậm nhất. Thứ hai, khi có nhiều đối thủ hơn, tỷ lệ thắng giảm 22 điểm phần trăm, nhưng giá chào gần như không đổi. Nghĩa là công ty đang định giá kiểu giá vốn nhân một hệ số cố định. Cả hai vấn đề cùng nằm ở khâu Pricing, nơi vừa chậm nhất vừa là nơi ra giá. Vì vậy em giải hai vấn đề này cùng nhau."),
    ("Slide 4 · Câu hỏi nghiên cứu", "Ba bài toán nối nhau: thời gian, xác suất thắng, giá.",
     "Em chia đề tài thành ba bài toán nối tiếp. BT1 tìm xem hồ sơ chậm ở đâu và dự báo thời gian xử lý. Kết quả đó đưa vào BT2, mô hình dự báo khả năng thắng thầu. Khả năng thắng lại được đưa vào BT3 để chọn giá. Trước khi làm, em đặt ra hai giả thuyết để kiểm tra. H1: định giá theo công thức lý thuyết trò chơi sẽ tốt hơn. H2: cộng thêm giá bóng, tức cái giá của việc hàng đợi đang dài, vào giá chào sẽ vừa tăng lợi nhuận vừa giảm trễ."),
    ("Slide 5 · Phương pháp và dữ liệu", "Phần dự báo theo CRISP-DM, phần chọn giá theo vận trù học.",
     "Phần dự báo em làm theo quy trình CRISP-DM, một quy trình chuẩn cho khai phá dữ liệu. BT1 dùng hồi quy tuyến tính, BT2 dùng hồi quy logistic. Phần chọn giá và kiểm chứng em dùng công cụ tối ưu và thống kê. Dữ liệu lấy từ hệ thống ERP, CRM và Sourcing của công ty, sau khi làm sạch còn 7.519 dòng hàng. Một điểm quan trọng: khi chia dữ liệu để kiểm tra, em chia theo nguyên hồ sơ, để mô hình không được xem trước hồ sơ mà nó phải dự báo."),
    ("Slide 6 · Kết quả BT1", "Hồ sơ phức tạp làm mọi khâu cùng chậm; nguyên nhân lớn nhất là hỏi lại bản vẽ.",
     "Kết quả BT1. Khâu Sales dao động thất thường nhất. Gần một nửa, 47,4 phần trăm, sự dao động của tổng thời gian là do các khâu cùng chậm một lúc. Tức là có một yếu tố chung: hồ sơ càng phức tạp thì khâu nào cũng chậm. Yếu tố mạnh nhất là số lần phải hỏi lại khách về bản vẽ; ở khâu Pricing, mỗi lần như vậy tốn thêm khoảng 0,62 ngày. Mô hình dự báo lệch trung bình 0,84 ngày, và kết quả này được đưa sang BT2."),
    ("Slide 7 · Kết quả BT2", "Giá quan trọng nhất, nhưng các yếu tố khác cũng rất mạnh.",
     "Ở BT2, mô hình dự báo khả năng thắng của từng dòng hàng. Chỉ số AUC đạt 0,781, nghĩa là khi lấy một đơn thắng và một đơn thua bất kỳ, khoảng 78 phần trăm trường hợp mô hình nhận ra đúng đơn nào dễ thắng hơn. Mức trên 0,70 được xem là chấp nhận được. Yếu tố mạnh nhất là giá so với mức khách mong đợi. Nhưng nếu bỏ hẳn yếu tố giá, mô hình vẫn đạt 0,719, vì chất lượng nhà cung cấp, tồn kho và quan hệ khách hàng cũng rất quan trọng. Hồ sơ chờ lâu thì khả năng thắng giảm, tuy em lưu ý đây là mối liên hệ, chưa chứng minh được là nguyên nhân."),
    ("Slide 8 · Kết quả BT3", "Định giá theo khả năng thắng cho lợi nhuận kỳ vọng cao hơn 13,91%.",
     "BT3 chọn giá. Bán đắt thì lời nhiều mỗi đơn nhưng dễ mất đơn, bán rẻ thì ngược lại. Em chọn giá sao cho tiền lời nhân với khả năng thắng là lớn nhất, và giới hạn giá trong khoảng công ty từng chào. Kết quả: lợi nhuận kỳ vọng cao hơn giá hiện tại 13,91 phần trăm, khoảng tin cậy từ 9,05 đến 18,99 phần trăm. Một điều đáng chú ý: cách nhân giá vốn với một hệ số cố định chỉ chênh giá hiện tại 0,27 phần trăm. Nghĩa là muốn tăng lợi nhuận phải định giá theo khả năng thắng, chứ không phải chỉnh hệ số."),
    ("Slide 9 · Kiểm định H1, H2", "Cả hai giả thuyết đều sai, và lý do chỉ ra cách làm đúng.",
     "Em kiểm tra hai giả thuyết đặt ra từ đầu, và cả hai đều bị bác bỏ. H1: định giá theo công thức lý thuyết trò chơi không tốt hơn cách của em, thấp hơn 3,46 điểm. H2: em so cách cộng giá bóng vào giá với một nhóm đối chứng chỉ tăng giá đồng loạt, giống như nhóm uống thuốc giả trong thử nghiệm y khoa. Cộng giá bóng còn thua nhóm đối chứng 0,18 điểm, và tỷ lệ trễ không giảm. Lý do rất đơn giản: lúc ra giá thì hồ sơ đã nằm trong hàng đợi rồi, giá không thể làm hàng đợi ngắn lại. Muốn giá bóng có ích, phải dùng nó sớm hơn, ở bước sắp xếp hồ sơ."),
    ("Slide 10 · Mô phỏng", "Dùng giá bóng để xếp thứ tự hồ sơ thì có lợi.",
     "Để kiểm tra ý đó, em cho máy tính chạy lại đúng 1.500 hồ sơ thật, nhưng thay đổi thứ tự xử lý. Giống phòng khám đông người: thay vì thu thêm tiền, ta cho người sắp trễ hẹn và quan trọng vào trước. Em thử với hai giả định, một thận trọng, một lạc quan, mỗi giả định chạy 200 lần. Kết quả là lợi nhuận cao hơn nhóm đối chứng từ 1,91 đến 6,56 điểm phần trăm, tỷ lệ trễ giảm từ 37,67 xuống còn 36,0 và 32,2 phần trăm. Toàn bộ lợi ích đến từ việc xếp thứ tự, không phải từ giá. Đây là kết quả mô phỏng, cần thử nghiệm thật để xác nhận."),
    ("Slide 11 · Đối chiếu mục tiêu", "3 mục tiêu đạt, 2 mục tiêu đạt có điều kiện.",
     "So với năm mục tiêu ban đầu: mục tiêu dự báo thời gian và dự báo khả năng thắng đều đạt. Mục tiêu về giá đạt, dù giả thuyết H1 sai. Mục tiêu về giá bóng cho kết quả hai mặt: cộng vào giá thì không có lợi, dùng để xếp thứ tự thì có lợi. Mục tiêu thiết kế thử nghiệm đạt ở mức thiết kế."),
    ("Slide 12 · Kiến nghị", "Bốn việc công ty nên làm.",
     "Em đề xuất bốn việc. Một, giảm số lần phải hỏi lại khách về bản vẽ, bằng cách chuẩn hóa yêu cầu kỹ thuật ngay khi nhận hồ sơ. Hai, sắp xếp thứ tự hồ sơ theo giá bóng ngay sau khâu WBS. Ba, không dùng giá để giải quyết chuyện hàng đợi. Bốn, dùng cách định giá theo khả năng thắng. Song song, công ty cần đo xem một lần trễ thực sự tốn bao nhiêu tiền."),
    ("Slide 13 · Kế hoạch", "Thử nghiệm thật 3 nhóm, khoảng 15 tháng.",
     "Để kiểm chứng, em đề xuất bốn giai đoạn. Một tháng chuẩn bị dữ liệu, hai tháng thử cách xếp thứ tự mới. Sau đó chia hồ sơ thật ngẫu nhiên vào ba nhóm: làm như cũ, giá mới, và tăng giá đồng loạt làm đối chứng. Mỗi nhóm cần khoảng 382 hồ sơ. Sau 7,5 tháng có kết luận về lợi nhuận, sau khoảng 12 tháng có kết luận chắc chắn rằng tỷ lệ thắng không bị giảm. Tổng cộng khoảng 15 tháng."),
    ("Slide 14 · Giới hạn", "Một công ty, chưa chứng minh nhân quả, mô phỏng còn đơn giản.",
     "Đề tài có bốn giới hạn. Dữ liệu chỉ của một công ty trong 299 ngày và đã được làm nhiễu để bảo mật. Em không biết giá của đối thủ. Mối liên hệ giữa thời gian chờ và việc thua thầu chưa được chứng minh là nguyên nhân. Và mô phỏng còn đơn giản, nên kết quả là một khoảng tham khảo. Bước tiếp theo là thử nghiệm thật để đo trực tiếp."),
    ("Slide 15 · Kết luận", "Giá để kiếm lời; thứ tự xử lý để bớt trễ.",
     "Tóm lại, đồ án đi đến một kết luận: giá chào là công cụ để tăng lợi nhuận, còn thứ tự xử lý hồ sơ là công cụ để giảm trễ. Hai công cụ phải dùng cùng nhau, không thay thế nhau. Mức tăng 13,91 phần trăm hiện vẫn là con số của mô hình, và thử nghiệm A/B là bước để biến nó thành bằng chứng thật."),
    ("Slide 16 · Cảm ơn", "",
     "Em xin cảm ơn Quý Thầy Cô đã lắng nghe, và em rất mong nhận được câu hỏi và góp ý của Hội đồng."),
]
for title, key, text in script:
    p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(8); p.paragraph_format.keep_with_next = True
    r = p.add_run(title); r.bold = True; r.font.color.rgb = NAVY
    if key:
        p = doc.add_paragraph(); p.paragraph_format.keep_with_next = True
        r = p.add_run("Nếu quên hết, nói câu này: "); r.italic = True; r.font.color.rgb = GREY
        r = p.add_run(key); r.bold = True; r.font.color.rgb = AMBER
    doc.add_paragraph(text)

# ================= Phần 5 =================
doc.add_heading("Phần 5. Tám câu hỏi hay gặp nhất", level=1)
qs = [
    ("Đề tài giải quyết vấn đề gì?", "Công ty bị trễ hạn báo giá và định giá không theo cạnh tranh. Em dự báo thời gian, dự báo khả năng thắng, rồi chọn giá cho lợi nhuận kỳ vọng cao nhất, và chỉ ra rằng muốn bớt trễ phải xếp thứ tự hồ sơ chứ không phải đổi giá."),
    ("AUC 0,781 là gì?", "Lấy một đơn thắng và một đơn thua bất kỳ, khoảng 78% trường hợp mô hình nhận ra đúng đơn nào dễ thắng hơn. 0,5 là đoán bừa, trên 0,7 là chấp nhận được."),
    ("+13,91% có phải lợi nhuận thật không?", "Chưa. Đó là lợi nhuận kỳ vọng tính trên mô hình. Muốn biết thật phải thử nghiệm A/B, vì vậy em đề xuất thử nghiệm 3 nhóm."),
    ("Giá bóng là gì?", "Là thiệt hại khi nhận thêm một hồ sơ lúc hàng đợi đang dài, vì mọi hồ sơ khác phải chờ thêm. Giống phòng khám đông, thêm một người là cả hàng chờ lâu hơn."),
    ("Vì sao phải có nhóm giả dược?", "Để biết phần thông minh của chính sách có giá trị thật, chứ không chỉ do tăng giá. Giống thử thuốc phải so với viên đường."),
    ("Giả thuyết bị bác bỏ, đồ án có thất bại không?", "Không. Kiểm tra mà ra kết quả sai cũng là phát hiện. Nhờ H2 sai, em mới thấy giá bóng phải dùng để xếp thứ tự hồ sơ."),
    ("Vì sao dùng mô hình đơn giản như hồi quy?", "Vì giải thích được cho người làm thực tế, và mô hình phức tạp hơn (XGBoost) chỉ tốt hơn 0,003 AUC, gần như không khác."),
    ("Điểm yếu lớn nhất?", "Chưa chứng minh được quan hệ nhân quả, kết quả vẫn là ước tính của mô hình. Vì vậy cần thử nghiệm thật."),
]
for i, (q, a) in enumerate(qs, 1):
    p = doc.add_paragraph(); p.paragraph_format.keep_with_next = True; p.paragraph_format.space_before = Pt(6)
    r = p.add_run(f"{i}. {q}"); r.bold = True; r.font.color.rgb = AMBER
    doc.add_paragraph(a).paragraph_format.left_indent = Cm(0.5)
para("Câu thoát hiểm khi bị hỏi câu không chắc:", bold=True, color=NAVY)
box([("\"Dạ, phần này em xin trả lời theo những gì em đã kiểm tra trong đồ án là ... Phần còn lại em chưa kiểm chứng được, và đó là lý do em đề xuất bước thử nghiệm tiếp theo. Em xin ghi nhận góp ý của Thầy/Cô.\"", False)], fill="FFF4DE")

doc.save(OUT)
print("saved", OUT)
