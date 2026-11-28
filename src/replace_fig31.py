"""Thay Hình 3.1 trong một bản .docx bất kỳ của luận văn bằng ảnh mới, giữ nguyên mọi nội dung khác.

Cách dùng (Windows, từ thư mục chứa script):
    python replace_fig31.py "G:\\My Drive\\...\\ChuThaiNguyen_LuanVan_v3.0.docx" FIG_3_1_Methodology_CRISPDM.png

Script:
  * tìm đoạn chú thích bắt đầu bằng "Hình 3.1" có ảnh nằm ngay phía trên (bỏ qua mục lục hình);
  * thêm ảnh mới vào gói docx và trỏ ảnh đó sang ảnh mới (ảnh cũ không bị xóa khỏi gói);
  * giữ nguyên chiều rộng, chỉnh chiều cao theo tỷ lệ ảnh mới để không bị méo;
  * thay phần chữ chú thích sau "Hình 3.1:" bằng CAPTION (bỏ qua nếu chạy với --keep-caption);
  * ghi ra tệp mới <tên>_Hinh31.docx cạnh tệp gốc; tệp gốc không bị sửa.
Sau khi mở trong Word: chuột phải vào Danh mục hình / Mục lục -> Update Field.
"""
import re
import shutil
import struct
import sys
import zipfile
from pathlib import Path

CAPTION = ("Khung phương pháp — trục 1 gồm sáu pha CRISP-DM cho BT1 và BT2, "
           "trục 2 tối ưu giá, kiểm định giả thuyết và đánh giá liên kỳ cho BT3")
NEW_MEDIA = "media/fig3_1_crispdm.png"
REL_TYPE_IMAGE = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/image"


def png_size(data: bytes):
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        sys.exit("Ảnh mới phải là PNG.")
    return struct.unpack(">II", data[16:24])


def para_text(p_xml: str) -> str:
    return "".join(re.findall(r"<w:t(?:\s[^>]*)?>([^<]*)</w:t>", p_xml))


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    keep_caption = "--keep-caption" in sys.argv
    if len(args) != 2:
        sys.exit(__doc__)
    src, img = Path(args[0]), Path(args[1])
    out = src.with_name(src.stem + "_Hinh31.docx")
    img_bytes = img.read_bytes()
    w, h = png_size(img_bytes)
    ratio = h / w

    with zipfile.ZipFile(src) as z:
        files = {n: z.read(n) for n in z.namelist()}
    doc = files["word/document.xml"].decode("utf-8")
    rels = files["word/_rels/document.xml.rels"].decode("utf-8")

    paras = list(re.finditer(r"<w:p[ >].*?</w:p>", doc, flags=re.S))
    target = None
    for i, m in enumerate(paras):
        if not para_text(m.group(0)).strip().startswith("Hình 3.1"):
            continue
        for j in (i - 1, i - 2):
            if j >= 0 and "<w:drawing>" in paras[j].group(0) and "a:blip" in paras[j].group(0):
                target = (paras[j], m)
                break
        if target:
            break
    if not target:
        sys.exit("Không tìm thấy ảnh ngay phía trên chú thích 'Hình 3.1'.")
    pic, cap = target

    rid_nums = [int(x) for x in re.findall(r'Id="rId(\d+)"', rels)]
    new_rid = f"rId{max(rid_nums) + 1}"
    rels = rels.replace("</Relationships>",
                        f'<Relationship Id="{new_rid}" Type="{REL_TYPE_IMAGE}" Target="{NEW_MEDIA}"/></Relationships>')

    pic_xml = pic.group(0)
    pic_xml = re.sub(r'(<a:blip\b[^>]*\br:embed=")[^"]+(")', rf"\g<1>{new_rid}\g<2>", pic_xml, count=1)

    def resize(m):
        cx = int(m.group(2))
        return f'{m.group(1)}cx="{cx}" cy="{round(cx * ratio)}"'
    pic_xml = re.sub(r'(<wp:extent )cx="(\d+)" cy="\d+"', resize, pic_xml, count=1)
    pic_xml = re.sub(r'(<a:ext )cx="(\d+)" cy="\d+"', resize, pic_xml, count=1)

    cap_xml = cap.group(0)
    if not keep_caption:
        texts = list(re.finditer(r"(<w:t(?:\s[^>]*)?>)([^<]*)(</w:t>)", cap_xml))
        acc, done, parts, last = "", False, [], 0
        for t in texts:
            parts.append(cap_xml[last:t.start()])
            val = t.group(2)
            if done:
                val = ""
            elif ":" in acc + val:
                k = val.find(":") if ":" in val else -1
                val = (val[:k + 1] if k >= 0 else val) + " " + CAPTION
                done = True
            acc += t.group(2)
            open_tag = t.group(1)
            if open_tag == "<w:t>":
                open_tag = '<w:t xml:space="preserve">'
            parts.append(open_tag + val + t.group(3))
            last = t.end()
        parts.append(cap_xml[last:])
        if done:
            cap_xml = "".join(parts)

    doc = doc[:pic.start()] + pic_xml + doc[pic.end():cap.start()] + cap_xml + doc[cap.end():]
    files["word/document.xml"] = doc.encode("utf-8")
    files["word/_rels/document.xml.rels"] = rels.encode("utf-8")
    files["word/" + NEW_MEDIA] = img_bytes
    ct = files["[Content_Types].xml"].decode("utf-8")
    if 'Extension="png"' not in ct:
        ct = ct.replace("</Types>", '<Default Extension="png" ContentType="image/png"/></Types>')
        files["[Content_Types].xml"] = ct.encode("utf-8")

    tmp = out.with_suffix(".tmp")
    with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as z:
        for n, b in files.items():
            z.writestr(n, b)
    shutil.move(tmp, out)
    print(f"Đã ghi {out}  (ảnh {w}×{h}, tỷ lệ {ratio:.4f}; chú thích {'giữ nguyên' if keep_caption else 'đã cập nhật'})")


if __name__ == "__main__":
    main()
