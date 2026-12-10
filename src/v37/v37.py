# -*- coding: utf-8 -*-
"""Ban 3.7 (ban nop) - dung tu tep v3.6 thay da sua tren Drive.
1. Bo toan bo nhan xet cua thay (moc trong van ban, comments*.xml, people.xml) sau khi da xu ly tung y.
2. 27 khung cong thuc -> phuong trinh Word (OMML, co phan so), giu nen xanh nhat cua khung (eqbox.py).
3. So tien USD viet kieu My (22.40 USD); so khac giu kieu Viet. Bang 5.13: bo dau cham hang nghin (2476).
4. Chem thuat ngu tieng Anh trong ngoac o lan xuat hien dau trong than bai; them "Capacity shadow price" vao danh muc.
5. Thay 12 hinh bang ban den trang, chu dung co in (MaNguon_Python); Hinh 5.5 giu thang mau ban do nhiet.
python v37.py <advisor_v36.docx> <out.docx> <thu_muc_hinh> [pages.json]"""
import json, os, re, sys, zipfile
from lxml import etree
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'v32')); sys.path.insert(0, HERE)
from dx import q, ptext, pstyle, replace
import eqbox

SRC, DST, FIGDIR = sys.argv[1], sys.argv[2], sys.argv[3]
PAGES = json.load(open(sys.argv[4])) if len(sys.argv) > 4 else {}
zin = zipfile.ZipFile(SRC)
files = {n: zin.read(n) for n in zin.namelist()}
root = etree.fromstring(files['word/document.xml'])
body = root.find(q('body'))
PS = list(root.iter(q('p')))
assert len(PS) == 2646, len(PS)
LOG = []


def expect(g, start):
    assert ptext(PS[g]).startswith(start), (g, start, ptext(PS[g])[:80])


def rep(g, old, new, why):
    before = ptext(PS[g])
    assert before.count(old) == 1, (g, old, before[:120])
    replace(PS[g], old, new)
    assert ptext(PS[g]) == before.replace(old, new)
    LOG.append((why, g, old, new))


# moc kiem tra chi so doan
expect(734, 'Hình 2.1:'); expect(1456, 'c (USD)'); expect(2004, 'Áp dụng thiết kế ở Mục 5.5.1')
expect(2022, '2.476'); expect(2622, 'Hình 3.1, 3.2 (Hình 2.1')

# ---------------------------------------------------------------------------
# 1. Nhan xet: bo moc va tham chieu trong van ban, roi bo cac phan comments
# ---------------------------------------------------------------------------
n_anchor = 0
for el in list(root.iter(q('commentRangeStart'), q('commentRangeEnd'))):
    el.getparent().remove(el); n_anchor += 1
n_ref = 0
for r in list(root.iter(q('r'))):
    if r.find(q('commentReference')) is not None:
        assert all(c.tag in (q('rPr'), q('commentReference')) for c in r), etree.tostring(r)[:200]
        r.getparent().remove(r); n_ref += 1
assert n_anchor == 16 and n_ref == 8, (n_anchor, n_ref)
CPARTS = ['word/comments.xml', 'word/commentsExtended.xml', 'word/commentsIds.xml', 'word/commentsExtensible.xml',
          'word/people.xml']
for nm in CPARTS:
    del files[nm]
rels = etree.fromstring(files['word/_rels/document.xml.rels'])
for rl in list(rels):
    if 'word/' + rl.get('Target') in CPARTS:
        rels.remove(rl)
files['word/_rels/document.xml.rels'] = etree.tostring(rels, xml_declaration=True, encoding='UTF-8', standalone=True)
ct = etree.fromstring(files['[Content_Types].xml'])
for ov in list(ct):
    if (ov.get('PartName') or '').lstrip('/') in CPARTS:
        ct.remove(ov)
files['[Content_Types].xml'] = etree.tostring(ct, xml_declaration=True, encoding='UTF-8', standalone=True)

# ---------------------------------------------------------------------------
# 2. So tien USD kieu My
# ---------------------------------------------------------------------------
U = 'USD kiểu Mỹ'
rep(855, '34,92 USD', '34.92 USD', U)                                  # Bang 3.2
for g in (1464, 1472, 1480, 1488, 1496, 1504):                         # Bang 5.1: c, T, p* (2 cot), Lech
    for k in range(5):
        t = ptext(PS[g + k])
        assert re.fullmatch(r'\d{1,3},\d+', t), (g + k, t)
        rep(g + k, t, t.replace(',', '.'), U + ' (Bảng 5.1)')
rep(1511, '0,0022 USD', '0.0022 USD', U)
for g in list(range(1558, 1563)) + list(range(1564, 1569)):            # Bang 5.3: lambda(Q), lambda_U(Q)
    t = ptext(PS[g])
    assert re.fullmatch(r'\d,\d\d', t), (g, t)
    rep(g, t, t.replace(',', '.'), U + ' (Bảng 5.3)')
rep(1569, '0,73 USD', '0.73 USD', U); rep(1569, '4,23 USD', '4.23 USD', U)
rep(1569, '2,05 USD', '2.05 USD', U); rep(1569, '2,40 USD', '2.40 USD', U)
for g in range(1578, 1644, 5):                                          # Bang 5.4: loi nhuan ky vong
    t = ptext(PS[g])
    m = re.fullmatch(r'(\d\d)\.(\d{3}),(\d)', t)
    assert m, (g, t)
    rep(g, t, '%s,%s.%s' % m.groups(), U + ' (Bảng 5.4)')
rep(1647, '30.283,5 USD', '30,283.5 USD', U); rep(1647, '29.706,9 USD', '29,706.9 USD', U)
rep(1708, '2,05 USD', '2.05 USD', U)
for g in range(1800, 1837, 6):                                          # Bang 5.8: chi phi SLA (so nguyen)
    t = ptext(PS[g])
    assert re.fullmatch(r'\d\d\.\d{3}', t), (g, t)
    rep(g, t, t.replace('.', ''), U + ' (Bảng 5.8, số nguyên không dấu phân cách)')
rep(2004, '23,57 USD', '23.57 USD', U); rep(2004, '22,40 USD', '22.40 USD', U)
rep(2097, '81,9 USD', '81.9 USD', U); rep(2100, '9,65 USD', '9.65 USD', U)
rep(2573, '33,31-1215,50 USD', '33.31-1,215.50 USD', U)
# Bang 5.13 (nhan xet "Format US"): so dem bo dau cham hang nghin, thong nhat voi 619, 1171 trong cung bang
for g, t in ((2022, '2.476'), (2024, '2.998'), (2032, '1.434'), (2034, '1.737')):
    rep(g, t, t.replace('.', ''), 'Bảng 5.13 bỏ dấu chấm hàng nghìn')

# ---------------------------------------------------------------------------
# 3. Thuat ngu tieng Anh trong ngoac (lan dau trong than bai)
# ---------------------------------------------------------------------------
E = 'thuật ngữ tiếng Anh'
TERMS = [
    (513, 'Bayesian Nash dạng đóng tạo ra', 'Bayesian Nash dạng đóng (closed-form) tạo ra'),
    (514, 'làm tiêu chí phân luồng tại pha', 'làm tiêu chí phân luồng (priority routing) tại pha'),
    (550, 'mô phỏng phản thực dựa trên', 'mô phỏng phản thực (counterfactual) dựa trên'),
    (563, 'giả định phương sai sai số không đổi.', 'giả định phương sai sai số không đổi (homoskedasticity).'),
    (563, 'biểu đồ phần dư theo', 'biểu đồ phần dư (residual) theo'),
    (579, 'Ước lượng sai số chuẩn vững dạng HC3', 'Ước lượng sai số chuẩn vững (robust standard error) dạng HC3'),
    (587, 'logarit tỷ số chênh như', 'logarit tỷ số chênh (log-odds) như'),
    (589, 'phải được hiệu chuẩn, nghĩa là', 'phải được hiệu chuẩn (calibration), nghĩa là'),
    (592, 'và kiểm chứng ngoài mẫu.', 'và kiểm chứng ngoài mẫu (out-of-sample).'),
    (594, 'kiểm chứng chéo (Stone, 1974)', 'kiểm chứng chéo (cross-validation; Stone, 1974)'),
    (594, 'gây rò rỉ dữ liệu và', 'gây rò rỉ dữ liệu (data leakage) và'),
    (596, 'kiểm định đồng nhất phương sai.', 'kiểm định đồng nhất phương sai (homogeneity of variance).'),
    (611, 'hai lần tổng các hiệp phương sai.', 'hai lần tổng các hiệp phương sai (covariance).'),
    (623, 'giá trị riêng tư độc lập.', 'giá trị riêng tư độc lập (independent private values).'),
    (623, 'bài toán đấu thầu ngược,', 'bài toán đấu thầu ngược (reverse auction),'),
    (644, 'Đấu giá chấm điểm (Che, 1993).', 'Đấu giá chấm điểm (scoring auction; Che, 1993).'),
    (716, 'năng lực phân biệt, đo bằng', 'năng lực phân biệt (discrimination), đo bằng'),
    (725, 'mặt phẳng chuyển pha (bản đồ phân vùng tham số)', 'mặt phẳng chuyển pha (phase diagram; bản đồ phân vùng tham số)'),
    (982, 'phân rã phương sai của tổng', 'phân rã phương sai (variance decomposition) của tổng'),
    (983, 'diễn giải hậu nghiệm theo', 'diễn giải hậu nghiệm (post hoc) theo'),
    (1421, 'kiểm chứng điều kiện bậc nhất,', 'kiểm chứng điều kiện bậc nhất (first-order condition, FOC),'),
    (1429, 'dò lưới trên miền giá', 'dò lưới (grid search) trên miền giá'),
    (1452, 'gọi gọn là kẹp biên.', 'gọi gọn là kẹp biên (clipping).'),
    (1999, 'Hiệu ứng thiết kế. ', 'Hiệu ứng thiết kế (design effect). '),
    (1999, 'hệ số tương quan nội cụm và', 'hệ số tương quan nội cụm (intra-class correlation, ICC) và'),
]
for g, old, new in TERMS:
    rep(g, old, new, E)
# danh muc ky hieu: cot tieng Anh cua lambda(Q)
expect(363, 'λ(Q)')
rep(364, '-', 'Capacity shadow price', 'danh mục ký hiệu')
# Phu luc C: Hinh 2.1 nay ve bang ma trong figs_ch1_ch3.py (khong con la tep tinh Archify)
rep(2622, 'Hình 3.1, 3.2 (Hình 2.1 vẽ bằng Archify, lưu dạng tệp tĩnh)', 'Hình 2.1, 3.1, 3.2', 'Phụ lục C')
rep(2623, 'FIG_1_1, FIG_1_2', 'FIG_1_1, FIG_1_2, FIG_3_1', 'Phụ lục C')

# ---------------------------------------------------------------------------
# 4. Hinh den trang: thay anh, cap nhat chieu cao theo ti le moi (giu rong 15,24 cm)
# ---------------------------------------------------------------------------
FIGS = {'image1.png': 'FIG_3_1_Methodology_CRISPDM.png', 'image2.png': 'FIG_1_2_Markup_vs_WinRate.png',
        'image3.png': 'FIG_1_1_TAT_SLA_Bottleneck.png', 'image4.png': 'FIG_4_1_Stage_Variation.png',
        'image5.png': 'FIG_4_2_Residuals.png', 'image6.png': 'FIG_4_3_Corr_Decomp.png',
        'image7.png': 'FIG_4_4_Calibration_ROC.png', 'image8.png': 'FIG_4_5_Policies.png',
        'image9.png': 'FIG_4_6_H1_Placebo.png', 'image10.png': 'FIG_4_7_Sensitivity.png',
        'image11.png': 'FIG_4_8_Simulation.png', 'image12.png': 'FIG_4_9_Phase.png'}
NS = {'wp': 'http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing',
      'a': 'http://schemas.openxmlformats.org/drawingml/2006/main',
      'r': 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'}
rid2img = {rl.get('Id'): rl.get('Target').split('/')[-1] for rl in rels if rl.get('Target', '').startswith('media/')}
done = set()
for dr in root.iter(q('drawing')):
    blip = dr.find('.//a:blip', NS)
    img = rid2img[blip.get('{%s}embed' % NS['r'])]
    fig = os.path.join(FIGDIR, FIGS[img])
    w, h = Image.open(fig).size
    ext = dr.find('.//wp:extent', NS)
    cx = int(ext.get('cx')); assert cx == 5486400, (img, cx)
    cy = round(cx * h / w)
    ext.set('cy', str(cy))
    for ae in dr.iter('{%s}ext' % NS['a']):
        if ae.get('cx') == str(cx):
            ae.set('cy', str(cy))
    files['word/media/' + img] = open(fig, 'rb').read()
    done.add(img)
    LOG.append(('hình', img, FIGS[img], '%.2f cm cao' % (cy / 360000)))
assert done == set(FIGS), done

# ---------------------------------------------------------------------------
# 5. Khung cong thuc -> OMML (thay sau cung vi lam doi danh sach doan)
# ---------------------------------------------------------------------------
omml = eqbox.pandoc_omml(eqbox.all_latex())
for g, key, lines in eqbox.BOXES:
    p = PS[g]
    t = ''.join(x.text or '' for x in p.iter() if x.tag in (q('t'), eqbox.mq('t')))
    assert t.startswith(key), (g, key, t[:40])
    tbl = eqbox.wrap_table(eqbox.build_box(p, lines, omml))
    nb = [p.getprevious(), p.getnext()]
    assert all(x is None or x.tag != q('tbl') for x in nb), ('khung sat bang khac', g)
    p.addprevious(tbl)
    p.getparent().remove(p)
LOG.append(('công thức', len(eqbox.BOXES), 'khung', ''))

# ---------------------------------------------------------------------------
# 6. So trang trong muc luc / danh sach hinh, bang; cap nhat truong khi mo
# ---------------------------------------------------------------------------
for it in root.iter(q('instrText')):
    m = re.match(r'\s*PAGEREF (\S+)', it.text or '')
    if not m or m.group(1) not in PAGES:
        continue
    nxt = it.getparent().getnext()
    while nxt is not None and not any(f.get(q('fldCharType')) == 'separate' for f in nxt.iter(q('fldChar'))):
        nxt = nxt.getnext()
    tr = nxt.getnext() if nxt is not None else None
    tt = tr.find(q('t')) if tr is not None else None
    if tt is not None:
        tt.text = PAGES[m.group(1)]

st = etree.fromstring(files['word/settings.xml'])
if st.find(q('updateFields')) is None:
    uf = etree.Element(q('updateFields')); uf.set(q('val'), 'true')
    later = [c for c in st if c.tag in (q('hdrShapeDefaults'), q('footnotePr'), q('endnotePr'), q('compat'),
                                         q('docVars'), q('rsids'))]
    later[0].addprevious(uf)
files['word/settings.xml'] = etree.tostring(st, xml_declaration=True, encoding='UTF-8', standalone=True)
files['word/document.xml'] = etree.tostring(root, xml_declaration=True, encoding='UTF-8', standalone=True)
with zipfile.ZipFile(DST, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:
    for nm_ in zin.namelist():
        if nm_ in files:
            z.writestr(nm_, files[nm_])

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
        nm2 = [x for x in names_ if x and x.startswith('_Toc')]
        if nm2:
            tg['heads'].append(dict(level=int(st_[-1]), text=ptext(el), name=nm2[0], appx=appx))
    elif st_ in ('ChuThichHinh', 'ChuThichBang'):
        m = CAPRE.match(ptext(el))
        nm2 = [x for x in names_ if x and x.startswith('_LoF')]
        if m and nm2:
            tg['caps'].append(dict(kind=m.group(1), num=m.group(2), text=ptext(el), name=nm2[0], appx=appx))
json.dump(tg, open(DST + '.targets.json', 'w'), ensure_ascii=False)
json.dump(LOG, open(DST + '.log.json', 'w'), ensure_ascii=False, indent=0)
print('tieu de', len(tg['heads']), 'chu thich', len(tg['caps']), '| thay doi', len(LOG))
