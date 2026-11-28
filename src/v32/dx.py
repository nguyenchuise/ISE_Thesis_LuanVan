# -*- coding: utf-8 -*-
"""Bo ham thao tac docx o muc ky tu (giu nguyen dinh dang run)."""
import copy, re
from lxml import etree

W = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
R = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'
XML_SPACE = '{http://www.w3.org/XML/1998/namespace}space'
OPAQUE = '￼'


def q(t, ns=W):
    return '{%s}%s' % (ns, t)


def ptext(p):
    return ''.join(t.text or '' for t in p.iter(q('t')))


def pstyle(p):
    s = p.find(q('pPr') + '/' + q('pStyle'))
    return s.get(q('val')) if s is not None else ''


def in_table(p):
    return any(a.tag == q('tc') for a in p.iterancestors())


SAFE_P_CHILDREN = {q('pPr'), q('r'), q('bookmarkStart'), q('bookmarkEnd'), q('proofErr')}


def chars(p):
    """Danh sach (ky tu, rPr, phan tu mo) cua cac run truc tiep trong doan."""
    bad = [c.tag for c in p if c.tag not in SAFE_P_CHILDREN]
    assert not bad, ('doan co phan tu khong ho tro', bad, ptext(p)[:60])
    res = []
    for r in p.findall(q('r')):
        rp = r.find(q('rPr'))
        for ch in r:
            if ch.tag == q('t'):
                for c in (ch.text or ''):
                    res.append((c, rp, None))
            elif ch.tag in (q('rPr'), q('lastRenderedPageBreak')):
                continue
            elif ch.tag == q('tab'):
                res.append(('\t', rp, None))
            elif ch.tag == q('br') and ch.get(q('type')) in (None, 'textWrapping'):
                res.append(('\n', rp, None))
            else:
                res.append((OPAQUE, rp, copy.deepcopy(ch)))
    return res


def rpr_key(rp):
    return etree.tostring(rp) if rp is not None else b''


def write_chars(p, cl):
    for r in p.findall(q('r')):
        p.remove(r)
    for pe in p.findall(q('proofErr')):
        p.remove(pe)
    ends = p.findall(q('bookmarkEnd'))
    anchor = ends[-1] if ends else None
    groups = []  # (text_or_elem, rPr)
    for c, rp, el in cl:
        if el is not None:
            groups.append((el, rp))
        elif groups and isinstance(groups[-1][0], list) and rpr_key(groups[-1][1]) == rpr_key(rp):
            groups[-1][0].append(c)
        else:
            groups.append(([c], rp))
    for g, rp in groups:
        r = etree.Element(q('r'))
        if rp is not None:
            r.append(copy.deepcopy(rp))
        if isinstance(g, list):
            for tok in re.split(r'([\t\n])', ''.join(g)):
                if tok == '\t':
                    etree.SubElement(r, q('tab'))
                elif tok == '\n':
                    etree.SubElement(r, q('br'))
                elif tok:
                    t = etree.SubElement(r, q('t'))
                    t.text = tok
                    t.set(XML_SPACE, 'preserve')
        else:
            r.append(g)
        if anchor is not None:
            anchor.addprevious(r)
        else:
            p.append(r)


def replace(p, old, new, count=1):
    cl = chars(p)
    s = ''.join(c for c, _, _ in cl)
    assert old in s, ('replace: khong thay', old[:70], s[:90])
    for _ in range(count):
        s = ''.join(c for c, _, _ in cl)
        i = s.find(old)
        if i < 0:
            break
        rp = cl[i][1] if i < len(cl) else (cl[-1][1] if cl else None)
        cl = cl[:i] + [(c, rp, None) for c in new] + cl[i + len(old):]
    write_chars(p, cl)


def regex_sub(p, pattern, func):
    """Thay the theo regex tren toan doan; ky tu moi mang rPr cua ky tu dau trong vung khop."""
    s = ptext(p)
    if not re.search(pattern, s):
        return []
    cl = chars(p)
    s = ''.join(c for c, _, _ in cl)
    changes = []
    for m in reversed(list(re.finditer(pattern, s))):
        new = func(m)
        if new == m.group(0):
            continue
        rp = cl[m.start()][1]
        cl = cl[:m.start()] + [(c, rp, None) for c in new] + cl[m.end():]
        changes.append((m.group(0), new))
    if changes:
        write_chars(p, cl)
    return changes


def mk_rpr(base, style):
    rp = copy.deepcopy(base) if base is not None else etree.Element(q('rPr'))
    for tag in ('b', 'bCs', 'i', 'iCs', 'highlight'):
        for e in rp.findall(q(tag)):
            rp.remove(e)

    def ins(tag):
        rp.insert(0, etree.Element(q(tag)))
    if 'i' in style:
        ins('iCs'); ins('i')
    if 'b' in style:
        ins('bCs'); ins('b')
    return rp if len(rp) else None


def base_rpr(p):
    r = p.find('.//' + q('r'))
    rp = r.find(q('rPr')) if r is not None else None
    if rp is None:
        return None
    rp = copy.deepcopy(rp)
    for tag in ('b', 'bCs', 'i', 'iCs', 'highlight', 'noProof'):
        for e in rp.findall(q(tag)):
            rp.remove(e)
    return rp


def norm_segs(segs):
    if isinstance(segs, str):
        return [(segs, '')]
    return segs


def set_segs(p, segs, base=None):
    if base is None:
        base = base_rpr(p)
    cl = []
    for text, st in norm_segs(segs):
        rp = mk_rpr(base, st)
        cl += [(c, rp, None) for c in text]
    write_chars(p, cl)


def strip_para(tpl):
    np_ = copy.deepcopy(tpl)
    for e in list(np_):
        if e.tag != q('pPr'):
            np_.remove(e)
    for a in list(np_.attrib):
        if 'paraId' in a or 'textId' in a:
            del np_.attrib[a]
    return np_


def clone_para(tpl, segs, base=None):
    if base is None:
        base = base_rpr(tpl)
    np_ = strip_para(tpl)
    set_segs(np_, segs, base)
    return np_


PPR_ORDER = ['pStyle', 'keepNext', 'keepLines', 'pageBreakBefore', 'framePr', 'widowControl', 'numPr',
             'suppressLineNumbers', 'pBdr', 'shd', 'tabs', 'suppressAutoHyphens', 'kinsoku', 'wordWrap',
             'overflowPunct', 'topLinePunct', 'autoSpaceDE', 'autoSpaceDN', 'bidi', 'adjustRightInd',
             'snapToGrid', 'spacing', 'ind', 'contextualSpacing', 'mirrorIndents', 'suppressOverlap', 'jc',
             'textDirection', 'textAlignment', 'textboxTightWrap', 'outlineLvl', 'divId', 'cnfStyle', 'rPr',
             'sectPr', 'pPrChange']


def ppr_insert(ppr, e):
    """Chen phan tu vao pPr dung thu tu schema."""
    k = PPR_ORDER.index(etree.QName(e).localname)
    for i, c in enumerate(ppr):
        name = etree.QName(c).localname
        if name in PPR_ORDER and PPR_ORDER.index(name) > k:
            c.addprevious(e)
            return e
    ppr.append(e)
    return e


def set_ppr_flag(p, tag, on=True):
    ppr = p.find(q('pPr'))
    if ppr is None:
        ppr = etree.Element(q('pPr'))
        p.insert(0, ppr)
    e = ppr.find(q(tag))
    if on and e is None:
        ppr_insert(ppr, etree.Element(q(tag)))
    elif not on and e is not None:
        ppr.remove(e)
