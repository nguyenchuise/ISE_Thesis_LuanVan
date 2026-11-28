# -*- coding: utf-8 -*-
"""Cap nhat tai lieu bao ve (HuongDan_BaoVe/*.js) theo danh so ban 3.2. Chay mot lan."""
import json, re, sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
GD = sys.argv[1]           # thu muc HuongDan_BaoVe
CAPS = sys.argv[2]         # pass2.docx.targets.json

# lay bang anh xa tu v32.py (doan giua hai moc)
src = open(os.path.join(HERE, 'v32.py'), encoding='utf-8').read()
blk = src[src.index('SEC = {'):src.index("CAPRE = re.compile")]
ns = {}
exec(blk, ns)
SEC, TAB, FIG = ns['SEC'], ns['TAB'], ns['FIG']

NUM = r'(?:\d{1,2}|[A-C])\.\d{1,2}(?:\.\d{1,2})?(?!\d)'
REFRE = re.compile(r'(Mục|mục|Bảng|bảng|Hình|(?<!mô )hình|§)(\s*)(' + NUM +
                   r'(?:(?:\s*[–-]\s*|,\s*|\s+và\s+|\s+hoặc\s+)' + NUM + r')*)')
WARN, CH = [], []


def map_ref(m):
    kind = m.group(1).lower()
    table = SEC if kind in ('mục', '§') else (TAB if kind == 'bảng' else FIG)

    def one(n):
        n0 = n.group(0)
        if n0.startswith('0.'):
            return n0          # so rieng cua tai lieu bao ve
        if n0 not in table:
            WARN.append(m.group(0))
            return n0
        return table[n0]
    new = m.group(1) + m.group(2) + re.sub(NUM, one, m.group(3))
    if new != m.group(0):
        CH.append((m.group(0), new))
    return new


def edit(fn, pairs=(), refs=True):
    p = os.path.join(GD, fn)
    s = open(p, encoding='utf-8').read()
    # bang A.1, A.2 cua chinh tai lieu (Phan A) giu nguyen nho TAB dong nhat A.x
    for a, b in pairs:
        assert s.count(a) == 1, (fn, a[:60], s.count(a))
        s = s.replace(a, b)
    if refs:
        s = REFRE.sub(map_ref, s)
    open(p, 'w', encoding='utf-8').write(s)


# ---- sua tay TRUOC khi doi so (chuoi theo so cu)
edit('g_part2.js', [('(Hướng 3, Chương 6)', '(Hướng 3, Chương 7)'),
                    ('Hướng 1 của Chương 6.', 'Hướng 1 của Chương 7.')], refs=False)
edit('g_part4.js', [('XI.1. Chương 5 — ba trụ cột biện luận', 'XI.1. Chương 6 — ba trụ cột biện luận'),
                    ('k.push(p("Chương 5 không lặp lại kết quả', 'k.push(p("Chương 6 không lặp lại kết quả'),
                    ('XI.2. Chương 6 — hai khung ứng dụng', 'XI.2. Chương 7 — hai khung ứng dụng'),
                    ('const nF=REG.figs.length, nT=REG.tabs.length, nFN=L.FN.list.length;\n',
                     'const CAPS=JSON.parse(require("fs").readFileSync(require("path").join(__dirname,'
                     '"thesis_captions_v32.json"),"utf8"));   // chu thich cua ban 3.2\n'),
                    ('const figs=REG.figs.slice(nF), tabs=REG.tabs.slice(nT);\n',
                     'const cut=c=>({id:c.num,text:c.text.replace(/^[^:]*:\\s*/,"")});\n'
                     'const figs=CAPS.filter(c=>c.kind==="Hình").map(cut), tabs=CAPS.filter(c=>c.kind==="Bảng").map(cut);\n'),
                    ('REG.figs.length=nF; REG.tabs.length=nT; L.FN.list.length=nFN;   // bo footnote cua ban nop\n', '')], refs=False)
s4 = open(os.path.join(GD, 'g_part4.js'), encoding='utf-8').read()
s4 = re.sub(r'\[\"\./ch01\.js\".*?\.forEach\(fn=>require\(require\("path"\)\.join\(G\.SRC,fn\)\)\(L\)\);\n', '', s4)
assert 'ch01.js' not in s4
open(os.path.join(GD, 'g_part4.js'), 'w', encoding='utf-8').write(s4)

# ban do ma nguon (cot "Muc" khong co tien to)
edit('g_part3.js', [
    ('"Thống kê nền, mô tả dữ liệu","1.2, 3.1, B.3"', '"Thống kê nền, mô tả dữ liệu","3.1–3.2, B.3"'),
    ('chẩn đoán phần dư","4.1"]', 'chẩn đoán phần dư","4.2"]'),
    ('hồi quy từng khâu","4.1.2–4.1.4"]', 'hồi quy từng khâu","4.2.5–4.2.7"]'),
    ('phần chung và phần dư (bản 3.1)","4.1.4"]', 'phần chung và phần dư (bản 3.1)","4.2.7"]'),
    ('bằng dò lưới và Brent","4.3.1"]', 'bằng dò lưới và Brent","5.2.1"]'),
    ('kiểm tra độ vững","4.2"]', 'kiểm tra độ vững","4.3"]'),
    ('H1, độ nhạy, A/B","4.3, 4.6"]', 'H1, độ nhạy, A/B","5.2, 5.5.2"]'),
    ('trọng số số lượng (bản 3.1)","4.3.4–4.3.6"]', 'trọng số số lượng (bản 3.1)","5.2.4–5.2.6"]'),
    ('mặt phẳng chuyển pha","4.4"]', 'mặt phẳng chuyển pha","5.3"]'),
    ('ngưỡng hòa vốn","5.3.4"]', 'ngưỡng hòa vốn","6.3.4"]'),
    ('"ICC, hệ số Phụ lục A","A.1, B.2, 4.6"]', '"ICC, hệ số Phụ lục A","A.1, B.2, 5.5.2"]'),
    ('(Hình 3.1 vẽ bằng Archify)","1, 3"]', '(Hình 3.1 vẽ bằng Archify)","3, 2"]'),
], refs=False)
for fn in ('g_part0.js', 'g_part1.js', 'g_part2.js', 'g_part3.js', 'g_part4.js'):
    edit(fn)
# phan A: viec can lam
edit('g_part0.js', [
    ('"§1.2.2 có đoạn đánh dấu vàng: điền tên, năm, loại hình của công trình trước và thêm vào Tài liệu tham khảo; rồi xóa đánh dấu.",',
     '"Mục 1.2.2 (bản 3.1 là §1.3) nhắc tới công trình nghiên cứu trước của anh nhưng chưa trích dẫn: nếu công trình đã '
     'nộp hoặc công bố, thêm trích dẫn APA và đưa vào Tài liệu tham khảo; nếu chưa, giữ như hiện tại và nói rõ khi được hỏi.",'),
], refs=False)
print('doi so:', len(CH), '| canh bao:', WARN)
for a, b in CH:
    print('  ', a, '->', b)

# chu thich ban 3.2 cho XI.3
caps = json.load(open(CAPS, encoding='utf-8'))['caps']
json.dump([dict(kind=c['kind'], num=c['num'], text=c['text']) for c in caps],
          open(os.path.join(GD, 'thesis_captions_v32.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
