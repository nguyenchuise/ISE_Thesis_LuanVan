# -*- coding: utf-8 -*-
"""Hinh 4.8 va 4.9 cho Muc 4.4 — doc ket qua mo phong tu ch4_sim.json (khong chay lai mo phong)."""
import numpy as np, pandas as pd, json
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, matplotlib as mpl
import vn_format  # dau phay thap phan tren truc so (ban 3.1)
RED,DRED,BLUE,CYAN,GREEN,YELLOW="#CC0000","#90112C","#004774","#0093DD","#008448","#FDC300"
INK,BODY,MUTE,BORDER="#262626","#4D4D4D","#737373","#BFBFBF"
import bw_style as bw  # ban 3.7: hinh den trang (Hinh 5.5 giu mau ban do nhiet), chu dung co in
bw.apply()
S=json.load(open("ch4_sim.json")); POL=S["meta"]["policies"]
fv=lambda v,d=1:f"{v:+.{d}f}".replace(".",",")

# FIG 4.8 (ban 3.7: thanh ngang, C1 xam dam, C2 trang gach cheo)
fig,ax=plt.subplots(1,2,figsize=(bw.FIGW,3.6),sharey=True,gridspec_kw=dict(width_ratios=[1.12,1]))
b=S["main"]["C1"]["1.0"]; b2=S["main"]["C2"]["1.0"]
lab=["P1 Hiện trạng","P2 CBPO","P3 Giả dược","P4 Đồng bộ","P5 Chỉ phân luồng","P6 CBPO+λ·U","P7 Biến thể G1"]
yy=np.arange(len(POL))[::-1]; w=.38
S1=dict(facecolor=bw.D,**bw.EDGE); S2=dict(facecolor=bw.WH,hatch="////",**bw.EDGE)
v1=[b["policies"][nm]["uplift_net_pct"] for nm in POL]; v2=[b2["policies"][nm]["uplift_net_pct"] for nm in POL]
h1=ax[0].barh(yy+w/2,v1,w,label="Hiệu chỉnh C1 (chờ tại Pricing)",**S1)
h2=ax[0].barh(yy-w/2,v2,w,label="Hiệu chỉnh C2 (tải toàn chuỗi)",**S2)
for y_,v in zip(yy+w/2,v1): ax[0].text(v+.3,y_,fv(v),va="center",fontsize=8.5)
for y_,v in zip(yy-w/2,v2): ax[0].text(v+.3,y_,fv(v),va="center",fontsize=8.5)
ax[0].set_yticks(yy); ax[0].set_yticklabels(lab); ax[0].axvline(0,color=bw.K,lw=.8); ax[0].grid(axis="y",visible=False)
ax[0].set_xlabel("Lợi nhuận ròng sau chi phí SLA,\n% so với P1"); ax[0].set_xlim(0,max(v1+v2)*1.25)
ax[0].set_title("(A) Lợi nhuận ròng,\nπ_SLA = 1,0 × biên lợi nhuận")
br1=[b["policies"][nm]["breach"]*100 for nm in POL]; br2=[b2["policies"][nm]["breach"]*100 for nm in POL]
ax[1].barh(yy+w/2,br1,w,**S1); ax[1].barh(yy-w/2,br2,w,**S2)
for y_,v in zip(yy+w/2,br1): ax[1].text(v+.4,y_,f"{v:.1f}".replace(".",","),va="center",fontsize=8.5)
for y_,v in zip(yy-w/2,br2): ax[1].text(v+.4,y_,f"{v:.1f}".replace(".",","),va="center",fontsize=8.5)
ax[1].set_xlabel("Tỷ lệ vi phạm SLA 7 ngày (%)"); ax[1].set_xlim(0,max(br1+br2)*1.22); ax[1].grid(axis="y",visible=False)
ax[1].tick_params(axis="y",length=0)
ax[1].set_title("(B) Vi phạm cam kết -\nchỉ phân luồng thay đổi được")
plt.tight_layout(w_pad=1.2,rect=(0,.07,1,1))
fig.legend([h1,h2],["Hiệu chỉnh C1 (chờ tại Pricing)","Hiệu chỉnh C2 (tải toàn chuỗi)"],loc="lower center",ncol=2,bbox_to_anchor=(.5,0))
plt.savefig("FIG_4_8_Simulation.png"); plt.close()

# FIG 4.9 — mat phang chuyen pha: G2 (C1), G2 (C2), G1 (C1); ban 3.7: luoi 2 x 2, (C) o giua hang duoi, giu thang mau
PH=S["phase"]; KB=PH["k_beta"]; PM=PH["pi_mult"]
FW,FH=bw.FIGW,5.7
fig=plt.figure(figsize=(FW,FH))
box=lambda x,y,w,h: fig.add_axes([x/FW,y/FH,w/FW,h/FH])
HW,HH=1.95,1.75
pos=[(0.62,3.55),(3.62,3.55),(2.12,0.70)]
axs=[box(x,y,HW,HH) for x,y in pos]; cax=[box(x+HW+.07,y,.09,HH) for x,y in pos]
for a,ca,(cn,key,tt) in zip(axs,cax,[("C1","d_pp","(A) G2 đồng bộ − giả dược, C1"),("C2","d_pp","(B) G2 đồng bộ − giả dược, C2"),("C1","d_G1_pp","(C) Biến thể G1 − giả dược, C1")]):
    G=pd.DataFrame(PH["grid"][cn]); Mx=G.pivot(index="k_beta",columns="pi_mult",values=key).values
    vmax=max(abs(np.nanmin(Mx)),abs(np.nanmax(Mx)),0.5)
    im=a.imshow(Mx,cmap="RdBu",vmin=-vmax,vmax=vmax,origin="lower",aspect="auto"); a.grid(False)
    for ii in range(Mx.shape[0]):
        for jj in range(Mx.shape[1]):
            a.text(jj,ii,fv(Mx[ii,jj]),ha="center",va="center",fontsize=8,color="white" if abs(Mx[ii,jj])>0.6*vmax else bw.K)
    if key=="d_G1_pp":
        # ranh gioi doi dau: noi suy tuyen tinh theo pi tren tung hang k
        xs,ys=[],[]
        for ii in range(Mx.shape[0]):
            row=Mx[ii]
            for jj in range(len(row)-1):
                if row[jj]>0>=row[jj+1]: xs.append(jj+row[jj]/(row[jj]-row[jj+1])); ys.append(ii)
        if xs: a.plot(xs,ys,"k--",lw=1.6,label="Ranh giới đổi dấu"); a.legend(fontsize=8.5,loc="center left",bbox_to_anchor=((4.62-pos[2][0])/HW,.5),handlelength=2.4)
    a.set_xticks(range(len(PM))); a.set_xticklabels([f"{v:g}".replace(".",",") for v in PM]); a.set_yticks(range(len(KB))); a.set_yticklabels([f"{v:g}".replace(".",",") for v in KB])
    a.set_xlabel("π_SLA (bội số biên lợi nhuận\nmỗi dòng hàng)"); a.set_ylabel("k nhân |β_TAT|, |β_Queue|")
    a.set_title(tt); cb=fig.colorbar(im,cax=ca); cb.ax.tick_params(labelsize=8.5); cb.outline.set_linewidth(.6)
    for sp in a.spines.values(): sp.set_visible(True); sp.set_linewidth(.6)
plt.savefig("FIG_4_9_Phase.png"); plt.close()
print("FIG 4.8, 4.9 OK")

# Bo sung: ty le ho so vi pham co TAT vuot 7 ngay nhieu hon thoi gian cho trung binh co the sap xep lai
h=pd.read_csv("HeadView_Workload.csv"); t=h["Turnaround time"]; b=t[t>7]
EX={k:{"W_mean":S["calibration"][k]["W_mean"],"share_breach_beyond_W":float((b>7+S["calibration"][k]["W_mean"]).mean())} for k in ["C1","C2"]}
json.dump(EX,open("ch4_sim_extra.json","w"),indent=2); print(EX)
