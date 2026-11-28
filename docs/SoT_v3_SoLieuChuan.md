# SoT — Số liệu chuẩn của bản phát hành luận văn (sinh tự động bởi `src/make_sot.py`)

*Không sửa tay. Chạy `bash src/run_all.sh` để tái lập. Mọi số trong docx đọc từ JSON cùng nguồn.*

## 0. Dữ liệu

- HeadView 1500×31, ItemView 8249×23; BT2 dùng 7519 dòng / 1475 hồ sơ; chia 80/20 theo dự án: 6153 / 1366 dòng (295 hồ sơ)
- Kiểm tra độ vững (trạng thái trước đối soát cuối kỳ): 172 dòng đổi (2,29%), Q trung bình 15,8 vs 9,7

## 1. Chương 3 – số liệu vấn đề

- Vi phạm SLA 565/1500 = 37,67%; win rate Low/Med/High = 74,94 / 62,84 / 52,84% (chênh 22,10 pp); markup chênh 0,35 pp

## 2. BT1

- CV Sales 0,760; hiệp phương sai 47,4%; r(Sales,Pricing) = -0,037
- BP p thang gốc 0,609; log MAE xấu đi 8,4%
- MAE trực tiếp 0,8437 vs cộng dồn 0,8372 — chênh 0,77%; TAT_pred OOF MAE 0,8437, R² 0,7368

- Sales–Pricing: r biên -0,026; phần dự báo 0,994; phần dư -0,577 (n = 1455)
- Var tổng 4 khâu 6,12 vs Var TAT 7,27; 22 hồ sơ TAT lệch tổng 4 khâu > 1 ngày (tối đa 13,56)

## 3. BT2

- AUC test 0,7808 [0,7579; 0,8051], Brier 0,1814; XGB 0,7837; hiệu chuẩn +3,16%
  - Price_Competitiveness: β = 0,8384 (p = 0.00e+00) | trước đối soát: 0,8948 (p = 0.000)
  - Supplier_SQE_Score: β = 0,4104 (p = 0.00e+00) | trước đối soát: 0,4521 (p = 0.000)
  - ATP_Stock_Available: β = 0,2849 (p = 0.00e+00) | trước đối soát: 0,2957 (p = 0.000)
  - Has_PPAP_Cert: β = 0,2849 (p = 0.00e+00) | trước đối soát: 0,3113 (p = 0.000)
  - Local_Supplier: β = 0,1157 (p = 1.00e-04) | trước đối soát: 0,1077 (p = 0.000)
  - Is_Existing_Customer: β = 0,2403 (p = 0.00e+00) | trước đối soát: 0,2464 (p = 0.000)
  - CustClass: β = 0,1431 (p = 0.00e+00) | trước đối soát: 0,1722 (p = 0.000)
  - CompInt: β = -0,1334 (p = 4.00e-05) | trước đối soát: -0,0390 (p = 0.233)
  - Pricing_Queue_Depth: β = -0,2220 (p = 0.00e+00) | trước đối soát: -0,0605 (p = 0.060)
  - TAT_pred: β = -0,0927 (p = 3.77e-03) | trước đối soát: 0,0556 (p = 0.089)

## 4. BT3

- CBPO Realistic (kẹp P5–P95): uplift 13,91%, kẹp 36,4%
- Nash A — miền tuyệt đối (kẹp): uplift 4,06%, kẹp 85,4%
- Nash B — miền tỷ lệ (kẹp): uplift -29,90%, kẹp 100,0%
- Nash C — cận dòng hàng, N thực tế (kẹp): uplift 10,45%, kẹp 32,4%
- Nash C — dạng đóng thuần (không kẹp): uplift 11,68%, kẹp 0,0%
- Nash C + phản hồi logistic (±5% quanh neo): uplift 12,85%, kẹp 32,4%
- CBPO + Capacity λ(Q): uplift 14,96%, kẹp 0,0%
- Giả dược — λ hằng số: uplift 15,14%, kẹp 0,0%
- CBPO + Capacity λ(Q)·U (trọng số SLA): uplift 15,09%, kẹp 0,0%
- Giả dược — λ hằng số (bản trọng số SLA): uplift 15,32%, kẹp 0,0%
- Giả dược tĩnh: λ(Q) -0,18 pp; λ(Q)·U -0,23 pp
- H1 lịch sử ln Markup: b = -0,0033 (SE 0,0024), p(b=0) = 0.169, p(b=−1) = 0
- H1 lịch sử ln(Markup−1): b = -0,0177 (SE 0,0124), p(b=0) = 0.151, p(b=−1) = 0
- H1 FOC: b = -0,3697 (SE 0,0204), p(b=0) = 0, p(b=−1) = 0
- H1 Nash C (đồng nhất thức): b = -1,1213 (SE 0,0061), p(b=0) = 0, p(b=−1) = 0
- H1 gốc (N lai): b = -0,0065, p(b=0) = 0,224


## 4b. Độ bất định BT3 (ch4_bt3_ci.py, bootstrap theo hồ sơ B = 2000)

- CBPO 13,91% KTC [9,05; 18,99]; so với kỳ vọng mô hình tại giá lịch sử 11,74% KTC [10,64; 12,97]
- Nash C (kẹp) 10,45% KTC [5,53; 15,48]; Nash C − CBPO -3,46 pp KTC [-4,30; -2,72]
- λ(Q) − giả dược -0,18 pp KTC [-0,27; -0,11]; λ(Q)·U − giả dược -0,23 pp KTC [-0,33; -0,14]
- Tối ưu và đánh giá cùng mô hình: uplift CBPO trung bình khi rút lại β 13,81% (chênh -0,10 pp)
- Trọng số số lượng: CBPO 8,50% KTC [-5,48; 28,08]; so với kỳ vọng mô hình 12,83%
## 5. Mô phỏng Mục 5.3 (π_SLA = 1)

- C1 (m = 11, κ = 0,77, W̄ = 0,411): P4 uplift ròng 19,09%, vi phạm 36,00%; P4−P3 1,91 pp; P5−P2 2,40; P6−P3 -0,41; P7−P3 0,57
- C2 (m = 9, κ = 0,69, W̄ = 1,145): P4 uplift ròng 23,73%, vi phạm 32,21%; P4−P3 6,56 pp; P5−P2 7,10; P6−P3 -0,41; P7−P3 2,03
- Mặt phẳng chuyển pha: G2 dương ở 30/30 ô (C1); G1 âm ở 15/30 ô (C1)

## 6. A/B

- ICC lợi nhuận 0,1995, DEFF 1,818; 2 nhánh uplift 14%: 316 hồ sơ/nhánh, 4,1 tháng; 3 nhánh: 382, 7,5 tháng; guard 5 pp 3 nhánh 12,3 tháng
- Triage: λ/E trung vị 11,8%; 3,1% hồ sơ dưới giá bóng; π hòa vốn 149 USD (4,2× biên)
