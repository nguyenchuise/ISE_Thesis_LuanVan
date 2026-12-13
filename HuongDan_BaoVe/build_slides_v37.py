#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Dựng bộ slide bảo vệ v3.7 từ MỘT nguồn nội dung, xuất hai tệp đồng bộ:

  Slide_BaoVe_v3.7.html  một tệp tự chạy offline: CSS/JS nội tuyến, ảnh và phông nhúng base64.
                         Phím: Trái/Phải, Space (lùi: Shift+Space), F toàn màn hình,
                         O lưới tổng quan, N ghi chú thuyết trình; in ra PDF khổ 16:9.
  Slide_BaoVe_v3.7.pptx  dựng bằng python-pptx: cùng bố cục, bảng màu, vạch tiến độ, ghi chú.

Số liệu giữ nguyên như bản Word v3.7 (đã đối chiếu). Ảnh Hình 4.4, Hình 5.5, logo trường
và ghi chú thuyết trình lấy từ Slide_BaoVe_v3.6.pptx cùng thư mục.

Chạy:  python3 build_slides_v37.py
Cần:   python-pptx, lxml, Pillow; fonttools + brotli (tùy chọn, để nhúng phông vào HTML).
"""
import base64
import html
import io
import re
import uuid
import zipfile
from pathlib import Path

from lxml import etree
from PIL import Image
from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION, XL_TICK_LABEL_POSITION, XL_TICK_MARK
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, MSO_AUTO_SIZE, PP_ALIGN
from pptx.opc.constants import RELATIONSHIP_TYPE as RT
from pptx.oxml.ns import qn
from pptx.util import Emu, Pt

HERE = Path(__file__).resolve().parent
SRC = HERE / "Slide_BaoVe_v3.6.pptx"
OUT_PPTX = HERE / "Slide_BaoVe_v3.7.pptx"
OUT_HTML = HERE / "Slide_BaoVe_v3.7.html"
FONT_DIR = Path("/usr/share/fonts/truetype/crosextra")

# ---------------------------------------------------------------- khung vẽ chung
W, H = 1280, 720            # px; 1 px = 9525 EMU, tức 13,333 x 7,5 in (16:9)
EMU_PX = 9525
M = 64                      # lề trái/phải
CW = W - 2 * M              # 1152
LH = 1.22                   # chiều cao dòng "single" của Calibri (HTML) = 100% trong PowerPoint

# ---------------------------------------------------------------- bảng màu
# Nền trắng chủ đạo; xanh đậm và xanh lơ đo từ logo Bách Khoa; màu công ty dùng cho
# thành phần, biểu đồ và điểm nhấn.
NAVY = "28166F"             # xanh đậm logo Bách Khoa: tiêu đề, thẻ đậm, bìa
CYAN = "0093DD"             # xanh lơ logo (trùng màu nhấn công ty): chuỗi thứ hai
RED = "CC0000"              # đỏ công ty: nhãn mục, vạch tiến độ, điểm nhấn vấn đề
YEL = "FDC300"              # vàng công ty: số nổi bật trên nền xanh đậm
GREEN = "008448"            # xanh lá công ty: trạng thái đạt
BLUE = "005A92"             # xanh dương công ty 004774 nâng một bậc sáng để cột biểu đồ đủ độ sáng, độ bão hòa
INK, INK2, MUTED = "262626", "4D4D4D", "737373"
G40, G25 = "999999", "BFBFBF"
SURF, HAIR, TRACK = "F4F4F8", "E3E3EA", "E6E6EE"
WHITE = "FFFFFF"
SOFT = "C3BDE6"             # chữ phụ trên nền xanh đậm

FOOTER = "Chu Thái Nguyên · Đồ án tốt nghiệp · 12/2026"


# ================================================================ mô hình nội dung
def R(text, **st):
    """Một đoạn chữ (run) với kiểu riêng."""
    return (text, st)


def norm_paras(content):
    """str | [run] | [[run]] -> [[(text, style)]]"""
    if isinstance(content, str):
        return [[(content, {})]]
    if content and isinstance(content[0], tuple):
        return [content]
    return [[r if isinstance(r, tuple) else (r, {}) for r in para] for para in content]


class Slide:
    def __init__(self, kind, title="", kicker="", notes="", bg=WHITE, head_title=True):
        self.kind, self.title, self.kicker, self.notes, self.bg = kind, title, kicker, notes, bg
        self.head_title = head_title and kind in ("content", "backup")
        self.els = []

    def add(self, **el):
        self.els.append(el)
        return el

    def rect(self, x, y, w, h, fill, r=0, line=None, label=None, name=None):
        return self.add(t="rect", x=x, y=y, w=w, h=h, fill=fill, r=r, line=line, label=label, name=name)

    def oval(self, x, y, d, fill, line=None, label=None):
        return self.add(t="oval", x=x, y=y, w=d, h=d, fill=fill, line=line, label=label)

    def line(self, x1, y1, x2, y2, color=G40, wpx=2, arrow=False):
        return self.add(t="line", x1=x1, y1=y1, x2=x2, y2=y2, color=color, wpx=wpx, arrow=arrow)

    def text(self, x, y, w, h, content, title=False, **st):
        return self.add(t="text", x=x, y=y, w=w, h=h, paras=norm_paras(content), st=st, title=title)

    def image(self, x, y, w, h, key, alt):
        return self.add(t="image", x=x, y=y, w=w, h=h, key=key, alt=alt)

    def chart(self, x, y, w, h, spec):
        return self.add(t="chart", x=x, y=y, w=w, h=h, spec=spec)

    def table(self, x, y, cols, rows, rh=46, hh=44, align=None, size=15):
        return self.add(t="table", x=x, y=y, w=sum(cols), h=hh + rh * (len(rows) - 1),
                        cols=cols, rows=rows, rh=rh, hh=hh, align=align or ["l"] * len(cols), size=size)


TEXT_DEFAULT = dict(size=17, color=INK, bold=False, italic=False, font="sans", ls=0, lh=LH,
                    align="l", va="t", pa=0, bullet=False)


def style_of(el_st, run_st):
    s = dict(TEXT_DEFAULT)
    s.update(el_st)
    s.update(run_st)
    return s


# ================================================================ nội dung từng slide
def kicker_text(s):
    return s.upper()


def chrome(s, idx, total, backup=False):
    """Đầu trang: nhãn mục, tiêu đề, số trang góc phải, vạch tiến độ 3 px; chân trang.
    Các phần này được đưa lên đầu danh sách phần tử (đọc trước, vẽ dưới)."""
    start = len(s.els)
    if s.head_title:
        s.text(M, 50, CW, 48, s.title, title=True, size=32, bold=True, color=NAVY, lh=1.2)
    s.text(M, 30, 940, 18, s.kicker.upper(), size=13, bold=True, color=RED, ls=1.8)
    if backup:
        cnt = [R(f"D{idx}", bold=True, color=NAVY), R(f" / D{total}", color=MUTED)]
    else:
        cnt = [R(f"{idx:02d}", bold=True, color=NAVY), R(f" / {total:02d}", color=MUTED)]
    s.text(W - M - 220, 30, 220, 18, cnt, size=13, align="r", ls=0.5)
    s.rect(0, 112, W, 3, TRACK, name="Vạch tiến độ (nền)")
    s.rect(0, 112, round(W * idx / total), 3, G40 if backup else RED, name="Vạch tiến độ")
    s.image(M, 680, 18, 18, "logo", "Logo Trường Đại học Bách Khoa")
    s.text(M + 26, 681, 700, 16, FOOTER, size=12, color=MUTED)
    new = s.els[start:]
    del s.els[start:]
    s.els[:0] = new


def card(s, x, y, w, h, fill=SURF, r=16):
    return s.rect(x, y, w, h, fill, r=r)


def caps(s, x, y, w, text, color=MUTED, size=12):
    return s.text(x, y, w, 16, text, size=size, bold=True, color=color, ls=1.8)


def pill(s, x, y, w, h, text, fill, color=WHITE):
    return s.rect(x, y, w, h, fill, r=h / 2, label=(text, dict(size=13, bold=True, color=color, ls=1.2, align="c")))


def fx(v, d, plus=False, pct=False):
    """Số lưu nguyên (x10^d) -> chuỗi dấu phẩy thập phân, dấu trừ U+2212."""
    s = f"{abs(v) / 10 ** d:.{d}f}".replace(".", ",")
    sign = "−" if v < 0 else ("+" if plus else "")
    return sign + s + ("%" if pct else "")


def build_slides(notes):
    S = []

    # ---------------------------------------------------------------- 1 bìa
    s = Slide("cover", title="Ứng dụng khai phá dữ liệu trong dự báo thời gian xử lý và tối ưu hóa giá báo thầu",
              notes=notes[0], bg=NAVY)
    s.rect(M, 56, 60, 60, WHITE, r=12)
    s.image(M + 6, 62, 48, 48, "logo", "Logo Trường Đại học Bách Khoa")
    s.text(M + 80, 64, 700, 22, "TRƯỜNG ĐẠI HỌC BÁCH KHOA - ĐHQG-HCM", size=16, bold=True, color=WHITE)
    s.text(M + 80, 88, 700, 22, "Khoa Quản lý Công nghiệp", size=16, color=SOFT)
    s.text(M, 226, 1000, 20, "ĐỒ ÁN TỐT NGHIỆP · KỸ THUẬT CÔNG NGHIỆP", size=15, bold=True, color=YEL, ls=2.2)
    s.text(M, 258, 1040, 120, s.title, title=True, size=48, bold=True, color=WHITE, lh=1.18)
    s.text(M, 392, 1040, 36, "tại doanh nghiệp phân phối vật tư công nghiệp B2B", size=27, italic=True, color=SOFT)
    s.rect(M, 548, CW, 1, "4B3C93")
    for x, lab, val in [(M, "HỌC VIÊN", "Chu Thái Nguyên · 2470590"),
                        (M + 400, "GIẢNG VIÊN HƯỚNG DẪN", "TS. Nguyễn Vạng Phúc Nguyên"),
                        (M + 800, "THỜI GIAN", "Tháng 12/2026")]:
        caps(s, x, 572, 360, lab, color=SOFT, size=12)
        s.text(x, 596, 360, 26, val, size=20, color=WHITE)
    S.append(s)

    # ---------------------------------------------------------------- 2 bối cảnh
    s = Slide("content", title="Khoảng 39 quyết định giá mỗi ngày, qua bốn khâu nội bộ", kicker="Bối cảnh",
              notes=notes[1])
    stages = [("Sales", "Tiếp nhận", "0,8"), ("WBS", "Phân rã kỹ thuật", "1,7"),
              ("Supply Chain", "Nguồn cung", "1,2"), ("Pricing", "Tính giá", "2,1")]
    for i, (nm, sub, val) in enumerate(stages):
        x = M + i * 300
        hi = nm == "Pricing"
        card(s, x, 152, 252, 196, fill=NAVY if hi else SURF)
        s.text(x + 26, 176, 204, 28, nm, size=23, bold=True, color=WHITE if hi else NAVY)
        s.text(x + 26, 206, 204, 22, sub, size=16, color=SOFT if hi else MUTED)
        s.text(x + 26, 266, 210, 60, [R(val, size=48, bold=True, color=YEL if hi else NAVY),
                                       R("  ngày", size=17, color=SOFT if hi else MUTED)], lh=1.1)
        if i < 3:
            s.line(x + 262, 250, x + 290, 250, color=G40, wpx=2, arrow=True)
    s.text(M, 366, CW, 22, "Trung vị thời gian mỗi khâu · cam kết phản hồi (SLA) 7 ngày làm việc",
           size=15, italic=True, color=MUTED)
    for i, (val, lab) in enumerate([("1.500", "hồ sơ báo giá (RFQ)"), ("8.249", "dòng hàng"),
                                    ("220", "khách hàng"), ("299", "ngày quan sát")]):
        x = M + i * 300
        s.rect(x, 456, 252, 1, HAIR)
        s.text(x, 474, 252, 66, val, size=56, bold=True, color=NAVY, lh=1.1)
        s.text(x, 544, 252, 24, lab, size=18, color=MUTED)
    S.append(s)

    # ---------------------------------------------------------------- 3 vấn đề
    s = Slide("content", title="Hồ sơ trễ hạn, còn giá chào gần như không đổi theo cạnh tranh", kicker="Vấn đề",
              notes=notes[2])
    card(s, M, 146, 500, 470)
    caps(s, M + 32, 176, 300, "THỜI GIAN")
    s.text(M + 32, 198, 440, 96, "37,67%", size=86, bold=True, color=RED, lh=1.1)
    s.text(M + 32, 300, 440, 26, "hồ sơ vượt cam kết 7 ngày (565 / 1.500)", size=19)
    s.text(M + 32, 382, 440, 26, "Trung vị 6,20 ngày", size=19, bold=True)
    s.text(M + 32, 409, 440, 24, "chỉ còn 0,8 ngày dự phòng", size=17, color=MUTED)
    s.text(M + 32, 466, 440, 26, "Pricing chậm nhất", size=19, bold=True)
    s.text(M + 32, 493, 440, 24, "cũng là khâu ra quyết định giá", size=17, color=MUTED)
    caps(s, 616, 176, 300, "GIÁ")
    s.text(616, 198, 600, 24, "Tỷ lệ thắng theo cường độ cạnh tranh (%)", size=17, color=INK2)
    s.chart(616, 232, 600, 250, dict(
        dir="v", cats=["Thấp", "Trung bình", "Cao"],
        series=[dict(name="Tỷ lệ thắng", values=[7494, 6284, 5284], color=G25, colors=[G25, G25, RED])],
        fmt='0","00', lab=lambda v: fx(v, 2), vmin=0, vmax=7494, plot=(20, 34, 560, 180), gap=170,
        cat_font=16, val_font=16, alt="Tỷ lệ thắng theo cường độ cạnh tranh: thấp 74,94%, trung bình 62,84%, cao 52,84%"))
    s.text(616, 500, 280, 58, "−22,10", size=50, bold=True, color=RED, lh=1.1)
    s.text(616, 560, 280, 22, "điểm % tỷ lệ thắng", size=16, color=MUTED)
    s.text(916, 500, 280, 58, "0,35", size=50, bold=True, color=NAVY, lh=1.1)
    s.text(916, 560, 300, 22, "điểm % thay đổi của markup", size=16, color=MUTED)
    S.append(s)

    # ---------------------------------------------------------------- 4 câu hỏi nghiên cứu
    s = Slide("content", title="Ba bài toán nối tiếp và hai giả thuyết kiểm định", kicker="Câu hỏi nghiên cứu",
              notes=notes[3])
    bts = [("BT1", "Thời gian xử lý", "Biến động thời gian nằm ở khâu nào, vì sao?", "→ Thời gian dự báo"),
           ("BT2", "Xác suất thắng", "Yếu tố nào quyết định thắng hay thua?", "→ P(thắng) đã hiệu chuẩn"),
           ("BT3", "Giá chào", "Giá nào cho lợi nhuận kỳ vọng cao nhất?", "→ Chính sách giá")]
    for i, (code, name, q, out) in enumerate(bts):
        x = M + i * 408
        card(s, x, 146, 336, 250)
        s.text(x + 28, 172, 290, 30, [R(code, color=RED), R("  " + name, color=NAVY)], size=23, bold=True)
        s.text(x + 28, 218, 280, 84, q, size=19)
        s.text(x + 28, 344, 280, 26, out, size=17, italic=True, color=MUTED)
        if i < 2:
            s.line(x + 350, 271, x + 394, 271, color=G40, wpx=2, arrow=True)
    card(s, M, 428, CW, 160, fill=NAVY)
    s.text(M + 32, 428, CW - 64, 160, [
        [R("H1", bold=True, color=YEL), R("  Giá cân bằng Nash cho lợi nhuận cao hơn định giá best-response.")],
        [R("H2", bold=True, color=YEL), R("  Cộng giá bóng năng lực (capacity shadow price) vào giá chào vừa tăng lợi nhuận vừa giảm trễ hạn.")],
    ], size=20, color=WHITE, va="m", pa=16)
    S.append(s)

    # ---------------------------------------------------------------- 5 phương pháp
    s = Slide("content", title="Hai trục phương pháp trên dữ liệu hai cấp", kicker="Phương pháp và dữ liệu",
              notes=notes[4])
    card(s, M, 146, 520, 300)
    caps(s, M + 28, 172, 470, "TRỤC 1 · CRISP-DM", color=RED)
    s.text(M + 28, 204, 466, 170, [
        [R("BT1", bold=True, color=NAVY), R("  Hồi quy tuyến tính theo khâu, chẩn đoán giả định, sai số vững HC3")],
        [R("BT2", bold=True, color=NAVY), R("  Logistic sáu nhóm biến, hiệu chuẩn, XGBoost đối chứng")],
    ], size=18, pa=14)
    s.text(M + 28, 400, 466, 24, "→ thời gian dự báo, P(thắng)", size=17, italic=True, color=MUTED)
    s.line(M + 530, 296, M + 558, 296, color=G40, wpx=2, arrow=True)
    card(s, 632, 146, 584, 300)
    caps(s, 660, 172, 530, "TRỤC 2 · VẬN TRÙ HỌC, KINH TẾ LƯỢNG", color=RED)
    s.text(660, 204, 530, 28, [R("BT3", bold=True, color=NAVY), R("  max (p − c) · P(thắng | p, x)")], size=18)
    s.text(660, 246, 530, 150, [
        [R("Kiểm định H1, H2 có nhánh giả dược (placebo)")],
        [R("Mô phỏng phát lại 1.500 hồ sơ thực")],
        [R("Thiết kế A/B ba nhánh")],
    ], size=18, bullet=True, pa=8)
    for i, (t1, t2) in enumerate([("ERP · CRM · Sourcing", "dữ liệu cấp hồ sơ và cấp dòng hàng"),
                                  ("7.519 dòng / 1.475 hồ sơ", "sau làm sạch, khuyết dưới 5%"),
                                  ("Tách 80/20 theo hồ sơ", "6.153 / 1.366 dòng, chống rò rỉ")]):
        x = M + i * 400
        s.rect(x, 482, 352, 1, HAIR)
        s.text(x, 498, 352, 30, t1, size=23, bold=True, color=NAVY)
        s.text(x, 532, 352, 24, t2, size=17, color=MUTED)
    S.append(s)

    # ---------------------------------------------------------------- 6 BT1
    s = Slide("content", title="Biến động thời gian đến từ độ phức tạp chung của hồ sơ",
              kicker="Kết quả · BT1 thời gian xử lý", notes=notes[5])
    s.text(M, 146, 600, 24, "Hệ số biến thiên (CV) theo khâu", size=17, color=INK2)
    s.chart(M, 180, 600, 300, dict(
        dir="h", cats=["Sales", "Pricing", "Supply Chain", "WBS"],
        series=[dict(name="CV", values=[760, 521, 498, 478], color=G25, colors=[RED, G25, G25, G25])],
        fmt='0","000', lab=lambda v: fx(v, 3), vmin=0, vmax=900, plot=(124, 6, 410, 288), gap=110,
        cat_font=17, val_font=17, alt="Hệ số biến thiên theo khâu: Sales 0,760; Pricing 0,521; Supply Chain 0,498; WBS 0,478"))
    s.text(M, 500, 600, 48, "Sales khác biệt có ý nghĩa (bootstrap 2.000 lần); ba khâu còn lại tương đồng",
           size=16, italic=True, color=MUTED)
    for i, (big, desc) in enumerate([("47,4%", "phương sai tổng là hiệp phương sai giữa các khâu"),
                                     ("0,619 ngày", "thêm mỗi lần làm rõ bản vẽ tại Pricing; biến mạnh nhất ở cả bốn khâu"),
                                     ("0,84 ngày", "MAE ngoài lớp. Breusch-Pagan p = 0,609: giữ thang gốc + HC3, bỏ log")]):
        y = 146 + i * 148
        card(s, 704, y, 512, 132)
        s.text(732, y + 18, 456, 48, big, size=40, bold=True, color=NAVY, lh=1.15)
        s.text(732, y + 70, 456, 48, desc, size=17, color=INK2)
    S.append(s)

    # ---------------------------------------------------------------- 7 BT2
    s = Slide("content", title="Giá quan trọng nhất, nhưng yếu tố phi giá cũng đủ dự báo",
              kicker="Kết quả · BT2 xác suất thắng", notes=notes[6])
    s.text(M, 146, 720, 24, "Hệ số logistic chuẩn hóa (mỗi 1 độ lệch chuẩn), p < 0,01", size=17, color=INK2)
    coef = [("Giá so với kỳ vọng của khách", 838), ("Chất lượng nhà cung cấp", 410), ("Tồn kho cam kết giao", 285),
            ("Chứng nhận PPAP", 285), ("Khách hàng hiện hữu", 240), ("Phân hạng khách hàng", 143),
            ("Nhà cung cấp trong nước", 116), ("Thời gian dự báo (BT1)", -93), ("Cường độ cạnh tranh", -133),
            ("Độ sâu hàng đợi Pricing", -222)]
    s.chart(M, 178, 720, 440, dict(
        dir="h", cats=[c for c, _ in coef],
        series=[dict(name="Hệ số", values=[v for _, v in coef], color=BLUE,
                     colors=[BLUE if v > 0 else RED for _, v in coef])],
        fmt='"+"0","000;"−"0","000', lab=lambda v: fx(v, 3, plus=True), vmin=-400, vmax=950,
        plot=(236, 4, 424, 432), gap=70, cat_font=15, val_font=15,
        alt="Hệ số logistic chuẩn hóa: " + "; ".join(f"{c} {fx(v, 3, plus=True)}" for c, v in coef)))
    card(s, 816, 146, 400, 196, fill=NAVY)
    s.text(848, 166, 340, 78, "0,781", size=68, bold=True, color=YEL, lh=1.1)
    s.text(848, 248, 340, 24, "AUC ngoài mẫu", size=18, bold=True, color=WHITE)
    s.text(848, 276, 340, 48, "KTC 95% [0,758; 0,805] · Brier 0,181", size=16, color=SOFT)
    card(s, 816, 362, 400, 140)
    s.text(848, 382, 340, 56, "0,719", size=48, bold=True, color=NAVY, lh=1.1)
    s.text(848, 442, 340, 24, "AUC khi bỏ toàn bộ biến giá", size=17, color=INK2)
    s.text(816, 526, 400, 72, "Hệ số hàng đợi và thời gian là liên hệ có điều kiện trên dữ liệu quan sát, chưa phải nhân quả.",
           size=16, italic=True, color=MUTED)
    S.append(s)

    # ---------------------------------------------------------------- 8 BT3
    s = Slide("content", title="Định giá theo xác suất thắng: +13,91% lợi nhuận kỳ vọng",
              kicker="Kết quả · BT3 giá chào", notes=notes[7])
    card(s, M, 146, CW, 62, r=12)
    s.text(M + 28, 146, CW - 56, 62, [R("E[π](p) = (p − c) · P(thắng | p, x)", font="serif", size=25, color=INK),
                                      R("     p giới hạn trong dải giá lịch sử P5-P95 · tập kiểm tra 1.366 dòng",
                                        size=16, color=MUTED)], va="m")
    s.text(M, 234, 700, 24, "Uplift lợi nhuận kỳ vọng so với giá lịch sử (%)", size=17, color=INK2)
    up = [("Cost-plus (markup trung vị)", 27), ("Nash A · kẹp 85%", 406), ("Nash C · kẹp 32%", 1045), ("CBPO · kẹp 36%", 1391)]
    s.chart(M, 266, 700, 300, dict(
        dir="h", cats=[c for c, _ in up],
        series=[dict(name="Uplift", values=[v for _, v in up], color=G25, colors=[G25, G25, G25, BLUE])],
        fmt='"+"0","00"%"', lab=lambda v: fx(v, 2, plus=True, pct=True), vmin=0, vmax=1500,
        plot=(236, 4, 384, 292), gap=130, cat_font=16, val_font=16,
        alt="Uplift so với giá lịch sử: " + "; ".join(f"{c} {fx(v, 2, plus=True, pct=True)}" for c, v in up)))
    s.text(M, 580, 700, 24, "Nash B: −29,90%, kẹp 100%, nằm ngoài thang", size=16, italic=True, color=MUTED)
    card(s, 808, 234, 408, 172, fill=NAVY)
    s.text(840, 256, 350, 58, "[9,05; 18,99]", size=46, bold=True, color=YEL, lh=1.1)
    s.text(840, 322, 350, 52, "KTC 95% theo hồ sơ, bootstrap 2.000 lần", size=17, color=WHITE)
    card(s, 808, 426, 408, 172)
    s.text(840, 448, 350, 58, "+11,74%", size=46, bold=True, color=NAVY, lh=1.1)
    s.text(840, 514, 350, 52, "so với kỳ vọng của chính mô hình tại giá lịch sử", size=17, color=INK2)
    S.append(s)

    # ---------------------------------------------------------------- 9 H1, H2
    s = Slide("content", title="Cả hai giả thuyết bị bác bỏ, và lý do chỉ ra hướng đi",
              kicker="Kết quả · kiểm định H1, H2", notes=notes[8])
    card(s, M, 146, 560, 336)
    s.text(M + 28, 170, 380, 30, "H1 · Giá cân bằng tốt hơn?", size=22, bold=True, color=NAVY)
    pill(s, M + 412, 168, 120, 32, "BÁC BỎ", RED)
    s.text(M + 28, 208, 500, 22, "Độ dốc log-log của biên giá theo số đối thủ", size=16, color=MUTED)
    for i, (lab, val) in enumerate([("Giá lịch sử", "−0,003"), ("Giá tối ưu (CBPO)", "−0,37"), ("Lý thuyết cân bằng", "−1")]):
        y = 246 + i * 46
        s.text(M + 28, y, 360, 28, lab, size=19)
        s.text(M + 388, y, 144, 28, val, size=19, bold=True, align="r")
        s.rect(M + 28, y + 38, 504, 1, HAIR)
    s.text(M + 28, 410, 504, 48, "Nash C thấp hơn CBPO 3,46 điểm % [−4,30; −2,72]", size=16, italic=True, color=MUTED)
    card(s, 656, 146, 560, 336)
    s.text(684, 170, 380, 30, "H2 · Cộng giá bóng vào giá?", size=22, bold=True, color=NAVY)
    pill(s, 1068, 168, 120, 32, "BÁC BỎ", RED)
    s.text(684, 208, 500, 22, "So với nhánh giả dược nâng giá đồng loạt", size=16, color=MUTED)
    s.text(684, 244, 500, 84, [R("−0,18", size=68, bold=True, color=RED), R("  điểm %", size=21, color=INK2)], lh=1.1)
    s.text(684, 336, 500, 26, "KTC 95% [−0,27; −0,11]", size=19)
    s.text(684, 410, 504, 48, "Tỷ lệ trễ giữ nguyên 37,67% ở cả hai nhánh", size=16, italic=True, color=MUTED)
    card(s, M, 506, CW, 96, fill=NAVY)
    s.text(M + 32, 506, CW - 64, 96, [R("Giá được quyết định khi hồ sơ đã nằm trong hàng đợi. ", color=WHITE),
                                      R("Giá bóng phải dùng sớm hơn: để xếp thứ tự xử lý.", bold=True, color=YEL)],
           size=21, va="m")
    S.append(s)

    # ---------------------------------------------------------------- 10 mô phỏng
    s = Slide("content", title="Giá bóng tạo giá trị khi dùng để xếp thứ tự hồ sơ",
              kicker="Kết quả · mô phỏng liên kỳ", notes=notes[9])
    s.text(M, 146, 760, 24, "Chênh lợi nhuận ròng sau chi phí trễ (điểm %) · 200 lần lặp", size=17, color=INK2)
    s.rect(M, 184, 14, 14, BLUE, r=3)
    s.text(M + 22, 181, 160, 20, "C1 thận trọng", size=16, color=INK2)
    s.rect(M + 176, 184, 14, 14, CYAN, r=3)
    s.text(M + 198, 181, 160, 20, "C2 lạc quan", size=16, color=INK2)
    s.chart(M, 212, 760, 336, dict(
        dir="v", cats=["Đồng bộ (P4) so với giả dược", "Chỉ phân luồng G2", "Chỉ giá bóng trong giá"],
        series=[dict(name="C1 thận trọng", values=[191, 240, -41], color=BLUE),
                dict(name="C2 lạc quan", values=[656, 710, -41], color=CYAN)],
        fmt='"+"0","00;"−"0","00', lab=lambda v: fx(v, 2, plus=True), vmin=-150, vmax=760,
        plot=(0, 30, 760, 266), gap=150, overlap=-6, cat_font=16, val_font=16,
        alt="Chênh lợi nhuận ròng, C1 và C2: đồng bộ P4 +1,91 và +6,56; chỉ phân luồng G2 +2,40 và +7,10; chỉ giá bóng trong giá −0,41 và −0,41"))
    s.text(M, 566, 760, 24, "Phát lại 1.500 hồ sơ thực; hai kịch bản hiệu chỉnh hàng đợi C1, C2",
           size=16, italic=True, color=MUTED)
    card(s, 864, 146, 352, 262, fill=NAVY)
    caps(s, 896, 172, 300, "TỶ LỆ TRỄ CAM KẾT", color=SOFT)
    s.text(896, 200, 300, 32, "37,67%  →", size=26, color=SOFT)
    s.text(896, 236, 300, 96, "32,2%", size=86, bold=True, color=YEL, lh=1.1)
    s.text(896, 340, 300, 24, "C2; kịch bản C1: 36,0%", size=17, color=WHITE)
    s.text(864, 432, 352, 28, "Dương ở 200/200 lần lặp.", size=20, bold=True, color=NAVY)
    s.text(864, 464, 352, 52, "Kết quả mô phỏng, cần thử nghiệm A/B để xác nhận.", size=17, italic=True, color=MUTED)
    S.append(s)

    # ---------------------------------------------------------------- 11 đối chiếu mục tiêu
    s = Slide("content", title="Ba mục tiêu đạt, hai mục tiêu đạt có điều kiện", kicker="Đối chiếu mục tiêu",
              notes=notes[10])
    rows = [("MT1", "Dự báo thời gian, tìm khâu gây biến động", "MAE 0,84 ngày; Sales CV 0,760; 47,4% hiệp phương sai", "ĐẠT", GREEN, WHITE),
            ("MT2", "Xác suất thắng có hiệu chuẩn", "AUC 0,781 ≥ 0,70; Brier 0,181; hệ số đúng dấu", "ĐẠT", GREEN, WHITE),
            ("MT3", "Tối ưu giá, kiểm định H1", "+13,91% [9,05; 18,99]; H1 bị bác bỏ", "ĐẠT PHẦN GIÁ", YEL, INK),
            ("MT4", "Giá bóng năng lực, kiểm định H2", "Trong giá −0,18 điểm; phân luồng +1,91 đến +6,56 (mô phỏng)", "TÁCH ĐÔI", YEL, INK),
            ("MT5", "Phương án thử nghiệm A/B", "Ba nhánh, 382 hồ sơ/nhánh, 7,5 tháng", "ĐẠT · THIẾT KẾ", GREEN, WHITE)]
    for i, (code, name, det, tag, tfill, tcol) in enumerate(rows):
        y = 146 + i * 96
        card(s, M, y, CW, 84, r=12)
        s.text(M + 28, y, 72, 84, code, size=22, bold=True, color=RED, va="m")
        s.text(M + 112, y, 336, 84, name, size=19, bold=True, color=NAVY, va="m")
        s.text(M + 468, y, 440, 84, det, size=17, color=INK2, va="m")
        pill(s, M + CW - 220, y + 24, 196, 36, tag, tfill, tcol)
    S.append(s)

    # ---------------------------------------------------------------- 12 kiến nghị
    s = Slide("content", title="Bốn việc theo dòng chảy của hồ sơ", kicker="Kiến nghị", notes=notes[11])
    recs = [("Giảm làm rõ bản vẽ", "Chuẩn hóa yêu cầu kỹ thuật lúc tiếp nhận để cắt chính khối lượng việc."),
            ("Bộ lọc phân luồng tại Sales-WBS", "Xếp thứ tự theo giá bóng (quy tắc G2), chưa từ chối hồ sơ."),
            ("Không dùng giá để điều tiết hàng đợi", "Bỏ mọi công thức giá có gắn hệ số hàng đợi."),
            ("Định giá theo xác suất thắng", "Áp cho hồ sơ đã xếp lịch; đặc tả C làm điểm neo khi có từ 3 đối thủ.")]
    for i, (hd, bd) in enumerate(recs):
        x, y = M + (i % 2) * 592, 146 + (i // 2) * 186
        card(s, x, y, 560, 166)
        s.oval(x + 28, y + 28, 44, RED, label=(str(i + 1), dict(size=20, bold=True, color=WHITE, align="c")))
        s.text(x + 92, y + 32, 440, 30, hd, size=22, bold=True, color=NAVY)
        s.text(x + 92, y + 70, 440, 76, bd, size=18, color=INK2)
    card(s, M, 528, CW, 84, fill=NAVY)
    s.text(M + 32, 528, CW - 64, 84, [R("Cần đo ngay", bold=True, color=YEL),
                                      R("  chi phí thực của một lần trễ (hòa vốn ≈ 149 USD) và độ nhạy thời gian của khách hàng",
                                        color=WHITE)], size=20, va="m")
    S.append(s)

    # ---------------------------------------------------------------- 13 kế hoạch
    s = Slide("content", title="Lộ trình khoảng 15 tháng, có nhánh đối chứng", kicker="Kế hoạch thực hiện",
              notes=notes[12])
    x0, x1 = M, W - M
    px = (x1 - x0) / 15.6

    def tx(m):
        return x0 + m * px
    for m in (0, 3, 6, 9, 12, 15):
        s.text(round(tx(m)) - 30, 156, 60, 18, f"T{m}", size=14, color=MUTED, align="c")
        s.rect(round(tx(m)), 182, 1, 12, G25)
    s.rect(x0, 194, x1 - x0, 1, G25)
    for a, b, col in [(0, 1, G25), (1, 3, NAVY), (3, 15.3, CYAN)]:
        s.rect(round(tx(a)) + (0 if a == 0 else 2), 216, round(tx(b) - tx(a)) - (0 if a == 0 else 2), 44, col, r=8)
    for m in (10.5, 15.3):
        s.oval(round(tx(m)) - 11, 227, 22, WHITE, line=(NAVY, 3))
    phases = [(M, G25, "GĐ1 · Chuẩn bị", "1 tháng", "Xác nhận dữ liệu, đăng ký trước chỉ tiêu"),
              (M + 260, NAVY, "GĐ2 · Thí điểm", "2 tháng", "Bộ lọc G2, giảm làm rõ bản vẽ, đo chi phí trễ"),
              (M + 540, CYAN, "GĐ3 · A/B ba nhánh", "7,5 → 12,3 tháng", "Hiện trạng · định giá mới · giả dược")]
    for x, col, hd, dur, bd in phases:
        s.rect(x, 292, 220, 4, col, name="Màu giai đoạn")
        s.text(x, 308, 250, 26, hd, size=20, bold=True, color=NAVY)
        s.text(x, 336, 250, 26, dur, size=19, bold=True, color=BLUE)
        s.text(x, 366, 250, 50, bd, size=17, color=INK2)
    s.text(M + 800, 308, 352, 74, "Mốc kết luận tính từ đầu GĐ3: tháng 7,5 về lợi nhuận, tháng 12,3 về tỷ lệ thắng (không giảm quá 5 điểm)",
           size=16, italic=True, color=MUTED)
    card(s, M, 462, CW, 88, r=12)
    s.text(M + 28, 462, CW - 56, 88, [R("GĐ4 · Triển khai nhánh thắng", bold=True, color=NAVY),
                                      R("  huấn luyện lại định kỳ; chỉ bật chế độ từ chối khi chi phí trễ thực vượt ≈ 149 USD",
                                        color=INK2)], size=18, va="m")
    S.append(s)

    # ---------------------------------------------------------------- 14 giới hạn
    s = Slide("content", title="Bốn giới hạn quyết định phạm vi của kết luận", kicker="Giới hạn", notes=notes[13])
    lims = [("Một doanh nghiệp, 299 ngày", "Dữ liệu ẩn danh có tiêm nhiễu: kết luận định tính bền hơn từng con số."),
            ("Không thấy giá đối thủ", "Số đối thủ hiệu dụng là hiệu chỉnh, chưa phải nhận dạng."),
            ("Chưa phải quan hệ nhân quả", "Hệ số hàng đợi, thời gian là liên hệ có điều kiện; mô phỏng có thể đánh giá cao phân luồng."),
            ("Mô phỏng một tầng", "C1 và C2 là một khoảng định hướng, không phải dự báo điểm.")]
    for i, (hd, bd) in enumerate(lims):
        x, y = M + (i % 2) * 592, 146 + (i // 2) * 186
        card(s, x, y, 560, 166)
        s.oval(x + 28, y + 28, 44, MUTED, label=(str(i + 1), dict(size=20, bold=True, color=WHITE, align="c")))
        s.text(x + 92, y + 32, 440, 30, hd, size=22, bold=True, color=NAVY)
        s.text(x + 92, y + 70, 440, 76, bd, size=18, color=INK2)
    s.text(M, 540, CW, 56, [R("Hướng tiếp theo", bold=True, color=RED),
                            R("  ngẫu nhiên hóa thứ tự xử lý để đo độ nhạy thời gian · đấu giá chấm điểm (Che, 1993) · tối ưu giá cấp hồ sơ",
                              color=INK2)], size=18)
    S.append(s)

    # ---------------------------------------------------------------- 15 kết luận
    s = Slide("content", title="Giá điều khiển biên lợi nhuận. Thứ tự xử lý điều khiển năng lực.",
              kicker="Kết luận", notes=notes[14], head_title=False)
    s.text(M, 158, CW, 130, [[R("Giá điều khiển biên lợi nhuận.", color=NAVY)],
                             [R("Thứ tự xử lý điều khiển năng lực.", color=RED)]],
           title=True, size=50, bold=True, lh=1.18)
    s.text(M, 304, CW, 32, "Hai đòn bẩy cần chạy đồng bộ, không thay thế nhau.", size=24, italic=True, color=INK2)
    for i, (lab, txt) in enumerate([("THỰC TIỄN", "Khung định giá theo xác suất thắng, bộ lọc phân luồng theo giá bóng, thiết kế A/B ba nhánh"),
                                    ("HỌC THUẬT", "Ranh giới áp dụng của cân bằng thuần giá trên danh mục B2B dị chất"),
                                    ("PHƯƠNG PHÁP", "Giả thuyết đặt trước, tách tập theo hồ sơ, nhánh giả dược, mã nguồn tái lập")]):
        x = M + i * 400
        s.rect(x, 404, 352, 2, NAVY)
        caps(s, x, 424, 352, lab, color=RED, size=13)
        s.text(x, 450, 352, 110, txt, size=19)
    S.append(s)

    # ---------------------------------------------------------------- 16 cảm ơn
    s = Slide("end", title="Xin cảm ơn Quý Thầy Cô", notes=notes[15], bg=NAVY)
    s.rect(M, 56, 60, 60, WHITE, r=12)
    s.image(M + 6, 62, 48, 48, "logo", "Logo Trường Đại học Bách Khoa")
    s.text(M + 80, 64, 700, 22, "TRƯỜNG ĐẠI HỌC BÁCH KHOA - ĐHQG-HCM", size=16, bold=True, color=WHITE)
    s.text(M + 80, 88, 700, 22, "Khoa Quản lý Công nghiệp", size=16, color=SOFT)
    s.text(M, 262, CW, 80, s.title, title=True, size=64, bold=True, color=WHITE, lh=1.15)
    s.text(M, 356, CW, 34, "Em rất mong nhận được câu hỏi và góp ý của Hội đồng.", size=26, color=SOFT)
    s.rect(M, 584, CW, 1, "4B3C93")
    s.text(M, 604, CW, 24, "Chu Thái Nguyên · 2470590  ·  GVHD: TS. Nguyễn Vạng Phúc Nguyên", size=18, color=SOFT)
    S.append(s)

    # ---------------------------------------------------------------- 17 D1
    s = Slide("backup", title="Hai đặc tả suy biến, một đặc tả phục hồi", kicker="Dự phòng · D1 ba đặc tả cân bằng",
              notes=notes[16])
    s.text(M, 146, CW, 40, [R("β*(c) = c + (c̄ − c) / N", font="serif", size=25),
                            R("     nghiệm dạng đóng, chi phí phân phối đều (Krishna, 2009), áp cho từng dòng hàng",
                              size=16, color=MUTED)], va="m")
    s.table(M, 206, [130, 556, 150, 150, 166], [
        ["Đặc tả", "Cận trên chi phí c̄", "Uplift", "Kẹp biên", "Đọc"],
        ["Nash A", "Miền tuyệt đối chung cho mọi mặt hàng", "+4,06%", "85,4%", "Suy biến"],
        ["Nash B", "Miền tỷ lệ theo biến thiên giá mục tiêu", "−29,90%", "100%", "Suy biến"],
        ["Nash C", "Cận dự trữ cấp dòng hàng (Sourcing), N thực tế (CRM)", "+10,45%", "32,4%", "Phục hồi"],
        ["CBPO", "Tham chiếu: định giá theo xác suất thắng", "+13,91%", "36,4%", "Tốt nhất"],
    ], align=["l", "l", "r", "r", "l"], size=16)
    s.text(M, 464, CW, 56, "Độ dốc ≈ −1 của đặc tả C là đồng nhất thức theo định nghĩa, nên không dùng làm bằng chứng cho H1. "
                           "Ở N = 2, đặc tả C chạm biên trên 99%: chỉ dùng làm neo khi có từ 3 đối thủ.",
           size=16, italic=True, color=MUTED)
    S.append(s)

    # ---------------------------------------------------------------- 18 D2
    s = Slide("backup", title="Xác suất dự báo bám sát tỷ lệ thắng thực tế", kicker="Dự phòng · D2 hiệu chuẩn và ROC",
              notes=notes[17])
    s.image(M, 138, CW, 434, "fig44", "Hình 4.4: (A) đường cong hiệu chuẩn trên tập kiểm tra; (B) đường cong ROC ngoài mẫu, AUC 0,781")
    s.text(M, 588, CW, 24, "Hình 4.4 · tập kiểm tra 1.366 dòng hàng · AUC 0,781 [0,758; 0,805], Brier 0,181 · XGBoost đối chứng AUC 0,784",
           size=16, italic=True, color=MUTED)
    S.append(s)

    # ---------------------------------------------------------------- 19 D3
    s = Slide("backup", title="Quy tắc G2 dương ở cả 30 ô của mặt phẳng chuyển pha",
              kicker="Dự phòng · D3 mặt phẳng chuyển pha", notes=notes[18])
    s.image(M, 138, CW, 348, "fig55", "Hình 5.5: mặt phẳng chuyển pha theo độ nhạy thời gian k và chi phí vi phạm π_SLA")
    s.text(M, 506, CW, 84, [
        [R("Trục: ", bold=True), R("hệ số nhân k cho độ nhạy thời gian (0 đến 3) × chi phí một lần trễ π_SLA (0,5 đến 5 lần biên).")],
        [R("Đọc: ", bold=True), R("G2 vượt giả dược ở 30/30 ô; biến thể G1 đổi dấu ở 15/30 ô, nên quy tắc phải tính đến hạn chót.")],
    ], size=18, pa=8)
    S.append(s)

    # ---------------------------------------------------------------- 20 D4
    s = Slide("backup", title="Thời gian chạy bị ràng buộc bởi chỉ tiêu bảo vệ tỷ lệ thắng",
              kicker="Dự phòng · D4 cỡ mẫu thử nghiệm A/B", notes=notes[19])
    for i, (val, lab) in enumerate([("0,200", "ICC lợi nhuận"), ("1,818", "hiệu ứng thiết kế"),
                                    ("5,10", "dòng hàng mỗi hồ sơ"), ("152,5", "hồ sơ mỗi tháng")]):
        x = M + i * 300
        s.text(x, 144, 260, 54, val, size=46, bold=True, color=NAVY, lh=1.1)
        s.text(x, 200, 260, 22, lab, size=16, color=MUTED)
    s.table(M, 248, [452, 200, 150, 200, 150], [
        ["Chỉ tiêu, hiệu ứng cần phát hiện", "2 nhánh: hồ sơ", "Tháng", "3 nhánh: hồ sơ", "Tháng"],
        ["Lợi nhuận, uplift 14% (mức CBPO)", "316", "4,1", "382", "7,5"],
        ["Lợi nhuận, uplift 5%", "2.476", "32,5", "2.998", "59,0"],
        ["Tỷ lệ thắng không giảm quá 5 điểm %", "516", "6,8", "625", "12,3"],
        ["Tỷ lệ thắng không giảm quá 3 điểm %", "1.434", "18,8", "1.737", "34,2"],
    ], align=["l", "r", "r", "r", "r"], size=16)
    s.text(M, 500, CW, 24, "α = 0,05 (Bonferroni α/2 cho ba nhánh), công suất 0,80 · ngẫu nhiên hóa theo hồ sơ · Bảng 5.13",
           size=16, italic=True, color=MUTED)
    S.append(s)

    # ---------------------------------------------------------------- 21 D5
    s = Slide("backup", title="Đủ để xếp thứ tự, chưa đủ để từ chối hồ sơ", kicker="Dự phòng · D5 độ lớn của giá bóng",
              notes=notes[20])
    s.table(M, 146, [520, 260, 372], [
        ["Đại lượng", "Giá trị", "Ghi chú"],
        ["Lợi nhuận kỳ vọng trung vị mỗi hồ sơ", "81.9 USD", "Theo CBPO, tập kiểm tra"],
        ["Giá bóng mỗi hồ sơ tại hàng đợi trung vị (Q = 9)", "9.65 USD", "11,8% lợi nhuận trung vị"],
        ["Hồ sơ có lợi nhuận dưới giá bóng", "9 / 295 = 3,1%", "Ứng viên từ chối"],
        ["Phần lợi nhuận / khối lượng của nhóm đó", "0,27% / 0,81%", "Từ chối gần như không giải phóng năng lực"],
        ["Chi phí trễ hòa vốn", "149 USD", "≈ 4,2 lần biên; cần số liệu kế toán"],
    ], rh=50, align=["l", "l", "l"], size=16)
    card(s, M, 474, CW, 80, fill=NAVY, r=14)
    s.text(M + 32, 474, CW - 64, 80, "Bộ lọc chạy ở chế độ xếp thứ tự. Chỉ cân nhắc chế độ từ chối khi đo được chi phí thực của một lần trễ.",
           size=19, color=WHITE, va="m")
    S.append(s)

    # chrome: đánh số 14 trang nội dung (2-15) và 5 trang dự phòng
    content = [s for s in S if s.kind == "content"]
    backup = [s for s in S if s.kind == "backup"]
    for i, s in enumerate(content, 1):
        chrome(s, i, len(content))
    for i, s in enumerate(backup, 1):
        chrome(s, i, len(backup), backup=True)
    return S


# ================================================================ đọc nguồn v3.6
def load_source():
    z = zipfile.ZipFile(SRC)
    imgs = {"logo": z.read("ppt/media/image-1-1.png"),
            "fig44": z.read("ppt/media/image-18-1.png"),
            "fig55": z.read("ppt/media/image-19-1.png")}
    prs = Presentation(str(SRC))
    notes = [sl.notes_slide.notes_text_frame.text if sl.has_notes_slide else "" for sl in prs.slides]
    assert len(notes) == 21, len(notes)
    old = ("[~55 giây] Doanh nghiệp trong đề tài phân phối vật tư liên kết và vật tư bảo trì cho khách hàng công nghiệp. "
           "Mỗi yêu cầu báo giá, hay RFQ, đi qua bốn khâu: Sales tiếp nhận, WBS phân rã kỹ thuật, Pricing tính giá và "
           "Supply Chain kiểm tra nguồn cung.")
    new = ("[~60 giây] Doanh nghiệp trong đề tài phân phối vật tư liên kết và vật tư bảo trì cho khách hàng công nghiệp. "
           "Mỗi yêu cầu báo giá, hay RFQ, đi qua bốn khâu: Sales tiếp nhận, WBS phân rã kỹ thuật, Supply Chain kiểm tra "
           "nguồn cung và Pricing tính giá. Hai khâu sau có thể đổi thứ tự cho nhau: khi hàng có sẵn tồn kho, Pricing ra "
           "giá ngay, còn Supply Chain làm thủ tục nhập hàng hoặc xuất kho tương ứng, kể cả hàng đã mua nhưng ký gửi tại "
           "kho nhà cung cấp.")
    assert notes[1].startswith(old), notes[1][:200]
    notes[1] = new + notes[1][len(old):]
    return imgs, notes


# ================================================================ xuất PPTX
def E(px):
    return Emu(int(round(px * EMU_PX)))


def RGB(h):
    return RGBColor.from_string(h)


def set_run(r, st):
    f = r.font
    f.size = Pt(st["size"] * 0.75)
    f.bold = st["bold"]
    f.italic = st["italic"]
    f.color.rgb = RGB(st["color"])
    face = "Cambria" if st["font"] == "serif" else "Calibri"
    f.name = face
    rPr = r._r.get_or_add_rPr()
    rPr.set("lang", "vi-VN")
    if st["ls"]:
        rPr.set("spc", str(int(round(st["ls"] * 0.75 * 100))))
    for tag in ("a:ea", "a:cs"):
        el = rPr.find(qn(tag))
        if el is None:
            el = etree.SubElement(rPr, qn(tag))
        el.set("typeface", face)


ALIGN = {"l": PP_ALIGN.LEFT, "c": PP_ALIGN.CENTER, "r": PP_ALIGN.RIGHT}
ANCHOR = {"t": MSO_ANCHOR.TOP, "m": MSO_ANCHOR.MIDDLE, "b": MSO_ANCHOR.BOTTOM}


def fill_frame(tf, paras, el_st):
    tf.word_wrap = True
    tf.auto_size = MSO_AUTO_SIZE.NONE
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    base = style_of(el_st, {})
    tf.vertical_anchor = ANCHOR[base["va"]]
    for i, para in enumerate(paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = ALIGN[base["align"]]
        p.line_spacing = round(base["lh"] / LH, 3)
        if base["pa"] and i < len(paras) - 1:
            p.space_after = Pt(base["pa"] * 0.75)
        if base["bullet"]:
            pPr = p._p.get_or_add_pPr()
            pPr.set("marL", str(E(24)))
            pPr.set("indent", str(-E(20)))
            bf = etree.SubElement(pPr, qn("a:buFont"))
            bf.set("typeface", "Arial")
            bc = etree.SubElement(pPr, qn("a:buChar"))
            bc.set("char", "•")
        for text, rst in para:
            r = p.add_run()
            r.text = text
            set_run(r, style_of(el_st, rst))


def no_line(shape):
    shape.line.fill.background()


def strip_style(shape):
    """Bỏ <p:style> mặc định của python-pptx: hình phẳng, không kế thừa bóng đổ của theme."""
    st = shape._element.find(qn("p:style"))
    if st is not None:
        shape._element.remove(st)


def pptx_rect(slide, el, shape_type=None):
    kind = shape_type or (MSO_SHAPE.ROUNDED_RECTANGLE if el.get("r") else MSO_SHAPE.RECTANGLE)
    shp = slide.shapes.add_shape(kind, E(el["x"]), E(el["y"]), E(el["w"]), E(el["h"]))
    if kind == MSO_SHAPE.ROUNDED_RECTANGLE:
        shp.adjustments[0] = min(0.5, el["r"] / min(el["w"], el["h"]))
    shp.fill.solid()
    shp.fill.fore_color.rgb = RGB(el["fill"])
    if el.get("line"):
        shp.line.color.rgb = RGB(el["line"][0])
        shp.line.width = E(el["line"][1])
    else:
        no_line(shp)
    shp.shadow.inherit = False
    strip_style(shp)
    if el.get("name"):
        shp.name = el["name"]
    if el.get("label"):
        text, st = el["label"]
        fill_frame(shp.text_frame, [[(text, {})]], dict(st, va="m"))
    return shp


def pptx_line(slide, el):
    c = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, E(el["x1"]), E(el["y1"]), E(el["x2"]), E(el["y2"]))
    c.line.color.rgb = RGB(el["color"])
    c.line.width = E(el["wpx"])
    if el["arrow"]:
        ln = c.line._get_or_add_ln()
        te = etree.SubElement(ln, qn("a:tailEnd"))
        te.set("type", "triangle")
        te.set("w", "med")
        te.set("len", "med")
    strip_style(c)
    c.name = "Mũi tên"


def pptx_chart(slide, el):
    sp = el["spec"]
    horiz = sp["dir"] == "h"
    cd = CategoryChartData(number_format=sp["fmt"])
    cd.categories = sp["cats"]
    for s in sp["series"]:
        cd.add_series(s["name"], s["values"])
    gf = slide.shapes.add_chart(XL_CHART_TYPE.BAR_CLUSTERED if horiz else XL_CHART_TYPE.COLUMN_CLUSTERED,
                                E(el["x"]), E(el["y"]), E(el["w"]), E(el["h"]), cd)
    gf.name = "Biểu đồ"
    gf._element.nvGraphicFramePr.cNvPr.set("descr", sp["alt"])
    ch = gf.chart
    ch.has_legend = False
    ch.has_title = False
    ch.font.size = Pt(sp["cat_font"] * 0.75)
    ch.font.name = "Calibri"
    ch.font.color.rgb = RGB(INK2)
    plot = ch.plots[0]
    plot.gap_width = sp["gap"]
    plot.overlap = sp.get("overlap", 0)
    plot.vary_by_categories = False
    for si, s in enumerate(sp["series"]):
        ser = plot.series[si]
        ser.invert_if_negative = False
        ser.format.fill.solid()
        ser.format.fill.fore_color.rgb = RGB(s["color"])
        no_line(ser.format)
        for pi, col in enumerate(s.get("colors") or []):
            if col != s["color"]:
                pf = ser.points[pi].format
                pf.fill.solid()
                pf.fill.fore_color.rgb = RGB(col)
                no_line(pf)
    plot.has_data_labels = True
    dl = plot.data_labels
    dl.number_format = sp["fmt"]
    dl.number_format_is_linked = False
    dl.position = XL_LABEL_POSITION.OUTSIDE_END
    dl.show_value = True
    dl.font.size = Pt(sp["val_font"] * 0.75)
    dl.font.color.rgb = RGB(INK)
    dl.font.name = "Calibri"
    va = ch.value_axis
    va.minimum_scale = sp["vmin"]
    va.maximum_scale = sp["vmax"]
    va.has_major_gridlines = False
    va.has_minor_gridlines = False
    va.visible = False
    ca = ch.category_axis
    ca.tick_label_position = XL_TICK_LABEL_POSITION.LOW
    ca.major_tick_mark = XL_TICK_MARK.NONE
    ca.minor_tick_mark = XL_TICK_MARK.NONE
    ca.has_major_gridlines = False
    ca.format.line.color.rgb = RGB(G25)
    ca.format.line.width = E(1)
    ca.tick_labels.font.size = Pt(sp["cat_font"] * 0.75)
    ca.tick_labels.font.color.rgb = RGB(INK2)
    ca.tick_labels.font.name = "Calibri"
    if horiz:
        ca.reverse_order = True
    # vùng vẽ đặt tay để khớp bản HTML
    lx, ly, lw, lh = sp["plot"]
    cs = ch._chartSpace
    pa = cs.chart.plotArea
    lay = pa.find(qn("c:layout"))
    if lay is None:
        lay = etree.Element(qn("c:layout"))
        pa.insert(0, lay)
    for c in list(lay):
        lay.remove(c)
    ml = etree.SubElement(lay, qn("c:manualLayout"))
    for tag, val in (("layoutTarget", "inner"), ("xMode", "edge"), ("yMode", "edge"),
                     ("x", lx / el["w"]), ("y", ly / el["h"]), ("w", lw / el["w"]), ("h", lh / el["h"])):
        e = etree.SubElement(ml, qn("c:" + tag))
        e.set("val", f"{val:.5f}" if isinstance(val, float) else str(val))
    # khung biểu đồ không viền, không nền, không bo góc
    if cs.find(qn("c:roundedCorners")) is None:
        rc = etree.Element(qn("c:roundedCorners"))
        rc.set("val", "0")
        d1904 = cs.find(qn("c:date1904"))
        (d1904.addnext(rc) if d1904 is not None else cs.insert(0, rc))
    spPr = etree.Element(qn("c:spPr"))
    etree.SubElement(spPr, qn("a:noFill"))
    ln = etree.SubElement(spPr, qn("a:ln"))
    etree.SubElement(ln, qn("a:noFill"))
    cs.chart.addnext(spPr)


def style_cell(cell, fill, bottom=None):
    tcPr = cell._tc.get_or_add_tcPr()
    for child in list(tcPr):
        tcPr.remove(child)
    for side in ("L", "R", "T", "B"):
        ln = etree.SubElement(tcPr, qn("a:ln" + side))
        spec = bottom if side == "B" else None
        if spec:
            ln.set("w", str(E(spec[1])))
            sf = etree.SubElement(ln, qn("a:solidFill"))
            etree.SubElement(sf, qn("a:srgbClr")).set("val", spec[0])
        else:
            ln.set("w", "0")
            etree.SubElement(ln, qn("a:noFill"))
    sf = etree.SubElement(tcPr, qn("a:solidFill"))
    etree.SubElement(sf, qn("a:srgbClr")).set("val", fill)


def pptx_table(slide, el):
    rows, cols = el["rows"], el["cols"]
    gf = slide.shapes.add_table(len(rows), len(cols), E(el["x"]), E(el["y"]), E(el["w"]), E(el["h"]))
    gf.name = "Bảng"
    tbl = gf.table
    tblPr = tbl._tbl.tblPr
    tblPr.set("firstRow", "1")
    tblPr.set("bandRow", "0")
    sid = tblPr.find(qn("a:tableStyleId"))
    if sid is not None:
        sid.text = "{2D5ABB26-0587-4C30-8999-92F81FD0307C}"   # No Style, No Grid
    for j, w in enumerate(cols):
        tbl.columns[j].width = E(w)
    for i in range(len(rows)):
        tbl.rows[i].height = E(el["hh"] if i == 0 else el["rh"])
    for i, row in enumerate(rows):
        for j, val in enumerate(row):
            cell = tbl.cell(i, j)
            head = i == 0
            style_cell(cell, NAVY if head else WHITE, None if head else (HAIR, 1))
            cell.margin_left = E(14)
            cell.margin_right = E(14)
            cell.margin_top = E(2)
            cell.margin_bottom = E(2)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            tf = cell.text_frame
            tf.word_wrap = True
            p = tf.paragraphs[0]
            p.alignment = ALIGN[el["align"][j]]
            r = p.add_run()
            r.text = val
            set_run(r, style_of({}, dict(size=el["size"], bold=head, color=WHITE if head else INK)))


def pptx_picture(slide, el, imgs):
    pic = slide.shapes.add_picture(io.BytesIO(imgs[el["key"]]), E(el["x"]), E(el["y"]), E(el["w"]), E(el["h"]))
    pic._element.nvPicPr.cNvPr.set("descr", el["alt"])
    pic.name = el["alt"][:40]


def write_theme(prs):
    """Ghi bảng màu của bộ slide vào theme để hình vẽ thêm trong PowerPoint dùng đúng màu."""
    part = prs.slide_master.part.part_related_by(RT.THEME)
    root = etree.fromstring(part.blob)
    ns = {"a": "http://schemas.openxmlformats.org/drawingml/2006/main"}
    root.set("name", "Bao ve v3.7")
    cs = root.find(".//a:clrScheme", ns)
    cs.set("name", "Bao ve v3.7")
    colors = dict(dk1=INK, lt1=WHITE, dk2=NAVY, lt2=SURF, accent1=BLUE, accent2=CYAN, accent3=RED,
                  accent4=YEL, accent5=GREEN, accent6="90112C", hlink=CYAN, folHlink=NAVY)
    for tag, val in colors.items():
        slot = cs.find(f"a:{tag}", ns)
        for c in list(slot):
            slot.remove(c)
        etree.SubElement(slot, qn("a:srgbClr")).set("val", val)
    for fnt in root.findall(".//a:fontScheme/*/a:latin", ns):
        fnt.set("typeface", "Calibri")
    for es in root.findall(".//a:effectStyleLst/a:effectStyle", ns):   # phong cách phẳng, không bóng đổ
        for c in list(es):
            es.remove(c)
        etree.SubElement(es, qn("a:effectLst"))
    part._blob = etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)


def add_sections(prs, groups):
    """Chia section: Trình bày (1-16), Dự phòng (17-21)."""
    p14 = "http://schemas.microsoft.com/office/powerpoint/2010/main"
    pres = prs.part._element
    ids = [s.get("id") for s in pres.find(qn("p:sldIdLst"))]
    ext_lst = pres.find(qn("p:extLst"))
    if ext_lst is None:
        ext_lst = etree.SubElement(pres, qn("p:extLst"))
    ext = etree.SubElement(ext_lst, qn("p:ext"))
    ext.set("uri", "{521415D9-36F7-43E2-AB2F-B90AF26B5E84}")
    lst = etree.SubElement(ext, f"{{{p14}}}sectionLst", nsmap={"p14": p14})
    start = 0
    for name, count in groups:
        sec = etree.SubElement(lst, f"{{{p14}}}section")
        sec.set("name", name)
        sec.set("id", "{" + str(uuid.uuid5(uuid.NAMESPACE_URL, "baove-v37-" + name)).upper() + "}")
        sl = etree.SubElement(sec, f"{{{p14}}}sldIdLst")
        for sid in ids[start:start + count]:
            etree.SubElement(sl, f"{{{p14}}}sldId").set("id", sid)
        start += count


def build_pptx(slides, imgs):
    prs = Presentation()
    prs.slide_width, prs.slide_height = E(W), E(H)
    layout = prs.slide_layouts[5]           # Title Only: giữ placeholder tiêu đề cho outline và trình đọc màn hình
    for s in slides:
        sl = prs.slides.add_slide(layout)
        sl.background.fill.solid()
        sl.background.fill.fore_color.rgb = RGB(s.bg)
        title_ph = sl.shapes.title
        used_title = False
        for el in s.els:
            t = el["t"]
            if t == "text":
                if el.get("title") and not used_title:
                    shp = title_ph
                    shp.left, shp.top, shp.width, shp.height = E(el["x"]), E(el["y"]), E(el["w"]), E(el["h"])
                    used_title = True
                else:
                    shp = sl.shapes.add_textbox(E(el["x"]), E(el["y"]), E(el["w"]), E(el["h"]))
                fill_frame(shp.text_frame, el["paras"], el["st"])
            elif t == "rect":
                pptx_rect(sl, el)
            elif t == "oval":
                pptx_rect(sl, dict(el, r=0), MSO_SHAPE.OVAL)
            elif t == "line":
                pptx_line(sl, el)
            elif t == "image":
                pptx_picture(sl, el, imgs)
            elif t == "chart":
                pptx_chart(sl, el)
            elif t == "table":
                pptx_table(sl, el)
        if not used_title:
            title_ph._element.getparent().remove(title_ph._element)
        sl.notes_slide.notes_text_frame.text = s.notes
    write_theme(prs)
    add_sections(prs, [("Trình bày", 16), ("Dự phòng", len(slides) - 16)])
    cp = prs.core_properties
    cp.title = "Bảo vệ đồ án tốt nghiệp v3.7"
    cp.author = "Chu Thái Nguyên"
    cp.subject = "Ứng dụng khai phá dữ liệu trong dự báo thời gian xử lý và tối ưu hóa giá báo thầu"
    prs.save(str(OUT_PPTX))


# ================================================================ xuất HTML
def esc(t):
    return html.escape(t, quote=True)


def css_run(st, base):
    out = []
    if st["size"] != base["size"]:
        out.append(f"font-size:{st['size']}px")
    if st["color"] != base["color"]:
        out.append(f"color:#{st['color']}")
    if st["bold"] != base["bold"]:
        out.append("font-weight:" + ("700" if st["bold"] else "400"))
    if st["italic"] != base["italic"]:
        out.append("font-style:" + ("italic" if st["italic"] else "normal"))
    if st["font"] != base["font"]:
        out.append("font-family:var(--serif)" if st["font"] == "serif" else "font-family:var(--sans)")
    if st["ls"] != base["ls"]:
        out.append(f"letter-spacing:{st['ls']}px")
    return ";".join(out)


def html_paras(paras, el_st):
    base = style_of(el_st, {})
    out = []
    for i, para in enumerate(paras):
        mb = base["pa"] if i < len(paras) - 1 else 0
        cls = ' class="bl"' if base["bullet"] else ""
        runs = []
        for text, rst in para:
            st = style_of(el_st, rst)
            c = css_run(st, base)
            runs.append(f'<span style="{c}">{esc(text)}</span>' if c else esc(text))
        out.append(f'<p{cls} style="margin:0 0 {mb}px">' + "".join(runs) + "</p>")
    return "".join(out)


def html_text_el(el):
    b = style_of(el["st"], {})
    va = {"t": "flex-start", "m": "center", "b": "flex-end"}[b["va"]]
    al = {"l": "left", "c": "center", "r": "right"}[b["align"]]
    style = (f"left:{el['x']}px;top:{el['y']}px;width:{el['w']}px;height:{el['h']}px;font-size:{b['size']}px;"
             f"line-height:{b['lh']};color:#{b['color']};text-align:{al};justify-content:{va};"
             f"font-weight:{'700' if b['bold'] else '400'};font-style:{'italic' if b['italic'] else 'normal'}")
    if b["ls"]:
        style += f";letter-spacing:{b['ls']}px"
    if b["font"] == "serif":
        style += ";font-family:var(--serif)"
    tag = "h2" if el.get("title") else "div"
    return f'<{tag} class="el tx" style="{style}">{html_paras(el["paras"], el["st"])}</{tag}>'


def html_box(el, round_all=False):
    r = el["h"] / 2 if round_all else el.get("r", 0)
    style = f"left:{el['x']}px;top:{el['y']}px;width:{el['w']}px;height:{el['h']}px;background:#{el['fill']}"
    if r:
        style += f";border-radius:{r}px"
    if el.get("line"):
        style += f";border:{el['line'][1]}px solid #{el['line'][0]}"
    inner = ""
    if el.get("label"):
        text, st = el["label"]
        b = style_of(st, {})
        inner = (f'<span style="font-size:{b["size"]}px;font-weight:{"700" if b["bold"] else "400"};'
                 f'color:#{b["color"]};letter-spacing:{b["ls"]}px">{esc(text)}</span>')
        style += ";display:flex;align-items:center;justify-content:center;line-height:1"
    return f'<div class="el" style="{style}">{inner}</div>'


_arrow_id = [0]


def html_line(el):
    pad = 8
    x0, y0 = min(el["x1"], el["x2"]) - pad, min(el["y1"], el["y2"]) - pad
    w, h = abs(el["x2"] - el["x1"]) + 2 * pad, abs(el["y2"] - el["y1"]) + 2 * pad
    _arrow_id[0] += 1
    mid = f"ah{_arrow_id[0]}"
    marker = (f'<defs><marker id="{mid}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="3" markerHeight="3" '
              f'orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#{el["color"]}"/></marker></defs>') if el["arrow"] else ""
    end = f' marker-end="url(#{mid})"' if el["arrow"] else ""
    return (f'<svg class="el" style="left:{x0}px;top:{y0}px" width="{w}" height="{h}" aria-hidden="true">{marker}'
            f'<line x1="{el["x1"] - x0}" y1="{el["y1"] - y0}" x2="{el["x2"] - x0}" y2="{el["y2"] - y0}" '
            f'stroke="#{el["color"]}" stroke-width="{el["wpx"]}"{end}/></svg>')


def f2(v):
    return f"{v:.2f}".rstrip("0").rstrip(".")


def bar_path(x1, y1, x2, y2, end, r):
    """Hình chữ nhật bo góc ở đầu dữ liệu (end: 'r','l','t','b'), vuông ở đường gốc."""
    w, h = x2 - x1, y2 - y1
    r = max(0.0, min(r, w / 2 if end in "tb" else h / 2, h if end in "tb" else w))
    a, b, c, d = f2(x1), f2(y1), f2(x2), f2(y2)
    if end == "r":
        return f"M{a},{b} H{f2(x2 - r)} Q{c},{b} {c},{f2(y1 + r)} V{f2(y2 - r)} Q{c},{d} {f2(x2 - r)},{d} H{a} Z"
    if end == "l":
        return f"M{c},{b} H{f2(x1 + r)} Q{a},{b} {a},{f2(y1 + r)} V{f2(y2 - r)} Q{a},{d} {f2(x1 + r)},{d} H{c} Z"
    if end == "t":
        return f"M{a},{d} V{f2(y1 + r)} Q{a},{b} {f2(x1 + r)},{b} H{f2(x2 - r)} Q{c},{b} {c},{f2(y1 + r)} V{d} Z"
    return f"M{a},{b} V{f2(y2 - r)} Q{a},{d} {f2(x1 + r)},{d} H{f2(x2 - r)} Q{c},{d} {c},{f2(y2 - r)} V{b} Z"


def html_chart(el):
    sp = el["spec"]
    w, h = el["w"], el["h"]
    lx, ly, lw, lh = sp["plot"]
    n, k = len(sp["cats"]), len(sp["series"])
    g, o = sp["gap"] / 100, sp.get("overlap", 0) / 100
    horiz = sp["dir"] == "h"
    band = (lh if horiz else lw) / n
    b = band / (k - (k - 1) * o + g)
    cluster = k * b - (k - 1) * b * o
    span = sp["vmax"] - sp["vmin"]
    cf, vf = sp["cat_font"], sp["val_font"]
    out = [f'<svg class="el chart" style="left:{el["x"]}px;top:{el["y"]}px" width="{w}" height="{h}" '
           f'viewBox="0 0 {w} {h}" role="img" aria-label="{esc(sp["alt"])}">']
    marks, labels = [], []
    if horiz:
        X = lambda v: lx + (v - sp["vmin"]) / span * lw
        z = X(0)
        for ci, cat in enumerate(sp["cats"]):
            top = ly + ci * band + (band - cluster) / 2
            for si, s in enumerate(sp["series"]):
                v = s["values"][ci]
                col = (s.get("colors") or [s["color"]] * n)[ci]
                y1 = top + si * b * (1 - o)
                xa, xb = sorted([z, X(v)])
                lab = sp["lab"](v)
                marks.append(f'<path d="{bar_path(xa, y1, xb, y1 + b, "r" if v >= 0 else "l", 4)}" '
                             f'fill="#{col}"><title>{esc(cat)}: {esc(lab)}</title></path>')
                tx_, anc = (X(v) + 6, "start") if v >= 0 else (X(v) - 6, "end")
                labels.append(f'<text x="{f2(tx_)}" y="{f2(y1 + b / 2)}" text-anchor="{anc}" dominant-baseline="central" '
                              f'font-size="{vf}" fill="#{INK}">{esc(lab)}</text>')
            labels.append(f'<text x="{f2(lx - 8)}" y="{f2(ly + ci * band + band / 2)}" text-anchor="end" '
                          f'dominant-baseline="central" font-size="{cf}" fill="#{INK2}">{esc(cat)}</text>')
        out.append(f'<line x1="{f2(z)}" y1="{ly}" x2="{f2(z)}" y2="{ly + lh}" stroke="#{G25}" stroke-width="1"/>')
    else:
        Y = lambda v: ly + lh - (v - sp["vmin"]) / span * lh
        z = Y(0)
        for ci, cat in enumerate(sp["cats"]):
            left = lx + ci * band + (band - cluster) / 2
            for si, s in enumerate(sp["series"]):
                v = s["values"][ci]
                col = (s.get("colors") or [s["color"]] * n)[ci]
                x1 = left + si * b * (1 - o)
                ya, yb = sorted([z, Y(v)])
                lab = sp["lab"](v)
                marks.append(f'<path d="{bar_path(x1, ya, x1 + b, yb, "t" if v >= 0 else "b", 4)}" '
                             f'fill="#{col}"><title>{esc(cat)}: {esc(lab)}</title></path>')
                ty = Y(v) - 8 if v >= 0 else Y(v) + 8 + vf * 0.8
                labels.append(f'<text x="{f2(x1 + b / 2)}" y="{f2(ty)}" text-anchor="middle" font-size="{vf}" '
                              f'fill="#{INK}">{esc(lab)}</text>')
            labels.append(f'<text x="{f2(lx + ci * band + band / 2)}" y="{f2(ly + lh + 10 + cf * 0.8)}" '
                          f'text-anchor="middle" font-size="{cf}" fill="#{INK2}">{esc(cat)}</text>')
        out.append(f'<line x1="{lx}" y1="{f2(z)}" x2="{lx + lw}" y2="{f2(z)}" stroke="#{G25}" stroke-width="1"/>')
    out += marks + labels + ["</svg>"]
    return "".join(out)


def html_table(el):
    cols = "".join(f'<col style="width:{w}px">' for w in el["cols"])
    rows = []
    for i, row in enumerate(el["rows"]):
        tag = "th" if i == 0 else "td"
        hgt = el["hh"] if i == 0 else el["rh"]
        cells = "".join(f'<{tag} style="text-align:{ {"l": "left", "c": "center", "r": "right"}[el["align"][j]] }">'
                        f'{esc(v)}</{tag}>' for j, v in enumerate(row))
        rows.append(f'<tr style="height:{hgt}px">{cells}</tr>')
    return (f'<table class="el tbl" style="left:{el["x"]}px;top:{el["y"]}px;width:{el["w"]}px;font-size:{el["size"]}px">'
            f'<colgroup>{cols}</colgroup>{"".join(rows)}</table>')


def data_uri(b, mime="image/png"):
    return f"data:{mime};base64," + base64.b64encode(b).decode()


def html_image(el, uris):
    return (f'<img class="el" src="{uris[el["key"]]}" alt="{esc(el["alt"])}" '
            f'style="left:{el["x"]}px;top:{el["y"]}px;width:{el["w"]}px;height:{el["h"]}px">')


def font_faces(chars):
    """Nhúng Carlito (cùng số đo với Calibri) và Caladea (cùng số đo với Cambria), chỉ giữ ký tự cần dùng."""
    try:
        from fontTools import subset
    except ImportError:
        return ""
    faces = []
    for fam, file, wt, sty in [("DeckSans", "Carlito-Regular.ttf", 400, "normal"),
                               ("DeckSans", "Carlito-Bold.ttf", 700, "normal"),
                               ("DeckSans", "Carlito-Italic.ttf", 400, "italic"),
                               ("DeckSans", "Carlito-BoldItalic.ttf", 700, "italic"),
                               ("DeckSerif", "Caladea-Regular.ttf", 400, "normal")]:
        path = FONT_DIR / file
        if not path.exists():
            continue
        opts = subset.Options()
        opts.flavor = "woff2"
        opts.layout_features = ["*"]
        opts.notdef_outline = True
        font = subset.load_font(str(path), opts)
        sub = subset.Subsetter(opts)
        sub.populate(text=chars)
        sub.subset(font)
        buf = io.BytesIO()
        subset.save_font(font, buf, opts)
        faces.append(f"@font-face{{font-family:'{fam}';src:url({data_uri(buf.getvalue(), 'font/woff2')}) format('woff2');"
                     f"font-weight:{wt};font-style:{sty};font-display:block}}")
    return "\n".join(faces)


CSS = r"""
:root{--sans:Calibri,DeckSans,Carlito,"Segoe UI",Arial,sans-serif;--serif:Cambria,DeckSerif,Caladea,Georgia,serif;--s:1;--ts:.2;--cy:50vh;--nh:0px}
*{box-sizing:border-box}
html,body{margin:0;height:100%;background:#15122b;overflow:hidden}
body{font-family:var(--sans);color:#262626;-webkit-font-smoothing:antialiased}
#deck{position:fixed;inset:0}
.cell{position:absolute;left:50%;top:var(--cy);width:1280px;height:720px;margin:-360px 0 0 -640px;transform:scale(var(--s));display:none}
.cell.active{display:block}
.slide{position:relative;width:1280px;height:720px;overflow:hidden;background:#fff}
.el{position:absolute;margin:0}
.tx{display:flex;flex-direction:column;white-space:pre-wrap;font-family:var(--sans)}
h2.tx{font-size:inherit}
.tx p{margin:0}
.tx p.bl{position:relative;padding-left:24px}
.tx p.bl::before{content:"•";position:absolute;left:4px;font-family:Arial,sans-serif}
svg.chart text{font-family:var(--sans)}
.tbl{border-collapse:collapse;table-layout:fixed;color:#262626}
.tbl th,.tbl td{padding:2px 14px;vertical-align:middle;line-height:1.22}
.tbl th{background:#28166F;color:#fff;font-weight:700}
.tbl td{background:#fff;border-bottom:1px solid #E3E3EA}
.notes{display:none}
/* lưới tổng quan */
body.grid #deck{overflow:auto;display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));grid-auto-rows:max-content;gap:22px;padding:28px 28px 80px;align-content:start}
body.grid .cell{position:relative;display:block;left:auto;top:auto;margin:0;width:auto;height:auto;aspect-ratio:16/9;transform:none;overflow:hidden;border-radius:8px;cursor:pointer;box-shadow:0 0 0 2px rgba(255,255,255,.08)}
body.grid .cell.active{box-shadow:0 0 0 3px #FDC300}
body.grid .cell .slide{transform:scale(var(--ts));transform-origin:0 0;pointer-events:none}
body.grid .cell::after{content:attr(data-n);position:absolute;right:8px;bottom:6px;font:700 12px/1 var(--sans);color:#fff;background:rgba(21,18,43,.75);padding:4px 7px;border-radius:10px}
/* ghi chú thuyết trình */
#notes{position:fixed;left:0;right:0;bottom:0;height:var(--nh);display:none;background:#0f0d22;color:#e8e6f5;border-top:3px solid #CC0000;padding:14px 32px 18px;overflow:auto;font:18px/1.55 var(--sans);z-index:5}
body.notes-on #notes{display:block}
#notes .nh{font:700 13px/1.4 var(--sans);letter-spacing:1.4px;text-transform:uppercase;color:#FDC300;margin-bottom:6px}
#notes .nb{white-space:pre-wrap;max-width:1180px}
/* nút điều khiển góc dưới */
#ui{position:fixed;right:16px;bottom:calc(var(--nh) + 14px);display:flex;gap:4px;align-items:center;background:rgba(21,18,43,.82);color:#fff;padding:5px 8px;border-radius:999px;opacity:0;transition:opacity .25s;z-index:10;font:600 13px/1 var(--sans)}
body.ui-on #ui,#ui:hover,#ui:focus-within{opacity:1}
#ui button{all:unset;cursor:pointer;width:34px;height:34px;display:grid;place-items:center;border-radius:50%}
#ui button:hover,#ui button:focus-visible{background:rgba(255,255,255,.16)}
#ui button.on{background:#CC0000}
#ui svg{width:18px;height:18px;fill:none;stroke:#fff;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
#ui .pos{min-width:58px;text-align:center;font-variant-numeric:tabular-nums}
#ui .sep{width:1px;height:20px;background:rgba(255,255,255,.25);margin:0 4px}
@page{size:1280px 720px;margin:0}
@media print{
  html,body{background:#fff!important;overflow:visible!important;height:auto!important}
  #deck{position:static!important;display:block!important;padding:0!important;overflow:visible!important}
  .cell{position:relative!important;display:block!important;left:0!important;top:0!important;margin:0!important;width:1280px!important;height:720px!important;transform:none!important;box-shadow:none!important;border-radius:0!important;overflow:hidden;break-after:page;page-break-after:always}
  .cell:last-child{break-after:auto;page-break-after:auto}
  .cell::after{display:none!important}
  .cell .slide{transform:none!important}
  #ui,#notes{display:none!important}
  *{-webkit-print-color-adjust:exact;print-color-adjust:exact}
}
"""

JS = r"""
(()=>{
const cells=[...document.querySelectorAll('.cell')],N=cells.length,root=document.documentElement,body=document.body;
const pos=document.querySelector('#ui .pos'),nh=document.querySelector('#notes .nh'),nb=document.querySelector('#notes .nb');
let i=0,grid=false,notes=false,hideT;
function fit(){
  const h=notes&&!grid?Math.round(innerHeight*0.3):0, ah=innerHeight-h;
  root.style.setProperty('--nh',h+'px');
  root.style.setProperty('--cy',(ah/2)+'px');
  root.style.setProperty('--s',Math.min(innerWidth/1280,ah/720));
  if(grid) requestAnimationFrame(()=>root.style.setProperty('--ts',cells[0].getBoundingClientRect().width/1280));
}
function show(n){
  i=Math.max(0,Math.min(N-1,n));
  cells.forEach((c,k)=>c.classList.toggle('active',k===i));
  pos.textContent=(i+1)+' / '+N;
  nh.textContent='Ghi chú · '+(i+1)+' / '+N+' · '+cells[i].dataset.title;
  nb.textContent=cells[i].querySelector('.notes').textContent;
  if(location.hash!=='#'+(i+1)) history.replaceState(null,'','#'+(i+1));
}
function setGrid(on){
  grid=on; body.classList.toggle('grid',on); document.getElementById('bGrid').classList.toggle('on',on); fit();
  if(on) requestAnimationFrame(()=>cells[i].scrollIntoView({block:'center'}));
}
function setNotes(on){notes=on; body.classList.toggle('notes-on',on); document.getElementById('bNotes').classList.toggle('on',on); fit();}
function full(){ if(!document.fullscreenElement){(document.documentElement.requestFullscreen||function(){}).call(document.documentElement);} else document.exitFullscreen(); }
function wake(){body.classList.add('ui-on'); clearTimeout(hideT); hideT=setTimeout(()=>body.classList.remove('ui-on'),2600);}
addEventListener('keydown',e=>{
  if(e.ctrlKey||e.metaKey||e.altKey) return;
  const k=e.key;
  if(grid&&(k==='Escape'||k==='Enter')){setGrid(false);e.preventDefault();return;}
  if(k==='ArrowRight'||k==='ArrowDown'||k==='PageDown'||(k===' '&&!e.shiftKey)){show(i+1);e.preventDefault();}
  else if(k==='ArrowLeft'||k==='ArrowUp'||k==='PageUp'||(k===' '&&e.shiftKey)){show(i-1);e.preventDefault();}
  else if(k==='Home'){show(0);e.preventDefault();}
  else if(k==='End'){show(N-1);e.preventDefault();}
  else if(k==='f'||k==='F'){full();}
  else if(k==='o'||k==='O'){setGrid(!grid);}
  else if(k==='n'||k==='N'){setNotes(!notes);}
  else return;
});
cells.forEach((c,k)=>c.addEventListener('click',()=>{if(grid){show(k);setGrid(false);}}));
document.getElementById('bPrev').onclick=()=>show(i-1);
document.getElementById('bNext').onclick=()=>show(i+1);
document.getElementById('bGrid').onclick=()=>setGrid(!grid);
document.getElementById('bNotes').onclick=()=>setNotes(!notes);
document.getElementById('bFull').onclick=full;
addEventListener('resize',fit);
addEventListener('mousemove',wake);
addEventListener('hashchange',()=>{const n=parseInt(location.hash.slice(1));if(!isNaN(n)&&n-1!==i)show(n-1);});
let x0=null;
addEventListener('touchstart',e=>{x0=e.touches[0].clientX;},{passive:true});
addEventListener('touchend',e=>{if(x0===null||grid)return;const dx=e.changedTouches[0].clientX-x0;if(Math.abs(dx)>50)show(i+(dx<0?1:-1));x0=null;});
const h=parseInt(location.hash.slice(1));
show(isNaN(h)?0:h-1); fit(); wake();
})();
"""

ICONS = {
    "prev": '<svg viewBox="0 0 24 24"><path d="M15 5l-7 7 7 7"/></svg>',
    "next": '<svg viewBox="0 0 24 24"><path d="M9 5l7 7-7 7"/></svg>',
    "grid": '<svg viewBox="0 0 24 24"><rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/></svg>',
    "notes": '<svg viewBox="0 0 24 24"><path d="M5 4h14v16H5z"/><path d="M8.5 9h7M8.5 13h7M8.5 17h4"/></svg>',
    "full": '<svg viewBox="0 0 24 24"><path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/></svg>',
}


def build_html(slides, imgs):
    uris = {k: data_uri(v) for k, v in imgs.items()}
    chars = set("0123456789 /·ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz%+−-,.;:()[]#")
    cells = []
    for n, s in enumerate(slides, 1):
        parts = []
        for el in s.els:
            t = el["t"]
            if t == "text":
                parts.append(html_text_el(el))
                chars.update("".join(tx for para in el["paras"] for tx, _ in para))
            elif t == "rect":
                parts.append(html_box(el))
                if el.get("label"):
                    chars.update(el["label"][0])
            elif t == "oval":
                parts.append(html_box(el, round_all=True))
                if el.get("label"):
                    chars.update(el["label"][0])
            elif t == "line":
                parts.append(html_line(el))
            elif t == "image":
                parts.append(html_image(el, uris))
            elif t == "chart":
                parts.append(html_chart(el))
                sp = el["spec"]
                chars.update("".join(sp["cats"]) + "".join(sp["lab"](v) for se in sp["series"] for v in se["values"]))
            elif t == "table":
                parts.append(html_table(el))
                chars.update("".join("".join(r) for r in el["rows"]))
        chars.update(s.notes + s.title + s.kicker)
        title = s.title or s.kicker
        cells.append(f'<div class="cell" data-n="{n}" data-title="{esc(title)}">'
                     f'<section class="slide" style="background:#{s.bg}" aria-label="Slide {n}: {esc(title)}">'
                     + "".join(parts) + f'</section><div class="notes">{esc(s.notes)}</div></div>')
    chars.update("Ghi chú · Trang trước sau Tổng quan Toàn màn hình")
    faces = font_faces("".join(sorted(chars)))
    ui = (f'<nav id="ui" aria-label="Điều khiển trình chiếu">'
          f'<button id="bPrev" title="Trang trước (←)" aria-label="Trang trước">{ICONS["prev"]}</button>'
          f'<span class="pos">1 / {len(slides)}</span>'
          f'<button id="bNext" title="Trang sau (→, Space)" aria-label="Trang sau">{ICONS["next"]}</button>'
          f'<span class="sep"></span>'
          f'<button id="bGrid" title="Tổng quan (O)" aria-label="Tổng quan">{ICONS["grid"]}</button>'
          f'<button id="bNotes" title="Ghi chú thuyết trình (N)" aria-label="Ghi chú thuyết trình">{ICONS["notes"]}</button>'
          f'<button id="bFull" title="Toàn màn hình (F)" aria-label="Toàn màn hình">{ICONS["full"]}</button></nav>')
    doc = ("<!doctype html>\n<html lang=\"vi\">\n<head>\n<meta charset=\"utf-8\">\n"
           "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">\n"
           "<title>Bảo vệ đồ án tốt nghiệp · Chu Thái Nguyên · v3.7</title>\n"
           f"<style>\n{faces}\n{CSS}\n</style>\n</head>\n<body>\n<main id=\"deck\">\n" + "\n".join(cells) +
           f"\n</main>\n<aside id=\"notes\" aria-live=\"polite\"><div class=\"nh\"></div><div class=\"nb\"></div></aside>\n{ui}\n"
           f"<script>{JS}</script>\n</body>\n</html>\n")
    OUT_HTML.write_text(doc, encoding="utf-8")


def main():
    imgs, notes = load_source()
    slides = build_slides(notes)
    assert len(slides) == 21
    build_pptx(slides, imgs)
    build_html(slides, imgs)
    print("PPTX:", OUT_PPTX, OUT_PPTX.stat().st_size)
    print("HTML:", OUT_HTML, OUT_HTML.stat().st_size)


if __name__ == "__main__":
    main()
