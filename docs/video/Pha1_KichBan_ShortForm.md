# Pha 1 — Kịch bản short-form, kiểm chứng và đặc tả dựng hình · bản 1.1

## Nguồn

| Ký hiệu | File | Ghi chú |
|---|---|---|
| **DA37 tr.N** | `ChuThaiNguyen_DoAnTotNghiep_v3.7.docx` (nhánh `claude/gracious-faraday-9skcll`) | Bản nộp, 125 trang. Số trang lấy từ PDF xuất bằng LibreOffice, khớp số trang trong Mục lục của file |
| **SL n / D n** | `Slide_BaoVe_v3.7.pptx` và `.html` (anh đính kèm) | Hai file trùng từng byte với `HuongDan_BaoVe/Slide_BaoVe_v3.7.*` trên cùng nhánh. HTML và PPTX cùng nội dung. SL 1–16 là slide chính, D1–D5 là slide dự phòng (SL 17–21) |
| **LV3 tr.N** | `ChuThaiNguyen_LuanVan_v3.0.pdf` | Chỉ dùng khi DA37 không có |
| **SoT, START, BG3** | `docs/SoT_v3_SoLieuChuan.md`, `00_START_HERE.md`, `docs/BanGiao_v3.0_DuLieuV3.md` | |
| Code | `MaNguon_Python/` (nhánh gracious-faraday), `src/` | |

Quy ước số: volume, tiền, markup tuyệt đối và win rate tuyệt đối được chuẩn hoá thành index hoặc tỷ lệ tương đối. Số gốc nằm ở mục G, nhóm [ẨN].

## 0. Thay đổi so với bản 1.0

1. **G-1 (skill):** Đọc trực tiếp `SKILL.md` của Humanizer (blader/humanizer v5.0.0), `ffmpeg-skill` và các skill `remotion-*` đã chép vào `.claude/skills`. Đọc PPTX bằng skill pptx. Voiceover được rà lại theo Humanizer (V7, V13, Y3, Y12). Mục F chuyển sang dùng script của ffmpeg-skill (`redact.py`, `cut.py`, `fit.py`, `look.py`, `loudness.py`, `check.py`, `export.py`).
2. **G-2 (slide):** Đã soát deck v3.7, kết quả ở mục F-3. Deck **không có logo hay màu thương hiệu doanh nghiệp**. Template là của trường: logo BK trên cả 21 slide, nền navy `#28166F`, nhấn đỏ `#CC0000`, footer có tên học viên. **Không dùng slide gốc**, chỉ re-skin.
3. **Nguồn chính đổi từ luận văn v3.0 sang đồ án v3.7.** Mọi trích dẫn ở mục B, C, E đã chuyển sang DA37 và SL.
4. **G-3 (vai trò AI):** Lời cam đoan của DA37 (tr.9) đã khai báo: AI "hỗ trợ viết mã nguồn, rà soát phân tích và đánh giá văn bản". Câu V7 sửa thành "AI hỗ trợ viết code", khớp lời khai báo. Rủi ro học thuật hạ từ Cao xuống TB.
5. **Thời gian chạy:** DA37 Phụ lục C (tr.123) ghi `python run_all.py`, khoảng 10–20 phút, 15 bước. V7 đổi từ "chừng mười bảy phút" thành "dưới hai mươi phút". Cảnh R2 quay `run_all.py`.
6. **Thứ tự khâu:** SL2 vẽ Sales → WBS → Supply Chain → Pricing, ghi chú nói hai khâu cuối có thể đổi chỗ. DA37 tr.45 vẫn ghi Pricing trước Supply Chain. Cảnh S02a vẽ "Supply Chain ⇄ Pricing". Độ lệch này ghi ở G-15.
7. **Số mới đã kiểm:**
   - Khoảng tin cậy của phần chênh với giả dược: −0,18 điểm [−0,27; −0,11] (SL9, DA37 tr.81).
   - CBPO +13,91% [9,05; 18,99]; +11,74% so với kỳ vọng của chính mô hình (SL8, DA37 tr.78).
   - AUC khi bỏ biến giá: 0,719 (SL7, DA37 tr.67).
   - Cơ chế đồng bộ dương ở 200/200 lần lặp (SL10).
8. **Repo đang để public** (`private: false`). Bản 1.0 và bản này nằm trên nhánh public. Xem G-17.

---

## A. 5 hook

Đã rà theo Humanizer: không mở đầu kiểu dàn dựng, không chốt câu bằng bài học chung chung, không dồn ba vế cho đủ nhịp.

| # | Hook (≤12 từ) | Giật | Đúng 100% theo file? |
|---|---|---|---|
| **H1 (chọn)** | **Ít hay nhiều đối thủ, giá báo vẫn gần như y hệt.** | 4 | **Có.** Markup chênh 0,35 điểm % giữa ba tầng cạnh tranh (DA37 tr.48, Bảng 3.3; SL3). Độ dốc giá lịch sử theo số đối thủ −0,0033, không khác 0 (DA37 tr.79, Bảng 5.5; SL9) |
| H2 | Mô hình "thông minh" thua một giả dược tăng giá đồng loạt. | 5 | **~95%.** −0,18 điểm [−0,27; −0,11] (DA37 tr.81; SL9). "Thông minh" chỉ là cách nói |
| H3 | Gần 4/10 báo giá trễ hạn. Lời giải không nằm ở giá. | 4 | **Có.** 37,67% trễ hạn (DA37 tr.48; SL3). Đổi giá không làm đổi tỷ lệ trễ (DA37 tr.88, Bảng 5.8; SL9) |
| H4 | Giữ cách tính giá, chỉ đổi thứ tự: mô phỏng lời hơn. | 3 | **Có.** Riêng phân luồng +2,40 / +7,10 điểm (DA37 tr.89, Bảng 5.9; SL10) |
| H5 | Tôi đặt bài toán. AI hỗ trợ code. Giả dược phán xử. | 3 | **Có một phần.** Vế "AI hỗ trợ code" khớp DA37 tr.9. Vế "tôi đặt bài toán" chờ G-3 |

---

## B. Kịch bản Shorts 60 giây (hook H1)

Nhịp đọc khoảng 4,6–5 âm tiết/giây. V = voiceover, S = cảnh Remotion, R = cảnh quay màn hình.

| Timecode | Voiceover | Text on screen | Visual & Nguồn | Hiệu ứng & âm thanh |
|---|---|---|---|---|
| **0:00–0:03** | V1: "Ít hay nhiều đối thủ, giá báo vẫn gần như y hệt." | **ÍT hay NHIỀU đối thủ → giá GẦN NHƯ Y HỆT** | **S01**: hai đường index, markup 100 → 99,9 → 99,7 nằm phẳng, tỷ lệ thắng 100 → 83,9 → 70,5 rơi xuống. Re-skin từ DA37 tr.48 (Bảng 3.3, Hình 3.1) và SL3. **Không dùng chart cột gốc của SL3**, vì chart này lộ win rate tuyệt đối | Vào thẳng; tiếng thud khi đường rơi |
| **0:03–0:06** | V2: "Đây là một doanh nghiệp phân phối công nghiệp B2B. Mỗi báo giá đi qua bốn khâu." | Sales → WBS → Supply Chain ⇄ Pricing | **S02a** pipeline (SL2 kèm ghi chú; DA37 tr.45) | 4 tick |
| **0:06–0:10** | V3: "Gần 4 trên 10 hồ sơ trễ hạn 7 ngày. Khâu chậm nhất là Pricing, khâu tính giá." | **≈ 4/10 trễ hạn 7 ngày** · Pricing: trung vị 2,1 ngày | **S02b**: 10 chấm, 4 chấm màu nhấn; bar trung vị 0,8 / 1,7 / 1,2 / **2,1** ngày (SL2–3; DA37 tr.48–50) | Tích tắc, dừng ở Pricing |
| **0:10–0:15** | V4: "Ý tưởng ban đầu của tôi chỉ có một dòng: chậm thì mất đơn, giá thì không nhìn đối thủ." | chậm → mất đơn? / giá ≠ đối thủ? | **S03** nét vẽ tay, nhãn "minh hoạ dựng lại" (G-6). DA37 tr.47–48 | Tiếng bút dạ |
| **0:15–0:20** | V5: "Tôi ngờ hai chuyện này dính nhau, vì người tính giá cũng là nút thắt thời gian. Lúc đó chưa có con số nào." | **Cùng một nguồn lực** · *chưa có số* | S03 tiếp. DA37 tr.47, 49; SL3 ("Pricing chậm nhất, cũng là khâu ra quyết định giá") | Ping |
| **0:20–0:27** | V6: "Bước một, đặt bài toán: chẻ ba. Dự báo thời gian, dự báo thắng thua, tối ưu giá. Luật cho AI: không bịa dữ liệu." | **① ĐẶT BÀI TOÁN** · BT1 · BT2 · BT3 · Luật: không bịa dữ liệu · mô phỏng ghi rõ là mô phỏng · báo cả kết quả âm | **R1** prompt thật (START §5, chỉ phần 5 nguyên tắc) + **S04** chip. Nguồn: SL4; DA37 tr.23 (Bảng 1.2) | Tiếng gõ phím |
| **0:27–0:32** | V7: "Bước hai, AI hỗ trợ viết code. Một lệnh, dưới hai mươi phút, mọi con số tính lại từ dữ liệu." | **② MÔ HÌNH HOÁ** · 1 lệnh · 15 bước · *[số phút thật khi quay]* · AUC 0,78 | **R2** timelapse `python run_all.py`; chụp dòng cuối "Hoàn tất sau … phút" làm chip. Nguồn: DA37 tr.9, tr.123; `MaNguon_Python/run_all.py`; DA37 tr.68 (AUC) | Nhịp tăng dần |
| **0:32–0:36** | V8: "Bước ba, kiểm chứng. Mô hình tăng giá theo độ dài hàng đợi trông lời hơn một điểm." | **③ KIỂM CHỨNG** · CBPO 13,91% → +λ(Q) **14,96%** | **S06a**; **R3** `MaNguon_Python/scripts/ch4_bt3.py:123–125`. DA37 tr.76 (Bảng 5.4), tr.81 | Ding |
| **0:36–0:40** | V9: "Tôi đặt nó cạnh một giả dược tăng giá đồng loạt. Giả dược còn nhỉnh hơn." | Giả dược **15,14%** · chênh **−0,18 điểm [−0,27; −0,11]** | **S06b**. DA37 tr.81; SL9 | Record-scratch, **wow 1** |
| **0:40–0:44** | V10: "Vậy đòn bẩy không nằm ở giá. Nó nằm ở thứ tự xử lý hồ sơ." | **THỨ TỰ, không phải GIÁ** | **S07a**. SL9 (dải chữ cuối slide), SL15; DA37 tr.88 | Bass drop |
| **0:44–0:50** | V11: "Trong mô phỏng, ưu tiên hồ sơ còn kịp hạn thì lời hơn giả dược tới 6,6 điểm, hồ sơ trễ giảm tới 14%." | TRƯỚC: FIFO / SAU: làn nhanh · **+1,9 → +6,6 điểm** · trễ hạn (index) **100 → 96 → 86** · **MÔ PHỎNG · dương 200/200 lần lặp** | **S07b**. DA37 tr.88–90 (Bảng 5.8–5.10); SL10 | Swoosh, số đếm lên, **wow 2** |
| **0:50–0:52** | V12: "Đây là mô phỏng. Thiết kế A/B đã có, chưa chạy thật." | **A/B: đã thiết kế · chưa chạy** | **S07c**. DA37 tr.84, tr.96 (Bảng 5.13); SL11 (MT5 "ĐẠT · THIẾT KẾ"), SL13 | Nhạc hạ |
| **0:52–0:58** | V13: "AI viết code nhanh. Còn chuyện lúc ra giá thì hồ sơ đã nằm trong hàng đợi, phải người trong quy trình mới thấy." | AI: **viết nhanh** / Người: **thấy chỗ đặt đòn bẩy** | **S08a**. SL9 ("Giá được quyết định khi hồ sơ đã nằm trong hàng đợi"); DA37 tr.81 | Im 0,3 s trước dòng 2 |
| **0:58–1:00** | V14: "Comment MODEL để xem cách đặt bài toán." | **Comment "MODEL"** | **S08b**, frame cuối nối về frame đầu để loop | Pop |

Thay đổi theo Humanizer:
- **V13:** thay câu bài học chung chung ("câu hỏi đúng đến từ người hiểu quy trình") bằng một chi tiết quy trình có thật trong SL9.
- **V10:** câu "không nằm ở giá, nằm ở thứ tự" được giữ. Đây là phản bác thật một giả thuyết đã kiểm định (H2), không dựng ra để đối lập cho kêu.

---

## C. Bản YouTube (~2:00, 16:9)

| Timecode | Voiceover | Text on screen | Visual & Nguồn | Hiệu ứng |
|---|---|---|---|---|
| 0:00–0:03 | V1 | như B | S01 16:9 | như B |
| 0:03–0:12 | V2 + V3 + Y1: "Đội định giá ra hàng chục quyết định mỗi ngày. Từng cái thì nhỏ, cộng lại thì lớn." | "hàng chục quyết định giá / ngày" | S02. SL2 (ghi chú); DA37 tr.48 (Bảng 3.2) ([ẨN]: 39/ngày) | như B |
| 0:12–0:24 | V4 + V5 + Y2: "Đề tài kế thừa phần nghiên cứu trước đó của tôi trên cùng bộ dữ liệu. Lần này tôi muốn trả lời bằng kiểm định." | Kế thừa → kiểm định | S03. DA37 tr.21 (Bảng 1.1) | |
| 0:24–0:34 | V6 + V7 | như B | R1, R2, S04, S05 | |
| 0:34–0:43 | Y3: "Mô hình thắng thua đạt AUC 0,78 ngoài mẫu. Bỏ hẳn biến giá, nó vẫn còn 0,72. Hàng đợi dài thì xác suất thắng thấp hơn, nhưng đó mới là liên hệ, chưa phải nhân quả." | AUC 0,781 · không giá 0,719 · *liên hệ có điều kiện* | **S09** coefficient plot. SL7; DA37 tr.64 (Bảng 4.9), tr.67–68 | Tick |
| 0:43–0:50 | V8 + V9 | như B | S06, R3 | |
| **0:50–0:55** | Y4: "Có một chỗ bản đầu tiên làm sai, và đó là đoạn tôi học được nhiều nhất." *(chỉ nói "AI làm sai" sau khi anh xác nhận G-8)* | **Khi bản đầu sai** | S10a | Nhạc tắt |
| 0:55–1:03 | Y5: "Để xếp thứ tự hồ sơ, bản đầu lấy nguyên quy tắc bid-price trong sách revenue management: giá trị thấp hơn giá bóng thì cho xuống làn chậm." | **G1:** V < giá bóng → làn chậm | **R4** `MaNguon_Python/scripts/ch4_sim.py:82–83` + S10b. DA37 tr.34, tr.86 | Gõ phím |
| 1:03–1:10 | Y6: "Quy tắc đó viết cho chuyện nhận hay từ chối. Ở đây không ai từ chối báo giá. Hồ sơ bị hoãn vẫn phải làm, và vẫn trễ." | **Từ chối ≠ Hoãn** | S10c. DA37 tr.34 ("từ chối giải phóng năng lực, trong khi hoãn chỉ dời chi phí chờ"), tr.91 | Một nốt piano |
| 1:10–1:15 | Y7: "Khi phạt trễ hạn nặng lên, quy tắc này đổi dấu ở 15 trên 30 ô tham số." | **G1 âm 15/30 ô** | S10d heatmap. DA37 tr.93 (Bảng 5.11); D3 | Buzz |
| 1:15–1:22 | Y8: "Bản sau tính luôn chi phí trễ của chính hồ sơ đó, và dương ở cả 30 trên 30 ô. Bản sai vẫn nằm trong đồ án, không giấu." | **G2 dương 30/30** · *G2 bổ sung sau G1, cả hai đều báo cáo* | S10e; R4 dòng 84–86. DA37 tr.86 ("G2 được bổ sung sau khi chạy thử sơ bộ…"), tr.93; D3 (ghi chú) | Chord sáng |
| 1:22–1:26 | V10 | như B | S07a | |
| 1:26–1:36 | V11 + Y9: "Một phần tư hồ sơ đáng giá nhất được chờ ít hơn, từ một phần tư ngày tới gần một ngày. Đổi lại, hồ sơ giá trị thấp phải chờ lâu hơn." | Top 25%: −0,25 / −0,86 ngày · Bottom 25%: +0,18 / +0,66 · **MÔ PHỎNG** | S07b + **S11**. DA37 tr.90 (Bảng 5.10) | Số đếm |
| 1:36–1:46 | Y10: "Muốn giảm trễ sâu hơn thì phải giảm việc, như số lần làm rõ bản vẽ. Mỗi lần như vậy, riêng khâu Pricing mất thêm khoảng 0,6 ngày." + V12 + Y11: "Riêng A/B ba nhánh đã cần khoảng bảy tháng rưỡi." | Làm rõ bản vẽ: +0,62 ngày/lần tại Pricing · A/B 3 nhánh ≈ 7,5 tháng · **chưa chạy** | **S12**. DA37 tr.57 (Bảng 4.5), tr.111–112 (§7.3, Bảng 7.4), tr.96 (Bảng 5.13); SL6, SL12–13 | Nhạc hạ |
| 1:46–1:56 | V13 + Y12: "Mô hình chỉ thấy những gì có trong dữ liệu. Chuyện hồ sơ bị hoãn vẫn phải làm thì không cột nào ghi." | dòng phụ: "hoãn ≠ từ chối" | S08a | Im 0,3 s |
| 1:56–2:00 | V14 | như B | S08b + end screen | Pop |

**Phương án B cho đoạn "bản đầu sai"** (chờ G-8b): lỗi thứ tự khâu. Theo ghi chú SL2, hàng có sẵn tồn kho thì Pricing ra giá ngay, Supply Chain làm thủ tục sau. Đoạn này ngắn hơn và hoàn toàn là kiến thức quy trình. Nhưng nó không làm đổi kết quả mô hình như phương án G1 → G2.

---

## D. Caption & tiêu đề

- **TikTok** (≤150 ký tự): `Giá báo gần như không đổi dù đối thủ nhiều hay ít. Tôi đặt bài toán, AI hỗ trợ code, một giả dược kiểm chứng. Đòn bẩy thật nằm chỗ khác.`
- **Hashtag:** `#AI #PhanTichDuLieu #KySuHeThong #B2B #ChuoiCungUng`
- **Tiêu đề Shorts** (58 ký tự): `Giá báo đứng yên, hồ sơ trễ hạn: AI giúp tôi tìm ra vì sao`

---

## E. Bảng kiểm chứng

BM = bảo mật · HT = học thuật · PĐ = phóng đại.

| Mã | Câu | Nguồn | Ẩn danh? | Rủi ro |
|---|---|---|---|---|
| V1 | Ít hay nhiều đối thủ, giá báo gần như y hệt | DA37 tr.48 Bảng 3.3; tr.79 Bảng 5.5; SL3, SL9 | Index thay markup tuyệt đối | Thấp |
| S01 | Index tỷ lệ thắng 100 / 83,9 / 70,5 | Tính từ DA37 Bảng 3.3 (= SL3) | Có | BM Thấp |
| V2 | Doanh nghiệp phân phối công nghiệp B2B, bốn khâu | DA37 tr.45; SL2 | Không tên công ty | Thấp |
| S02a | Supply Chain ⇄ Pricing | SL2 (ghi chú) | — | HT TB: lệch với DA37 tr.45 (G-15) |
| V3 | ≈4/10 trễ hạn 7 ngày; Pricing chậm nhất | DA37 tr.48–50; SL2–3 | Làm tròn | BM TB (G-10) |
| V4–V5 | Ý tưởng một dòng; cùng nguồn lực; chưa có số | DA37 tr.47, 49; SL3 | — | HT/PĐ TB (G-6) |
| V6 | Ba bài toán; luật cho AI | DA37 tr.23 Bảng 1.2; SL4; START §5 | Che tên trong R1 | HT TB (G-9) |
| V7 | AI hỗ trợ viết code; một lệnh dưới 20 phút; số tính lại từ dữ liệu | DA37 tr.9 (khai báo AI), tr.123 (Phụ lục C: 10–20 phút, `run_all.py`); `run_all.py` dòng 3 (~15 phút) | — | HT **TB** (trước là Cao). Câu nói khớp lời khai báo |
| V7 | AUC 0,78 | DA37 tr.68; SL7 | — | Thấp |
| V8 | Tăng giá theo hàng đợi trông lời hơn một điểm | DA37 tr.76 Bảng 5.4; tr.81 | Chỉ dùng % | Thấp. Là lợi nhuận kỳ vọng theo mô hình |
| V9 | Giả dược còn nhỉnh hơn (−0,18 [−0,27; −0,11]) | DA37 tr.81; SL9 | — | Thấp. Chữ "tôi" chờ G-7 |
| V10 | Đòn bẩy là thứ tự xử lý, không phải giá | SL9, SL15; DA37 tr.88 | — | PĐ TB, đã chặn bằng V12 và nhãn MÔ PHỎNG |
| V11 | Lời hơn giả dược tới 6,6 điểm; trễ giảm tới 14% | DA37 tr.88–89 Bảng 5.8–5.9; SL10 | Điểm %, index | PĐ TB: "tới" là cận trên (C2). Màn hình hiện cả dải 1,9–6,6 |
| V12 | Mô phỏng; A/B đã thiết kế, chưa chạy | DA37 tr.84, tr.96; SL10–11, SL13 | — | Thấp. A/B là loại (c) |
| V13 | Lúc ra giá, hồ sơ đã nằm trong hàng đợi | SL9; DA37 tr.81 | — | HT Thấp. Phần "người trong quy trình mới thấy" là quan điểm |
| V14 | CTA | — | — | G-13 |
| Y1 | Hàng chục quyết định/ngày | SL2; DA37 tr.48 | Gốc [ẨN] | BM TB |
| Y2 | Kế thừa nghiên cứu trước | DA37 tr.21 Bảng 1.1 | — | Thấp |
| Y3 | AUC 0,78; không giá 0,72; liên hệ, chưa phải nhân quả | SL7; DA37 tr.64, 67–68 | — | HT TB: bắt buộc nói "chưa phải nhân quả" |
| Y4 | Bản đầu làm sai | DA37 tr.86; D3 | — | HT/PĐ Cao nếu nói "AI làm sai" khi chưa xác nhận G-8 |
| Y5–Y6 | Quy tắc bid-price; hoãn ≠ từ chối | DA37 tr.34, 86, 91; `ch4_sim.py:82–86` | — | Thấp |
| Y7–Y8 | G1 âm 15/30; G2 dương 30/30; cả hai đều báo cáo | DA37 tr.86, 93; D3 | — | Thấp (kịch bản C1) |
| Y9 | Chờ −0,25 / −0,86 ngày; nhóm thấp chờ lâu hơn | DA37 tr.90 Bảng 5.10 | Ngày | Thấp |
| Y10 | Làm rõ bản vẽ +0,62 ngày/lần tại Pricing | DA37 tr.57 Bảng 4.5; tr.111–112; SL6, SL12 | — | Thấp |
| Y11 | A/B 3 nhánh ≈ 7,5 tháng | DA37 tr.96 Bảng 5.13; SL13, D4 | — | Thấp |
| Y12 | Không cột dữ liệu nào ghi chuyện hoãn | Quan điểm, dựa trên DA37 tr.34 | — | Thấp |

---

## F. Kế hoạch sản xuất kỹ thuật

### F-0. Design tokens

Giữ như bản 1.0: nền `#FFFFFF`, chữ `#111827`, **một màu nhấn `#2563EB`**, `#6B7280` cho chữ phụ, `#E5E7EB` cho lưới.

- Màu nhấn đã kiểm: **không trùng** navy `#28166F` hay đỏ `#CC0000` của template trường.
- Font: Be Vietnam Pro qua `@remotion/google-fonts`.
- Kích cỡ chữ theo `remotion-create/video-layout.md`, với khung rộng 1080 px: tiêu đề ≥ 84 px, chữ phụ quan trọng ≥ 44 px, lề ≥ 80 px hai bên và ≥ 100 px trên dưới. Với 9:16, cộng thêm vùng UI của TikTok/Shorts: trên 160 px, dưới 480 px, phải 140 px.

### F-1. Quay màn hình và che bằng ffmpeg-skill

Chuẩn quay: OBS 1920×1080, 30 fps, theme sáng, font 20 px, đóng sidebar. Toạ độ dưới đây là vùng dự kiến, **đo lại trên file thô** (G-14).

| Cảnh | Nội dung | Vùng che (x, y, w, h) | Lệnh |
|---|---|---|---|
| R1 | `00_START_HERE.md` §5, chỉ phần 5 nguyên tắc | Thanh tiêu đề `0,0,1920,48`. Đoạn prompt đầu (tên, MSSV, GVHD, cụm "agent thực hiện luận văn") không đưa vào khung; nếu lọt thì `0,140,1920,120` | `redact.py --mode pixelate --block-size 24` |
| R2 | Terminal `cd MaNguon_Python && python run_all.py` (~15 phút, in "[ k/15]" và "Hoàn tất sau … phút") | Prompt shell `0,0,900,40` | `cut.py` bỏ đoạn cài pip; `fit.py --duration 5 --method speed --max-speed 250`; `redact.py` |
| R3 | `MaNguon_Python/scripts/ch4_bt3.py` dòng 118–129 | `0,0,1920,48` (thanh tiêu đề) và `0,1050,1920,30` (status bar có tên nhánh, tài khoản) | `crop.py` vùng code + `redact.py` |
| R4 | `MaNguon_Python/scripts/ch4_sim.py` dòng 80–87 (bản YouTube) | như R3 | như R3 |
| R5 (tuỳ chọn) | Giao diện phiên Claude Code | Sidebar `0,0,320,1080`; avatar/email `1680,0,240,64`; header repo `320,0,900,56`; mọi URL session | `redact.py --mode pixelate` |
| **Không quay** | Slide gốc v3.7; bìa đồ án; danh sách commit; CSV; bảng có cột USD | — | Thay bằng Remotion |

`redact.py` che một vùng trên toàn clip. Muốn che theo từng đoạn thời gian thì `cut.py --segments` trước, che từng đoạn, rồi `join.py`. Chữ thì dùng `pixelate` với khối ≥ 24 px, vì blur nhẹ trên chữ to vẫn đọc lại được.

Chuỗi hậu kỳ, gom thành một `render.py` project nếu từ ba bước trở lên:

```bash
python3 .claude/skills/ffmpeg-skill/scripts/redact.py R1_raw.mp4 --x 0 --y 0 --width 1920 --height 48 --mode pixelate --block-size 24 -o R1_a.mp4 --json-brief
```

```bash
python3 .claude/skills/ffmpeg-skill/scripts/fit.py R2_cut.mp4 --duration 5 --method speed --max-speed 250 -o R2_fast.mp4 --json-brief
```

```bash
python3 .claude/skills/ffmpeg-skill/scripts/look.py R1_clean.mp4 --tiles 4x3
```

```bash
python3 .claude/skills/ffmpeg-skill/scripts/loudness.py ShortV_render.mp4 -I -14 --tp -1 -o ShortV_loud.mp4
```

```bash
python3 .claude/skills/ffmpeg-skill/scripts/export.py ShortV_loud.mp4 --preset tiktok -o ShortV_tiktok.mp4
```

```bash
python3 .claude/skills/ffmpeg-skill/scripts/check.py ShortV_tiktok.mp4 --platform tiktok --json
```

Bản YouTube dùng `--preset youtube` / `--platform youtube`, bản Shorts dùng `shorts`. Clip màn hình giữ 16:9; Remotion đặt clip vào card bằng `<OffthreadVideo>`. Container đã có sẵn `ffmpeg`, `node 22`, `npx`.

### F-2. Cảnh Remotion

Dựng theo `remotion-create`:
- Scaffold `npx create-video@latest --yes --blank --no-tailwind video` vào thư mục con `video/`.
- Mở Remotion Studio trước khi viết composition.
- Khai báo compositions theo `remotion-markup/compositions.md`: `ShortV` 1080×1920 (1800 frame) và `YouTubeH` 1920×1080 (3600 frame), 30 fps.
- Cảnh nối nhau theo `multi-scene-video.md` và `transitions.md`. Phụ đề làm bằng `remotion-captions`.

Danh sách cảnh S01–S12 giữ như bản 1.0, có bốn thay đổi:
- **S02a:** khâu cuối vẽ "Supply Chain ⇄ Pricing", mũi tên hai chiều kèm chú thích nhỏ "đổi chỗ khi hàng có sẵn".
- **S05:** chip đổi thành "1 lệnh · 15 bước · [x] phút", lấy x từ R2.
- **S06b:** thêm thanh sai số [−0,27; −0,11] cho phần chênh với giả dược.
- **S07b:** thêm chip "dương 200/200 lần lặp".

`props.json`, chỉ liệt kê phần thay đổi so với bản 1.0:

```json
{
  "process": {"stages": ["Sales", "WBS", "Supply Chain", "Pricing"], "swappable": ["Supply Chain", "Pricing"],
              "medianDays": [0.8, 1.7, 1.2, 2.1], "slaDays": 7, "breachShareLabel": "≈ 4/10"},
  "compute": {"command": "python run_all.py", "steps": 15, "runtimeMin": "đọc từ R2", "aucOOS": 0.781, "aucNoPrice": 0.719},
  "placebo": {"bars": [{"label": "CBPO", "v": 13.91, "ci": [9.05, 18.99]}, {"label": "CBPO + λ(Q)", "v": 14.96}, {"label": "Giả dược", "v": 15.14}],
              "deltaVsPlacebo": -0.18, "deltaCI": [-0.27, -0.11], "vsModelExpectation": 11.74},
  "result": {"netProfitVsPlacebo_pp": [1.91, 6.56], "ci95": [[1.13, 2.84], [5.09, 8.62]], "positiveIterations": "200/200",
             "breachIndex": {"current": 100, "C1": 95.57, "C2": 85.51}}
}
```

### F-3. Kết quả soát deck v3.7 (PPTX + HTML)

| Hạng mục | Kết quả | Xử lý |
|---|---|---|
| Logo, màu doanh nghiệp | **Không có** | — |
| Logo trường (BK) | SL1–21 (ảnh `image1.png`, góc footer và bìa) | Không dùng slide gốc |
| Template | Theme dk2 `#28166F`, accent3 `#CC0000`, nền `#F4F4F8` | Re-skin sang token F-0 |
| Thông tin cá nhân | Tên + MSSV (SL1, SL16), tên GVHD (SL1, SL16), footer tên ở mọi slide | Không dùng |
| Số [ẨN] hiện trên slide | SL2 (1.500 / 8.249 / 220 / 299, "39 quyết định/ngày"); SL3 (37,67%, 565/1.500, win rate 74,94 / 62,84 / 52,84); SL12–13 và D5 (149 USD, 81,9 USD, 9,65 USD); D4 (152,5 hồ sơ/tháng) | Chỉ dùng bản index |
| Hình nhúng | SL18 (Hình 4.4), SL19 (Hình 5.5): đen trắng, không logo | Vẽ lại bằng Remotion nếu cần |
| Ghi chú diễn giả | Có chi tiết quy trình mới (SL2: Supply Chain ⇄ Pricing, hàng ký gửi tại kho nhà cung cấp) | Dùng cho S02a và phương án B |

---

## G. Trạng thái các mục xác nhận

### Đã xử lý bằng file

| Mã | Kết quả |
|---|---|
| G-1 | Skill đã có trong repo, được đọc trực tiếp và áp dụng. Phiên cloud mới sẽ nạp tự động; hook `cloud-setup.sh` chưa chạy thử trong phiên này |
| G-2 | Deck v3.7 đã soát, xem F-3 |
| G-5 | Theo file: A/B là **(c) đề xuất, chưa chạy** (SL11 "ĐẠT · THIẾT KẾ", SL13 lộ trình, DA37 tr.96). Mục 5.3 là **mô phỏng** (DA37 tr.84, SL10). CBPO +13,91% là đánh giá ngoại tuyến bằng mô hình trên tập kiểm tra lịch sử, tức loại (b). Chỉ cần anh xác nhận không có thí điểm nào ngoài file |
| G-11 | `#2563EB` không trùng màu template |

### [CONFIRM] còn chờ anh

| Mã | Câu hỏi | Mặc định |
|---|---|---|
| G-3 | Câu V7 "AI hỗ trợ viết code" đã khớp lời khai báo ở DA37 tr.9. Có thêm "và rà soát phân tích" không? Có đăng clip **sau** buổi bảo vệ không? | Giữ V7; đăng sau bảo vệ |
| G-4 | Commit vào cuối tuần (giờ VN): **T7 28-11** (bản 3.1 sửa theo nhận xét + phân tích bất định/bootstrap; bản 3.2 tái cấu trúc 7 chương; gói mã Python; vẽ lại Hình 3.1) và **CN 13-12** (slide v3.7, sửa thứ tự Supply Chain/Pricing). Không có prototype, demo, dashboard hay A/B setup nào | Không dùng chữ "cuối tuần" |
| G-6 | Có bản phác ý tưởng thật để quay không? | Remotion, gắn nhãn "minh hoạ" |
| G-7 | Nhánh giả dược là ý của ai? | "Tôi đặt nó cạnh…" |
| G-8 | Quy tắc G1 do AI đề xuất? File chỉ ghi "G2 được bổ sung sau khi chạy thử sơ bộ" (DA37 tr.86; D3) | Y4 nói "bản đầu", không nói "AI" |
| G-8b | Lỗi thứ tự Supply Chain/Pricing: ai phát hiện? Commit sửa do phiên Claude tạo ngày CN 13-12 | Chưa dùng |
| G-9 | Prompt hiển thị | Chỉ phần 5 nguyên tắc |
| G-10 | Số trễ hạn thật hay index? | Index |
| G-12 | Tự thu giọng hay TTS (có thể dùng ElevenLabs nếu connector đã thêm)? | Tự thu |
| G-13 | Tài liệu gửi cho người comment "MODEL" | Tôi soạn ở Pha 2 |
| G-14 | Gửi file quay thô R1–R5 | — |
| **G-15 (mới)** | Thứ tự khâu: DA37 tr.45 (và LV3 tr.12) ghi Pricing trước Supply Chain, SL2 ghi ngược lại kèm ghi chú đổi chỗ. Có cần sửa đồ án cho khớp không? | Clip theo SL2 |
| **G-16 (mới)** | Tên gọi: DA37 và SL gọi là "đồ án tốt nghiệp", ngành Kỹ thuật Công nghiệp, Khoa Quản lý Công nghiệp; repo và bản v3.0 gọi là "luận văn thạc sĩ", Khoa Cơ khí. Clip dùng "đồ án"? | "đồ án" |
| **G-17 (mới)** | **Repo đang public.** Bản Pha 1 (kể cả bảng [ẨN], nhận định rủi ro học thuật) đã lên nhánh public; CSV dữ liệu cũng public (DA37 Phụ lục C dẫn link repo). Có muốn tôi chuyển tài liệu video ra khỏi repo, hay anh đổi repo sang private? | **Đã chốt (16/12):** giữ public. Pha 2 xem [`Pha2_SanXuat.md`](Pha2_SanXuat.md) |

### [ẨN]

Giữ như bản 1.0, bổ sung số chỉ có trong deck v3.7: 81,9 USD lợi nhuận kỳ vọng trung vị/hồ sơ (D5), 9,65 USD giá bóng/hồ sơ (D5), 152,5 hồ sơ/tháng (D4), "39 quyết định/ngày" (SL2).
