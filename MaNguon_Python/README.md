# Mã nguồn Python của luận văn

Luận văn ThS Kỹ thuật Hệ thống Công nghiệp — Chu Thái Nguyên (HCMUT). *Ứng dụng khai phá dữ liệu trong dự báo thời gian xử lý và tối ưu hóa giá báo thầu tại doanh nghiệp phân phối vật tư công nghiệp B2B.*

Thư mục này chứa đủ để tái lập mọi con số, bảng số và hình trong luận văn từ hai tệp dữ liệu gốc. Một lệnh chạy hết:

```bash
pip install -r requirements.txt
python run_all.py            # đầy đủ, khớp luận văn (10–20 phút)
python run_all.py --quick    # chạy thử ~2 phút; số liệu mô phỏng §5.3 lệch nhẹ
```

Chạy trên Google Colab: mở `Colab_ChayLuanVan.ipynb` (hướng dẫn ở cuối trang).

## Cấu trúc

| Đường dẫn | Nội dung |
| --- | --- |
| `data/HeadView_Workload.csv` | Bảng cấp hồ sơ RFQ: 1.500 dòng × 31 cột (thời gian 4 khâu, khách hàng, cạnh tranh, hàng đợi, trường CRM) |
| `data/ItemView_Workload.csv` | Bảng cấp dòng hàng: 8.249 dòng × 23 cột (giá vốn, giá chào, giá mục tiêu, nhà cung cấp, thắng/thua) |
| `data/ItemView_TrangThaiTruocDoiSoat.csv` | Nhãn thắng/thua trước đối soát cuối kỳ; chỉ dùng cho kiểm tra độ vững §4.3.4 |
| `scripts/` | 15 script tính toán, chạy theo thứ tự bên dưới, cùng `vn_format.py` (dấu phẩy thập phân trên trục hình) và `bw_style.py` (kiểu hình đen trắng, cỡ chữ in của bản 3.7) |
| `run_all.py` | Chạy 15 bước theo đúng thứ tự, gom kết quả vào `outputs/` |
| `export_tables.py` | Chuyển kết quả JSON thành bảng CSV và tệp Excel `TongHop_BangSo.xlsx` |
| `Colab_ChayLuanVan.ipynb` | Notebook chạy trọn bộ trên Google Colab |

## Các bước và vị trí trong luận văn

Thứ tự là bắt buộc: các bước sau `ch4_bt12.py` đọc mô hình BT2 (`bt2_scored.pkl`, `bt2_model.json`) do bước 6 sinh ra.

| # | Script | Nội dung | Dùng ở |
| --- | --- | --- | --- |
| 1 | `ch1_stats.py` | Thống kê mô tả, quy mô dữ liệu | Ch.3 (Bảng 3.1–3.3), Phụ lục B.3 |
| 2 | `bt1_pertask.py` | BT1: thống kê 4 khâu, CV + bootstrap, Levene/Bartlett/Kruskal, phân rã phương sai | §4.2.4, §4.2.6–4.2.7 |
| 3 | `bt1_models.py` | BT1: 4 đặc tả (gốc, log, HC3, Gamma), chẩn đoán phần dư, TAT dự báo ngoài lớp | §4.2.5–4.2.8 |
| 3b | `bt1_stage_decomp.py` | BT1: tách tương quan giữa khâu thành phần chung và phần dư; TAT so với tổng bốn khâu (bản 3.1) | §4.2.7 |
| 4 | `metric_compare.py` | R² so với R² hiệu chỉnh, pseudo R² | Phụ lục A.2, B.1 |
| 5 | `bt3_form2.py` | BT3: kiểm chứng điều kiện bậc nhất bằng dò lưới và Brent | §5.2.1 |
| 6 | `ch4_bt12.py` | BT2: logistic 6 nhóm biến, AUC, hiệu chuẩn, ablation, XGBoost đối chứng, độ vững | §4.3; Hình 4.1–4.4 |
| 7 | `ch4_bt3.py` | BT3: CBPO, Nash A/B/C, H1 hai mặt, giá bóng λ(Q), giả dược, độ nhạy, cỡ mẫu A/B | §5.2, §5.5.2; Hình 5.1–5.3 |
| 7b | `ch4_bt3_ci.py` | BT3: khoảng tin cậy bootstrap theo hồ sơ, bất định tham số, trọng số số lượng (bản 3.1) | §5.2.4–5.2.6 |
| 8 | `ch4_sim.py` | Mô phỏng liên kỳ P1–P7, hiệu chỉnh C1/C2, mặt phẳng chuyển pha | §5.3 |
| 9 | `ch4_sim_figs.py` | Hình mô phỏng | Hình 5.4–5.5 |
| 10 | `ch5_triage.py` | Độ lớn giá bóng, ngưỡng hòa vốn | §6.3.4, §7.3 |
| 11 | `ch4_icc_appx.py` | ICC, hiệu ứng thiết kế | Phụ lục A.1, B.2 |
| 12 | `figs_ch1_ch3.py` | Hình khung phương pháp và hình chương 3 (bản tương tác của Hình 2.1 ở `docs/archify/`) | Hình 2.1, 3.1, 3.2 |
| 13 | `make_sot.py` | Bảng tóm tắt số liệu chuẩn | toàn luận văn |

## Kết quả trong `outputs/`

| Thư mục | Nội dung |
| --- | --- |
| `figures/` | 12 hình PNG 300 dpi, đúng tên như trong luận văn (`FIG_4_4_Calibration_ROC.png`…) |
| `results/` | JSON gốc của từng bước: nguồn của mọi bảng và mọi con số |
| `tables/` | Mỗi bảng một tệp CSV (UTF-8, mở được bằng Excel) và `TongHop_BangSo.xlsx` có sheet mục lục |
| `SoT_SoLieuChuan.md` | Tóm tắt các con số then chốt, để đối chiếu với `docs/SoT_v3_SoLieuChuan.md` |
| `work/` | Thư mục làm việc và nhật ký `*.log` của từng bước |

Kiểm tra tái lập: chạy bản đầy đủ rồi so `outputs/SoT_SoLieuChuan.md` với `docs/SoT_v3_SoLieuChuan.md` (bỏ qua 3 dòng đầu). Hai tệp phải giống nhau (đã kiểm tra trên Python 3.13 cho bản 3.1). Môi trường gốc là Python 3.11; trên phiên bản Python khác, các số từ mô hình học máy có thể lệch ở chữ số thập phân cuối, kết luận không đổi.

## Chạy trên Google Colab

1. Vào <https://colab.research.google.com> → **File → Open notebook → GitHub**.
2. Dán `nguyenchuise/ISE_Thesis_LuanVan`, chọn nhánh `claude/gracious-faraday-9skcll` (hoặc `main` sau khi đã gộp), mở `MaNguon_Python/Colab_ChayLuanVan.ipynb`.
3. Chạy lần lượt từng ô (Shift + Enter):
   1. tải mã nguồn từ GitHub;
   2. cài thư viện;
   3. chạy toàn bộ (`QUICK = True` để thử, `False` để có số khớp luận văn);
   4. xem số liệu chuẩn và 12 hình;
   5. xem một bảng số;
   6. tải `KetQua_LuanVan.zip` về máy.

Không dùng notebook cũng được: tạo notebook trống rồi chạy

```python
!git clone --depth 1 -b claude/gracious-faraday-9skcll https://github.com/nguyenchuise/ISE_Thesis_LuanVan.git
%cd ISE_Thesis_LuanVan/MaNguon_Python
!pip install -q -r requirements.txt
!python run_all.py
```

## Lưu ý về dữ liệu

Hai tệp CSV đã được chuẩn hóa, ẩn danh hóa và tiêm nhiễu theo yêu cầu bảo mật của doanh nghiệp. Kết luận định tính (thứ tự khâu, dấu hệ số, cấu trúc biến động) bền hơn từng con số tuyệt đối. Kết quả §5.3 là mô phỏng phản thực dựa trên mô hình, không phải quan sát.

Phần biên soạn tệp Word của luận văn (JavaScript, thư viện `docx`) nằm ở `src/` và không cần cho việc tái lập số liệu.
