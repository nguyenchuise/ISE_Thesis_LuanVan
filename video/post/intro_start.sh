#!/usr/bin/env bash
# Phương án B: intro ở 00:00 (trước câu hook). Phương án A (sau câu hook) là post/intro.sh.
# Chạy từ video/ sau khi đã có đầu vào như intro.sh:
#   bash post/intro_start.sh          # bản Short (TikTok + Shorts)
#   bash post/intro_start.sh yt       # thêm bản YouTube
# Intro → chuyển cảnh trắng 0,2 s → bản chính. Mọi mốc của bản chính dời +(D − 0,2) s.
set -euo pipefail
cd "$(dirname "$0")/.."
FF=../.claude/skills/ffmpeg-skill/scripts
OUT=out
SFX=assets/audio/intro
X=0.2
SFX_REL=-6

dur () { ffprobe -v error -show_entries format=duration -of csv=p=0 "$1"; }
lufs () { ffmpeg -nostats -i "$1" -af ebur128 -f null - 2>&1 | awk '/^ +I:/{v=$2} END{print v}'; }

build () {  # $1 bản chính câm, $2 VO, $3 intro, $4 SFX, $5 tên đầu ra, $6 SRT gốc
  local main=$1 vo=$2 intro=$3 sfx=$4 name=$5 srt=$6
  local D; D=$(dur "$intro")
  local sh; sh=$(python3 -c "print(round($D-$X,3))")
  local gain; gain=$(python3 -c "print(round(($(lufs "$vo")) + $SFX_REL - ($(lufs "$sfx")),2))")
  local fo; fo=$(python3 -c "print(round($D-0.4,3))")
  echo "== $name: intro $D s ở 00:00, bản chính dời +$sh s, SFX ${gain} dB"

  local N="fps=30,format=yuv420p,setsar=1,settb=AVTB"
  ffmpeg -y -v error -i "$intro" -i "$main" -filter_complex "
    [0:v]setpts=PTS-STARTPTS,$N[i]; [1:v]setpts=PTS-STARTPTS,$N[m];
    [i][m]xfade=transition=fadewhite:duration=$X:offset=$sh[v]" \
    -map "[v]" -c:v libx264 -crf 12 -preset medium -an "$OUT/${name}_raw.mp4"

  local d_ms; d_ms=$(python3 -c "print(int(round($sh*1000)))")
  ffmpeg -y -v error -i "$vo" -i "$sfx" -filter_complex "
    [0:a]aresample=48000,aformat=channel_layouts=mono,adelay=$d_ms:all=1,asplit=2[voice][key];
    [1:a]aresample=48000,aformat=channel_layouts=mono,atrim=0:$D,afade=t=out:st=$fo:d=0.4,volume=${gain}dB,apad[s];
    [s][key]sidechaincompress=threshold=0.015:ratio=10:attack=5:release=300:makeup=1[sd];
    [voice][sd]amix=inputs=2:normalize=0:duration=first[out]" \
    -map "[out]" -ar 48000 -ac 1 "$OUT/vo/${name}_vo.wav"

  local norm="$OUT/vo/${name}_vo_-14LUFS.m4a"
  python3 $FF/loudness.py "$OUT/vo/${name}_vo.wav" -I -14 --tp -1 -o "$norm" --overwrite
  local len; len=$(dur "$OUT/${name}_raw.mp4")
  ffmpeg -y -v error -i "$OUT/${name}_raw.mp4" -i "$norm" -map 0:v -map 1:a -c:v copy \
    -af apad -t "$len" -c:a aac -b:a 192k -ar 48000 "$OUT/${name}_mux.mp4"

  python3 - "$srt" "post/${name}.srt" "$sh" <<'PY'
import re, sys
src, dst, sh = sys.argv[1], sys.argv[2], float(sys.argv[3])
def p(s): h, m, rest = s.split(':'); sec, ms = rest.split(','); return int(h)*3600+int(m)*60+int(sec)+int(ms)/1000
def f(x): ms = round(x*1000); return f"{ms//3600000:02d}:{ms//60000%60:02d}:{ms//1000%60:02d},{ms%1000:03d}"
txt = open(src, encoding='utf-8').read()
open(dst, 'w', encoding='utf-8').write(re.sub(r"(\d+:\d+:\d+,\d+) --> (\d+:\d+:\d+,\d+)",
    lambda m: f"{f(p(m.group(1))+sh)} --> {f(p(m.group(2))+sh)}", txt))
PY
}

build "$OUT/ShortV_raw.mp4" "$OUT/vo/vo_short.wav" "$OUT/IntroV.mp4" "$SFX/intro_sfx_9x16.mp3" ShortV_intro_start post/ShortV.srt
python3 $FF/export.py "$OUT/ShortV_intro_start_mux.mp4" --preset tiktok -o "$OUT/ShortV_tiktok_intro_start.mp4" --overwrite
python3 $FF/export.py "$OUT/ShortV_intro_start_mux.mp4" --preset shorts -o "$OUT/ShortV_shorts_intro_start.mp4" --overwrite
python3 $FF/check.py "$OUT/ShortV_tiktok_intro_start.mp4" --platform tiktok
python3 $FF/check.py "$OUT/ShortV_shorts_intro_start.mp4" --platform shorts

if [[ "${1:-}" == "yt" ]]; then
  build "$OUT/YouTubeH_raw.mp4" "$OUT/vo/vo_yt.wav" "$OUT/IntroH.mp4" "$SFX/intro_sfx_16x9.mp3" YouTubeH_intro_start post/YouTubeH.srt
  python3 $FF/export.py "$OUT/YouTubeH_intro_start_mux.mp4" --preset youtube -o "$OUT/YouTubeH_youtube_intro_start.mp4" --overwrite
  python3 $FF/check.py "$OUT/YouTubeH_youtube_intro_start.mp4" --platform youtube
fi
