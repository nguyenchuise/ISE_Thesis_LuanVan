#!/usr/bin/env bash
# Chèn intro cá nhân (bumper sau câu hook) vào cả hai bản, giữ nguyên file gốc.
# Chạy từ thư mục video/ sau khi đã có:
#   out/ShortV_raw.mp4, out/YouTubeH_raw.mp4, out/vo/vo_short.wav, out/vo/vo_yt.wav   (xem post.sh)
#   out/IntroV.mp4, out/IntroH.mp4   (npx remotion render IntroV|IntroH ...; ảnh ở public/intro/character.png)
#   assets/audio/intro/intro_sfx_9x16.mp3, intro_sfx_16x9.mp3   (ElevenLabs Sound Effects, đã lưu sẵn)
#
#   bash post/intro.sh
#
# Cách ghép (mỗi bản):
#   - Cắt bản chính tại T = cuối câu hook (3,385 s theo src/voTiming.ts), chèn intro dài D.
#   - Hai chuyển cảnh trắng nhanh (xfade fadewhite 0,2 s), nên tổng dài thêm D − 0,4 s.
#   - Giọng: giữ nguyên, phần sau T dời đúng D − 0,4 s. SFX bắt đầu cùng chuyển cảnh đầu.
#   - SFX tự hạ khoảng 12–15 dB khi có giọng (sidechaincompress), rồi chuẩn −14 LUFS như post.sh.
#   - Xuất *_with_intro.mp4 và phụ đề rời post/*_with_intro.srt đã dời mốc.
set -euo pipefail
cd "$(dirname "$0")/.."
FF=../.claude/skills/ffmpeg-skill/scripts
OUT=out
SFX=assets/audio/intro
X=0.2           # thời lượng mỗi chuyển cảnh trắng
SFX_REL=-6      # SFX nằm dưới giọng bao nhiêu LU (đo bằng ebur128, không phụ thuộc mức file gốc)
T=$(python3 -c "
import json; t=open('src/voTiming.ts').read(); d=json.loads(t[t.index('{'):t.rindex('}')+1])
print(d['shortLines'][1][1])")

dur () { ffprobe -v error -show_entries format=duration -of csv=p=0 "$1"; }
lufs () { ffmpeg -nostats -i "$1" -af ebur128 -f null - 2>&1 | awk '/^ +I:/{v=$2} END{print v}'; }

build () {  # $1 bản chính câm, $2 VO, $3 intro, $4 SFX, $5 tên đầu ra (không đuôi), $6 SRT gốc
  local main=$1 vo=$2 intro=$3 sfx=$4 name=$5 srt=$6
  local D; D=$(dur "$intro")
  local o1 o2 shift
  o1=$(python3 -c "print(round($T-$X,3))")
  o2=$(python3 -c "print(round($T+$D-2*$X,3))")
  shift=$(python3 -c "print(round($D-2*$X,3))")
  echo "== $name: T=$T s, intro $D s, phần sau dời +$shift s"

  # Hình: [chính 0..T] ⨯ intro ⨯ [chính T..] với 2 chuyển cảnh trắng. Mã hoá gần lossless, export.py nén lần cuối.
  local N="fps=30,format=yuv420p,setsar=1,settb=AVTB"
  ffmpeg -y -v error -i "$main" -i "$intro" -filter_complex "
    [0:v]trim=0:$T,setpts=PTS-STARTPTS,$N[a];
    [0:v]trim=start=$T,setpts=PTS-STARTPTS,$N[b];
    [1:v]setpts=PTS-STARTPTS,$N[i];
    [a][i]xfade=transition=fadewhite:duration=$X:offset=$o1[ai];
    [ai][b]xfade=transition=fadewhite:duration=$X:offset=$o2[v]" \
    -map "[v]" -c:v libx264 -crf 12 -preset medium -an "$OUT/${name}_raw.mp4"

  # Tiếng: giọng cắt ở T − X (câu hook đã dứt trước đó), chèn khoảng lặng, rồi phần còn lại từ T.
  local gap; gap=$(python3 -c "print(round($D-$X,3))")
  local gain; gain=$(python3 -c "print(round(($(lufs "$vo")) + $SFX_REL - ($(lufs "$sfx")),2))")
  local fo; fo=$(python3 -c "print(round($D-0.4,3))")
  echo "   SFX chỉnh ${gain} dB, cắt ở $D s (fade 0,4 s)"
  local d_ms; d_ms=$(python3 -c "print(int(round(($T-$X)*1000)))")
  ffmpeg -y -v error -i "$vo" -i "$sfx" -filter_complex "
    [0:a]aresample=48000,aformat=channel_layouts=mono,asplit=2[v1][v2];
    [v1]atrim=0:$o1,asetpts=PTS-STARTPTS[p1];
    [v2]atrim=start=$T,asetpts=PTS-STARTPTS[p2];
    anullsrc=r=48000:cl=mono,atrim=0:$gap[g];
    [p1][g][p2]concat=n=3:v=0:a=1,asplit=2[voice][key];
    [1:a]aresample=48000,aformat=channel_layouts=mono,atrim=0:$D,afade=t=out:st=$fo:d=0.4,volume=${gain}dB,adelay=$d_ms:all=1,apad[s];
    [s][key]sidechaincompress=threshold=0.015:ratio=10:attack=5:release=300:makeup=1[sd];
    [voice][sd]amix=inputs=2:normalize=0:duration=first[out]" \
    -map "[out]" -ar 48000 -ac 1 "$OUT/vo/${name}_vo.wav"

  # Ghép + chuẩn loudness + kiểm tra bằng hàm mux của post.sh (cùng thông số).
  local norm="$OUT/vo/${name}_vo_-14LUFS.m4a"
  python3 $FF/loudness.py "$OUT/vo/${name}_vo.wav" -I -14 --tp -1 -o "$norm" --overwrite
  local len; len=$(dur "$OUT/${name}_raw.mp4")
  ffmpeg -y -v error -i "$OUT/${name}_raw.mp4" -i "$norm" -map 0:v -map 1:a -c:v copy \
    -af apad -t "$len" -c:a aac -b:a 192k -ar 48000 "$OUT/${name}_mux.mp4"

  # Phụ đề rời: mọi cue bắt đầu từ T trở đi dời +shift.
  python3 - "$srt" "post/${name}.srt" "$T" "$shift" <<'PY'
import re, sys
src, dst, T, sh = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4])
def p(s): h, m, rest = s.split(':'); sec, ms = rest.split(','); return int(h)*3600+int(m)*60+int(sec)+int(ms)/1000
def f(x): ms = round(x*1000); return f"{ms//3600000:02d}:{ms//60000%60:02d}:{ms//1000%60:02d},{ms%1000:03d}"
def fix(m):
    a, b = p(m.group(1)), p(m.group(2))
    if a >= T - 1e-3: a, b = a + sh, b + sh
    return f"{f(a)} --> {f(b)}"
txt = open(src, encoding='utf-8').read()
open(dst, 'w', encoding='utf-8').write(re.sub(r"(\d+:\d+:\d+,\d+) --> (\d+:\d+:\d+,\d+)", fix, txt))
PY
}

build "$OUT/ShortV_raw.mp4" "$OUT/vo/vo_short.wav" "$OUT/IntroV.mp4" "$SFX/intro_sfx_9x16.mp3" ShortV_with_intro post/ShortV.srt
python3 $FF/export.py "$OUT/ShortV_with_intro_mux.mp4" --preset tiktok -o "$OUT/ShortV_tiktok_with_intro.mp4" --overwrite
python3 $FF/export.py "$OUT/ShortV_with_intro_mux.mp4" --preset shorts -o "$OUT/ShortV_shorts_with_intro.mp4" --overwrite
python3 $FF/check.py "$OUT/ShortV_tiktok_with_intro.mp4" --platform tiktok
python3 $FF/check.py "$OUT/ShortV_shorts_with_intro.mp4" --platform shorts

build "$OUT/YouTubeH_raw.mp4" "$OUT/vo/vo_yt.wav" "$OUT/IntroH.mp4" "$SFX/intro_sfx_16x9.mp3" YouTubeH_with_intro post/YouTubeH.srt
python3 $FF/export.py "$OUT/YouTubeH_with_intro_mux.mp4" --preset youtube -o "$OUT/YouTubeH_youtube_with_intro.mp4" --overwrite
python3 $FF/check.py "$OUT/YouTubeH_youtube_with_intro.mp4" --platform youtube

# Soát hình quanh điểm chèn: trước, giữa chuyển cảnh, giữa intro, sau.
for n in ShortV_tiktok YouTubeH_youtube; do
  python3 $FF/look.py "$OUT/${n}_with_intro.mp4" --tiles 6x2 --width 2400 -o "$OUT/${n}_with_intro_sheet.png" --overwrite
done
