# Tài liệu ôn tập bảo vệ: chỉ số, trọng tâm, câu hỏi với thầy hướng dẫn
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
st = doc.styles["Normal"]; st.font.name = "Times New Roman"; st.font.size = Pt(12)
st.element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
st.paragraph_format.space_after = Pt(4); st.paragraph_format.line_spacing = 1.15
for h, sz in (("Heading 1", 15), ("Heading 2", 13)):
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

def shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr(); sh = OxmlElement("w:shd")
    sh.set(qn("w:val"), "clear"); sh.set(qn("w:color"), "auto"); sh.set(qn("w:fill"), hexcolor); tcPr.append(sh)

def table(head, rows, widths):
    t = doc.add_table(rows=1, cols=len(head)); t.style = "Table Grid"
    for i, h in enumerate(head):
        c = t.rows[0].cells[i]; c.text = ""; r = c.paragraphs[0].add_run(h); r.bold = True; r.font.size = Pt(10.5)
        r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF); shade(c, "16324F")
    for row in rows:
        cells = t.add_row().cells
        for i, v in enumerate(row):
            cells[i].text = ""; p = cells[i].paragraphs[0]; p.paragraph_format.space_after = Pt(0)
            r = p.add_run(v); r.font.size = Pt(10.5)
            if i == 0: r.bold = True
    t.autofit = False
    for i, gc in enumerate(t._tbl.tblGrid.findall(qn("w:gridCol"))): gc.set(qn("w:w"), str(int(widths[i] * 567)))
    for row in t.rows:
        for i, w in enumerate(widths): row.cells[i].width = Cm(w)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)

QN = [0]
def qa(q, a):
    QN[0] += 1
    p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(6); p.paragraph_format.space_after = Pt(2); p.paragraph_format.keep_with_next = True
    r = p.add_run(f"Câu {QN[0]}. "); r.bold = True; r.font.color.rgb = AMBER
    r = p.add_run(q); r.bold = True
    p = doc.add_paragraph(); p.paragraph_format.left_indent = Cm(0.6)
    r = p.add_run("Trả lời. "); r.italic = True; r.font.color.rgb = GREY
    p.add_run(a)

W = [3.3, 5.9, 4.6, 3.2]
H = ["Chỉ số", "Là gì (nói dễ hiểu)", "Đọc thế nào", "Trong bài"]

# ================= Trang đầu =================
para("ÔN TẬP BẢO VỆ ĐỒ ÁN", bold=True, color=NAVY, size=17, align=WD_ALIGN_PARAGRAPH.CENTER, after=0)
para("Chỉ số, trọng tâm và câu hỏi với thầy hướng dẫn", bold=True, color=NAVY, size=13, align=WD_ALIGN_PARAGRAPH.CENTER, after=2)
para("Chu Thái Nguyên · 2470590 · đi kèm bộ slide và tài liệu 57 câu hỏi phản biện (bản v3.6)", italic=True, color=GREY, size=11, align=WD_ALIGN_PARAGRAPH.CENTER, after=10)

# ================= Phần 1 =================
doc.add_heading("Phần 1. Các chỉ số dùng trong đồ án", level=1)
para("Hai quy ước cần nói đúng trước Hội đồng:", bold=True)
rich([("Phần trăm (%) và điểm phần trăm (điểm %) khác nhau. ", True),
      ("Tỷ lệ thắng từ 74,94% xuống 52,84% là giảm 22,10 điểm %, không phải giảm 22,10%. Các chênh lệch giữa hai chính sách (+1,91; −0,18) cũng tính bằng điểm %.", False)], style="List Bullet")
rich([("Trong mẫu, ngoài mẫu. ", True),
      ("Trong mẫu là đo trên chính dữ liệu dùng để huấn luyện, dễ đẹp hơn thực tế. Ngoài mẫu (ngoài lớp) là đo trên dữ liệu mô hình chưa thấy, mới phản ánh năng lực thật.", False)], style="List Bullet")

doc.add_heading("1.1. AUC, giải thích kỹ", level=2)
para("AUC (Area Under the ROC Curve, diện tích dưới đường cong ROC) đo khả năng mô hình phân biệt dòng hàng thắng với dòng hàng thua.")
rich([("Cách hiểu đơn giản nhất: ", True),
      ("lấy ngẫu nhiên một dòng hàng đã thắng và một dòng hàng đã thua. AUC là xác suất mô hình cho dòng thắng một xác suất thắng cao hơn dòng thua. AUC 0,781 nghĩa là trong khoảng 78 trên 100 cặp như vậy, mô hình xếp đúng.", False)])
rich([("Thang đọc: ", True),
      ("0,5 là đoán bừa như tung đồng xu; 1,0 là phân biệt hoàn hảo; từ 0,70 là chấp nhận được, từ 0,80 là tốt (Hosmer và cộng sự, 2013).", False)])
rich([("Đường ROC là gì: ", True),
      ("mô hình cho ra xác suất, muốn kết luận thắng hay thua phải chọn một ngưỡng cắt. Mỗi ngưỡng cho một cặp (tỷ lệ dương giả, tỷ lệ dương thật). Vẽ tất cả các cặp đó ta được đường ROC; AUC là diện tích bên dưới. Vì vậy AUC không phụ thuộc vào việc chọn ngưỡng nào.", False)])
rich([("AUC không đo điều gì: ", True),
      ("AUC chỉ đo thứ tự, không đo độ lớn. Một mô hình nhân mọi xác suất lên gấp đôi vẫn giữ nguyên AUC. Với bài toán giá, xác suất phải đúng về độ lớn, nên cần thêm Brier và đường hiệu chuẩn.", False)])
rich([("Con số trong bài: ", True),
      ("AUC ngoài mẫu 0,781, khoảng tin cậy 95% [0,758; 0,805] từ 1.000 lần bootstrap; AUC trong mẫu 0,768, không cao hơn ngoài mẫu nên mô hình không quá khớp. XGBoost đạt 0,784, chỉ hơn 0,003. Bỏ toàn bộ biến giá còn 0,719.", False)])

doc.add_heading("1.2. Chỉ số của BT1 (thời gian xử lý)", level=2)
table(H, [
    ["MAE", "Sai số tuyệt đối trung bình: trung bình mỗi lần dự báo lệch bao nhiêu ngày so với thực tế.", "Càng nhỏ càng tốt. Cùng đơn vị với dữ liệu (ngày) nên dễ giải thích.", "0,84 ngày (ngoài lớp 0,8437; trong mẫu 0,8399)"],
    ["Kiểm chứng chéo 5 lớp", "Chia dữ liệu thành 5 phần, lần lượt huấn luyện trên 4 phần, dự báo phần còn lại.", "Cho sai số ngoài mẫu mà không phải bỏ phí dữ liệu.", "Dùng cho MAE và cho thời gian dự báo đưa sang BT2"],
    ["R²", "Tỷ lệ biến động của biến kết quả mà mô hình giải thích được.", "0 đến 1, càng cao càng giải thích tốt. Luôn tăng khi thêm biến, kể cả biến rác.", "Sales chỉ 0,250: khâu khó dự báo nhất"],
    ["R² hiệu chỉnh, AIC, BIC", "Các phiên bản có phạt số biến của độ phù hợp.", "R² hiệu chỉnh càng cao càng tốt; AIC, BIC càng thấp càng tốt.", "Phụ lục A minh họa với biến nhiễu"],
    ["CV (hệ số biến thiên)", "Độ lệch chuẩn chia trung bình: mức dao động so với mức trung bình.", "So sánh được các khâu có thời gian trung bình khác nhau.", "Sales 0,760 cao nhất; WBS 0,478 thấp nhất"],
    ["Tỷ trọng hiệp phương sai", "Phần phương sai tổng thời gian đến từ việc các khâu cùng nhanh hoặc cùng chậm.", "Cao nghĩa là có yếu tố chung tác động lên mọi khâu.", "47,4%"],
    ["Breusch-Pagan, White", "Kiểm định phương sai sai số có đều (không đổi) hay không.", "p lớn (> 0,05): không có bằng chứng phương sai thay đổi.", "Thang gốc p = 0,609 và 0,553; sau log p < 0,0001"],
    ["Hệ số bất đối xứng, Jarque-Bera", "Đo độ lệch của phân phối phần dư và kiểm định tính chuẩn.", "Bất đối xứng 0 là cân; Jarque-Bera p nhỏ là không chuẩn.", "3,91 ở thang gốc; 0,199 sau log"],
    ["Sai số chuẩn vững HC3", "Cách tính lại sai số chuẩn của hệ số, đúng cả khi giả định bị vi phạm.", "Hệ số giữ nguyên, chỉ p và khoảng tin cậy thay đổi.", "Đặc tả được chọn: thang gốc + HC3"],
    ["Levene (Brown-Forsythe), Bartlett, Kruskal-Wallis", "Kiểm định các nhóm có mức biến động như nhau không.", "p nhỏ: bác bỏ giả thuyết bốn khâu biến động như nhau.", "Cả ba cùng bác bỏ"],
    ["Bootstrap", "Lấy mẫu lại có hoàn lại hàng nghìn lần để ước lượng độ bất định.", "Cho khoảng tin cậy mà không cần giả định phân phối.", "2.000 lần cho CV và uplift; 1.000 lần cho AUC"],
], W)

doc.add_heading("1.3. Chỉ số của BT2 (xác suất thắng)", level=2)
table(H, [
    ["AUC", "Khả năng xếp dòng thắng cao hơn dòng thua (xem 1.1).", "0,5 đoán bừa; từ 0,70 chấp nhận được.", "0,781 [0,758; 0,805]"],
    ["Brier", "Trung bình bình phương của (xác suất dự báo − kết quả 0/1).", "Càng nhỏ càng tốt. Đo cả phân biệt lẫn độ lớn xác suất.", "0,181"],
    ["Đường hiệu chuẩn", "Chia dòng hàng theo mức xác suất dự báo, so với tỷ lệ thắng thực tế của từng nhóm.", "Bám đường chéo là xác suất đúng về độ lớn.", "Dự báo 880 dòng thắng, thực tế 853 (lạc quan 3,2%)"],
    ["Hệ số chuẩn hóa", "Tác động lên log tỷ số chênh khi biến tăng 1 độ lệch chuẩn.", "Dấu cho chiều tác động; so được độ mạnh giữa các biến.", "Giá +0,838; hàng đợi −0,222"],
    ["Tỷ số chênh (OR)", "Odds thắng nhân lên bao nhiêu lần khi biến tăng 1 độ lệch chuẩn. Odds = P(thắng)/P(thua).", "OR > 1 tăng khả năng thắng; < 1 giảm.", "Giá 2,313; hàng đợi 0,801"],
    ["p-value", "Xác suất thấy kết quả ít nhất mạnh như vậy nếu thật ra biến không có tác động.", "p < 0,05: có ý nghĩa thống kê. Không phải xác suất giả thuyết đúng.", "Các biến chính p < 0,01"],
    ["Ablation (ΔAUC)", "Bỏ từng nhóm biến rồi xem AUC giảm bao nhiêu.", "Giảm nhiều là nhóm biến quan trọng.", "Giá −0,062; nhà cung cấp −0,047"],
], W)

doc.add_heading("1.4. Chỉ số của BT3 và kiểm định giả thuyết", level=2)
table(H, [
    ["Lợi nhuận kỳ vọng E[π]", "(giá − giá vốn) × xác suất thắng: lợi nhuận trung bình nếu chào giá đó nhiều lần.", "Hàm mục tiêu của BT3.", "Tính cho từng dòng hàng"],
    ["Uplift", "Mức tăng lợi nhuận kỳ vọng của chính sách mới so với giá lịch sử, tính bằng %.", "Dương là tốt hơn hiện trạng; cần khoảng tin cậy không chứa 0.", "CBPO +13,91% [9,05; 18,99]"],
    ["Tỷ lệ kẹp biên", "Phần khuyến nghị giá chạm giới hạn P5 hoặc P95 của dải giá lịch sử.", "Thấp: đa số là nghiệm thật. Cao: kết quả do giới hạn quyết định.", "CBPO 36,4%; Nash A 85,4%; Nash B 100%"],
    ["P5, P95, P90", "Phân vị: 5%, 95%, 90% quan sát nằm dưới mức này.", "Dùng làm dải giới hạn hoặc mô tả đuôi phân phối.", "P90 thời gian xử lý 9,89 ngày"],
    ["Độ dốc log-log (độ co giãn)", "Biên giá thay đổi bao nhiêu % khi số đối thủ tăng 1%.", "−1: gấp đôi đối thủ thì biên giảm một nửa (lý thuyết cân bằng). 0: không phản ứng.", "Lịch sử −0,003; giá tối ưu −0,37"],
    ["Sai số chuẩn cụm", "Sai số chuẩn tính theo nhóm hồ sơ, vì các dòng trong một hồ sơ không độc lập.", "Tránh khoảng tin cậy hẹp giả tạo.", "Dùng cho kiểm định H1"],
    ["Chênh so với giả dược", "Lợi nhuận của chính sách trừ lợi nhuận của nhánh nâng giá đồng loạt cùng mức trung bình (điểm %).", "Dương có ý nghĩa: cơ chế có giá trị riêng, không chỉ nhờ nâng giá.", "Giá bóng trong giá −0,18"],
], W)

doc.add_heading("1.5. Chỉ số của mô phỏng và thử nghiệm A/B", level=2)
table(H, [
    ["Tỷ lệ vi phạm SLA", "Phần hồ sơ trả lời quá 7 ngày cam kết.", "Càng thấp càng tốt.", "37,67% → 36,0% (C1), 32,2% (C2)"],
    ["Giá bóng λ", "Thiệt hại khi nhận thêm một hồ sơ lúc hàng đợi dày (các hồ sơ khác chờ lâu hơn).", "Lớn khi hàng đợi sâu.", "9,65 USD tại hàng đợi trung vị"],
    ["π_SLA", "Chi phí giả định của một lần trễ, tính theo bội số biên lợi nhuận mỗi dòng.", "Tham số chưa đo được, nên được quét từ 0,5 đến 5.", "Kết quả chính tại 1,0"],
    ["Lợi nhuận ròng", "Lợi nhuận kỳ vọng trừ chi phí trễ của các hồ sơ vi phạm.", "Chỉ tiêu đánh giá trong mô phỏng.", "P4 vượt giả dược +1,91 đến +6,56 điểm %"],
    ["Chỉ số ưu tiên ATC", "Điểm xếp hàng: hồ sơ giá trị cao và sắp tới hạn được làm trước.", "Điểm cao vào làn nhanh.", "Quy tắc G2"],
    ["ICC", "Tương quan nội cụm: các dòng hàng trong cùng hồ sơ giống nhau tới đâu.", "0: độc lập hoàn toàn; càng cao càng ít thông tin mới mỗi dòng.", "0,1995"],
    ["Hiệu ứng thiết kế (DEFF)", "1 + (số dòng mỗi hồ sơ − 1) × ICC: cần thêm bao nhiêu mẫu vì dữ liệu theo cụm.", "1,8 nghĩa là cần gấp khoảng 1,8 lần.", "1,818"],
    ["α, công suất", "α: xác suất kết luận sai là có tác động. Công suất: xác suất phát hiện được tác động thật.", "Quy ước α 0,05, công suất 0,80.", "Bonferroni α/2 cho ba nhánh"],
    ["Biên không thua kém", "Mức giảm tỷ lệ thắng tối đa chấp nhận được.", "Chứng minh nhánh mới không làm mất khách quá mức.", "5 điểm %, cần 12,3 tháng"],
    ["Ngưỡng hòa vốn", "Chi phí trễ mà tại đó từ chối hồ sơ bắt đầu có lợi.", "Dưới ngưỡng: chỉ nên xếp thứ tự.", "≈ 149 USD, 4,2 lần biên"],
], W)

# ================= Phần 2 =================
doc.add_heading("Phần 2. Trọng tâm của đồ án", level=1)
doc.add_heading("2.1. Câu chuyện trong một phút", level=2)
para("Doanh nghiệp có hai vấn đề trên cùng một quy trình: 37,67% hồ sơ trễ cam kết 7 ngày, và giá chào gần như không đổi dù tỷ lệ thắng giảm 22 điểm % khi cạnh tranh tăng. Em giải ba bài toán nối tiếp. BT1 chỉ ra biến động thời gian đến từ độ phức tạp chung của hồ sơ, mạnh nhất là số lần làm rõ bản vẽ. BT2 dự báo xác suất thắng với AUC 0,781, và cho thấy yếu tố phi giá đủ mạnh để tự dự báo. BT3 chọn giá theo xác suất thắng, cho +13,91% lợi nhuận kỳ vọng. Hai giả thuyết đều bị bác bỏ: giá cân bằng không tốt hơn, và cộng giá bóng vào giá không giúp gì vì lúc ra giá thì việc đã phát sinh. Khi dùng giá bóng để xếp thứ tự hồ sơ, mô phỏng cho lợi nhuận ròng cao hơn giả dược 1,91 đến 6,56 điểm % và giảm trễ. Kết luận: giá điều khiển biên lợi nhuận, thứ tự xử lý điều khiển năng lực; cần thử nghiệm A/B để xác nhận.", italic=False)

doc.add_heading("2.2. Năm điểm phải nói được không cần nhìn slide", level=2)
for b, t in [
    ("Logic nối ba bài toán. ", "Thời gian dự báo của BT1 là biến của BT2; xác suất thắng của BT2 là đầu vào hàm mục tiêu BT3."),
    ("Vì sao giữ thang gốc + HC3. ", "Log làm Breusch-Pagan từ p = 0,609 thành p < 0,0001; vấn đề thật là phần dư lệch, nên chỉ cần sai số vững."),
    ("Vì sao xác suất phải hiệu chuẩn. ", "BT3 nhân xác suất với biên lợi nhuận; xác suất sai độ lớn thì giá tối ưu sai, dù AUC vẫn cao."),
    ("Vì sao cần nhánh giả dược. ", "Để tách tác động của cơ chế khỏi tác động của việc nâng giá đơn thuần. Đây là lý do H2 bị bác bỏ ở dạng giá."),
    ("Phát hiện chính. ", "Giá bóng có giá trị khi dùng để xếp thứ tự tại pha Sales-WBS, không phải khi cộng vào giá. Toàn bộ giá trị đến từ phân luồng; phần trong giá âm 0,41 điểm."),
]:
    rich([(b, True), (t, False)], style="List Number")

doc.add_heading("2.3. Bảng số liệu cần thuộc", level=2)
table(["Nhóm", "Con số", "Ý nghĩa"], [
    ["Dữ liệu", "1.500 hồ sơ · 8.249 dòng · 220 khách · 299 ngày", "Quy mô; 7.519 dòng sau làm sạch"],
    ["Vấn đề", "37,67% trễ · trung vị 6,20 ngày · −22,10 điểm % tỷ lệ thắng · markup đổi 0,35", "Hai triệu chứng"],
    ["BT1", "Sales CV 0,760 · 47,4% hiệp phương sai · 0,619 ngày/lần làm rõ · MAE 0,84", "Độ phức tạp chung"],
    ["BT2", "AUC 0,781 · Brier 0,181 · 0,719 khi bỏ giá · hàng đợi −0,222", "Phi giá đủ mạnh"],
    ["BT3", "+13,91% [9,05; 18,99] · +11,74% so với mô hình · cost-plus +0,27%", "Định giá theo P(thắng)"],
    ["H1, H2", "Độ dốc −0,003 / −0,37 / −1 · C thấp hơn CBPO 3,46 · giá bóng trong giá −0,18", "Cả hai bác bỏ"],
    ["Mô phỏng", "+1,91 / +6,56 điểm % · trễ 36,0% / 32,2% · phân luồng +2,40 / +7,10 · trong giá −0,41", "Dùng để xếp thứ tự"],
    ["A/B", "382 hồ sơ/nhánh · 7,5 tháng · 12,3 tháng · ≈ 15 tháng · ICC 0,1995", "Thiết kế sẵn sàng"],
], [2.4, 9.6, 5.0])

doc.add_heading("2.4. Những câu không được nói sai", level=2)
for t in [
    "Không nói \"tăng lợi nhuận 13,91%\". Nói \"lợi nhuận kỳ vọng theo mô hình cao hơn 13,91% trên tập kiểm tra\".",
    "Không nói \"hàng đợi làm khách bỏ đi\". Nói \"hệ số hàng đợi âm, là liên hệ có điều kiện, chưa phải nhân quả\".",
    "Không gọi kết quả mô phỏng là kết quả thực tế. Luôn thêm \"trong mô phỏng\".",
    "Không nói \"giảm 22,10%\" khi ý là điểm phần trăm.",
    "Không nói AUC 0,781 là \"đúng 78%\". AUC là xác suất xếp đúng một cặp thắng-thua, không phải độ chính xác.",
]:
    doc.add_paragraph(t, style="List Bullet")

# ================= Phần 3 =================
doc.add_heading("Phần 3. Câu hỏi thầy có thể hỏi và hướng trả lời", level=1)
para("Phần này tập trung vào câu hỏi kiểm tra hiểu bài và câu hỏi của người hướng dẫn trước buổi bảo vệ. Câu hỏi sát từng slide nằm trong tài liệu 57 câu hỏi phản biện.", italic=True, color=GREY, size=11)

doc.add_heading("3.1. Hiểu chỉ số", level=2)
qa("AUC 0,781 nghĩa là gì? Có phải mô hình đúng 78% không?",
   "Không. Lấy ngẫu nhiên một dòng thắng và một dòng thua, 78,1% khả năng mô hình cho dòng thắng xác suất cao hơn. Đó là khả năng xếp hạng. Độ chính xác (accuracy) còn phụ thuộc ngưỡng cắt, em không dùng vì BT3 cần xác suất chứ không cần nhãn thắng thua.")
qa("Vì sao không dùng accuracy, precision, recall?",
   "Các chỉ số đó cần chọn một ngưỡng để đổi xác suất thành nhãn. Bài toán giá không ra quyết định thắng hay thua, mà dùng trực tiếp xác suất trong công thức lợi nhuận kỳ vọng. Vì vậy em chọn AUC để đo phân biệt, Brier và đường hiệu chuẩn để đo độ lớn xác suất.")
qa("Brier 0,181 là tốt hay xấu?",
   "Brier càng nhỏ càng tốt. Mô hình đoán mọi dòng bằng tỷ lệ thắng chung khoảng 64% sẽ có Brier khoảng 0,64 × 0,36 ≈ 0,23. Mô hình đạt 0,181, tức tốt hơn rõ so với chỉ biết tỷ lệ chung.")
qa("Tỷ số chênh 2,313 của biến giá đọc thế nào?",
   "Khi chỉ số cạnh tranh giá tăng một độ lệch chuẩn, tức chào rẻ hơn tương đối so với giá mục tiêu, odds thắng nhân lên 2,3 lần, giữ các biến khác cố định. Odds là xác suất thắng chia xác suất thua, không phải xác suất.")
qa("p = 0,609 trong Breusch-Pagan nghĩa là gì?",
   "Giả thuyết không là phương sai sai số đều. p lớn nghĩa là dữ liệu không cho bằng chứng bác bỏ giả thuyết đó, nên ở thang gốc có thể coi phương sai đều. p không phải xác suất giả thuyết đúng.")
qa("CV và độ lệch chuẩn khác nhau thế nào? Vì sao dùng CV?",
   "Độ lệch chuẩn đo dao động theo ngày; CV chia cho trung bình nên đo dao động tương đối. Sales có trung vị chỉ 0,8 ngày nhưng dao động lớn so với mức đó, nên CV cao nhất (0,760), dù độ lệch chuẩn tuyệt đối của Pricing lớn hơn.")
qa("Khoảng tin cậy 95% [9,05; 18,99] hiểu thế nào?",
   "Nếu lặp lại việc lấy mẫu nhiều lần, 95% khoảng tính theo cách này sẽ chứa giá trị thật. Điểm cần nói: cận dưới 9,05 vẫn dương, nên uplift có ý nghĩa thống kê trong khuôn khổ mô hình.")
qa("Tỷ lệ kẹp biên dùng để làm gì?",
   "Để biết khuyến nghị có thật sự là nghiệm tối ưu hay chỉ là giới hạn P5, P95. Nash B kẹp 100% nghĩa là mọi khuyến nghị đều nằm ngoài dải và bị kéo về biên, nên uplift của nó do giới hạn tạo ra chứ không do công thức.")
qa("Độ dốc log-log −1 nghĩa là gì?",
   "Là độ co giãn. Độ dốc −1 nghĩa là số đối thủ tăng gấp đôi thì biên lợi nhuận giảm một nửa, đúng như nghiệm cân bằng (c̄ − c)/N. Giá lịch sử có độ dốc gần 0, tức không phản ứng.")
qa("Điểm phần trăm khác phần trăm thế nào?",
   "Điểm phần trăm là hiệu của hai tỷ lệ. Từ 74,94% xuống 52,84% là giảm 22,10 điểm %, còn tính theo % tương đối thì giảm khoảng 29,5%. Trong đồ án em dùng điểm % cho mọi chênh lệch giữa hai tỷ lệ hoặc giữa hai chính sách.")

doc.add_heading("3.2. Câu hỏi của người hướng dẫn", level=2)
qa("Nói trong hai câu: đồ án giải quyết vấn đề gì và kết quả chính là gì?",
   "Đồ án dùng dữ liệu báo giá để giải đồng thời vấn đề trễ hạn và vấn đề giá không phản ứng với cạnh tranh. Kết quả chính là định giá theo xác suất thắng cho +13,91% lợi nhuận kỳ vọng, và giá bóng năng lực chỉ có giá trị khi dùng để xếp thứ tự hồ sơ, không phải khi cộng vào giá.")
qa("Phần nào em tự làm, phần nào kế thừa?",
   "Kế thừa: khung định giá best-response của Friedman, nghiệm cân bằng của Krishna, giá bóng của Revenue Management, quy tắc ATC. Em tự làm: xây dữ liệu hai cấp, mô hình theo khâu và phân rã biến động, đặc tả và hiệu chuẩn mô hình xác suất thắng, so sánh ba đặc tả cân bằng, kiểm định có giả dược, mô phỏng phát lại 1.500 hồ sơ, thiết kế A/B. Mã nguồn tái lập nằm ở Phụ lục C.")
qa("Đóng góp mới so với các nghiên cứu trước là gì?",
   "Trong phạm vi tài liệu em khảo sát, chưa có công trình đánh giá giá bóng của năng lực định giá ở cả hai dạng, tín hiệu giá và quy tắc phân luồng, trên dữ liệu báo giá B2B có nhánh giả dược. Kết quả hai dạng tách bạch. Ngoài ra đồ án xác định ranh giới áp dụng của mô hình cân bằng thuần giá trên danh mục dị chất.")
qa("Vì sao lại chọn mô hình tuyến tính và logistic, có quá đơn giản không?",
   "Em chọn vì diễn giải được và đủ tốt. Ở BT1, mục tiêu là hiểu biến động đến từ đâu, cần hệ số rõ ràng. Ở BT2, XGBoost chỉ hơn 0,003 AUC, nằm trong khoảng tin cậy, nên không có lý do đánh đổi khả năng giải thích. Độ phức tạp của đồ án nằm ở cách nối ba bài toán và cách kiểm chứng, không ở mô hình.")
qa("Nếu thầy là giám đốc doanh nghiệp, ngày mai nên làm gì?",
   "Việc làm được ngay, rủi ro thấp: chuẩn hóa yêu cầu kỹ thuật lúc tiếp nhận để giảm làm rõ bản vẽ, và bắt đầu ghi nhận chi phí thực của một lần trễ. Việc cần thử nghiệm: bộ lọc phân luồng ở chế độ xếp thứ tự, và định giá theo xác suất thắng qua A/B ba nhánh. Việc không nên làm: gắn hệ số hàng đợi vào công thức giá.")
qa("Điểm yếu lớn nhất của đồ án là gì?",
   "Chưa có bằng chứng nhân quả. Các uplift là kỳ vọng theo mô hình trên dữ liệu quan sát, và hệ số hàng đợi, thời gian nhạy với cách chốt trạng thái đơn hàng. Em kiểm soát bằng khoảng tin cậy, giả dược, mặt phẳng chuyển pha quét k từ 0 đến 3, và đề xuất thử nghiệm A/B ba nhánh làm bước bắt buộc.")
qa("Nếu có thêm thời gian, em sẽ làm gì trước?",
   "Thử nghiệm ngẫu nhiên hóa thứ tự xử lý để đo trực tiếp độ nhạy thời gian của khách, vì đây là tham số quyết định độ lớn lợi ích của phân luồng. Sau đó là mô phỏng nhiều tầng để thu hẹp khoảng C1-C2.")
qa("Kết quả của BT1 được dùng ở đâu trong thực tế?",
   "Thời gian dự báo dùng làm biến của BT2 và làm hạn chót dự báo trong quy tắc phân luồng G2. Phát hiện về làm rõ bản vẽ dẫn đến kiến nghị số một. Tỷ trọng hiệp phương sai 47,4% giải thích vì sao chỉ thêm người ở một khâu là chưa đủ.")
qa("Mô phỏng có kiểm chứng được không, hay chỉ là giả định?",
   "Mô phỏng neo vào dữ liệu: thời gian chờ mô phỏng khớp mục tiêu hiệu chỉnh với sai lệch dưới 2%, số hồ sơ trong hệ thống 11,2 và 13,9 cùng bậc với mức quan sát 10,0, và tái lập đúng tỷ lệ vi phạm hiện trạng 37,67%. Tuy vậy đây vẫn là mô phỏng phản thực, nên em gọi kết quả là định hướng và cần A/B xác nhận.")
qa("Em dùng công cụ AI thế nào, làm sao chứng minh hiểu bài?",
   "Em đã khai báo trong Lời cam đoan: AI hỗ trợ viết mã, rà soát phân tích và đánh giá văn bản. Mọi kết quả em đã chạy lại và kiểm tra. Em có thể giải thích từng lựa chọn: vì sao bỏ log, vì sao tách theo hồ sơ, vì sao cần giả dược, vì sao G2 được bổ sung sau G1.")

doc.add_heading("3.3. Câu hỏi bẫy thường gặp", level=2)
qa("AUC ngoài mẫu cao hơn trong mẫu (0,781 so với 0,768), có bất thường không?",
   "Không bất thường. Chênh lệch nhỏ, nằm trong khoảng tin cậy, và cho thấy mô hình không quá khớp. Nếu mô hình học thuộc dữ liệu huấn luyện thì AUC trong mẫu sẽ cao hơn rõ rệt.")
qa("Nếu tách tập ngẫu nhiên theo dòng thì AUC có cao hơn không? Sao không làm vậy cho đẹp?",
   "Có thể cao hơn, nhưng đó là AUC bị thổi phồng do rò rỉ: các dòng của cùng một hồ sơ có chung khách hàng và kết quả. Khi triển khai, mô hình gặp hồ sơ hoàn toàn mới, nên tách theo hồ sơ mới phản ánh đúng năng lực.")
qa("Kết quả bác bỏ H1, H2 có làm đồ án thất bại không?",
   "Không. Mục tiêu MT3, MT4 được viết dưới dạng kiểm định nên được phép không đạt. Bác bỏ H2 ở dạng giá chính là cơ sở cho phát hiện chính: chuyển giá bóng sang khâu xếp thứ tự.")
qa("Vì sao không dùng học tăng cường hay tối ưu động cho bài toán giá?",
   "Dữ liệu 299 ngày của một doanh nghiệp, không có giá đối thủ, không đủ để học chính sách động đáng tin. Em chọn cách đơn giản có kiểm chứng trước. Học tăng cường được nêu ở hướng phát triển, cho việc tối ưu tham số của chỉ số ưu tiên.")

doc.save(OUT)
print("saved", OUT, "questions:", QN[0])
