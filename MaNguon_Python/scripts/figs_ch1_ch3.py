# -*- coding: utf-8 -*-
import warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd, json
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, matplotlib as mpl
import vn_format  # dau phay thap phan tren truc so (ban 3.1)
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
RED,DRED,BLUE,NAVY,CYAN,GREEN,GOLD,YELLOW="#CC0000","#90112C","#004774","#1F3864","#0093DD","#008448","#C8960C","#FDC300"
INK,BODY,MUTE,BORDER,LIGHT="#262626","#4D4D4D","#737373","#BFBFBF","#F7F7F7"
mpl.rcParams.update({"font.family":"DejaVu Sans","font.size":10,"axes.titleweight":"bold","axes.titlesize":11,
 "axes.labelcolor":BODY,"axes.edgecolor":BORDER,"xtick.color":MUTE,"ytick.color":MUTE,"axes.spines.top":False,
 "axes.spines.right":False,"savefig.dpi":300,"savefig.bbox":"tight","figure.facecolor":"#FFFFFF","axes.grid":True,"grid.color":"#EDEDED"})
h=pd.read_csv("HeadView_Workload.csv"); i=pd.read_csv("ItemView_Workload.csv")
S=json.load(open("ch1_stats.json"))

# FIG 1.1 — TAT + SLA, va trung vi tung khau
fig,ax=plt.subplots(1,2,figsize=(11,4.1))
t=h["Turnaround time"]; ax[0].hist(t,bins=40,color=BLUE,alpha=.75,edgecolor="white")
ax[0].axvline(7,color=RED,lw=2,ls="--"); ax[0].text(7.2,ax[0].get_ylim()[1]*.92,"SLA 7 ngày",color=RED,fontsize=9.5,fontweight="bold")
ax[0].axvline(t.median(),color=INK,lw=1.2,ls=":"); ax[0].text(7.35,ax[0].get_ylim()[1]*.86,f"trung vị {t.median():.2f} (đường chấm)".replace(".",",",1),color=INK,fontsize=8.5,ha="left",va="top",zorder=7)
ax[0].set_xlabel("Thời gian xử lý (ngày)"); ax[0].set_ylabel("Số hồ sơ")
ax[0].set_title(f"(A) {int((t>7).sum())}/{len(t):,} hồ sơ ({(t>7).mean()*100:.1f}%) vượt cam kết".replace(",",".").replace(f"{(t>7).mean()*100:.1f}",f"{(t>7).mean()*100:.1f}".replace(".",",")))
ST=["Sales_Days","WBS_Days","SC_Days","Pricing_Days"]; SN=["Sales","WBS","SC","Pricing"]
med=[h[s].median() for s in ST]; cols=[CYAN,BLUE,GREEN,RED]
bars=ax[1].bar(SN,med,color=cols,alpha=.85)
for b,v in zip(bars,med): ax[1].text(b.get_x()+b.get_width()/2,v+.05,f"{v:.1f}".replace(".",","),ha="center",fontsize=9.5,color=INK)
ax[1].set_ylabel("Trung vị (ngày)"); ax[1].set_ylim(0,2.7); ax[1].set_title("(B) Pricing là nút thắt về thời gian tuyệt đối")
plt.tight_layout(); plt.savefig("FIG_1_1_TAT_SLA_Bottleneck.png"); plt.close()

# FIG 1.2 — markup bat dong vs win rate
pc=S["phan_ung_canh_tranh"]; lv=["Low","Med","High"]; lab=["Thấp","Trung bình","Cao"]
mk=[pc[l]["markup"] for l in lv]; wr=[pc[l]["win"]*100 for l in lv]
fig,ax1=plt.subplots(figsize=(8.5,4.1)); ax2=ax1.twinx()
ax1.bar(lab,wr,color=[GREEN,BLUE,RED],alpha=.6,width=.55,label="Tỷ lệ thắng (%)")
for x_,v in zip(lab,wr): ax1.text(x_,v+1,f"{v:.1f}%".replace(".",","),ha="center",fontsize=9.5,color=INK)
ax1.set_ylabel("Tỷ lệ thắng (%)"); ax1.set_ylim(0,90)
ax2.plot(lab,mk,"o-",color=DRED,lw=2.4,ms=8,label="Hệ số markup"); ax2.set_ylim(1.20,1.34); ax2.grid(False)
for x_,v in zip(lab,mk): ax2.text(x_,v+.006,f"{v:.4f}".replace(".",","),ha="center",fontsize=9,color=DRED,fontweight="bold")
ax2.set_ylabel("Hệ số markup trung bình",color=DRED); ax2.spines["right"].set_visible(True); ax2.spines["right"].set_color(BORDER)
ax1.set_xlabel("Cường độ cạnh tranh")
ax1.set_title(f"Tỷ lệ thắng giảm {(wr[0]-wr[2]):.1f} điểm % trong khi markup chỉ đổi {S['bien_do_markup_giua_3_muc']*100:.2f} điểm %".replace(".",","))
h1_,l1=ax1.get_legend_handles_labels(); h2_,l2=ax2.get_legend_handles_labels(); ax1.legend(h1_+h2_,l1+l2,loc="lower left",fontsize=8.5)
plt.tight_layout(); plt.savefig("FIG_1_2_Markup_vs_WinRate.png"); plt.close()

# Hinh 3.1 (khung phuong phap) la hinh tinh ve bang archify: FIG_3_1_Methodology_CRISPDM.png
from PIL import Image
for fn_ in ["FIG_1_1_TAT_SLA_Bottleneck.png","FIG_1_2_Markup_vs_WinRate.png"]:
    im=Image.open(fn_); print(fn_, im.size, round(im.size[1]/im.size[0],4))
