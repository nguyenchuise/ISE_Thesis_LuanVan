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

## Intro cá nhân (dùng lại cho clip sau)

- `src/PersonalIntro.tsx`: component, hai composition `IntroH` (16:9, 3,2 s) và `IntroV` (9:16, 2,0 s).
- `src/brand.ts`: tên và các bộ chữ định vị (`slogan`, `ba`, `research`, `operations`). Đổi `defaultPreset` hoặc thêm preset mới.
- Ảnh nhân vật: `public/intro/character.png` (nền trắng, nửa người, tỉ lệ 3:4). Thư mục này **không lên git** vì repo public; máy mới phải tự đặt ảnh vào.
- SFX: `assets/audio/intro/intro_sfx_16x9.mp3`, `intro_sfx_9x16.mp3` (ElevenLabs Sound Effects, đã lưu sẵn, không cần gọi lại API).
- `post/intro.sh`: chèn intro sau câu hook của clip, chuyển cảnh trắng 0,2 s, SFX tự đặt dưới giọng 6 LU và tự hạ khi có giọng, xuất `*_with_intro.mp4` và SRT đã dời mốc.

Clip mới: render bản chính và giọng như trên, rồi

```bash
npx remotion render IntroH out/IntroH.mp4 --props='{"src":"intro/character.png","tag":"Business Analyst · Automation & AI","nameLead":"Chu Thái","nameAccent":"Nguyên","tagline":"Từ yêu cầu nghiệp vụ đến giải pháp chạy thật"}'
```

```bash
bash post/intro.sh
```

Điểm chèn mặc định lấy từ `src/voTiming.ts` (cuối câu đầu tiên). Muốn chèn ở 00:00, sửa biến `T` trong `post/intro.sh` thành `0.2`.
