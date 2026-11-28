# -*- coding: utf-8 -*-
"""BT1 — tach tuong quan giua cac khau thanh phan chung (do 5 bien tiep nhan) va phan rieng (phan du).

Bo sung ban 3.1: tuong quan bien r(Sales, Pricing) ~ 0 khong co nghia hai khau doc lap; can tach
phan du bao (cung chiu tac dong cua do phuc tap ho so) va phan du sau khi kiem soat.
Kem theo: chenh lech giua TAT ghi nhan va tong thoi gian bon khau (phan ra phuong sai tinh tren tong bon khau).
Doc: HeadView_Workload.csv. Ghi: bt1_stage_decomp.json
"""
import json
import numpy as np, pandas as pd
import statsmodels.api as sm

h = pd.read_csv("HeadView_Workload.csv")
X5 = ["Required_Approval_Levels", "Drawing_Clarification_Flags", "Pricing_Queue_Depth",
      "Assigned_Engineer_Experience", "Recent_Throughput_Rate"]
ST = ["Sales_Days", "WBS_Days", "SC_Days", "Pricing_Days"]
d = h.dropna(subset=X5 + ST).copy()
Z = sm.add_constant((d[X5] - d[X5].mean()) / d[X5].std())
fit, res = {}, {}
for s in ST:
    m = sm.OLS(d[s], Z).fit()
    fit[s], res[s] = m.fittedvalues, m.resid
pairs = [("Sales_Days", "Pricing_Days"), ("Sales_Days", "WBS_Days"), ("Sales_Days", "SC_Days"),
         ("WBS_Days", "SC_Days"), ("WBS_Days", "Pricing_Days"), ("SC_Days", "Pricing_Days")]
OUT = {"n": int(len(d)), "cap": {}}
for a, b in pairs:
    OUT["cap"][f"{a[:-5]}-{b[:-5]}"] = {
        "r_bien": float(np.corrcoef(d[a], d[b])[0, 1]),
        "r_phan_du_bao": float(np.corrcoef(fit[a], fit[b])[0, 1]),
        "r_phan_du": float(np.corrcoef(res[a], res[b])[0, 1])}
tot = h[ST].sum(axis=1); gap = h["Turnaround time"] - tot
OUT["tat_vs_tong4"] = {"var_tong4": float(tot.var()), "var_TAT": float(h["Turnaround time"].var()),
                       "lech_tb": float(gap.mean()), "lech_trung_vi": float(gap.median()),
                       "n_lech_tren_1_ngay": int((gap.abs() > 1).sum()), "lech_max": float(gap.abs().max())}
json.dump(OUT, open("bt1_stage_decomp.json", "w"), indent=2, ensure_ascii=False)
print(json.dumps(OUT, indent=1, ensure_ascii=False))
