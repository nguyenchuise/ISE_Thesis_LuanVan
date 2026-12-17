"""Sinh phụ đề .srt (để tải lên YouTube/TikTok) từ src/script.ts, cùng mốc thời gian với phụ đề đã in trong video."""
import json, re
from pathlib import Path

src = Path(__file__).resolve().parent.parent / "src" / "script.ts"
t = src.read_text(encoding="utf-8")
V = dict(re.findall(r"^\s+(\w+): '(.*)',$", t, re.M))

vt = (src.parent / "voTiming.ts").read_text(encoding="utf-8")
TIMING = json.loads(vt[vt.index("{"): vt.rindex("}") + 1])


def warp(m, t):
    for (a0, b0), (a1, b1) in zip(m, m[1:]):
        if t <= a1 or [a1, b1] == m[-1]:
            return b0 + (t - a0) * (b1 - b0) / (a1 - a0)
    return t


def ts(x):
    ms = round(x * 1000)
    return f"{ms//3600000:02d}:{ms//60000%60:02d}:{ms//1000%60:02d},{ms%1000:03d}"

for name, out in [("shortLines", "post/ShortV.srt"), ("ytLines", "post/YouTubeH.srt")]:
    block = t[t.index(f"export const {name}"):]
    block = block[: block.index("];")]
    rows = re.findall(r"\{from: ([\d.]+), to: ([\d.]+), text: (.+)\},$", block, re.M)
    cues = []
    for i, (a, b, expr) in enumerate(rows, 1):
        text = " ".join(V[k] for k in re.findall(r"V\.(\w+)", expr))
        cues.append(f"{i}\n{ts(warp(TIMING[name], float(a)))} --> {ts(warp(TIMING[name], float(b)))}\n{text}\n")
    (src.parent.parent / out).write_text("\n".join(cues), encoding="utf-8")
    print(out, len(cues), "cue")
