# Pha 1 — Kịch bản short-form, kiểm chứng và đặc tả dựng hình

Nguồn trong session: `ChuThaiNguyen_LuanVan_v3.0.docx/.pdf` (82 trang PDF, viết tắt **LV3 tr.N** = số trang trong file PDF), `docs/SoT_v3_SoLieuChuan.md` (**SoT**), `00_START_HERE.md` (**START**), `docs/BanGiao_v3.0_DuLieuV3.md` (**BG3**), `docs/BanGiao_HuongMoi_SauReview.md` (**BG2**), `docs/TongQuan_BaoVe_LuanVan.html` (**HTML-TQ**), `src/*.py`, `src/run_all.sh`, lịch sử git. Repo **không có file PPTX nào**, xem G-2.

Quy ước số: mọi số tuyệt đối về volume, tiền, markup và win rate đều được chuẩn hoá thành chỉ số (index) hoặc tỷ lệ tương đối. Số gốc nằm ở mục G (nhóm [ẨN]).

---

## A. 5 hook

Đã lọc theo nguyên tắc Humanizer: câu nói, động từ mạnh, không sáo ngữ, không "bạn có biết", không dấu chấm than.

| # | Hook (≤12 từ) | Giật (1–5) | Đúng 100% theo file? |
|---|---|---|---|
| H1 | **Ít hay nhiều đối thủ, giá báo vẫn gần như y hệt.** | 4 | **Có.** Markup theo 3 tầng cạnh tranh chỉ chênh 0,35 điểm % (LV3 tr.13, Bảng 1.2); hồi quy ln markup theo ln N có b = −0,0033, p = 0,169, không bác bỏ b = 0 (LV3 tr.54, Bảng 4.14) |
| H2 | Mô hình "thông minh" thua một giả dược tăng giá đồng loạt. | 5 | **Gần đúng (95%).** CBPO + λ(Q) thấp hơn giả dược 0,18 điểm % (LV3 tr.55, §4.3.6). "Thông minh" chỉ là cách nói. Không được thêm "của tôi" khi chưa có [CONFIRM-7] |
| H3 | Gần 4/10 báo giá trễ hạn. Lời giải không nằm ở giá. | 4 | **Có.** 37,67% vi phạm SLA (LV3 tr.14); mọi chính sách chỉ đổi giá đều giữ nguyên tỷ lệ vi phạm (LV3 tr.55 và tr.58, Bảng 4.17) |
| H4 | Giữ cách tính giá, chỉ đổi thứ tự: mô phỏng lời hơn. | 3 | **Có, nhờ chữ "mô phỏng".** Riêng phân luồng P5 − P2 (cùng chính sách giá CBPO) cho +2,40 / +7,10 điểm % (LV3 tr.58, Bảng 4.18) |
| H5 | Tôi đặt bài toán. AI viết code. Giả dược phán xử. | 3 | **Chờ [CONFIRM-3].** Lịch sử git cho thấy AI viết code; phân vai "tôi đặt bài toán" cần anh xác nhận |

**Chọn H1:** đúng 100% mà không phụ thuộc mục CONFIRM nào, người ngoài ngành hiểu ngay, và dẫn thẳng vào phần vấn đề. H2 để dành làm hook cho bản A/B thumbnail hoặc bản YouTube.

---

## B. Kịch bản Shorts 60 giây (hook H1)

Nhịp đọc khoảng 4,8–5 âm tiết/giây. Mã V1…V14 dùng để tra trong bảng E. Mã S01…S08 là cảnh Remotion, R1…R5 là cảnh quay màn hình, cả hai ở mục F.

| Timecode | Voiceover (giọng anh, đã qua Humanizer) | Text on screen | Visual & Nguồn | Hiệu ứng & âm thanh |
|---|---|---|---|---|
| **0:00–0:03** Hook | V1: "Ít hay nhiều đối thủ, giá báo vẫn gần như y hệt." | **ÍT hay NHIỀU đối thủ → giá GẦN NHƯ Y HỆT** | **S01** (Remotion): hai đường index. Markup 100 → 99,9 → 99,7 (phẳng, màu chữ); tỷ lệ thắng 100 → 83,9 → 70,5 (rơi, màu nhấn). Nguồn: LV3 tr.13 Bảng 1.2, Hình 1.1, re-skin | Cắt vào ngay frame 0, không intro. Đường markup vẽ trước, đường win rate rơi theo nhịp tiếng "y hệt". SFX: "thud" trầm |
| **0:03–0:06** Vấn đề | V2: "Đây là một doanh nghiệp phân phối công nghiệp B2B. Mỗi báo giá đi qua bốn khâu." | Sales → WBS → Pricing → Supply Chain | **S02a**: pipeline 4 ô, mỗi ô sáng lần lượt. Nguồn: LV3 tr.12 §1.1 | Whoosh ngắn mỗi ô (4 tick) |
| **0:06–0:10** | V3: "Gần 4 trên 10 hồ sơ trễ hạn 7 ngày. Khâu chậm nhất là Pricing, khâu tính giá." | **≈ 4/10 hồ sơ trễ hạn 7 ngày** · Pricing: trung vị 2,1 ngày | **S02b**: 10 chấm, 4 chấm đổi màu nhấn; bar trung vị theo khâu (0,8 / 1,7 / **2,1** / 1,2 ngày), ô Pricing phóng to. Nguồn: LV3 tr.14 §1.2.3, Hình 1.2 | Tiếng đồng hồ tích tắc nền, dừng đột ngột ở ô Pricing |
| **0:10–0:15** Ý tưởng thô | V4: "Ý tưởng ban đầu của tôi chỉ có một dòng: chậm thì mất đơn, giá thì không nhìn đối thủ." | "chậm → mất đơn?" / "giá ≠ đối thủ?" | **S03** (Remotion, nét vẽ tay trên nền trắng, gắn nhãn nhỏ "minh hoạ dựng lại"), hoặc footage bảng/giấy thật nếu có [CONFIRM-6]. Nguồn: LV3 tr.13–15 §1.2.2–1.2.4 | Âm bút dạ, nhạc nền hạ xuống |
| **0:15–0:20** | V5: "Tôi ngờ hai chuyện này dính nhau, vì người tính giá cũng là nút thắt thời gian. Lúc đó chưa có con số nào." | **Cùng một nguồn lực** · *chưa có số* | S03 tiếp: mũi tên nối hai dòng, khoanh chữ "Pricing". Nguồn: LV3 tr.14–15 §1.2.3–1.2.4 | Một nốt "ping" khi khoanh |
| **0:20–0:27** AI nâng tầm, bước 1: đặt bài toán | V6: "Bước một, đặt bài toán: chẻ ba. Dự báo thời gian, dự báo thắng thua, tối ưu giá. Luật cho AI: không bịa dữ liệu." | **① ĐẶT BÀI TOÁN** · BT1 thời gian · BT2 thắng/thua · BT3 giá · **Luật: không bịa dữ liệu · mô phỏng ghi rõ là mô phỏng · báo cả kết quả âm** | **R1** (quay màn hình prompt thật ở START §5, chỉ phần "Năm nguyên tắc"; FFmpeg che theo F-1) + **S04** overlay 3 chip. Nguồn: START §5; LV3 tr.3 (Tóm tắt) | Gõ phím nhanh, chip bật lên theo từng ý |
| **0:27–0:32** bước 2: mô hình hoá | V7: "Bước hai, AI viết code. Một lệnh, chừng mười bảy phút, mọi con số kết quả tính lại từ dữ liệu." | **② MÔ HÌNH HOÁ** · 13 bước · ~17 phút · AUC ngoài mẫu 0,78 | **R2** (timelapse terminal `bash src/run_all.sh`, các dòng "== 1/12 …" chạy tới "== SoT"; FFmpeg tăng tốc và che theo F-1) + **S05** chip số. Nguồn: `src/run_all.sh`; START §1 ("~17 phút"); LV3 tr.48 (AUC) | Nhạc tăng nhịp, tiếng "tick" mỗi bước |
| **0:32–0:36** bước 3: kiểm chứng | V8: "Bước ba, kiểm chứng. Mô hình tăng giá theo độ dài hàng đợi trông lời hơn một điểm." | **③ KIỂM CHỨNG** · CBPO 13,91% → +λ(Q) **14,96%** (+1,05) | **S06a**: hai bar mọc lên; nhãn "+1,05 điểm" màu nhấn. Có thể chèn 1,5 s **R3** (code giả dược `src/ch4_bt3.py:123–125`). Nguồn: LV3 tr.52 Bảng 4.13; tr.55 §4.3.6 | "Ding" thắng nhỏ |
| **0:36–0:40** | V9: "Tôi đặt nó cạnh một giả dược tăng giá đồng loạt. Giả dược còn nhỉnh hơn." | **Giả dược 15,14%** · Phần "thông minh" đóng góp: **−0,18 điểm** | **S06b**: bar thứ ba (giả dược) mọc cao hơn, bar λ(Q) chuyển xám, đóng dấu "−0,18". Nguồn: LV3 tr.55 §4.3.6; SoT §4 | Record-scratch. Khoảnh khắc "wow" số 1 |
| **0:40–0:44** Kết quả | V10: "Nghĩa là đòn bẩy không nằm ở giá. Nó nằm ở thứ tự xử lý hồ sơ." | **Đòn bẩy = THỨ TỰ, không phải GIÁ** | **S07a**: chữ "GIÁ" gạch đi, "THỨ TỰ" trượt vào. Nguồn: LV3 tr.58 ("giá không giải phóng hàng đợi"); tr.75 §6.3 Nguyên tắc 1–2 | Bass drop nhẹ |
| **0:44–0:50** before → after | V11: "Trong mô phỏng, ưu tiên hồ sơ còn kịp hạn thì lời hơn giả dược tới 6,6 điểm, hồ sơ trễ giảm tới 14%." | **TRƯỚC:** ai đến trước làm trước · **SAU:** làn nhanh cho hồ sơ còn kịp hạn · Lợi nhuận ròng vs giả dược **+1,9 → +6,6 điểm** · Hồ sơ trễ (index) **100 → 96 → 86** · nhãn cố định góc trên: **MÔ PHỎNG** | **S07b**: màn chia đôi, hàng đợi FIFO và hàng đợi 2 làn chạy song song; bên dưới là motion chart 2 kịch bản C1/C2 có thanh sai số KTC 95%. Nguồn: LV3 tr.58 Bảng 4.17–4.18; tr.59 Bảng 4.19 | Khoảnh khắc "wow" số 2. Swoosh khi đổi sang "SAU", số đếm lên |
| **0:50–0:52** | V12: "Đây là mô phỏng. Thiết kế A/B đã có, chưa chạy thật." | **A/B: đã thiết kế · chưa chạy** | **S07c**: thẻ trạng thái, icon đồng hồ. Nguồn: LV3 tr.57 ("Lưu ý về bản chất bằng chứng"); tr.64 Bảng 4.22; tr.75 Bảng 6.3 | Nhạc lùi xuống |
| **0:52–0:57** Bài học | V13: "AI giúp tôi làm nhanh, kiểm nhanh. Còn câu hỏi đúng thì đến từ người hiểu quy trình." | **AI: làm nhanh · kiểm nhanh** / **Người: hỏi đúng** | **S08a**: typography 2 dòng, dòng 2 màu nhấn. Nguồn: tổng hợp từ START §5 và LV3 tr.25, tr.55 | Im nhạc 0,3 s trước dòng 2 |
| **0:57–1:00** CTA | V14: "Comment MODEL, tôi gửi cách đặt bài toán." | **Comment "MODEL"** | **S08b**: ô comment giả lập (trung tính, không logo nền tảng), chữ MODEL tự gõ | Pop. Frame cuối nối mượt về frame đầu để loop |

---

## C. Bản YouTube 90–120 giây (≈ 2:00, 16:9)

Giữ V1–V14 (sửa nhẹ cho bản ngang), thêm Y1–Y12. Đoạn "AI đề xuất sai" chiếm 0:50–1:22.

| Timecode | Voiceover | Text on screen | Visual & Nguồn | Hiệu ứng & âm thanh |
|---|---|---|---|---|
| 0:00–0:03 | V1 | như B | S01 bản 16:9 | như B |
| 0:03–0:12 | V2 + V3 + Y1: "Đội định giá ra hàng chục quyết định mỗi ngày. Từng cái thì nhỏ, cộng lại thì lớn." | "hàng chục quyết định giá / ngày" | S02a–b 16:9. Nguồn: LV3 tr.12–13 §1.2.1 ([ẨN] số gốc, xem G) | như B |
| 0:12–0:24 | V4 + V5 + Y2: "Đề tài kế thừa từ phần nghiên cứu trước đó của tôi trên cùng bộ dữ liệu. Lần này tôi muốn trả lời bằng kiểm định, không bằng cảm giác." | "Kế thừa nền tảng → kiểm định giả thuyết" | S03. Nguồn: LV3 tr.14–15 §1.3, Bảng 1.3 | như B |
| 0:24–0:34 | V6 + V7 | như B | R1, R2, S04, S05 | như B |
| 0:34–0:42 | Y3: "Mô hình thắng thua cho AUC khoảng 0,78 ngoài mẫu. Giá và năng lực nhà cung cấp nặng ký nhất. Hàng đợi càng dài, xác suất thắng càng thấp, nhưng đó là liên hệ, chưa phải nhân quả." | AUC 0,78 · β giá +0,84 · β hàng đợi −0,22 · *liên hệ có điều kiện* | **S09**: coefficient plot (dot + KTC). Nguồn: LV3 tr.3 (Tóm tắt), tr.48 §4.2.1; SoT §3 | Tick nhẹ từng hệ số |
| 0:42–0:50 | V8 + V9 | như B | S06a–b, R3 | như B |
| **0:50–0:55** AI sai | Y4: "Có một chỗ AI làm sai, và đó là đoạn tôi học được nhiều nhất." [CONFIRM-8] | **Khi AI sai** | **S10a**: thẻ tiêu đề, nền trắng, gạch chân màu nhấn | Nhạc tắt hẳn |
| 0:55–1:03 | Y5: "Để xếp thứ tự hồ sơ, bản đầu tiên lấy nguyên quy tắc bid-price trong sách revenue management: giá trị thấp hơn giá bóng thì cho xuống làn chậm." | **Quy tắc G1 (sách giáo khoa):** V < giá bóng → làn chậm | **R4** (comment code `src/ch4_sim.py:81–83`) + S10b sơ đồ ngưỡng. Nguồn: LV3 tr.24–25 §2.2.4; tr.60 "Vì sao biến thể G1 kém hơn"; BG3 §3 | Gõ phím |
| 1:03–1:10 | Y6: "Quy tắc đó viết cho chuyện nhận hay từ chối. Ở đây không ai từ chối báo giá. Hồ sơ bị hoãn vẫn phải làm, và vẫn trễ." | **Từ chối ≠ Hoãn** · hoãn = chi phí trễ vẫn còn | **S10c**: hai nhánh. "Từ chối" giải phóng năng lực; "Hoãn" đẩy hồ sơ vòng lại và vẫn trễ. Nguồn: LV3 tr.25 (đoạn cuối §2.2.4); tr.60 | Khoảnh khắc "hiểu quy trình". Một nốt piano |
| 1:10–1:15 | Y7: "Khi phạt trễ hạn nặng lên, quy tắc này đổi dấu ở 15 trên 30 ô tham số." | **G1 âm ở 15/30 ô** | **S10d**: heatmap 5×6, ô âm tô đậm dần. Nguồn: SoT §5; START §7; LV3 tr.60–61 §4.4.4 | Buzz nhỏ |
| 1:15–1:22 | Y8: "Tôi đổi sang chỉ số ưu tiên tính luôn chi phí trễ của chính hồ sơ đó. Bản mới dương ở cả 30 trên 30 ô. Bản sai vẫn nằm trong luận văn, không giấu." | **G2 (ATC) dương 30/30 ô** · *cả G1 và G2 đều được báo cáo* | **S10e**: heatmap lật sang 30/30 màu nhấn; R4 phần comment G2 (`src/ch4_sim.py:84–86`). Nguồn: SoT §5; BG3 §3 ("cả hai đều được báo cáo"); LV3 tr.58 Bảng 4.17 (dòng P7) | Swoosh rồi chord sáng |
| 1:22–1:26 | V10 | như B | S07a | như B |
| 1:26–1:36 | V11 + Y9: "Một phần tư hồ sơ đáng giá nhất được chờ ít hơn, từ một phần tư ngày tới gần một ngày. Đổi lại, hồ sơ giá trị thấp chờ lâu hơn." | Top 25%: **−0,25 / −0,86 ngày** · Bottom 25%: **+0,18 / +0,66 ngày** · **MÔ PHỎNG** | S07b bản 16:9 + **S11** (dumbbell chart thời gian chờ). Nguồn: LV3 tr.59 Bảng 4.19 | Số đếm |
| 1:36–1:46 | Y10: "Muốn giảm trễ sâu hơn thì phải giảm việc, ví dụ số lần làm rõ bản vẽ, biến nặng nhất ở cả bốn khâu." + V12 + Y11: "Riêng A/B ba nhánh cho phần giá cần khoảng bảy tháng rưỡi." | Làm rõ bản vẽ: **+0,62 ngày/lần** ở Pricing · A/B 3 nhánh ≈ 7,5 tháng · **chưa chạy** | **S12**: bar hệ số theo khâu + thẻ A/B. Nguồn: LV3 tr.44 Bảng 4.3; tr.75 §6.3 Nguyên tắc 4; tr.64 Bảng 4.22 | Nhạc lùi |
| 1:46–1:56 | V13 + Y12: "Prompt hay đến mấy cũng không biết hồ sơ bị hoãn thì vẫn trễ. Người làm quy trình thì biết." | như B + dòng phụ "hoãn ≠ từ chối" | S08a | Im 0,3 s |
| 1:56–2:00 | V14 | như B | S08b + end screen 16:9 (2 ô video đề xuất, nền trắng) | Pop |

---

## D. Caption & tiêu đề

- **Caption TikTok** (134 ký tự): `Giá báo gần như không đổi dù đối thủ nhiều hay ít. Tôi đặt bài toán, AI viết code, một giả dược kiểm chứng. Đòn bẩy thật nằm chỗ khác.`
- **Hashtag:** `#AI #PhanTichDuLieu #KySuHeThong #B2B #ChuoiCungUng`
- **Tiêu đề YouTube Shorts** (58 ký tự): `Giá báo đứng yên, hồ sơ trễ hạn: AI giúp tôi tìm ra vì sao`

Câu "AI viết code" trong caption cũng chờ [CONFIRM-3].

---

## E. Bảng kiểm chứng

Rủi ro: **BM** = bảo mật, **HT** = học thuật, **PĐ** = phóng đại. Mức: Thấp / TB / Cao.

| Mã | Câu trong clip | Nguồn (file + trang/mục) | Đã ẩn danh? | Rủi ro |
|---|---|---|---|---|
| V1 | Ít hay nhiều đối thủ, giá báo vẫn gần như y hệt. | LV3 tr.13 §1.2.2 Bảng 1.2; tr.54 Bảng 4.14 (b = −0,0033, p 0,169) | Có. Markup tuyệt đối 1,27 → index 100/99,9/99,7 | PĐ Thấp ("gần như"). BM Thấp |
| S01 | Win rate index 100 → 83,9 → 70,5 | Tính từ Bảng 1.2 (74,94 / 62,84 / 52,84%) chia cho tầng Low | Có (index) | BM Thấp: không lộ mức win rate tuyệt đối |
| V2 | Doanh nghiệp phân phối công nghiệp B2B; báo giá qua bốn khâu | LV3 tr.12 §1.1 | Có. Không tên công ty | Thấp |
| V3 | Gần 4/10 hồ sơ trễ hạn 7 ngày; Pricing chậm nhất | LV3 tr.14 §1.2.3 (37,67%; trung vị Pricing 2,1 ngày) | Làm tròn thành "≈4/10" | BM TB: SLA 7 ngày và tỷ lệ trễ là KPI vận hành [CONFIRM-10] |
| V4 | Ý tưởng ban đầu chỉ có một dòng… | LV3 tr.13–14 (hai bất thường); tr.14–15 §1.3 (kế thừa) | — | HT/PĐ TB: diễn tả quá trình nghĩ, cần anh xác nhận [CONFIRM-6] |
| V5 | Người tính giá cũng là nút thắt thời gian; chưa có số | LV3 tr.14 §1.2.3 ("là cùng một nguồn lực"), tr.15 §1.2.4 | — | Thấp. "Chưa có số" chờ [CONFIRM-6] |
| V6 | Chẻ ba bài toán; luật cho AI: không bịa dữ liệu | LV3 tr.3 (Tóm tắt); START §5 (prompt, nguyên tắc 1–5) | Che tên, MSSV, GVHD trong R1 | HT TB: không quay dòng đầu prompt (xem G-9) |
| V7 | AI viết code; một lệnh ~17 phút; mọi con số kết quả tính lại từ dữ liệu | Git log (commit e3a5c4d, tác giả Claude); `src/run_all.sh`; START §1 ("~17 phút", "mọi con số… do JS đọc từ JSON") | — | HT Cao nếu vai trò AI mô tả thiếu hoặc lệch [CONFIRM-3] |
| V7 | AUC ngoài mẫu 0,78 | LV3 tr.3, tr.48; SoT §3 (0,7808) | Chỉ số mô hình | Thấp |
| V8 | Tăng giá theo hàng đợi trông lời hơn một điểm | LV3 tr.52 Bảng 4.13 (13,91 → 14,96%); tr.55 §4.3.6 (+1,05) | Chỉ % uplift, bỏ cột USD | PĐ Thấp. Cần chú thích "lợi nhuận kỳ vọng theo mô hình" |
| V9 | Giả dược tăng giá đồng loạt còn nhỉnh hơn | LV3 tr.55 (15,14%; −0,18 điểm) | Có | Thấp. "Tôi đặt" chờ [CONFIRM-7] |
| V10 | Đòn bẩy không nằm ở giá mà ở thứ tự xử lý | LV3 tr.58 (P2, P3, P6 giữ vi phạm 37,67%; "giá bóng tạo giá trị khi điều khiển THỨ TỰ"); tr.75 §6.3 | — | PĐ TB: kết luận dựa trên mô phỏng. Đã chặn bằng V12 và nhãn MÔ PHỎNG |
| V11 | Trong mô phỏng: lời hơn giả dược tới 6,6 điểm; hồ sơ trễ giảm tới 14% | LV3 tr.58 Bảng 4.18 (P4 − P3: +1,91 C1 / +6,56 C2); Bảng 4.17 (36,0% / 32,2%) → giảm tương đối 4,4% / 14,5% | Có (điểm %, index) | PĐ TB: "tới" là cận trên (C2). Màn hình bắt buộc hiện cả dải 1,9–6,6 và nhãn MÔ PHỎNG |
| V12 | Đây là mô phỏng; A/B đã thiết kế, chưa chạy | LV3 tr.57 (lưu ý bản chất bằng chứng); tr.64 Bảng 4.22; tr.75 Bảng 6.3 | — | Thấp. Phân loại A/B = (c) đề xuất chưa chạy [CONFIRM-5] |
| V13 | AI làm nhanh, kiểm nhanh; câu hỏi đúng từ người hiểu quy trình | Quan điểm, minh hoạ bằng LV3 tr.25 và tr.60 (hoãn ≠ từ chối) | — | HT Thấp. Là ý kiến, không phải số liệu |
| V14 | CTA "MODEL" | — | — | Cần chuẩn bị sẵn tài liệu gửi đi (xem G-13) |
| Y1 | Hàng chục quyết định giá mỗi ngày | LV3 tr.12–13 Bảng 1.1 (38,6/ngày) | Có (gốc [ẨN]) | BM TB: chỉ dấu volume [CONFIRM-10] |
| Y2 | Kế thừa nghiên cứu trước trên cùng bộ dữ liệu | LV3 tr.14–15 §1.3 Bảng 1.3 | — | Thấp |
| Y3 | AUC 0,78; giá, năng lực NCC nặng nhất; hàng đợi là liên hệ, chưa phải nhân quả | LV3 tr.3, tr.48–50; SoT §3; BG3 §2.4 | — | HT TB: β hàng đợi nhạy với 2,3% nhãn đã đối soát (BG3 §2.4). Câu "chưa phải nhân quả" là bắt buộc |
| Y4 | Có một chỗ AI làm sai | Chưa có file nào ghi ai đề xuất G1 | — | HT/PĐ Cao nếu không đúng [CONFIRM-8] |
| Y5 | Bản đầu dùng quy tắc bid-price: giá trị < giá bóng → làn chậm | LV3 tr.24–25 §2.2.4; tr.60; `src/ch4_sim.py:82–83`; BG3 §3 ("G1 được thử trước") | — | Thấp |
| Y6 | Quy tắc cho nhận/từ chối; hồ sơ hoãn vẫn phải làm, vẫn trễ | LV3 tr.25 ("từ chối giải phóng năng lực, còn hoãn chỉ dời chi phí chờ"); tr.60 | — | Thấp |
| Y7 | G1 đổi dấu ở 15/30 ô tham số | SoT §5; START §7 | — | Thấp. Chỉ áp dụng cho kịch bản C1 |
| Y8 | G2 dương 30/30 ô; bản sai vẫn nằm trong luận văn | SoT §5; BG3 §3; LV3 tr.58 (P7) | — | Thấp. "Tôi đổi" chờ [CONFIRM-8] |
| Y9 | Top 25% chờ ít hơn 0,25–0,86 ngày; bottom 25% chờ lâu hơn | LV3 tr.59 Bảng 4.19 | Đơn vị ngày | Thấp |
| Y10 | Làm rõ bản vẽ là biến nặng nhất ở cả 4 khâu | LV3 tr.44 Bảng 4.3 (0,619 ngày/lần ở Pricing); tr.75 Nguyên tắc 4 | — | Thấp |
| Y11 | A/B 3 nhánh cần ~7,5 tháng | LV3 tr.64 Bảng 4.22 | — | Thấp. Con số này cho chỉ tiêu lợi nhuận, uplift 14% |
| Y12 | Prompt không biết hồ sơ bị hoãn vẫn trễ | Quan điểm, dựa trên LV3 tr.25 | — | HT Thấp |

---

## F. Kế hoạch sản xuất kỹ thuật

### F-0. Design tokens (dùng chung Remotion và FFmpeg)

| Token | Giá trị | Vai trò |
|---|---|---|
| `bg` | `#FFFFFF` | Nền |
| `ink` | `#111827` | Chữ chính, đường "trước" |
| `accent` | `#2563EB` | **Màu nhấn duy nhất**: số chính, đường "sau", highlight [CONFIRM-11] |
| `muted` | `#6B7280` | Chữ phụ (trung tính, không tính là màu nhấn) |
| `grid` | `#E5E7EB` | Lưới, khung card, thanh sai số |
| Font | Be Vietnam Pro (600/800), JetBrains Mono cho số và code | Có đủ dấu tiếng Việt; tải qua `@remotion/google-fonts` |
| Compositions | `ShortV` 1080×1920 @30fps, 1800 frame · `YouTubeH` 1920×1080 @30fps, 3600 frame | |
| Safe zone 9:16 | trên 160 px, dưới 480 px, phải 140 px | Tránh UI TikTok/Shorts |
| Phụ đề | burn-in từ Remotion, tối đa 2 dòng × 16 ký tự/từ nhóm, chữ `ink` trên nền `#FFFFFF` 90% | |

### F-1. Cảnh quay màn hình cần che/cắt (FFmpeg)

Chuẩn quay: OBS 1920×1080 @30fps, VS Code hoặc terminal font 20 px, đóng sidebar và thanh tab, theme sáng. **Toạ độ dưới đây là vùng dự kiến theo bố cục chuẩn quay trên; đo lại sau khi quay (G-14).** Với chữ, ưu tiên khối đặc (`drawbox t=fill`) thay vì blur: blur nhẹ trên chữ to có thể đọc lại được.

| Cảnh | Nội dung quay | Khoảng giữ (trong file thô) | Vùng cần che (x, y, w, h @1920×1080) | Cách xử lý |
|---|---|---|---|---|
| **R1** | `00_START_HERE.md` §5, **chỉ từ dòng "Năm nguyên tắc bắt buộc" đến hết 5 nguyên tắc** | 0–8 s thô → dùng 6 s | (1) Đoạn prompt đầu (tên, MSSV, trường, GVHD, cụm "agent thực hiện luận văn"): tốt nhất **không đưa vào khung hình**; nếu lọt thì `0,140,1920,120` · (2) thanh tiêu đề cửa sổ / breadcrumb đường dẫn: `0,0,1920,48` · (3) Drive ID ở §2 nếu cuộn qua: `0,0,1920,1080` trong khoảng đó, cắt bỏ | trim + drawbox |
| **R2** | Terminal chạy `bash src/run_all.sh` (~17 phút) | toàn bộ → timelapse 5 s | (1) Prompt shell `user@host:path`: `0,0,900,40` mỗi dòng prompt · (2) Log pip/npm (đường dẫn hệ thống): cắt bỏ 0–20 s đầu | `setpts=PTS/200`, trim, drawbox |
| **R3** | `src/ch4_bt3.py` dòng 118–129 (CBPO, λ(Q), giả dược) | 3 s | Thanh tiêu đề, breadcrumb: `0,0,1920,48`; minimap và status bar (tên nhánh, tài khoản): `1800,48,120,1032` và `0,1050,1920,30` | crop vùng code + drawbox |
| **R4** | `src/ch4_sim.py` dòng 80–87 (comment G1/G2), chỉ bản YouTube | 8 s | như R3 | như R3 |
| **R5** (tuỳ chọn) | Màn hình phiên Claude Code có prompt hoặc diff thật | 4 s | (1) Sidebar danh sách phiên: `0,0,320,1080` · (2) Avatar, email tài khoản: `1680,0,240,64` · (3) Tên repo/owner trên header: `320,0,900,56` · (4) Mọi URL `claude.ai/code/session_…` | drawbox |
| **Không quay** | Bìa luận văn (tên, MSSV, GVHD, trường); danh sách commit GitHub (tác giả, nội dung "Viết lại Chương 1–6", xem G-3); CSV gốc (cột `Sold-To Party`, `Cust. Name`, `Material`, `Submission`, `Offered_Price`, `Target_Price`, `Avg_PFEP`, `Tooling_Cost`, `Market_Reserve_Bound`); Bảng 4.13 và 4.17 bản gốc (cột USD) | — | — | Thay bằng cảnh Remotion |

Lệnh mẫu (Pha 2 sẽ điền toạ độ đã đo):

```bash
# R1: cắt 6 s, che bằng khối đặc màu ink trong khoảng 0–6 s
ffmpeg -ss 00:00:01 -t 6 -i R1_raw.mp4 -vf "drawbox=x=0:y=0:w=1920:h=48:color=0x111827@1:t=fill,drawbox=x=0:y=140:w=1920:h=120:color=0x111827@1:t=fill:enable='between(t,0,6)'" -an -c:v libx264 -crf 18 -pix_fmt yuv420p R1_clean.mp4
```

```bash
# R2: bỏ 20 s đầu, timelapse ~17 phút thành ~5 s, che dòng prompt shell
ffmpeg -ss 00:00:20 -i R2_raw.mp4 -vf "setpts=PTS/200,fps=30,drawbox=x=0:y=0:w=900:h=40:color=0x111827@1:t=fill" -an -c:v libx264 -crf 18 -pix_fmt yuv420p R2_clean.mp4
```

```bash
# Biến thể pixelate khi cần che vùng ảnh (không phải chữ): thu nhỏ rồi phóng to vùng crop
ffmpeg -i R5_raw.mp4 -filter_complex "[0:v]crop=320:1080:0:0,scale=16:-1,scale=320:1080:flags=neighbor[p];[0:v][p]overlay=0:0" -an -c:v libx264 -crf 18 -pix_fmt yuv420p R5_clean.mp4
```

```bash
# Kiểm tra che: trích 2 frame/giây để soát bằng mắt trước khi đưa vào Remotion
mkdir -p qc_R1 && ffmpeg -i R1_clean.mp4 -vf fps=2 qc_R1/%04d.png
```

```bash
# Hậu kỳ cuối sau khi Remotion render: chuẩn loudness -14 LUFS cho TikTok/YouTube, faststart
ffmpeg -i ShortV_render.mp4 -af "loudnorm=I=-14:TP=-1.5:LRA=11" -c:v copy -c:a aac -b:a 192k -movflags +faststart ShortV_final.mp4
```

Clip màn hình giữ nguyên 16:9. Remotion đặt clip vào card (`<OffthreadVideo>`) trong khung 9:16, nên không cần crop 9:16 bằng FFmpeg.

### F-2. Cảnh đồ họa dựng bằng Remotion

| Cảnh | Shorts (frame @30fps) | Component đề xuất | Mô tả chuyển động | Dữ liệu |
|---|---|---|---|---|
| S01 | 0–90 | `<IndexLineCompare>` | Trục x 3 tầng (Ít/Vừa/Nhiều). Đường `ink` (markup) vẽ bằng `evolvePath` 0–40; đường `accent` (win rate) 30–80, `spring` damping 12 khi rơi | `hook` |
| S02a | 90–180 | `<PipelineSteps>` | 4 ô, mỗi ô bật sáng cách nhau 15 frame | `process.stages` |
| S02b | 180–300 | `<DotShare>` + `<StageBars>` | 10 chấm, 4 chấm chuyển `accent`; bar ngang trung vị ngày, Pricing scale 1,15 | `process` |
| S03 | 300–600 | `<SketchBoard>` | Nét vẽ tay (stroke-dashoffset), mũi tên nối, khoanh "Pricing". Nhãn "minh hoạ dựng lại" 18 px `muted` | text tĩnh |
| S04 | 600–810 | `<VideoCard src=R1_clean>` + `<RuleChips>` | Card video ở 55% chiều cao; 3 chip trượt lên, cách 20 frame | `rules` |
| S05 | 810–960 | `<VideoCard src=R2_clean>` + `<StatChips>` | Chip "13 bước", "~17 phút", "AUC 0,78" đếm số bằng `interpolate` | `compute` |
| S06a/b | 960–1200 | `<PlaceboBars>` | Bar CBPO → bar +λ(Q) với nhãn "+1,05" (`accent`) → bar giả dược mọc cao hơn ở frame 1110, bar λ(Q) chuyển `muted`, tem "−0,18" | `placebo` |
| S07a | 1200–1320 | `<StrikeSwap>` | Gạch "GIÁ", trượt "THỨ TỰ" | — |
| S07b | 1320–1500 | `<QueueBeforeAfter>` + `<MetricBars>` | Trái: hàng FIFO (chấm chạy đều). Phải: 2 làn, chấm còn kịp hạn đi làn nhanh. Dưới: bar C1/C2 kèm thanh KTC 95%, breach index 100 → 95,6 → 85,5. Nhãn "MÔ PHỎNG" ghim góc trên trái suốt cảnh | `result` |
| S07c | 1500–1560 | `<StatusCard>` | "A/B: đã thiết kế · chưa chạy" | `ab` |
| S08a/b | 1560–1800 | `<KineticLines>` + `<CommentBox>` | 2 dòng chữ; ô comment tự gõ "MODEL"; frame cuối khớp frame 0 để loop | — |
| S09 (YT) | — | `<CoefPlot>` | Dot + KTC cho 4 hệ số | `bt2` |
| S10a–e (YT) | — | `<RuleCompare>` + `<PhaseHeatmap>` | Heatmap 5 (k) × 6 (π) rút gọn hiển thị tổng; G1 15/30 ô âm → G2 30/30 ô dương | `g1g2` |
| S11 (YT) | — | `<DumbbellWait>` | FIFO → G2 cho top/bottom 25% | `wait` |
| S12 (YT) | — | `<StageCoefBars>` + `<StatusCard>` | Hệ số làm rõ bản vẽ theo khâu | `drawing` (lấy từ `bt1_pertask.json` ở Pha 2) |

Dữ liệu đã ẩn danh cho Remotion (`props.json`, mọi số tra được ở bảng E):

```json
{
  "hook": {"tiers": ["Ít", "Vừa", "Nhiều"], "markupIndex": [100, 99.88, 99.73], "winRateIndex": [100, 83.85, 70.51],
           "note": "Index = giá trị tầng / tầng Ít × 100 (LV3 Bảng 1.2)"},
  "process": {"stages": ["Sales", "WBS", "Pricing", "Supply Chain"], "medianDays": [0.8, 1.7, 2.1, 1.2],
              "slaDays": 7, "breachShareLabel": "≈ 4/10"},
  "rules": ["Không bịa dữ liệu", "Mô phỏng ghi rõ là mô phỏng", "Báo cả kết quả âm"],
  "compute": {"steps": 13, "runtimeMin": 17, "aucOOS": 0.78},
  "placebo": {"unit": "% lợi nhuận kỳ vọng so với thực nhận (mô hình)",
              "bars": [{"label": "CBPO", "v": 13.91}, {"label": "CBPO + λ(Q)", "v": 14.96}, {"label": "Giả dược", "v": 15.14}],
              "deltaVsCBPO": 1.05, "deltaVsPlacebo": -0.18, "modelOptimismPct": 1.94},
  "result": {"label": "MÔ PHỎNG", "scenarios": ["C1 thận trọng", "C2"],
             "netProfitVsPlacebo_pp": [1.91, 6.56], "ci95": [[1.13, 2.84], [5.09, 8.62]],
             "breachIndex": {"current": 100, "C1": 95.57, "C2": 85.51}, "fastLaneSharePct": [73.3, 75.8]},
  "ab": {"arms": 3, "monthsForUplift14": 7.5, "status": "đã thiết kế, chưa chạy"},
  "bt2": {"auc": 0.781, "coef": [{"k": "Giá (T/p)", "b": 0.838}, {"k": "Năng lực NCC (SQE)", "b": 0.410},
          {"k": "Hàng đợi", "b": -0.222}, {"k": "TAT dự báo", "b": -0.093}], "note": "liên hệ có điều kiện"},
  "g1g2": {"cells": 30, "G1_negative": 15, "G2_positive": 30, "scenario": "C1"},
  "wait": {"top25_days": [-0.254, -0.863], "bottom25_days": [0.179, 0.659]}
}
```

Ghi chú: S09 chưa có KTC vì SoT không lưu SE; Pha 2 sẽ đọc từ `bt2_model.json` sau khi chạy `run_all.sh`.

---

## G. Mục cần anh xác nhận trước Pha 2

### [CONFIRM]

| Mã | Câu hỏi | Mặc định trong kịch bản |
|---|---|---|
| G-1 | Session này **không có** skill `Humanizer`, `Remotion Agent Skills`, `ffmpeg-skill`. Tôi đã áp dụng nguyên tắc của chúng bằng tay. Anh cài skill hay để tôi viết code Remotion/FFmpeg trực tiếp ở Pha 2? | Viết trực tiếp |
| G-2 | Repo **không có file PPTX**. Nếu slide bảo vệ (có template doanh nghiệp) nằm ở nơi khác, anh tải lên để tôi kiểm. HTML trong `docs/` không có logo hay màu thương hiệu doanh nghiệp | Không dùng slide |
| G-3 | **Vai trò AI.** Git log cho thấy commit do Claude đứng tên gồm: code Python, mô phỏng §4.4, Đặc tả Nash C, **"Viết lại Chương 1–6, Tóm tắt, Abstract"**, bộ build docx, trang HTML, cẩm nang bảo vệ. Anh chọn câu mô tả: (a) "AI viết code và chạy mô phỏng", (b) thêm "và hỗ trợ soạn bản thảo", (c) khác. **Rủi ro học thuật:** Lời cam đoan (LV3 tr.2) không nhắc đến AI. Nên kiểm tra quy định của trường về công bố việc dùng AI, và cân nhắc đăng clip **sau** buổi bảo vệ | (a) |
| G-4 | **"Cuối tuần":** commit duy nhất rơi vào cuối tuần là thứ Bảy 28-11-2026 (vẽ lại Hình 3.1). Không có bằng chứng prototype/demo/dashboard/A/B làm trong cuối tuần | Không dùng chữ "cuối tuần" |
| G-5 | **Loại A/B:** file chỉ có thiết kế và tham số cỡ mẫu → **(c) đề xuất, chưa chạy**. Uplift +13,91% là đánh giá ngoại tuyến bằng mô hình trên tập kiểm tra lịch sử, gần **(b)**. §4.4 là **mô phỏng hàng đợi neo trên 1 kỳ dữ liệu lịch sử**. Anh xác nhận không có thí điểm thật nào tại doanh nghiệp | (c) cho A/B, "mô phỏng" cho §4.4 |
| G-6 | **Ý tưởng thô:** có bản phác thật (giấy, whiteboard, ghi chú) để quay không? Câu "chỉ có một dòng… chưa có số" có đúng với cách anh bắt đầu không? | Dựng lại bằng Remotion, gắn nhãn "minh hoạ dựng lại" |
| G-7 | **Giả dược:** ý tưởng dùng nhánh giả dược là của anh, của GVHD hay do AI đề xuất? | VO "Tôi đặt nó cạnh…". Nếu không phải anh, đổi thành "Đặt nó cạnh…" |
| G-8 | **AI làm sai (bản YouTube):** quy tắc G1 có đúng do AI đề xuất trước, rồi anh sửa thành G2 nhờ hiểu "hoãn ≠ từ chối" không? File chỉ ghi "G1 được thử trước" (BG3 §3) | Nếu không đúng: Y4 → "Có một chỗ bản đầu tiên làm sai", Y8 bỏ chữ "Tôi". Phương án dự phòng: lỗi code λ(Q=30) < λ(Q=20) đã sửa thành đơn điệu (BG2 §3); cần anh xác nhận ai phát hiện |
| G-9 | **Prompt hiển thị:** dùng START §5 (chỉ phần 5 nguyên tắc) hay màn hình một phiên Claude thật? Dòng đầu của prompt ("GVHD và đồng thời là agent thực hiện luận văn") **không nên lên hình** vì mâu thuẫn với thông điệp và có rủi ro học thuật | Chỉ quay 5 nguyên tắc |
| G-10 | **Số vận hành được phép lên hình:** "≈4/10 trễ hạn", SLA 7 ngày, trung vị ngày theo khâu, AUC 0,78, % uplift theo mô hình, điểm % so với giả dược, "hàng chục quyết định/ngày". Có được hiện 37,7% → 36,0% / 32,2% không, hay giữ index 100 → 96 → 86? | Giữ index |
| G-11 | Màu nhấn `#2563EB` có trùng màu thương hiệu doanh nghiệp không? Phương án khác: `#0F766E` | `#2563EB` |
| G-12 | Voiceover dùng giọng anh tự thu (khuyến nghị) hay TTS? | Giọng anh |
| G-13 | CTA "MODEL" sẽ gửi gì: một trang tóm tắt cách đặt bài toán (Bảng 1.3 + 3 bài toán + 5 nguyên tắc), đã ẩn danh? | Tôi soạn ở Pha 2 nếu anh đồng ý |
| G-14 | Sau khi quay R1–R5, gửi file thô để tôi đo lại toạ độ che (bảng F-1 đang là vùng dự kiến) | — |

### [ẨN] — số chỉ tồn tại ở dạng thật (dù đã tiêm nhiễu), không đưa lên clip

| Số gốc | Vị trí | Thay bằng |
|---|---|---|
| 1.500 hồ sơ · 8.249 dòng hàng · 220 khách hàng · 152,5 hồ sơ/tháng · 38,6 quyết định/ngày · ~10.100 quyết định/năm | LV3 tr.3, tr.12–13 Bảng 1.1; HTML-TQ (câu mở đầu) | "hàng chục quyết định giá mỗi ngày", "toàn bộ hồ sơ trong kỳ dữ liệu" |
| Biên lợi nhuận 34,92 USD/mặt hàng; lợi nhuận TB 22,40 USD, SD 23,57 USD/dòng | LV3 tr.13 Bảng 1.1; tr.64 §4.6 | Không dùng |
| Lợi nhuận kỳ vọng theo chính sách (29.706,9 … 35.367,4 USD) | LV3 tr.52 Bảng 4.13 | Chỉ dùng % uplift |
| Chi phí SLA 24.427 / 23.471 / 24.125 USD | LV3 tr.58 Bảng 4.17 | Không dùng |
| Ngưỡng hòa vốn 149 USD; λ hằng số 2,05 USD | LV3 tr.55, tr.75 | Không dùng |
| Markup tuyệt đối 1,2705 / 1,2690 / 1,2671; TB 1,2689; P95 1,3863 | LV3 tr.13, tr.53 | Index 100 / 99,9 / 99,7 |
| Win rate tuyệt đối 63,41%; 74,94 / 62,84 / 52,84% | LV3 tr.3, tr.13 | Index 100 / 83,9 / 70,5 |
| Tỷ lệ vi phạm 37,67% → 36,0% / 32,2% | LV3 tr.14, tr.58 | "≈4/10", index 100 → 96 → 86 (chờ G-10) |
| Mã `Sold-To Party` (dạng 9291xxxxx), mã `Material` 13 chữ số, `Submission` GR…, cột giá trong CSV | `src/HeadView_Workload.csv`, `src/ItemView_Workload.csv` | Không quay. Anh xác nhận các mã này đã được băm/giả lập hay là mã gốc |
| Tên học viên, MSSV, GVHD, tên trường, ID thư mục Drive | LV3 tr.1–2; START §2, §5 | Che hoặc không quay |
