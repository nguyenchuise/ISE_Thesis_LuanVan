"""Tạo giọng Gemini TTS bằng ít lần gọi (mỗi nhóm lời một lần), tách thành từng câu và kiểm tra lời.

Dùng khi hạn mức gói miễn phí thấp (10 lần gọi/ngày/model TTS). Hai lần gọi là đủ cho cả hai clip:
    python3 scripts/tts_batch.py gen   --group V --model gemini-3.8-flash-lite-tts --voice Puck
    python3 scripts/tts_batch.py gen   --group Y --model gemini-3.8-flash-lite-tts --voice Puck
    python3 scripts/tts_batch.py split --group V      # và --group Y
    python3 scripts/tts_batch.py verify --group V --model gemini-3.1-flash-lite
    python3 scripts/tts_batch.py verify --group Y --model gemini-3.1-flash-lite
    python3 scripts/tts_gemini.py --segments out/vo/batch --retime 1.25
Key: biến môi trường GEMINI_API_KEY, hoặc network secret của environment (proxy tự gắn header).

Tách câu: chọn các khoảng lặng làm điểm cắt sao cho tốc độ đọc (giây/âm tiết) giữa các câu đều nhau nhất.
Khoảng nghỉ giữa hai câu không dài hơn hẳn chỗ ngắt sau dấu chấm trong câu, nên không tách theo độ dài lặng.
Kiểm tra: gửi mọi đoạn trong một lần gọi tới một model đa phương thức, so khớp chữ với kịch bản.
"""
import argparse, base64, difflib, json, math, os, re, subprocess, sys, urllib.error, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "out" / "vo"
SEG = OUT / "batch"
API = "https://generativelanguage.googleapis.com/v1beta/models/"


def script_lines(group):
    t = (ROOT / "src" / "script.ts").read_text(encoding="utf-8")
    V = dict(re.findall(r"^\s+(\w+): '(.*)',$", t, re.M))
    keys = sorted([k for k in V if re.fullmatch(group + r"\d+", k)], key=lambda k: int(k[1:]))
    return V, keys


def call(model, body, timeout=300):
    h = {"Content-Type": "application/json"}
    if os.environ.get("GEMINI_API_KEY"):
        h["x-goog-api-key"] = os.environ["GEMINI_API_KEY"]
    req = urllib.request.Request(API + model + ":generateContent", data=json.dumps(body).encode(), headers=h)
    try:
        return json.load(urllib.request.urlopen(req, timeout=timeout))
    except urllib.error.HTTPError as e:
        sys.exit(f"HTTP {e.code}: {e.read().decode()[:400]}")


def dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                          "-of", "csv=p=0", str(p)]))


def syl(s):  # âm tiết ước lượng; chữ số đọc dài hơn
    return len(re.findall(r"[^\W\d_]+", s)) + sum(len(x) + 1 for x in re.findall(r"\d+", s))


def gen(a):
    V, keys = script_lines(a.group)
    body = {"contents": [{"parts": [{"text": "\n\n".join(V[k] for k in keys)}]}],
            "generationConfig": {"responseModalities": ["AUDIO"],
                                 "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": a.voice}}}}}
    d = call(a.model, body)
    raw = base64.b64decode(d["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])
    OUT.mkdir(parents=True, exist_ok=True)
    out = OUT / f"{a.group}_all.wav"
    if raw[:4] == b"RIFF":
        out.write_bytes(raw)
    else:
        tmp = out.with_suffix(".pcm"); tmp.write_bytes(raw)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", "24000", "-ac", "1", "-i", str(tmp), str(out)], check=True)
        tmp.unlink()
    print(out, f"{dur(out):.2f}s", keys)


def split(a):
    V, keys = script_lines(a.group)
    wav = OUT / f"{a.group}_all.wav"
    total = dur(wav)
    log = subprocess.run(["ffmpeg", "-i", str(wav), "-af", "silencedetect=noise=-40dB:d=0.25", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", log)]
    en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", log)]
    pts = [0.0] + [(s + e) / 2 for s, e in zip(st, en)] + [total]
    w = [syl(V[k]) for k in keys]
    rate = total / sum(w)
    n, m = len(keys), len(pts)
    INF = 1e18
    best = [[INF] * m for _ in range(n + 1)]; prev = [[-1] * m for _ in range(n + 1)]
    best[0][0] = 0.0
    for i in range(1, n + 1):
        for j in range(1, m):
            if i == n and j != m - 1:
                continue
            for q in range(j):
                if best[i - 1][q] >= INF:
                    continue
                c = best[i - 1][q] + math.log((pts[j] - pts[q]) / (w[i - 1] * rate)) ** 2
                if c < best[i][j]:
                    best[i][j] = c; prev[i][j] = q
    j, idx = m - 1, []
    for i in range(n, 0, -1):
        idx.append(j); j = prev[i][j]
    cuts = [0.0] + [pts[x] for x in idx[::-1]]
    SEG.mkdir(parents=True, exist_ok=True)
    trim = "silenceremove=start_periods=1:start_threshold=-45dB"
    for k, s0, s1 in zip(keys, cuts, cuts[1:]):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(wav), "-ss", f"{s0:.3f}", "-to", f"{s1:.3f}",
                        "-af", f"{trim},areverse,{trim},areverse", str(SEG / f"{k}.wav")], check=True)
        print(f"{k}: {s1 - s0:.2f}s, {(s1 - s0) / syl(V[k]):.2f}s/âm tiết")


def verify(a):
    V, keys = script_lines(a.group)
    parts = []
    for i, k in enumerate(keys, 1):
        parts += [{"text": f"Đoạn {i}:"},
                  {"inlineData": {"mimeType": "audio/wav", "data": base64.b64encode((SEG / f"{k}.wav").read_bytes()).decode()}}]
    parts.append({"text": f"Chép lại nguyên văn lời nói trong từng đoạn audio trên ({len(keys)} đoạn). "
                          "Mỗi đoạn một dòng, dạng <số đoạn>: <lời nói>, không bình luận."})
    r = call(a.model, {"contents": [{"parts": parts}]})
    txt = "\n".join(p.get("text", "") for p in r["candidates"][0]["content"]["parts"])
    got = dict((int(x), y.strip()) for x, y in re.findall(r"^\D*?(\d+)\s*[:.)]\s*(.*)$", txt, re.M))
    norm = lambda x: re.sub(r"[^\w%/]+", " ", x.lower()).split()
    for i, k in enumerate(keys, 1):
        h = got.get(i, "")
        ratio = difflib.SequenceMatcher(None, norm(V[k]), norm(h)).ratio()
        print(f"{k} {ratio:.2f} {'OK ' if ratio >= 0.85 else '!! '}{h}")
    print("Điểm < 0,85 thường do cách viết số (4 / bốn, 1/4 / một phần tư); nghe lại các câu đó.")


ap = argparse.ArgumentParser()
ap.add_argument("cmd", choices=["gen", "split", "verify"])
ap.add_argument("--group", required=True, help="V (bản Shorts) hoặc Y (phần thêm của bản YouTube)")
ap.add_argument("--model", default="gemini-3.8-flash-lite-tts")
ap.add_argument("--voice", default="Puck")
a = ap.parse_args()
{"gen": gen, "split": split, "verify": verify}[a.cmd](a)
