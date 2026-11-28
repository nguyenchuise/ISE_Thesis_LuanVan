# -*- coding: utf-8 -*-
"""Tinh so trang cho tieu de va chu thich tu PDF render. python pages.py <pdf> <targets.json> <out.json>"""
import json, re, sys
from pypdf import PdfReader
pdf, tj, out = sys.argv[1:4]
tg = json.load(open(tj))
pages = [re.sub(r'\s+', '', (p.extract_text() or '')).lower() for p in PdfReader(pdf).pages]
def norm(s): return re.sub(r'\s+', '', s).lower()
res, start_of = {}, {}
cur_h1_page = 0
appx_start = None
h1_pages = []
# H1: trang bat dau bang tieu de
for h in tg['heads']:
    key = norm(h['text'])[:22]
    if h['level'] == 1:
        hits = [i for i, t in enumerate(pages) if t.startswith(key) and i >= cur_h1_page]
        assert hits, ('khong thay H1', h['text'])
        cur_h1_page = hits[0]
        h['page'] = hits[0]
    else:
        hits = [i for i, t in enumerate(pages) if key in t and i >= cur_h1_page]
        assert hits, ('khong thay', h['text'])
        h['page'] = hits[0]
        cur_h1_page = hits[0]
    if h['text'].startswith('PHỤ LỤC') and h['level'] == 1:
        start_of[h['text'][8]] = hits[0]
# chu thich: tim sau trang CHUONG 1
ch1 = [h['page'] for h in tg['heads'] if h['text'].startswith('CHƯƠNG 1')][0]
ptr = ch1
for kind in ('Bảng', 'Hình'):
    ptr = ch1
    for c in tg['caps']:
        if c['kind'] != kind: continue
        key = norm(c['text'])[:30]
        hits = [i for i, t in enumerate(pages) if key in t and i >= ptr]
        assert hits, ('khong thay', c['text'])
        c['page'] = hits[0]; ptr = hits[0]
def disp(item):
    i = item['page']
    if item['appx']:
        letter = max((L for L, s in start_of.items() if s <= i), key=lambda L: start_of[L])
        return '%s%d' % (letter, i - start_of[letter] + 1)
    return str(i + 1)
for h in tg['heads']: res[h['name']] = disp(h)
for c in tg['caps']: res[c['name']] = disp(c)
json.dump(res, open(out, 'w'), ensure_ascii=False, indent=0)
print('so trang PDF:', len(pages), '| phu luc bat dau:', {k: v + 1 for k, v in start_of.items()})
for h in tg['heads']:
    if h['level'] == 1: print(' ', res[h['name']], h['text'][:70])
