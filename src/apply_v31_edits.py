# -*- coding: utf-8 -*-
"""Ap cac sua doi ban 3.1 vao docx luan van (ban nguoi dung da dinh dang trong Word).
python edit_thesis.py <in.docx> <out.docx> <figures_dir> [lof_pages.json]
Moi thao tac tim doan theo nguyen van va assert khop dung 1 lan."""
import copy, io, json, re, struct, sys, zipfile
from lxml import etree

SRC, DST, FIGDIR = sys.argv[1], sys.argv[2], sys.argv[3]
LOFPAGES = json.load(open(sys.argv[4])) if len(sys.argv) > 4 else {}
W = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
WP = 'http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing'
A = 'http://schemas.openxmlformats.org/drawingml/2006/main'
R = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'
def q(t, ns=W): return '{%s}%s' % (ns, t)

zin = zipfile.ZipFile(SRC)
files = {n: zin.read(n) for n in zin.namelist()}
root = etree.fromstring(files['word/document.xml'])
body = root.find(q('body'))
LOG = []

def ptext(p): return ''.join(t.text or '' for t in p.iter(q('t')))
def pstyle(p):
    s = p.find(q('pPr') + '/' + q('pStyle'))
    return s.get(q('val')) if s is not None else ''
def allp(): return [p for p in body.iter(q('p'))]
def find(prefix, contains=None, in_table=None, exact=False):
    out = []
    for p in allp():
        if pstyle(p).startswith('TOC'):
            continue
        t = ptext(p)
        ok = (t == prefix) if exact else t.startswith(prefix)
        if ok and (contains is None or contains in t):
            if in_table is not None:
                inside = any(a.tag == q('tc') for a in p.iterancestors())
                if inside != in_table:
                    continue
            out.append(p)
    assert len(out) == 1, ('find', prefix[:60], len(out))
    return out[0]

# ---- char-level run model -------------------------------------------------
def rpr_key(r):
    return etree.tostring(r) if r is not None else b''
def chars(p):
    res = []
    for r in p.findall(q('r')):
        rp = r.find(q('rPr'))
        for ch in r:
            if ch.tag == q('t'):
                for c in (ch.text or ''):
                    res.append((c, rp))
            elif ch.tag in (q('rPr'), q('lastRenderedPageBreak')):
                continue
            elif ch.tag == q('tab'):
                res.append(('\t', rp))
            else:
                raise ValueError('run co phan tu khong ho tro: ' + ch.tag)
    return res
def write_chars(p, cl):
    for r in p.findall(q('r')):
        p.remove(r)
    for pe in p.findall(q('proofErr')):
        p.remove(pe)
    # chen runs truoc bookmarkEnd cuoi (neu co) de giu bookmark bao quanh
    anchor = None
    ends = p.findall(q('bookmarkEnd'))
    if ends:
        anchor = ends[-1]
    groups = []
    for c, rp in cl:
        if groups and rpr_key(groups[-1][1]) == rpr_key(rp):
            groups[-1][0].append(c)
        else:
            groups.append(([c], rp))
    for cs, rp in groups:
        r = etree.Element(q('r'))
        if rp is not None:
            r.append(copy.deepcopy(rp))
        parts = ''.join(cs).split('\t')
        for k, part in enumerate(parts):
            if k:
                etree.SubElement(r, q('tab'))
            if part:
                t = etree.SubElement(r, q('t')); t.text = part
                t.set('{http://www.w3.org/XML/1998/namespace}space', 'preserve')
        if anchor is not None:
            anchor.addprevious(r)
        else:
            p.append(r)

def replace(p, old, new, count=1):
    cl = chars(p); s = ''.join(c for c, _ in cl)
    assert s.count(old) >= 1, ('replace: khong thay', old[:60], s[:80])
    for _ in range(count):
        s = ''.join(c for c, _ in cl)
        i = s.find(old)
        if i < 0: break
        rp = cl[i][1] if i < len(cl) else (cl[-1][1] if cl else None)
        cl = cl[:i] + [(c, rp) for c in new] + cl[i + len(old):]
    write_chars(p, cl)
    LOG.append(('replace', old[:50]))

def mk_rpr(base, style):
    rp = copy.deepcopy(base) if base is not None else etree.Element(q('rPr'))
    for tag in ('b', 'bCs', 'i', 'iCs', 'highlight'):
        for e in rp.findall(q(tag)):
            rp.remove(e)
    def ins(tag, val=None):
        e = etree.Element(q(tag))
        if val: e.set(q('val'), val)
        rp.insert(0, e) if tag in ('b', 'bCs', 'i', 'iCs') else rp.append(e)
    if 'i' in style: ins('iCs'); ins('i')
    if 'b' in style: ins('bCs'); ins('b')
    if 'h' in style: ins('highlight', 'yellow')
    return rp if len(rp) else None
def base_rpr(p):
    r = p.find(q('r'))
    rp = r.find(q('rPr')) if r is not None else None
    if rp is None: return None
    rp = copy.deepcopy(rp)
    for tag in ('b', 'bCs', 'i', 'iCs', 'highlight'):
        for e in rp.findall(q(tag)): rp.remove(e)
    return rp
def set_segs(p, segs, base=None):
    if base is None: base = base_rpr(p)
    cl = []
    for text, st in segs:
        rp = mk_rpr(base, st)
        cl += [(c, rp) for c in text]
    write_chars(p, cl)
def clone_para(tpl, segs, base=None):
    np_ = copy.deepcopy(tpl)
    for e in list(np_):
        if e.tag != q('pPr'): np_.remove(e)
    for a in list(np_.attrib):
        if 'paraId' in a or 'textId' in a: del np_.attrib[a]
    if base is None: base = base_rpr(tpl)
    set_segs(np_, segs, base)
    return np_
def after(ref, *ps):
    for p in ps:
        ref.addnext(p); ref = p
    return ref

# ===========================================================================
# 1. NOI DUNG
# ---------------------------------------------------------------------------
# Loi cam doan (A1, A4)
p = find('Tôi cam đoan luận văn này là công trình')
set_segs(p, [('Tôi cam đoan luận văn này là công trình nghiên cứu độc lập của tôi dưới sự hướng dẫn của TS. Nguyễn Vạng Phúc Nguyên. Toàn bộ số liệu được trích xuất từ cơ sở dữ liệu ERP của doanh nghiệp nghiên cứu cùng một số trường bổ sung từ phân hệ CRM và Sourcing, đã qua xử lý bảo mật theo yêu cầu của doanh nghiệp; cách xác định và giới hạn của từng trường bổ sung được trình bày ở Mục 3.1.3. Mọi kết quả phân tích được tái lập bằng mã nguồn đính kèm (Phụ lục C). Các kết quả ở Mục 4.4 là kết quả mô phỏng và được ghi rõ như vậy.', '')])
p2 = find('Tôi cam đoan đã báo cáo đầy đủ')
after(p2, clone_para(p2, [('Tôi đã sử dụng công cụ trí tuệ nhân tạo (trợ lý lập trình và soạn thảo dựa trên mô hình ngôn ngữ lớn) để hỗ trợ viết mã nguồn, rà soát phân tích và biên tập văn bản. Mọi phương pháp, kết quả và kết luận đã được tôi kiểm tra, chạy lại và chịu trách nhiệm hoàn toàn. Việc khai báo này nhằm minh bạch quá trình thực hiện luận văn.', '')]))

# Tom tat (viet lai)
TT = [
 [('Bối cảnh. ', 'b'), ('Một doanh nghiệp phân phối vật tư liên kết và vật tư bảo trì công nghiệp (B2B) phải đưa ra gần 39 quyết định giá mỗi ngày làm việc. Dữ liệu 299 ngày gồm 1.500 hồ sơ yêu cầu báo giá, 8.249 dòng hàng và 220 khách hàng cho thấy hai vấn đề: 37,7% hồ sơ trả lời chậm hơn cam kết 7 ngày, và tỷ lệ giá chào trên giá vốn gần như không đổi (chỉ dao động 0,35 điểm phần trăm) trong khi tỷ lệ thắng giảm 22 điểm phần trăm khi cạnh tranh gay gắt hơn. Nói gọn, doanh nghiệp vừa trả lời chậm, vừa chào giá như nhau cho mọi tình huống.', '')],
 [('Câu hỏi và cách làm. ', 'b'), ('Luận văn trả lời ba câu hỏi nối tiếp nhau, câu sau dùng kết quả của câu trước: hồ sơ chậm ở khâu nào và vì sao (BT1); điều gì quyết định thắng hay thua một dòng hàng (BT2); nên chào giá bao nhiêu và năng lực xử lý có nên ảnh hưởng tới giá hay không (BT3). Hai câu đầu đi theo quy trình khai phá dữ liệu CRISP-DM; câu thứ ba dùng tối ưu hóa, lý thuyết đấu giá và một mô phỏng hàng đợi dựng lại trên 1.500 hồ sơ thật.', '')],
 [('Thời gian xử lý. ', 'b'), ('Khâu định giá tốn nhiều thời gian nhất, còn khâu tiếp nhận khó đoán nhất. Gần một nửa mức dao động của tổng thời gian đến từ độ phức tạp của chính hồ sơ, tác động cùng lúc lên nhiều khâu; yếu tố cụ thể nhất là số lần phải làm rõ bản vẽ, mỗi lần làm khâu định giá kéo dài thêm khoảng 0,6 ngày. Vì vậy chuẩn hóa yêu cầu kỹ thuật ngay khi nhận hồ sơ có tác dụng hơn là chỉ đốc thúc một khâu.', '')],
 [('Khả năng thắng. ', 'b'), ('Mô hình dự báo xác suất thắng phân biệt được đơn thắng và đơn thua khá tốt (AUC 0,78 trên dữ liệu không dùng để huấn luyện) và cho mức xác suất sát thực tế. Giá chào so với mức khách hàng kỳ vọng là yếu tố mạnh nhất, nhưng chất lượng nhà cung cấp, hàng có sẵn để giao, chứng nhận sản phẩm và quan hệ khách hàng cũng quan trọng: bỏ hẳn thông tin giá, mô hình vẫn dự báo tốt hơn nhiều so với đoán ngẫu nhiên. Hồ sơ phải chờ lâu có xu hướng thắng ít hơn; tuy nhiên đây là liên hệ quan sát, chưa phải quan hệ nhân quả, và nó phụ thuộc vào cách chốt trạng thái đơn hàng cuối kỳ.', '')],
 [('Chào giá. ', 'b'), ('Chọn giá cho từng dòng hàng theo xác suất thắng, trong phạm vi mức giá doanh nghiệp từng dùng, cho lợi nhuận kỳ vọng cao hơn khoảng 14% so với lợi nhuận thực nhận (khoảng tin cậy 95%: 9–19%; khoảng 12% nếu so với chính dự báo của mô hình tại giá cũ). Các công thức giá cân bằng của lý thuyết đấu giá không làm tốt hơn. Phát hiện quan trọng nhất: cộng “chi phí tắc nghẽn” của đội định giá vào giá chào không mang lại gì ngoài tác dụng của một lần tăng giá đồng loạt. Nhưng khi dùng chính chỉ số đó để quyết định hồ sơ nào được định giá trước, mô phỏng cho lợi nhuận ròng cao hơn 1,9–6,6 điểm phần trăm so với tăng giá đồng loạt và giảm tỷ lệ trễ hạn từ 37,7% xuống 32–36%.', '')],
 [('Ý nghĩa thực tế. ', 'b'), ('Giá là công cụ giữ biên lợi nhuận; thứ tự xử lý hồ sơ là công cụ dùng năng lực cho đúng chỗ. Hai công cụ phải chạy song song, không thay thế cho nhau. Luận văn có năm đóng góp (Mục 5.6), gói thành bốn công cụ doanh nghiệp dùng được: bảng kiểm ba bước trước khi tin vào một mô hình giá cân bằng; khung định giá theo xác suất thắng có giới hạn an toàn; bộ lọc ưu tiên hồ sơ tại khâu tiếp nhận; và thiết kế thử nghiệm A/B ba nhánh để kiểm chứng trong khoảng 7,5–12,3 tháng trước khi áp dụng rộng. Mọi con số là ước tính từ mô hình trên dữ liệu quá khứ đã ẩn danh; kết quả mô phỏng không phải quan sát thực tế.', '')],
]
first = find('Luận văn nghiên cứu quy trình báo giá tại một doanh nghiệp')
olds = [first]
for pre in ['Bài toán thứ nhất: ba kiểm định', 'Bài toán thứ hai: hồi quy logistic', 'Bài toán thứ ba: giả thuyết cân bằng', 'Kết quả được biện luận theo ba trụ cột']:
    olds.append(find(pre))
tpl = copy.deepcopy(first)
ref = olds[-1]
newps = [clone_para(tpl, s) for s in TT]
after(ref, *newps)
for o in olds: o.getparent().remove(o)

# Abstract
ab = find('This thesis studies the request-for-quotation')
AB = [
 [('Context. ', 'b'), ('A B2B distributor of industrial fasteners and maintenance supplies makes nearly 39 pricing decisions per working day. Data covering 299 days (1,500 quotation requests, 8,249 line items, 220 customers) reveal two problems: 37.7% of quotations miss the seven-day response commitment, and the price-to-cost ratio barely moves (0.35 percentage points) while the win rate drops 22 points as competition intensifies.', '')],
 [('Questions and approach. ', 'b'), ('Three linked questions are answered, each using the output of the previous one: where and why quotations are delayed; what drives winning a line item; and what price to quote, including whether processing capacity should affect the price. The first two follow the CRISP-DM data-mining process; the third combines optimisation, auction theory and a queueing simulation rebuilt on the 1,500 real quotations.', '')],
 [('Findings. ', 'b'), ('Pricing is the slowest stage and Sales the least predictable; nearly half of the variation in total time comes from case complexity acting on several stages at once, most concretely drawing clarifications (about 0.6 extra days in Pricing each). A calibrated logistic model predicts wins well (out-of-sample AUC 0.78); relative price matters most, but supplier quality, stock availability, certification and the customer relationship also matter. Longer waits go with fewer wins, an observational association that is sensitive to how the final order status is recorded. Choosing each line’s price by its win probability, within historical price limits, raises expected profit by about 14% (95% CI 9–19%; about 12% against the model’s own forecast at historical prices). Equilibrium bidding formulas do not do better. Adding a capacity shadow price to the quote adds nothing beyond a flat price increase, but using the same signal to decide which quotation is priced first raises SLA-adjusted net profit by 1.9–6.6 points over that placebo in simulation and cuts late responses to 32–36%.', '')],
 [('Practical meaning. ', 'b'), ('Price is the lever for margin; processing order is the lever for capacity, and the two must be managed together. The thesis delivers a three-step check for equilibrium pricing models, a calibrated win-probability pricing frame with safe limits, a priority filter at intake, and a three-arm A/B test design. All figures are model-based estimates on anonymised historical data; simulation results are not observations.', '')],
]
tplab = copy.deepcopy(ab)
after(ab, *[clone_para(tplab, s) for s in AB])
ab.getparent().remove(ab)

# Chuong 1
replace(find('Đọc dòng cuối của bảng: khi chuyển từ nhóm'), 'Nói cách khác, biến động của kết quả lớn gấp khoảng 60 lần biến động của biến quyết định.', 'Nói cách khác, kết quả thắng thua thay đổi mạnh theo cạnh tranh trong khi biến quyết định – mức giá – gần như đứng yên.')
p = find('Luận văn kế thừa trực tiếp từ công trình nghiên cứu độc lập')
cl = chars(p); s = ''.join(c for c, _ in cl); i = s.find('ở mức độ mô tả và dự báo.') + len('ở mức độ mô tả và dự báo')
hl = mk_rpr(cl[0][1], 'h')
cl = cl[:i] + [(c, hl) for c in ' [CẦN BỔ SUNG TRÍCH DẪN công trình trước: tên, năm, loại hình – và thêm vào Tài liệu tham khảo]'] + cl[i:]
write_chars(p, cl)
replace(find('Cần nêu rõ một giới hạn chung của cả ba bài toán'), 'không phải bằng kiểm định giả thuyết đã đăng ký trước', 'không phải bằng kiểm định giả thuyết được phát biểu trước khi xem kết quả')
replace(find('Ba giới hạn sau được khai báo ngay từ đầu'), 'Ba giới hạn sau', 'Năm giới hạn sau')
p = find('Thứ tư, dữ liệu liên kết đa phân hệ')
set_segs(p, [('Thứ tư, các trường bổ sung từ CRM và Sourcing có ít thông tin độc lập. ', 'b'), ('Ngoài các trường ERP, bộ dữ liệu có hai trường bổ sung – số đối thủ của cơ hội (Effective_Competitors_N, từ CRM) và cận trên giá dự trữ cấp dòng hàng (Market_Reserve_Bound, từ Sourcing) – cùng một chỉ số do luận văn dẫn xuất từ hai trường ERP là chỉ số nhạy cảm cam kết thời gian. Số đối thủ trùng hoàn toàn với tầng cường độ cạnh tranh ở hai tầng dưới (2 và 3) và chỉ tách thành 4 hoặc 5 ở tầng cao; cận dự trữ xấp xỉ 1,99 lần giá vốn, gần như không đổi giữa các nhóm vật liệu. Vì vậy các kết quả dựa trên hai trường này (đặc tả Nash C, kiểm định H1 với số đối thủ thực tế) được đọc như kiểm tra tính nhất quán, không như bằng chứng độc lập. Biến kết quả là trạng thái thắng/thua theo trạng thái đơn hàng cuối kỳ. Định nghĩa từng trường ở Mục 3.1.', '')])
after(p, clone_para(p, [('Thứ năm, giả định về giá mục tiêu. ', 'b'), ('Biến giá của mô hình xác suất thắng là tỷ số giữa giá mục tiêu của khách hàng và giá chào. Luận văn giả định giá mục tiêu có sẵn tại thời điểm chào giá – khách hàng nêu trong yêu cầu báo giá, hoặc bộ phận Sales ghi nhận trước khi khâu Pricing định giá. Nếu giá mục tiêu chỉ được ghi nhận sau khi có kết quả, biến này chứa thông tin tương lai và cả BT2 lẫn BT3 phải được ước lượng lại; đây là điều kiện cần xác nhận với doanh nghiệp trước khi triển khai.', '')]))

# Chuong 2
replace(find('Chương này tổng quan nền tảng lý thuyết theo hai nhánh'), 'và mục 2.4 định vị nghiên cứu đồng thời phát biểu chính xác khoảng trống.', 'mục 2.4 định vị nghiên cứu đồng thời phát biểu chính xác khoảng trống, và mục 2.5 điểm qua các nghiên cứu ứng dụng gần đây mà luận văn kế thừa.')
replace(find('Với BT3, hai nhánh lý thuyết định giá cân bằng'), 'Theo hiểu biết của tác giả, chưa có công trình nào', 'Trong phạm vi tài liệu tác giả đã khảo sát, chưa thấy công trình nào')
last24 = find('Cần phát biểu thận trọng về kỳ vọng.')
h24 = find('2.4. Định vị nghiên cứu và phát biểu khoảng trống', exact=True)
h25 = copy.deepcopy(h24)
for e in h25.findall(q('bookmarkStart')) + h25.findall(q('bookmarkEnd')): h25.remove(e)
for a in list(h25.attrib):
    if 'paraId' in a or 'textId' in a: del h25.attrib[a]
set_segs(h25, [('2.5. Các nghiên cứu ứng dụng gần đây và điểm luận văn kế thừa', '')])
S25 = [
 [('Ngoài các công trình kinh điển ở Mục 2.1–2.2, một số nghiên cứu ứng dụng gần đây tiếp cận đúng các câu hỏi của luận văn từ phía thực hành. Mục này điểm qua chúng theo ba nhóm và chỉ ra luận văn kế thừa điều gì.', '')],
 [('Định giá theo yêu cầu trong B2B. ', 'b'), ('Agrawal và Ferguson (2007) xây dựng hai mô hình phản hồi giá thầu (bid-response) từ dữ liệu các lần chào giá trong quá khứ của chính doanh nghiệp, so sánh chúng trên một bộ dữ liệu ngành và ước tính mức tăng lợi nhuận kỳ vọng khi định giá theo mô hình. Phillips (2021) dành một chương cho định giá theo yêu cầu (customized pricing) – tình huống mỗi khách hàng nhận một báo giá riêng, tương tự quy trình RFQ của luận văn. BT2 và khung CBPO ở BT3 vận hành hóa trực tiếp hướng tiếp cận này, đồng thời bổ sung yêu cầu hiệu chuẩn xác suất và kiểm chứng giả dược.', '')],
 [('Từ dự báo đến quyết định. ', 'b'), ('Bertsimas và Kallus (2020) đề xuất khung đi từ phân tích dự báo sang phân tích đề xuất (prescriptive analytics), dùng dữ liệu để chọn trực tiếp quyết định thay vì chỉ dự báo. Elmachtoub và Grigas (2022) chỉ ra rằng huấn luyện mô hình dự báo mà không tính tới bài toán tối ưu phía sau có thể dẫn tới quyết định kém, và đề xuất hàm mất mát SPO+ gắn dự báo với sai số của quyết định. Smith và Winkler (2006) cảnh báo một hệ quả khác của việc tối ưu trên ước lượng: phương án được chọn vì có giá trị ước lượng cao nhất thường cho giá trị thực thấp hơn ước lượng (“lời nguyền của bộ tối ưu”). Luận văn đi theo cách dự báo rồi tối ưu truyền thống, nhưng kiểm tra trực tiếp rủi ro này bằng cách đánh giá lại chính sách dưới các bộ hệ số rút ngẫu nhiên (Mục 4.3.4).', '')],
 [('Dự báo thời gian xử lý và kiểm chứng. ', 'b'), ('Trong lĩnh vực giám sát quy trình nghiệp vụ, Verenich và cộng sự (2019) tổng quan và so sánh có hệ thống các phương pháp dự báo thời gian còn lại của một hồ sơ đang xử lý trên nhiều bộ dữ liệu thực; BT1 thuộc cùng họ bài toán nhưng nhấn mạnh chẩn đoán nguồn gốc biến động theo khâu hơn là độ chính xác dự báo. Về suy luận, Cameron và Miller (2015) là hướng dẫn chuẩn cho sai số chuẩn cụm, cơ sở cho kiểm định H1 theo cụm hồ sơ; Kohavi, Tang và Xu (2020) hệ thống hóa thực hành thử nghiệm A/B có kiểm soát, trong đó có các chỉ tiêu bảo vệ (guardrail metrics) mà Mục 3.6 áp dụng cho tỷ lệ thắng.', '')],
 [('Điểm chung của các nghiên cứu trên là chúng giải riêng từng phần: định giá, dự báo thời gian, hoặc thiết kế thực nghiệm. Luận văn nối ba phần vào cùng một chuỗi trên cùng một bộ dữ liệu, và đặt kỷ luật kiểm chứng – giả dược, tách tập theo cụm, khoảng tin cậy – ở mọi bước nối.', '')],
]
after(last24, h25, *[clone_para(last24, s) for s in S25])

# Chuong 3
replace(find('Hướng thứ nhất – so sánh mức biến động tương đối'), 'bằng phương pháp bootstrap với 2.000 lần lấy mẫu lại.', 'bằng phương pháp bootstrap (Efron, 1979) với 2.000 lần lấy mẫu lại.')
p = find('Hướng thứ ba – phân rã phương sai của thời gian tổng')
replace(p, 'phân rã phương sai của thời gian tổng.', 'phân rã phương sai của tổng thời gian bốn khâu.')
replace(p, 'vào phương sai thời gian tổng,', 'vào phương sai của tổng thời gian bốn khâu (thời gian xử lý ghi nhận TAT còn gồm thời gian chuyển giao giữa các khâu nên không trùng hoàn toàn với tổng này),')
replace(find('Khung diễn giải được đăng ký trước khi xem kết quả'), 'được đăng ký trước khi xem kết quả', 'được xác định trước khi xem kết quả')
replace(find('Bảng 3.3: Khung diễn giải đăng ký trước'), 'đăng ký trước', 'xác định trước')
replace(find('Mô hình chính là hồi quy logistic, vì hệ số'), 'Một mô hình cây tăng cường gradient', 'Một mô hình cây tăng cường gradient (XGBoost; Chen & Guestrin, 2016)')
p = find('Vì đầu ra của BT2 được nhân với biên lợi nhuận')
cl = chars(p); s = ''.join(c for c, _ in cl)
write_chars(p, cl + [(c, cl[-1][1]) for c in ' Yêu cầu này đặc biệt quan trọng vì các phương pháp học máy khác nhau cho mức hiệu chuẩn rất khác nhau (Niculescu-Mizil & Caruana, 2005).'])
replace(find('Hệ quả kiểm định được của H1'), 'với sai số chuẩn cụm theo hồ sơ.', 'với sai số chuẩn cụm theo hồ sơ (Cameron & Miller, 2015).')
replace(find('Phân tầng và chỉ tiêu bảo vệ.'), 'với biên không thua kém được đăng ký trước.', 'với biên không thua kém được đăng ký trước khi chạy – chỉ tiêu bảo vệ (guardrail metric) theo cách hiểu của Kohavi, Tang và Xu (2020).')
replace(find('Hai yêu cầu thiết kế được đăng ký trước.'), 'Hai yêu cầu thiết kế được đăng ký trước.', 'Hai yêu cầu thiết kế cần được đăng ký trước khi chạy.')

# Chuong 4 – BT1
p = find('Ba quan sát từ Bảng 4.3.')
cl = chars(p)
write_chars(p, cl + [(c, cl[-1][1]) for c in ' Cũng cần giải thích một điểm dễ gây thắc mắc: độ sâu hàng đợi Pricing có hệ số dương ở cả ba khâu diễn ra trước Pricing (Bảng A.1). Vì hàng đợi được đo tại thời điểm tiếp nhận, biến này nên được hiểu là chỉ báo tải chung của cả hệ thống lúc hồ sơ vào, không phải tác động trực tiếp của hàng đợi Pricing lên các khâu trước.'])
p = find('Đối chiếu hai đường tính thời gian tổng.')
cl = chars(p)
write_chars(p, cl + [(c, cl[-1][1]) for c in ' Về mặt ứng dụng, giá trị của BT1 cũng không nằm ở biến TAT dự báo chuyển sang BT2: biến này là tổ hợp tuyến tính của năm biến lúc tiếp nhận, trong đó hai biến đã có mặt trực tiếp trong BT2, nên đóng góp riêng của nó nhỏ (Mục 4.2.1). Giá trị thực tiễn của BT1 là chỉ ra đòn bẩy vận hành cụ thể – số lần làm rõ bản vẽ – yếu tố duy nhất có thể giảm khối lượng việc thay vì chỉ sắp xếp lại thời gian chờ.'])
p = find('Phân rã phương sai của thời gian tổng cho kết quả')
replace(p, 'Phân rã phương sai của thời gian tổng', 'Phân rã phương sai của tổng thời gian bốn khâu')
replace(p, 'Gần một nửa biến thiên của thời gian tổng', 'Gần một nửa biến thiên của tổng thời gian bốn khâu')
cl = chars(p)
write_chars(p, cl + [(c, cl[-1][1]) for c in ' Phân rã này tính trên tổng bốn khâu (phương sai 6,12 ngày²), không trên thời gian xử lý ghi nhận TAT (phương sai 7,27 ngày²): TAT còn gồm thời gian chuyển giao giữa các khâu, chênh với tổng bốn khâu không quá 1 ngày ở 1.478/1.500 hồ sơ nhưng lên tới 13,6 ngày ở một số ít hồ sơ.'])
replace(find('Hình 4.3: (A) Ma trận tương quan'), 'phân rã phương sai thời gian tổng', 'phân rã phương sai tổng thời gian bốn khâu')
p = find('Ma trận tương quan làm rõ cấu trúc đó.')
set_segs(p, [('Ma trận tương quan làm rõ cấu trúc đó. WBS và SC tương quan chặt (0,653); Sales tương quan vừa với WBS (0,444) và SC (0,453). Riêng Sales và Pricing có tương quan gần bằng không (−0,037), nhưng con số này không có nghĩa hai khâu độc lập. Tách thời gian mỗi khâu (trên 1.455 hồ sơ đủ dữ liệu) thành phần do năm biến lúc tiếp nhận giải thích và phần còn lại cho thấy hai lực ngược chiều triệt tiêu nhau: phần được giải thích của hai khâu tương quan 0,994, vì cùng tăng theo số cấp phê duyệt, số lần làm rõ bản vẽ và độ sâu hàng đợi; còn phần còn lại tương quan −0,58. Pricing cũng tương quan âm ở phần còn lại với WBS (−0,33) và SC (−0,28). Nói cách khác, sau khi tính đến độ phức tạp của hồ sơ, hồ sơ nào đã chậm ở các khâu trước thì khâu Pricing được làm nhanh hơn – phù hợp với việc đội định giá rút ngắn thời gian của mình để giữ hạn cam kết. Khả năng thứ hai là một phần quan hệ âm này sinh ra từ bước tiêm nhiễu khi ẩn danh dữ liệu; luận văn không phân định được hai khả năng.', '')])
replace(find('4.1.5. Diễn giải theo khung đăng ký trước', exact=False), 'khung đăng ký trước', 'khung xác định trước')
replace(find('Đối chiếu với Bảng 3.3, kết quả rơi vào'), 'kết quả rơi vào ba trong bốn tình huống đã đăng ký.', 'kết quả rơi rõ ràng vào hai tình huống đã nêu trước; tình huống thứ tư chỉ khớp ở bề mặt và cần được đọc lại.')
p = find('Hai khâu gần như không tương quan – tình huống thứ tư')
set_segs(p, [('Hai khâu gần như không tương quan – tình huống thứ tư chỉ đúng ở bề mặt. ', 'b'), ('Tương quan biên của Sales và Pricing gần bằng không, nhưng như phân tích trên cho thấy, đó là tổng của một yếu tố chung rất mạnh và một quan hệ bù trừ âm, chứ không phải hai khâu vận hành độc lập. Khung diễn giải ở Bảng 3.3 vì vậy không được áp dụng máy móc cho cặp này. Cơ sở để mô hình hóa khâu Pricing như một hệ hàng đợi riêng trong mô phỏng Mục 4.4 là việc Pricing là nút thắt về thời gian tuyệt đối và có hàng chờ riêng được đo (độ sâu hàng đợi), không phải tương quan gần bằng không.', '')])

# BT2
replace(find('Phát hiện quan trọng. Không chỉ nhóm giá'), 'dấu kỳ vọng đã đăng ký ở Bảng 3.4', 'dấu kỳ vọng đã nêu trước ở Bảng 3.4')

# BT3
p = find('Toàn bộ đánh giá trong mục này thực hiện trên tập kiểm tra')
replace(p, 'Lợi nhuận được tính theo đơn vị dòng hàng, không nhân số lượng đặt hàng.', 'Lợi nhuận được tính theo đơn vị dòng hàng, không nhân số lượng đặt hàng. Lựa chọn này không làm thay đổi mức giá khuyến nghị: hàm mục tiêu tách rời theo từng dòng hàng nên giá tối ưu của mỗi dòng không phụ thuộc số lượng; số lượng chỉ thay đổi tổng lợi nhuận khi cộng gộp. Kết quả cộng gộp có trọng số số lượng được báo cáo ở cuối Mục 4.3.4.')
p = find('CBPO Realistic. Tối ưu giá theo xác suất thắng')
pc1 = clone_para(p, [('Độ bất định của các ước lượng. ', 'b'), ('Các uplift trong Bảng 4.13 là ước lượng điểm trên 295 hồ sơ kiểm tra. Lấy mẫu lại có hoàn lại theo hồ sơ 2.000 lần (bootstrap theo cụm) cho khoảng tin cậy 95% của uplift CBPO Realistic là [9,05%; 18,99%] và của Nash C dạng kẹp là [5,53%; 15,48%]. Khi kết hợp thêm bất định của hệ số BT2 – mỗi lần lặp rút lại bộ hệ số từ phân phối chuẩn nhiều chiều với ma trận hiệp phương sai ước lượng – khoảng tin cậy của CBPO mở rộng nhẹ thành [8,20%; 19,36%]. Hai kiểm tra bổ sung giúp đọc con số +13,91% thận trọng hơn. Thứ nhất, so với lợi nhuận kỳ vọng của chính mô hình tại giá lịch sử – thay vì lợi nhuận thực nhận – uplift là +11,74% [10,64%; 12,97%]; phần chênh khoảng 2 điểm chính là độ lạc quan +1,94% của mô hình. Thứ hai, vì giá được tối ưu và đánh giá bằng cùng một mô hình, kết quả có thể bị thổi phồng theo hiện tượng “lời nguyền của bộ tối ưu” (Smith & Winkler, 2006); giữ nguyên giá đã tối ưu nhưng đánh giá lại dưới 2.000 bộ hệ số rút ngẫu nhiên cho uplift trung bình +13,81%, chỉ thấp hơn 0,10 điểm, nên mức thổi phồng do sai số ước lượng là nhỏ.', '')])
pc2 = clone_para(p, [('Trọng số theo số lượng đặt hàng. ', 'b'), ('Khi cộng gộp lợi nhuận có nhân số lượng đặt hàng của từng dòng, uplift điểm của CBPO là +8,50% nhưng khoảng tin cậy rất rộng [−5,48%; 28,08%], vì số lượng phân bố rất lệch (trung vị 50, phân vị 90 bằng 5.000) và một số ít dòng số lượng lớn chi phối tổng. So với lợi nhuận kỳ vọng có trọng số của mô hình tại giá lịch sử, uplift là +12,83%; khoảng chênh đến từ việc tại giá lịch sử, mô hình dự báo lợi nhuận có trọng số thấp hơn thực nhận khoảng 3,8%, tức mô hình hiệu chuẩn kém hơn ở các dòng số lượng lớn. Luận văn vì vậy giữ đơn vị dòng hàng làm chỉ tiêu chính, và khuyến nghị thực nghiệm ở Mục 4.6 theo dõi lợi nhuận thực có nhân số lượng như một chỉ tiêu bổ sung.', '')])
after(p, pc1, pc2)
p = find('Kết luận kiểm định H1. Hệ quả so sánh tĩnh')
cl = chars(p)
write_chars(p, cl + [(c, cl[-1][1]) for c in ' Bootstrap theo hồ sơ cho chênh lệch giữa Nash C dạng kẹp và CBPO là −3,46 điểm phần trăm, khoảng tin cậy 95% [−4,30; −2,72], nằm hoàn toàn dưới số không: phần lợi nhuận của H1 bị bác bỏ có ý nghĩa thống kê.'])
p = find('Phiên bản có trọng số nhạy cảm cam kết cho kết quả cùng dạng')
cl = chars(p)
write_chars(p, cl + [(c, cl[-1][1]) for c in ' Bootstrap theo hồ sơ cho khoảng tin cậy 95% của chênh lệch giữa chính sách động và giả dược là [−0,27; −0,11] điểm phần trăm (bản λ(Q)) và [−0,33; −0,14] (bản λ(Q)·U); cả hai nằm hoàn toàn dưới số không, và không lần lặp nào cho chính sách động vượt giả dược.'])
replace(find('Kết luận kiểm định trên dữ liệu tĩnh: hệ quả của H2'), 'hàm mục tiêu hai chiều đã đăng ký ở mục 3.6', 'hàm mục tiêu hai chiều đã nêu ở mục 3.6')

# Mo phong
p = find('Mục 4.3.6 đã chỉ ra giới hạn cấu trúc của đánh giá tĩnh')
cl = chars(p)
write_chars(p, cl + [(c, cl[-1][1]) for c in ' Mức chi phí vi phạm chuẩn trong mục này là π_SLA = 1,0 lần biên lợi nhuận mỗi dòng hàng, cao hơn mức 0,5 lần dùng ở đánh giá tĩnh (Mục 4.3.3). Đánh giá tĩnh chọn mức thận trọng để không phóng đại giá bóng khi cộng vào giá chào; mô phỏng chọn 1,0 làm điểm giữa của dải quét. Cả hai mục đều quét toàn dải (Bảng 4.15 từ 0,25 đến 5,3 lần; Bảng 4.20 từ 0,5 đến 5 lần) và kết luận không phụ thuộc mức chuẩn được chọn.'])

# Bang 4.21
replace(find('Không đồng nhất; Sales biến động tương đối cao nhất', in_table=True), '47,4% phương sai tổng là hiệp phương sai; Pricing độc lập với Sales.', '47,4% phương sai tổng bốn khâu là hiệp phương sai; Sales và Pricing cùng chịu độ phức tạp hồ sơ nhưng bù trừ nhau sau khi kiểm soát.')
replace(find('AUC ngoài mẫu 0,781; giá, năng lực NCC', in_table=True), 'chưa nhận dạng nhân quả', 'chưa nhận dạng nhân quả; nhạy với cách chốt trạng thái đơn hàng')
replace(find('Trả lời được (liên hệ có điều kiện)', in_table=True), 'Trả lời được (liên hệ có điều kiện)', 'Trả lời được (liên hệ có điều kiện, nhạy với nhãn)')
replace(find('Lịch sử: b = −0,0033 (cost-plus).', in_table=True), '< CBPO', '< CBPO; C − CBPO = −3,46 pp [−4,30; −2,72]')
replace(find('Giả dược: λ(Q) −0,18 pp; λ(Q)·U −0,23 pp', in_table=True), 'λ(Q) −0,18 pp;', 'λ(Q) −0,18 pp [−0,27; −0,11];')
replace(find('+13,91% kỳ vọng, bền vững qua mọi độ nhạy', in_table=True), '+13,91% kỳ vọng,', '+13,91% kỳ vọng [9,05; 18,99]; +11,74% so với kỳ vọng mô hình;')
replace(find('Các kết quả không rời rạc mà khớp vào nhau.'), 'BT1 cho thấy hàng đợi Pricing vận hành độc lập với đầu chuỗi và là nút thắt thời gian;', 'BT1 cho thấy Pricing là nút thắt thời gian có hàng chờ riêng, và thời gian của nó bị nén lại khi các khâu trước chậm;')
p = find('Thiết kế hai nhánh phát hiện được uplift +14%')
cl = chars(p)
write_chars(p, cl + [(c, cl[-1][1]) for c in ' Nếu doanh nghiệp muốn dùng lợi nhuận có nhân số lượng làm chỉ tiêu chính, phương sai lớn hơn nhiều do số lượng phân bố lệch (Mục 4.3.4), nên cỡ mẫu trên cần được tính lại với độ lệch chuẩn của chỉ tiêu đó.'])

# Chuong 5
replace(find('Pricing độc lập với Sales (r = −0,037);', in_table=True), 'Pricing độc lập với Sales (r = −0,037);', 'Pricing là nút thắt có hàng chờ riêng; phần dư Sales–Pricing −0,58;')
replace(find('Pricing gần như không tương quan với Sales (r = −0,037)', in_table=True), 'Pricing gần như không tương quan với Sales (r = −0,037), trong khi WBS–SC tương quan 0,653', 'Pricing là nút thắt về thời gian tuyệt đối và có hàng chờ riêng; tương quan biên với Sales gần 0 (−0,037) nhưng phần dư âm (−0,58)')
replace(find('Hàng đợi Pricing được quyết định bởi tồn đọng của chính nó', in_table=True), 'Hàng đợi Pricing được quyết định bởi tồn đọng của chính nó; nó là một nút thắt riêng có thể điều phối', 'Pricing là một nút thắt riêng có thể điều phối; thời gian của nó co giãn theo áp lực hạn chót')
p = find('Nội sinh và cách chốt biến kết quả.')
cl = chars(p)
write_chars(p, cl + [(c, cl[-1][1]) for c in ' Chỉ số nhạy cảm cam kết U được dẫn xuất hoàn toàn từ hai trường ERP nên chỉ dùng làm trọng số chi phí. Cuối cùng, biến giá của BT2 dựa trên giá mục tiêu của khách hàng; kết luận của BT2 và BT3 chỉ đứng vững nếu giá mục tiêu có sẵn tại thời điểm chào giá (Mục 1.6).'])
p = find('Đặc tả A đảo dấu khi N tại tầng thấp vượt')
cl = chars(p)
write_chars(p, cl + [(c, cl[-1][1]) for c in ' Uplift của CBPO tính theo đơn vị dòng hàng; khi nhân số lượng đặt hàng, ước lượng điểm còn +8,50% với khoảng tin cậy chứa số không (Mục 4.3.4).'])
replace(find('Đóng góp 1 – Phân rã biến động thời gian xử lý theo khâu.', contains='47,4%'), '47,4% phương sai thời gian tổng là hiệp phương sai; Pricing vận hành độc lập với đầu chuỗi;', '47,4% phương sai của tổng thời gian bốn khâu là hiệp phương sai; tương quan gần bằng không giữa Sales và Pricing được tách thành một yếu tố chung mạnh và một quan hệ bù trừ âm;')
replace(find('Đóng góp 3 – Khung định giá theo xác suất thắng', contains='+13,91%'), 'Uplift kỳ vọng +13,91%,', 'Uplift kỳ vọng +13,91% (khoảng tin cậy 95% [9,05%; 18,99%]; +11,74% so với kỳ vọng của chính mô hình),')
replace(find('Đóng góp 5 – Giá bóng đúng vị trí', contains='Theo hiểu biết'), 'Theo hiểu biết của tác giả, đây là lần đầu giá bóng', 'Trong phạm vi tài liệu đã khảo sát (Mục 2.4 và 2.5), tác giả chưa thấy công trình nào trong đó giá bóng')

# Chuong 6
p = find('Về BT1. Biến động thời gian xử lý phân bố')
replace(p, '47,4% phương sai của thời gian tổng là hiệp phương sai', '47,4% phương sai của tổng thời gian bốn khâu là hiệp phương sai')
replace(p, 'Pricing, dù là nút thắt về thời gian tuyệt đối, vận hành gần như độc lập với đầu chuỗi (r = −0,037).', 'Pricing là nút thắt về thời gian tuyệt đối; tương quan gần bằng không giữa Pricing và Sales che giấu một yếu tố chung mạnh và một quan hệ bù trừ âm (phần dư −0,58): khi các khâu trước chậm, Pricing được làm nhanh hơn.')
cl = chars(p)
write_chars(p, cl + [(c, cl[-1][1]) for c in ' Giá trị thực tiễn của BT1 là đòn bẩy làm rõ bản vẽ (khoảng 0,6 ngày mỗi lần tại Pricing), không phải độ chính xác dự báo.'])
p = find('Về BT2. Xác suất thắng được dự báo')
cl = chars(p)
write_chars(p, cl + [(c, cl[-1][1]) for c in ' Kết luận về hàng đợi và thời gian phản hồi nhạy với cách chốt biến kết quả: trên trạng thái đơn hàng trước đối soát (2,3% dòng hàng khác nhãn, tập trung ở hồ sơ có hàng đợi sâu), hai hệ số này không có ý nghĩa ở mức 5%.'])
p = find('Về BT3. H1 bị bác bỏ')
replace(p, 'vẫn thấp hơn best-response CBPO.', 'vẫn thấp hơn best-response CBPO (−3,46 điểm phần trăm, khoảng tin cậy 95% [−4,30; −2,72]).')
replace(p, '(giả dược −0,18 và −0,23 điểm phần trăm)', '(giả dược −0,18 và −0,23 điểm phần trăm, khoảng tin cậy 95% đều nằm dưới số không)')
replace(p, 'uplift kỳ vọng +13,91%.', 'uplift kỳ vọng +13,91% (khoảng tin cậy 95% [9,05%; 18,99%]).')
h62 = find('6.2. Hai khung ứng dụng cấu thành đóng góp thực chất', exact=True)
replace(h62, '6.2. Hai khung ứng dụng cấu thành đóng góp thực chất', '6.2. Hai khung ứng dụng rút ra từ các đóng góp')
tplb = find('Chi phí lớn nhất của nghiên cứu cân bằng')
after(h62, clone_para(tplb, [('Năm đóng góp ở Mục 5.6 được gói thành bốn công cụ doanh nghiệp dùng được: cổng ba bước kiểm tra mô hình cân bằng và khung định giá xác suất thắng hiệu chuẩn, trình bày ở mục này; bộ lọc phân luồng theo giá bóng tại pha Sales-WBS và thiết kế thực nghiệm A/B ba nhánh, trình bày ở Mục 6.3 và Mục 4.6.', '')]))
p = find('Cần phát biểu đúng mức về con số +13,91%')
cl = chars(p)
write_chars(p, cl + [(c, cl[-1][1]) for c in ' Khoảng tin cậy 95% theo hồ sơ là [9,05%; 18,99%], và so với kỳ vọng của chính mô hình tại giá lịch sử, uplift là +11,74%.'])

# Tai lieu tham khao
REFS = {
 'Che, Y.-K. (1993)': ('before', 'Agrawal, V., & Ferguson, M. E. (2007). Bid-response models for customized pricing. Journal of Revenue and Pricing Management, 6(3), 212–228.'),
 'Nash, J. F. (1950)': ('after', ['Phillips, R. L. (2021). Pricing and revenue optimization (2nd ed.). Stanford Business Books.', 'Smith, J. E., & Winkler, R. L. (2006). The optimizer’s curse: Skepticism and postdecision surprise in decision analysis. Management Science, 52(3), 311–322.']),
 'Brown, M. B., & Forsythe': ('after', ['Cameron, A. C., & Miller, D. L. (2015). A practitioner’s guide to cluster-robust inference. Journal of Human Resources, 50(2), 317–372.']),
 'Jarque, C. M., & Bera': ('after', ['Kohavi, R., Tang, D., & Xu, Y. (2020). Trustworthy online controlled experiments: A practical guide to A/B testing. Cambridge University Press.']),
 'Brent, R. P. (1973)': ('before', 'Bertsimas, D., & Kallus, N. (2020). From predictive to prescriptive analytics. Management Science, 66(3), 1025–1044.'),
 'Chen, T., & Guestrin': ('after', ['Elmachtoub, A. N., & Grigas, P. (2022). Smart “predict, then optimize”. Management Science, 68(1), 9–26.', 'Niculescu-Mizil, A., & Caruana, R. (2005). Predicting good probabilities with supervised learning. In Proceedings of the 22nd International Conference on Machine Learning (pp. 625–632). ACM.']),
 'Wirth, R., & Hipp': ('before', 'Verenich, I., Dumas, M., La Rosa, M., Maggi, F. M., & Teinemaa, I. (2019). Survey and cross-benchmark comparison of remaining time prediction methods in business process monitoring. ACM Transactions on Intelligent Systems and Technology, 10(4), Article 34.'),
}
for key, (pos, items) in REFS.items():
    rp = find(key)
    if pos == 'before':
        rp.addprevious(clone_para(rp, [(items, '')]))
    else:
        after(rp, *[clone_para(rp, [(it, '')]) for it in items])

# Phu luc A, B
pa = find('Hệ số hồi quy trên biến độc lập đã chuẩn hóa Z-score')
ha2 = find('A.2. Thí nghiệm thiên lệch của R²', exact=False)
ha1 = copy.deepcopy(ha2)
for e in ha1.findall(q('bookmarkStart')) + ha1.findall(q('bookmarkEnd')): ha1.remove(e)
for a in list(ha1.attrib):
    if 'paraId' in a or 'textId' in a: del ha1.attrib[a]
set_segs(ha1, [('A.1. Hệ số hồi quy chi tiết của các mô hình từng khâu', '')])
pa.addprevious(ha1)
p = find('Mọi hệ số đều có ý nghĩa ở mức 0,1%')
cl = chars(p)
write_chars(p, cl + [(c, cl[-1][1]) for c in ' Hệ số dương của độ sâu hàng đợi Pricing ở các khâu diễn ra trước Pricing phản ánh tải chung của hệ thống lúc tiếp nhận (Mục 4.1.3).'])

# Phu luc C
p = find('Toàn bộ kết quả trong luận văn được tái lập bằng bộ mã nguồn Python')
set_segs(p, [('Toàn bộ kết quả trong luận văn được tái lập bằng bộ mã nguồn Python công bố tại kho GitHub https://github.com/nguyenchuise/ISE_Thesis_LuanVan, thư mục MaNguon_Python. Thư mục gồm hai tệp dữ liệu nghiên cứu HeadView_Workload.csv (1.500 hồ sơ × 31 trường) và ItemView_Workload.csv (8.249 dòng hàng × 23 trường), tệp phụ ItemView_TrangThaiTruocDoiSoat.csv (chỉ phục vụ kiểm tra độ vững ở Mục 4.2.1), các tập lệnh ở Bảng C.1 và một notebook chạy trên Google Colab. Lệnh duy nhất: python run_all.py (khoảng 10–20 phút; python run_all.py --quick để chạy thử). Mỗi tập lệnh xuất kết quả dạng JSON; export_tables.py chuyển chúng thành bảng CSV và một tệp Excel, và make_sot.py sinh tệp tóm tắt số liệu chuẩn để đối chiếu mọi con số trong văn bản.', '')])
cap = find('Bảng C.1: Mười một tập lệnh')
replace(cap, 'Bảng C.1: Mười một tập lệnh chính thức tái lập kết quả', 'Bảng C.1: Các tập lệnh tái lập kết quả (thư mục MaNguon_Python)')
tbl = None
for t in body.iter(q('tbl')):
    if 'ch1_stats.py' in ''.join(x.text or '' for x in t.iter(q('t'))) and 'figs_ch1_ch3.py' in ''.join(x.text or '' for x in t.iter(q('t'))):
        tbl = t
assert tbl is not None
rows = tbl.findall(q('tr'))
ROWS = [
 ('ch1_stats.py', 'Số liệu nền Chương 1; mô tả bộ dữ liệu và các trường bổ sung', 'ch1_stats.json'),
 ('bt1_pertask.py', 'EDA từng khâu; kiểm định đồng nhất phương sai; bootstrap CV; phân rã phương sai; chẩn đoán phần dư', 'bt1_pertask.json'),
 ('bt1_models.py', 'So sánh bốn đặc tả; kiểm chứng chéo tổng và cộng dồn; hồi quy từng khâu; tương quan', 'bt1_models.json'),
 ('bt1_stage_decomp.py', 'Tách tương quan giữa các khâu thành phần chung và phần dư; chênh lệch TAT với tổng bốn khâu', 'bt1_stage_decomp.json'),
 ('metric_compare.py', 'Thí nghiệm thiên lệch R² và pseudo R²; AUC ngoài mẫu', 'metric_compare.json'),
 ('bt3_form2.py', 'Dẫn xuất và kiểm chứng điều kiện bậc nhất BT3', 'bt3_form.json'),
 ('ch4_bt12.py', 'TAT_pred ngoài lớp; logistic BT2; hiệu chuẩn; ablation; XGBoost; kiểm tra độ vững; Hình 4.1–4.4', 'ch4_bt12.json, bt2_scored.pkl, bt2_model.json'),
 ('ch4_bt3.py', 'Chính sách giá; Nash A, B, C; λ(Q), λ_U(Q); giả dược; H1 hai mặt; độ nhạy; cỡ mẫu A/B; Hình 4.5–4.7', 'ch4_bt3.json'),
 ('ch4_bt3_ci.py', 'Khoảng tin cậy bootstrap theo hồ sơ; bất định tham số; trọng số số lượng', 'ch4_bt3_ci.json'),
 ('ch4_sim.py & ch4_sim_figs.py', 'Mô phỏng liên kỳ; hiệu chỉnh C1/C2; 7 cơ chế; mặt phẳng chuyển pha; Hình 4.8–4.9', 'ch4_sim.json, ch4_sim_extra.json'),
 ('ch5_triage.py', 'Độ lớn giá bóng; quy tắc từ chối; ngưỡng hòa vốn π_SLA', 'ch5_triage.json'),
 ('ch4_icc_appx.py', 'ICC theo đại lượng; hệ số đầy đủ Phụ lục A', 'ch4_icc_appx.json'),
 ('figs_ch1_ch3.py', 'Hình 1.1, 1.2 (Hình 3.1 vẽ bằng Archify, lưu dạng tệp tĩnh)', 'FIG_1_1, FIG_1_2'),
 ('make_sot.py', 'Tệp tóm tắt số liệu chuẩn để đối chiếu văn bản', 'SoT_SoLieuChuan.md'),
 ('run_all.py & export_tables.py', 'Chạy tuần tự toàn bộ; xuất bảng CSV và Excel', 'outputs/'),
]
tplr = rows[1]
for r in rows[1:]: tbl.remove(r)
for vals in ROWS:
    nr = copy.deepcopy(tplr)
    for a in list(nr.attrib):
        if 'paraId' in a or 'textId' in a: del nr.attrib[a]
    for tc, v in zip(nr.findall(q('tc')), vals):
        pp = tc.find(q('p'))
        for a in list(pp.attrib):
            if 'paraId' in a or 'textId' in a: del pp.attrib[a]
        set_segs(pp, [(v, '')])
    tbl.append(nr)
p = find('Môi trường: Python 3.11')
set_segs(p, [('Môi trường: Python 3.11 (đã chạy lại trên Python 3.13 cho cùng kết quả), pandas, numpy, scipy, statsmodels, scikit-learn, xgboost 3.2, matplotlib; phiên bản ghim trong requirements.txt. Hạt giống ngẫu nhiên cố định bằng 42 cho mọi bước có yếu tố ngẫu nhiên; mô phỏng dùng hạt giống 1000 + chỉ số lần lặp và chuỗi số ngẫu nhiên chung cho mọi cơ chế. Số liệu mô hình học máy có thể lệch nhẹ giữa các phiên bản thư viện; kết luận định tính không thay đổi.', '')])

# ===========================================================================
# 2. HINH THUC
# ---------------------------------------------------------------------------
# C3: chuong bat dau trang moi
for title in ['CHƯƠNG 1. GIỚI THIỆU', 'CHƯƠNG 4. THỰC NGHIỆM VÀ KẾT QUẢ', 'CHƯƠNG 6. KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN']:
    hp = find(title, exact=True)
    ppr = hp.find(q('pPr'))
    if ppr.find(q('pageBreakBefore')) is None:
        e = etree.Element(q('pageBreakBefore'))
        st = ppr.find(q('pStyle'))
        (st.addnext(e) if st is not None else ppr.insert(0, e))

# C2: muc luc khong tu liet ke chinh no
hm = find('MỤC LỤC', exact=True)
hm.find(q('pPr')).find(q('pStyle')).set(q('val'), 'TieuDeKhongMucLuc')
sx = etree.fromstring(files['word/styles.xml'])
h1 = [s for s in sx.findall(q('style')) if s.get(q('styleId')) == 'Heading1'][0]
ns_ = copy.deepcopy(h1); ns_.set(q('styleId'), 'TieuDeKhongMucLuc')
ns_.find(q('name')).set(q('val'), 'Tieu de khong muc luc')
ppr_ = ns_.find(q('pPr'))
for e in ppr_.findall(q('outlineLvl')): ppr_.remove(e)
for e in ns_.findall(q('rsid')): ns_.remove(e)
ns_.insert(1, etree.Element(q('basedOn'))); ns_.find(q('basedOn')).set(q('val'), 'Normal')
h1.addnext(ns_)
files['word/styles.xml'] = etree.tostring(sx, xml_declaration=True, encoding='UTF-8', standalone=True)
for tp in allp():
    if pstyle(tp) == 'TOC1' and ptext(tp).startswith('MỤC LỤC'):
        tp.getparent().remove(tp)

# C4: ten bang dat tren bang
CAPRE = re.compile(r'^(Hình|Bảng) ([0-9A-C]+\.[0-9]+):')
moved = 0
for tb in list(body.iter(q('tbl'))):
    nxt = tb.getnext()
    if nxt is not None and nxt.tag == q('p') and CAPRE.match(ptext(nxt)) and ptext(nxt).startswith('Bảng'):
        tb.addprevious(nxt)
        ppr = nxt.find(q('pPr'))
        sp = ppr.find(q('spacing'))
        if sp is None:
            sp = etree.SubElement(ppr, q('spacing'))
        sp.set(q('before'), '200'); sp.set(q('after'), '80')
        if ppr.find(q('keepNext')) is None:
            ppr.insert(0, etree.Element(q('keepNext')))
        moved += 1
LOG.append(('captions moved', moved))

# C1: danh sach hinh / bang co so trang (PAGEREF toi bookmark tren tung chu thich)
caps = []
bid = 9000
for p in allp():
    t = ptext(p); m = CAPRE.match(t)
    if not m or pstyle(p).startswith('TOC') or any(a.tag == q('tc') for a in p.iterancestors()):
        continue
    name = '_LoF_%s_%s' % ('H' if m.group(1) == 'Hình' else 'B', m.group(2).replace('.', '_'))
    bs = etree.Element(q('bookmarkStart')); bs.set(q('id'), str(bid)); bs.set(q('name'), name)
    be = etree.Element(q('bookmarkEnd')); be.set(q('id'), str(bid)); bid += 1
    ppr = p.find(q('pPr'))
    (ppr.addnext(bs) if ppr is not None else p.insert(0, bs)); p.append(be)
    caps.append((m.group(1), t, name))
def lof_entry(tpl_toc, text, name):
    np_ = etree.Element(q('p'))
    ppr = etree.SubElement(np_, q('pPr'))
    st = etree.SubElement(ppr, q('pStyle')); st.set(q('val'), 'TOC1')
    tabs = etree.SubElement(ppr, q('tabs')); tb_ = etree.SubElement(tabs, q('tab'))
    tb_.set(q('val'), 'right'); tb_.set(q('leader'), 'dot'); tb_.set(q('pos'), '9062')
    ind = etree.SubElement(ppr, q('ind')); ind.set(q('left'), '1100'); ind.set(q('hanging'), '1100')
    def run(child=None, text=None, instr=None):
        r = etree.SubElement(np_, q('r'))
        if text is not None:
            t = etree.SubElement(r, q('t')); t.text = text; t.set('{http://www.w3.org/XML/1998/namespace}space', 'preserve')
        if child is not None:
            r.append(child)
        if instr is not None:
            it = etree.SubElement(r, q('instrText')); it.text = instr; it.set('{http://www.w3.org/XML/1998/namespace}space', 'preserve')
        return r
    run(text=text)
    run(child=etree.Element(q('tab')))
    fc = etree.Element(q('fldChar')); fc.set(q('fldCharType'), 'begin'); run(child=fc)
    run(instr=' PAGEREF %s \\h ' % name)
    fc = etree.Element(q('fldChar')); fc.set(q('fldCharType'), 'separate'); run(child=fc)
    run(text=str(LOFPAGES.get(name, '')))
    fc = etree.Element(q('fldChar')); fc.set(q('fldCharType'), 'end'); run(child=fc)
    return np_
for heading, kind in [('DANH SÁCH HÌNH', 'Hình'), ('DANH SÁCH BẢNG', 'Bảng')]:
    hp = find(heading, exact=True)
    nxt = hp.getnext()
    assert nxt.tag == q('tbl'), heading
    entries = [lof_entry(None, t, n) for k, t, n in caps if k == kind]
    after(hp, *entries)
    nxt.getparent().remove(nxt)
LOG.append(('LoF entries', len(caps)))

# cap nhat truong khi mo trong Word
st = etree.fromstring(files['word/settings.xml'])
if st.find(q('updateFields')) is None:
    uf = etree.Element(q('updateFields')); uf.set(q('val'), 'true')
    later = [c for c in st if c.tag in (q('hdrShapeDefaults'), q('footnotePr'), q('endnotePr'), q('compat'), q('docVars'), q('rsids'))]
    later[0].addprevious(uf)
files['word/settings.xml'] = etree.tostring(st, xml_declaration=True, encoding='UTF-8', standalone=True)

# C7: thay hinh matplotlib (giu chieu rong, cap nhat chieu cao)
FIGMAP = {'Hình 1.1': 'FIG_1_2_Markup_vs_WinRate.png', 'Hình 1.2': 'FIG_1_1_TAT_SLA_Bottleneck.png',
          'Hình 4.1': 'FIG_4_1_Stage_Variation.png', 'Hình 4.2': 'FIG_4_2_Residuals.png', 'Hình 4.3': 'FIG_4_3_Corr_Decomp.png',
          'Hình 4.4': 'FIG_4_4_Calibration_ROC.png', 'Hình 4.5': 'FIG_4_5_Policies.png', 'Hình 4.6': 'FIG_4_6_H1_Placebo.png',
          'Hình 4.7': 'FIG_4_7_Sensitivity.png', 'Hình 4.8': 'FIG_4_8_Simulation.png', 'Hình 4.9': 'FIG_4_9_Phase.png'}
rels = etree.fromstring(files['word/_rels/document.xml.rels'])
rmap = {r.get('Id'): r.get('Target') for r in rels}
nfig = 0
if FIGDIR != '-':
    for p in allp():
        t = ptext(p); m = CAPRE.match(t)
        if not m or m.group(1) != 'Hình' or pstyle(p).startswith('TOC'): continue
        key = 'Hình ' + m.group(2)
        if key not in FIGMAP: continue
        prev = p.getprevious(); k = 0
        while prev is not None and next(prev.iter(q('blip', A)), None) is None and k < 4:
            prev = prev.getprevious(); k += 1
        blip = next(prev.iter(q('blip', A)))
        tgt = 'word/' + rmap[blip.get(q('embed', R))]
        data = open(FIGDIR + '/' + FIGMAP[key], 'rb').read()
        w_, h_ = struct.unpack('>II', data[16:24])
        files[tgt] = data
        for tag, ns in (('extent', WP), ('ext', A)):
            for e in prev.iter(q(tag, ns)):
                if e.get('cx'):
                    e.set('cy', str(round(int(e.get('cx')) * h_ / w_)))
        nfig += 1
LOG.append(('figures replaced', nfig))

files['word/document.xml'] = etree.tostring(root, xml_declaration=True, encoding='UTF-8', standalone=True)
with zipfile.ZipFile(DST, 'w', zipfile.ZIP_DEFLATED) as z:
    for n in zin.namelist():
        z.writestr(n, files[n])
json.dump([c[2] for c in caps], open(DST + '.lofnames.json', 'w'))
for l in LOG[-5:]: print(l)
print('so thao tac:', len(LOG))
