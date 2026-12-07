# -*- coding: utf-8 -*-
"""Ban 3.3: phan dau va lý lịch theo Bieu mau 4, 5 (Do an tot nghiep), doi "luan van" -> "do an".
python v33.py <v3.2.docx> <out.docx> [pages.json]"""
import copy, json, re, sys, zipfile
from lxml import etree
sys.path.insert(0, '/home/user/ISE_Thesis_LuanVan/src/v32')
from dx import q, ptext, pstyle, replace, chars, ppr_insert, set_ppr_flag, XML_SPACE, R

SRC, DST = sys.argv[1], sys.argv[2]
PAGES = json.load(open(sys.argv[3])) if len(sys.argv) > 3 else {}
zin = zipfile.ZipFile(SRC)
files = {n: zin.read(n) for n in zin.namelist()}
root = etree.fromstring(files['word/document.xml'])
body = root.find(q('body'))
E = list(body)
assert len(E) == 750 and ptext(E[15]) == 'LỜI CAM ĐOAN' and ptext(E[37]) == 'MỤC LỤC', len(E)
TITLE = ptext(E[6])
assert TITLE.startswith('ỨNG DỤNG KHAI PHÁ DỮ LIỆU')
LOGO = E[3]
assert LOGO.find('.//' + q('drawing')) is not None

# ------------------------------------------------------------------ tien ich dung doan
BLACK = '000000'


def rpr(sz=26, b=False, i=False, color=BLACK, hl=None):
    rp = etree.Element(q('rPr'))
    if b:
        etree.SubElement(rp, q('b')); etree.SubElement(rp, q('bCs'))
    if i:
        etree.SubElement(rp, q('i')); etree.SubElement(rp, q('iCs'))
    if color:
        c = etree.SubElement(rp, q('color')); c.set(q('val'), color)
    for t in ('sz', 'szCs'):
        e = etree.SubElement(rp, q(t)); e.set(q('val'), str(sz))
    if hl:
        e = etree.SubElement(rp, q('highlight')); e.set(q('val'), hl)
    return rp


def P(runs=(), jc=None, before=0, after=0, line=None, ind_left=None, hanging=None, tabs=(), keep=False, sz=26):
    """runs: list of (text, dict) ; text '\t' = tab."""
    p = etree.Element(q('p'))
    ppr = etree.SubElement(p, q('pPr'))
    if keep:
        etree.SubElement(ppr, q('keepNext'))
    if tabs:
        tb = etree.SubElement(ppr, q('tabs'))
        for val, pos, leader in tabs:
            t = etree.SubElement(tb, q('tab')); t.set(q('val'), val); t.set(q('pos'), str(pos))
            if leader:
                t.set(q('leader'), leader)
    sp = etree.SubElement(ppr, q('spacing')); sp.set(q('before'), str(before)); sp.set(q('after'), str(after))
    if line:
        sp.set(q('line'), str(line)); sp.set(q('lineRule'), 'auto')
    if ind_left is not None:
        ind = etree.SubElement(ppr, q('ind')); ind.set(q('left'), str(ind_left))
        if hanging:
            ind.set(q('hanging'), str(hanging))
    if jc:
        j = etree.SubElement(ppr, q('jc')); j.set(q('val'), jc)
    prp = etree.SubElement(ppr, q('rPr'))
    for t in ('sz', 'szCs'):
        e = etree.SubElement(prp, q(t)); e.set(q('val'), str(sz))
    for text, f in runs:
        f = dict(f); f.setdefault('sz', sz)
        for k, tok in enumerate(text.split('\t')):
            if k:
                r = etree.SubElement(p, q('r')); r.append(rpr(**f)); etree.SubElement(r, q('tab'))
            if tok:
                r = etree.SubElement(p, q('r')); r.append(rpr(**f))
                t = etree.SubElement(r, q('t')); t.text = tok; t.set(XML_SPACE, 'preserve')
    return p


def blank(n=1, sz=26):
    return [P(sz=sz) for _ in range(n)]


def page_break():
    p = etree.Element(q('p'))
    r = etree.SubElement(p, q('r'))
    b = etree.SubElement(r, q('br')); b.set(q('type'), 'page')
    return p


def table2(left, right, widths=(3700, 5372)):
    """Bang 2 cot khong vien; left/right: list of paragraphs."""
    tb = etree.Element(q('tbl'))
    tp = etree.SubElement(tb, q('tblPr'))
    w = etree.SubElement(tp, q('tblW')); w.set(q('w'), str(sum(widths))); w.set(q('type'), 'dxa')
    bd = etree.SubElement(tp, q('tblBorders'))
    for s in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
        e = etree.SubElement(bd, q(s)); e.set(q('val'), 'nil')
    ti = etree.SubElement(tp, q('tblInd')); ti.set(q('w'), '-431'); ti.set(q('type'), 'dxa')
    bd = tp.find(q('tblBorders')); tp.remove(bd); tp.append(bd)
    lay = etree.SubElement(tp, q('tblLayout')); lay.set(q('type'), 'fixed')
    gr = etree.SubElement(tb, q('tblGrid'))
    for x in widths:
        g = etree.SubElement(gr, q('gridCol')); g.set(q('w'), str(x))
    tr = etree.SubElement(tb, q('tr'))
    for x, cell in zip(widths, (left, right)):
        tc = etree.SubElement(tr, q('tc'))
        tcp = etree.SubElement(tc, q('tcPr'))
        cw = etree.SubElement(tcp, q('tcW')); cw.set(q('w'), str(x)); cw.set(q('type'), 'dxa')
        for p in cell:
            tc.append(p)
    return tb


B, N, I_, HL = {'b': True}, {}, {'i': True}, {'hl': 'yellow'}
DOTS = '……………………………………'

# ------------------------------------------------------------------ 1. BIA (Bieu mau 4)
cover = [P([('ĐẠI HỌC QUỐC GIA THÀNH PHỐ HỒ CHÍ MINH', N)], jc='center', sz=24, before=240),
         P([('TRƯỜNG ĐẠI HỌC BÁCH KHOA', B)], jc='center', sz=26),
         P([('--------------------', N)], jc='center', sz=26, after=240)]
logo = copy.deepcopy(LOGO)
logo.find(q('pPr')).find(q('spacing')).set(q('after'), '240')
cover += [logo] + blank(2)
cover += [P([('CHU THÁI NGUYÊN', B)], jc='center', sz=32)] + blank(3)
cover += [P([(TITLE, B)], jc='center', sz=40, line=276, ind_left=0)] + blank(2)
TAB_COVER = [('left', 1418, None)]
cover += [P([('\tChuyên ngành: Kỹ thuật Công nghiệp', N)], sz=32, tabs=TAB_COVER),
          P([('\tMã ngành: 7520117', N)], sz=32, tabs=TAB_COVER)] + blank(3)
cover += [P([('ĐỒ ÁN TỐT NGHIỆP', B)], jc='center', sz=40)] + blank(5)
cover += [P([('Thành phố Hồ Chí Minh, tháng 12 năm 2026', N)], jc='center', sz=26)]

# ------------------------------------------------------------------ 2. TRANG 2
DOT_TAB = [('left', 709, None), ('right', 9026, 'dot')]
t2 = [page_break(),
      P([('CÔNG TRÌNH ĐƯỢC HOÀN THÀNH TẠI', B)], jc='center', sz=26, before=240, line=360),
      P([('TRƯỜNG ĐẠI HỌC BÁCH KHOA – ĐHQG-HCM', B)], jc='center', sz=26, line=360)] + blank(2)


def signline(label, value=''):
    return [P([('\t' + label + ' ', N), (value, B), ('\t', N)], sz=26, line=360, tabs=DOT_TAB),
            P([('(Ghi rõ họ, tên, học hàm, học vị và chữ ký)', I_)], jc='center', sz=24, line=360)] + blank(2)


t2 += signline('Cán bộ hướng dẫn khoa học:', 'TS. Nguyễn Vạng Phúc Nguyên')
t2 += signline('Cán bộ chấm nhận xét 1:')
t2 += signline('Cán bộ chấm nhận xét 2:')
t2 += [P([('Đồ án tốt nghiệp được bảo vệ tại Trường Đại học Bách Khoa – ĐHQG-HCM ngày … tháng … năm … .', N)],
         sz=26, line=360, jc='both'), P(sz=26),
       P([('Thành phần Hội đồng đánh giá Đồ án tốt nghiệp gồm:', N)], sz=26, line=360),
       P([('(Ghi rõ họ, tên, học hàm, học vị của Hội đồng chấm bảo vệ Đồ án tốt nghiệp)', I_)], sz=24, line=360)]
t2 += [P([('%d. ' % k, N), ('\t', N)], sz=26, line=360, ind_left=709, tabs=[('right', 7938, 'dot')])
       for k in range(1, 6)]
t2 += [P(sz=26),
       P([('Xác nhận của Chủ tịch Hội đồng đánh giá Đồ án tốt nghiệp và Trưởng khoa quản lý ngành sau khi đồ án đã '
           'được sửa chữa (nếu có).', N)], sz=26, line=360, jc='both'), P(sz=26),
       P([('\tCHỦ TỊCH HỘI ĐỒNG\tTRƯỞNG KHOA', B)], sz=26, line=360,
         tabs=[('center', 2268, None), ('center', 6804, None)])]

# ------------------------------------------------------------------ 3. NHIEM VU (Bieu mau 5)
nv = [table2([P([('ĐẠI HỌC QUỐC GIA', N)], jc='center', sz=24, line=276),
              P([('THÀNH PHỐ HỒ CHÍ MINH', N)], jc='center', sz=24, line=276),
              P([('TRƯỜNG ĐẠI HỌC BÁCH KHOA', B)], jc='center', sz=24, line=276)],
             [P([('CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM', B)], jc='center', sz=24, line=276),
              P([('Độc lập - Tự do - Hạnh phúc', B)], jc='center', sz=26, line=276)], widths=(4500, 5600))]
nv += blank(1) + [P([('NHIỆM VỤ ĐỒ ÁN TỐT NGHIỆP', B)], jc='center', sz=28, line=360)] + blank(1)
TT = [('left', 5670, 'dot'), ('right', 9026, 'dot')]
nv += [P([('Họ và tên học viên: ', N), ('Chu Thái Nguyên', B), ('\tMã số học viên: ', N), ('2470590', B), ('\t', N)],
         sz=26, line=360, tabs=TT),
       P([('Ngày, tháng, năm sinh: ', N), ('29/06/2001', N), ('\tNơi sinh: ', N), ('Đồng Nai', N), ('\t', N)],
         sz=26, line=360, tabs=TT),
       P([('Ngành: ', N), ('Kỹ thuật Công nghiệp', N), ('\tMã ngành: ', N), ('7520117', N), ('\t', N)],
         sz=26, line=360, tabs=TT)]
HD = dict(sz=26, line=360, ind_left=426, hanging=426, jc='both')
nv += [P([('I.\t', B), ('TÊN ĐỀ TÀI: ', B), (TITLE, N)], tabs=[('left', 426, None)], **HD),
       P([('II.\t', B), ('NHIỆM VỤ VÀ NỘI DUNG:', B)], tabs=[('left', 426, None)], **HD)]
TASKS = ['Phân tích quy trình báo giá và dữ liệu vận hành của doanh nghiệp; xác định vấn đề về thời gian xử lý hồ sơ '
         'và giá chào.',
         'Xây dựng mô hình dự báo thời gian xử lý hồ sơ theo từng khâu và phân rã nguồn gốc biến động.',
         'Xây dựng mô hình dự báo xác suất thắng thầu có hiệu chuẩn xác suất.',
         'Xây dựng mô hình tối ưu giá báo thầu theo xác suất thắng; kiểm định giả thuyết giá cân bằng và giá bóng năng '
         'lực xử lý; đánh giá cơ chế điều phối hàng đợi bằng mô phỏng.',
         'Thiết kế thực nghiệm kiểm chứng; đề xuất kiến nghị và kế hoạch triển khai cho doanh nghiệp.']
nv += [P([('%d.\t' % k, N), (t, N)], sz=26, line=360, ind_left=851, hanging=425, jc='both',
         tabs=[('left', 851, None)]) for k, t in enumerate(TASKS, 1)]
nv += [P([('III.\t', B), ('NGÀY GIAO NHIỆM VỤ: ', B), ('24/08/2026', N)], tabs=[('left', 426, None)], **HD),
       P([('IV.\t', B), ('NGÀY HOÀN THÀNH NHIỆM VỤ: ', B), ('05/2027', N)], tabs=[('left', 426, None)], **HD),
       P([('V.\t', B), ('CÁN BỘ HƯỚNG DẪN: ', B), ('TS. Nguyễn Vạng Phúc Nguyên', N)], tabs=[('left', 426, None)], **HD)]
nv += blank(1)
nv += [table2([P(sz=26, line=360), P([('CÁN BỘ HƯỚNG DẪN', B)], jc='center', sz=26),
               P([('(Ký và ghi rõ họ tên)', I_)], jc='center', sz=24)] + blank(4) +
              [P([('TS. Nguyễn Vạng Phúc Nguyên', B)], jc='center', sz=26)],
              [P([('Tp. Hồ Chí Minh, ngày … tháng … năm 20…', I_)], jc='center', sz=24, line=360),
               P([('TRƯỞNG KHOA', B)], jc='center', sz=26),
               P([('(Ký và ghi rõ họ tên)', I_)], jc='center', sz=24)], widths=(4500, 5600))]

# ------------------------------------------------------------------ 4. LOI CAM ON
H1 = copy.deepcopy(E[22])          # Heading1 "TÓM TẮT"
for c in list(H1):
    if c.tag != q('pPr'):
        H1.remove(c)
r = etree.SubElement(H1, q('r')); t = etree.SubElement(r, q('t')); t.text = 'LỜI CÁM ƠN'
BODY_TPL = E[23]
body_ppr = BODY_TPL.find(q('pPr'))


def BP(text, jc='both', italic=False):
    p = etree.Element(q('p'))
    p.append(copy.deepcopy(body_ppr))
    j = p.find(q('pPr')).find(q('jc'))
    if j is not None:
        j.set(q('val'), jc)
    rr = etree.SubElement(p, q('r'))
    if italic:
        rp = etree.SubElement(rr, q('rPr')); etree.SubElement(rp, q('i'))
    tt = etree.SubElement(rr, q('t')); tt.text = text; tt.set(XML_SPACE, 'preserve')
    return p


lco = [H1,
       BP('Lời đầu tiên, tôi xin gửi lời cảm ơn chân thành đến TS. Nguyễn Vạng Phúc Nguyên, người đã tận tình hướng '
          'dẫn, góp ý và định hướng cho tôi trong suốt quá trình thực hiện đồ án này.'),
       BP('Tôi xin cảm ơn quý Thầy, Cô Khoa Quản lý Công nghiệp, Trường Đại học Bách Khoa – ĐHQG-HCM đã truyền đạt '
          'kiến thức và tạo điều kiện thuận lợi cho tôi trong thời gian học tập tại trường.'),
       BP('Tôi cũng xin cảm ơn Ban lãnh đạo và các anh chị đồng nghiệp tại doanh nghiệp nghiên cứu đã hỗ trợ dữ liệu và '
          'chia sẻ kinh nghiệm thực tế về quy trình báo giá, giúp đồ án gắn với bài toán vận hành thực.'),
       BP('Cuối cùng, tôi xin cảm ơn gia đình và bạn bè đã luôn động viên, ủng hộ tôi trong suốt quá trình học tập và '
          'thực hiện đồ án.'),
       BP('Dù đã nhiều cố gắng, đồ án khó tránh khỏi thiếu sót. Tôi rất mong nhận được ý kiến đóng góp của quý Thầy, '
          'Cô.'),
       BP('Tp. Hồ Chí Minh, tháng 12 năm 2026', jc='right', italic=True),
       BP('Chu Thái Nguyên', jc='right'),
       page_break()]

# ------------------------------------------------------------------ 5. SAP XEP LAI PHAN DAU
replace(E[19], 'tháng 11 năm 2026', 'tháng 12 năm 2026')
sect_template = copy.deepcopy(E[-1])


def sect_para(footer_rid, borders=False):
    sp = copy.deepcopy(sect_template)
    sp.find(q('footerReference')).set(q('id', R), footer_rid)
    for e in sp.findall(q('pgNumType')):
        sp.remove(e)
    if borders:
        pb = etree.Element(q('pgBorders')); pb.set(q('offsetFrom'), 'page')
        for s in ('top', 'left', 'bottom', 'right'):
            e = etree.SubElement(pb, q(s)); e.set(q('val'), 'double'); e.set(q('sz'), '6')
            e.set(q('space'), '24'); e.set(q('color'), 'auto')
        sp.find(q('pgMar')).addnext(pb)
    p = etree.Element(q('p')); ppr = etree.SubElement(p, q('pPr')); ppr.append(sp)
    return p


EMPTY_FOOT = 'rId950'
new_front = cover + t2 + [sect_para(EMPTY_FOOT, borders=True)] + nv + [sect_para(EMPTY_FOOT)] + lco
new_front += [E[i] for i in range(22, 37)] + [E[i] for i in range(15, 22)]
for i in range(0, 37):
    body.remove(E[i])
anchor = E[37]
for el in new_front:
    anchor.addprevious(el)

# bookmark _TocMain + _Toc cho LOI CAM ON
for bs in list(E[15].iter(q('bookmarkStart'))):
    if bs.get(q('name')) == '_TocMain':
        E[15].remove(bs)
        H1.insert(1, bs)
bs = etree.Element(q('bookmarkStart')); bs.set(q('id'), '29990'); bs.set(q('name'), '_Toc33LCO')
be = etree.Element(q('bookmarkEnd')); be.set(q('id'), '29990')
H1.insert(1, bs); H1.append(be)

# muc luc: them dong LOI CAM ON, dua dong LOI CAM DOAN xuong sau ABSTRACT
sc = E[38].find(q('sdtContent'))
ent = sc.findall(q('p'))
e_lcd, e_tt, e_ab = ent[0], ent[1], ent[2]
assert 'LỜI CAM ĐOAN' in ptext(e_lcd) and 'ABSTRACT' in ptext(e_ab)
e_lco = copy.deepcopy(e_tt)
for hl in e_lco.iter(q('hyperlink')):
    hl.set(q('anchor'), '_Toc33LCO')
for it in e_lco.iter(q('instrText')):
    it.text = ' PAGEREF _Toc33LCO \\h '
e_lco.find('.//' + q('hyperlink')).find(q('r')).find(q('t')).text = 'LỜI CÁM ƠN'
# chuyen 3 run mo truong TOC tu dong LCD sang dong LCO
lead = [rr for rr in e_lcd.findall(q('r'))]
assert len(lead) == 3 and lead[1].find(q('instrText')).text.strip().startswith('TOC')
pos = list(e_lco).index(e_lco.find(q('hyperlink')))
for k, rr in enumerate(lead):
    e_lco.insert(pos + k, rr)
e_lcd.getparent().remove(e_lcd)
e_tt.addprevious(e_lco)
e_ab.addnext(e_lcd)

# ------------------------------------------------------------------ 6. LY LICH TRICH NGANG (cuoi quyen)
final_sect = body.find(q('sectPr'))
end_c = copy.deepcopy(final_sect)          # ket thuc phu luc C (footer C, danh so lai)
pend = etree.Element(q('p')); ppr = etree.SubElement(pend, q('pPr')); ppr.append(end_c)
H1L = copy.deepcopy(H1)
for c in list(H1L):
    if c.tag != q('pPr'):
        H1L.remove(c)
r = etree.SubElement(H1L, q('r')); t = etree.SubElement(r, q('t')); t.text = 'LÝ LỊCH TRÍCH NGANG'
LT = [('left', 5103, None)]
ll = [H1L,
      P([('Họ và tên: ', N), ('Chu Thái Nguyên', B)], sz=26, line=360, ind_left=567),
      P([('Ngày, tháng, năm sinh: 29/06/2001\tNơi sinh: Đồng Nai', N)], sz=26, line=360, ind_left=567, tabs=LT),
      P([('Địa chỉ liên lạc: ', N), (DOTS, HL)], sz=26, line=360, ind_left=567),
      P(sz=26),
      P([('QUÁ TRÌNH ĐÀO TẠO', B)], sz=26, line=360),
      P([('(Bắt đầu từ Đại học đến nay)', I_)], sz=24, line=360),
      P([('…… – ……: ', HL), ('Sinh viên đại học ngành ', N), ('……', HL), (', Trường ', N), ('……', HL)],
        sz=26, line=360, ind_left=567),
      P([('2024 – nay: Học viên cao học ngành Kỹ thuật Công nghiệp, Trường Đại học Bách Khoa – ĐHQG-HCM', N)],
        sz=26, line=360, ind_left=567),
      P(sz=26),
      P([('QUÁ TRÌNH CÔNG TÁC', B)], sz=26, line=360),
      P([('(Bắt đầu từ khi đi làm đến nay)', I_)], sz=24, line=360),
      P([('…… – nay: ', HL), (DOTS, HL)], sz=26, line=360, ind_left=567)]
final_sect.addprevious(pend)
for el in ll:
    final_sect.addprevious(el)
final_sect.find(q('footerReference')).set(q('id', R), EMPTY_FOOT)
for e in final_sect.findall(q('pgNumType')):
    final_sect.remove(e)

# ------------------------------------------------------------------ 7. "luan van" -> "do an"
TERMS = [('luận văn thạc sĩ', 'đồ án tốt nghiệp'), ('Luận văn thạc sĩ', 'Đồ án tốt nghiệp'),
         ('LUẬN VĂN THẠC SĨ', 'ĐỒ ÁN TỐT NGHIỆP'),
         ('luận văn', 'đồ án'), ('Luận văn', 'Đồ án'), ('LUẬN VĂN', 'ĐỒ ÁN')]


def swap_terms(rootel):
    n = 0
    for t in rootel.iter(q('t')):
        s = t.text or ''
        for a, b in TERMS:
            if a in s:
                n += s.count(a); s = s.replace(a, b)
        t.text = s
    left = 0
    for p in rootel.iter(q('p')):
        s = ptext(p)
        for a, b in TERMS:
            while a in ptext(p):
                try:
                    replace(p, a, b); n += 1
                except AssertionError:
                    left += 1
                    break
    return n, left


n_doc = swap_terms(root)
fn = etree.fromstring(files['word/footnotes.xml'])
n_fn = swap_terms(fn)
files['word/footnotes.xml'] = etree.tostring(fn, xml_declaration=True, encoding='UTF-8', standalone=True)
print('doi thuat ngu: than bai', n_doc, '| chu thich cuoi trang', n_fn)

# ------------------------------------------------------------------ 8. SO TRANG CACHE
for it in root.iter(q('instrText')):
    m = re.match(r'\s*PAGEREF (\S+)', it.text or '')
    if not m or m.group(1) not in PAGES:
        continue
    r0 = it.getparent()
    nxt = r0.getnext()
    while nxt is not None and not any(f.get(q('fldCharType')) == 'separate' for f in nxt.iter(q('fldChar'))):
        nxt = nxt.getnext()
    tr = nxt.getnext()
    tt = tr.find(q('t')) if tr is not None else None
    if tt is not None:
        tt.text = PAGES[m.group(1)]

# ------------------------------------------------------------------ 9. FOOTER RONG, CAP NHAT TRUONG
files['word/footer9.xml'] = (b'<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                             b'<w:ftr xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
                             b'<w:p/></w:ftr>')
rels = etree.fromstring(files['word/_rels/document.xml.rels'])
rel = etree.SubElement(rels, '{http://schemas.openxmlformats.org/package/2006/relationships}Relationship')
rel.set('Id', EMPTY_FOOT); rel.set('Target', 'footer9.xml')
rel.set('Type', 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/footer')
files['word/_rels/document.xml.rels'] = etree.tostring(rels, xml_declaration=True, encoding='UTF-8', standalone=True)
ct = etree.fromstring(files['[Content_Types].xml'])
ov = etree.SubElement(ct, '{http://schemas.openxmlformats.org/package/2006/content-types}Override')
ov.set('PartName', '/word/footer9.xml')
ov.set('ContentType', 'application/vnd.openxmlformats-officedocument.wordprocessingml.footer+xml')
files['[Content_Types].xml'] = etree.tostring(ct, xml_declaration=True, encoding='UTF-8', standalone=True)
st = etree.fromstring(files['word/settings.xml'])
if st.find(q('updateFields')) is None:
    uf = etree.Element(q('updateFields')); uf.set(q('val'), 'true')
    later = [c for c in st if c.tag in (q('hdrShapeDefaults'), q('footnotePr'), q('endnotePr'), q('compat'),
                                         q('docVars'), q('rsids'))]
    later[0].addprevious(uf)
files['word/settings.xml'] = etree.tostring(st, xml_declaration=True, encoding='UTF-8', standalone=True)

files['word/document.xml'] = etree.tostring(root, xml_declaration=True, encoding='UTF-8', standalone=True)
names = zin.namelist() + [n for n in files if n not in zin.namelist()]
with zipfile.ZipFile(DST, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:
    for n in names:
        z.writestr(n, files[n])

# danh sach muc tieu tinh trang
tg = {'heads': [], 'caps': []}
CAPRE = re.compile(r'^(Hình|Bảng) ([0-9A-C]+\.[0-9]+):')
appx = False
for el in body:
    if el.tag != q('p'):
        continue
    names_ = [b.get(q('name')) for b in el.iter(q('bookmarkStart'))]
    st_ = pstyle(el)
    if ptext(el).startswith('PHỤ LỤC A.'):
        appx = True
    if st_ in ('Heading1', 'Heading2', 'Heading3'):
        nm = [x for x in names_ if x and x.startswith('_Toc')]
        if nm:
            tg['heads'].append(dict(level=int(st_[-1]), text=ptext(el), name=nm[0], appx=appx))
    elif st_ in ('ChuThichHinh', 'ChuThichBang'):
        m = CAPRE.match(ptext(el))
        nm = [x for x in names_ if x and x.startswith('_LoF')]
        tg['caps'].append(dict(kind=m.group(1), num=m.group(2), text=ptext(el), name=nm[0], appx=appx))
json.dump(tg, open(DST + '.targets.json', 'w'), ensure_ascii=False)
print('tieu de', len(tg['heads']), 'chu thich', len(tg['caps']))
