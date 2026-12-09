# -*- coding: utf-8 -*-
import warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd, json
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, matplotlib as mpl
import vn_format  # dau phay thap phan tren truc so (ban 3.1)
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import bw_style as bw  # ban 3.7: hinh den trang, chu dung co in
bw.apply()
h=pd.read_csv("HeadView_Workload.csv"); i=pd.read_csv("ItemView_Workload.csv")
S=json.load(open("ch1_stats.json"))

# FIG 1.1 (Hinh 3.2) — TAT + SLA, va trung vi tung khau
fig,ax=plt.subplots(1,2,figsize=(bw.FIGW,2.8))
t=h["Turnaround time"]; ax[0].hist(t,bins=40,color=bw.L,edgecolor=bw.K,linewidth=0.35)
ax[0].axvline(7,color=bw.K,lw=1.5,ls="--"); ax[0].text(7.4,ax[0].get_ylim()[1]*.95,"SLA 7 ngày",fontsize=9.5,fontweight="bold",va="top")
ax[0].axvline(t.median(),color=bw.K,lw=1.1,ls=":"); ax[0].text(11.0,ax[0].get_ylim()[1]*.80,f"trung vị {t.median():.2f}\n(đường chấm)".replace(".",",",1),fontsize=9,ha="left",va="top",zorder=7)
ax[0].set_xlabel("Thời gian xử lý (ngày)"); ax[0].set_ylabel("Số hồ sơ")
ax[0].set_title(bw.wrap(f"(A) {int((t>7).sum())}/{len(t):,} hồ sơ ({(t>7).mean()*100:.1f}%) vượt cam kết".replace(",",".").replace(f"{(t>7).mean()*100:.1f}",f"{(t>7).mean()*100:.1f}".replace(".",",")),30))
ST=["Sales_Days","WBS_Days","SC_Days","Pricing_Days"]; SN=["Sales","WBS","SC","Pricing"]
med=[h[s].median() for s in ST]
bars=ax[1].bar(SN,med,width=.62)
for b_,nm in zip(bars,SN): b_.set(**bw.bar_style(nm))
for b_,v in zip(bars,med): ax[1].text(b_.get_x()+b_.get_width()/2,v+.05,f"{v:.1f}".replace(".",","),ha="center",fontsize=9.5)
ax[1].set_ylabel("Trung vị (ngày)"); ax[1].set_ylim(0,2.7); ax[1].set_title(bw.wrap("(B) Pricing là nút thắt về thời gian tuyệt đối",30))
plt.tight_layout(); plt.savefig("FIG_1_1_TAT_SLA_Bottleneck.png"); plt.close()

# FIG 1.2 (Hinh 3.1) — markup bat dong vs win rate
pc=S["phan_ung_canh_tranh"]; lv=["Low","Med","High"]; lab=["Thấp","Trung bình","Cao"]
mk=[pc[l]["markup"] for l in lv]; wr=[pc[l]["win"]*100 for l in lv]
fig,ax1=plt.subplots(figsize=(bw.FIGW,3.1)); ax2=ax1.twinx()
ax1.bar(lab,wr,width=.5,label="Tỷ lệ thắng (%)",facecolor=bw.XL,edgecolor=bw.K,linewidth=0.6)
for x_,v in zip(lab,wr): ax1.text(x_,v+1.2,f"{v:.1f}%".replace(".",","),ha="center",fontsize=9.5)
ax1.set_ylabel("Tỷ lệ thắng (%)"); ax1.set_ylim(0,90)
ax2.plot(lab,mk,"o-",color=bw.K,lw=1.8,ms=6,label="Hệ số markup"); ax2.set_ylim(1.20,1.34); ax2.grid(False)
for x_,v in zip(lab,mk): ax2.text(x_,v+.006,f"{v:.4f}".replace(".",","),ha="center",fontsize=9.5,fontweight="bold")
ax2.set_ylabel("Hệ số markup trung bình"); ax2.spines["right"].set_visible(True)
ax1.set_xlabel("Cường độ cạnh tranh")
ax1.set_title(f"Tỷ lệ thắng giảm {(wr[0]-wr[2]):.1f} điểm % trong khi markup chỉ đổi {S['bien_do_markup_giua_3_muc']*100:.2f} điểm %".replace(".",","))
h1_,l1=ax1.get_legend_handles_labels(); h2_,l2=ax2.get_legend_handles_labels(); ax1.legend(h1_+h2_,l1+l2,loc="lower left")
plt.tight_layout(); plt.savefig("FIG_1_2_Markup_vs_WinRate.png"); plt.close()

# Hinh 2.1 (ban 3.7): khung phuong phap hai truc, ve bang ma thay cho ban Archify mau; den trang, chu tieu de o 14 pt
# Bo cuc doc: hang = sau pha CRISP-DM, cot = bon lan cong viec; noi dung chu giu nguyen ban Archify (docs/archify/).
def ve_hinh_2_1(TS=14.0, SS=11.0, out="FIG_3_1_Methodology_CRISPDM.png"):
    import itertools
    NB = "\u00a0"
    HS, PS, ES = 11.0, 10.0, 10.0                               # tieu de lan, nhan pha, nhan mui ten
    PHASES = [("1 · Business", "Understanding"), ("2 · Data", "Understanding"), ("3 · Data", "Preparation"),
              ("4 · Modeling",), ("5 · Evaluation",), ("6 · Deployment",)]
    GROUPS = [("Trục 1 · CRISP-DM", 0, 1), ("Trục 2", 2, 3)]
    LANES = ["BT1 Thời gian xử lý (cấp hồ sơ)", "BT2 Thắng / thua (cấp dòng hàng)",
             "BT3 Tối"+NB+"ưu"+NB+"giá, kiểm"+NB+"định H1, H2 (ngoài"+NB+"CRISP-DM)", "Đánh giá liên kỳ và thực nghiệm"]
    # (id, lan, pha, loai, tieu de, dong phu)
    NODES = [
        ("b1_bu", 0, 0, "q", "Vì sao trễ SLA?", "37,67% hồ"+NB+"sơ >" + NB + "7 ngày"),
        ("b1_du", 0, 1, "d", "HeadView 1.500 hồ sơ", "TAT 4 khâu · CV · phương"+NB+"sai"),
        ("b1_dp", 0, 2, "d", "Z-score 5"+NB+"biến", "VIF ≈" + NB + "1 · CV 5 lớp"),
        ("b1_mod", 0, 3, "m", "OLS theo"+NB+"khâu", "4 khâu +"+NB+"TAT tổng"),
        ("b1_ev", 0, 4, "v", "Chẩn đoán phần dư", "bác bỏ log →" + NB + "gốc + HC3"),
        ("b1_dep", 0, 5, "o", "TAT_pred (OOF)", "MAE 0,84 ngày"),
        ("b2_bu", 1, 0, "q", "Điều gì quyết"+NB+"định thắng?", "giá so với phi giá"),
        ("b2_du", 1, 1, "d", "ItemView 8.249 dòng", "win 63,41% · markup bất"+NB+"động"),
        ("b2_dp", 1, 2, "d", "Làm sạch, chia cụm", "7.519 dòng · 80/20 theo hồ"+NB+"sơ"),
        ("b2_mod", 1, 3, "m", "Logistic 6"+NB+"nhóm"+NB+"biến", "+" + NB + "TAT_pred · XGB đối chứng"),
        ("b2_ev", 1, 4, "v", "Hiệu chuẩn, ngoài mẫu", "AUC 0,781 · chọn T/p"),
        ("b2_dep", 1, 5, "o", "P(Win" + NB + "|" + NB + "p," + NB + "x)", "+" + NB + "hiệp"+NB+"phương"+NB+"sai Σβ"),
        ("b3_bu", 2, 0, "q", "Giá nào tối"+NB+"đa lợi"+NB+"nhuận?", "H1 cân"+NB+"bằng · H2 giá"+NB+"bóng"),
        ("b3_mod", 2, 3, "m", "CBPO · Nash"+NB+"A/B/C · λ(Q)", "FOC · cân"+NB+"bằng · giá"+NB+"bóng"),
        ("b3_ev", 2, 4, "v", "Giả dược · H1 hai mặt", "CBPO +13,91% · λ" + NB + "−0,18" + NB + "pp"),
        ("b3_dep", 2, 5, "o", "Khung định giá", "CBPO, neo Nash"+NB+"C khi N" + NB + "≥" + NB + "3"),
        ("s_mod", 3, 3, "m", "Mô phỏng liên kỳ", "1.500 hồ"+NB+"sơ"+NB+"thật · C1/C2"),
        ("s_ev", 3, 4, "v", "P1-P7 · chuyển pha", "G2 vượt giả"+NB+"dược 30/30 ô"),
        ("s_dep", 3, 5, "o", "A/B 3"+NB+"nhánh +"+NB+"G2", "ICC 0,20 · 7,5-12,3 tháng"),
    ]
    FLOW = [("b1_bu", "b1_du"), ("b1_du", "b1_dp"), ("b1_dp", "b1_mod"), ("b1_mod", "b1_ev"), ("b1_ev", "b1_dep"),
            ("b2_bu", "b2_du"), ("b2_du", "b2_dp"), ("b2_dp", "b2_mod"), ("b2_mod", "b2_ev"), ("b2_ev", "b2_dep"),
            ("b3_bu", "b3_mod"), ("b3_mod", "b3_ev"), ("b3_ev", "b3_dep"), ("s_mod", "s_ev"), ("s_ev", "s_dep")]
    RETURN = [("b1_dep", "b2_mod", "TAT_pred"), ("b2_dep", "b3_mod", "P(Win)"), ("b3_ev", "s_mod", "điểm mù tĩnh")]
    LEGEND = [("q", "Câu hỏi nghiệp vụ"), ("d", "Dữ liệu & đặc trưng"), ("m", "Mô hình"),
              ("v", "Kiểm chứng (cổng quyết định)"), ("o", "Đầu ra chuyển giao")]

    W = bw.FIGW
    STRIP, SG, GUT, RM = 0.38, 0.06, 0.23, 0.03
    COLW = (W - STRIP - SG - 3 * GUT - RM) / 4
    PADX, PADY = 0.05, 0.065
    LS = 1.13                                            # gian dong
    fig = plt.figure(figsize=(W, 12))
    R = fig.canvas.get_renderer()


    def tw(s, size, weight="normal", style="normal"):
        t = fig.text(0, 0, s, fontsize=size, fontweight=weight, fontstyle=style)
        w = t.get_window_extent(R).width / fig.dpi
        t.remove()
        return w


    def wrap(s, size, maxw, weight="normal"):
        """Ngat dong can bang: so dong it nhat, cac dong dai gan bang nhau."""
        import itertools
        toks = s.split(" ")
        m = []
        for t in toks:
            if t == "·" and m:
                m[-1] += " ·"
            else:
                m.append(t)
        best = None
        for n in range(1, len(m) + 1):
            for cuts in itertools.combinations(range(1, len(m)), n - 1):
                idx = (0,) + cuts + (len(m),)
                lines = [" ".join(m[idx[i]:idx[i + 1]]) for i in range(n)]
                ws = [tw(l, size, weight) for l in lines]
                pen = sum(0 if lines[i].endswith(("·", ",")) else 1 for i in range(n - 1))
                key = (max(ws) > maxw, pen, max(ws), sum(w * w for w in ws))
                if best is None or key < best[0]:
                    best = (key, lines)
            if not best[0][0]:
                break
        return best[1]


    INNER = {"q": COLW - 2 * PADX, "d": COLW - 2 * PADX, "o": COLW - 2 * PADX,
             "m": COLW - 2 * (PADX + 0.016), "v": COLW - 2 * (PADX + 0.035)}
    NODE = {}
    for nid, lane, ph, kind, title, sub in NODES:
        tl = wrap(title, TS, INNER[kind], "bold")
        sl = wrap(sub, SS, INNER[kind])
        h = 2 * PADY + (len(tl) * TS + len(sl) * SS) * LS / 72 + 0.04 + (0.07 if kind == "v" else 0)
        NODE[nid] = dict(lane=lane, ph=ph, kind=kind, tl=tl, sl=sl, h=h)
    rowh = [max([n["h"] for n in NODE.values() if n["ph"] == p] + [0.6]) for p in range(6)]
    lanel = [wrap(s, HS, COLW + GUT - 0.06, "bold") for s in LANES]
    GROUPH = HS * 1.5 / 72 + 0.10
    LANEH = max(len(l) for l in lanel) * HS * LS / 72 + 0.08
    ROWGAP = 0.23
    TOP = 0.02 + GROUPH + LANEH + 0.10
    BOTTOM_EXTRA = 0.34
    H = TOP + sum(rowh) + 5 * ROWGAP + BOTTOM_EXTRA
    fig.set_size_inches(W, H)
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, W); ax.set_ylim(H, 0); ax.axis("off")
    colx = [STRIP + SG + i * (COLW + GUT) for i in range(4)]
    rowy = []
    y = TOP
    for p in range(6):
        rowy.append(y); y += rowh[p] + ROWGAP


    def style(kind):
        if kind == "q": return dict(fc=bw.WH, lw=0.9, r=0.10, tc=bw.K)
        if kind == "d": return dict(fc=bw.XL, lw=0.9, r=0.04, tc=bw.K)
        if kind == "m": return dict(fc=bw.WH, lw=2.3, r=0.04, tc=bw.K)
        if kind == "v": return dict(fc=bw.WH, lw=0.9, r=0.04, tc=bw.K, double=True)
        if kind == "o": return dict(fc=bw.D, lw=0.9, r=0.04, tc=bw.WH)


    def box(x, y, w, h, kind, z=3):
        st = style(kind)
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={st['r']}",
                                    fc=st["fc"], ec=bw.K, lw=st["lw"], zorder=z))
        if st.get("double"):
            e = 0.035
            ax.add_patch(FancyBboxPatch((x + e, y + e), w - 2 * e, h - 2 * e, boxstyle=f"round,pad=0,rounding_size={st['r']*.6}",
                                        fc="none", ec=bw.K, lw=0.9, zorder=z + 0.1))
        return st


    # nhan pha (dai ben trai)
    for p in range(6):
        ax.add_patch(FancyBboxPatch((0.02, rowy[p]), STRIP - 0.04, rowh[p], boxstyle="round,pad=0,rounding_size=0.05",
                                    fc="#F2F2F2", ec=bw.M, lw=0.7, zorder=1))
        ax.text(STRIP / 2, rowy[p] + rowh[p] / 2, "\n".join(PHASES[p]), rotation=90, ha="center", va="center",
                fontsize=PS, linespacing=1.05, zorder=2)
    # tieu de nhom truc va lan
    for name, a, b in GROUPS:
        x0, x1 = colx[a], colx[b] + COLW
        ax.text((x0 + x1) / 2, 0.02 + HS * 0.62 / 72, name, ha="center", va="center", fontsize=HS + 0.5, fontweight="bold")
        yb = 0.02 + GROUPH - 0.03
        ax.plot([x0 + 0.02, x0 + 0.02, x1 - 0.02, x1 - 0.02], [yb + 0.05, yb, yb, yb + 0.05], color=bw.K, lw=0.8)
    for i, l in enumerate(lanel):
        ax.text(colx[i] + COLW / 2, 0.02 + GROUPH + 0.05, "\n".join(l), ha="center", va="top", fontsize=HS,
                fontweight="bold", linespacing=LS)
    # o
    geo = {}
    for nid, n in NODE.items():
        x = colx[n["lane"]]; y = rowy[n["ph"]]; h = rowh[n["ph"]]
        st = box(x, y, COLW, h, n["kind"])
        tot = (len(n["tl"]) * TS + len(n["sl"]) * SS) * LS / 72 + 0.04
        yy = y + (h - tot) / 2
        ax.text(x + COLW / 2, yy, "\n".join(n["tl"]), ha="center", va="top", fontsize=TS, fontweight="bold",
                color=st["tc"], linespacing=LS, zorder=5)
        yy += len(n["tl"]) * TS * LS / 72 + 0.04
        ax.text(x + COLW / 2, yy, "\n".join(n["sl"]), ha="center", va="top", fontsize=SS, color=st["tc"],
                linespacing=LS, zorder=5)
        geo[nid] = (x, y, COLW, h)


    def arrow(p0, p1, lw=1.1, ls="-", ms=11):
        ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle="-|>", mutation_scale=ms, lw=lw, ls=ls, color=bw.K,
                                     shrinkA=0, shrinkB=0, zorder=4))


    for a, b in FLOW:
        xa, ya, wa, ha = geo[a]; xb, yb, wb, hb = geo[b]
        arrow((xa + wa / 2, ya + ha), (xb + wb / 2, yb))
    for a, b, lab in RETURN:
        xa, ya, wa, ha = geo[a]; xb, yb, wb, hb = geo[b]
        gx = xa + wa + GUT / 2
        y0 = ya + ha / 2; y1 = yb + hb / 2
        ax.plot([xa + wa, gx, gx], [y0, y0, y1], color=bw.K, lw=2.0, solid_joinstyle="miter", zorder=4)
        arrow((gx, y1), (xb, y1), lw=2.0, ms=13)
        ax.text(gx, (y0 + y1) / 2, lab, rotation=90, ha="center", va="center", fontsize=ES, fontstyle="italic",
                bbox=dict(boxstyle="square,pad=0.12", fc=bw.WH, ec="none"), zorder=6)
    # xac nhan (net dut, duoi hang cuoi)
    xa, ya, wa, ha = geo["b3_dep"]; xb, yb, wb, hb = geo["s_dep"]
    yl = ya + ha + 0.20
    ax.plot([xa + wa / 2, xa + wa / 2, xb + wb / 2], [ya + ha, yl, yl], color=bw.K, lw=1.2, ls=(0, (4, 2.5)), zorder=4)
    arrow((xb + wb / 2, yl), (xb + wb / 2, yb + hb), lw=1.2, ls=(0, (4, 2.5)))
    ax.text((xa + wa / 2 + xb + wb / 2) / 2, yl, "xác nhận", ha="center", va="center", fontsize=ES, fontstyle="italic",
            bbox=dict(boxstyle="square,pad=0.12", fc=bw.WH, ec="none"), zorder=6)
    # chu giai: o trong cua lan 4, pha 1-3
    lx, ly = colx[3], rowy[0]; lw_, lh = COLW, rowy[2] + rowh[2] - rowy[0]
    ax.add_patch(FancyBboxPatch((lx, ly), lw_, lh, boxstyle="round,pad=0,rounding_size=0.04", fc=bw.WH, ec=bw.M, lw=0.7, zorder=1))
    ax.text(lx + 0.08, ly + 0.08, "Chú giải", ha="left", va="top", fontsize=HS, fontweight="bold")
    ent_h = (lh - 0.40) / len(LEGEND)
    for i, (k, lab) in enumerate(LEGEND):
        cy = ly + 0.40 + ent_h * (i + .5)
        box(lx + 0.08, cy - 0.11, 0.30, 0.22, k)
        ax.text(lx + 0.46, cy, "\n".join(wrap(lab, ES, lw_ - 0.52)), ha="left", va="center", fontsize=ES, linespacing=1.05)
    fig.savefig(out, dpi=300, bbox_inches=None)
    plt.close(fig)


ve_hinh_2_1()

from PIL import Image
for fn_ in ["FIG_1_1_TAT_SLA_Bottleneck.png","FIG_1_2_Markup_vs_WinRate.png","FIG_3_1_Methodology_CRISPDM.png"]:
    im=Image.open(fn_); print(fn_, im.size, round(im.size[1]/im.size[0],4))
