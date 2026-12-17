#!/usr/bin/env bash
# Hậu kỳ Pha 2: ghép voiceover, chuẩn hoá loudness, xuất theo nền tảng, kiểm tra trước khi đăng.
# Dùng ffmpeg-skill (.claude/skills/ffmpeg-skill/scripts). Chạy từ thư mục video/:
#   bash post/post.sh                 # chỉ kiểm tra bản render câm (QA)
#   VO_SHORT=vo_short.wav VO_YT=vo_yt.wav bash post/post.sh   # có voiceover (tự thu hoặc out/vo/ của tts_gemini.py)
#
# Đầu vào:
#   out/ShortV_raw.mp4, out/YouTubeH_raw.mp4   (npx remotion render ...; xem README.md)
#   VO_SHORT, VO_YT: file thu giọng (wav/m4a). Không có nhạc nền (tránh bản quyền).
#
# Làm mờ: các cảnh đồ hoạ đều dựng lại trên nền trắng bằng Remotion, không có
# slide gốc, logo hay tên công ty, nên KHÔNG cần làm mờ. Chỉ khi chèn thêm đoạn quay
# màn hình thật (R1–R5) mới chạy mục 0 bên dưới.
set -euo pipefail
cd "$(dirname "$0")/.."
FF=../.claude/skills/ffmpeg-skill/scripts
OUT=out
mkdir -p "$OUT"

# ---------------------------------------------------------------------------
# 0. (Tuỳ chọn) Làm mờ đoạn quay màn hình thật trước khi chèn.
#    Toạ độ phụ thuộc màn hình của bạn: lấy khung hình rồi đọc toạ độ pixel:
#      python3 $FF/look.py rec/R1_prompt.mov --at 1
#    Vùng phải che (theo kịch bản Pha 1, Mục G):
#      R1 prompt   : đoạn đầu §5 của 00_START_HERE.md (tên, trường, GVHD, "agent thực hiện luận văn")
#      R2 terminal : thanh tiêu đề cửa sổ/tab và mọi đường dẫn có tên người dùng (/Users/<tên>/...)
#      R3–R4 code  : thanh bên trình soạn thảo (tên thư mục, tài khoản)
#    Ví dụ (thay X:Y:W:H bằng toạ độ đọc được):
#      python3 $FF/redact.py rec/R1_prompt.mov --rect X:Y:W:H --mode pixelate -o rec/R1_prompt_safe.mp4
#    Nếu vùng chỉ xuất hiện một đoạn: cắt đoạn trước rồi mới che
#      python3 $FF/cut.py rec/R1_prompt.mov --start 3.0 --end 7.5 --accurate -o rec/R1_part.mp4
# ---------------------------------------------------------------------------

mux () {  # $1 video câm, $2 VO, $3 đầu ra (thời lượng lấy theo video)
  local len; len=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$1")
  local norm="$OUT/$(basename "${2%.*}")_-14LUFS.m4a"
  python3 $FF/loudness.py "$2" -I -14 --tp -1 -o "$norm" --overwrite
  # VO dài/ngắn hơn khung hình tối đa 15%: kéo giãn giữ cao độ; lệch hơn thì thu lại.
  local d; d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$norm")
  local tempo; tempo=$(python3 -c "print(round($d/$len,4))")
  python3 -c "import sys; t=$tempo; sys.exit(0 if 0.87<=t<=1.15 else 'VO lệch thời lượng quá 15% (tỷ lệ '+str(t)+'): thu lại cho khớp mốc trong script.ts')"
  ffmpeg -y -v error -i "$1" -i "$norm" -map 0:v -map 1:a -c:v copy \
    -af "atempo=$tempo,apad" -t "$len" -c:a aac -b:a 192k -ar 48000 "$3"
}

if [[ -n "${VO_SHORT:-}" ]]; then
  mux "$OUT/ShortV_raw.mp4" "$VO_SHORT" "$OUT/ShortV_vo.mp4"
  python3 $FF/export.py "$OUT/ShortV_vo.mp4" --preset tiktok -o "$OUT/ShortV_tiktok.mp4" --overwrite
  python3 $FF/export.py "$OUT/ShortV_vo.mp4" --preset shorts -o "$OUT/ShortV_shorts.mp4" --overwrite
  python3 $FF/check.py "$OUT/ShortV_tiktok.mp4" --platform tiktok
  python3 $FF/check.py "$OUT/ShortV_shorts.mp4" --platform shorts
fi
if [[ -n "${VO_YT:-}" ]]; then
  mux "$OUT/YouTubeH_raw.mp4" "$VO_YT" "$OUT/YouTubeH_vo.mp4"
  python3 $FF/export.py "$OUT/YouTubeH_vo.mp4" --preset youtube -o "$OUT/YouTubeH_youtube.mp4" --overwrite
  python3 $FF/check.py "$OUT/YouTubeH_youtube.mp4" --platform youtube
fi

# QA hình: contact sheet có timecode, và vùng UI TikTok che (để chắc phụ đề/số không bị che)
python3 $FF/look.py "$OUT/ShortV_raw.mp4" --tiles 6x2 --width 2400 -o "$OUT/ShortV_sheet.png" --overwrite
python3 $FF/look.py "$OUT/ShortV_raw.mp4" --safe tiktok --at 47 -o "$OUT/ShortV_safe" --overwrite
python3 $FF/look.py "$OUT/YouTubeH_raw.mp4" --tiles 6x3 --width 2400 -o "$OUT/YouTubeH_sheet.png" --overwrite
python3 $FF/check.py "$OUT/ShortV_raw.mp4" --platform tiktok --no-loudness || true
python3 $FF/check.py "$OUT/YouTubeH_raw.mp4" --platform youtube --no-loudness || true
