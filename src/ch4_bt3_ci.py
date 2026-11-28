# -*- coding: utf-8 -*-
"""BT3 — do bat dinh cua cac uplift (bo sung ban 3.1).

1. Khoang tin cay bootstrap theo ho so (2.000 lan) cho uplift CBPO, Nash C va cho chenh lech
   CBPO + lambda(Q) so voi gia duoc.
2. Ket hop bat dinh tham so: moi lan lap rut lai he so BT2 tu N(beta_hat, Sigma_hat), giu nguyen
   gia da toi uu bang beta_hat (kiem tra "loi nguyen cua bo toi uu" — toi uu va danh gia bang cung mo hinh).
3. Uplift so voi loi nhuan ky vong cua chinh mo hinh tai gia lich su (loai bo do lac quan +1,94%).
4. Uplift co trong so so luong dat hang (Order Quantity): gia toi uu tung dong khong doi vi ham muc tieu
   tach roi theo dong; chi tong loi nhuan thay doi.
Doc: bt2_scored.pkl, bt2_model.json (tu ch4_bt12.py). Ghi: ch4_bt3_ci.json
"""
import json
import numpy as np, pandas as pd
import statsmodels.api as sm

RS = 42; B = 2000
s = pd.read_pickle("bt2_scored.pkl"); M = json.load(open("bt2_model.json"))
h = pd.read_csv("HeadView_Workload.csv")
FE, par, mu, sd = M["FE"], M["params"], M["mu"], M["sd"]
tr = s[s.is_test == 0]; te = s[s.is_test == 1].reset_index(drop=True)
c = te.Avg_PFEP.values.astype(float); T = te.Target_Price.values.astype(float)
p_act = te.Offered_Price.values.astype(float); Y = te.Item_Win_Status.values.astype(float)
q = te["Order Quantity"].values.astype(float)
Z = {f: ((te[f].astype(float) - mu[f]) / sd[f]).values for f in FE}
oPC = mu["Price_Competitiveness"]


def lin(pv):
    b = np.full(len(te), pv["const"])
    for f in FE:
        if f != "Price_Competitiveness":
            b += pv[f] * Z[f]
    return b, pv["Price_Competitiveness"] / sd["Price_Competitiveness"]


base, gPC = lin(par)
def Pw(p, b=base, g=gPC): return 1 / (1 + np.exp(-(b + g * (T / p - oPC))))

MK_P5, MK_P95 = tr.Markup_Pct.quantile(.05), tr.Markup_Pct.quantile(.95)
grid = np.linspace(1.0, 3.0, 801); gr = grid[(grid >= MK_P5) & (grid <= MK_P95)]
def best_on(ceff):
    E = np.array([(ceff * g - c) * Pw(ceff * g) for g in gr]); return ceff * gr[E.argmax(axis=0)]
P = {"thuc_te": p_act, "CBPO": best_on(c)}
MRB = te.Market_Reserve_Bound.values.astype(float); NE = te.Effective_Competitors_N.values.astype(float)
P["NashC_kep"] = c * np.clip((c + (MRB - c) / NE) / c, MK_P5, MK_P95)
# gia bong (giong ch4_bt3.py, pi = 0,5 x bien)
h["breach"] = (h["Turnaround time"] > 7).astype(int)
lg = sm.Logit(h.breach, sm.add_constant(h.Pricing_Queue_Depth.astype(float))).fit(disp=0)
a0, a1 = lg.params["const"], lg.params["Pricing_Queue_Depth"]
MARGIN = float((tr.Offered_Price - tr.Avg_PFEP).mean()); ITEMS = float(len(s) / s["Project key"].nunique())
def Pb(x): return 1 / (1 + np.exp(-(a0 + a1 * np.asarray(x, float))))
Qd = np.clip(te.Pricing_Queue_Depth.values.astype(float), 0, 30)
lam = 0.5 * MARGIN * ((Qd + 1) * Pb(Qd + 1) - Qd * Pb(Qd)) / ITEMS
U = te.Urgency_SLA_Sensitivity.values.astype(float)
P["CBPO_lambda"] = best_on(c + lam); P["GiaDuoc"] = best_on(c + lam.mean())
P["CBPO_lambdaU"] = best_on(c + U * lam); P["GiaDuocU"] = best_on(c + (U * lam).mean())

proj = te["Project key"].astype("category").cat.codes.values; n_proj = proj.max() + 1
def per_proj(v, w=None):
    return np.bincount(proj, weights=v if w is None else v * w, minlength=n_proj)
real_pp = per_proj((p_act - c) * Y); real_q = per_proj((p_act - c) * Y, q)
def exp_pp(b=base, g=gPC, w=None):
    return {k: per_proj((p - c) * Pw(p, b, g), w) for k, p in P.items()}

def summarize(E, R, idx=None):
    if idx is None:
        S = {k: v.sum() for k, v in E.items()}; r = R.sum()
    else:
        S = {k: v[idx].sum() for k, v in E.items()}; r = R[idx].sum()
    up = {k: (S[k] / r - 1) * 100 for k in S}
    vs_model = {k: (S[k] / S["thuc_te"] - 1) * 100 for k in S}
    return {"uplift": up, "uplift_vs_model": vs_model,
            "lam_minus_placebo_pp": up["CBPO_lambda"] - up["GiaDuoc"],
            "lamU_minus_placeboU_pp": up["CBPO_lambdaU"] - up["GiaDuocU"],
            "NashC_minus_CBPO_pp": up["NashC_kep"] - up["CBPO"]}

def flat(d):
    out = {}
    for k, v in d.items():
        if isinstance(v, dict):
            for k2, v2 in v.items(): out[f"{k}.{k2}"] = v2
        else:
            out[k] = v
    return out

E0 = exp_pp(); point = summarize(E0, real_pp)
rng = np.random.default_rng(RS)
boot = [flat(summarize(E0, real_pp, rng.integers(0, n_proj, n_proj))) for _ in range(B)]
# ket hop: rut beta + bootstrap ho so
names = M["cov_names"]; mean = np.array([par[n] for n in names]); cov = np.array(M["cov"])
draws = rng.multivariate_normal(mean, cov, size=B)
comb, opt = [], []
for d in draws:
    b_, g_ = lin(dict(zip(names, d)))
    Ed = exp_pp(b_, g_)
    comb.append(flat(summarize(Ed, real_pp, rng.integers(0, n_proj, n_proj))))
    opt.append(summarize(Ed, real_pp)["uplift"]["CBPO"])

def ci(rows, key):
    v = np.array([r[key] for r in rows]); return [float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5))]
KEYS = ["uplift.CBPO", "uplift.NashC_kep", "uplift_vs_model.CBPO", "uplift_vs_model.NashC_kep",
        "lam_minus_placebo_pp", "lamU_minus_placeboU_pp", "NashC_minus_CBPO_pp"]
fp = flat(point)
OUT = {"B": B, "point": {k: float(fp[k]) for k in KEYS},
       "CI95_bootstrap_ho_so": {k: ci(boot, k) for k in KEYS},
       "CI95_ket_hop_beta_va_ho_so": {k: ci(comb, k) for k in KEYS},
       "p_lam_vuot_gia_duoc_bootstrap": float(np.mean([r["lam_minus_placebo_pp"] > 0 for r in boot])),
       "toi_uu_cung_mo_hinh": {"uplift_CBPO_beta_hat": float(fp["uplift.CBPO"]),
                               "uplift_CBPO_trung_binh_khi_rut_beta": float(np.mean(opt)),
                               "chenh_pp": float(np.mean(opt) - fp["uplift.CBPO"])}}
Eq = exp_pp(w=q); pq = summarize(Eq, real_q)
bq = [flat(summarize(Eq, real_q, rng.integers(0, n_proj, n_proj))) for _ in range(B)]
OUT["trong_so_so_luong"] = {"uplift_CBPO": float(pq["uplift"]["CBPO"]), "uplift_NashC_kep": float(pq["uplift"]["NashC_kep"]),
                            "uplift_vs_model_CBPO": float(pq["uplift_vs_model"]["CBPO"]),
                            "CI95_CBPO": ci(bq, "uplift.CBPO"), "lam_minus_placebo_pp": float(pq["lam_minus_placebo_pp"]),
                            "q_median": float(np.median(q)), "q_p90": float(np.percentile(q, 90))}
json.dump(OUT, open("ch4_bt3_ci.json", "w"), indent=2, ensure_ascii=False)
print(json.dumps(OUT, indent=1, ensure_ascii=False))
