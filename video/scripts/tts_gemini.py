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
import argparse, base64, hashlib, json, os, re, subprocess, sys, time, urllib.error, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "out" / "vo"
SR = 24000
MAX_SPEED = 1.25
STYLE = ("Read the following Vietnamese line aloud in an upbeat, excited, confident tone, "
         "at a brisk short-video pace. Say only the Vietnamese line, nothing else:\n")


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
            tmp = path.with_suffix(".raw")
            tmp.write_bytes(raw)
            fmt = [] if raw[:4] == b"RIFF" else ["-f", "s16le", "-ar", str(SR), "-ac", "1"]
            subprocess.run(["ffmpeg", "-v", "error", "-y", *fmt, "-i", str(tmp), "-ar", str(SR), "-ac", "1",
                            "-af", "silenceremove=start_periods=1:start_threshold=-45dB:stop_periods=1:stop_threshold=-45dB:stop_duration=0.3",
                            str(path)], check=True)
            tmp.unlink()
            return
        except urllib.error.HTTPError as e:
            msg = e.read().decode()[:300]
            if e.code in (429, 500, 503) and attempt < 5:
                wait = 20 * (attempt + 1)
                print(f"  HTTP {e.code}, thử lại sau {wait}s", file=sys.stderr)
                time.sleep(wait)
                continue
            sys.exit(f"Lỗi API {e.code}: {msg}")


def dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                          "-of", "csv=p=0", str(p)]).decode())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default="gemini-3.8-flash-tts")
    ap.add_argument("--voice", default="Puck", help="giọng dựng sẵn, ví dụ Puck, Fenrir, Laomedeia, Sadachbia")
    ap.add_argument("--mock", action="store_true", help="dùng tiếng sine thay cho API để thử phần ghép")
    a = ap.parse_args()
    V, tracks = parse_script()
    lines_dir = OUT / ("lines_mock" if a.mock else "lines")
    lines_dir.mkdir(parents=True, exist_ok=True)

    clip = {}
    for k, text in V.items():
        h = hashlib.sha1(f"{a.model}|{a.voice}|{STYLE}|{text}".encode()).hexdigest()[:10]
        p = lines_dir / f"{k}_{a.voice}_{h}.wav"
        print(f"{k}: {text[:60]}")
        tts(text, a.model, a.voice, p, a.mock)
        clip[k] = p

    problems = []
    for name, total, out in (("shortLines", 60, "vo_short.wav"), ("ytLines", 120, "vo_yt.wav")):
        inputs, filters = [], []
        for i, (t0, t1, keys) in enumerate(tracks[name]):
            slot = t1 - t0
            parts = [clip[k] for k in keys]
            d = sum(dur(p) for p in parts) + 0.15 * (len(parts) - 1)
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
            filters.append(f"{chain}{gap}atempo={speed:.4f},adelay={int(t0 * 1000)}:all=1[s{i}]")
        mix = "".join(f"[s{i}]" for i in range(len(tracks[name])))
        fc = ";".join(filters) + f";{mix}amix=inputs={len(tracks[name])}:normalize=0,apad,atrim=0:{total}[out]"
        subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", fc, "-map", "[out]",
                        "-ar", "48000", "-ac", "1", str(OUT / out)], check=True)
        print(f"→ {OUT / out} ({dur(OUT / out):.2f}s)")
    if problems:
        print("\nCâu dài hơn khung dù đã tăng tốc ×%.2f (nghe sẽ bị chồng câu sau):" % MAX_SPEED)
        print("\n".join("  " + p for p in problems))
        print("Rút gọn lời trong src/script.ts hoặc nới mốc trong src/Videos.tsx rồi chạy lại.")


if __name__ == "__main__":
    main()
