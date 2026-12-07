# -*- coding: utf-8 -*-
"""Ban 3.4: bien tap van phong tren ban 3.3 tac gia da chinh (Drive). Chi thay cum chu theo edits.py,
khong doi so lieu, trich dan, so muc/bang/hinh.
python v34.py <v3.3.docx> <out.docx> [pages.json]"""
import json, re, sys, zipfile, os
from lxml import etree
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'v32'))
sys.path.insert(0, HERE)
from dx import q, ptext, pstyle, replace
from edits import E

SRC, DST = sys.argv[1], sys.argv[2]
PAGES = json.load(open(sys.argv[3])) if len(sys.argv) > 3 else {}
zin = zipfile.ZipFile(SRC)
files = {n: zin.read(n) for n in zin.namelist()}
root = etree.fromstring(files['word/document.xml'])
body = root.find(q('body'))
B = list(body)

NUM = re.compile(r'\d+(?:[.,]\d+)*%?')
REF = re.compile(r'(?:mục|Bảng|Hình|chương|H)\s?\d+(?:\.\d+)*|[A-Z][a-zà-ỹ]+(?: (?:&|và) [A-Z][a-zà-ỹ]+)?(?: et al\.)?,? \(?\d{4}\)?')


def toks(rx, s):
    s = s.replace('Mục ', 'mục ').replace('Chương ', 'chương ')
    out = {}
    for t in rx.findall(s):
        out[t] = out.get(t, 0) + 1
    return out


n = 0
for i, old, new in E:
    p = B[i]
    assert p.tag == q('p'), i
    s = ptext(p)
    assert s.count(old) == 1, ('khong thay hoac trung', i, old[:60])
    for rx in (NUM, REF):
        a, b = toks(rx, old), toks(rx, new)
        extra = {k: v for k, v in b.items() if v > a.get(k, 0)}
        assert not extra, ('them so lieu/trich dan moi', i, extra)
        lost = {k: v for k, v in a.items() if v > b.get(k, 0)}
        assert not lost or i in (657,), ('mat so lieu/trich dan', i, lost)
    replace(p, old, new)
    n += 1
print('so cum da sua', n, '| so doan', len({e[0] for e in E}))

# so trang cache cho PAGEREF (muc luc, danh sach hinh/bang, cac tham chieu)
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
    for nm in zin.namelist():
        z.writestr(nm, files[nm])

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
        if m and nm:
            tg['caps'].append(dict(kind=m.group(1), num=m.group(2), text=ptext(el), name=nm[0], appx=appx))
json.dump(tg, open(DST + '.targets.json', 'w'), ensure_ascii=False)
print('tieu de', len(tg['heads']), 'chu thich', len(tg['caps']))
