import sys, zipfile, collections
from lxml import etree
sys.path.insert(0,'.')
from dx import PPR_ORDER
W='http://schemas.openxmlformats.org/wordprocessingml/2006/main'
RPR=['rStyle','rFonts','b','bCs','i','iCs','caps','smallCaps','strike','dstrike','outline','shadow','emboss','imprint','noProof','snapToGrid','vanish','webHidden','color','spacing','w','kern','position','sz','szCs','highlight','u','effect','bdr','shd','fitText','vertAlign','rtl','cs','em','lang','eastAsianLayout','specVanish','oMath']
SECT=['headerReference','footerReference','footnotePr','endnotePr','type','pgSz','pgMar','paperSrc','pgBorders','lnNumType','pgNumType','cols','formProt','vAlign','noEndnote','titlePg','textDirection','bidi','rtlGutter','docGrid','printerSettings','sectPrChange']
z=zipfile.ZipFile(sys.argv[1]); root=etree.fromstring(z.read('word/document.xml'))
bad=collections.Counter()
def chk(el, order, name):
    idx=[order.index(etree.QName(c).localname) for c in el if etree.QName(c).localname in order]
    if idx!=sorted(idx): bad[name]+=1
for e in root.iter('{%s}pPr'%W): chk(e,PPR_ORDER,'pPr')
for e in root.iter('{%s}rPr'%W):
    if e.getparent().tag=='{%s}pPr'%W: continue
    chk(e,RPR,'rPr')
for e in root.iter('{%s}sectPr'%W): chk(e,SECT,'sectPr')
ids=collections.Counter(b.get('{%s}id'%W) for b in root.iter('{%s}bookmarkStart'%W))
names=collections.Counter(b.get('{%s}name'%W) for b in root.iter('{%s}bookmarkStart'%W))
ends=collections.Counter(b.get('{%s}id'%W) for b in root.iter('{%s}bookmarkEnd'%W))
print('vi pham thu tu:', dict(bad) or 0)
print('bookmark trung id:', [k for k,v in ids.items() if v>1], '| trung ten:', [k for k,v in names.items() if v>1], '| thieu end:', set(ids)-set(ends))
print('sectPr:', len(list(root.iter('{%s}sectPr'%W))), '| fldChar begin/end:', len([f for f in root.iter('{%s}fldChar'%W) if f.get('{%s}fldCharType'%W)=='begin']), len([f for f in root.iter('{%s}fldChar'%W) if f.get('{%s}fldCharType'%W)=='end']))
