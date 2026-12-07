# -*- coding: utf-8 -*-
"""Ban 3.5: bien tap lan hai tren ban 3.4 tac gia da sua (Drive): edits_a..d theo chi so doan toan cuc
(thu tu w:p trong document.xml), them chuan hoa "mục 1.2" -> "Mục 1.2".
python v35.py <v3.4.docx> <out.docx> [pages.json]"""
import json, re, sys, zipfile, os
from lxml import etree
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'v32')); sys.path.insert(0, HERE)
from dx import q, ptext, pstyle, replace, regex_sub
E = []
for m in ('edits_a', 'edits_b', 'edits_c', 'edits_d'):
    E += __import__(m).E

SRC, DST = sys.argv[1], sys.argv[2]
PAGES = json.load(open(sys.argv[3])) if len(sys.argv) > 3 else {}
zin = zipfile.ZipFile(SRC)
files = {n: zin.read(n) for n in zin.namelist()}
root = etree.fromstring(files['word/document.xml'])
body = root.find(q('body'))
PS = list(root.iter(q('p')))

NUM = re.compile(r'\d+(?:[.,]\d+)*%?')
REF = re.compile(r'(?:mục|Bảng|Hình|chương|H)\s?\d+(?:\.\d+)*|[A-Z][a-zà-ỹ]+(?: (?:&|và) [A-Z][a-zà-ỹ]+)?(?: et al\.)?,? \(?\d{4}\)?')
ALLOW_NEW = {(874, 'Bảng 3.3'), (874, '3.3')}


def toks(rx, s):
    s = s.replace('Mục ', 'mục ').replace('Chương ', 'chương ')
    out = {}
    for t in rx.findall(s):
        out[t] = out.get(t, 0) + 1
    return out


n = 0
for e in E:
    i, old, new = e[:3]
    p = PS[i]
    s = ptext(p)
    assert s.count(old) == 1, ('khong thay hoac trung', i, old[:70], s[:80])
    for rx in (NUM, REF):
        a, b = toks(rx, old), toks(rx, new)
        extra = {k: v for k, v in b.items() if v > a.get(k, 0) and (i, k) not in ALLOW_NEW}
        lost = {k: v for k, v in a.items() if v > b.get(k, 0)}
        assert not extra and not lost, ('so lieu/trich dan thay doi', i, extra, lost)
    if len(e) > 3 and e[3] == 'raw':
        ts = [t for t in p.iter(q('t')) if old in (t.text or '')]
        assert len(ts) == 1, (i, old)
        ts[0].text = ts[0].text.replace(old, new)
    else:
        replace(p, old, new)
    n += 1
print('so cum da sua', n, '| so doan', len({e[0] for e in E}))

# chuan hoa "mục <so>" -> "Mục <so>" (giu "các mục 5.1–5.4")
nm = 0
for p in PS:
    st = pstyle(p) or ''
    if st.startswith('TOC'):
        continue
    if re.search(r'(?<![Cc]ác )\bmục (?=\d)', ptext(p)):
        try:
            nm += len(regex_sub(p, r'(?<![Cc]ác )\bmục (?=\d)', lambda m: 'Mục '))
        except AssertionError:
            print('bo qua doan co phan tu dac biet:', ptext(p)[:60])
print('chuan hoa mục -> Mục:', nm)

# bookmark _Toc cua tieu de bi tach sang doan rong phia truoc khi tac gia sua trong Word: dua ve dau tieu de
for b in list(root.iter(q('bookmarkStart'))):
    p = b.getparent()
    if (b.get(q('name')) or '').startswith('_Toc') and p.tag == q('p') and not ptext(p).strip():
        nx = p.getnext()
        if nx is not None and nx.tag == q('p') and (pstyle(nx) or '').startswith('Heading'):
            p.remove(b)
            ppr = nx.find(q('pPr'))
            (ppr.addnext(b) if ppr is not None else nx.insert(0, b))
            print('dua bookmark', b.get(q('name')), 've tieu de', ptext(nx))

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
