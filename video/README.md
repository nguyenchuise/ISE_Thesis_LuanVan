# Video short-form: đồ án v3.7

Dự án Remotion 4.0.550 dựng các cảnh đồ hoạ cho clip. Kịch bản xem `docs/video/Pha1_KichBan_ShortForm.md`, ghi chú sản xuất xem `docs/video/Pha2_SanXuat.md`.

- `src/data.ts`: mọi con số, kèm nguồn (trang đồ án, số slide).
- `src/script.ts`: lời thoại và mốc thời gian phụ đề.
- `src/scenes/`: các cảnh. `src/Videos.tsx`: thứ tự cảnh. `src/Root.tsx`: hai composition `ShortV` (1080×1920) và `YouTubeH` (1920×1080).
- `src/runlog.ts`: tự sinh từ log thật bằng `python3 scripts/make_runlog.py scripts/run_log_2026-12-16.tsv`.
- `scripts/tts_batch.py`, `scripts/tts_gemini.py`: giọng đọc Gemini TTS (tạo, tách câu, kiểm tra lời, chỉnh nhịp). Ghi `src/voTiming.ts`; mọi cảnh và phụ đề dời theo file này. Cách chạy xem Pha2, Mục 6.
- `post/post.sh`: hậu kỳ bằng ffmpeg-skill (ghép giọng, loudness, xuất theo nền tảng, kiểm tra).

Các biểu đồ được tính từ `data.ts` nên không chỉnh được từng phần tử trong Studio. Chỉnh số trong `data.ts`, chỉnh lời trong `script.ts`.

```bash
npm install
```

```bash
npx remotion studio
```

```bash
npx remotion render ShortV out/ShortV_raw.mp4
```

```bash
npx remotion render YouTubeH out/YouTubeH_raw.mp4
```

Trong môi trường không tải được Chrome Headless Shell, thêm `--browser-executable=<đường dẫn chromium>`.

```bash
python3 scripts/make_srt.py
```
