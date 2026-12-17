# Pha 2: Sản xuất (Remotion + ffmpeg-skill)

Bản 1.1, 17/12/2026 (thêm giọng AI, Mục 6). Kịch bản gốc: [`Pha1_KichBan_ShortForm.md`](Pha1_KichBan_ShortForm.md) v1.1. Nguồn số liệu: `ChuThaiNguyen_DoAnTotNghiep_v3.7.docx` (bản anh tải lên ngày 16/12, đã đưa vào gốc repo) và Slide_BaoVe v3.7.

Các mục G chưa trả lời được xử lý theo mặc định ghi ở Pha 1, Mục G. Riêng G-17 đã chốt: repo để public.

## 1. Sản phẩm

| File | Khổ | Thời lượng | Ghi chú |
|---|---|---|---|
| `video/out/ShortV_raw.mp4` | 1080×1920, 30 fps | 67,8 s | Bản câm, phụ đề đã in, nhịp theo giọng AI (Mục 6). Dùng cho TikTok và YouTube Shorts |
| `video/out/YouTubeH_raw.mp4` | 1920×1080, 30 fps | 140,3 s | Bản câm, có thêm đoạn "bản đầu làm sai" |
| `video/out/ShortV_tiktok.mp4`, `ShortV_shorts.mp4`, `YouTubeH_youtube.mp4` | như trên | như trên | Bản hoàn chỉnh có giọng AI, −14 LUFS |
| `video/out/vo/` | WAV 24 kHz | — | Giọng AI: bản gốc từ API, từng câu, và hai file đã ghép |
| `video/out/*_preview_cam.mp4` | như trên | — | Bản câm đã qua `export.py` (yuv420p, BT.709), xem được trên điện thoại |
| `video/post/ShortV.srt`, `YouTubeH.srt` | — | — | Phụ đề rời để tải lên nền tảng |
| `video/scripts/run_log_2026-12-16.tsv` | — | — | Log thật của `python run_all.py`, nguồn của cảnh S05 |

`out/` nằm trong `.gitignore`. Muốn có lại MP4 thì render theo `video/README.md`.

## 2. Thay đổi so với kế hoạch Pha 1

1. **Không cần quay màn hình R1–R4.** Prompt, mã nguồn và terminal được dựng thành card Remotion, chữ trích nguyên văn từ file:
   - S04 lấy 5 nguyên tắc và câu "Không bịa dữ liệu…" trong `00_START_HERE.md` §5. Đoạn đầu chứa tên, trường, GVHD và cụm "agent thực hiện luận văn" không đưa vào.
   - S06 (bản 16:9) trích `MaNguon_Python/scripts/ch4_bt3.py` từ dòng 119. S10b trích `ch4_sim.py` từ dòng 82.
   - Như vậy không còn vùng nào phải làm mờ. Lệnh `redact.py` vẫn để sẵn trong `post/post.sh`, mục 0, cho trường hợp anh muốn chèn thêm cảnh quay thật.
2. **S05 dùng log thật.** Tôi chạy lại toàn bộ `MaNguon_Python/run_all.py` (bản trên nhánh `claude/gracious-faraday-9skcll`, Python 3.13) trong môi trường cloud ngày 16/12/2026:
   - Kết quả: 15 bước, **7,4 phút**. Riêng bước 10 (mô phỏng) mất 420 giây.
   - Lần chạy này tái lập đúng các số dùng trong clip: CBPO +13,91%, chênh với giả dược −0,18 điểm, C1 +1,91 điểm.
   - Câu V7 "dưới hai mươi phút" vẫn đúng. Chip trên màn hình ghi số đo thật.
   - Log được tua theo số dòng, vì bước 10 chiếm gần hết thời gian. Đồng hồ góc phải hiện giờ thật của từng dòng.
3. **Bỏ "382 hồ sơ/nhánh" khỏi card A/B.** Ghép con số này với 7,5 tháng sẽ suy ngược được số hồ sơ mỗi tháng, mà số đó là [ẨN]. Card chỉ còn "3 nhánh · ≈ 7,5 tháng · đã thiết kế, chưa chạy".
4. **Vùng an toàn 9:16** theo `look.py --safe tiktok` của ffmpeg-skill: nội dung nằm trong x 84–884, y 256–1266. Phụ đề in ở y 1290–1470, phía trên thanh mô tả của TikTok.
5. **S07b dùng sơ đồ minh hoạ** 7 ô hồ sơ, có ghi nhãn "Sơ đồ minh hoạ". Đây không phải dữ liệu thật.

## 3. Danh sách cảnh

Mốc thời gian (giây) khớp Pha 1, Mục B và C. Đây là mốc kịch bản; bản có giọng AI kéo giãn từng câu theo `src/voTiming.ts` (Mục 6). Mọi số lấy từ `video/src/data.ts`; mỗi khối số trong file có chú thích trang đồ án hoặc số slide.

| Cảnh | Shorts | YouTube | Nội dung | Nguồn in trên màn hình |
|---|---|---|---|---|
| S01 | 0–3 | 0–3 | Hai đường chỉ số: giá báo 100 → 99,7, tỷ lệ thắng 100 → 70,5 | Bảng 3.3 |
| S02 | 3–10 | 3–12 | 4 khâu, trung vị ngày; Supply Chain ⇅ Pricing; 10 chấm, 4 chấm xanh | Mục 3.1–3.2, Slide 2–3 |
| S03 | 10–20 | 12–24 | Nét tay, nhãn "minh hoạ dựng lại" | Mục 3.2.3, Slide 3 |
| S04 | 20–27 | 24–29,5 | BT1/BT2/BT3 + prompt thật | 00_START_HERE.md §5 |
| S05 | 27–32 | 29,5–34 | Terminal, log thật, 7,4 phút | run_all.py, 16/12/2026 |
| S09 | — | 34–43 | Hệ số logistic, AUC 0,781 / 0,719, "liên hệ, chưa phải nhân quả" | Bảng 4.9, Slide 7 |
| S06 | 32–40 | 43–50 | 13,91 / 14,96 / 15,14%; dấu "−0,18 điểm, KTC 95% [−0,27; −0,11]" | Bảng 5.4, Mục 5.2, Slide 9 |
| S10a–c | — | 50–70 | "Bản đầu làm sai", mã G1, Từ chối ≠ Hoãn | Mục 2.1.10, 5.3, Slide D3 |
| S10d/e | — | 70–82 | Heatmap 6×5: G1 âm 15/30 ô, G2 dương 30/30 ô | Bảng 5.11 |
| S07a | 40–44 | 82–86 | GIÁ bị gạch → THỨ TỰ xử lý hồ sơ | Slide 9, 15 |
| S07b | 44–50 | 86–91,5 | Hàng đợi trước/sau; +1,9 → +6,6 điểm; chỉ số trễ hạn 100 → 96 → 86; "MÔ PHỎNG · dương 200/200" | Bảng 5.8–5.9, Slide 10 |
| S11 | — | 91,5–96 | Thời gian chờ: nhóm 25% giá trị cao −0,25/−0,86 ngày, nhóm thấp +0,18/+0,66 | Bảng 5.10 |
| S07c | 50–52 | — | A/B: đã thiết kế, chưa chạy | Bảng 5.13, Slide 11, 13 |
| S12 | — | 96–106 | Làm rõ bản vẽ, theo khâu (Pricing +0,62 ngày) + card A/B | Bảng 4.5, 5.13 |
| S08a | 52–58 | 106–116 | AI: viết code nhanh / Người: thấy hồ sơ đã nằm trong hàng đợi | Slide 9, Lời cam đoan |
| S08b | 58–60 | 116–120 | Ô bình luận "MODEL", không logo nền tảng | — |

## 4. Hậu kỳ (ffmpeg-skill)

Toàn bộ nằm trong `video/post/post.sh`:
1. (Tuỳ chọn) `redact.py` cho cảnh quay màn hình thật.
2. `loudness.py -I -14 --tp -1` cho file thu giọng.
3. Ghép giọng vào video. Nếu giọng dài hoặc ngắn hơn khung tối đa 15% thì dùng `atempo` (giữ cao độ). Lệch hơn thì script dừng và báo cần thu lại.
4. `export.py --preset tiktok | shorts | youtube`.
5. `check.py --platform …`.
6. `look.py` xuất contact sheet và ảnh vùng an toàn để soát.

Kết quả `check.py` trên bản câm: duration, khổ, fps, codec đều PASS. Có 1 FAIL là pixel format `yuvj420p`; `export.py` sẽ mã hoá lại sang `yuv420p` BT.709. WARN "không có audio" sẽ hết khi ghép giọng.

Đã chạy thử toàn bộ `post.sh` với một file giọng giả (tiếng sine, 57 s và 124 s; đã xoá sau khi thử). Bản tiktok, shorts và youtube đều PASS ở mọi mục bắt buộc: −13,9 LUFS, true peak ≤ −6,9 dBTP, `yuv420p`, BT.709. Chỉ còn WARN tuỳ chọn "chưa có track phụ đề"; tải `post/*.srt` lên nền tảng là đủ.

## 5. Việc của anh

1. **Thu giọng** theo lời V1–V14 (Shorts) và V/Y (YouTube) trong `video/src/script.ts`, bám mốc thời gian. Sau đó chạy:
   ```bash
   cd video && VO_SHORT=vo_short.wav VO_YT=vo_yt.wav bash post/post.sh
   ```
   Nếu đọc lệch nhịp nhiều, có thể sửa mốc trong `src/Videos.tsx` và `src/script.ts` rồi render lại.
2. **Bản đồ án v3.7 anh tải lên đã bỏ một câu** ở Tóm tắt/Abstract so với bản trên nhánh `gracious-faraday`. Câu đó nói kết quả dựa trên ước lượng mô hình, và mô phỏng chưa phải quan sát thực nghiệm. Clip vẫn ghi "MÔ PHỎNG" và "chưa chạy thật" như cũ. **Đã chốt (17/12):** giữ nguyên bản tải lên, không thêm lại câu này.
3. Các mục G còn mở (G-3, G-7, G-8, G-15) vẫn chạy theo mặc định. Đổi mục nào thì chỉ cần sửa `script.ts` hoặc `data.ts`.

## 6. Giọng đọc AI (Gemini TTS, 17/12)

Anh yêu cầu giọng "hứng khởi" từ Google AI Studio. Key lưu trong network secret của environment; script không đọc key từ file nào và không in key ra.

1. **Model và giọng:** `gemini-3.8-flash-lite-tts`, giọng Puck (Google mô tả là "Upbeat"). Gói miễn phí chỉ cho 10 lần gọi mỗi ngày mỗi model, và model `gemini-3.8-flash-tts` đã hết lượt trong ngày. Vì vậy tôi gom lời thành 2 lần gọi (V1–V14, Y1–Y12) rồi tách từng câu bằng `scripts/tts_batch.py`.
2. **Không dùng câu chỉ dẫn phong cách.** Khi gửi kèm chỉ dẫn kiểu "đọc thật hào hứng", model đọc to cả câu chỉ dẫn hoặc tự thêm chữ không có trong kịch bản ("Cạnh tranh khốc liệt"). Chỉ dẫn hệ thống thì API từ chối. Gửi đúng lời kịch bản thì model đọc nguyên văn, giọng Puck vẫn tươi.
3. **Kiểm tra lời:** gửi 26 đoạn audio cho `gemini-3.1-flash-lite` chép lại, rồi so với `script.ts`. 24/26 đoạn khớp ≥ 0,88. Hai đoạn điểm thấp:
   - Y11 (0,80): chỉ khác cách viết ("AB", "7" so với "A/B", "bảy").
   - **Y9 (0,83): bản chép ghi "đáng giá ngất" thay cho "đáng giá nhất".** Có thể giọng AI đọc sai, anh nghe lại bản YouTube đoạn 1:47–1:53.
4. **Nhịp:** giọng AI đọc khoảng 3,4 âm tiết/giây, chậm hơn mốc kịch bản. Tôi tăng tốc đều ×1,25 (`atempo`, giữ cao độ) cho mọi câu, rồi kéo giãn khung hình theo từng câu chứ không cắt lời:
   - Câu nào vẫn dài hơn khung thì khung được nới thêm, cộng 0,25 s nghỉ. Cảnh, hiệu ứng và phụ đề dời theo cùng một hàm (`useWarp` trong `src/Videos.tsx`, `make_srt.py`).
   - Kết quả: **Shorts 67,8 s** (mục tiêu 60 s), **YouTube 140,3 s** (mục tiêu 120 s). Vẫn dưới giới hạn 3 phút của Shorts và TikTok.
   - Nếu muốn về đúng 60/120 s thì cần rút lời trong `script.ts` rồi tạo lại giọng.
5. **Chạy lại từ đầu:**
   ```bash
   cd video
   python3 scripts/tts_batch.py gen --group V && python3 scripts/tts_batch.py gen --group Y
   python3 scripts/tts_batch.py split --group V && python3 scripts/tts_batch.py split --group Y
   python3 scripts/tts_batch.py verify --group V --model gemini-3.1-flash-lite
   python3 scripts/tts_gemini.py --segments out/vo/batch --retime 1.25
   python3 scripts/make_srt.py
   ```
   Sau đó render hai bản theo `video/README.md`, rồi `VO_SHORT=out/vo/vo_short.wav VO_YT=out/vo/vo_yt.wav bash post/post.sh`.
6. **Khi đăng:** giọng AI xưng "tôi", nên bật nhãn nội dung do AI tạo (TikTok: "AI-generated content"; YouTube: mục "Altered or synthetic content").

## 7. Intro cá nhân (17/12)

- Ảnh nhân vật: anh tạo trên ElevenLabs (Image, `gpt-image-2.5-sunburst`) từ ảnh chân dung. Ảnh gốc và ảnh nhân vật không đưa lên repo vì repo public.
- SFX: anh tạo trên ElevenLabs Sound Effects theo prompt Pha 2, lưu ở `video/assets/audio/intro/`. Hai file lệch nhau 11 dB (−14 và −25,4 LUFS), nên `intro.sh` đo rồi đặt SFX dưới giọng 6 LU, cắt theo độ dài intro, fade 0,4 s, tự hạ khi có giọng.
- Gói free của ElevenLabs qua MCP báo quá tải ba lần liền (02:25, 02:38, 02:54 UTC), không trừ credit.
- Chữ: tag "Systems Engineering × AI", tên "Chu Thái **Nguyên**", tagline "Hiểu quy trình trước, để AI nâng tầm sau". Các bộ chữ khác soạn từ CV của anh, không nêu tên công ty hay số liệu nội bộ, nằm trong `video/src/brand.ts`.
- Chèn sau câu hook (3,385 s), hai chuyển cảnh trắng 0,2 s. Kết quả: Shorts/TikTok 69,4 s, YouTube 143,1 s. `check.py` PASS cả ba bản: −15,0 / −15,0 / −15,6 LUFS, true peak ≤ −1,1 dBTP.
- Điều khoản ElevenLabs gói free thường yêu cầu ghi nguồn và không dùng thương mại; kiểm tra lại trước khi đăng lên kênh có kiếm tiền.
