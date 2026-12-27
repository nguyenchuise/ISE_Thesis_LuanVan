#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Dựng bộ slide bảo vệ v4.0 từ MỘT nguồn nội dung, xuất ba bản đồng bộ:

  DATN_ChuThaiNguyen_Slide_v4.0.pptx   python-pptx: hình, bảng, biểu đồ gốc PowerPoint; hiệu ứng theo từng lần bấm.
  DATN_ChuThaiNguyen_Slide_v4.0.html   một tệp tự chạy offline: CSS/JS nội tuyến, ảnh và phông nhúng base64.
  --artifact THƯ_MỤC      tệp nguồn cho bản slide mở online (deck.json, deck.css, slides/*.html).

So với v3.9: viết lại toàn bộ ghi chú thuyết trình (dễ hiểu, góc nhìn kinh doanh, tối đa 15 phút) và thêm vòng
CRISP-DM sáu pha vào slide phương pháp (theo Hình 2.1 của quyển). Phần cuối chỉ còn Kết luận và
Kiến nghị; Đối chiếu mục tiêu, Lộ trình, Giới hạn chuyển xuống dự phòng D6 đến D8. Số liệu giữ nguyên.

Số liệu giữ nguyên như bản Word v3.7. Mỗi chấm trên slide 1, 3, 13 là một hồ sơ thật, đọc từ
MaNguon_Python/data/HeadView_Workload.csv. Hình minh họa cơ chế có ghi chữ "Minh họa" và không gắn số.
Ghi chú thuyết trình nằm ngay trong tệp này (MAIN_NOTES, BACKUP_NOTES).

Chạy:  python3 build_slides_v40.py [--artifact THƯ_MỤC] [--barlow THƯ_MỤC_PHÔNG]
Cần:   python-pptx, lxml, Pillow; fonttools + brotli (tùy chọn, để nhúng phông ký hiệu).
"""
import argparse
import base64
import csv
import html
import io
import json
import math
import re
import uuid
import zipfile
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path

from lxml import etree
from pptx import Presentation
from pptx.chart.data import CategoryChartData, XyChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION, XL_TICK_LABEL_POSITION, XL_TICK_MARK
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, MSO_AUTO_SIZE, PP_ALIGN
from pptx.opc.constants import RELATIONSHIP_TYPE as RT
from pptx.oxml.ns import qn
from pptx.util import Emu, Pt

HERE = Path(__file__).resolve().parent
SRC_IMG = HERE / "Slide_BaoVe_v3.6.pptx"        # logo trường
SRC_RFQ = HERE.parent / "MaNguon_Python" / "data" / "HeadView_Workload.csv"
NAME = "DATN_ChuThaiNguyen_Slide_v4.0"
DECK_TITLE = NAME

# ---------------------------------------------------------------- khung vẽ chung
W, H = 1280, 720            # đơn vị thiết kế; 1 px = 9525 EMU, tức 13,333 x 7,5 in (16:9)
EMU_PX = 9525
K = 1.5                     # bản web vẽ trên khung 1920 x 1080
M = 64                      # lề trái/phải
CW = W - 2 * M              # 1152
CAL = 1.2207                # chiều cao dòng 100% của Calibri trong PowerPoint

# ---------------------------------------------------------------- bảng màu
# Mọi màu của slide khai báo ở đây; trong từng slide chỉ gọi tên, không viết mã màu.
# Số trong ngoặc là độ tương phản (WCAG) trên nền nêu kèm: chữ cần từ 4,5; hình cần từ 3; mảng nền nhạt từ 1,5.
NAVY = "004774"             # xanh đậm: tiêu đề, số chính, cột chính, nền bìa và dải nhấn (9,75 trên trắng)
BLUE = "0077B6"             # xanh vừa: đoạn kiểm tra, nhánh can thiệp, chữ nhấn phụ (4,87 trên trắng; 2,00 cạnh NAVY)
CYAN = "0093DD"             # xanh sáng: dòng hồ sơ, chuỗi thứ hai của biểu đồ (2,89 cạnh NAVY)
CYAN_D = "5BBDEB"           # CYAN khi nằm trên nền NAVY (4,61)
SKY = "A8D3EE"              # xanh nhạt: nhánh giả dược, vùng từ ngưỡng 0,70
ICE, ICE2 = "DDEFFA", "E3F1FA"      # nền khoanh hàng đợi, ô cấu hình đề xuất
RED = "CC0000"              # đỏ: vấn đề, trễ hạn, bác bỏ
CORAL = "FF8A8A"            # đỏ khi nằm trên nền NAVY (4,30)
YEL = "FDC300"              # vàng: điểm nhấn trên nền NAVY (6,03); không dùng cho chữ trên nền trắng
AMBER = "8A6500"            # vàng sẫm cho chữ trên nền trắng: đạt có điều kiện
GREEN = "008448"            # xanh lá: trạng thái đạt
INK, INK2, MUTED = "262626", "4D4D4D", "666666"
G40, G25 = "999999", "BFBFBF"
TINT = "B5CAD7"             # NAVY pha trắng: cột nền (1,69 trên trắng)
DOT_OK = "94B2C5"           # NAVY pha trắng: chấm hồ sơ đúng hạn (2,23 trên trắng)
RAMP = ("9EB9CA", "B5CAD7", "C9D8E2", "DBE5EC")     # bốn khâu trong thanh phương sai, đậm dần theo phần góp
BAND = "F0F4F7"             # dải giá lịch sử P5-P95
SURF, HAIR, TRACK = "F5F5F5", "D9D9D9", "E6E6E6"
WHITE, BLACK = "FFFFFF", "000000"
SOFT = "C7D7E0"             # chữ phụ trên nền NAVY (6,61)
DIM = "336C90"              # chấm hồ sơ đúng hạn trên nền NAVY
LINE_D = "80A3BA"           # đường và mũi tên trên nền NAVY (3,65)
VARS = dict(navy=NAVY, cyan=CYAN, blue=BLUE, red=RED, yel=YEL, green=GREEN, ink=INK, ink2=INK2, muted=MUTED,
            g40=G40, g25=G25, tint=TINT, surf=SURF, hair=HAIR, track=TRACK, white=WHITE, soft=SOFT, dim=DIM)
VAR_OF = {v: k for k, v in VARS.items()}

FOOTER = "Chu Thái Nguyên · Đồ án tốt nghiệp · 01/2027"


# ================================================================ mô hình nội dung
def R(text, **st):
    """Một đoạn chữ trong dòng; chỉ đổi màu, đậm, nghiêng (cỡ chữ là của cả ô)."""
    return (text, st)


def norm_paras(content):
    """str | [run] | [[run]] -> [[(chữ, kiểu)]]"""
    if isinstance(content, str):
        return [[(line, {})] for line in content.split("\n")]
    if content and isinstance(content[0], tuple):
        return [content]
    return [[r if isinstance(r, tuple) else (r, {}) for r in para] for para in content]


class Slide:
    """Danh sách phần tử theo thứ tự vẽ. step = lần bấm thứ mấy phần tử hiện ra (0: có sẵn)."""

    def __init__(self, sid, kind, kicker="", title="", notes="", bg=WHITE):
        self.sid, self.kind, self.kicker, self.title, self.notes, self.bg = sid, kind, kicker, title, notes, bg
        self.els = []
        self._host = [self.els]
        self._ctx = [dict(step=0, fx=None, delay=0.0, dur=0.5, gid=0)]
        self._gid = 0

    # -- ngữ cảnh -------------------------------------------------------------
    @contextmanager
    def at(self, step=None, fx=None, delay=0.0, dur=0.5):
        """Các phần tử bên trong hiện ở lần bấm `step` (hoặc tự chạy khi vào slide nếu step=0)."""
        self._gid += 1
        cur = dict(self._ctx[-1])
        cur.update(step=cur["step"] if step is None else step, fx=fx or "fade", delay=delay, dur=dur, gid=self._gid)
        self._ctx.append(cur)
        yield
        self._ctx.pop()

    @contextmanager
    def panel(self, x, y, w, h, fill, r=0, line=None):
        """Nền màu có chữ bên trong; di chuyển cùng nhau khi người dùng kéo."""
        el = self.add("panel", x=x, y=y, w=w, h=h, fill=fill, r=r, line=line, kids=[])
        self._host.append(el["kids"])
        yield el
        self._host.pop()

    def add(self, t, **kw):
        el = dict(self._ctx[-1])
        el.update(t=t, **kw)
        self._host[-1].append(el)
        return el

    # -- phần tử --------------------------------------------------------------
    def text(self, x, y, w, h, content, size=24, tag="p", **st):
        return self.add("text", x=x, y=y, w=w, h=h, paras=norm_paras(content), size=size, tag=tag, st=st)

    def box(self, x, y, w, h, fill, r=0, line=None, name=None):
        return self.add("box", x=x, y=y, w=w, h=h, fill=fill, r=r, line=line, name=name)

    def oval(self, cx, cy, d, fill, line=None, name=None, mv=None, label=None):
        return self.add("oval", x=cx - d / 2, y=cy - d / 2, w=d, h=d, fill=fill, line=line, name=name, mv=mv,
                        label=label)

    def line(self, x1, y1, x2, y2, color=G40, wpx=2, arrow=False, dash=False):
        return self.add("line", x1=x1, y1=y1, x2=x2, y2=y2, color=color, wpx=wpx, arrow=arrow, dash=dash)

    def path(self, x, y, w, h, cmds, fill=None, stroke=None, sw=2, dash=False, alt=None, name=None):
        """cmds: [("M",x,y),("L",x,y),("C",x1,y1,x2,y2,x,y),("Z",)] tính từ góc trái trên của khung."""
        return self.add("path", x=x, y=y, w=w, h=h, cmds=cmds, fill=fill, stroke=stroke, sw=sw, dash=dash,
                        alt=alt, name=name)

    def dots(self, x, y, w, h, pts, r, fill, alt=None, name=None):
        """Nhiều chấm tròn cùng màu trong một hình."""
        return self.add("dots", x=x, y=y, w=w, h=h, pts=pts, r=r, fill=fill, alt=alt, name=name)

    def conveyor(self, x1, x2, y, n, d, fill, dur):
        """Dòng hồ sơ chạy đều từ trái sang phải."""
        return self.add("conveyor", x=x1, y=y - d / 2, w=x2 - x1, h=d, n=n, d=d, fill=fill, loop=dur)

    def image(self, x, y, w, h, key, alt):
        return self.add("image", x=x, y=y, w=w, h=h, key=key, alt=alt)

    def chart(self, x, y, w, h, spec):
        return self.add("chart", x=x, y=y, w=w, h=h, spec=spec)

    def table(self, x, y, cols, rows, rh=50, align=None, size=20, bold_cols=(), fills=None, inks=None,
              head_fill=NAVY, padx=14, alt=""):
        return self.add("table", x=x, y=y, w=sum(cols), h=rh * len(rows), cols=cols, rows=rows, rh=rh,
                        align=align or ["l"] * len(cols), size=size, bold_cols=bold_cols,
                        fills=fills or {}, inks=inks or {}, head_fill=head_fill, padx=padx, alt=alt)

    def flat(self):
        """Duyệt cây phần tử theo thứ tự vẽ."""
        def walk(els, host):
            for el in els:
                yield el, host
                if el["t"] == "panel":
                    yield from walk(el["kids"], el)
        yield from walk(self.els, None)

    @property
    def steps(self):
        return max((el["step"] for el, _ in self.flat()), default=0)


TEXT_DEFAULT = dict(color=INK, bold=False, semi=False, italic=False, ls=0, lh=1.28, align="l", va="t", nw=False)


def st_of(el, run=None):
    s = dict(TEXT_DEFAULT)
    s.update(el["st"])
    if run:
        s.update(run)
    return s


def fx_num(v, d, plus=False, pct=False):
    """Số -> chuỗi dấu phẩy thập phân, dấu trừ U+2212."""
    s = f"{abs(v):.{d}f}".replace(".", ",")
    return ("−" if v < 0 else ("+" if plus else "")) + s + ("%" if pct else "")


# ================================================================ dữ liệu
def load_rfq():
    """1.500 hồ sơ thật: [(ngày tiếp nhận, mã, tổng thời gian xử lý)]."""
    with open(SRC_RFQ, encoding="utf-8-sig", newline="") as f:
        rows = [(datetime.strptime(r["Created On_1"], "%d-%m-%y"), r["Project key"], float(r["Turnaround time"]))
                for r in csv.DictReader(f)]
    late = sum(t > 7 for _, _, t in rows)
    med = sorted(t for _, _, t in rows)
    assert (len(rows), late) == (1500, 565), (len(rows), late)          # 37,67% như Word
    assert abs((med[749] + med[750]) / 2 - 6.2) < 1e-9                  # trung vị 6,20 như Word
    return rows


# Hình 4.4 của Word: đường hiệu chuẩn (10 nhóm phân vị) và ROC trên tập kiểm tra 1.366 dòng, từ ch4_bt12.py
CALIB = [(.2257, .1825), (.3953, .3869), (.5008, .4044), (.5779, .5474), (.6460, .6397), (.7097, .6934),
         (.7653, .7721), (.8204, .8467), (.8700, .8456), (.9322, .9270)]
ROC = json.loads("""[[0.0,0.0],[0.0,0.033],[0.002,0.065],[0.006,0.094],[0.014,0.12],[0.019,0.147],[0.026,0.173],[0.029,0.204],
[0.041,0.226],[0.047,0.253],[0.057,0.277],[0.062,0.304],[0.072,0.328],[0.078,0.355],[0.088,0.379],[0.096,0.405],
[0.102,0.431],[0.105,0.461],[0.115,0.485],[0.133,0.501],[0.15,0.517],[0.158,0.542],[0.175,0.558],[0.188,0.579],
[0.197,0.603],[0.213,0.62],[0.227,0.64],[0.244,0.656],[0.257,0.676],[0.273,0.694],[0.29,0.71],[0.3,0.733],
[0.321,0.746],[0.343,0.757],[0.355,0.779],[0.374,0.792],[0.394,0.806],[0.413,0.821],[0.434,0.832],[0.459,0.841],
[0.479,0.854],[0.501,0.866],[0.523,0.877],[0.549,0.884],[0.575,0.892],[0.599,0.901],[0.62,0.913],[0.64,0.926],
[0.667,0.933],[0.688,0.945],[0.714,0.953],[0.74,0.96],[0.77,0.964],[0.796,0.971],[0.822,0.978],[0.847,0.986],
[0.875,0.991],[0.907,0.993],[0.937,0.997],[0.967,1.0],[1.0,1.0]]""")

# Bảng 5.11 (C1) và Hình 5.5B (C2) của Word: hàng k = 0; 0,5; 1; 1,5; 2; 3, cột π = 0,5; 1; 2; 3; 5
PHASE_K = ["0", "0,5", "1", "1,5", "2", "3"]
PHASE_PI = ["0,5", "1", "2", "3", "5"]
G2_C1 = [[.17, .30, .41, .45, .89], [.79, .91, 1.23, 1.51, 2.67], [1.50, 1.57, 1.81, 2.04, 3.19],
         [2.27, 2.29, 2.46, 2.71, 3.99], [3.07, 3.07, 3.19, 3.45, 4.82], [4.63, 4.57, 4.61, 4.97, 6.76]]
G1_C1 = [[.10, -.06, -.70, -1.50, -2.53], [.26, .16, -.43, -1.24, -2.29], [.49, .45, -.11, -.93, -2.01],
         [.78, .77, .24, -.60, -1.69], [1.10, 1.13, .59, -.26, -1.35], [1.83, 1.86, 1.30, .39, -.69]]
G2_C2 = [[.6, 1.2, 2.4, 3.6, 6.6], [2.6, 3.4, 5.2, 7.3, 12.2], [4.8, 5.5, 7.4, 9.4, 14.6],
         [7.1, 7.9, 9.8, 11.9, 17.4], [9.5, 10.3, 12.2, 14.3, 20.2], [14.2, 15.0, 17.0, 19.5, 25.9]]


def lum(c):
    """Độ sáng tương đối theo WCAG."""
    v = [int(c[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return sum(k * (x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4) for k, x in zip((.2126, .7152, .0722), v))


def ink_on(fill):
    """Chữ trắng hay đen, lấy màu tương phản cao hơn trên nền `fill`; ô nào cũng đạt từ 4,5."""
    return WHITE if 1.05 / (lum(fill) + .05) > (lum(fill) + .05) / .05 else BLACK


def mix(a, b, t):
    """Pha màu a -> b theo t trong [0; 1]."""
    ca, cb = [[int(c[i:i + 2], 16) for i in (0, 2, 4)] for c in (a, b)]
    return "".join(f"{round(x + (y - x) * t):02X}" for x, y in zip(ca, cb))


# ================================================================ hình vẽ dùng lại
def chrome(s, idx, total, backup=False):
    """Đầu trang: nhãn mục, tiêu đề, số trang, vạch tiến độ 3 px; chân trang. Đặt trước nội dung."""
    start = len(s.els)
    s.text(M, 26, 900, 22, s.kicker.upper(), size=16, bold=True, color=RED, ls=1.4, nw=True, role="kicker")
    s.text(M, 50, CW, 46, s.title, size=34, tag="h2", bold=True, color=NAVY, lh=1.25, nw=True)
    cnt = ([R(f"D{idx}", bold=True, color=NAVY), R(f" / D{total}")] if backup
           else [R(f"{idx:02d}", bold=True, color=NAVY), R(f" / {total:02d}")])
    s.text(W - M - 160, 26, 160, 22, cnt, size=16, align="r", color=MUTED, nw=True, role="page")
    s.box(0, 112, W, 3, TRACK, name="Vạch tiến độ (nền)")
    s.box(0, 112, round(W * idx / total), 3, G40 if backup else RED, name="Vạch tiến độ")
    s.image(M, 682, 20, 20, "logo", "Logo Trường Đại học Bách Khoa")
    s.text(M + 28, 681, 700, 22, FOOTER, size=16, color=MUTED, nw=True, role="footer")
    new = s.els[start:]
    del s.els[start:]
    s.els[:0] = new


def cap(s, x, y, w, text, **st):
    """Chú thích của hình: 20 px."""
    st = {**dict(size=20, color=INK2), **st}
    size = st.pop("size")
    return s.text(x, y, w, size * 1.28 * (1 + (text.count("\n") if isinstance(text, str) else 0)), text, size=size, **st)


def dot_band(s, values, y, c_ok, c_late, alt):
    """Dải 1.500 chấm tràn ngang trang: mỗi cột 12 hồ sơ, chạy từ trái sang phải."""
    rows, pitch = 12, W / 125
    ok, late = [], []
    for i, t in enumerate(values):
        p = ((i // rows + .5) * pitch, (i % rows + .5) * pitch)
        (late if t > 7 else ok).append(p)
    h = rows * pitch
    with s.at(0, "wipeL", delay=0, dur=.9):
        s.dots(0, y, W, h, ok, 3.1, c_ok, alt=alt, name="Hồ sơ đúng hạn")
    with s.at(0, "wipeL", delay=.25, dur=.85):
        s.dots(0, y, W, h, late, 3.1, c_late, alt="Các hồ sơ trễ cam kết trong dải chấm", name="Hồ sơ trễ hạn")


def node(s, x, y, d=26, ring=NAVY, fill=WHITE, wpx=5):
    return s.oval(x, y, d, fill, line=(ring, wpx))


def check_icon(s, x, y, d, color):
    """Vòng tròn đầy có dấu kiểm: đạt."""
    s.oval(x + d / 2, y + d / 2, d, color)
    s.path(x + d * .27, y + d * .32, d * .46, d * .36, [("M", 0, d * .19), ("L", d * .16, d * .36), ("L", d * .46, 0)],
           stroke=WHITE, sw=4, name="Dấu kiểm")


def half_icon(s, x, y, d, color):
    """Vòng tròn tô nửa: đạt có điều kiện."""
    k = .5523 * d / 2
    r = d / 2
    s.path(x, y, r, d, [("M", r, 0), ("C", r - k, 0, 0, r - k, 0, r), ("C", 0, r + k, r - k, d, r, d), ("Z",)],
           fill=color, name="Nửa vòng")
    s.oval(x + r, y + r, d - 4, "none", line=(color, 4))


def hump(w, h):
    """Đường khái niệm: biên p − c đi lên, P(thắng) đi xuống, tích của hai đường có đỉnh. Không mang số liệu."""
    n = 60
    P = lambda t: 1 / (1 + math.exp(9 * (t - .60)))
    prod = [(i / n, (i / n) * P(i / n)) for i in range(n + 1)]
    pk = max(prod, key=lambda q: q[1])
    margin = [("M", 0, h), ("L", w, h * .06)]
    win = [("M" if i == 0 else "L", i / n * w, h - P(i / n) * h * .94) for i in range(n + 1)]
    prof = [("M" if i == 0 else "L", t * w, h - v / pk[1] * h * .74) for i, (t, v) in enumerate(prod)]
    return margin, win, prof, (pk[0] * w, h - h * .74)


# Mười hồ sơ minh họa: (đường kính = giá trị kỳ vọng, còn kịp hạn?)
QUEUE = [(24, True), (40, False), (34, True), (18, True), (44, True), (30, False), (22, True), (48, True), (28, True), (38, True)]
QUEUE_G2 = sorted(range(10), key=lambda i: (not QUEUE[i][1], -QUEUE[i][0]))     # kịp hạn trước, giá trị cao trước


def queue_token(s, i, cx, cy, scale=1.0, mv=None):
    d, ok = QUEUE[i]
    d *= scale
    if ok:
        s.oval(cx, cy, d, CYAN, name=f"Hồ sơ {i + 1}", mv=mv)
    else:
        s.oval(cx, cy, d - 4 * scale, WHITE, line=(RED, max(2.5, 4 * scale)), name=f"Hồ sơ {i + 1} (không còn kịp hạn)", mv=mv)


# ================================================================ nội dung từng slide
def school_head(s):
    with s.panel(M, 44, 64, 64, WHITE, r=10):
        s.image(M + 6, 50, 52, 52, "logo", "Logo Trường Đại học Bách Khoa")
    s.text(M + 84, 48, 900, 28, "TRƯỜNG ĐẠI HỌC BÁCH KHOA - ĐHQG-HCM", size=20, bold=True, color=WHITE, nw=True)
    s.text(M + 84, 76, 900, 28, "Khoa Quản lý Công nghiệp", size=20, color=SOFT, nw=True)


def s01(n, rfq):
    s = Slide("bia", "cover", title="Ứng dụng khai phá dữ liệu trong dự báo thời gian xử lý và tối ưu hóa giá báo thầu",
              notes=n, bg=NAVY)
    dot_band(s, [t for _, _, t in sorted(rfq)], 582, DIM, YEL,
             "Dải 1.500 chấm, mỗi chấm một hồ sơ báo giá, xếp theo ngày tiếp nhận; chấm vàng là 565 hồ sơ trễ cam kết")
    school_head(s)
    s.text(M, 160, CW, 26, "ĐỒ ÁN TỐT NGHIỆP · KỸ THUẬT CÔNG NGHIỆP", size=18, bold=True, color=YEL, ls=1.8, nw=True)
    s.text(M, 194, CW, 132, [[R("Ứng dụng khai phá dữ liệu trong dự báo")], [R("thời gian xử lý và tối ưu hóa giá báo thầu")]],
           size=54, tag="h1", bold=True, color=WHITE, lh=1.2)
    s.text(M, 336, CW, 40, "tại doanh nghiệp phân phối vật tư công nghiệp B2B", size=28, color=SOFT, nw=True)
    for x, lab, val in [(M, "HỌC VIÊN", "Chu Thái Nguyên · 2470590"),
                        (M + 400, "GIẢNG VIÊN HƯỚNG DẪN", "TS. Nguyễn Vạng Phúc Nguyên"),
                        (M + 860, "THỜI GIAN", "Tháng 01/2027")]:
        s.text(x, 428, 380, 22, lab, size=16, bold=True, color=SOFT, ls=1.4, nw=True)
        s.text(x, 452, 400, 32, val, size=24, color=WHITE, nw=True)
    s.text(M, 540, CW, 26, "Mỗi chấm là một hồ sơ báo giá thực, xếp theo ngày tiếp nhận. Chấm vàng: trễ cam kết 7 ngày.",
           size=20, color=SOFT, nw=True)
    return s


STAGES = [("Sales", "Tiếp nhận", .8), ("WBS", "Phân rã kỹ thuật", 1.7), ("Supply Chain", "Nguồn cung", 1.2),
          ("Pricing", "Tính giá", 2.1)]


def s02(n, _):
    s = Slide("boi-canh", "content", "Bối cảnh", "Khoảng 39 quyết định giá mỗi ngày, qua bốn khâu nội bộ", n)
    cap(s, M, 136, 520, "Thời gian trung vị mỗi khâu (ngày làm việc)")
    y = 424
    s.text(M, 352, 120, 54, "Yêu cầu\nbáo giá", size=20, color=INK2, lh=1.25)
    s.text(W - M - 100, 352, 100, 54, "Báo giá\ngửi khách", size=20, color=INK2, lh=1.25, align="r")
    s.line(M, y, W - M, y, color=G25, wpx=4)
    s.conveyor(M + 12, W - M - 12, y, 16, 12, CYAN, 3.6)
    node(s, M + 12, y)
    s.oval(W - M - 12, y, 26, NAVY)
    for i, (name, sub, v) in enumerate(STAGES):
        cx, hi = 250 + 260 * i, name == "Pricing"
        h = v * 92
        with s.at(0, "wipeB", delay=.15 * i, dur=.6):
            s.box(cx - 74, y - 12 - h, 148, h, NAVY if hi else TINT, name=f"Trung vị {name}")
        s.text(cx - 80, y - 12 - h - 58, 160, 56, fx_num(v, 1), size=46, bold=True, color=NAVY, align="c", lh=1.2, nw=True)
        s.text(cx - 120, y + 20, 240, 34, name, size=26, bold=True, color=NAVY, align="c", nw=True)
        s.text(cx - 120, y + 52, 240, 26, sub, size=20, color=MUTED, align="c", nw=True)
    with s.at(1, "wipeL", dur=.7):
        yy = 530
        s.line(M, yy, 392, yy, color=RED, wpx=3)
        s.line(888, yy, W - M, yy, color=RED, wpx=3)
        s.box(M, yy - 10, 3, 20, RED)
        s.box(W - M - 3, yy - 10, 3, 20, RED)
        s.text(392, yy - 17, 496, 34, "Cam kết phản hồi (SLA): 7 ngày làm việc", size=24, bold=True, color=RED, align="c", nw=True)
    with s.at(2, "fade"):
        for i, (v, lab) in enumerate([("1.500", "hồ sơ báo giá (RFQ)"), ("8.249", "dòng hàng"),
                                      ("220", "khách hàng"), ("299", "ngày quan sát")]):
            x = M + i * 300
            s.text(x, 562, 250, 60, v, size=50, bold=True, color=NAVY, lh=1.2, nw=True)
            s.text(x, 622, 280, 28, lab, size=22, color=INK2, nw=True)
    return s


def s03(n, rfq):
    s = Slide("van-de", "content", "Vấn đề", "Hồ sơ trễ hạn, còn giá chào gần như không đổi theo cạnh tranh", n)
    x0, yb, day, pitch = M, 566, 36, 6
    cap(s, M, 136, 740, "Mỗi chấm là một hồ sơ thực, xếp theo tổng thời gian xử lý (ngày làm việc)", nw=True)
    bins = {}
    for _, _, t in sorted(rfq, key=lambda r: r[2]):
        bins.setdefault(min(40, math.ceil(t / .5 - 1e-9) - 1), []).append(t)
    ok, late = [], []
    top, wid = 48 * pitch, 41 * 18
    for b, ts in bins.items():
        for j, t in enumerate(ts):
            (late if t > 7 else ok).append(((b * 3 + j % 3 + .5) * pitch, top - (j // 3 + .5) * pitch))
    with s.at(0, "wipeL", delay=.1, dur=1.0):
        s.dots(x0, yb - top, wid, top, ok + late, 2.5, DOT_OK, name="1.500 hồ sơ",
               alt="Biểu đồ chấm: phân bố tổng thời gian xử lý của 1.500 hồ sơ, đỉnh quanh 5 đến 5,5 ngày, đuôi kéo tới trên 20 ngày")
    s.box(x0, yb, wid, 2, G40, name="Trục thời gian")
    for d in (0, 5, 10, 15, 20):
        s.text(x0 + d * day - 30, yb + 6, 60, 24, str(d), size=18, color=MUTED, align="c", nw=True)
    xs = x0 + 7 * day
    s.line(xs, 196, xs, yb, color=INK, wpx=2.5, dash=True)
    s.text(xs - 178, 192, 168, 28, "Cam kết 7 ngày", size=20, bold=True, align="r", nw=True)
    xm = x0 + 6.2 * day
    s.line(xm, yb + 2, xm, yb + 44, color=NAVY, wpx=2.5)
    s.text(xm + 10, yb + 30, 520, 30, [R("Trung vị 6,20 ngày", bold=True, color=NAVY), R(", chỉ còn 0,8 ngày dự phòng")],
           size=22, nw=True)
    with s.at(1, "wipeL", dur=.8):
        s.dots(x0, yb - top, wid, top, late, 2.5, RED, name="565 hồ sơ trễ", alt="565 hồ sơ vượt 7 ngày, tô đỏ")
    with s.at(1, "pop", delay=.35):
        s.text(xs + 36, 164, 420, 118, "37,67%", size=98, bold=True, color=RED, lh=1.2, nw=True, count=(37.67, 2, "", "%"))
        s.text(xs + 40, 280, 420, 34, "hồ sơ trễ cam kết (565 / 1.500)", size=24, color=INK, nw=True)
    xr, wr = 852, 364
    with s.at(2, "fade"):
        s.box(826, 140, 1, 508, HAIR, name="Vạch ngăn")
        s.text(xr, 132, wr, 34, [R("Tỷ lệ thắng giảm "), R("22,10", color=RED), R(" điểm %")], size=24, tag="h3", bold=True, nw=True)
        s.text(xr, 388, wr, 34, [R("Markup chỉ đổi "), R("0,35", color=NAVY), R(" điểm %")], size=24, tag="h3", bold=True, nw=True)
        s.text(xr, 624, wr, 26, "Cường độ cạnh tranh", size=18, color=MUTED, align="c", nw=True)
    cats = ["Thấp", "Trung bình", "Cao"]
    with s.at(2, "wipeB", delay=.15, dur=.7):
        s.chart(xr, 170, wr, 200, dict(
            kind="col", cats=cats, series=[dict(name="Tỷ lệ thắng (%)", values=[74.94, 62.84, 52.84], colors=[G25, G25, RED])],
            fmt='0","00', scale=100, d=2, vmin=0, vmax=7494, plot=(6, 32, wr - 12, 134), gap=60, cat_font=18, val_font=20,
            alt="Tỷ lệ thắng theo cường độ cạnh tranh: thấp 74,94%, trung bình 62,84%, cao 52,84%"))
        s.chart(xr, 426, wr, 200, dict(
            kind="col", cats=cats, series=[dict(name="Hệ số markup", values=[1.2705, 1.2690, 1.2671], colors=[G25, G25, NAVY])],
            fmt='0","0000', scale=10000, d=4, vmin=0, vmax=12705, plot=(6, 32, wr - 12, 134), gap=60, cat_font=18, val_font=20,
            alt="Hệ số markup theo cường độ cạnh tranh: thấp 1,2705, trung bình 1,2690, cao 1,2671"))
    return s


def s04(n, _):
    s = Slide("cau-hoi", "content", "Câu hỏi nghiên cứu", "Ba bài toán nối tiếp và hai giả thuyết kiểm định", n)
    bts = [("BT1", "Thời gian xử lý", "Biến động thời gian nằm ở khâu nào, vì sao?"),
           ("BT2", "Xác suất thắng", "Yếu tố nào quyết định thắng hay thua?"),
           ("BT3", "Giá chào", "Giá nào cho lợi nhuận kỳ vọng cao nhất?")]
    links = ["thời gian dự báo", "P(thắng) hiệu chuẩn"]
    for i, (code, name, q) in enumerate(bts):
        x = M + i * 436
        with s.at(0, "fade", delay=.25 * i):
            s.text(x, 134, 200, 80, code, size=64, bold=True, color=CYAN, lh=1.2, nw=True)
            s.text(x, 214, 290, 38, name, size=28, tag="h3", bold=True, color=NAVY, nw=True)
            s.text(x, 254, 286, 70, q, size=24)
        if i < 2:
            with s.at(0, "wipeL", delay=.25 * i + .15):
                s.line(x + 206, 176, x + 412, 176, color=NAVY, wpx=4, arrow=True)
                s.text(x + 206, 186, 196, 28, links[i], size=20, color=INK2, align="c", nw=True)
    hyps = [("H1", "Giá cân bằng Nash cho lợi nhuận cao hơn định giá best-response."),
            ("H2", "Cộng giá bóng năng lực (capacity shadow price) vào giá chào vừa tăng lợi nhuận vừa giảm trễ hạn.")]
    with s.at(1, "fade"):
        s.text(M, 362, CW, 32, "BT3 kiểm định hai giả thuyết phát biểu trước, có thể bị bác bỏ", size=24, bold=True, color=NAVY, nw=True)
    for i, (code, t) in enumerate(hyps):
        x = M + i * 588
        with s.at(i + 1, "wipeL", delay=.1):
            with s.panel(x, 408, 564, 226, NAVY, r=8):
                s.text(x + 32, 428, 120, 62, code, size=48, bold=True, color=YEL, lh=1.2, nw=True)
                s.text(x + 32, 496, 500, 116, t, size=26, color=WHITE, lh=1.32)
                if i == 0:
                    s.text(x + 232, 442, 300, 36, "Nash  >  best-response ?", size=24, color=SOFT, align="r", nw=True)
                else:
                    s.text(x + 290, 442, 162, 36, "giá chào  +", size=24, color=SOFT, align="r", nw=True)
                    s.oval(x + 486, 460, 44, YEL, name="Giá bóng", label=("λ", dict(size=28, bold=True, color=NAVY)))
                    s.text(x + 512, 442, 20, 36, "?", size=24, color=SOFT, align="r", nw=True)
    return s


CRISP = [("Hiểu nghiệp vụ", 1), ("Hiểu dữ liệu", 1), ("Chuẩn bị dữ liệu", 1), ("Mô hình hóa", -1), ("Đánh giá", -1), ("Triển khai", -1)]


def crisp_ring(s, cx, cy, r=56, d=28):
    """Vòng CRISP-DM sáu pha, đi theo chiều kim đồng hồ từ pha 1 ở góc trên bên phải."""
    pts = [(cx + r * math.sin(math.radians(a)), cy - r * math.cos(math.radians(a))) for a in (30, 90, 150, 210, 270, 330)]
    for i, (x, y) in enumerate(pts):
        x2, y2 = pts[(i + 1) % 6]
        ux, uy, g = (x2 - x) / r, (y2 - y) / r, d / 2 + 2
        s.line(x + ux * g, y + uy * g, x2 - ux * g, y2 - uy * g, color=CYAN, wpx=2.5, arrow=True)
    s.text(cx - 34, cy - 12, 68, 24, "6 pha", size=18, bold=True, color=BLUE, align="c", va="m", nw=True)
    for i, ((x, y), (name, side)) in enumerate(zip(pts, CRISP)):
        s.oval(x, y, d, BLUE, name=f"Pha {i + 1}", label=(str(i + 1), dict(size=18, bold=True, color=WHITE)))
        s.text(x + d / 2 + 8 if side > 0 else x - d / 2 - 8 - 150, y - 14, 150, 28, name, size=20, color=INK,
               align="l" if side > 0 else "r", va="m", nw=True)


def s05(n, _):
    s = Slide("phuong-phap", "content", "Phương pháp và dữ liệu", "Hai trục phương pháp trên dữ liệu hai cấp", n)
    y1, y2 = 184, 248
    s.text(M, 138, 300, 26, "TRỤC 1 · CRISP-DM", size=18, bold=True, color=BLUE, ls=1, nw=True)
    ax1 = [(76, "BT1", "Hồi quy theo từng khâu, sai số vững HC3"),
           (276, "BT2", "Logistic sáu nhóm biến, hiệu chuẩn; đối chứng XGBoost")]
    ax2 = [(510, "BT3", "Tối đa (p − c) · P(thắng | p, x)"),
           (692, "H1, H2", "Kiểm định có nhánh giả dược (placebo)"),
           (874, "Mô phỏng", "Phát lại 1.500 hồ sơ thực"),
           (1056, "A/B", "Thiết kế thử nghiệm ba nhánh")]
    s.path(76, y1, 380, y2 - y1, [("M", 0, 0), ("L", 356, 0), ("L", 380, 24)], stroke=CYAN, sw=8, name="Trục 1")
    for x, code, d in ax1:
        node(s, x, y1, ring=CYAN)
        s.text(x - 12, y1 + 22, 170, 36, code, size=26, tag="h3", bold=True, color=NAVY, nw=True)
        s.text(x - 12, y1 + 56, 190, 86, d, size=20, color=INK2, lh=1.25)
    crisp_ring(s, 268, 408)
    with s.at(1, "wipeL", dur=.8):
        s.text(498, 138, 700, 26, "TRỤC 2 · VẬN TRÙ HỌC, KINH TẾ LƯỢNG", size=18, bold=True, color=NAVY, ls=1, nw=True)
        s.text(498, 166, 420, 28, "nhận thời gian dự báo và P(thắng)", size=20, color=INK2, nw=True)
        s.path(456, y1 + 24, W - M - 456, y2 - y1 - 24 + 4, [("M", 0, 0), ("L", 40, 40), ("L", W - M - 456, 40)], stroke=NAVY, sw=8, name="Trục 2")
        for x, code, d in ax2:
            node(s, x, y2)
            s.text(x - 12, y2 + 24, 176, 36, code, size=26, tag="h3", bold=True, color=NAVY, nw=True)
            s.text(x - 12, y2 + 58, 168, 84, d, size=20, color=INK2, lh=1.25)
        s.text(498, 408, 718, 62, [[R("Pha 6 chuyển kết quả dự báo sang trục 2.", bold=True, color=NAVY)],
                                   [R("Chọn giá, kiểm định và thử nghiệm nằm ngoài sáu pha của CRISP-DM.")]],
               size=20, color=INK2, lh=1.4, nw=True)
    k = CW / 8249
    w1, w2 = 6153 * k, 1366 * k
    w3 = CW - w1 - w2
    yb = 540
    with s.at(2, "fade"):
        s.text(M, yb - 44, CW, 32, [R("8.249 dòng hàng", bold=True, color=NAVY), R(" của 1.500 hồ sơ, nối từ ERP, CRM và Sourcing")],
               size=24, nw=True)
    with s.at(2, "wipeL", delay=.15, dur=.9):
        with s.panel(M, yb, w1, 56, NAVY):
            s.text(M + 24, yb, w1 - 40, 56, "6.153 dòng huấn luyện", size=28, bold=True, color=WHITE, va="m", nw=True)
        with s.panel(M + w1, yb, w2, 56, BLUE):
            s.text(M + w1 + 14, yb, w2 - 20, 56, "1.366 kiểm tra", size=24, bold=True, color=WHITE, va="m", nw=True)
        with s.panel(M + w1 + w2, yb, w3, 56, TRACK):
            s.text(M + w1 + w2 + 6, yb, w3 - 12, 56, "giá trị\nkhuyết", size=16, color=INK2, align="c", va="m", lh=1.15)
    with s.at(2, "fade", delay=.7):
        s.box(M, yb + 68, w1 + w2, 2, G40)
        s.box(M, yb + 62, 2, 14, G40)
        s.box(M + w1 + w2 - 2, yb + 62, 2, 14, G40)
        s.text(M, yb + 80, CW, 32, [R("7.519 dòng của 1.475 hồ sơ", bold=True, color=NAVY),
                                     R(" sau làm sạch; tách 80/20 theo hồ sơ để tránh rò rỉ")], size=24, nw=True)
    return s


def s06(n, _):
    s = Slide("bt1", "content", "Kết quả · BT1 thời gian xử lý", "Biến động thời gian đến từ độ phức tạp chung của hồ sơ", n)
    cap(s, M, 134, CW, [R("Hệ số biến thiên (CV) theo khâu: "), R("chỉ Sales khác biệt với cả ba khâu còn lại", bold=True, color=INK),
                        R(" (bootstrap 2.000 lần)")], nw=True)
    for i, (nm, v) in enumerate([("Sales", .760), ("Pricing", .521), ("Supply Chain", .498), ("WBS", .478)]):
        x, w = M + i * 294, 270
        s.text(x, 170, 170, 40, nm, size=24, color=INK2, va="b", nw=True)
        s.text(x + w - 110, 164, 110, 46, fx_num(v, 3), size=34, bold=True, color=RED if i == 0 else INK2, align="r", va="b", nw=True)
        s.box(x, 218, w, 12, TRACK, name="Nền")
        with s.at(0, "wipeL", delay=.1 * i, dur=.6):
            s.box(x, 218, w * v / .760, 12, RED if i == 0 else G40, name=f"CV {nm}")
    y = 306
    parts = [("Hiệp phương sai giữa các khâu", 47.4, NAVY), ("Pricing", 25.3, RAMP[0]), ("WBS", 12.0, RAMP[1]),
             ("Sales", 8.7, RAMP[2]), ("Supply Chain", 6.7, RAMP[3])]
    with s.at(1, "fade"):
        cap(s, M, 266, CW, "Phương sai của tổng thời gian bốn khâu (%)")
    with s.at(1, "wipeL", delay=.15, dur=1.0):
        x = M
        for i, (nm, v, col) in enumerate(parts):
            w = CW * v / 100.1
            with s.panel(x, y, w - (0 if i == 4 else 3), 92, col):
                if i == 0:
                    s.text(x + 24, y, 170, 92, "47,4%", size=56, bold=True, color=YEL, va="m", nw=True)
                    s.text(x + 200, y, w - 220, 92, "hiệp phương sai:\ncác khâu cùng chậm với nhau", size=22, color=WHITE, va="m", lh=1.25)
                else:
                    s.text(x + 4, y, w - 11, 92, fx_num(v, 1), size=24, bold=True, color=NAVY, va="m", align="c", nw=True)
            if i:
                if i == 4:
                    s.text(W - M - 120, y + 98, 120, 24, nm, size=18, color=INK2, align="r", nw=True)
                else:
                    s.text(x - 20 - (6 if i == 3 else 0), y + 98, w + 37, 24, nm, size=18, color=INK2, align="c", nw=True)
            x += w
    with s.at(2, "fade"):
        s.text(M, 462, 540, 70, "0,619 ngày", size=54, bold=True, color=NAVY, lh=1.25, nw=True)
        s.text(M, 536, 530, 96, "thêm cho mỗi lần làm rõ bản vẽ tại Pricing; đây là biến mạnh nhất ở cả bốn khâu", size=24)
    with s.at(3, "fade"):
        s.box(M + 570, 472, 1, 160, HAIR, name="Vạch ngăn")
        s.text(M + 600, 462, 540, 70, "0,84 ngày", size=54, bold=True, color=NAVY, lh=1.25, nw=True)
        s.text(M + 600, 536, 552, 96, "sai số dự báo ngoài lớp (MAE). Giữ thang gốc với sai số vững HC3, không lấy log: "
                                      "Breusch-Pagan p = 0,609", size=24)
    return s


COEF = [("Giá so với kỳ vọng của khách", .838), ("Chất lượng nhà cung cấp", .410), ("Tồn kho cam kết giao", .285),
        ("Chứng nhận PPAP", .285), ("Khách hàng hiện hữu", .240), ("Phân hạng khách hàng", .143),
        ("Nhà cung cấp trong nước", .116), ("Thời gian dự báo (BT1)", -.093), ("Cường độ cạnh tranh", -.133),
        ("Độ sâu hàng đợi Pricing", -.222)]


def s07(n, _):
    s = Slide("bt2", "content", "Kết quả · BT2 xác suất thắng", "Giá quan trọng nhất, nhưng yếu tố phi giá cũng đủ dự báo", n)
    X = lambda a: M + (a - .5) / .5 * 376
    ys = 330
    cap(s, M, 134, 380, "AUC trên tập kiểm tra")
    s.text(M, 156, 380, 112, "0,781", size=92, bold=True, color=NAVY, lh=1.2, nw=True, count=(.781, 3, "", ""))
    s.text(M, 262, 390, 28, "KTC 95% [0,758; 0,805] · Brier 0,181", size=20, color=INK2, nw=True)
    s.box(M, ys - 4, 376, 8, TRACK, r=4, name="Thang AUC 0,5 đến 1,0")
    s.box(X(.70), ys - 4, X(1.0) - X(.70), 8, SKY, r=4, name="Từ ngưỡng 0,70")
    s.box(X(.70) - 1, ys - 14, 2, 28, INK, name="Ngưỡng 0,70")
    s.text(X(.70) - 150, ys + 16, 156, 26, "ngưỡng 0,70", size=18, color=INK2, align="r", nw=True)
    s.text(M, ys + 16, 40, 26, "0,5", size=18, color=MUTED, nw=True)
    s.text(M + 326, ys + 16, 50, 26, "1,0", size=18, color=MUTED, align="r", nw=True)
    s.line(X(.781), 296, X(.781), ys - 12, color=NAVY, wpx=2.5)
    s.oval(X(.781), ys, 22, NAVY, line=(WHITE, 3), name="AUC đầy đủ")
    with s.at(2, "fade"):
        s.oval(X(.719), ys, 22, CYAN, line=(WHITE, 3), name="AUC khi bỏ biến giá")
        s.line(X(.719), ys + 12, X(.719), 392, color=CYAN, wpx=2.5)
        s.text(M, 386, 380, 76, "0,719", size=60, bold=True, color=BLUE, lh=1.25, nw=True, count=(.719, 3, "", ""))
        s.text(M, 460, 380, 34, "khi bỏ toàn bộ biến giá", size=24, nw=True)
        s.text(M, 536, 384, 104, "Hệ số hàng đợi và thời gian là liên hệ\ncó điều kiện trên dữ liệu quan sát,\nchưa phải nhân quả.",
               size=20, color=INK2)
    xc, wc = 500, W - M - 500
    with s.at(1, "fade"):
        cap(s, xc, 134, wc, "Hệ số logistic chuẩn hóa: 10/13 biến có ý nghĩa ở mức 5%", nw=True)
        for x, c, t in [(xc, NAVY, "Giá"), (xc + 90, CYAN, "Phi giá, tăng khả năng thắng"), (xc + 392, RED, "Giảm khả năng thắng")]:
            s.box(x, 174, 16, 16, c, name="Chú giải")
            s.text(x + 24, 168, 290, 28, t, size=20, color=INK2, nw=True)
    with s.at(1, "wipeL", delay=.2, dur=1.0):
        s.chart(xc, 206, wc, 440, dict(
            kind="bar", cats=[c for c, _ in COEF],
            series=[dict(name="Hệ số chuẩn hóa", values=[v for _, v in COEF],
                         colors=[NAVY] + [CYAN] * 6 + [RED] * 3)],
            fmt='"+"0","000;"−"0","000', scale=1000, d=3, plus=True, vmin=-480, vmax=860, plot=(256, 2, 392, 436), gap=62,
            cat_font=20, val_font=20,
            alt="Hệ số logistic chuẩn hóa: " + "; ".join(f"{c} {fx_num(v, 3, True)}" for c, v in COEF)))
    return s


UPLIFT = [("CBPO", "kẹp biên 36%", 13.91, (9.05, 18.99)), ("Nash C", "kẹp biên 32%", 10.45, (5.53, 15.48)),
          ("Nash A", "kẹp biên 85%", 4.06, None), ("Cost-plus", "markup trung vị", .27, None)]


def s08(n, _):
    s = Slide("bt3", "content", "Kết quả · BT3 giá chào", "Định giá theo xác suất thắng: +13,91% lợi nhuận kỳ vọng", n)
    w, h, x0, y0 = 420, 300, M, 214
    margin, win, prof, (px, py) = hump(w, h)
    cap(s, M, 134, 470, "Minh họa: chọn giá tại đỉnh lợi nhuận kỳ vọng", nw=True)
    s.box(x0 + w * .22, y0 - 6, w * .54, h + 6, BAND, name="Dải giá lịch sử P5-P95")
    s.text(x0 + w * .22, y0 - 34, w * .54, 26, "dải P5-P95", size=18, color=MUTED, align="c", nw=True)
    s.path(x0, y0, w, h, margin, stroke=G40, sw=3, name="Biên p − c")
    s.path(x0, y0, w, h, win, stroke=G40, sw=3, dash=True, name="P(thắng)")
    with s.at(0, "wipeL", delay=.3, dur=.8):
        s.path(x0, y0, w, h, prof, stroke=NAVY, sw=6, name="Lợi nhuận kỳ vọng",
               alt="Đường khái niệm: lợi nhuận kỳ vọng có một đỉnh giữa biên lợi nhuận tăng và xác suất thắng giảm theo giá")
    s.box(x0, y0 + h, w + 10, 2, G40, name="Trục giá")
    s.text(x0 + w * .82, y0 + 4, 100, 26, "p − c", size=20, color=INK2, align="l", nw=True)
    s.text(x0 + 6, y0 - 6, 110, 26, "P(thắng)", size=20, color=INK2, nw=True)
    s.line(x0 + px, y0 + py + 10, x0 + px, y0 + h, color=NAVY, wpx=2, dash=True)
    s.oval(x0 + px, y0 + py, 26, YEL, line=(NAVY, 5), name="Giá được chọn")
    s.text(x0 + px - 90, y0 + h + 6, 180, 28, "giá được chọn", size=20, bold=True, color=NAVY, align="c", nw=True)
    s.text(x0 + w - 60, y0 + h + 6, 76, 28, "giá p", size=20, color=MUTED, align="r", nw=True)
    s.text(M, 572, 470, 36, "E[π] = (p − c) · P(thắng | p, x)", size=26, bold=True, color=NAVY, nw=True)
    s.text(M, 612, 470, 30, "Giá chỉ chọn trong dải P5-P95 đã từng chào", size=20, color=INK2, nw=True)
    xr = 572
    with s.at(1, "pop"):
        s.text(xr, 126, 340, 100, "+13,91%", size=80, bold=True, color=NAVY, lh=1.2, nw=True, count=(13.91, 2, "+", "%"))
    with s.at(1, "fade", delay=.25):
        s.text(xr + 344, 138, 300, 76, "so với giá lịch sử\nKTC 95% [9,05; 18,99]", size=24, lh=1.35)
        s.text(xr, 226, 644, 32, [R("+11,74%", bold=True, color=NAVY), R(" so với kỳ vọng của chính mô hình tại giá lịch sử")],
               size=22, nw=True)
    with s.at(2, "fade"):
        s.box(xr, 282, 644, 1, HAIR, name="Vạch ngăn")
        cap(s, xr, 300, 644, "Uplift lợi nhuận kỳ vọng theo chính sách giá (%); vạch: KTC 95%", nw=True)
    with s.at(2, "wipeL", delay=.2, dur=1.0):
        s.chart(xr, 336, 644, 250, dict(
            kind="bar", cats=[f"{a} · {b}" for a, b, _, _ in UPLIFT],
            series=[dict(name="Uplift (%)", values=[v for _, _, v, _ in UPLIFT], colors=[NAVY, G25, G25, G25],
                         err=[e for _, _, _, e in UPLIFT])],
            fmt='"+"0","00', scale=100, d=2, plus=True, vmin=0, vmax=2000, plot=(242, 0, 322, 250), gap=70, cat_font=20, val_font=22,
            labels=False, alt="Uplift lợi nhuận kỳ vọng: CBPO +13,91% [9,05; 18,99]; Nash C +10,45% [5,53; 15,48]; Nash A +4,06%; Cost-plus +0,27%"))
    with s.at(2, "fade", delay=.6):
        for i, (_, _, v, _) in enumerate(UPLIFT):
            s.text(xr + 564, 336 + 62.5 * i + 14, 80, 34, fx_num(v, 2, True), size=24, bold=i == 0, color=NAVY if i == 0 else INK,
                   align="r", nw=True)
        s.text(xr, 602, 644, 34, [R("Nash B: "), R("−29,90%", bold=True, color=RED), R(", kẹp biên 100%, nằm ngoài thang của hình")],
               size=22, nw=True)
    return s


def stamp(s, x, y, w, text="BÁC BỎ"):
    with s.panel(x, y, w, 36, RED, r=4):
        s.text(x, y, w, 36, text, size=20, bold=True, color=WHITE, align="c", va="m", ls=1, nw=True)


def s09(n, _):
    s = Slide("h1-h2", "content", "Kết quả · kiểm định H1, H2", "Cả hai giả thuyết bị bác bỏ, và lý do chỉ ra hướng đi", n)
    # H1: độ dốc thật, vẽ từ cùng một mốc tại N = 2
    s.text(M, 134, 420, 36, [R("H1", color=RED), R("  Giá cân bằng tốt hơn?")], size=26, tag="h3", bold=True, color=NAVY, nw=True)
    with s.at(0, "pop", delay=.7):
        stamp(s, M + 420, 134, 112)
    x0, y0, w, h = M, 186, 330, 164
    lx = lambda N: x0 + w * math.log(N / 2) / math.log(2.5)
    span = math.log(2.5)
    s.box(x0, y0, 1, h + 14, G25, name="Trục dọc")
    s.box(x0, y0 + h + 14, w, 1, G25, name="Trục ngang")
    for N in (2, 3, 4, 5):
        s.text(lx(N) - 20 + (14 if N == 2 else 0), y0 + h + 18, 40, 24, str(N), size=18, color=MUTED, align="c", nw=True)
    s.text(x0 + w + 16, y0 + h + 18, 220, 24, "số đối thủ (thang log)", size=18, color=MUTED, nw=True)
    s.text(x0 + 10, y0 + h - 16, 170, 24, "biên giá (thang log)", size=18, color=MUTED, nw=True)
    for j, (lab, val, b, col, dash) in enumerate([("Giá lịch sử", "−0,0033", -.0033, RED, False), ("Giá tối ưu", "−0,37", -.3697, NAVY, False),
                                                  ("Lý thuyết", "−1", -1.0, G40, True)]):
        ye = y0 + 8 + (-b) * (h - 8)
        with s.at(0, "wipeL", delay=.15 * j, dur=.7):
            s.path(x0, y0 + 8, w, max(1, ye - y0 - 8), [("M", 0, 0), ("L", w, ye - y0 - 8)], stroke=col, sw=5, dash=dash, name=lab,
                   alt=f"{lab}: độ dốc log-log của biên giá theo số đối thủ {val}")
        s.text(x0 + w + 16, ye - 16, 220, 32, [R(val, bold=True, color=INK if col == G40 else col), R("  " + lab)], size=22, nw=True)
    s.text(M, 398, 548, 32, [R("Nash C thấp hơn CBPO "), R("3,46", bold=True), R(" điểm % [−4,30; −2,72]")], size=22, nw=True)
    # H2: khoảng tin cậy nằm trọn bên trái số 0
    xr = 668
    with s.at(1, "fade"):
        s.box(640, 140, 1, 288, HAIR, name="Vạch ngăn")
        s.text(xr, 134, 440, 36, [R("H2", color=RED), R("  Cộng giá bóng vào giá?")], size=26, tag="h3", bold=True, color=NAVY, nw=True)
        X = lambda v: xr + 20 + (v + .30) / .40 * 500
        s.text(xr, 184, 330, 72, "−0,18", size=58, bold=True, color=RED, lh=1.2, nw=True)
        s.text(xr + 170, 194, 380, 58, "điểm % so với giả dược\nKTC 95% [−0,27; −0,11]", size=22, lh=1.3)
        s.box(X(-.30), 312, 500, 2, G25, name="Trục")
        s.box(X(0) - 1.5, 272, 3, 62, INK, name="Mốc 0")
        s.text(X(0) - 120, 340, 240, 26, "0 = ngang giả dược", size=18, color=INK2, align="c", nw=True)
        s.text(X(-.30), 340, 200, 26, "thua giả dược", size=18, color=RED, nw=True)
        s.text(X(.10) - 130, 278, 130, 26, "hơn", size=18, color=MUTED, align="r", nw=True)
    with s.at(1, "wipeL", delay=.3, dur=.6):
        s.box(X(-.27), 308, X(-.11) - X(-.27), 10, RED, r=5, name="KTC 95%")
        s.oval(X(-.18), 313, 26, RED, line=(WHITE, 4), name="Ước lượng −0,18")
    with s.at(1, "pop", delay=.7):
        stamp(s, xr + 436, 134, 112)
    with s.at(1, "fade", delay=.4):
        s.text(xr, 398, 552, 32, [R("Trễ hạn vẫn "), R("40,68%", bold=True), R(" trên tập kiểm tra, ở mọi mức giá")], size=22, nw=True)
    # cơ chế: giá bóng phải đứng trước hàng đợi
    y = 566
    with s.at(2, "fade"):
        with s.panel(0, 452, W, 208, NAVY):
            s.text(M, 478, 400, 72, "Lúc ra giá, hồ sơ\nđã nằm trong hàng đợi.", size=26, color=WHITE, lh=1.28)
            s.text(M, 560, 400, 72, "Giá bóng phải dùng sớm hơn:\nđể xếp thứ tự.", size=26, bold=True, color=YEL, lh=1.28)
            s.line(520, y, 1196, y, color=LINE_D, wpx=4, arrow=True)
            for i in range(6):
                s.oval(748 + i * 34, y, 22, CYAN_D, name="Hồ sơ chờ")
            for cx, lab in [(596, "Sales-WBS"), (832, "hàng đợi"), (1016, "Pricing"), (1140, "giá chào")]:
                s.text(cx - 80, y + 26, 160, 28, lab, size=20, color=WHITE, align="c", nw=True)
            node(s, 596, y, ring=SOFT, fill=NAVY)
            node(s, 1016, y, ring=SOFT, fill=NAVY)
            s.path(1122, y - 74, 36, 36, [("M", 0, 0), ("L", 36, 36), ("M", 36, 0), ("L", 0, 36)], stroke=CORAL, sw=6,
                   name="Không đặt giá bóng ở đây")
    with s.at(2, "move", delay=.6, dur=1.3):
        s.oval(676, y - 56, 44, YEL, name="Giá bóng", mv=(1140 - 676, 0), label=("λ", dict(size=28, bold=True, color=NAVY)))
    with s.at(2, "fade", delay=1.7):
        s.line(676, y - 32, 676, y - 6, color=YEL, wpx=4, arrow=True)
        s.text(708, y - 69, 120, 26, "giá bóng", size=20, bold=True, color=YEL, nw=True)
    return s


def s10(n, _):
    s = Slide("mo-phong", "content", "Kết quả · mô phỏng liên kỳ", "Giá bóng tạo giá trị khi dùng để xếp thứ tự hồ sơ", n)
    ya, yb = 196, 294
    xs = [980 - i * 72 for i in range(10)]                   # vị trí phục vụ: thứ nhất gần Pricing nhất
    cap(s, M, 130, 200, "Minh họa")
    for yy in (ya, yb):
        s.line(296, yy, 1052, yy, color=G25, wpx=3, arrow=True)
    s.text(M, ya - 32, 220, 64, "Theo thứ tự đến\n(FIFO)", size=22, bold=True, color=INK2, va="m", lh=1.25)
    with s.panel(1064, ya - 34, 152, yb - ya + 68, NAVY, r=8):
        s.text(1064, ya - 34, 152, yb - ya + 68, "Pricing", size=26, bold=True, color=WHITE, align="c", va="m", nw=True)
    for k in range(10):
        queue_token(s, k, xs[k], ya)
    with s.at(1, "fade"):
        s.text(M, yb - 32, 220, 64, "Theo giá bóng\n(quy tắc G2)", size=22, bold=True, color=BLUE, va="m", lh=1.25)
    for pos, i in enumerate(QUEUE_G2):
        with s.at(1, "move", delay=.08 * pos, dur=1.0):
            queue_token(s, i, xs[pos], yb, mv=(xs[i] - xs[pos], ya - yb))
    s.oval(312, 142, 18, CYAN)
    s.oval(340, 142, 30, CYAN)
    s.text(364, 129, 330, 28, "càng to, lợi nhuận kỳ vọng càng cao", size=20, color=INK2, nw=True)
    s.oval(736, 142, 20, WHITE, line=(RED, 3.5))
    s.text(756, 129, 290, 28, "không còn kịp hạn", size=20, color=INK2, nw=True)
    # kết quả
    with s.at(2, "fade"):
        s.box(M, 346, CW, 1, HAIR, name="Vạch ngăn")
        cap(s, M, 362, 700, "Chênh lợi nhuận ròng sau chi phí trễ (điểm %), 200 lần lặp", nw=True)
        for x, c, t in [(M, NAVY, "C1 (thận trọng)"), (M + 190, CYAN, "C2 (cận trên)")]:
            s.box(x, 400, 16, 16, c, name="Chú giải")
            s.text(x + 24, 394, 170, 28, t, size=20, color=INK2, nw=True)
    with s.at(2, "wipeB", delay=.2, dur=.8):
        s.chart(M, 424, 700, 226, dict(
            kind="col", cats=["Đồng bộ so với giả dược", "Riêng phân luồng", "Riêng giá bóng trong giá"],
            series=[dict(name="C1 (thận trọng)", values=[1.91, 2.40, -.41], colors=[NAVY] * 3),
                    dict(name="C2 (cận trên)", values=[6.56, 7.10, -.41], colors=[CYAN] * 3)],
            fmt='"+"0","00;"−"0","00', scale=100, d=2, plus=True, vmin=-210, vmax=710, plot=(0, 26, 700, 166), gap=90, overlap=-8,
            cat_font=20, val_font=22,
            alt="Chênh lợi nhuận ròng C1 và C2: đồng bộ so với giả dược +1,91 và +6,56; riêng phân luồng +2,40 và +7,10; riêng giá bóng trong giá −0,41 và −0,41"))
    xr = 812
    with s.at(3, "fade"):
        s.box(xr - 24, 366, 1, 280, HAIR, name="Vạch ngăn")
        cap(s, xr, 362, 404, "Hồ sơ trễ cam kết (%)", nw=True)
    for j, (lab, v, col) in enumerate([("Hiện trạng", 37.67, RED), ("C1", 36.0, NAVY), ("C2", 32.2, CYAN)]):
        yy = 402 + j * 52
        with s.at(3, "wipeL", delay=.15 * j, dur=.7):
            s.text(xr, yy, 108, 40, lab, size=22, va="m", nw=True)
            s.box(xr + 112, yy, 200 * v / 37.67, 40, col, name=f"Tỷ lệ trễ {lab}")
            s.text(xr + 122 + 200 * v / 37.67, yy, 90, 40, fx_num(v, 2 if j == 0 else 1), size=26, bold=True, va="m", nw=True)
    with s.at(3, "fade", delay=.5):
        s.text(xr, 566, 404, 84, [[R("Đồng bộ hơn giả dược ở 200/200 lần lặp.", bold=True, color=NAVY)],
                                  [R("Đây là mô phỏng, cần thử nghiệm")], [R("A/B để xác nhận.")]], size=22, lh=1.28, nw=True)
    return s


def s11(n, _):
    s = Slide("muc-tieu", "backup", "Dự phòng · D6 đối chiếu mục tiêu", "Ba mục tiêu đạt, hai mục tiêu đạt có điều kiện", n)
    rows = [("MT1", "Dự báo thời gian, tìm khâu gây biến động", "MAE 0,84 ngày; Sales CV 0,760;\n47,4% phương sai là hiệp phương sai", "Đạt", GREEN),
            ("MT2", "Xác suất thắng có hiệu chuẩn", "AUC 0,781, vượt ngưỡng 0,70;\n10/13 hệ số có ý nghĩa, tất cả đúng dấu", "Đạt", GREEN),
            ("MT3", "Tối ưu giá,\nkiểm định H1", "+13,91% [9,05; 18,99];\nH1 bị bác bỏ", "Đạt phần giá", AMBER),
            ("MT4", "Giá bóng năng lực,\nkiểm định H2", "Trong giá: −0,18 điểm %. Phân luồng:\n+1,91 đến +6,56 (mô phỏng)", "Tách đôi", AMBER),
            ("MT5", "Phương án thử nghiệm A/B", "Ba nhánh, 382 hồ sơ mỗi nhánh,\n7,5 tháng", "Đạt ở mức thiết kế", GREEN)]
    for i, (code, name, det, tag, col) in enumerate(rows):
        y = 134 + i * 104
        if i:
            s.box(M, y, CW, 1, HAIR, name="Vạch ngăn")
        with s.at(0, "fade", delay=.14 * i):
            (check_icon if col == GREEN else half_icon)(s, M, y + 30, 44, GREEN if col == GREEN else YEL)
            s.text(M + 64, y, 80, 104, code, size=26, bold=True, color=NAVY, va="m", nw=True)
            s.text(M + 150, y, 336, 104, name, size=24, tag="h3", bold=True, color=NAVY, va="m", lh=1.25)
            s.text(M + 506, y, 440, 104, det, size=22, color=INK2, va="m", lh=1.3)
            s.text(M + 946, y, 206, 104, tag, size=22, bold=True, color=col, va="m", align="r", nw=True)
    return s


def s12(n, _):
    s = Slide("kien-nghi", "content", "Kiến nghị", "Bốn việc theo dòng chảy của hồ sơ", n)
    y, cw = 190, 264
    cx = [M + 294 * i + 24 for i in range(4)]
    s.line(0, y, W, y, color=G25, wpx=4)
    s.conveyor(-20, W + 20, y, 18, 12, CYAN, 3.6)
    for x, nm in [(cx[0], "Sales"), (356 - 40, "WBS"), (516, "Supply Chain"), (cx[3], "Pricing")]:
        node(s, x, y)
        s.text(x - 24, y - 56, 200, 30, nm, size=22, bold=True, color=NAVY, nw=True)
    s.box(cx[1] - 5, y - 26, 10, 52, YEL, name="Bộ lọc")
    s.text(cx[2] - 24, y - 56, 200, 30, "Hàng đợi", size=22, bold=True, color=INK2, nw=True)
    s.box(cx[2] - 20, y - 20, 190, 40, ICE, r=20, name="Hàng đợi")
    for i in range(6):
        s.oval(cx[2] + i * 30, y, 22, CYAN, name="Hồ sơ chờ")
    recs = [("Giảm làm rõ\nbản vẽ", "Chuẩn hóa yêu cầu kỹ thuật lúc tiếp nhận, cắt chính khối lượng\u00a0việc.", None),
            ("Bộ lọc phân luồng\ntheo giá bóng", "Đặt tại pha Sales-WBS theo quy tắc G2: chỉ xếp thứ tự, chưa từ chối hồ sơ.", "Đo bằng tỷ lệ trễ"),
            ("Không dùng giá để\nđiều tiết hàng đợi", "Bỏ mọi công thức giá có gắn hệ số hàng đợi.", None),
            ("Định giá theo\nxác suất thắng", "Cho hồ sơ đã xếp lịch; đặc\u00a0tả\u00a0C làm neo khi có từ 3\u00a0đối thủ.", "Đo bằng biên lợi nhuận")]
    for i, (hd, bd, kpi) in enumerate(recs):
        x = M + 294 * i
        with s.at(i, "fade"):
            s.line(cx[i], y + (28 if i == 1 else 18), cx[i], 252, color=RED, wpx=3)
            s.oval(cx[i], 274, 46, RED, name=f"Việc {i + 1}", label=(str(i + 1), dict(size=26, bold=True, color=WHITE)))
            s.text(x, 308, cw + 14, 70, hd, size=26, tag="h3", bold=True, color=NAVY, lh=1.25)
            s.text(x, 382, cw, 116, bd, size=22, color=INK2)
            if kpi:
                s.text(x, 498, cw + 14, 30, kpi, size=22, bold=True, color=BLUE, nw=True)
    with s.at(4, "wipeL", dur=.7):
        with s.panel(0, 550, W, 104, NAVY):
            s.text(M, 550, 220, 104, "Cần đo ngay", size=30, bold=True, color=YEL, va="m", nw=True)
            s.text(M + 220, 550, CW - 220, 104, "chi phí thực của một lần trễ (hòa vốn ≈ 149 USD)\nvà độ nhạy thời gian của khách hàng",
                   size=24, color=WHITE, va="m", lh=1.35)
    return s


def s13(n, _):
    s = Slide("lo-trinh", "backup", "Dự phòng · D7 kế hoạch thực hiện", "Lộ trình khoảng 15 tháng, có nhánh đối chứng", n)
    X = lambda m: M + m * 72
    s.box(M, 166, CW, 1, G25, name="Trục tháng")
    for m in (0, 3, 6, 9, 12, 15):
        s.box(X(m), 160, 1, 12, G40, name="Vạch tháng")
        s.text(X(m) - (0 if m == 0 else 40), 134, 80, 24, f"T{m}", size=18, color=MUTED, align="l" if m == 0 else "c", nw=True)
    y = 184

    def bar(a, b, yy, fill, text, col):
        with s.panel(X(a), yy, X(b) - X(a) - 3, 46, fill):
            s.text(X(a) + 14, yy, X(b) - X(a) - 24, 46, text, size=22, bold=True, color=col, va="m", nw=True)
    with s.at(0, "wipeL", delay=.1, dur=.6):
        bar(0, 1, y, INK2, "GĐ1", WHITE)
    with s.at(0, "wipeL", delay=.4, dur=.6):
        bar(1, 3, y, NAVY, "GĐ2", WHITE)
    lanes = [("Đối chứng: giữ hiện trạng", G25, INK), ("Can thiệp: định giá theo xác suất thắng", BLUE, WHITE),
             ("Giả dược: nâng giá đồng loạt", SKY, INK)]
    for j, (t, f, c) in enumerate(lanes):
        with s.at(1, "wipeL", delay=.15 * j, dur=.9):
            bar(3, 15.3, y + j * 52, f, t, c)
    with s.at(1, "wipeL", delay=.8, dur=.5):
        with s.panel(X(15.3), y, W - M - X(15.3), 46, MUTED):
            s.text(X(15.3), y, W - M - X(15.3), 46, "GĐ4", size=20, bold=True, color=WHITE, align="c", va="m", nw=True)
    with s.at(1, "fade", delay=.9):
        for m, al, hd, t in [(10.5, "c", "Tháng 7,5 của GĐ3", "kết luận về lợi nhuận"), (15.3, "r", "Tháng 12,3 của GĐ3", "kết luận về tỷ lệ thắng")]:
            s.line(X(m) - 3, y - 4, X(m) - 3, y + 172, color=RED, wpx=3)
            s.oval(X(m) - 3, y + 178, 20, RED, name="Mốc kết luận")
            x = X(m) - 133 if al == "c" else W - M - 270
            s.text(x, y + 194, 260 if al == "c" else 270, 58, [[R(hd, bold=True, color=RED)], [R(t)]], size=20, align=al, lh=1.3)
    cols = [("GĐ1 · Chuẩn bị", "1 tháng", "Xác nhận dữ liệu, đăng ký trước chỉ tiêu và quy\u00a0tắc\u00a0dừng", INK2, 0),
            ("GĐ2 · Thí điểm", "2 tháng", "Chạy bộ lọc G2, giảm làm rõ bản vẽ, đo chi phí trễ", NAVY, 0),
            ("GĐ3 · A/B ba nhánh", "7,5 đến 12,3 tháng", "382 hồ sơ mỗi nhánh, ngẫu nhiên hóa theo hồ sơ", BLUE, 1),
            ("GĐ4 · Triển khai", "liên tục", "Áp nhánh thắng; chỉ xét từ chối hồ sơ khi chi phí trễ vượt ≈\u00a0149\u00a0USD", MUTED, 1)]
    for i, (hd, dur, bd, col, st) in enumerate(cols):
        x = M + 294 * i
        with s.at(st, "fade", delay=.2 * (i % 2) + (.9 if st else 0)):
            s.box(x, 464, 262, 6, col, name="Màu giai đoạn")
            s.text(x, 480, 276, 34, hd, size=26, tag="h3", bold=True, color=NAVY, nw=True)
            s.text(x, 514, 270, 32, dur, size=24, bold=True, color=BLUE, nw=True)
            s.text(x, 550, 262, 96, bd, size=22, color=INK2)
    return s


def s14(n, _):
    s = Slide("gioi-han", "backup", "Dự phòng · D8 giới hạn", "Bốn giới hạn quyết định phạm vi của kết luận", n)
    s.text(M + 52, 132, 440, 24, "GIỚI HẠN", size=18, bold=True, color=MUTED, ls=1.4, nw=True)
    s.text(M + 580, 132, 560, 24, "CÁCH ĐỌC KẾT QUẢ", size=18, bold=True, color=MUTED, ls=1.4, nw=True)
    rows = [("Một doanh nghiệp, 299 ngày, dữ liệu ẩn danh có tiêm nhiễu", "Kết luận định tính bền hơn từng con số."),
            ("Không quan sát được giá của đối thủ", "Số đối thủ hiệu dụng là hiệu chỉnh, chưa phải nhận dạng."),
            ("Hệ số hàng đợi và thời gian là liên hệ có điều kiện", "Mô phỏng có thể đánh giá cao lợi ích của phân luồng."),
            ("Mô phỏng mới có một tầng", "C1 và C2 là một khoảng định hướng,\nkhông phải dự báo điểm.")]
    for i, (a, b) in enumerate(rows):
        y = 162 + i * 90
        s.box(M, y, CW, 1, HAIR, name="Vạch ngăn")
        with s.at(0, "fade", delay=.14 * i):
            s.text(M, y, 44, 90, str(i + 1), size=34, bold=True, color=RED, va="m", nw=True)
            s.text(M + 52, y, 446, 90, a, size=24, tag="h3", bold=True, color=NAVY, va="m", lh=1.25)
            s.line(M + 512, y + 45, M + 560, y + 45, color=G40, wpx=3, arrow=True)
            s.text(M + 580, y, 572, 90, b, size=24, va="m", lh=1.28)
    with s.at(1, "wipeL", dur=.7):
        with s.panel(0, 542, W, 112, NAVY):
            s.text(M, 542, 220, 112, "Bước kế tiếp", size=30, bold=True, color=YEL, va="m", nw=True)
            s.text(M + 220, 562, CW - 220, 34, "Ngẫu nhiên hóa thứ tự xử lý để đo trực tiếp độ nhạy thời gian của khách hàng",
                   size=24, bold=True, color=WHITE, nw=True)
            s.text(M + 220, 602, CW - 220, 32, "Xa hơn: đấu giá chấm điểm (Che, 1993), tối ưu giá ở cấp hồ sơ", size=22, color=SOFT, nw=True)
    return s


def s15(n, _):
    s = Slide("ket-luan", "content", "Kết luận", "Hai đòn bẩy cần chạy đồng bộ, không thay thế nhau", n)
    xl, xr, wc = M, 672, 544
    s.box(640, 140, 1, 372, HAIR, name="Vạch ngăn")
    w, h, y0 = 300, 104, 146
    _, _, prof, (px, py) = hump(w, h)
    with s.at(0, "wipeL", delay=.1, dur=.8):
        s.path(xl, y0, w, h, prof, stroke=NAVY, sw=6, name="Lợi nhuận kỳ vọng theo giá", alt="Biểu tượng: đường lợi nhuận kỳ vọng có đỉnh tại giá được chọn")
    s.box(xl, y0 + h, w, 2, G40, name="Trục giá")
    s.oval(xl + px, y0 + py, 24, YEL, line=(NAVY, 5), name="Giá được chọn")
    s.text(xl, 270, wc, 104, [[R("Giá điều khiển")], [R("biên lợi nhuận", color=CYAN)]], size=42, tag="h3", bold=True, color=NAVY, lh=1.2)
    s.text(xl, 384, wc, 80, "+13,91%", size=64, bold=True, color=NAVY, lh=1.2, nw=True)
    s.text(xl, 464, wc - 20, 32, "lợi nhuận kỳ vọng, KTC 95% [9,05; 18,99]", size=22, color=INK2, nw=True)
    yq = 200
    s.line(xr, yq, xr + 500, yq, color=G25, wpx=3, arrow=True)
    for pos, i in enumerate(QUEUE_G2):
        with s.at(0, "fade", delay=.3 + .05 * (9 - pos)):
            queue_token(s, i, xr + 454 - pos * 47, yq, scale=.84)
    s.text(xr, 270, wc, 104, [[R("Thứ tự xử lý điều khiển")], [R("năng lực", color=CYAN)]], size=42, tag="h3", bold=True, color=NAVY, lh=1.2)
    s.text(xr, 384, 210, 80, "37,67%", size=64, color=MUTED, lh=1.2, nw=True)
    s.line(xr + 226, 426, xr + 280, 426, color=NAVY, wpx=5, arrow=True)
    s.text(xr + 300, 384, 240, 80, "32,2%", size=64, bold=True, color=NAVY, lh=1.2, nw=True)
    s.text(xr, 464, wc, 32, "hồ sơ trễ trong mô phỏng C2 (C1: 36,0%)", size=22, color=INK2, nw=True)
    with s.at(1, "fade"):
        for i, (lab, t) in enumerate([("THỰC TIỄN", "Khung định giá, bộ lọc phân luồng, thiết kế A/B ba nhánh"),
                                      ("HỌC THUẬT", "Ranh giới dùng được của cân bằng thuần giá trên danh mục B2B dị chất"),
                                      ("PHƯƠNG PHÁP", "Giả thuyết đặt trước, tách tập theo hồ sơ, có nhánh giả dược")]):
            x = M + i * 398
            s.text(x, 532, 350, 26, lab, size=18, bold=True, color=RED, ls=1.4, nw=True)
            s.text(x, 560, 356, 92, t, size=22, color=INK, lh=1.3)
    return s


def s16(n, rfq):
    s = Slide("cam-on", "end", title="Xin cảm ơn Quý Thầy Cô", notes=n, bg=NAVY)
    dot_band(s, sorted(t for _, _, t in rfq), 582, DIM, YEL,
             "Cùng 1.500 chấm, xếp lại theo thời gian xử lý tăng dần; các hồ sơ trễ cam kết dồn về bên phải")
    school_head(s)
    s.text(M, 216, CW, 100, s.title, size=76, tag="h1", bold=True, color=WHITE, lh=1.2, nw=True)
    s.text(M, 322, CW, 40, "Em rất mong nhận được câu hỏi và góp ý của Hội đồng.", size=28, color=SOFT, nw=True)
    s.text(M, 428, CW, 34, "Chu Thái Nguyên · 2470590", size=24, bold=True, color=WHITE, nw=True)
    s.text(M, 462, CW, 34, "GVHD: TS. Nguyễn Vạng Phúc Nguyên", size=24, color=SOFT, nw=True)
    s.text(M, 540, CW, 26, "Vẫn 1.500 hồ sơ đó, xếp lại theo thời gian xử lý. Chấm vàng: 565 hồ sơ trễ cam kết.", size=20, color=SOFT, nw=True)
    return s


# ---------------------------------------------------------------- dự phòng
def d1(n, _):
    s = Slide("d1-nash", "backup", "Dự phòng · D1 ba đặc tả cân bằng", "Hai đặc tả suy biến, một đặc tả phục hồi", n)
    s.text(M, 134, CW, 38, [R("β*(c) = c + (c̄ − c) / N", bold=True, color=NAVY), R("   nghiệm dạng đóng, chi phí phân phối đều (Krishna, 2009)")],
           size=24, nw=True)
    s.table(M, 188, [140, 560, 160, 146, 146], [
        ["Đặc tả", "Cận trên chi phí c̄", "Uplift", "Kẹp biên", "Đọc"],
        ["Nash A", "Miền tuyệt đối chung cho cả nhóm vật liệu", "+4,06%", "85,4%", "Suy biến"],
        ["Nash B", "Miền tỷ lệ theo biến thiên của giá mục tiêu", "−29,90%", "100,0%", "Suy biến"],
        ["Nash C", "Cận dự trữ cấp dòng hàng, số đối thủ thực tế (CRM)", "+10,45%", "32,4%", "Phục hồi"],
        ["CBPO", "Tham chiếu: định giá theo xác suất thắng", "+13,91%", "36,4%", "Tốt nhất"],
    ], align=["l", "l", "r", "r", "l"], size=22, rh=62, bold_cols=(0, 2), inks={(2, 2): RED, (2, 3): RED, (1, 3): RED},
            alt="Ba đặc tả cân bằng và CBPO: uplift và tỷ lệ kẹp biên")
    s.text(M, 522, CW, 34, "Độ dốc ≈ −1 của đặc tả C là đồng nhất thức theo định nghĩa, không phải bằng chứng cho H1.", size=24)
    s.text(M, 562, CW, 34, "Khi chỉ có 2 đối thủ, 99% dòng hàng của đặc tả C chạm biên trên: chỉ dùng làm neo khi có từ 3 đối thủ.", size=24)
    return s


def d2(n, _):
    s = Slide("d2-hieu-chuan", "backup", "Dự phòng · D2 hiệu chuẩn và ROC", "Xác suất dự báo bám sát tỷ lệ thắng thực tế", n)
    for x, hd, pts, mk, xl, yl, alt in [
        (M, "Đường hiệu chuẩn: Brier 0,181", CALIB, True, "xác suất dự báo (10 nhóm phân vị)", "tỷ lệ thắng thực tế",
         "Đường hiệu chuẩn trên tập kiểm tra: mười điểm bám gần đường chéo"),
        (668, "ROC ngoài mẫu: AUC 0,781 [0,758; 0,805]", ROC, False, "tỷ lệ dương giả", "tỷ lệ dương thật",
         "Đường ROC ngoài mẫu, diện tích dưới đường cong 0,781")]:
        s.text(x, 134, 548, 34, hd, size=24, tag="h3", bold=True, color=NAVY, nw=True)
        s.text(x, 170, 548, 26, yl, size=20, color=INK2, nw=True)
        s.chart(x, 198, 548, 390, dict(kind="xy", pts=pts, markers=mk, color=NAVY, plot=(44, 10, 494, 340), alt=alt, name=hd))
        s.text(x + 44, 588, 494, 28, xl, size=20, color=INK2, align="c", nw=True)
    s.text(M, 624, CW, 30, "Tập kiểm tra 1.366 dòng hàng, tách theo hồ sơ (Hình 4.4). XGBoost đối chứng: AUC 0,784.", size=20, color=INK2, nw=True)
    return s


def d3(n, _):
    s = Slide("d3-chuyen-pha", "backup", "Dự phòng · D3 mặt phẳng chuyển pha", "Quy tắc G2 dương ở cả 30 ô của mặt phẳng chuyển pha", n)
    for j, (hd, grid, d) in enumerate([("G2, kịch bản C1", G2_C1, 2), ("G2, kịch bản C2", G2_C2, 1), ("G1, kịch bản C1", G1_C1, 2)]):
        x = M + j * 392
        cols = [48] + [64] * 5
        rows, fills, inks = [["k\\π"] + PHASE_PI], {}, {}
        for ri, k in enumerate(range(5, -1, -1)):
            rows.append([PHASE_K[k]] + [fx_num(v, d, True) for v in grid[k]])
            for ci, v in enumerate(grid[k]):
                t = math.sqrt(abs(v) / 26)
                fills[(ri + 1, ci + 1)] = mix(WHITE, NAVY if v > 0 else RED, .08 + .92 * t if v > 0 else .15 + 1.2 * t)
                inks[(ri + 1, ci + 1)] = ink_on(fills[(ri + 1, ci + 1)])
        s.text(x, 134, 368, 34, hd, size=24, tag="h3", bold=True, color=RED if j == 2 else NAVY, nw=True)
        s.table(x, 176, cols, rows, rh=49, align=["c"] * 6, size=18, bold_cols=(0,), fills=fills, inks=inks, head_fill=INK2, padx=4,
                alt=f"{hd}: chênh lệch lợi nhuận so với giả dược theo k và π_SLA")
    s.text(M, 540, CW, 30, [R("Cột: ", bold=True), R("chi phí một lần trễ π, từ 0,5 đến 5 lần biên lợi nhuận.  "),
                            R("Hàng: ", bold=True), R("hệ số nhân k cho độ nhạy thời gian.")], size=22, nw=True)
    s.text(M, 574, CW, 30, "Ô xanh: hơn giả dược. Ô đỏ: thua giả dược. G1 âm ở 15/30 ô, nên quy tắc xếp thứ tự phải tính đến hạn chót.", size=22, nw=True)
    s.text(M, 612, CW, 30, "Điểm % lợi nhuận gộp kỳ vọng hiện trạng, 30 lần lặp mỗi ô (Bảng 5.11, Hình 5.5).", size=20, color=INK2, nw=True)
    return s


def d4(n, _):
    s = Slide("d4-co-mau", "backup", "Dự phòng · D4 cỡ mẫu thử nghiệm A/B", "Thời gian chạy bị ràng buộc bởi chỉ tiêu bảo vệ tỷ lệ thắng", n)
    for i, (v, lab) in enumerate([("0,200", "ICC lợi nhuận"), ("1,818", "hiệu ứng thiết kế"), ("5,10", "dòng hàng mỗi hồ sơ"), ("152,5", "hồ sơ mỗi tháng")]):
        x = M + i * 294
        s.text(x, 130, 270, 62, v, size=50, bold=True, color=NAVY, lh=1.2, nw=True)
        s.text(x, 192, 270, 30, lab, size=22, color=INK2, nw=True)
    s.table(M, 248, [472, 190, 150, 190, 150], [
        ["Chỉ tiêu, hiệu ứng cần phát hiện", "2 nhánh: hồ sơ", "Tháng", "3 nhánh: hồ sơ", "Tháng"],
        ["Lợi nhuận, uplift 14% (mức CBPO)", "316", "4,1", "382", "7,5"],
        ["Lợi nhuận, uplift 5%", "2.476", "32,5", "2.998", "59,0"],
        ["Tỷ lệ thắng không giảm quá 5 điểm %", "516", "6,8", "625", "12,3"],
        ["Tỷ lệ thắng không giảm quá 3 điểm %", "1.434", "18,8", "1.737", "34,2"],
    ], align=["l", "r", "r", "r", "r"], size=22, rh=60,
            fills={(1, 3): ICE2, (1, 4): ICE2, (3, 3): ICE2, (3, 4): ICE2}, alt="Cỡ mẫu và thời gian chạy theo hiệu ứng cần phát hiện")
    s.text(M, 568, CW, 32, "Ô tô nền: cấu hình đề xuất. Số hồ sơ tính cho mỗi nhánh.", size=22, color=INK, nw=True)
    s.text(M, 606, CW, 32, "α = 0,05 (Bonferroni α/2 cho ba nhánh), công suất 0,80, ngẫu nhiên hóa theo hồ sơ (Bảng 5.13).", size=20, color=INK2, nw=True)
    return s


def d5(n, _):
    s = Slide("d5-gia-bong", "backup", "Dự phòng · D5 độ lớn của giá bóng", "Đủ để xếp thứ tự, chưa đủ để từ chối hồ sơ", n)
    s.table(M, 134, [560, 210, 382], [
        ["Đại lượng (Bảng 6.3)", "Giá trị", "Ghi chú"],
        ["Lợi nhuận kỳ vọng trung vị mỗi hồ sơ", "81.9 USD", "Theo CBPO, tập kiểm tra"],
        ["Giá bóng mỗi hồ sơ tại hàng đợi trung vị (Q = 9)", "9.65 USD", "11,8% lợi nhuận trung vị"],
        ["Hồ sơ có lợi nhuận dưới giá bóng", "9 / 295 = 3,1%", "Ứng viên từ chối"],
        ["Phần lợi nhuận / khối lượng của nhóm đó", "0,27% / 0,81%", "Gần như không giải phóng năng lực"],
        ["Chi phí một lần trễ để hòa vốn", "149 USD", "≈ 4,2 lần biên; cần số liệu kế toán"],
    ], rh=62, align=["l", "l", "l"], size=22, bold_cols=(1,), alt="Độ lớn của giá bóng so với lợi nhuận hồ sơ")
    with s.panel(0, 540, W, 108, NAVY):
        s.text(M, 540, CW, 108, "Bộ lọc chạy ở chế độ xếp thứ tự. Chỉ cân nhắc chế độ từ chối khi đo được chi phí thực của một lần trễ.",
               size=26, color=WHITE, va="m", lh=1.3)
    return s


MAIN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s15, s12, s16]
BACKUP = [d1, d2, d3, d4, d5, s11, s13, s14]


def build_slides(notes, rfq):
    S = [f(notes[i], rfq) for i, f in enumerate(MAIN + BACKUP)]
    content = [s for s in S if s.kind == "content"]
    backup = [s for s in S if s.kind == "backup"]
    for i, s in enumerate(content, 1):
        chrome(s, i, len(content))
    for i, s in enumerate(backup, 1):
        chrome(s, i, len(backup), backup=True)
    for i, s in enumerate(S, 1):
        assert s.notes.count("[bấm]") == s.steps, (i, s.sid, s.notes.count("[bấm]"), s.steps)
    return S


# ================================================================ ghi chú thuyết trình
# Lời nói viết cho người nghe không chuyên: mỗi slide một ý, thuật ngữ được giải thích bằng tình huống báo giá.
# Mỗi [bấm] ứng với một lần bấm chuột trên slide; số dấu phải bằng số bước của slide (kiểm tra trong build_slides).
# [Nếu còn giờ: ...] là câu có thể bỏ khi chậm nhịp; đã tính trong thời lượng của slide.
MAIN_NOTES = [
    # 1 bìa
    (30, """Kính thưa Quý Thầy Cô trong Hội đồng. Em là Chu Thái Nguyên, học viên ngành Kỹ thuật Công nghiệp.
Đề tài của em bắt đầu từ một chuyện hằng ngày ở doanh nghiệp phân phối vật tư công nghiệp: khi khách hàng hỏi giá, làm sao trả lời kịp hẹn, và chào mức giá nào để vừa có cơ hội thắng, vừa còn lời. Em xin trình bày trong khoảng mười hai phút."""),
    # 2 bối cảnh
    (55, """Đây là đường đi của một yêu cầu báo giá. Sales tiếp nhận, WBS bóc tách kỹ thuật, Supply Chain tìm nguồn cung, rồi Pricing tính giá. Pricing mất nhiều thời gian nhất, khoảng 2,1 ngày. [Nếu còn giờ: Khi hàng có sẵn trong kho, Pricing có thể ra giá trước, còn Supply Chain làm thủ tục sau.]
[bấm] Doanh nghiệp cam kết trả lời khách trong bảy ngày.
[bấm] Em có dữ liệu của 1.500 hồ sơ, 8.249 dòng hàng, 220 khách hàng, trong 299 ngày. Mỗi ngày làm việc, đội báo giá phải chốt khoảng 39 mức giá. Từng quyết định thì nhỏ, nhưng lặp lại mỗi ngày, nên tốt hơn một chút là cộng lại thành số tiền đáng kể."""),
    # 3 vấn đề
    (60, """Nhìn vào dữ liệu, em thấy hai vấn đề xảy ra cùng lúc.
[bấm] Vấn đề thứ nhất là trễ hẹn. Các chấm đỏ là hồ sơ trả lời sau bảy ngày, chiếm 37,67 phần trăm. Nói đơn giản, cứ mười hồ sơ thì gần bốn hồ sơ trễ. Một hồ sơ điển hình đã mất 6,2 ngày, chỉ cần vướng thêm một chút là quá hạn.
[bấm] Vấn đề thứ hai là giá. Khi cạnh tranh tăng từ thấp lên cao, tỷ lệ thắng giảm khoảng 22 điểm phần trăm. Vậy mà markup, tức mức cộng lời trên giá vốn, gần như đứng yên, chỉ đổi 0,35 điểm. Thị trường đã khác, nhưng cách tính giá thì chưa.
Hai vấn đề này gặp nhau ở khâu Pricing: vừa là nơi chậm nhất, vừa là nơi ra giá. Vì vậy em giải chung."""),
    # 4 câu hỏi
    (55, """Từ đó em đặt ra ba câu hỏi nối tiếp nhau. Một, hồ sơ chậm ở đâu và vì sao. Hai, điều gì làm mình thắng hay thua. Ba, vậy nên chào giá bao nhiêu. Kết quả của câu trước là đầu vào của câu sau. Riêng câu thứ ba, em kiểm định hai giả thuyết.
[bấm] Giả thuyết một: tính giá theo lý thuyết trò chơi, tức là có xét đối thủ cũng đang tính toán như mình, sẽ lời hơn cách chỉ dựa vào lịch sử thắng thua của chính mình.
[bấm] Giả thuyết hai nói về hàng đợi. Khi Pricing đang đông việc, nhận thêm một hồ sơ sẽ làm các hồ sơ khác chậm lại. Thiệt hại ngầm đó, quy ra tiền, gọi là giá bóng. Giả thuyết là: cộng giá bóng vào giá chào thì vừa lời hơn, vừa bớt trễ."""),
    # 5 phương pháp
    (55, """Để trả lời, em đi theo hai trục. Trục một là CRISP-DM, quy trình chuẩn của khai phá dữ liệu, gồm sáu pha như vòng tròn này: từ hiểu nghiệp vụ, hiểu và chuẩn bị dữ liệu, đến mô hình hóa, đánh giá và triển khai. Triển khai ở đây là chuyển kết quả dự báo sang trục hai, chưa phải đưa vào vận hành.
[bấm] Quy trình này giúp dự báo, nhưng không cho biết nên chọn giá nào, nên em thêm trục hai. Nói ngắn gọn: trục một để dự báo, trục hai để ra quyết định.
[bấm] Về dữ liệu, sau khi làm sạch còn 7.519 dòng hàng: 80 phần trăm để mô hình học, 20 phần trăm để chấm điểm. Các dòng của cùng một hồ sơ luôn nằm chung một phía, để mô hình không được xem trước đáp án."""),
    # 6 BT1
    (60, """Câu hỏi một: vì sao hồ sơ chậm. Các thanh phía trên cho biết thời gian mỗi khâu trồi sụt ra sao: Sales nhiều nhất, ba khâu còn lại gần như nhau.
[bấm] Đáng chú ý hơn là khối xanh đậm: 47,4 phần trăm biến động không thuộc riêng khâu nào. Hồ sơ đã khó thì khâu nào cũng chậm. Với người quản lý, chỉ thúc một phòng ban làm nhanh hơn thì chưa đủ.
[bấm] Vậy nên bắt đầu từ đâu? Yếu tố mạnh nhất ở cả bốn khâu là số lần phải làm rõ bản vẽ. Riêng tại Pricing, mỗi lần làm rõ đi kèm thêm khoảng 0,62 ngày. Hỏi đủ ngay từ đầu là việc đáng làm trước.
[bấm] Mô hình dự báo thời gian của em lệch trung bình 0,84 ngày, và kết quả này được chuyển sang câu hỏi hai. [Nếu còn giờ: Em không lấy log, vì kiểm định cho thấy làm vậy mô hình kém đi.]"""),
    # 7 BT2
    (65, """Câu hỏi hai: điều gì quyết định thắng hay thua. Mô hình cho ra xác suất thắng của từng dòng hàng. Con số 0,781 có nghĩa là: lấy một dòng thắng và một dòng thua bất kỳ, mô hình chấm dòng thắng cao hơn trong khoảng 78 trên 100 lần. Đoán mò thì chỉ được 50.
[bấm] Mạnh nhất là giá mình chào so với mức khách kỳ vọng. Kế đến là chất lượng nhà cung cấp, tồn kho và chứng nhận. Các thanh đỏ là những thứ đi kèm với thua: hàng đợi dài, cạnh tranh cao, trả lời chậm.
[bấm] Điều thú vị là khi em bỏ hẳn yếu tố giá, mô hình vẫn đạt 0,719. Nghĩa là khách không chỉ nhìn vào giá: nguồn hàng tốt và có sẵn hàng cũng rất đáng kể.
Em xin lưu ý: với hàng đợi và thời gian trả lời, đây chỉ là mối liên hệ trong dữ liệu, chưa phải nhân quả."""),
    # 8 BT3
    (75, """Câu hỏi ba: nên chào giá bao nhiêu. Chào cao thì lời nhiều nhưng khó thắng, chào thấp thì ngược lại. Lấy mức lời nhân với khả năng thắng, ta được đường cong này, và giá nên chọn nằm ở đỉnh, trong khoảng giá doanh nghiệp từng chào. Em gọi cách làm này là CBPO.
[bấm] Kết quả trên tập kiểm tra: lợi nhuận kỳ vọng cao hơn giá lịch sử 13,91 phần trăm. Nói đơn giản, giá cũ lời 100 đồng thì cách mới kỳ vọng gần 114 đồng. Đây là ước lượng của mô hình, chưa phải tiền đã thu về. [Nếu còn giờ: So với kỳ vọng của chính mô hình tại giá lịch sử thì mức tăng là 11,74 phần trăm.]
[bấm] Còn nếu chỉ nhân giá vốn với một hệ số cố định, kết quả chỉ chênh 0,27 phần trăm so với hiện nay. Cơ hội không nằm ở việc chỉnh hệ số, mà ở định giá theo khả năng thắng của từng dòng hàng. Các mức giá Nash, tức theo lý thuyết trò chơi, đều thấp hơn CBPO."""),
    # 9 H1, H2
    (65, """Đến hai giả thuyết: cả hai đều bị bác bỏ. Với doanh nghiệp, đây vẫn là thông tin có ích: nó chỉ ra hai việc không nên làm.
Giả thuyết một. Theo lý thuyết, càng nhiều đối thủ thì mức lời càng phải mỏng đi, như đường nét đứt màu xám. Giá lịch sử là đường đỏ, gần như nằm ngang. Và khi tính giá theo lý thuyết này, bản tốt nhất vẫn thấp hơn CBPO 3,46 điểm.
[bấm] Giả thuyết hai, cộng giá bóng vào giá chào. Em kiểm tra giống như thử thuốc với giả dược: một bên dùng giá bóng, bên kia chỉ nâng giá đồng loạt cùng mức trung bình. Kết quả, giá bóng thua giả dược 0,18 điểm, và tỷ lệ trễ không đổi.
[bấm] Lý do rất đời thường: lúc ra giá, hồ sơ đã nằm trong hàng đợi rồi, nâng giá không làm hàng đợi ngắn lại. Giá bóng phải dùng sớm hơn, ngay lúc quyết định làm hồ sơ nào trước."""),
    # 10 mô phỏng
    (65, """Em thử ý tưởng đó bằng mô phỏng: cho 1.500 hồ sơ chạy lại trên máy tính. Hàng trên là cách quen thuộc: đến trước làm trước.
[bấm] Hàng dưới là cách mới: hồ sơ còn kịp hẹn và có giá trị cao được làm trước. Hồ sơ chắc chắn trễ thì làm sau, và chủ động báo cho khách.
[bấm] Có hai kịch bản: C1 thận trọng, C2 là cận trên, tức dư địa điều phối lớn nhất. Sau khi trừ chi phí trễ, lợi nhuận hơn giả dược 1,91 điểm ở C1 và 6,56 điểm ở C2. Phần lợi đến từ việc xếp thứ tự; riêng việc cộng giá bóng vào giá vẫn âm 0,41 điểm.
[bấm] Tỷ lệ trễ cũng giảm, từ 37,67 phần trăm xuống 36,0 ở C1 và 32,2 ở C2. Cùng năng lực, chỉ khác thứ tự làm. Đây là mô phỏng, cần thử nghiệm thực tế để xác nhận."""),
    # 11 kết luận
    (60, """Từ các kết quả trên, nếu chỉ giữ lại một ý, em xin tóm lại: giá quyết định mình lời bao nhiêu, còn thứ tự làm việc quyết định mình có kịp hẹn hay không. Không nên bắt giá làm thay việc của điều phối. Hai đòn bẩy này cần chạy cùng nhau.
[bấm] Doanh nghiệp có ba thứ dùng được: cách chào giá theo khả năng thắng, bộ lọc xếp thứ tự hồ sơ, và bản thiết kế thử nghiệm. Về học thuật, đồ án chỉ ra khi nào thì mô hình lý thuyết trò chơi thuần giá dùng được trên một danh mục hàng đa dạng, và khi nào thì không. Em xin nói rõ: các mức cải thiện hiện là ước lượng và mô phỏng, trên dữ liệu của một doanh nghiệp trong 299 ngày, đã ẩn danh và thêm nhiễu. Vì vậy chiều hướng của kết luận đáng tin hơn từng con số lẻ."""),
    # 12 kiến nghị
    (80, """Vậy doanh nghiệp nên làm gì? Em đề xuất bốn việc, theo đường đi của hồ sơ. Việc một, ngay lúc tiếp nhận: chuẩn hóa yêu cầu kỹ thuật để bớt số lần làm rõ bản vẽ. Đây là việc duy nhất cắt được khối lượng công việc.
[bấm] Việc hai: đặt một bộ lọc trước hàng đợi, xếp hồ sơ nào làm trước, hồ sơ nào làm sau. Bộ lọc chỉ xếp thứ tự, chưa từ chối khách nào.
[bấm] Việc ba: không dùng giá để xử lý chuyện quá tải.
[bấm] Việc bốn: với hồ sơ đã xếp lịch, chào giá theo khả năng thắng, thay cho mức cộng lời gần như cố định. Bộ lọc đo bằng tỷ lệ trễ, cách chào giá đo bằng biên lợi nhuận.
[bấm] Và một con số cần đo ngay: một lần trễ hẹn thực sự tốn bao nhiêu tiền. Chỉ khi con số đó vượt khoảng 149 đô la thì mới nên cân nhắc từ chối bớt hồ sơ.
Trước khi triển khai rộng, em đề xuất lộ trình khoảng 15 tháng, trong đó có thử nghiệm chia ngẫu nhiên hồ sơ thành ba nhóm: cách cũ, cách mới, và nhóm chỉ nâng giá đồng loạt. Nhờ vậy doanh nghiệp biết lời hơn là nhờ mô hình, hay chỉ vì tăng giá."""),
    # 13 cảm ơn
    (15, """Em xin cảm ơn Quý Thầy Cô đã lắng nghe, và rất mong nhận được câu hỏi, góp ý của Hội đồng. [Nếu còn giờ: Dải chấm này vẫn là 1.500 hồ sơ ban đầu, chỉ xếp lại theo thời gian xử lý, chưa phải kết quả cải tiến.]"""),
]
BACKUP_NOTES = [
    """Dùng khi bị hỏi: vì sao giá theo lý thuyết trò chơi (Nash) lại thua?
Trả lời ngắn: Lý thuyết này cần biết đối thủ có thể chịu giá vốn cao nhất là bao nhiêu, mà em không quan sát được. Lấy một mức chung cho cả danh mục hàng rất khác nhau, như bản A và B, thì công thức đẩy giá ra ngoài khoảng doanh nghiệp từng chào: 85 và 100 phần trăm đề xuất phải kéo về biên. Chỉ khi lấy mức riêng cho từng dòng hàng, như bản C, tỷ lệ này mới còn 32 phần trăm, gần với CBPO.
Lưu ý: độ dốc trừ một của bản C là do định nghĩa, không phải bằng chứng cho giả thuyết một.""",
    """Dùng khi bị hỏi: vì sao chọn hồi quy logistic mà không chọn XGBoost?
Trả lời ngắn: XGBoost chỉ nhỉnh hơn 0,003 AUC, nhưng khó giải thích cho người ra giá vì sao một báo giá có khả năng thắng cao hay thấp. Với bài toán giá, xác suất còn phải đúng về độ lớn: mô hình nói 70 phần trăm thì thực tế phải thắng xấp xỉ 70 phần trăm. Đường hiệu chuẩn bám sát đường chéo cho thấy điều đó.
Lưu ý: mô hình hơi lạc quan, khoảng 3,2 phần trăm về số dòng thắng.""",
    """Dùng khi bị hỏi: đổi giả định thì kết quả mô phỏng còn đúng không?
Trả lời ngắn: Có hai điều chưa đo được: khách nhạy với việc trả lời chậm đến đâu, và một lần trễ tốn bao nhiêu. Em cho hai số này chạy qua nhiều mức. Quy tắc đề xuất, G2, dương ở cả 30 ô, kể cả khi khách không hề nhạy với thời gian, vì bớt trễ vẫn tiết kiệm chi phí. Quy tắc G1, lấy nguyên từ sách, âm ở 15 trên 30 ô.
Lưu ý: G2 được bổ sung sau khi chạy thử G1. Em nói rõ điều này và báo cáo cả hai.""",
    """Dùng khi bị hỏi: vì sao thử nghiệm lâu như vậy, cỡ mẫu tính thế nào?
Trả lời ngắn: Khách nhận cả hồ sơ như một gói, nên phải chia nhóm theo hồ sơ, không chia theo dòng hàng. Các dòng trong cùng hồ sơ lại giống nhau, nên cần nhiều hồ sơ hơn. Ba nhóm, mỗi nhóm 382 hồ sơ, mất 7,5 tháng để thấy mức tăng lợi nhuận 14 phần trăm. Muốn chắc tỷ lệ thắng không giảm quá 5 điểm thì cần 12,3 tháng. Bỏ nhóm giả dược thì chỉ còn 4,1 tháng, nhưng khi đó không biết lời hơn là nhờ mô hình hay nhờ tăng giá.
Lưu ý: nếu mức tăng thật chỉ là 5 phần trăm thì cần tới 59 tháng. Đây là rủi ro của thiết kế.""",
    """Dùng khi bị hỏi: sao không từ chối bớt hồ sơ kém lời cho đỡ tải?
Trả lời ngắn: Vì từ chối gần như không giúp gì. Giá bóng chỉ bằng 11,8 phần trăm lợi nhuận của một hồ sơ trung vị, nên chỉ có 3,1 phần trăm hồ sơ đáng xét từ chối, và bỏ hết số đó cũng chỉ giảm 0,81 phần trăm khối lượng việc. Dùng giá bóng để xếp thứ tự thì hợp lý hơn.
Lưu ý: chỉ khi một lần trễ tốn hơn khoảng 149 đô la thì mới nên xét lại, và con số này cần kế toán của doanh nghiệp xác nhận.""",
    """Dùng khi bị hỏi: đồ án đạt được những mục tiêu nào?
Trả lời ngắn: Ba mục tiêu đạt: dự báo thời gian, dự báo khả năng thắng, và bản thiết kế thử nghiệm. Hai mục tiêu đạt một phần. Phần chọn giá đạt, nhưng giả thuyết một bị bác bỏ. Giá bóng không giúp được khi nằm trong giá, nhưng có ích khi xếp thứ tự, theo mô phỏng.
Lưu ý: mục tiêu thử nghiệm mới đạt ở mức thiết kế, chưa chạy ngoài thực tế.""",
    """Dùng khi bị hỏi: đưa vào thực tế ra sao, mất bao lâu?
Trả lời ngắn: Lộ trình khoảng 15 tháng. Tháng đầu, chuẩn bị dữ liệu và thống nhất cách đo. Hai tháng tiếp theo, chạy thử bộ lọc và đo chi phí thật của một lần trễ.
[bấm] Sau đó là thử nghiệm giá. Hồ sơ được chia ngẫu nhiên thành ba nhóm: một nhóm giữ cách cũ, một nhóm dùng cách chào giá mới, và một nhóm chỉ nâng giá đồng loạt. Nhóm thứ ba để trả lời câu mà người quản lý nào cũng sẽ hỏi: lời hơn là nhờ mô hình, hay chỉ vì mình tăng giá?
Mỗi nhóm cần khoảng 382 hồ sơ. Sau 7,5 tháng thì kết luận được về lợi nhuận, sau 12,3 tháng thì kết luận được về tỷ lệ thắng. Cách nào thắng mới triển khai rộng.""",
    """Dùng khi bị hỏi: kết quả này có những giới hạn gì?
Trả lời ngắn: Có bốn giới hạn. Một, dữ liệu từ một doanh nghiệp trong 299 ngày, đã ẩn danh và thêm nhiễu để bảo mật, nên chiều hướng của kết luận đáng tin hơn từng con số lẻ. Hai, em không quan sát được giá của đối thủ. Ba, hàng đợi dài và trả lời chậm đi kèm với thua, nhưng em chưa chứng minh được đó là nguyên nhân, nên lợi ích của việc xếp thứ tự có thể đang được đánh giá cao hơn thực tế. Bốn, mô phỏng mới có một tầng, nên C1 và C2 là một khoảng để định hướng, không phải con số dự báo chính xác.
[bấm] Bước tiếp theo là đổi ngẫu nhiên thứ tự xử lý, để đo trực tiếp xem khách hàng nhạy đến mức nào với chuyện trả lời chậm.""",
]
LIMIT = 15 * 60                                   # giờ tối đa của phần trình bày


def load_notes():
    assert sum(sec for sec, _ in MAIN_NOTES) <= LIMIT
    return [f"[~{sec} giây] {t}" for sec, t in MAIN_NOTES] + list(BACKUP_NOTES)


# ================================================================ xuất PPTX
A_NS = "http://schemas.openxmlformats.org/drawingml/2006/main"
P_NS = "http://schemas.openxmlformats.org/presentationml/2006/main"


def E(px):
    return Emu(int(round(px * EMU_PX)))


def RGB(h):
    return RGBColor.from_string(h)


def sub(parent, tag, **attrs):
    el = etree.SubElement(parent, qn(tag))
    for k, v in attrs.items():
        el.set(k, str(v))
    return el


ALIGN = {"l": PP_ALIGN.LEFT, "c": PP_ALIGN.CENTER, "r": PP_ALIGN.RIGHT}
ANCHOR = {"t": MSO_ANCHOR.TOP, "m": MSO_ANCHOR.MIDDLE, "b": MSO_ANCHOR.BOTTOM}


def set_run(r, size, st):
    f = r.font
    f.size = Pt(size * 0.75)
    f.bold = bool(st["bold"])
    f.italic = bool(st["italic"])
    f.color.rgb = RGB(st["color"])
    rPr = r._r.get_or_add_rPr()
    rPr.set("lang", "vi-VN")
    if st["ls"]:
        rPr.set("spc", str(int(round(st["ls"] * 0.75 * 100))))


def fill_frame(tf, el, inset=(0, 0, 0, 0)):
    st = st_of(el)
    tf.word_wrap = not st["nw"]
    tf.auto_size = MSO_AUTO_SIZE.NONE
    tf.margin_left, tf.margin_top, tf.margin_right, tf.margin_bottom = (E(max(0, v)) for v in inset)
    tf.vertical_anchor = ANCHOR[st["va"]]
    for i, para in enumerate(el["paras"]):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = ALIGN[st["align"]]
        p.line_spacing = round(st["lh"] / CAL, 3)
        for text, rst in para:
            r = p.add_run()
            r.text = text
            set_run(r, el["size"], st_of(el, rst))


def strip_style(shape):
    """Bỏ <p:style> mặc định của python-pptx: hình phẳng, không kế thừa bóng đổ của theme."""
    st = shape._element.find(qn("p:style"))
    if st is not None:
        shape._element.remove(st)


def paint(shp, fill, line=None, dash=False, cap=None):
    """Tô nền và viền; fill None/'none' là trong suốt."""
    if fill and fill != "none":
        shp.fill.solid()
        shp.fill.fore_color.rgb = RGB(fill)
    else:
        shp.fill.background()
    if line:
        shp.line.color.rgb = RGB(line[0])
        shp.line.width = E(line[1])
        ln = shp.line._get_or_add_ln()
        if dash:
            sub(ln, "a:prstDash", val="sysDash")
        if cap:
            ln.set("cap", cap)
            sub(ln, "a:round")
    else:
        shp.line.fill.background()
    strip_style(shp)


def meta(shp, el, name=None, alt=None):
    nm = el.get("name") or name
    if nm:
        shp.name = nm
    d = alt or el.get("alt")
    if d:
        shp._element.xpath(".//p:cNvPr")[0].set("descr", d)
    return shp


def cust_geom(shp, w, h, build, fill=True):
    """Thay hình chữ nhật bằng hình tự do; build(path) thêm lệnh vẽ, tọa độ tính bằng 1/100 px."""
    spPr = shp._element.spPr
    old = spPr.find(qn("a:prstGeom"))
    cg = etree.Element(qn("a:custGeom"))
    for tag in ("a:avLst", "a:gdLst", "a:ahLst", "a:cxnLst"):
        sub(cg, tag)
    sub(cg, "a:rect", l="0", t="0", r="r", b="b")
    pl = sub(cg, "a:pathLst")
    path = sub(pl, "a:path", w=int(round(w * 100)), h=int(round(h * 100)))
    if not fill:
        path.set("fill", "none")
    build(path)
    old.addprevious(cg)
    spPr.remove(old)


def pt100(parent, x, y):
    sub(parent, "a:pt", x=int(round(x * 100)), y=int(round(y * 100)))


def px_text(host, el, title_ph=None):
    if title_ph is not None:
        shp = title_ph
        shp.left, shp.top, shp.width, shp.height = E(el["x"]), E(el["y"]), E(el["w"]), E(el["h"])
    else:
        shp = host.add_textbox(E(el["x"]), E(el["y"]), E(el["w"]), E(el["h"]))
    fill_frame(shp.text_frame, el)
    return shp


def px_box(host, el):
    r = el.get("r") or 0
    shp = host.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE if r else MSO_SHAPE.RECTANGLE, E(el["x"]), E(el["y"]), E(el["w"]), E(el["h"]))
    if r:
        shp.adjustments[0] = min(.5, r / min(el["w"], el["h"]))
    paint(shp, el["fill"], el.get("line"))
    return meta(shp, el, "Khối")


def px_oval(host, el):
    lw = el["line"][1] if el.get("line") else 0          # viền nằm trong đường kính, như bản web
    shp = host.add_shape(MSO_SHAPE.OVAL, E(el["x"] + lw / 2), E(el["y"] + lw / 2), E(el["w"] - lw), E(el["h"] - lw))
    paint(shp, el["fill"], el.get("line"))
    if el.get("label"):
        text, st = el["label"]
        st = dict(st)
        size = st.pop("size")
        fill_frame(shp.text_frame, dict(paras=[[(text, {})]], size=size, st=dict(st, align="c", va="m", nw=True, lh=CAL)))
    return meta(shp, el, "Chấm")


def px_panel(host, el):
    """Một chữ: một hình có chữ bên trong. Nhiều phần tử: nhóm lại để kéo cùng nhau."""
    kids = el["kids"]
    if len(kids) == 1 and kids[0]["t"] == "text":
        k = kids[0]
        shp = px_box(host, dict(el, name=None))
        shp.name = "Khối chữ"
        fill_frame(shp.text_frame, k, (k["x"] - el["x"], k["y"] - el["y"], el["x"] + el["w"] - k["x"] - k["w"],
                                       el["y"] + el["h"] - k["y"] - k["h"]))
        return shp
    grp = host.add_group_shape()
    grp.name = "Khối"
    px_box(grp.shapes, dict(el, name="Nền khối"))
    for k in kids:
        px_element(grp.shapes, k)
    return grp


def px_line(host, el):
    c = host.add_connector(MSO_CONNECTOR.STRAIGHT, E(el["x1"]), E(el["y1"]), E(el["x2"]), E(el["y2"]))
    c.line.color.rgb = RGB(el["color"])
    c.line.width = E(el["wpx"])
    ln = c.line._get_or_add_ln()
    if el["dash"]:
        sub(ln, "a:prstDash", val="dash")
    if el["arrow"]:
        sz = "lg" if el["wpx"] <= 4 else "med"
        sub(ln, "a:tailEnd", type="triangle", w=sz, len=sz)
    strip_style(c)
    return meta(c, el, "Mũi tên" if el["arrow"] else "Đường kẻ")


def px_path(host, el):
    shp = host.add_shape(MSO_SHAPE.RECTANGLE, E(el["x"]), E(el["y"]), E(el["w"]), E(el["h"]))

    def build(path):
        for c in el["cmds"]:
            if c[0] == "M":
                pt100(sub(path, "a:moveTo"), c[1], c[2])
            elif c[0] == "L":
                pt100(sub(path, "a:lnTo"), c[1], c[2])
            elif c[0] == "C":
                b = sub(path, "a:cubicBezTo")
                for i in (1, 3, 5):
                    pt100(b, c[i], c[i + 1])
            else:
                sub(path, "a:close")
    cust_geom(shp, el["w"], el["h"], build, fill=bool(el["fill"]))
    paint(shp, el["fill"], (el["stroke"], el["sw"]) if el["stroke"] else None, dash=el["dash"], cap="rnd" if el["stroke"] else None)
    return meta(shp, el, "Đường vẽ")


def px_dots(host, el):
    shp = host.add_shape(MSO_SHAPE.RECTANGLE, E(el["x"]), E(el["y"]), E(el["w"]), E(el["h"]))
    r = el["r"]
    R100 = int(round(r * 100))

    def build(path):
        for cx, cy in el["pts"]:
            pt100(sub(path, "a:moveTo"), cx - r, cy)
            sub(path, "a:arcTo", wR=R100, hR=R100, stAng=10800000, swAng=10800000)
            sub(path, "a:arcTo", wR=R100, hR=R100, stAng=0, swAng=10800000)
            sub(path, "a:close")
    cust_geom(shp, el["w"], el["h"], build)
    paint(shp, el["fill"])
    return meta(shp, el, "Các chấm")


def px_conveyor(host, el):
    pitch = el["w"] / el["n"]
    pts = [(i * pitch + el["d"] / 2, el["d"] / 2) for i in range(el["n"])]
    return px_dots(host, dict(x=el["x"] - el["d"] / 2, y=el["y"], w=(el["n"] - 1) * pitch + el["d"], h=el["d"], pts=pts, r=el["d"] / 2,
                              fill=el["fill"], name="Dòng hồ sơ đang chạy"))


def px_image(host, el, imgs):
    pic = host.add_picture(io.BytesIO(imgs[el["key"]]), E(el["x"]), E(el["y"]), E(el["w"]), E(el["h"]))
    return meta(pic, el, "Logo")


def no_line(shape):
    shape.line.fill.background()


def chart_frame(ch, el):
    """Vùng vẽ đặt tay cho khớp bản web; khung biểu đồ không viền, không nền."""
    lx, ly, lw, lh = el["spec"]["plot"]
    cs = ch._chartSpace
    pa = cs.chart.plotArea
    lay = pa.find(qn("c:layout"))
    if lay is None:
        lay = etree.Element(qn("c:layout"))
        pa.insert(0, lay)
    for c in list(lay):
        lay.remove(c)
    ml = sub(lay, "c:manualLayout")
    for tag, val in (("layoutTarget", "inner"), ("xMode", "edge"), ("yMode", "edge"),
                     ("x", lx / el["w"]), ("y", ly / el["h"]), ("w", lw / el["w"]), ("h", lh / el["h"])):
        sub(ml, "c:" + tag, val=f"{val:.5f}" if isinstance(val, float) else val)
    if cs.find(qn("c:roundedCorners")) is None:
        rc = etree.Element(qn("c:roundedCorners"))
        rc.set("val", "0")
        d1904 = cs.find(qn("c:date1904"))
        (d1904.addnext(rc) if d1904 is not None else cs.insert(0, rc))
    spPr = etree.Element(qn("c:spPr"))
    sub(spPr, "a:noFill")
    sub(sub(spPr, "a:ln"), "a:noFill")
    cs.chart.addnext(spPr)


def px_chart(host, el):
    sp = el["spec"]
    if sp["kind"] == "xy":
        return px_xy(host, el)
    horiz = sp["kind"] == "bar"
    cd = CategoryChartData(number_format=sp["fmt"])
    cd.categories = sp["cats"]
    for s in sp["series"]:
        cd.add_series(s["name"], [round(v * sp["scale"]) for v in s["values"]])
    gf = host.add_chart(XL_CHART_TYPE.BAR_CLUSTERED if horiz else XL_CHART_TYPE.COLUMN_CLUSTERED,
                        E(el["x"]), E(el["y"]), E(el["w"]), E(el["h"]), cd)
    gf.name = "Biểu đồ"
    gf._element.nvGraphicFramePr.cNvPr.set("descr", sp["alt"])
    ch = gf.chart
    ch.has_legend = False
    ch.has_title = False
    ch.font.size = Pt(sp["cat_font"] * 0.75)
    ch.font.color.rgb = RGB(INK2)
    plot = ch.plots[0]
    plot.gap_width = sp["gap"]
    plot.overlap = sp.get("overlap", 0)
    plot.vary_by_categories = False
    for si, s in enumerate(sp["series"]):
        ser = plot.series[si]
        ser.invert_if_negative = False
        base = s["colors"][0]
        ser.format.fill.solid()
        ser.format.fill.fore_color.rgb = RGB(base)
        no_line(ser.format)
        for pi, col in enumerate(s["colors"]):
            if col != base:
                pf = ser.points[pi].format
                pf.fill.solid()
                pf.fill.fore_color.rgb = RGB(col)
                no_line(pf)
        if s.get("err"):
            eb = etree.Element(qn("c:errBars"))
            sub(eb, "c:errBarType", val="both")
            sub(eb, "c:errValType", val="cust")
            sub(eb, "c:noEndCap", val="1")
            for tag, side in (("c:plus", 1), ("c:minus", 0)):
                lit = sub(sub(eb, tag), "c:numLit")
                sub(lit, "c:formatCode").text = "General"
                sub(lit, "c:ptCount", val=len(s["err"]))
                for pi, ci in enumerate(s["err"]):
                    if ci:
                        sub(sub(lit, "c:pt", idx=pi), "c:v").text = str(round(abs(ci[side] - s["values"][pi]) * sp["scale"]))
            ln = sub(sub(eb, "c:spPr"), "a:ln", w=E(4))
            sub(sub(ln, "a:solidFill"), "a:srgbClr", val=CYAN)
            ser._element.find(qn("c:cat")).addprevious(eb)
    if sp.get("labels", True):
        plot.has_data_labels = True
        dl = plot.data_labels
        dl.number_format = sp["fmt"]
        dl.number_format_is_linked = False
        dl.position = XL_LABEL_POSITION.OUTSIDE_END
        dl.show_value = True
        dl.font.size = Pt(sp["val_font"] * 0.75)
        dl.font.bold = True
        dl.font.color.rgb = RGB(INK)
    va = ch.value_axis
    va.minimum_scale, va.maximum_scale = sp["vmin"], sp["vmax"]
    va.has_major_gridlines = va.has_minor_gridlines = False
    va.visible = False
    ca = ch.category_axis
    ca.tick_label_position = XL_TICK_LABEL_POSITION.LOW
    ca.major_tick_mark = ca.minor_tick_mark = XL_TICK_MARK.NONE
    ca.has_major_gridlines = False
    ca.format.line.color.rgb = RGB(G40)
    ca.format.line.width = E(1.5)
    ca.tick_labels.font.size = Pt(sp["cat_font"] * 0.75)
    ca.tick_labels.font.color.rgb = RGB(INK2)
    if horiz:
        ca.reverse_order = True
    chart_frame(ch, el)
    return gf


def px_xy(host, el):
    sp = el["spec"]
    cd = XyChartData(number_format='0","0')
    ref = cd.add_series("Đường chéo")
    n = max(10, len(sp["pts"]))         # đủ điểm để LibreOffice cũng vẽ đường chéo
    for i in range(n + 1):
        ref.add_data_point(10 * i / n, 10 * i / n)
    main = cd.add_series(sp["name"])
    for a, b in sp["pts"]:
        main.add_data_point(round(a * 10, 3), round(b * 10, 3))
    gf = host.add_chart(XL_CHART_TYPE.XY_SCATTER_LINES if sp["markers"] else XL_CHART_TYPE.XY_SCATTER_LINES_NO_MARKERS,
                        E(el["x"]), E(el["y"]), E(el["w"]), E(el["h"]), cd)
    gf.name = "Biểu đồ"
    gf._element.nvGraphicFramePr.cNvPr.set("descr", sp["alt"])
    ch = gf.chart
    ch.has_legend = False
    ch.has_title = False
    ch.font.size = Pt(18 * .75)
    ch.font.color.rgb = RGB(INK2)
    s0, s1 = ch.plots[0].series
    for ser, col, w, dash in ((s0, G40, 2, True), (s1, sp["color"], 4, False)):
        ser.smooth = False
        ser.format.line.color.rgb = RGB(col)
        ser.format.line.width = E(w)
        if dash:
            sub(ser.format.line._get_or_add_ln(), "a:prstDash", val="sysDash")
    from pptx.enum.chart import XL_MARKER_STYLE
    s0.marker.style = XL_MARKER_STYLE.NONE
    if sp["markers"]:
        s1.marker.style = XL_MARKER_STYLE.CIRCLE
        s1.marker.size = 10
        s1.marker.format.fill.solid()
        s1.marker.format.fill.fore_color.rgb = RGB(sp["color"])
        s1.marker.format.line.color.rgb = RGB(WHITE)
    else:
        s1.marker.style = XL_MARKER_STYLE.NONE
    for ax in (ch.value_axis, ch.category_axis):
        ax.minimum_scale, ax.maximum_scale, ax.major_unit = 0, 10, 2
        ax.has_major_gridlines = ax is ch.value_axis
        ax.major_tick_mark = ax.minor_tick_mark = XL_TICK_MARK.NONE
        ax.format.line.color.rgb = RGB(G40)
        ax.tick_labels.number_format = '0","0'
        ax.tick_labels.number_format_is_linked = False
        ax.tick_labels.font.size = Pt(18 * .75)
        ax.tick_labels.font.color.rgb = RGB(INK2)
    ch.value_axis.major_gridlines.format.line.color.rgb = RGB(HAIR)
    ch.value_axis.major_gridlines.format.line.width = E(1)
    chart_frame(ch, el)
    return gf


def style_cell(cell, fill, bottom=None):
    tcPr = cell._tc.get_or_add_tcPr()
    for child in list(tcPr):
        tcPr.remove(child)
    for side in ("L", "R", "T", "B"):
        ln = sub(tcPr, "a:ln" + side)
        spec = bottom if side == "B" else None
        if spec:
            ln.set("w", str(E(spec[1])))
            sub(sub(ln, "a:solidFill"), "a:srgbClr", val=spec[0])
        else:
            ln.set("w", "0")
            sub(ln, "a:noFill")
    sub(sub(tcPr, "a:solidFill"), "a:srgbClr", val=fill)


def px_table(host, el):
    rows, cols = el["rows"], el["cols"]
    gf = host.add_table(len(rows), len(cols), E(el["x"]), E(el["y"]), E(el["w"]), E(el["h"]))
    gf.name = "Bảng"
    if el["alt"]:
        gf._element.nvGraphicFramePr.cNvPr.set("descr", el["alt"])
    tbl = gf.table
    tblPr = tbl._tbl.tblPr
    tblPr.set("firstRow", "1")
    tblPr.set("bandRow", "0")
    sid = tblPr.find(qn("a:tableStyleId"))
    if sid is not None:
        sid.text = "{2D5ABB26-0587-4C30-8999-92F81FD0307C}"      # No Style, No Grid
    for j, w in enumerate(cols):
        tbl.columns[j].width = E(w)
    for i, row in enumerate(rows):
        tbl.rows[i].height = E(el["rh"])
        for j, val in enumerate(row):
            cell, head = tbl.cell(i, j), i == 0
            fill = el["head_fill"] if head else el["fills"].get((i, j), WHITE)
            style_cell(cell, fill, None if head else (HAIR, 1))
            cell.margin_left = cell.margin_right = E(el["padx"])
            cell.margin_top = cell.margin_bottom = E(2)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            cell.text_frame.word_wrap = True
            p = cell.text_frame.paragraphs[0]
            p.alignment = ALIGN[el["align"][j]]
            r = p.add_run()
            r.text = val
            set_run(r, el["size"], dict(TEXT_DEFAULT, bold=head or j in el["bold_cols"],
                                        color=WHITE if head else el["inks"].get((i, j), INK)))
    return gf


PX = dict(text=px_text, box=px_box, oval=px_oval, panel=px_panel, line=px_line, path=px_path, dots=px_dots, conveyor=px_conveyor,
          chart=px_chart, table=px_table)
_IMGS = {}


def px_element(host, el):
    return px_image(host, el, _IMGS) if el["t"] == "image" else PX[el["t"]](host, el)


# ---------------------------------------------------------------- hiệu ứng PowerPoint
class Timing:
    """Sinh <p:timing>: mỗi lần bấm một nhóm; bước 0 tự chạy khi vào slide."""

    def __init__(self):
        self.fx = []                    # (bước, trễ ms, dài ms, hiệu ứng, spid, loại, tham số)

    def add(self, step, delay, dur, fx, shape, kind, arg=None):
        self.fx.append((step, int(delay * 1000), int(dur * 1000), fx, shape.shape_id, kind, arg))

    def xml(self):
        if not self.fx:
            return None
        self._id = 2
        used, bld = {}, []
        nid = self._next
        root = etree.Element(qn("p:timing"), nsmap={"p": P_NS, "a": A_NS})
        ctn = sub(sub(sub(root, "p:tnLst"), "p:par"), "p:cTn", id=1, dur="indefinite", restart="never", nodeType="tmRoot")
        seq = sub(sub(ctn, "p:childTnLst"), "p:seq", concurrent=1, nextAc="seek")
        main = sub(sub(seq, "p:cTn", id=2, dur="indefinite", nodeType="mainSeq"), "p:childTnLst")
        for step in sorted({f[0] for f in self.fx}):
            outer = sub(sub(main, "p:par"), "p:cTn", id=nid(), fill="hold")
            sc = sub(outer, "p:stCondLst")
            sub(sc, "p:cond", delay="indefinite")
            if step == 0:
                sub(sub(sc, "p:cond", evt="onBegin", delay=0), "p:tn", val=2)
            inner = sub(sub(sub(outer, "p:childTnLst"), "p:par"), "p:cTn", id=nid(), fill="hold")
            sub(sub(inner, "p:stCondLst"), "p:cond", delay=0)
            box = sub(inner, "p:childTnLst")
            for k, (_, delay, dur, fx, spid, kind, arg) in enumerate(sorted((f for f in self.fx if f[0] == step), key=lambda f: f[1])):
                node = "withEffect" if k or step == 0 else "clickEffect"
                for eff in ([("appear", None), ("path", arg)] if fx == "move" else [(fx, arg)]):
                    grp = used.get(spid, 0)
                    used[spid] = grp + 1
                    self._effect(box, eff[0], eff[1], spid, kind, grp, node, delay, dur)
                    if kind == "sp":
                        bld.append(("p:bldP", dict(spid=spid, grpId=grp, animBg=1)))
                    elif kind == "text":
                        bld.append(("p:bldP", dict(spid=spid, grpId=grp)))
                    elif kind == "chart":
                        bld.append(("p:bldGraphic", dict(spid=spid, grpId=grp)))
                    node = "withEffect"
        for tag, evt in (("p:prevCondLst", "onPrev"), ("p:nextCondLst", "onNext")):
            sub(sub(sub(sub(seq, tag), "p:cond", evt=evt, delay=0), "p:tgtEl"), "p:sldTgt")
        if bld:
            lst = sub(root, "p:bldLst")
            for tag, attrs in bld:
                e = sub(lst, tag, **attrs)
                if tag == "p:bldGraphic":
                    sub(e, "p:bldAsOne")
        return root

    def _next(self):
        self._id += 1
        return self._id

    def _beh(self, parent, spid, dur, attrs=(), **ct):
        b = sub(parent, "p:cBhvr")
        c = sub(b, "p:cTn", id=self._next(), dur=dur, **ct)
        sub(sub(b, "p:tgtEl"), "p:spTgt", spid=spid)
        if attrs:
            al = sub(b, "p:attrNameLst")
            for a in attrs:
                sub(al, "p:attrName").text = a
        return c

    def _effect(self, box, fx, arg, spid, kind, grp, node, delay, dur):
        pid, cls, st = dict(fade=(10, "entr", 0), wipeL=(22, "entr", 8), wipeB=(22, "entr", 4), pop=(53, "entr", 16),
                            appear=(1, "entr", 0), path=(0, "path", 0), loop=(0, "path", 0))[fx]
        c = sub(sub(box, "p:par"), "p:cTn", id=self._next(), presetID=pid, presetClass=cls, presetSubtype=st)
        if fx == "path":
            c.set("accel", "50000")
            c.set("decel", "50000")
        if fx == "loop":
            c.set("repeatCount", "indefinite")
        c.set("fill", "hold")
        if kind in ("sp", "text", "chart"):
            c.set("grpId", str(grp))
        c.set("nodeType", node)
        sub(sub(c, "p:stCondLst"), "p:cond", delay=delay)
        ch = sub(c, "p:childTnLst")
        if cls == "entr":
            s = sub(ch, "p:set")
            sub(sub(self._beh(s, spid, 1, ("style.visibility",), fill="hold"), "p:stCondLst"), "p:cond", delay=0)
            sub(sub(s, "p:to"), "p:strVal", val="visible")
        if fx == "pop":
            for a in ("ppt_w", "ppt_h"):
                an = sub(ch, "p:anim", calcmode="lin", valueType="num")
                self._beh(an, spid, dur, (a,), fill="hold")
                tl = sub(an, "p:tavLst")
                sub(sub(sub(tl, "p:tav", tm=0), "p:val"), "p:fltVal", val=0)
                sub(sub(sub(tl, "p:tav", tm=100000), "p:val"), "p:strVal", val="#" + a)
        if fx in ("fade", "pop", "wipeL", "wipeB"):
            flt = dict(fade="fade", pop="fade", wipeL="wipe(left)", wipeB="wipe(down)")[fx]
            self._beh(sub(ch, "p:animEffect", transition="in", filter=flt), spid, dur)
        if cls == "path":
            dx, dy = arg
            path = f"M {dx / W:.5f} {dy / H:.5f} L 0 0 E" if fx == "path" else f"M 0 0 L {dx / W:.5f} {dy / H:.5f} E"
            m = sub(ch, "p:animMotion", origin="layout", path=path, pathEditMode="relative", ptsTypes="AA")
            self._beh(m, spid, dur, ("ppt_x", "ppt_y"), fill="hold")


KIND = dict(text="text", chart="chart", line="cxn", image="pic", panel=None, table="tbl")


def px_slide(sl, s):
    """Vẽ một slide; mỗi khối nội dung cùng hiệu ứng thành một nhóm để chỉnh trong PowerPoint."""
    tm, shapes = Timing(), sl.shapes
    title_ph, used = shapes.title, False
    blocks = []
    for el in s.els:
        if el["fx"] and blocks and blocks[-1][0]["gid"] == el["gid"]:
            blocks[-1].append(el)
        else:
            blocks.append([el])
    for blk in blocks:
        head = blk[0]
        if not head["fx"]:
            el = head
            if el["t"] == "text" and el["tag"] in ("h1", "h2") and not used:
                px_text(shapes, el, title_ph)
                # tiêu đề giữ đúng lớp vẽ của nó
                shapes._spTree.append(title_ph._element)
                used = True
                continue
            shp = px_element(shapes, el)
            if el["t"] == "conveyor":
                tm.add(0, 0, el["loop"], "loop", shp, "sp", (el["w"] / el["n"], 0))
            continue
        loose = [e for e in blk if e["t"] in ("chart", "table") or e.get("mv")]
        solid = [e for e in blk if e not in loose]
        for e in loose:
            shp = px_element(shapes, e)
            fx = "move" if e.get("mv") else head["fx"]
            tm.add(head["step"], head["delay"], head["dur"], fx, shp, KIND.get(e["t"], "sp"), e.get("mv"))
        if len(solid) == 1:
            e = solid[0]
            shp = px_element(shapes, e)
            kind = KIND.get(e["t"], "sp")
            if e["t"] == "panel":
                kind = "sp" if shp.shape_type != 6 else "grp"
            tm.add(head["step"], head["delay"], head["dur"], head["fx"], shp, kind)
        elif solid:
            grp = shapes.add_group_shape()
            grp.name = f"Bước {head['step']}" if head["step"] else "Vào slide"
            for e in solid:
                px_element(grp.shapes, e)
            tm.add(head["step"], head["delay"], head["dur"], head["fx"], grp, "grp")
    if not used:
        title_ph._element.getparent().remove(title_ph._element)
    # chuyển trang mờ dần, rồi tới hiệu ứng (thứ tự phần tử theo lược đồ OOXML)
    sld = sl._element
    tr = etree.Element(qn("p:transition"))
    tr.set("spd", "med")
    sub(tr, "p:fade")
    anchor = sld.find(qn("p:clrMapOvr"))
    anchor.addnext(tr)
    t = tm.xml()
    if t is not None:
        tr.addnext(t)


def write_theme(prs):
    """Ghi bảng màu và phông của bộ slide vào theme để hình vẽ thêm trong PowerPoint dùng đúng màu."""
    part = prs.slide_master.part.part_related_by(RT.THEME)
    root = etree.fromstring(part.blob)
    ns = {"a": A_NS}
    root.set("name", "Bao ve v4.0")
    cs = root.find(".//a:clrScheme", ns)
    cs.set("name", "Bao ve v4.0")
    colors = dict(dk1=INK, lt1=WHITE, dk2=NAVY, lt2=SURF, accent1=NAVY, accent2=CYAN, accent3=RED, accent4=YEL, accent5=GREEN,
                  accent6=BLUE, hlink=BLUE, folHlink=NAVY)
    for tag, val in colors.items():
        slot = cs.find(f"a:{tag}", ns)
        for c in list(slot):
            slot.remove(c)
        sub(slot, "a:srgbClr", val=val)
    for fnt in root.findall(".//a:fontScheme/*/a:font[@script='Viet']", ns):      # mặc định là Arial / Times New Roman
        fnt.set("typeface", "Calibri")
    for fnt in root.findall(".//a:fontScheme/*/a:latin", ns):
        fnt.set("typeface", "Calibri")
    for es in root.findall(".//a:effectStyleLst/a:effectStyle", ns):        # phong cách phẳng, không bóng đổ
        for c in list(es):
            es.remove(c)
        sub(es, "a:effectLst")
    part._blob = etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)


def add_sections(prs, groups):
    p14 = "http://schemas.microsoft.com/office/powerpoint/2010/main"
    pres = prs.part._element
    ids = [s.get("id") for s in pres.find(qn("p:sldIdLst"))]
    ext_lst = pres.find(qn("p:extLst"))
    if ext_lst is None:
        ext_lst = sub(pres, "p:extLst")
    ext = sub(ext_lst, "p:ext", uri="{521415D9-36F7-43E2-AB2F-B90AF26B5E84}")
    lst = etree.SubElement(ext, f"{{{p14}}}sectionLst", nsmap={"p14": p14})
    start = 0
    for name, count in groups:
        sec = etree.SubElement(lst, f"{{{p14}}}section")
        sec.set("name", name)
        sec.set("id", "{" + str(uuid.uuid5(uuid.NAMESPACE_URL, "baove-v38-" + name)).upper() + "}")
        sl = etree.SubElement(sec, f"{{{p14}}}sldIdLst")
        for sid in ids[start:start + count]:
            etree.SubElement(sl, f"{{{p14}}}sldId").set("id", sid)
        start += count


SECTIONS = [("Mở đầu", 5, "Vì sao hồ sơ trễ và giá không đổi, đặt ba bài toán và hai giả thuyết"),
            ("Kết quả", 5, "Ba bài toán, hai giả thuyết bị bác bỏ và mô phỏng liên kỳ"),
            ("Kết luận và kiến nghị", 3, "Hai đòn bẩy chạy đồng bộ và bốn việc doanh nghiệp nên làm"),
            ("Dự phòng", 8, "Slide mở khi Hội đồng hỏi sâu")]


def keep_negative_fill(prs):
    """Mỗi c:dPt phải tự khai invertIfNegative=0; thiếu thẻ này PowerPoint tô trắng cột có giá trị âm."""
    for sl in prs.slides:
        for sh in sl.shapes:
            if not sh.has_chart:
                continue
            for dpt in sh.chart._chartSpace.iter(qn("c:dPt")):
                old = dpt.find(qn("c:invertIfNegative"))
                if old is not None:
                    dpt.remove(old)
                el = etree.Element(qn("c:invertIfNegative"))
                el.set("val", "0")
                dpt.find(qn("c:idx")).addnext(el)


def build_pptx(slides, imgs, out):
    _IMGS.update(imgs)
    prs = Presentation()
    prs.slide_width, prs.slide_height = E(W), E(H)
    layout = prs.slide_layouts[5]           # Title Only: giữ placeholder tiêu đề cho outline và trình đọc màn hình
    for s in slides:
        sl = prs.slides.add_slide(layout)
        sl.background.fill.solid()
        sl.background.fill.fore_color.rgb = RGB(s.bg)
        px_slide(sl, s)
        sl.notes_slide.notes_text_frame.text = s.notes
    keep_negative_fill(prs)
    write_theme(prs)
    add_sections(prs, [(n, c) for n, c, _ in SECTIONS])
    cp = prs.core_properties
    cp.title = DECK_TITLE
    cp.author = "Chu Thái Nguyên"
    cp.subject = "Ứng dụng khai phá dữ liệu trong dự báo thời gian xử lý và tối ưu hóa giá báo thầu"
    prs.save(str(out))


def load_images():
    z = zipfile.ZipFile(SRC_IMG)
    return {"logo": z.read("ppt/media/image-1-1.png")}


# ================================================================ xuất web (dùng chung cho HTML offline và bản online)
def q(v):
    return f"{v:.2f}".rstrip("0").rstrip(".") if abs(v) > .004 else "0"


def px(v):
    return q(v * K) + "px"


def esc(t):
    return html.escape(t.replace("  ", "\u00a0 "), quote=True)


def cvar(h):
    return f"var(--{VAR_OF[h]})" if h in VAR_OF else f"#{h}"


def ms(sec):
    return f"{int(round(sec * 1000))}ms"


class Web:
    """Đổi một Slide thành <section> trên khung 1920 x 1080: chữ là <p>/<h*>, cột là <div>, hình vẽ là <svg> không chữ."""

    def __init__(self, img_src, runtime=False):
        self.img_src, self.runtime = img_src, runtime       # runtime: thêm data-count cho số đếm của bản offline
        self.rules, self.moves = [], 0

    # -- khung chung ----------------------------------------------------------
    def section(self, s):
        self.out = []
        for el in s.els:
            self.element(el, 0, 0, True)
        bg = "xanh" if s.bg == NAVY else "trang"
        return (f'<section id="{s.sid}" class="{bg}" lang="vi" data-transition="fade">\n' + "\n".join(self.out) +
                f'\n<aside>{html.escape(s.notes, quote=False)}</aside>\n</section>\n')

    def element(self, el, ox, oy, top):
        getattr(self, "w_" + el["t"])(el, ox, oy, el if top else None)

    def attrs(self, style, anim=None, fx=None, extra_delay=0.0, cls="", more=""):
        """Thuộc tính class/style; anim là phần tử mang bước và hiệu ứng (None: đứng yên trong khối cha)."""
        classes = [cls] if cls else []
        if anim and anim["fx"]:
            fx = fx or anim["fx"]
            delay = anim["delay"] + extra_delay
            if anim["step"]:
                more += f' data-fragment-index="{anim["step"]}"'
                classes += ["fragment"] + ([] if fx == "move" else ["b-" + fx])
            else:
                classes.append("a-" + fx)
            if fx == "move":
                self.moves += 1
                dx, dy = anim["mv"]
                c = f"mv{self.moves}"
                classes += ["mv", c]
                self.rules += [f".fragment.{c}{{transform:translate({px(dx)},{px(dy)})}}",
                               f".fragment.{c}.visible{{transform:translate(0px,0px)}}"]
                style += f";transition-duration:{ms(anim['dur'])},200ms;transition-delay:{ms(delay)}"
            else:
                style += f";animation-duration:{ms(anim['dur'])}" + (f";animation-delay:{ms(delay)}" if delay else "")
        c = f' class="{" ".join(classes)}"' if classes else ""
        return f'{c}{more} style="{style}"'

    @staticmethod
    def pos(x, y, w=None, h=None):
        s = f"position:absolute;left:{px(x)};top:{px(y)}"
        if w is not None:
            s += f";width:{px(w)}"
        if h is not None:
            s += f";height:{px(h)}"
        return s

    # -- chữ ------------------------------------------------------------------
    def words(self, el):
        base = st_of(el)
        lines = []
        for para in el["paras"]:
            out = []
            for text, rst in para:
                st, t = st_of(el, rst), esc(text)
                if st["color"] != base["color"]:
                    t = f'<span style="color:{cvar(st["color"])}">{t}</span>'
                if st["bold"] and not base["bold"]:
                    t = f"<b>{t}</b>"
                out.append(t)
            lines.append("".join(out))
        return "<br>".join(lines)

    def w_text(self, el, ox, oy, anim, extra_delay=0.0, fx=None):
        st = st_of(el)
        style = self.pos(el["x"] - ox, el["y"] - oy, el["w"], el["h"] if st["va"] != "t" else None)
        style += f";font-size:{px(el['size'])};line-height:{q(st['lh'])};color:{cvar(st['color'])}"
        if el["tag"] == "p":
            style += ";font-weight:700" if st["bold"] else ""
        if st["align"] != "l":
            style += ";text-align:" + {"c": "center", "r": "right"}[st["align"]]
        if st["va"] != "t":
            style += ";align-content:" + {"m": "center", "b": "end"}[st["va"]]
        if st["ls"]:
            style += f";letter-spacing:{px(st['ls'])}"
        if st["nw"]:
            style += ";white-space:nowrap"
        more = ""
        if self.runtime and st.get("count"):
            v, d, pre, suf = st["count"]
            more = f' data-count="{v}|{d}|{pre}|{suf}"'
        self.out.append(f'<{el["tag"]}{self.attrs(style, anim, fx, extra_delay, more=more)}>{self.words(el)}</{el["tag"]}>')

    def label(self, x, y, w, h, text, size, anim, extra_delay=0.0, **st):
        """Nhãn của biểu đồ: hiện mờ dần cùng bước với biểu đồ."""
        self.w_text(dict(x=x, y=y, w=w, h=h, paras=[[(text, {})]], size=size, tag="p", st=dict(st, nw=True)), 0, 0, anim, extra_delay, "fade")

    # -- khối màu -------------------------------------------------------------
    def rect(self, x, y, w, h, fill, r="", anim=None, fx=None, extra_delay=0.0, line=None):
        style = self.pos(x, y, w, h)
        if fill and fill != "none":
            style += f";background:{cvar(fill)}"
        if line:
            style += f";border:{px(line[1])} solid {cvar(line[0])};box-sizing:border-box"
        if r:
            style += f";border-radius:{r}"
        self.out.append(f"<div{self.attrs(style, anim, fx, extra_delay)}></div>")

    def w_box(self, el, ox, oy, anim):
        self.rect(el["x"] - ox, el["y"] - oy, el["w"], el["h"], el["fill"], px(el["r"]) if el["r"] else "", anim, line=el.get("line"))

    def w_oval(self, el, ox, oy, anim):
        if not el.get("label"):
            return self.rect(el["x"] - ox, el["y"] - oy, el["w"], el["h"], el["fill"], "50%", anim, line=el.get("line"))
        text, st = el["label"]
        style = (self.pos(el["x"] - ox, el["y"] - oy, el["w"], el["h"]) + f";background:{cvar(el['fill'])};border-radius:50%;"
                 f"font-size:{px(st['size'])};line-height:1;color:{cvar(st['color'])};font-weight:700;text-align:center;"
                 "align-content:center;white-space:nowrap")
        self.out.append(f"<p{self.attrs(style, anim)}>{esc(text)}</p>")

    def w_panel(self, el, ox, oy, anim):
        style = self.pos(el["x"] - ox, el["y"] - oy, el["w"], el["h"]) + f";background:{cvar(el['fill'])}"
        if el["r"]:
            style += f";border-radius:{px(el['r'])}"
        self.out.append(f"<div{self.attrs(style, anim)}>")
        for k in el["kids"]:
            self.element(k, el["x"], el["y"], False)
        self.out.append("</div>")

    # -- hình vẽ --------------------------------------------------------------
    def svg(self, x, y, w, h, pad, body, anim, alt=None, fx=None, extra_delay=0.0):
        """Khung hình rộng thêm `pad` mỗi phía để nét dày không bị cắt."""
        wd, hd = q((w + 2 * pad) * K), q((h + 2 * pad) * K)
        p = q(-pad * K)
        more = f' aria-label="{esc(alt)}"' if alt else ' data-alt="decorative"'
        more += f' width="{wd}" height="{hd}" viewBox="0 0 {wd} {hd}"'
        g = f'<g transform="translate({q(pad * K)} {q(pad * K)})">{body}</g>' if pad else body
        self.out.append(f"<svg{self.attrs(self.pos(x - pad, y - pad), anim, fx, extra_delay, more=more)}>{g}</svg>")

    def w_line(self, el, ox, oy, anim):
        x1, y1, x2, y2, w = el["x1"] - ox, el["y1"] - oy, el["x2"] - ox, el["y2"] - oy, el["wpx"]
        if not el["arrow"] and not el["dash"] and (x1 == x2 or y1 == y2):
            if y1 == y2:
                return self.rect(min(x1, x2), y1 - w / 2, abs(x2 - x1), w, el["color"], anim=anim)
            return self.rect(x1 - w / 2, min(y1, y2), w, abs(y2 - y1), el["color"], anim=anim)
        x0, y0 = min(x1, x2), min(y1, y2)
        a, b, c, d = x1 - x0, y1 - y0, x2 - x0, y2 - y0
        col, body, pad = "#" + el["color"], "", w
        if el["arrow"]:
            L = w * (5 if w <= 4 else 3.4)
            n = math.hypot(c - a, d - b)
            ux, uy = (c - a) / n, (d - b) / n
            bx, by = c - ux * L, d - uy * L
            tri = [(c, d), (bx - uy * L / 2, by + ux * L / 2), (bx + uy * L / 2, by - ux * L / 2)]
            body = '<path d="M' + "L".join(f"{q(X * K)} {q(Y * K)}" for X, Y in tri) + f'Z" fill="{col}"/>'
            c, d, pad = bx + ux, by + uy, L / 2 + 1
        dash = f' stroke-dasharray="{q(4 * w * K)} {q(3 * w * K)}"' if el["dash"] else ""
        body = (f'<path d="M{q(a * K)} {q(b * K)}L{q(c * K)} {q(d * K)}" stroke="{col}" stroke-width="{q(w * K)}" fill="none"{dash}/>') + body
        alt = None
        if el["arrow"]:
            alt = "Mũi tên " + ("sang phải" if x2 > x1 else "xuống dưới" if y2 > y1 else "sang trái")
        self.svg(x0, y0, abs(x2 - x1), abs(y2 - y1), pad, body, anim, alt)

    def w_path(self, el, ox, oy, anim):
        d = ""
        for c in el["cmds"]:
            d += c[0] + " ".join(q(v * K) for v in c[1:])
        at = f'fill="#{el["fill"]}"' if el["fill"] else 'fill="none"'
        if el["stroke"]:
            at += f' stroke="#{el["stroke"]}" stroke-width="{q(el["sw"] * K)}" stroke-linecap="round" stroke-linejoin="round"'
            if el["dash"]:
                at += f' stroke-dasharray="{q(2.2 * el["sw"] * K)} {q(2.4 * el["sw"] * K)}"'
        self.svg(el["x"] - ox, el["y"] - oy, el["w"], el["h"], el["sw"] if el["stroke"] else 0, f'<path d="{d}" {at}/>', anim, el["alt"])

    def dot_path(self, pts, r):
        R2 = q(2 * r * K)
        a = f"a{q(r * K)} {q(r * K)} 0 1 0 "
        return "".join(f"M{q((x - r) * K)} {q(y * K)}{a}{R2} 0{a}-{R2} 0" for x, y in pts)

    def w_dots(self, el, ox, oy, anim):
        self.svg(el["x"] - ox, el["y"] - oy, el["w"], el["h"], 0, f'<path d="{self.dot_path(el["pts"], el["r"])}" fill="#{el["fill"]}"/>',
                 anim, el["alt"])

    def w_conveyor(self, el, ox, oy, anim):
        pitch, r = el["w"] / el["n"], el["d"] / 2
        d = self.dot_path([(i * pitch, r) for i in range(el["n"])], r)
        body = (f'<g><path d="{d}" fill="#{el["fill"]}"/><animateTransform attributeName="transform" type="translate" from="0 0" '
                f'to="{q(pitch * K)} 0" dur="{el["loop"]}s" repeatCount="indefinite"/></g>')
        self.svg(el["x"] - ox, el["y"] - oy, el["w"], el["h"], r, body, None, "Các hồ sơ nối nhau chạy từ trái sang phải qua các khâu")

    def w_image(self, el, ox, oy, anim):
        style = self.pos(el["x"] - ox, el["y"] - oy, el["w"], el["h"]) + ";object-fit:contain"
        self.out.append(f'<img{self.attrs(style, anim)} src="{self.img_src[el["key"]]}" alt="{esc(el["alt"])}">')

    # -- biểu đồ --------------------------------------------------------------
    def w_chart(self, el, ox, oy, anim):
        sp = el["spec"]
        if sp["kind"] == "xy":
            return self.xy(el, anim)
        x0, y0 = el["x"], el["y"]
        lx, ly, lw, lh = sp["plot"]
        n, k = len(sp["cats"]), len(sp["series"])
        g, o = sp["gap"] / 100, sp.get("overlap", 0) / 100
        horiz = sp["kind"] == "bar"
        band = (lh if horiz else lw) / n
        b = band / (k - (k - 1) * o + g)
        cluster = k * b - (k - 1) * b * o
        lo, span = sp["vmin"] / sp["scale"], (sp["vmax"] - sp["vmin"]) / sp["scale"]
        cf, vf = sp["cat_font"], sp["val_font"]
        num = lambda v: fx_num(v, sp["d"], sp.get("plus", False))
        rr = px(3)
        labels = sp.get("labels", True)
        X = lambda v: x0 + lx + (v - lo) / span * lw
        Y = lambda v: y0 + ly + lh - (v - lo) / span * lh
        for ci, cat in enumerate(sp["cats"]):
            late = .05 * ci
            for si, s in enumerate(sp["series"]):
                v, col = s["values"][ci], s["colors"][ci]
                if horiz:
                    top = y0 + ly + ci * band + (band - cluster) / 2 + si * b * (1 - o)
                    xa, xb = sorted((X(0), X(v)))
                    self.rect(xa, top, xb - xa, b, col, f"0 {rr} {rr} 0" if v >= 0 else f"{rr} 0 0 {rr}", anim, "wipeL" if v >= 0 else "wipeR", late)
                    if labels:
                        w = 90
                        if v >= 0:
                            self.label(xb + 6, top + b / 2 - vf * .64, w, vf * 1.28, num(v), vf, anim, .3 + late, bold=True)
                        else:
                            self.label(xa - 6 - w, top + b / 2 - vf * .64, w, vf * 1.28, num(v), vf, anim, .3 + late, bold=True, align="r")
                    if s.get("err") and s["err"][ci]:
                        e0, e1 = s["err"][ci]
                        self.rect(X(e0), top + b / 2 - 2, X(e1) - X(e0), 4, CYAN, px(2), anim, "wipeL", .35 + late)
                else:
                    left = x0 + lx + ci * band + (band - cluster) / 2 + si * b * (1 - o)
                    ya, yb = sorted((Y(0), Y(v)))
                    self.rect(left, ya, b, yb - ya, col, f"{rr} {rr} 0 0" if v >= 0 else f"0 0 {rr} {rr}", anim, "wipeB" if v >= 0 else "wipeT", late)
                    if labels:
                        ty = ya - vf * 1.28 - 3 if v >= 0 else yb + 4
                        self.label(left - 30, ty, b + 60, vf * 1.28, num(v), vf, anim, .3 + late, bold=True, align="c")
            if horiz:
                self.label(x0, y0 + ly + ci * band + band / 2 - cf * .64, lx - 8, cf * 1.28, cat, cf, anim, color=INK2, align="r")
            else:
                self.label(x0 + lx + ci * band - 10, y0 + ly + lh + 6, band + 20, cf * 1.28, cat, cf, anim, color=INK2, align="c")
        if horiz:
            self.rect(X(0) - .75, y0 + ly, 1.5, lh, G40, anim=anim, fx="fade")
        else:
            self.rect(x0 + lx, Y(0) - .75, lw, 1.5, G40, anim=anim, fx="fade")

    def xy(self, el, anim):
        sp = el["spec"]
        lx, ly, lw, lh = sp["plot"]
        P = lambda a, b: (q(a * lw * K), q((1 - b) * lh * K))
        body = ""
        for i in range(6):
            _, y = P(0, i / 5)
            body += f'<path d="M0 {y}H{q(lw * K)}" stroke="#{HAIR if i else G40}" stroke-width="{1.5 if i else 2}"/>'
        body += f'<path d="M0 0V{q(lh * K)}" stroke="#{G40}" stroke-width="2"/>'
        a, b = P(0, 0), P(1, 1)
        body += f'<path d="M{a[0]} {a[1]}L{b[0]} {b[1]}" stroke="#{G40}" stroke-width="3" stroke-dasharray="12 9"/>'
        pts = [P(*p) for p in sp["pts"]]
        body += ('<path d="M' + "L".join(f"{x} {y}" for x, y in pts) + f'" fill="none" stroke="#{sp["color"]}" stroke-width="6" stroke-linejoin="round"/>')
        if sp["markers"]:
            body += "".join(f'<circle cx="{x}" cy="{y}" r="9" fill="#{sp["color"]}" stroke="#FFFFFF" stroke-width="2"/>' for x, y in pts)
        self.svg(el["x"] + lx, el["y"] + ly, lw, lh, 8, body, anim, sp["alt"])
        for i in range(6):
            t = fx_num(i / 5, 1)
            self.label(el["x"], el["y"] + ly + (1 - i / 5) * lh - 12, lx - 8, 24, t, 18, anim, color=INK2, align="r")
            self.label(el["x"] + lx + i / 5 * lw - 30, el["y"] + ly + lh + 6, 60, 24, t, 18, anim, color=INK2, align="c")

    # -- bảng -----------------------------------------------------------------
    def w_table(self, el, ox, oy, anim):
        pady = max(4, (el["rh"] - el["size"] * 1.28) / 2)
        style = self.pos(el["x"] - ox, el["y"] - oy, el["w"]) + f";font-size:{px(el['size'])};line-height:1.28;color:var(--ink)"
        rows = []
        for i, row in enumerate(el["rows"]):
            cells = []
            for j, val in enumerate(row):
                head = i == 0
                st = f"padding:{px(pady)} {px(el['padx'])}"
                if head:
                    st += f";width:{px(el['cols'][j])};background:{cvar(el['head_fill'])};color:var(--white)"
                else:
                    st += f";background:{cvar(el['fills'].get((i, j), WHITE))}"
                    if (i, j) in el["inks"]:
                        st += f";color:{cvar(el['inks'][(i, j)])}"
                    if j in el["bold_cols"]:
                        st += ";font-weight:700"
                if i == 0 or len(el["rows"]) > 6:           # tiêu đề cột và bảng nhiệt: không xuống dòng
                    st += ";white-space:nowrap"
                if el["align"][j] != "l":
                    st += ";text-align:" + {"c": "center", "r": "right"}[el["align"][j]]
                cells.append(f'<{"th" if head else "td"} style="{st}">{esc(val)}</{"th" if head else "td"}>')
            rows.append("<tr>" + "".join(cells) + "</tr>")
        self.out.append(f"<table{self.attrs(style, anim)}>\n" + "\n".join(rows) + "\n</table>")

    # -- CSS chung ------------------------------------------------------------
    def css(self, faces="Barlow, Carlito, Calibri, Arial, sans-serif"):
        v = "".join(f"--{k}:#{c};" for k, c in VARS.items())
        return f""":root{{{v}}}
body{{font-family:{faces};font-size:36px;font-weight:400;line-height:1.28;color:var(--ink)}}
h1,h2,h3,p{{margin:0}}
h1,h2,h3{{font-weight:700}}
.trang{{background:#{WHITE}}}
.xanh{{background:#{NAVY}}}
@keyframes k-fade{{from{{opacity:0}}to{{opacity:1}}}}
@keyframes k-wipeL{{from{{opacity:0;clip-path:inset(0 100% 0 0)}}to{{opacity:1;clip-path:inset(0 0 0 0)}}}}
@keyframes k-wipeR{{from{{opacity:0;clip-path:inset(0 0 0 100%)}}to{{opacity:1;clip-path:inset(0 0 0 0)}}}}
@keyframes k-wipeB{{from{{opacity:0;clip-path:inset(100% 0 0 0)}}to{{opacity:1;clip-path:inset(0 0 0 0)}}}}
@keyframes k-wipeT{{from{{opacity:0;clip-path:inset(0 0 100% 0)}}to{{opacity:1;clip-path:inset(0 0 0 0)}}}}
@keyframes k-pop{{from{{opacity:0;transform:scale(.7)}}to{{opacity:1;transform:scale(1)}}}}
.a-fade{{animation:k-fade 500ms ease-out both}}
.a-wipeL{{animation:k-wipeL 600ms ease-out both}}
.a-wipeR{{animation:k-wipeR 600ms ease-out both}}
.a-wipeB{{animation:k-wipeB 600ms ease-out both}}
.a-wipeT{{animation:k-wipeT 600ms ease-out both}}
.a-pop{{animation:k-pop 500ms ease-out both}}
.fragment{{opacity:0}}
.fragment.visible{{opacity:1}}
.b-fade.visible{{animation:k-fade 500ms ease-out both}}
.b-wipeL.visible{{animation:k-wipeL 600ms ease-out both}}
.b-wipeR.visible{{animation:k-wipeR 600ms ease-out both}}
.b-wipeB.visible{{animation:k-wipeB 600ms ease-out both}}
.b-wipeT.visible{{animation:k-wipeT 600ms ease-out both}}
.b-pop.visible{{animation:k-pop 500ms ease-out both}}
.mv{{transition:transform 1000ms ease-in-out,opacity 200ms linear}}
""" + "\n".join(self.rules) + "\n"


def build_artifact(slides, root, logo_url="LOGO_URL"):
    """Ghi tệp nguồn của bản slide online: project/deck.json, project/deck.css, project/slides/*.html."""
    root = Path(root) / "project"
    (root / "slides").mkdir(parents=True, exist_ok=True)
    web = Web({"logo": logo_url})
    for s in slides:
        (root / "slides" / f"{s.sid}.html").write_text(web.section(s), encoding="utf-8")
    (root / "deck.css").write_text(web.css(), encoding="utf-8")
    ids, secs, at = [s.sid for s in slides], {}, 0
    for i, (_, count, desc) in enumerate(SECTIONS, 1):
        secs[f"s{i}"] = dict(description=desc, start=ids[at])
        at += count
    deck = dict(v=5, createdOnFiles=dict(v=1, at=datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")), lists="css",
                format=dict(v=1, shared=["project/deck.css"]), title=DECK_TITLE, order=ids, sections=secs, cover=ids[0],
                faces=dict(barlow=dict(family="Barlow", href="https://fonts.googleapis.com/css2?family=Barlow:wght@400;700&display=swap")),
                designSystems=[])
    (root / "deck.json").write_text(json.dumps(deck, ensure_ascii=False, indent=1), encoding="utf-8")
    return web


# ================================================================ HTML offline: phông, điều khiển trình chiếu
BARLOW = HERE / "fonts_barlow"
UNICODE = {
    "latin": "U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+2212",
    "vietnamese": "U+0102-0103,U+0110-0111,U+0128-0129,U+0168-0169,U+01A0-01A1,U+01AF-01B0,U+0300-0301,U+0303-0304,"
                  "U+0308-0309,U+0323,U+0329,U+1EA0-1EF9,U+20AB",
}


def data_uri(b, mime="image/png"):
    return f"data:{mime};base64," + base64.b64encode(b).decode()


def font_faces(chars, barlow):
    """Nhúng Barlow (giấy phép SIL OFL 1.1) và vài ký hiệu Barlow không có (λ, β, π, ≈...) lấy từ Carlito."""
    faces, have = [], set()
    for wt in (400, 700):
        for part, rng in UNICODE.items():
            f = Path(barlow) / f"barlow-{part}-{wt}-normal.woff2"
            faces.append(f"@font-face{{font-family:'Barlow';src:url({data_uri(f.read_bytes(), 'font/woff2')}) format('woff2');"
                         f"font-weight:{wt};font-style:normal;font-display:block;unicode-range:{rng}}}")
            try:
                from fontTools.ttLib import TTFont
                have |= set(TTFont(f).getBestCmap())
            except ImportError:
                pass
    miss = "".join(sorted(c for c in chars if have and ord(c) not in have and ord(c) > 32 and ord(c) not in (0xA0,)))
    if miss:
        from fontTools import subset
        for wt, file in ((400, "Carlito-Regular.ttf"), (700, "Carlito-Bold.ttf")):
            path = Path("/usr/share/fonts/truetype/crosextra") / file
            if not path.exists():
                continue
            opts = subset.Options()
            opts.flavor = "woff2"
            font = subset.load_font(str(path), opts)
            sb = subset.Subsetter(opts)
            sb.populate(text=miss)
            sb.subset(font)
            buf = io.BytesIO()
            subset.save_font(font, buf, opts)
            faces.append(f"@font-face{{font-family:'KyHieu';src:url({data_uri(buf.getvalue(), 'font/woff2')}) format('woff2');"
                         f"font-weight:{wt};font-style:normal;font-display:block}}")
    return "\n".join(faces), miss


APP_CSS = r"""
*{box-sizing:border-box}
html,body{margin:0;height:100%;background:#1A1A1A;overflow:hidden}
section{position:relative;width:1920px;height:1080px;overflow:hidden;-webkit-font-smoothing:antialiased}
section aside{display:none}
section div,section p{box-sizing:content-box}
table{border-collapse:collapse;table-layout:fixed}
td,th{text-align:left;vertical-align:middle;border-bottom:1.5px solid var(--hair)}
th{border-bottom:0}
.seen{animation:none!important;transition:none!important}
#deck{position:fixed;inset:0}
.cell{position:absolute;left:50%;top:var(--cy,50vh);width:1920px;height:1080px;margin:-540px 0 0 -960px;transform:scale(var(--s,.6));display:none;cursor:default}
.cell.active{display:block}
body.laser .cell{cursor:none}
/* lưới tổng quan */
body.grid #deck{overflow:auto;display:grid;grid-template-columns:repeat(auto-fill,minmax(270px,1fr));grid-auto-rows:max-content;gap:24px;padding:28px 28px 90px;align-content:start}
body.grid .cell{position:relative;display:block;left:auto;top:auto;margin:0;width:auto;height:auto;aspect-ratio:16/9;transform:none;overflow:hidden;border-radius:8px;cursor:pointer;box-shadow:0 0 0 2px rgba(255,255,255,.1)}
body.grid .cell:hover{box-shadow:0 0 0 3px #0093DD}
body.grid .cell.active{box-shadow:0 0 0 4px #FDC300}
body.grid .stage{transform:scale(var(--ts,.15));transform-origin:0 0;pointer-events:none;width:1920px;height:1080px}
body.grid .cell *{animation:none!important;transition:none!important}
body.grid .fragment{opacity:1!important;transform:none!important}
body.grid .cell::after{content:attr(data-label);position:absolute;right:8px;bottom:7px;font:700 13px/1 Barlow,Calibri,sans-serif;color:#fff;background:rgba(26,26,26,.85);padding:5px 9px;border-radius:12px}
/* ghi chú trên màn hình này */
#notes{position:fixed;left:0;right:0;bottom:0;height:var(--nh,0);display:none;background:#141414;color:#F0F0F0;border-top:3px solid #CC0000;padding:14px 34px 20px;overflow:auto;font:19px/1.55 Barlow,Calibri,sans-serif;z-index:5}
body.notes-on #notes{display:block}
.nh{font:700 14px/1.4 Barlow,Calibri,sans-serif;letter-spacing:1px;color:#FDC300;margin-bottom:6px}
.np{opacity:.45;margin:0 0 10px;max-width:1200px;position:static}
.np.now{opacity:1}
/* thanh điều khiển */
#ui{position:fixed;right:16px;bottom:calc(var(--nh,0px) + 14px);display:flex;gap:3px;align-items:center;background:rgba(26,26,26,.92);color:#fff;padding:5px 9px;border-radius:999px;opacity:0;transition:opacity .25s;z-index:10;font:600 14px/1 Barlow,Calibri,sans-serif}
body.ui-on #ui,#ui:hover,#ui:focus-within,body.grid #ui{opacity:1}
#ui button{all:unset;cursor:pointer;width:36px;height:36px;display:grid;place-items:center;border-radius:50%}
#ui button:hover,#ui button:focus-visible{background:rgba(255,255,255,.18)}
#ui button.on{background:#CC0000}
#ui svg{width:19px;height:19px;fill:none;stroke:#fff;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
#ui .pos{min-width:92px;text-align:center;font-variant-numeric:tabular-nums;line-height:1.3}
#ui .pos small{display:block;font-weight:400;font-size:12px;opacity:.75}
#ui .sep{width:1px;height:22px;background:rgba(255,255,255,.25);margin:0 5px}
#laser{position:fixed;width:18px;height:18px;margin:-9px 0 0 -9px;border-radius:50%;background:#FF1F1F;box-shadow:0 0 0 5px rgba(255,31,31,.28),0 0 18px 6px rgba(255,31,31,.5);display:none;pointer-events:none;z-index:20}
#black{position:fixed;inset:0;background:#000;display:none;z-index:30}
body.black #black{display:block}
#toast{position:fixed;left:50%;top:28px;transform:translateX(-50%);background:rgba(26,26,26,.94);color:#fff;padding:12px 22px;border-radius:10px;font:600 18px/1.4 Barlow,Calibri,sans-serif;opacity:0;transition:opacity .2s;pointer-events:none;z-index:40;max-width:80vw;text-align:center}
#toast.on{opacity:1}
#help{position:fixed;inset:0;background:rgba(26,26,26,.92);display:none;place-items:center;z-index:35;color:#fff;font:18px/1.5 Barlow,Calibri,sans-serif}
body.help #help{display:grid}
#help>div{background:#333333;border-radius:14px;padding:28px 36px;max-width:900px}
#help h2{font-size:26px;margin:0 0 14px}
#help dl{display:grid;grid-template-columns:auto 1fr;gap:8px 20px;margin:0}
#help dt{font-weight:700;color:#FDC300;white-space:nowrap}
#help dd{margin:0}
#help p{margin-top:16px;color:#BFBFBF;position:static}
/* cửa sổ diễn giả */
body.pv{background:#1A1A1A;color:#fff;overflow:hidden;font:18px/1.5 Barlow,Calibri,sans-serif;display:grid;grid-template-columns:minmax(0,1.28fr) minmax(0,1fr);gap:18px;padding:18px}
.pv .left{display:grid;grid-template-rows:auto auto 1fr;gap:14px;min-height:0}
.pv .box{position:relative;overflow:hidden;aspect-ratio:16/9;border-radius:8px;background:#000;width:100%}
.pv .box section{position:absolute;left:0;top:0;transform-origin:0 0;transform:scale(var(--k,.3))}
.pv .box .none{position:absolute;inset:0;display:grid;place-items:center;color:#BFBFBF}
.pv .row{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.1fr);gap:18px}
.pv .cap{font:700 14px/1.4 Barlow,Calibri,sans-serif;color:#FDC300;margin:0 0 6px;letter-spacing:.6px}
.pv .clock{font:700 54px/1 Barlow,Calibri,sans-serif;font-variant-numeric:tabular-nums}
.pv .pace{font-weight:700;min-height:27px}
.pv .pace.slow{color:#FF8A8A}.pv .pace.fast{color:#7CC8F0}.pv .pace.ok{color:#7ED9A6}
.pv .btns{display:flex;flex-wrap:wrap;gap:8px;margin-top:10px}
.pv button{font:600 16px/1 Barlow,Calibri,sans-serif;color:#fff;background:#3D3D3D;border:0;border-radius:8px;padding:11px 15px;cursor:pointer}
.pv button:hover{background:#555555}
.pv button.go{background:#CC0000}
.pv .right{overflow:auto;background:#141414;border-radius:10px;padding:18px 24px;font-size:var(--nf,23px);line-height:1.5}
.pv .right .np{margin-bottom:14px;max-width:none}
@page{size:1280px 720px;margin:0}
@media print{
  html,body{background:#fff!important;overflow:visible!important;height:auto!important}
  #deck{position:static!important;display:block!important;padding:0!important;overflow:visible!important}
  .cell{position:relative!important;display:block!important;left:0!important;top:0!important;margin:0!important;width:1280px!important;height:720px!important;transform:none!important;box-shadow:none!important;border-radius:0!important;overflow:hidden;break-after:page}
  .cell:last-child{break-after:auto}
  .cell::after{display:none!important}
  .stage{transform:scale(.6666667)!important;transform-origin:0 0;width:1920px;height:1080px}
  .cell *{animation:none!important;transition:none!important}
  .fragment{opacity:1!important;transform:none!important}
  #ui,#notes,#laser,#black,#toast,#help{display:none!important}
  *{-webkit-print-color-adjust:exact;print-color-adjust:exact}
}
@media (prefers-reduced-motion:reduce){.cell *{animation:none!important;transition:none!important}}
"""

APP_JS = r"""
(()=>{
'use strict';
const $=s=>document.querySelector(s),root=document.documentElement,body=document.body;
const cells=[...document.querySelectorAll('.cell')],N=cells.length,calm=matchMedia('(prefers-reduced-motion:reduce)');
const info=cells.map(c=>{
  const sec=c.querySelector('section'),fr=[...sec.querySelectorAll('.fragment')];
  const ids=[...new Set(fr.map(f=>+f.dataset.fragmentIndex))].sort((a,b)=>a-b);
  const raw=sec.querySelector('aside').textContent,m=raw.match(/^\[~(\d+) giây\]\s*/);
  return {c,sec,fr,ids,steps:ids.length,title:c.dataset.title,label:c.dataset.label,sec0:m?+m[1]:0,
    parts:raw.replace(/^\[~\d+ giây\]\s*/,'').split('[bấm]').map(s=>s.trim()),
    moving:[...sec.querySelectorAll('.a-fade,.a-wipeL,.a-wipeR,.a-wipeB,.a-wipeT,.a-pop,.fragment')],
    nums:[...sec.querySelectorAll('[data-count]')].map(e=>({e,text:e.textContent}))};
});
let acc=0;info.forEach(a=>{a.from=acc;acc+=a.sec0;a.to=acc;});
const TOTAL=acc;
let i=0,st=0,grid=false,notes=false,laser=false,pw=null,typed='',typedT,hideT,toastT,run=0,used=0;
const lv=f=>+f.dataset.fragmentIndex;
const shown=(a,f)=>a.ids.indexOf(lv(f))<st;

/* số chạy */
const live=new Map();
function count(o){
  const [v,d,pre,suf]=o.e.dataset.count.split('|'),goal=+v,dig=+d,t0=performance.now(),dur=900;
  if(calm.matches) return;
  const id={};live.set(o.e,id);
  (function tick(now){
    if(live.get(o.e)!==id) return;
    const p=Math.min(1,Math.max(0,(now-t0)/dur)),x=goal*(1-Math.pow(1-p,3));
    if(p>=1){o.e.textContent=o.text;live.delete(o.e);return;}
    o.e.textContent=pre+x.toFixed(dig).replace('.',',')+suf;requestAnimationFrame(tick);
  })(t0);
}
function settle(a){a.nums.forEach(o=>{live.delete(o.e);o.e.textContent=o.text;});}

/* dựng trạng thái */
function arrive(n,full){
  const old=info[i];settle(old);
  i=Math.max(0,Math.min(N-1,n));
  const a=info[i];st=full?a.steps:0;
  a.moving.forEach(e=>e.classList.toggle('seen',full));
  a.fr.forEach(f=>f.classList.toggle('visible',shown(a,f)));
  cells.forEach((c,k)=>c.classList.toggle('active',k===i));
  if(!full) a.nums.forEach(o=>{if(!o.e.classList.contains('fragment')) count(o);});
  sync();
}
function step(d){
  const a=info[i],hit=a.ids[d>0?st:st-1];st+=d;
  a.fr.forEach(f=>{
    if(lv(f)!==hit) return;
    f.classList.toggle('seen',d<0);
    f.classList.toggle('visible',d>0);
  });
  a.nums.forEach(o=>{if(o.e.classList.contains('fragment')&&lv(o.e)===hit){if(d>0) count(o);else{live.delete(o.e);o.e.textContent=o.text;}}});
  sync();
}
function next(){if(!run&&pw&&!pw.closed) clock(true);if(st<info[i].steps) step(1);else if(i<N-1) arrive(i+1,false);}
function prev(){if(st>0) step(-1);else if(i>0) arrive(i-1,true);}

function sync(){
  const a=info[i];
  $('#ui .pos').innerHTML=(a.label.startsWith('D')?a.label:a.label+' / '+info.filter(o=>o.label[0]!=='D').length)+(a.steps?'<small>bước '+st+' / '+a.steps+'</small>':'');
  $('#notes .nh').textContent='Ghi chú · '+a.label+' · '+a.title;
  noteParts(document,$('#notes .nb'));
  if(location.hash!=='#'+a.label) history.replaceState(null,'','#'+a.label);
  presenter();
}
function noteParts(doc,box){
  box.textContent='';
  info[i].parts.forEach((t,k)=>{const p=doc.createElement('p');p.className='np'+(k===st?' now':'');p.textContent=(k?'▸ ':'')+t;box.appendChild(p);});
  const now=box.querySelector('.now');if(now&&now.scrollIntoView) now.scrollIntoView({block:'nearest'});
}
function fit(){
  const h=notes&&!grid?Math.round(innerHeight*.3):0,ah=innerHeight-h;
  root.style.setProperty('--nh',h+'px');root.style.setProperty('--cy',ah/2+'px');
  root.style.setProperty('--s',Math.min(innerWidth/1920,ah/1080));
  if(grid) requestAnimationFrame(()=>root.style.setProperty('--ts',cells[0].clientWidth/1920));
}
const btn=(id,on)=>document.getElementById(id).classList.toggle('on',on);
function setGrid(on){settle(info[i]);grid=on;body.classList.toggle('grid',on);btn('bGrid',on);fit();if(on) requestAnimationFrame(()=>cells[i].scrollIntoView({block:'center'}));}
function setNotes(on){notes=on;body.classList.toggle('notes-on',on);btn('bNotes',on);fit();}
function setLaser(on){laser=on;body.classList.toggle('laser',on);btn('bLaser',on);if(!on) $('#laser').style.display='none';}
function spot(x,y){const s=$('#laser').style;s.display='block';s.left=x+'px';s.top=y+'px';}
function full(){if(!document.fullscreenElement){const r=root.requestFullscreen||root.webkitRequestFullscreen;if(r) r.call(root);}else document.exitFullscreen();}
function wake(){body.classList.add('ui-on');clearTimeout(hideT);hideT=setTimeout(()=>body.classList.remove('ui-on'),2400);}
function toast(t,ms){const e=$('#toast');e.textContent=t;e.classList.add('on');clearTimeout(toastT);toastT=setTimeout(()=>e.classList.remove('on'),ms||1800);}
function jump(label){const k=info.findIndex(a=>a.label===label);if(k<0) toast('Không có slide '+label);else{if(grid) setGrid(false);arrive(k,true);}}

/* cửa sổ diễn giả */
const mm=s=>{s=Math.max(0,Math.round(s));return String(Math.floor(s/60)).padStart(2,'0')+':'+String(s%60).padStart(2,'0');};
const spent=()=>used+(run?(Date.now()-run)/1000:0);
function clock(on){if(on&&!run) run=Date.now();else if(!on&&run){used=spent();run=0;}tick();}
function openPresenter(){
  if(pw&&!pw.closed){pw.focus();return;}
  pw=window.open('','manHinhDienGia','popup=yes,width=1280,height=780');
  if(!pw){toast('Trình duyệt đang chặn cửa sổ mới. Hãy cho phép cửa sổ bật lên, hoặc nhấn N để xem ghi chú tại đây.',5000);return;}
  const d=pw.document;d.open();d.write('<!doctype html><html lang="vi"><head><meta charset="utf-8"><title>Màn hình diễn giả</title></head><body></body></html>');d.close();
  document.querySelectorAll('style').forEach(s=>d.head.appendChild(d.importNode(s,true)));
  d.body.className='pv';
  d.body.innerHTML='<div class="left"><div><p class="cap" id="pc"></p><div class="box" id="cur"></div></div>'
    +'<div class="row"><div><p class="cap">Lần bấm kế tiếp</p><div class="box" id="nxt"></div></div>'
    +'<div><div class="clock" id="ck"></div><div id="tg"></div><div class="pace" id="pa"></div><div class="btns">'
    +'<button id="b1">Trước</button><button id="b2" class="go">Tiếp</button><button id="b3"></button><button id="b4">Đặt lại giờ</button><button id="b5">Chữ nhỏ</button><button id="b6">Chữ to</button></div></div></div></div>'
    +'<div class="right" id="nt"></div>';
  const on=(id,f)=>{d.getElementById(id).onclick=e=>{f();e.currentTarget.blur();};};
  let nf=23;const size=v=>{nf=Math.max(16,Math.min(40,nf+v));d.documentElement.style.setProperty('--nf',nf+'px');};
  on('b1',prev);on('b2',next);on('b3',()=>clock(!run));on('b4',()=>{used=0;run=run?Date.now():0;tick();});on('b5',()=>size(-2));on('b6',()=>size(2));
  d.addEventListener('keydown',key);
  d.getElementById('cur').addEventListener('pointermove',e=>{
    if(!laser) return;const r=e.currentTarget.getBoundingClientRect(),m=info[i].c.getBoundingClientRect();
    spot(m.left+(e.clientX-r.left)/r.width*m.width,m.top+(e.clientY-r.top)/r.height*m.height);});
  pw.addEventListener('resize',presenter);
  pw.addEventListener('beforeunload',()=>setTimeout(()=>btn('bShow',false),50));
  btn('bShow',true);presenter();setTimeout(presenter,300);
}
function clone(d,box,k,s){
  box.textContent='';
  if(k>=N){const e=d.createElement('div');e.className='none';e.textContent='Hết bộ slide';box.appendChild(e);return;}
  const a=info[k],c=d.importNode(a.sec,true);
  c.querySelectorAll('.fragment').forEach(f=>{f.classList.toggle('visible',a.ids.indexOf(lv(f))<s);});
  c.querySelectorAll('.a-fade,.a-wipeL,.a-wipeR,.a-wipeB,.a-wipeT,.a-pop,.fragment').forEach(e=>e.classList.add('seen'));
  const nums=c.querySelectorAll('[data-count]');a.nums.forEach((o,j)=>{nums[j].textContent=o.text;});
  box.appendChild(c);box.style.setProperty('--k',box.clientWidth/1920);
}
function presenter(){
  if(!pw||pw.closed) return;
  const d=pw.document,a=info[i];if(!d.getElementById('cur')) return;
  d.getElementById('pc').textContent='Slide '+a.label+' · '+a.title+(a.steps?' · bước '+st+' / '+a.steps:'');
  clone(d,d.getElementById('cur'),i,st);
  if(st<a.steps) clone(d,d.getElementById('nxt'),i,st+1);else clone(d,d.getElementById('nxt'),i+1,0);
  noteParts(d,d.getElementById('nt'));tick();
}
function tick(){
  if(!pw||pw.closed) return;
  const d=pw.document,a=info[i],t=spent(),p=d.getElementById('pa');if(!p) return;
  d.getElementById('ck').textContent=mm(t);
  d.getElementById('b3').textContent=run?'Tạm dừng':'Bắt đầu giờ';
  d.getElementById('tg').textContent=a.sec0?'Hết slide này: '+mm(a.to)+' · cả bài: '+mm(TOTAL):'Slide dự phòng, không tính giờ';
  let c='',s='';
  if(a.sec0&&t>0){if(t>a.to+5){c='slow';s='Chậm '+mm(t-a.to);}else if(t<a.from-5){c='fast';s='Nhanh '+mm(a.from-t);}else{c='ok';s='Đúng nhịp';}}
  p.className='pace '+c;p.textContent=s;
}
setInterval(tick,500);

/* phím và chuột */
function key(e){
  if(e.ctrlKey||e.metaKey||e.altKey) return;
  const k=e.key,l=k.toLowerCase(),stop=()=>e.preventDefault();
  if(k==='Escape'){if(body.classList.contains('help')) body.classList.remove('help');else if(body.classList.contains('black')) body.classList.remove('black');else if(grid) setGrid(false);typed='';return;}
  if(/^\d$/.test(k)||(l==='d'&&!typed)){
    typed+=k.toUpperCase();clearTimeout(typedT);typedT=setTimeout(()=>{typed='';},2500);
    if(/^D\d$/.test(typed)){const t=typed;typed='';toast('Tới slide '+t);jump(t);}else{const a=info.find(o=>o.label===typed);toast(typed==='D'?'Slide dự phòng: gõ tiếp 1 đến 8':a?'Slide '+typed+' · '+a.title+' · nhấn Enter':'Không có slide '+typed,2500);}
    stop();return;}
  if(k==='Enter'&&typed){const t=typed;typed='';jump(t);stop();return;}
  if(grid&&k==='Enter'){setGrid(false);stop();return;}
  if(k==='ArrowRight'||k==='ArrowDown'||k==='PageDown'||k==='Enter'||(k===' '&&!e.shiftKey)){if(grid){arrive(i+1,true);cells[i].scrollIntoView({block:'nearest'});}else next();stop();}
  else if(k==='ArrowLeft'||k==='ArrowUp'||k==='PageUp'||k==='Backspace'||(k===' '&&e.shiftKey)){if(grid){arrive(i-1,true);cells[i].scrollIntoView({block:'nearest'});}else prev();stop();}
  else if(k==='Home'){arrive(0,false);stop();}
  else if(k==='End'){arrive(info.findIndex(a=>a.label[0]==='D')-1,true);stop();}
  else if(l==='f') full();
  else if(l==='o') setGrid(!grid);
  else if(l==='n') setNotes(!notes);
  else if(l==='p') openPresenter();
  else if(l==='l') setLaser(!laser);
  else if(l==='b'||k==='.') body.classList.toggle('black');
  else if(l==='h'||k==='?') body.classList.toggle('help');
}
addEventListener('keydown',key);
cells.forEach((c,k)=>c.addEventListener('click',()=>{if(grid){arrive(k,true);setGrid(false);}else if(!String(getSelection())) next();}));
const on=(id,f)=>{const b=document.getElementById(id);b.onclick=e=>{e.stopPropagation();f();b.blur();};};
on('bPrev',prev);on('bNext',next);on('bGrid',()=>setGrid(!grid));on('bNotes',()=>setNotes(!notes));on('bShow',openPresenter);
on('bLaser',()=>setLaser(!laser));on('bFull',full);on('bHelp',()=>body.classList.toggle('help'));
$('#help').onclick=()=>body.classList.remove('help');$('#black').onclick=()=>body.classList.remove('black');
addEventListener('resize',fit);
addEventListener('mousemove',e=>{if(laser) spot(e.clientX,e.clientY);wake();});
addEventListener('hashchange',()=>{const l=location.hash.slice(1).toUpperCase();if(l&&l!==info[i].label) jump(l);});
addEventListener('beforeprint',()=>info.forEach(settle));
addEventListener('pagehide',()=>{if(pw&&!pw.closed) pw.close();});
let x0=null;
addEventListener('touchstart',e=>{x0=e.touches.length===1?e.touches[0].clientX:null;},{passive:true});
addEventListener('touchend',e=>{if(x0===null||grid) return;const dx=e.changedTouches[0].clientX-x0;x0=null;if(Math.abs(dx)>50){if(dx<0) next();else prev();}});
const h=location.hash.slice(1).toUpperCase(),k0=info.findIndex(a=>a.label===h);
fit();(document.fonts&&document.fonts.ready||Promise.resolve()).then(()=>{arrive(k0<0?0:k0,k0>0);wake();});
})();
"""

ICONS = {
    "bPrev": ("Lùi một bước (←)", '<path d="M15 5l-7 7 7 7"/>'),
    "bNext": ("Tiến một bước (→, Space)", '<path d="M9 5l7 7-7 7"/>'),
    "bGrid": ("Tổng quan (O)", '<path d="M4 4h6v6H4zM14 4h6v6h-6zM4 14h6v6H4zM14 14h6v6h-6z"/>'),
    "bNotes": ("Ghi chú trên màn hình này (N)", '<path d="M5 4h14v16H5zM8.5 9h7M8.5 13h7M8.5 17h4"/>'),
    "bShow": ("Màn hình diễn giả (P)", '<path d="M3 5h18v11H3zM9 20h6M12 16v4"/>'),
    "bLaser": ("Con trỏ laser (L)", '<path d="M12 9a3 3 0 1 0 0 6 3 3 0 0 0 0-6zM12 3v2M12 19v2M3 12h2M19 12h2"/>'),
    "bFull": ("Toàn màn hình (F)", '<path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/>'),
    "bHelp": ("Phím tắt (H)", '<path d="M9 9a3 3 0 1 1 4 2.8c-.7.3-1 .8-1 1.7M12 17.4v.2"/>'),
}
HELP = [("→  Space  Enter", "Bước kế tiếp (nhấp chuột vào slide cũng được)"), ("←  Backspace", "Lùi một bước"),
        ("P", "Màn hình diễn giả: ghi chú, bước kế tiếp, đồng hồ"), ("F", "Toàn màn hình"), ("O", "Lưới tổng quan"),
        ("N", "Ghi chú ngay trên màn hình này"), ("L", "Con trỏ laser"), ("B", "Tắt hình tạm thời"),
        ("Gõ số rồi Enter", "Tới slide theo thứ tự, ví dụ 8 Enter"), ("D rồi 1 đến 8", "Mở slide dự phòng D1 đến D8"),
        ("Ctrl + P", "In hoặc lưu PDF 16:9")]


def build_html(slides, imgs, out, barlow=BARLOW):
    web = Web({k: data_uri(v) for k, v in imgs.items()}, runtime=True)
    cells, labels = [], [str(i) for i in range(1, len(MAIN) + 1)] + [f"D{i}" for i in range(1, len(BACKUP) + 1)]
    assert len(labels) == len(slides)
    for s, lab in zip(slides, labels):
        cells.append(f'<div class="cell" data-label="{lab}" data-title="{esc(s.title)}"><div class="stage">\n{web.section(s)}</div></div>')
    body = "\n".join(cells)
    chars = set(re.sub(r"<[^>]+>", "", re.sub(r"<aside>.*?</aside>", "", body, flags=re.S)))
    faces, miss = font_faces({c for c in html.unescape("".join(chars)) if ord(c) > 126} | {"▸"}, barlow)
    ui = "".join(('<span class="pos"></span>' if b == "bNext" else '<span class="sep"></span>' if b == "bGrid" else "") +
                 f'<button id="{b}" title="{t}" aria-label="{t}"><svg viewBox="0 0 24 24" aria-hidden="true">{p}</svg></button>'
                 for b, (t, p) in ICONS.items())
    help_ = "".join(f"<dt>{esc(a)}</dt><dd>{b}</dd>" for a, b in HELP)
    doc = f"""<!doctype html>
<html lang="vi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{DECK_TITLE} · Chu Thái Nguyên</title>
<style>
{faces}
</style>
<style>
{web.css("Barlow, KyHieu, Carlito, Calibri, Arial, sans-serif")}
{APP_CSS}</style>
</head>
<body>
<main id="deck">
{body}
</main>
<div id="notes" aria-live="polite"><div class="nh"></div><div class="nb"></div></div>
<nav id="ui" aria-label="Điều khiển trình chiếu">{ui}</nav>
<div id="laser"></div><div id="black"></div><div id="toast" role="status"></div>
<div id="help"><div><h2>Phím tắt khi trình chiếu</h2><dl>{help_}</dl>
<p>Hai màn hình: nhấn P để mở màn hình diễn giả, kéo cửa sổ slide sang máy chiếu rồi nhấn F.</p></div></div>
<script>{APP_JS}</script>
</body>
</html>
"""
    Path(out).write_text(doc, encoding="utf-8")
    return miss


def main():
    ap = argparse.ArgumentParser(description="Dựng slide bảo vệ v4.0")
    ap.add_argument("--artifact", help="ghi tệp nguồn của bản slide online vào thư mục này")
    ap.add_argument("--logo-url", default="LOGO_URL", help="địa chỉ logo đã tải lên cho bản online")
    ap.add_argument("--barlow", default=str(BARLOW), help="thư mục chứa phông Barlow (woff2)")
    ap.add_argument("--out", default=str(HERE), help="thư mục xuất PPTX và HTML")
    a = ap.parse_args()
    slides, imgs, out = build_slides(load_notes(), load_rfq()), load_images(), Path(a.out)
    assert len(slides) == len(MAIN) + len(BACKUP) == sum(c for _, c, _ in SECTIONS)
    build_pptx(slides, imgs, out / f"{NAME}.pptx")
    miss = build_html(slides, imgs, out / f"{NAME}.html", a.barlow)
    for ext in ("pptx", "html"):
        f = out / f"{NAME}.{ext}"
        print(f.name, f"{f.stat().st_size / 1024:.0f} KB")
    print("Ký hiệu lấy từ Carlito:", miss or "không có")
    if a.artifact:
        build_artifact(slides, a.artifact, a.logo_url)
        print("Bản online:", a.artifact)


if __name__ == "__main__":
    main()
