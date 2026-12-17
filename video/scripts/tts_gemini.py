"""Tạo giọng đọc AI (Gemini TTS, Google AI Studio) cho hai clip, khớp mốc thời gian trong src/script.ts.

Dùng (từ thư mục video/):
    GEMINI_API_KEY=... python3 scripts/tts_gemini.py            # tạo out/vo/vo_short.wav, out/vo/vo_yt.wav
    python3 scripts/tts_gemini.py --mock                          # thử phần ghép bằng tiếng sine, không gọi API
    python3 scripts/tts_gemini.py --voice Laomedeia --model gemini-3.8-flash-tts
Rồi:
    VO_SHORT=out/vo/vo_short.wav VO_YT=out/vo/vo_yt.wav bash post/post.sh

Key chỉ đọc từ biến môi trường GEMINI_API_KEY (hoặc do proxy gắn header), không ghi ra file nào.
Mỗi câu thoại gọi API một lần và được cache trong out/vo/lines/ theo (model, giọng, chỉ dẫn, câu).
Câu dài hơn khung được tăng tốc tối đa MAX_SPEED (giữ cao độ). Dài hơn nữa thì báo để rút gọn lời
hoặc nới mốc thời gian, không cắt chữ.
"""
import argparse, base64, difflib, hashlib, json, os, re, subprocess, sys, time, urllib.error, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "out" / "vo"
SR = 24000
MAX_SPEED = 1.25
# Không thêm chỉ dẫn giọng vào văn bản: thử ngày 17/12, model đọc luôn câu chỉ dẫn tiếng Anh, còn dạng
# "Say excitedly: ..." làm nó tự thêm chữ ("Cạnh tranh khốc liệt, ..."). systemInstruction bị từ chối.
# Độ hứng khởi lấy từ giọng dựng sẵn (Puck: Upbeat, Fenrir: Excitable, Laomedeia: Upbeat, Sadachbia: Lively).
STYLE = ""
VERIFY_MODEL = "gemini-flash-latest"


def parse_script():
    t = (ROOT / "src" / "script.ts").read_text(encoding="utf-8")
    V = dict(re.findall(r"^\s+(\w+): '(.*)',$", t, re.M))
    tracks = {}
    for name in ("shortLines", "ytLines"):
        block = t[t.index(f"export const {name}"):]
        block = block[: block.index("];")]
        rows = []
        for a, b, expr in re.findall(r"\{from: ([\d.]+), to: ([\d.]+), text: (.+)\},$", block, re.M):
            rows.append((float(a), float(b), re.findall(r"V\.(\w+)", expr)))
        tracks[name] = rows
    return V, tracks


def tts(text, model, voice, path, mock):
    if path.exists():
        return
    src = path.with_suffix(".src.wav")
    if src.exists() and not mock:  # đã có bản gốc, chỉ cắt lại
        trim = "silenceremove=start_periods=1:start_threshold=-45dB"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-ar", str(SR), "-ac", "1",
                        "-af", f"{trim},areverse,{trim},areverse", str(path)], check=True)
        return
    if mock:
        dur = max(1.0, len(text) / 15)  # ~15 ký tự/giây
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"sine=frequency=330:duration={dur}",
                        "-ar", str(SR), "-ac", "1", str(path)], check=True)
        return
    key = os.environ.get("GEMINI_API_KEY", "")
    body = {"contents": [{"parts": [{"text": STYLE + text}]}],
            "generationConfig": {"responseModalities": ["AUDIO"],
                                 "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice}}}}}
    headers = {"Content-Type": "application/json"}
    if key:
        headers["x-goog-api-key"] = key
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
    for attempt in range(6):
        try:
            req = urllib.request.Request(url, data=json.dumps(body).encode(), headers=headers)
            d = json.load(urllib.request.urlopen(req, timeout=180))
            part = d["candidates"][0]["content"]["parts"][0]["inlineData"]
            raw = base64.b64decode(part["data"])
            src = path.with_suffix(".src.wav")  # giữ bản gốc API trả về
            if raw[:4] == b"RIFF":
                src.write_bytes(raw)
            else:
                tmp = path.with_suffix(".pcm"); tmp.write_bytes(raw)
                subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", str(SR), "-ac", "1",
                                "-i", str(tmp), str(src)], check=True)
                tmp.unlink()
            # Chỉ cắt lặng ở đầu và cuối câu (đảo chiều để cắt đuôi); giữ nguyên các chỗ ngắt nghỉ giữa câu.
            trim = "silenceremove=start_periods=1:start_threshold=-45dB"
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-ar", str(SR), "-ac", "1",
                            "-af", f"{trim},areverse,{trim},areverse", str(path)], check=True)
            return
        except urllib.error.HTTPError as e:
            msg = e.read().decode()[:300]
            if e.code in (429, 500, 503) and attempt < 5:
                wait = 20 * (attempt + 1)
                print(f"  HTTP {e.code}, thử lại sau {wait}s", file=sys.stderr)
                time.sleep(wait)
                continue
            sys.exit(f"Lỗi API {e.code}: {msg}")


def transcribe(path):
    body = {"contents": [{"parts": [
        {"inlineData": {"mimeType": "audio/wav", "data": base64.b64encode(Path(path).read_bytes()).decode()}},
        {"text": "Chép lại nguyên văn từng chữ được nói trong đoạn audio. Chỉ in lời nói, không bình luận."}]}]}
    headers = {"Content-Type": "application/json"}
    if os.environ.get("GEMINI_API_KEY"):
        headers["x-goog-api-key"] = os.environ["GEMINI_API_KEY"]
    for attempt in range(5):
        try:
            req = urllib.request.Request(
                f"https://generativelanguage.googleapis.com/v1beta/models/{VERIFY_MODEL}:generateContent",
                data=json.dumps(body).encode(), headers=headers)
            d = json.load(urllib.request.urlopen(req, timeout=120))
            return d["candidates"][0]["content"]["parts"][0]["text"].strip()
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 503) and attempt < 4:
                time.sleep(15 * (attempt + 1)); continue
            return f"(không chép được: HTTP {e.code})"


def norm(x):
    return re.sub(r"[^\w%/]+", " ", x.lower()).split()


def dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                          "-of", "csv=p=0", str(p)]).decode())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default="gemini-3.8-flash-tts")
    ap.add_argument("--voice", default="Puck", help="giọng dựng sẵn, ví dụ Puck, Fenrir, Laomedeia, Sadachbia")
    ap.add_argument("--mock", action="store_true", help="dùng tiếng sine thay cho API để thử phần ghép")
    ap.add_argument("--no-verify", action="store_true", help="bỏ bước chép lại lời để kiểm tra")
    ap.add_argument("--retime", type=float, metavar="SPEED",
                    help="đọc mọi câu ở tốc độ SPEED (vd. 1.25) và kéo giãn khung hình theo giọng; ghi src/voTiming.ts")
    ap.add_argument("--segments", help="thư mục có sẵn <khoá>.wav từng câu (vd. do tts_batch.py tách); không gọi API")
    a = ap.parse_args()
    V, tracks = parse_script()
    lines_dir = OUT / ("lines_mock" if a.mock else "lines")
    lines_dir.mkdir(parents=True, exist_ok=True)

    clip, mismatch = {}, []
    if a.segments:
        clip = {k: Path(a.segments) / f"{k}.wav" for k in V}
        missing = [k for k, p in clip.items() if not p.exists()]
        if missing:
            sys.exit(f"Thiếu file câu: {missing}")
    for k, text in ([] if a.segments else V.items()):
        h = hashlib.sha1(f"{a.model}|{a.voice}|{STYLE}|{text}".encode()).hexdigest()[:10]
        p = lines_dir / f"{k}_{a.voice}_{h}.wav"
        print(f"{k}: {text[:60]}")
        tts(text, a.model, a.voice, p, a.mock)
        clip[k] = p
        if not a.mock and not a.no_verify:
            heard = transcribe(p)
            ratio = difflib.SequenceMatcher(None, norm(text), norm(heard)).ratio()
            (lines_dir / f"{p.stem}.txt").write_text(heard, encoding="utf-8")
            if ratio < 0.9:
                mismatch.append(f"{k} ({ratio:.2f})\n    kịch bản: {text}\n    nghe được: {heard}")

    problems, timing = [], {}
    for name, total, out in (("shortLines", 60, "vo_short.wav"), ("ytLines", 120, "vo_yt.wav")):
        inputs, filters, bmap, tnew = [], [], [[0, 0]], 0.0
        for i, (t0, t1, keys) in enumerate(tracks[name]):
            slot = t1 - t0
            parts = [clip[k] for k in keys]
            d = sum(dur(p) for p in parts) + 0.15 * (len(parts) - 1)
            if a.retime:
                speed = a.retime
                start = tnew
                tnew += max(slot, d / speed + 0.25)
                bmap.append([t1, round(tnew, 3)])
            else:
                start = t0
                speed = max(1.0, d / (slot - 0.15))
                if speed > MAX_SPEED:
                    problems.append(f"{name} {t0}-{t1}s ({'+'.join(keys)}): {d:.2f}s cho khung {slot:.2f}s, cần ×{speed:.2f}")
                    speed = MAX_SPEED
            for p in parts:
                inputs += ["-i", str(p)]
            n = len(inputs) // 2
            idx = list(range(n - len(parts), n))
            chain = "".join(f"[{j}:a]" for j in idx)
            gap = "" if len(parts) == 1 else f"concat=n={len(parts)}:v=0:a=1,"
            filters.append(f"{chain}{gap}atempo={speed:.4f},adelay={int(start * 1000)}:all=1[s{i}]")
        length = tnew if a.retime else total
        timing[name] = bmap if a.retime else [[0, 0], [total, total]]
        mix = "".join(f"[s{i}]" for i in range(len(tracks[name])))
        fc = ";".join(filters) + f";{mix}amix=inputs={len(tracks[name])}:normalize=0,apad,atrim=0:{length}[out]"
        subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", fc, "-map", "[out]",
                        "-ar", "48000", "-ac", "1", str(OUT / out)], check=True)
        print(f"→ {OUT / out} ({dur(OUT / out):.2f}s)")
    (ROOT / "src" / "voTiming.ts").write_text(
        "// Tự sinh bởi scripts/tts_gemini.py: ánh xạ mốc kịch bản (giây) → mốc thật theo giọng đọc.\n"
        "// Thu giọng tự đọc theo đúng mốc kịch bản thì đặt lại thành [[0, 0], [60, 60]] và [[0, 0], [120, 120]].\n"
        f"export const voTiming = {json.dumps(timing)} as const;\n", encoding="utf-8")
    if mismatch:
        print("\nCâu nghe khác kịch bản (so khớp chữ < 0,9). Xoá file .wav tương ứng trong out/vo/lines/ rồi chạy lại:")
        print("\n".join("  " + m for m in mismatch))
    if problems:
        print("\nCâu dài hơn khung dù đã tăng tốc ×%.2f (nghe sẽ bị chồng câu sau):" % MAX_SPEED)
        print("\n".join("  " + p for p in problems))
        print("Rút gọn lời trong src/script.ts hoặc nới mốc trong src/Videos.tsx rồi chạy lại.")


if __name__ == "__main__":
    main()
