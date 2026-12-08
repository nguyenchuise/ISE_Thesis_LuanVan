# -*- coding: utf-8 -*-
"""Ban 3.6 - Luot 1 tren ban v3.5 tac gia da sua (Drive).
Phan A: 7 chinh sua cuc bo (2.3.1, 5.1.3, ghi chu Bang 4.4/4.5/B.1/C.1, chu giai 5,10 dong va 35,01 USD).
Phan B: viet lai van xuoi Chuong 6-7 (ch67.py), giu nguyen bang va tieu de.
python v36.py <v3.5.docx> <out.docx> [pages.json]"""
import copy, json, re, sys, zipfile, os
from collections import Counter
from lxml import etree
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'v32')); sys.path.insert(0, HERE)
from dx import q, ptext, pstyle, replace, write_chars, mk_rpr, strip_para, ppr_insert
import ch67

SRC, DST = sys.argv[1], sys.argv[2]
PAGES = json.load(open(sys.argv[3])) if len(sys.argv) > 3 else {}
zin = zipfile.ZipFile(SRC)
files = {n: zin.read(n) for n in zin.namelist()}
root = etree.fromstring(files['word/document.xml'])
body = root.find(q('body'))
PS = list(root.iter(q('p')))
assert len(PS) == 2632, len(PS)


def expect(g, start):
    assert ptext(PS[g]).startswith(start), (g, ptext(PS[g])[:80])


# moc kiem tra chi so doan
expect(719, 'Về mặt tổ chức công việc'); expect(1429, 'Kiểm định gốc (giữ lại để so sánh)')
expect(1037, 'Bảng 4.4'); expect(1073, 'Bảng 4.5'); expect(1080, 'Hệ số')
expect(2444, 'Bảng B.1'); expect(2568, 'Bảng C.1'); expect(1993, 'Áp dụng thiết kế ở Mục 5.5.1')
expect(2028, 'Chương 4 và Chương 5'); expect(2227, 'Nguyên tắc 1'); expect(2259, 'Hướng 1')
expect(2289, 'Đồ án bắt đầu'); expect(2290, 'Đóng góp bền vững nhất')


def plain_base(p):
    """rPr cua phan van ban thuong (khong dam) chiem nhieu ky tu nhat trong doan."""
    cnt, keep = Counter(), {}
    for r in p.findall(q('r')):
        rp = r.find(q('rPr'))
        if rp is not None and rp.find(q('b')) is not None:
            continue
        n = sum(len(t.text or '') for t in r.iter(q('t')))
        k = etree.tostring(rp) if rp is not None else b''
        cnt[k] += n
        keep[k] = rp
    if not cnt:
        return None
    rp = keep[cnt.most_common(1)[0][0]]
    return copy.deepcopy(rp) if rp is not None else None


def set_plain(p, text, base='auto'):
    if base == 'auto':
        base = plain_base(p)
    rp = mk_rpr(base, '')
    write_chars(p, [(c, rp, None) for c in text])


# ================= PHAN A =================
LOG = []
# A1 - 2.3.1
replace(PS[719], 'đã được sử dụng trong công trình nghiên cứu trước đó của tác giả',
        'đã được sử dụng trong giai đoạn nghiên cứu tiền kỳ của tác giả')
LOG.append('A1 2.3.1: "công trình nghiên cứu trước đó" -> "giai đoạn nghiên cứu tiền kỳ"')

# A2 - 5.1.3: xoa doan "Kiểm định gốc (giữ lại để so sánh)..."
p = PS[1429]
assert not list(p.iter(q('bookmarkStart'))) and not list(p.iter(q('fldChar')))
p.getparent().remove(p)
LOG.append('A2 5.1.3: xoa doan "Kiểm định gốc (giữ lại để so sánh)"')

# mau doan ghi chu duoi bang: nghieng, co 11, sat bang
NOTE_TPL = strip_para(PS[1068])
ppr = NOTE_TPL.find(q('pPr'))
sp = ppr.find(q('spacing'))
sp.set(q('before'), '60'); sp.set(q('after'), '160'); sp.set(q('line'), '276'); sp.set(q('lineRule'), 'auto')
NOTE_RPR = etree.Element(q('rPr'))
for t in ('i', 'iCs'):
    etree.SubElement(NOTE_RPR, q(t))
for t in ('sz', 'szCs'):
    etree.SubElement(NOTE_RPR, q(t)).set(q('val'), '22')


def note_after_table(cap_g, text):
    tbl = PS[cap_g].getnext()
    assert tbl.tag == q('tbl'), cap_g
    np_ = copy.deepcopy(NOTE_TPL)
    write_chars(np_, [(c, NOTE_RPR, None) for c in text])
    tbl.addnext(np_)
    return np_


note_after_table(1037, 'Ghi chú: MAE trong bảng là sai số nội mẫu (in-sample); MAE kiểm chứng chéo 5 lớp của mô '
                       'hình thang đo gốc là 0,8437 ngày (Mục 4.2.6).')
LOG.append('A3 ghi chu duoi Bang 4.4')

ts = [t for t in PS[1080].iter(q('t'))]
assert len(ts) == 1 and ts[0].text == 'Hệ số'
ts[0].text = 'Hệ số chưa chuẩn hóa (ngày/lần)'
# noi cot cuoi de tieu de moi khong gay chu (tong do rong giu nguyen 9000)
W45 = [950, 700, 900, 1150, 1000, 2900, 1400]
t45 = PS[1073].getnext()
gc = t45.find(q('tblGrid')).findall(q('gridCol'))
assert len(gc) == 7 and sum(int(g.get(q('w'))) for g in gc) == sum(W45)
for g, w in zip(gc, W45):
    g.set(q('w'), str(w))
for tr in t45.findall(q('tr')):
    tcs = tr.findall(q('tc'))
    assert len(tcs) == 7
    for tc, w in zip(tcs, W45):
        tw = tc.find(q('tcPr') + '/' + q('tcW'))
        tw.set(q('w'), str(w)); tw.set(q('type'), 'dxa')
note_after_table(1073, 'Ghi chú: Cột cuối ghi hệ số chưa chuẩn hóa của biến mạnh nhất, tính bằng ngày cho mỗi lần '
                       'làm rõ bản vẽ. Bảng A.1 (Phụ lục A) báo cáo hệ số chuẩn hóa theo độ lệch chuẩn của biến giải '
                       'thích, nên giá trị ở hai bảng khác nhau.')
LOG.append('A4 Bang 4.5: doi ten cot "Hệ số" + ghi chu')

# A5 - 5.2.3 (khung cong thuc) va 5.5.2
replace(PS[1538], 'chia cho 5,10 dòng hàng mỗi hồ sơ',
        'chia cho 5,10 dòng hàng mỗi hồ sơ\n(35,01 USD và 5,10 dòng/hồ sơ tính trên 7.519 dòng hàng của 1.475 hồ sơ '
        'sau khi loại giá trị thiếu, khác với 34,92 USD và 5,50 dòng/hồ sơ trên toàn mẫu 8.249 dòng hàng ở Bảng 3.2)')
replace(PS[1993], 'với trung bình 5,10 dòng hàng mỗi hồ sơ,',
        'với trung bình 5,10 dòng hàng mỗi hồ sơ (tính trên 7.519 dòng hàng của 1.475 hồ sơ sau khi loại giá trị '
        'thiếu, khác với mức 5,50 dòng/hồ sơ trên toàn mẫu 8.249 dòng hàng ở Bảng 3.2),')
LOG.append('A5 5.2.3 + 5.5.2: chu giai 5,10 dong/ho so va 35,01 USD')

note_after_table(2444, 'Ghi chú: Thí nghiệm minh họa chạy trên toàn mẫu 7.519 dòng hàng với 12 biến gốc (chưa đưa '
                       'biến TAT_pred từ BT1 vào), nên giá trị BIC khác với mô hình chính tại Bảng 4.9.')
LOG.append('A6 ghi chu duoi Bang B.1')
note_after_table(2568, 'Ghi chú: Tên các tập lệnh giữ nguyên theo quy ước phiên bản phân tích ban đầu nhằm bảo đảm '
                       'tính tương thích khi chạy tự động.')
LOG.append('A7 ghi chu duoi Bang C.1')

# ================= LUOT 2: CHUONG 1-5 =================
import edits_l2
from dx import chars
NUM2 = re.compile(r'\d+(?:[.,]\d+)*%?')
REF2 = re.compile(r'(?:Mục|Bảng|Hình|Chương|H)\s?[0-9A-C]+(?:\.\d+)*|[A-Z][a-zà-ỹ]+(?: (?:&|và) (?:van )?[A-Z][a-zà-ỹ]+)?(?: et al\.)?,? \(?\d{4}\)?')


def check_tokens(g, old, new):
    for rx in (NUM2, REF2):
        a, b = Counter(rx.findall(old)), Counter(rx.findall(new))
        extra = {k: v for k, v in (b - a).items() if (g, k) not in edits_l2.ALLOW_NEW}
        lost = {k: v for k, v in (a - b).items() if (g, k) not in edits_l2.ALLOW_LOST}
        assert not extra and not lost, ('so lieu/trich dan thay doi', g, extra, lost)


n2 = 0
for g, old, new in edits_l2.E:
    s = ptext(PS[g])
    assert s.count(old) == 1, ('khong thay hoac trung', g, old[:70])
    check_tokens(g, old, new)
    replace(PS[g], old, new)
    n2 += 1
for g, old, new in edits_l2.LEAD:
    p = PS[g]
    cl = chars(p)
    s = ''.join(c for c, _, _ in cl)
    assert s.startswith(old), ('lead', g, s[:60])
    check_tokens(g, old, new)
    rest = cl[len(old):]
    rp = next((r for c, r, _ in rest if r is None or r.find(q('b')) is None), None)
    write_chars(p, [(c, rp, None) for c in new] + rest)
    nb = [r for c, r, _ in [(c, rp, None) for c in new] + rest if r is not None and r.find(q('b')) is not None]
    n2 += 1
LOG.append('L2 Chuong 1-5: %d cum sua (%d doan), bo %d nhan dam dau doan' % (
    n2, len({e[0] for e in edits_l2.E} | {e[0] for e in edits_l2.LEAD}), len(edits_l2.LEAD)))

# ================= PHAN B =================
OLD = {}
for g in list(ch67.T) + list(range(2227, 2231)) + list(range(2259, 2264)):
    OLD[g] = ptext(PS[g])
NEW = dict(ch67.T)
BODY_BASE = plain_base(PS[2265])
for g, txt in ch67.T.items():
    set_plain(PS[g], txt, BODY_BASE)


def make_item(p, k, txt):
    set_plain(p, '%d.\t%s' % (k, txt), BODY_BASE)
    ppr_ = p.find(q('pPr'))
    ind = ppr_.find(q('ind'))
    if ind is None:
        ind = ppr_insert(ppr_, etree.Element(q('ind')))
    ind.set(q('left'), '426'); ind.set(q('hanging'), '426')


for k, (g, txt) in enumerate(zip(range(2227, 2231), ch67.LIST73), 1):
    make_item(PS[g], k, txt); NEW[g] = txt
for k, (g, txt) in enumerate(zip(range(2259, 2264), ch67.LIST74), 1):
    make_item(PS[g], k, txt); NEW[g] = txt
intro = strip_para(PS[2265])
set_plain(intro, ch67.INTRO74, BODY_BASE)
PS[2259].addprevious(intro)
NEW['intro74'] = ch67.INTRO74
LOG.append('B viet lai %d doan Chuong 6-7, them 1 doan dan 7.4, danh so 7.3 (4 muc) va 7.4 (5 muc)' % len(ch67.T))

# ---- kiem tra bao toan so lieu / trich dan (toan khoi Chuong 6-7) ----
NUM = re.compile(r'[+−-]?\d+(?:[.,]\d+)*%?')
REF = re.compile(r'(?:Mục|Bảng|Hình|Chương|Phụ lục) [0-9A-C]+(?:\.\d+)*|[A-Z][a-zà-ỹ]+(?: (?:&|và) (?:van )?[A-Z][a-zà-ỹ]+)?,? \(?\d{4}\)?')
o, n = ' '.join(OLD.values()), ' '.join(NEW.values())
for rx in (NUM, REF):
    a, b = Counter(rx.findall(o)), Counter(rx.findall(n))
    print(rx.pattern[:20], '| mat:', dict(a - b), '| them:', dict(b - a))
for nm, s in (('–', '–'), ('không phải', 'không phải'), ('chứ không', 'chứ không'), ('mà là', 'mà là'),
              ('không nằm ở', 'không nằm ở')):
    print('dem "%s": cu %d moi %d' % (nm, o.count(s), n.count(s)))
bad = []
for g, s in NEW.items():
    s2 = re.sub(r'\[[^\]]*\]|\([^)]*\)', '', s)
    for sen in re.split(r'(?<=[.!?])\s+', s2):
        if sen.count(':') + sen.count(';') >= 2:
            bad.append((g, sen[:80]))
print('cau co >=2 dau : ; ->', bad)
print('so dau : ; trong van xuoi: cu', sum(re.sub(r'\[[^\]]*\]', '', s).count(':') + re.sub(r'\[[^\]]*\]', '', s).count(';') for s in OLD.values()),
      'moi', sum(re.sub(r'\[[^\]]*\]', '', s).count(':') + re.sub(r'\[[^\]]*\]', '', s).count(';') for s in NEW.values()))
print('so tu 7.6:', len((ch67.T[2289] + ' ' + ch67.T[2290]).split()))
for l in LOG:
    print(l)

# bookmark _Toc nam o doan rong ngay truoc tieu de (do sua trong Word): dua ve dau tieu de
for b in list(root.iter(q('bookmarkStart'))):
    p = b.getparent()
    if (b.get(q('name')) or '').startswith('_Toc') and p.tag == q('p') and not ptext(p).strip():
        nx = p.getnext()
        if nx is not None and nx.tag == q('p') and (pstyle(nx) or '').startswith('Heading'):
            p.remove(b)
            ppr = nx.find(q('pPr'))
            (ppr.addnext(b) if ppr is not None else nx.insert(0, b))
            print('dua bookmark', b.get(q('name')), 've tieu de', ptext(nx))

# ---- PAGEREF, updateFields, ghi tep, targets (nhu v35) ----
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
print('tieu de', len(tg['heads']), 'chu thich', len(tg['caps']))
