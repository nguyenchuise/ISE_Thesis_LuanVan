"""Kiểu hình đen trắng cho bản 3.7 (theo góp ý của thầy hướng dẫn).

- Hình vẽ đúng khổ in: rộng 6,0 inch = 15,24 cm, bằng độ rộng hình trong báo cáo, nên cỡ chữ khai báo
  là cỡ chữ in ra (10-11 pt, gần cỡ chữ thân bài 13 pt nhưng thanh hơn).
- Chữ có chân (Liberation Serif, cùng số đo với Times New Roman của thân bài).
- Chỉ dùng thang xám; nhóm được phân biệt bằng gạch chéo, chấm, kiểu đường và ký hiệu điểm.
Không đổi số liệu, chỉ đổi cách trình bày.
"""
import textwrap
import matplotlib as mpl

FIGW = 6.0                       # inch
K, D, M, L, XL, WH = "#000000", "#404040", "#7F7F7F", "#BFBFBF", "#E3E3E3", "#FFFFFF"
EDGE = dict(edgecolor=K, linewidth=0.6)

# bốn khâu: giữ một kiểu cho mỗi khâu trên mọi hình (Hình 3.2, 4.1, 4.3)
STAGE = {
    "Sales":   dict(facecolor=WH, hatch="////"),
    "WBS":     dict(facecolor=L),
    "SC":      dict(facecolor=WH, hatch="...."),
    "Pricing": dict(facecolor=D),
}


def apply():
    mpl.rcParams.update({
        "font.family": ["Liberation Serif", "Times New Roman", "DejaVu Serif"], "font.size": 10,
        "axes.titlesize": 10.5, "axes.titleweight": "bold", "axes.labelsize": 10,
        "xtick.labelsize": 9.5, "ytick.labelsize": 9.5, "legend.fontsize": 9,
        "axes.labelcolor": K, "axes.edgecolor": K, "xtick.color": K, "ytick.color": K, "text.color": K,
        "axes.spines.top": False, "axes.spines.right": False, "axes.linewidth": 0.7,
        "xtick.major.width": 0.7, "ytick.major.width": 0.7,
        "savefig.dpi": 300, "savefig.bbox": "tight", "savefig.pad_inches": 0.03,
        "figure.facecolor": WH, "axes.facecolor": WH,
        "axes.grid": True, "grid.color": "#DDDDDD", "grid.linewidth": 0.5, "axes.axisbelow": True,
        "hatch.linewidth": 0.6, "hatch.color": K,
        "legend.frameon": True, "legend.edgecolor": "#808080", "legend.framealpha": 1.0, "legend.fancybox": False,
        "lines.linewidth": 1.5, "lines.markersize": 5,
        "mathtext.fontset": "dejavuserif", "axes.unicode_minus": True,
        "boxplot.flierprops.markersize": 2.5,
    })


def wrap(text, width):
    """Ngắt tiêu đề dài thành nhiều dòng, không đổi chữ."""
    return "\n".join(textwrap.wrap(text, width=width, break_long_words=False))


def bar_style(i_or_name, table=None):
    if table is None:
        return dict(STAGE[i_or_name], **EDGE)
    fc, ht = table[i_or_name]
    d = dict(facecolor=fc, **EDGE)
    if ht:
        d["hatch"] = ht
    return d
