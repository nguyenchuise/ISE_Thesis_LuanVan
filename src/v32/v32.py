# -*- coding: utf-8 -*-
"""Tai cau truc luan van v3.1 (ban tren Drive) thanh v3.2 theo khung 7 chuong.
python v32.py <in.docx> <out.docx> [pages.json]
"""
import copy, json, re, sys, zipfile
from lxml import etree
sys.path.insert(0, __import__('os').path.dirname(__file__))
from dx import *  # noqa
import content as C

SRC, DST = sys.argv[1], sys.argv[2]
PAGES = json.load(open(sys.argv[3])) if len(sys.argv) > 3 else {}

zin = zipfile.ZipFile(SRC)
files = {n: zin.read(n) for n in zin.namelist()}
root = etree.fromstring(files['word/document.xml'])
body = root.find(q('body'))
E = list(body)
assert len(E) == 692, len(E)
LOG = []


def T(i):
    return ptext(E[i])


# kiem tra moc
for i, s in [(105, 'CHƯƠNG 1. GIỚI THIỆU'), (168, 'CHƯƠNG 2.'), (251, 'CHƯƠNG 3.'), (362, 'CHƯƠNG 4.'),
             (521, 'CHƯƠNG 5.'), (580, 'CHƯƠNG 6.'), (619, 'TÀI LIỆU THAM KHẢO'), (663, 'PHỤ LỤC A'),
             (674, 'PHỤ LỤC B'), (686, 'PHỤ LỤC C'), (43, 'DANH SÁCH HÌNH'), (57, 'DANH SÁCH BẢNG')]:
    assert T(i).startswith(s), (i, T(i)[:40])

# ============================================================ 1. BANG ANH XA
SEC = {'1.1': '1.1', '1.2': '3.2', '1.2.1': '3.1.3', '1.2.2': '3.2.1', '1.2.3': '3.2.2', '1.2.4': '3.2.3',
       '1.3': '1.2.2', '1.4': '1.2.3', '1.5': '1.3', '1.6': '1.5', '1.7': '2.2.5', '1.8': '1.6',
       '2.1': '2.1', '2.2.1': '2.1.7', '2.2.2': '2.1.8', '2.2.3': '2.1.9', '2.2.4': '2.1.10', '2.2.5': '2.2.2',
       '2.3': '2.3.1', '2.4': '2.2.4', '2.5': '2.2.1',
       '3.1': '4.1', '3.1.1': '3.1.2', '3.1.2': '4.1.1', '3.1.3': '4.1.2', '3.1.4': '4.1.3',
       '3.2': '4.2', '3.3': '4.3', '3.4': '5.1', '3.4.6': '5.3.1', '3.5': '2.3.3', '3.6': '5.5.1',
       '4.1': '4.2', '4.2': '4.3', '4.3': '5.2', '4.4': '5.3', '4.5': '5.4', '4.6': '5.5.2',
       '6.1': '7.1', '6.2': '7.2', '6.2.1': '7.2.1', '6.2.2': '7.2.2', '6.3': '7.3', '6.4': '7.4', '6.5': '7.6'}
for k in range(1, 7):
    SEC['2.1.%d' % k] = '2.1.%d' % k
for k in range(1, 4):
    SEC['3.2.%d' % k] = '4.2.%d' % k
    SEC['3.3.%d' % k] = '4.3.%d' % k
for k in range(1, 6):
    SEC['3.4.%d' % k] = '5.1.%d' % k
    SEC['4.1.%d' % k] = '4.2.%d' % (k + 3)
    SEC['4.4.%d' % k] = '5.3.%d' % (k + 1)
for k in range(1, 5):
    SEC['4.2.%d' % k] = '4.3.%d' % (k + 3)
for k in range(1, 8):
    SEC['4.3.%d' % k] = '5.2.%d' % k
for a, n in [('5.1', 0), ('5.2', 3), ('5.3', 4), ('5.4', 3), ('5.5', 4), ('5.6', 0)]:
    SEC[a] = '6' + a[1:]
    for k in range(1, n + 1):
        SEC['%s.%d' % (a, k)] = '6%s.%d' % (a[1:], k)
for x in ['A.1', 'A.2', 'B.1', 'B.2', 'B.3']:
    SEC[x] = x

TAB = {'1.1': '3.2', '1.2': '3.3', '1.3': '1.1', '1.4': '1.2', '2.1': '2.1', '2.2': '2.2', '2.3': '2.4',
       '3.1': '3.1', '3.2': '4.1', '3.3': '4.2', '3.4': '4.8', '3.5': '2.6',
       '5.1': '6.1', '5.2': '6.2', '5.3': '6.3', '5.4': '6.4', '6.1': '7.2', '6.2': '7.3', '6.3': '7.4'}
for k in range(1, 6):
    TAB['4.%d' % k] = '4.%d' % (k + 2)
for k in range(6, 10):
    TAB['4.%d' % k] = '4.%d' % (k + 3)
for k in range(10, 23):
    TAB['4.%d' % k] = '5.%d' % (k - 9)
for x in ['A.1', 'A.2', 'B.1', 'B.2', 'B.3', 'C.1']:
    TAB[x] = x
FIG = {'1.1': '3.1', '1.2': '3.2', '3.1': '2.1', '4.1': '4.1', '4.2': '4.2', '4.3': '4.3', '4.4': '4.4',
       '4.5': '5.1', '4.6': '5.2', '4.7': '5.3', '4.8': '5.4', '4.9': '5.5'}

CAPRE = re.compile(r'^(Hình|Bảng) ([0-9A-C]+\.[0-9]+):')


def is_heading(p):
    return pstyle(p).startswith('Heading')


def is_caption(p):
    return p.tag == q('p') and not in_table(p) and CAPRE.match(ptext(p)) is not None


def paras_of(i):
    el = E[i]
    if el.tag == q('p'):
        return [el]
    return list(el.iter(q('p')))


def find_in(i, sub):
    hits = [p for p in paras_of(i) if sub in ptext(p)]
    assert len(hits) == 1, ('find_in', i, sub, len(hits))
    return hits[0]


def fix(i, old, new):
    replace(find_in(i, old), old, new)
    LOG.append(('fix', i, old[:40], new[:40]))


# ------------------------------------------------ 1a. sua truoc khi anh xa
fix(245, 'Mục 2.1–2.2', 'Mục 2.1')
fix(284, 'tại mục 4.1.', 'tại mục 4.1.2.')
fix(303, 'tại mục 4.2.', 'tại mục 4.2.4.')
fix(315, 'tại mục 4.3.', 'tại mục 4.3.1.')
fix(155, 'Định nghĩa từng trường ở Mục 3.1.', 'Định nghĩa từng trường ở Mục 3.1.3.')

# ------------------------------------------------ 1b. anh xa tham chieu cheo
NUM = r'(?:\d{1,2}|[A-C])\.\d{1,2}(?:\.\d{1,2})?(?!\d)'
REFRE = re.compile(r'(Mục|mục|Bảng|bảng|Hình|(?<!mô )hình|§)(\s*)(' + NUM +
                   r'(?:(?:\s*[–-]\s*|,\s*|\s+và\s+|\s+hoặc\s+)' + NUM + r')*)')
WARN = []


def map_ref(m):
    kind = m.group(1).lower()
    table = SEC if kind in ('mục', '§') else (TAB if kind == 'bảng' else FIG)

    def one(n):
        n0 = n.group(0)
        if n0 not in table:
            WARN.append((kind, n0, m.group(0)))
            return n0
        return table[n0]
    return m.group(1) + m.group(2) + re.sub(NUM, one, m.group(3))


SKIP = set(range(44, 56)) | set(range(58, 105)) | set(range(619, 662)) | {38}
nref = 0
for i, el in enumerate(E):
    if i in SKIP or el.tag not in (q('p'), q('tbl')):
        continue
    for p in paras_of(i):
        if is_heading(p) or is_caption(p):
            continue
        ch = regex_sub(p, REFRE, map_ref)
        for a, b in ch:
            LOG.append(('ref', i, a, b))
        nref += len(ch)
print('tham chieu da doi:', nref, '| canh bao:', WARN)
assert not WARN, WARN

# ------------------------------------------------ 1c. sua sau khi anh xa
fix(578, 'Mục 2.2.4 và 2.2.1', 'Mục 2.2.1 và 2.2.4')
fix(218, 'kiểm tra bằng dữ liệu ở Chương 4.', 'kiểm tra bằng dữ liệu ở Chương 5.')
fix(354, 'Toàn bộ đánh giá ở Chương 4 là', 'Toàn bộ đánh giá ở Chương 4 và các mục 5.1–5.4 là')
fix(420, 'trụ cột biện luận ở Chương 5.', 'trụ cột biện luận ở Chương 6.')
fix(514, 'Chương 5 biện luận nguyên nhân.', 'Chương 6 biện luận nguyên nhân.')
fix(523, 'Chương 4 đưa tới', 'Chương 4 và Chương 5 đưa tới')
fix(571, 'ở Chương 6.', 'ở Chương 7.')
fix(689, 'Số liệu nền Chương 1', 'Số liệu nền Chương 3')
fix(131, 'Ba luận cứ trên hội tụ thành lý do', 'Hai biểu hiện trên, cộng với tần suất quyết định cao ở Mục 3.1.3, '
    'hội tụ thành lý do')
fix(171, 'Phần này trình bày cơ sở thống kê cho BT1 và BT2.', 'Sáu mục đầu (2.1.1–2.1.6) trình bày cơ sở thống kê cho '
    'BT1 và BT2; bốn mục sau (2.1.7–2.1.10) trình bày lý thuyết định giá đấu thầu cạnh tranh cho BT3.')
fix(222, 'Nhánh lý thuyết thứ hai xử lý câu hỏi', 'Nhánh quản trị doanh thu (Revenue Management) xử lý câu hỏi')
# APA trong van ban
fix(178, 'Jarque–Bera (1980)', 'Jarque–Bera (Jarque & Bera, 1980)')
fix(190, '(Hosmer, Lemeshow & Sturdivant, 2013)', '(Hosmer và cộng sự, 2013)')
fix(230, '(Guerre, Perrigne & Vuong, 2000)', '(Guerre và cộng sự, 2000)')
fix(248, 'Kohavi, Tang và Xu (2020)', 'Kohavi và cộng sự (2020)')
fix(358, 'Kohavi, Tang và Xu (2020)', 'Kohavi và cộng sự (2020)')
fix(223, 'Gallego & van Ryzin (1994)', 'Gallego và van Ryzin (1994)')
fix(223, 'Talluri & van Ryzin (2004)', 'Talluri và van Ryzin (2004)')
fix(238, 'Talluri & van Ryzin (2004)', 'Talluri và van Ryzin (2004)')
fix(314, 'bằng thuật toán Brent.', 'bằng thuật toán Brent (Brent, 1973).')
fix(201, 'rất nhạy với vi phạm phân phối chuẩn', 'rất nhạy với vi phạm phân phối chuẩn (Bartlett, 1937)')
fix(201, 'không đòi hỏi phân phối chuẩn', 'không đòi hỏi phân phối chuẩn (Kruskal & Wallis, 1952)')
# dat lai toan van
set_segs(E[111], C.P111)
set_segs(E[159], C.P159)
set_segs(E[166], C.P16[0])
set_segs(E[169], C.P2_INTRO)
set_segs(E[206], C.P206)
set_segs(E[363], C.P4_INTRO)

# ------------------------------------------------ 1d. chu thich bang/hinh: danh so moi
for i, el in enumerate(E):
    if el.tag != q('p') or i in SKIP or not is_caption(el):
        continue
    m = CAPRE.match(ptext(el))
    kind, old = m.group(1), m.group(2)
    new = (TAB if kind == 'Bảng' else FIG)[old]
    replace(el, '%s %s:' % (kind, old), '%s %s:' % (kind, new))
replace(E[524], 'của Chương 4', 'của Chương 4 và Chương 5')

# ============================================================ 2. PHAN TU MOI
TPL_BODY = E[107]
TPL_CAP = E[136]
TPL_TBL = E[607]
TPL_H = {1: E[105], 2: E[106], 3: E[112]}
TPL_REF = E[622]


def P(segs):
    return clone_para(TPL_BODY, segs)


def H(level, text):
    tpl = TPL_H[level]
    np_ = strip_para(tpl)
    r_tpl = tpl.find(q('r'))
    r = etree.SubElement(np_, q('r'))
    rp = r_tpl.find(q('rPr'))
    if rp is not None:
        r.append(copy.deepcopy(rp))
    t = etree.SubElement(r, q('t'))
    t.text = text
    t.set(XML_SPACE, 'preserve')
    if level == 1:
        set_ppr_flag(np_, 'pageBreakBefore', True)
    return np_


def CAP(text):
    np_ = strip_para(TPL_CAP)
    set_segs(np_, [(text, 'i')], base=copy.deepcopy(TPL_CAP.find('.//' + q('rPr'))))
    return np_


def TBL(spec):
    widths, header, rows = spec['widths'], spec['header'], spec['rows']
    assert sum(widths) == 9000, sum(widths)
    tb = copy.deepcopy(TPL_TBL)
    trs = tb.findall(q('tr'))
    tr_h, tr_b = trs[0], trs[1]
    for tr in trs:
        tb.remove(tr)
    grid = tb.find(q('tblGrid'))
    for g in list(grid):
        grid.remove(g)
    for w in widths:
        g = etree.SubElement(grid, q('gridCol'))
        g.set(q('w'), str(w))
    keep = len(rows) <= 6

    def mkrow(tr_tpl, cells, header_row):
        tr = copy.deepcopy(tr_tpl)
        for a in list(tr.attrib):
            if 'paraId' in a or 'textId' in a:
                del tr.attrib[a]
        tcs = tr.findall(q('tc'))
        tc_tpl = tcs[0]
        for tc in tcs:
            tr.remove(tc)
        for w, val in zip(widths, cells):
            tc = copy.deepcopy(tc_tpl)
            tc.find(q('tcPr')).find(q('tcW')).set(q('w'), str(w))
            ps = tc.findall(q('p'))
            for extra in ps[1:]:
                tc.remove(extra)
            p = ps[0]
            for a in list(p.attrib):
                if 'paraId' in a or 'textId' in a:
                    del p.attrib[a]
            base = copy.deepcopy(p.find('.//' + q('rPr')))
            for tag in ('b', 'bCs'):
                for e in base.findall(q(tag)):
                    base.remove(e)
            segs = norm_segs(val)
            if header_row:
                segs = [(s, st + 'b') for s, st in segs]
            set_segs(p, segs, base=base)
            if not header_row:
                ppr = p.find(q('pPr'))
                for e in ppr.findall(q('jc')):
                    ppr.remove(e)
                if not keep:
                    set_ppr_flag(p, 'keepNext', False)
            tr.append(tc)
        return tr
    tb.append(mkrow(tr_h, header, True))
    for row in rows:
        assert len(row) == len(widths)
        tb.append(mkrow(tr_b, row, False))
    return tb


def REFP(segs):
    return clone_para(TPL_REF, segs)


# ============================================================ 3. TRINH TU MOI
HEADRE = re.compile(r'^(\d+(?:\.\d+)+)\.\s+(.*)$')


def HO(i, text=None):
    """Thay tieu de cu i bang tieu de moi; text=None: tu doi so theo SEC, giu ten."""
    old = T(i)
    if text is None:
        m = HEADRE.match(old)
        text = SEC[m.group(1)] + '. ' + m.group(2)
    num = text.split(' ')[0].rstrip('.')
    level = num.count('.') + 1
    return ('HO', i, H(level, text))


def rng(a, b):
    return list(range(a, b + 1))


def auto_heads(idx_list):
    out = []
    for i in idx_list:
        if E[i].tag == q('p') and is_heading(E[i]):
            out.append(HO(i))
        else:
            out.append(i)
    return out


SEQ = []
SEQ += rng(0, 43) + [('LOF', 'Hình'), 56, 57, ('LOF', 'Bảng')]
# ---- Chuong 1
SEQ += [105, HO(106, '1.1. Ngữ cảnh nghiên cứu'), 107] + [P(x) for x in C.P11]
SEQ += [H(2, '1.2. Mô tả vấn đề nghiên cứu'), P(C.P12_INTRO), H(3, '1.2.1. Vấn đề ứng dụng')] + [P(x) for x in C.P121]
SEQ += [HO(134, '1.2.2. Nền tảng đã có và giới hạn của nền tảng đó')] + rng(135, 138)
SEQ += [HO(139, '1.2.3. Khoảng trống nghiên cứu'), 133] + rng(140, 142) + [P(C.P123_END)]
SEQ += [HO(143, '1.3. Câu hỏi nghiên cứu'), 144, P(C.P13_LINK)] + rng(145, 149)
SEQ += [H(2, '1.4. Mục tiêu nghiên cứu'), P(C.P14A), CAP(C.CAP13), TBL(C.TBL13), P(C.P14B)]
SEQ += [HO(150, '1.5. Phạm vi và giới hạn của nghiên cứu')] + rng(151, 157)
SEQ += [HO(165, '1.6. Cấu trúc báo cáo'), 166, P(C.P16[1])]
# ---- Chuong 2
SEQ += [('HO', 168, H(1, 'CHƯƠNG 2. CƠ SỞ LÝ THUYẾT')), 169, HO(170, '2.1. Cơ sở lý thuyết'), 171] + rng(172, 204)
SEQ += [HO(207), 206] + rng(208, 210) + [HO(211)] + rng(212, 214) + [HO(215)] + rng(216, 220) + [HO(221)] + rng(222, 226)
SEQ += [H(2, '2.2. Các nghiên cứu liên quan'), P(C.P22_INTRO)]
SEQ += [HO(244, '2.2.1. Các nghiên cứu ứng dụng gần đây')] + rng(245, 249)
SEQ += [HO(227, '2.2.2. Các hướng nghiên cứu không theo đuổi')] + rng(228, 230)
SEQ += [H(3, '2.2.3. Ưu điểm, hạn chế và điểm kế thừa'), P(C.P223A), CAP(C.CAP23), TBL(C.TBL23), P(C.P223B)]
SEQ += [HO(235, '2.2.4. Định vị nghiên cứu và khoảng trống')] + rng(236, 243)
SEQ += [HO(158, '2.2.5. Đóng góp mới của luận văn')] + rng(159, 164)
SEQ += [HO(231, '2.3. Phương pháp luận'), P(C.P23_INTRO), H(3, '2.3.1. Khung tổ chức hai trục dựa trên CRISP-DM')]
SEQ += rng(232, 234) + [P(C.P231_FIG), 253, 254]
SEQ += [H(3, '2.3.2. Quy trình nghiên cứu và liên kết với mục tiêu'), P(C.P232), CAP(C.CAP25), TBL(C.TBL25)]
SEQ += [HO(348, '2.3.3. Bộ chỉ số đánh giá và quy tắc báo cáo')] + rng(349, 352)
SEQ += [H(3, '2.3.4. Ba lớp kiểm chứng: xác minh, thẩm định và thí điểm'), P(C.P234A), CAP(C.CAP27), TBL(C.TBL27),
        P(C.P234B)]
# ---- Chuong 3
SEQ += [('HO', 251, H(1, 'CHƯƠNG 3. ĐỐI TƯỢNG NGHIÊN CỨU')), P(C.P3_INTRO),
        H(2, '3.1. Tổng quan về đối tượng nghiên cứu'), H(3, '3.1.1. Doanh nghiệp và quy trình báo giá'), 108, 109,
        P(C.P311)]
SEQ += [HO(256, '3.1.2. Hệ thống dữ liệu và cấu trúc hai cấp')] + rng(257, 260)
SEQ += [HO(112, '3.1.3. Quy mô và nhịp độ của hoạt động báo giá')] + rng(113, 116)
SEQ += [HO(110, '3.2. Xác định vấn đề'), 111, HO(117)] + rng(118, 124) + [HO(125)] + rng(126, 129)
SEQ += [HO(130), 131, 132]
SEQ += [H(3, '3.2.4. Đề xuất hướng giải pháp'), P(C.P324A), CAP(C.CAP34), TBL(C.TBL34), P(C.P324B)]
# ---- Chuong 4
SEQ += [('HO', 362, H(1, 'CHƯƠNG 4. GIẢI QUYẾT VẤN ĐỀ (I): DỰ BÁO THỜI GIAN XỬ LÝ VÀ XÁC SUẤT THẮNG')), 363]
SEQ += [HO(255, '4.1. Thu thập và chuẩn bị dữ liệu'), P(C.P41)] + auto_heads(rng(261, 273))
SEQ += [HO(274, '4.2. Bài toán 1 – Mô hình dự báo thời gian xử lý'), P(C.P42)] + auto_heads(rng(275, 292))
SEQ += auto_heads(rng(365, 399))
SEQ += [HO(293, '4.3. Bài toán 2 – Mô hình dự báo xác suất thắng'), P(C.P43)] + auto_heads(rng(294, 306))
SEQ += [HO(402), 401] + auto_heads(rng(403, 425))
SEQ += [H(2, '4.4. Kết quả sơ bộ và đầu vào cho Chương 5')] + [P(x) for x in C.P44]
# ---- Chuong 5
SEQ += [H(1, 'CHƯƠNG 5. GIẢI QUYẾT VẤN ĐỀ (II): TỐI ƯU GIÁ BÁO THẦU VÀ KIỂM CHỨNG'), P(C.P5_INTRO)]
SEQ += [HO(307, '5.1. Bài toán 3 – Mô hình tối ưu giá báo thầu')] + auto_heads(rng(308, 336))
SEQ += [HO(426, '5.2. Bài toán 3 – Kết quả tối ưu giá và kiểm định giả thuyết')] + auto_heads(rng(427, 475))
SEQ += auto_heads(rng(476, 478)) + auto_heads(rng(337, 347)) + auto_heads(rng(479, 514))
SEQ += [H(2, '5.5. Thiết kế thực nghiệm kiểm chứng'), P(C.P55)]
SEQ += [HO(353, '5.5.1. Thiết kế thực nghiệm A/B ba nhánh')] + rng(354, 359)
SEQ += [HO(515, '5.5.2. Tham số cỡ mẫu và thời gian chạy')] + rng(516, 519)
# ---- Chuong 6
SEQ += [('HO', 521, H(1, 'CHƯƠNG 6. PHÂN TÍCH KẾT QUẢ VÀ THẢO LUẬN'))] + auto_heads(rng(522, 579))
# ---- Chuong 7
SEQ += [('HO', 580, H(1, 'CHƯƠNG 7. KẾT LUẬN VÀ KIẾN NGHỊ')),
        HO(581, '7.1. Kết luận theo câu hỏi và mục tiêu nghiên cứu')] + rng(582, 585)
SEQ += [P(C.P71), CAP(C.CAP71), TBL(C.TBL71), 586]
SEQ += auto_heads(rng(587, 598)) + [HO(599, '7.3. Kiến nghị vận hành: đồng bộ định giá và điều phối')] + rng(600, 608)
SEQ += auto_heads(rng(609, 614))
SEQ += [H(2, '7.5. Kế hoạch thực hiện'), P(C.P75A), CAP(C.CAP75), TBL(C.TBL75), P(C.P75B)]
SEQ += auto_heads(rng(615, 617))
# ---- TLTK + phu luc
SEQ += [619, ('REFS',), ('SECT', 'main', 662)]
SEQ += rng(663, 672) + [('SECT', 'A', 673)] + rng(674, 684) + [('SECT', 'B', 685)] + rng(686, 690)

# kiem tra phu kin
used = []
for it in SEQ:
    if isinstance(it, int):
        used.append(it)
    elif it[0] == 'HO':
        used.append(it[1])
    elif it[0] == 'SECT':
        used.append(it[2])
DROP = set(range(44, 56)) | set(range(58, 105)) | set(range(620, 662)) | \
    {167, 250, 252, 360, 361, 364, 400, 520, 618, 205}
dup = {x for x in used if used.count(x) > 1}
assert not dup, dup
missing = set(range(0, 691)) - set(used) - DROP
assert not missing, sorted(missing)
assert not (set(used) & DROP), set(used) & DROP
for i in DROP:
    el = E[i]
    t = ptext(el) if el.tag == q('p') else ''
    ok = (pstyle(el).startswith('TOC') or t == '' or i in (205, 252, 364, 400) or 620 <= i < 662)
    assert ok, (i, t[:50])
LOG.append(('drop', sorted(DROP - set(range(44, 105)) - set(range(620, 662)))))
for i in (205, 252, 364, 400):
    LOG.append(('drop-text', i, T(i)[:70]))

# ============================================================ 4. LAP RAP THAN BAI
sect_final = E[691]
for el in list(body):
    body.remove(el)


def sect_para(footer_rid, restart):
    sp = copy.deepcopy(sect_final)
    sp.find(q('footerReference')).set(q('id', R), footer_rid)
    for e in sp.findall(q('pgNumType')):
        sp.remove(e)
    if restart:
        pg = etree.Element(q('pgNumType'))
        pg.set(q('start'), '1')
        sp.find(q('pgMar')).addnext(pg)
    p = etree.Element(q('p'))
    ppr = etree.SubElement(p, q('pPr'))
    ppr.append(sp)
    return p


FOOT = {'main': 'rId20', 'A': 'rId901', 'B': 'rId902', 'C': 'rId903'}
lof_slots = {}
for it in SEQ:
    if isinstance(it, int):
        body.append(E[it])
    elif it[0] == 'HO':
        body.append(it[2])
    elif it[0] == 'LOF':
        mark = etree.SubElement(body, q('p'))
        lof_slots[it[1]] = mark
    elif it[0] == 'REFS':
        for segs in C.REFS:
            body.append(REFP(segs))
    elif it[0] == 'SECT':
        body.append(sect_para(FOOT[it[1]], it[1] != 'main'))
    else:
        body.append(it)
final = copy.deepcopy(sect_final)
final.find(q('footerReference')).set(q('id', R), FOOT['C'])
pg = etree.Element(q('pgNumType'))
pg.set(q('start'), '1')
final.find(q('pgMar')).addnext(pg)
body.append(final)
# sectPr cua phu luc A, B: footer A, B (doan sect dat CUOI moi phan)
# doan SECT 'main' ket thuc phan chinh; 'A' ket thuc phu luc A; 'B' ket thuc phu luc B; final = phu luc C

# doan van ngay sau bang: them khoang cach truoc
nsp = 0
for tb in body.findall(q('tbl')):
    nx = tb.getnext()
    if nx is None or nx.tag != q('p') or is_heading(nx) or is_caption(nx) or ptext(nx) == '':
        continue
    ppr = nx.find(q('pPr'))
    if ppr is None:
        ppr = etree.Element(q('pPr')); nx.insert(0, ppr)
    sp = ppr.find(q('spacing'))
    if sp is None:
        sp = ppr_insert(ppr, etree.Element(q('spacing')))
    if sp.get(q('before')) is None:
        sp.set(q('before'), '160'); nsp += 1
LOG.append(('spacing sau bang', nsp))

# tieu de luon di cung doan sau
for p in body.findall(q('p')):
    if pstyle(p) in ('Heading1', 'Heading2', 'Heading3'):
        set_ppr_flag(p, 'keepNext', True)

# TLTK bat dau trang moi
tl = [p for p in body.findall(q('p')) if ptext(p) == 'TÀI LIỆU THAM KHẢO'][0]
set_ppr_flag(tl, 'pageBreakBefore', True)

# ============================================================ 5. BOOKMARK, MUC LUC, DANH SACH HINH/BANG
for tag in ('bookmarkStart', 'bookmarkEnd'):
    pass
# xoa bookmark _Toc va _LoF cu
names = {}
for bs in list(root.iter(q('bookmarkStart'))):
    names[bs.get(q('id'))] = bs.get(q('name'))
rm_ids = {i for i, n in names.items() if n and (n.startswith('_Toc') or n.startswith('_LoF'))}
for el in list(root.iter(q('bookmarkStart'))) + list(root.iter(q('bookmarkEnd'))):
    if el.get(q('id')) in rm_ids:
        el.getparent().remove(el)
BID = [20000]


def add_bm(p, name):
    bs = etree.Element(q('bookmarkStart'))
    bs.set(q('id'), str(BID[0]))
    bs.set(q('name'), name)
    be = etree.Element(q('bookmarkEnd'))
    be.set(q('id'), str(BID[0]))
    BID[0] += 1
    ppr = p.find(q('pPr'))
    if ppr is not None:
        ppr.addnext(bs)
    else:
        p.insert(0, bs)
    p.append(be)


sdt = [el for el in body if el.tag == q('sdt')][0]
kids = list(body)
iA = [k for k, el in enumerate(kids) if el.tag == q('p') and ptext(el).startswith('PHỤ LỤC A.')][0]
heads, caps = [], []
for k, el in enumerate(kids):
    if el.tag != q('p'):
        continue
    st = pstyle(el)
    if st in ('Heading1', 'Heading2', 'Heading3'):
        name = '_Toc32%04d' % len(heads)
        add_bm(el, name)
        heads.append(dict(level=int(st[-1]), text=ptext(el), name=name, appx=k >= iA))
    elif is_caption(el):
        m = CAPRE.match(ptext(el))
        name = '_LoF_%s_%s' % ('H' if m.group(1) == 'Hình' else 'B', m.group(2).replace('.', '_'))
        add_bm(el, name)
        caps.append(dict(kind=m.group(1), num=m.group(2), text=ptext(el), name=name, appx=k >= iA))

# kiem tra thu tu danh so bang/hinh trong tung chuong
seen = {}
for c in caps:
    ch, n = c['num'].split('.')
    key = (c['kind'], ch)
    exp = seen.get(key, 0) + 1
    assert int(n) == exp, ('danh so', c['kind'], c['num'], 'mong doi', exp)
    seen[key] = exp
LOG.append(('so bang/hinh', {k: v for k, v in seen.items()}))


def r_(parent, text=None, child=None, instr=None, rstyle=None):
    r = etree.SubElement(parent, q('r'))
    rp = etree.SubElement(r, q('rPr'))
    if rstyle:
        rs = etree.SubElement(rp, q('rStyle'))
        rs.set(q('val'), rstyle)
    etree.SubElement(rp, q('noProof'))
    if text is not None:
        t = etree.SubElement(r, q('t'))
        t.text = text
        t.set(XML_SPACE, 'preserve')
    if child is not None:
        r.append(child)
    if instr is not None:
        it = etree.SubElement(r, q('instrText'))
        it.text = instr
        it.set(XML_SPACE, 'preserve')
    return r


def fc(kind):
    e = etree.Element(q('fldChar'))
    e.set(q('fldCharType'), kind)
    return e


def toc_para(style, ind=None):
    p = etree.Element(q('p'))
    ppr = etree.SubElement(p, q('pPr'))
    st = etree.SubElement(ppr, q('pStyle'))
    st.set(q('val'), style)
    tabs = etree.SubElement(ppr, q('tabs'))
    tb = etree.SubElement(tabs, q('tab'))
    tb.set(q('val'), 'right')
    tb.set(q('leader'), 'dot')
    tb.set(q('pos'), '9062')
    if ind:
        e = etree.SubElement(ppr, q('ind'))
        e.set(q('left'), ind[0])
        e.set(q('hanging'), ind[1])
    rpr = etree.SubElement(ppr, q('rPr'))
    etree.SubElement(rpr, q('noProof'))
    return p


def entry_body(p, text, name, page, static):
    hl = etree.SubElement(p, q('hyperlink'))
    hl.set(q('anchor'), name)
    hl.set(q('history'), '1')
    r_(hl, text=text)
    r_(hl, child=etree.Element(q('tab')))
    if static:
        r_(hl, text=page)
    else:
        r_(hl, child=fc('begin'))
        r_(hl, instr=' PAGEREF %s \\h ' % name)
        r_(hl, child=fc('separate'))
        r_(hl, text=page)
        r_(hl, child=fc('end'))


# muc luc: truong TOC gioi han bang bookmark _TocMain (phan chinh); phu luc la muc tinh (A1, B1...)
sc = sdt.find(q('sdtContent'))
for p in list(sc):
    sc.remove(p)
main_heads = [h for h in heads if not h['appx']]
appx_heads = [h for h in heads if h['appx']]
first = True
for h in main_heads:
    p = toc_para('TOC%d' % h['level'])
    if first:
        r_(p, child=fc('begin'))
        r_(p, instr=' TOC \\o "1-3" \\h \\z \\b _TocMain ')
        r_(p, child=fc('separate'))
        first = False
    entry_body(p, h['text'], h['name'], str(PAGES.get(h['name'], '')), False)
    sc.append(p)
pend = etree.SubElement(sc, q('p'))
r_(pend, child=fc('end'))
for h in appx_heads:
    p = toc_para('TOC%d' % h['level'])
    entry_body(p, h['text'], h['name'], str(PAGES.get(h['name'], '')), True)
    sc.append(p)
# pham vi _TocMain: tu dau than bai toi het TLTK
ref_last = [el for el in body if el.tag == q('p')]
first_p = [el for el in body if el.tag == q('p') and pstyle(el) == 'Heading1'][0]
last_ref = None
for el in body:
    if el.tag == q('p') and ptext(el).startswith('Wirth, R.'):
        last_ref = el
bs = etree.Element(q('bookmarkStart'))
bs.set(q('id'), '19999')
bs.set(q('name'), '_TocMain')
be = etree.Element(q('bookmarkEnd'))
be.set(q('id'), '19999')
ppr = first_p.find(q('pPr'))
ppr.addnext(bs)
last_ref.append(be)

# danh sach hinh / bang: truong TOC that cua Word dua tren kieu doan cua chu thich
STY = {'Hình': 'ChuThichHinh', 'Bảng': 'ChuThichBang'}
sx = etree.fromstring(files['word/styles.xml'])
for sid in STY.values():
    if not any(x.get(q('styleId')) == sid for x in sx.findall(q('style'))):
        stl = etree.SubElement(sx, q('style'))
        stl.set(q('type'), 'paragraph'); stl.set(q('customStyle'), '1'); stl.set(q('styleId'), sid)
        for tag, val in (('name', sid), ('basedOn', 'Normal'), ('qFormat', None)):
            e = etree.SubElement(stl, q(tag))
            if val: e.set(q('val'), val)
files['word/styles.xml'] = etree.tostring(sx, xml_declaration=True, encoding='UTF-8', standalone=True)
for p in body.findall(q('p')):
    if is_caption(p):
        kind = CAPRE.match(ptext(p)).group(1)
        ppr = p.find(q('pPr'))
        if ppr is None:
            ppr = etree.Element(q('pPr')); p.insert(0, ppr)
        for e in ppr.findall(q('pStyle')):
            ppr.remove(e)
        e = etree.Element(q('pStyle')); e.set(q('val'), STY[kind]); ppr_insert(ppr, e)
for kind, slot in lof_slots.items():
    entries = []
    main = [c for c in caps if c['kind'] == kind and not c['appx']]
    appx = [c for c in caps if c['kind'] == kind and c['appx']]
    for k, c in enumerate(main):
        p = toc_para('TOC1', ind=('1100', '1100'))
        if k == 0:
            r_(p, child=fc('begin'))
            r_(p, instr=' TOC \\h \\z \\t "%s,1" \\b _TocMain ' % STY[kind])
            r_(p, child=fc('separate'))
        entry_body(p, c['text'], c['name'], str(PAGES.get(c['name'], '')), False)
        entries.append(p)
    pend = etree.Element(q('p'))
    r_(pend, child=fc('end'))
    entries.append(pend)
    for c in appx:   # phu luc: so trang dang A1, B1 (truong TOC khong hien duoc dang nay)
        p = toc_para('TOC1', ind=('1100', '1100'))
        entry_body(p, c['text'], c['name'], str(PAGES.get(c['name'], '')), True)
        entries.append(p)
    for e in entries:
        slot.addprevious(e)
    body.remove(slot)

# ============================================================ 6. CHAN TRANG PHU LUC, CAP NHAT TRUONG
foot1 = files['word/footer1.xml'].decode('utf-8')
rels = etree.fromstring(files['word/_rels/document.xml.rels'])
ct = etree.fromstring(files['[Content_Types].xml'])
CTNS = 'http://schemas.openxmlformats.org/package/2006/content-types'
for k, letter in enumerate('ABC'):
    n = 'footer%d.xml' % (k + 2)
    marker = '<w:r><w:rPr><w:color w:val="737373"/><w:sz w:val="22"/><w:szCs w:val="22"/></w:rPr><w:fldChar w:fldCharType="begin"/></w:r>'
    assert foot1.count(marker) == 1
    lead = ('<w:r><w:rPr><w:color w:val="737373"/><w:sz w:val="22"/><w:szCs w:val="22"/></w:rPr><w:t>%s</w:t></w:r>'
            % letter)
    files['word/' + n] = foot1.replace(marker, lead + marker).encode('utf-8')
    rel = etree.SubElement(rels, '{http://schemas.openxmlformats.org/package/2006/relationships}Relationship')
    rel.set('Id', FOOT[letter])
    rel.set('Type', 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/footer')
    rel.set('Target', n)
    ov = etree.SubElement(ct, '{%s}Override' % CTNS)
    ov.set('PartName', '/word/' + n)
    ov.set('ContentType', 'application/vnd.openxmlformats-officedocument.wordprocessingml.footer+xml')
files['word/_rels/document.xml.rels'] = etree.tostring(rels, xml_declaration=True, encoding='UTF-8', standalone=True)
files['[Content_Types].xml'] = etree.tostring(ct, xml_declaration=True, encoding='UTF-8', standalone=True)

st = etree.fromstring(files['word/settings.xml'])
if st.find(q('updateFields')) is None:
    uf = etree.Element(q('updateFields'))
    uf.set(q('val'), 'true')
    later = [c for c in st if c.tag in (q('hdrShapeDefaults'), q('footnotePr'), q('endnotePr'), q('compat'),
                                         q('docVars'), q('rsids'))]
    later[0].addprevious(uf)
files['word/settings.xml'] = etree.tostring(st, xml_declaration=True, encoding='UTF-8', standalone=True)

# lastRenderedPageBreak cu khong con dung
for e in list(root.iter(q('lastRenderedPageBreak'))):
    e.getparent().remove(e)

files['word/document.xml'] = etree.tostring(root, xml_declaration=True, encoding='UTF-8', standalone=True)
order = zin.namelist() + [n for n in files if n not in zin.namelist()]
with zipfile.ZipFile(DST, 'w', zipfile.ZIP_DEFLATED) as z:
    for n in order:
        z.writestr(n, files[n])
json.dump(dict(heads=heads, caps=caps), open(DST + '.targets.json', 'w'), ensure_ascii=False, indent=0)
with open(DST + '.log.txt', 'w') as f:
    for l in LOG:
        f.write(repr(l) + '\n')
print('tieu de:', len(heads), '| chu thich:', len(caps), '| thao tac:', len(LOG))
