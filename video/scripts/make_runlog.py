"""Chuyển log có dấu thời gian của `python run_all.py` thành src/runlog.ts cho cảnh S05.

Dùng: python scripts/make_runlog.py run_log.tsv
run_log.tsv: mỗi dòng "<epoch>\t<dòng log>" (ghi bằng vòng while read + date +%s.%N).
Đường dẫn tuyệt đối trên máy chạy được thay bằng "outputs/".
"""
import json, re, sys
from pathlib import Path

rows = []
for raw in Path(sys.argv[1]).read_text(encoding="utf-8").splitlines():
    ts, _, text = raw.partition("\t")
    if not text.strip() or re.match(r"^(real|user|sys)\s", text):
        continue
    text = re.sub(r"/\S*/MaNguon_Python/outputs", "outputs", text.rstrip())
    rows.append((float(ts), text))
t0 = rows[0][0]
lines = [{"t": round(t - t0, 1), "text": x} for t, x in rows]
total = lines[-1]["t"]
m = re.search(r"Hoàn tất sau ([\d.]+) phút", lines[-1]["text"])
label = (m.group(1).replace(".", ",") + " phút") if m else f"{total/60:.1f} phút"
out = (
    "// Tự sinh bởi scripts/make_runlog.py từ log thật của `python run_all.py` (MaNguon_Python, đồ án v3.7).\n"
    f"export const runlog = {json.dumps({'lines': lines, 'totalSec': total, 'totalLabel': label, 'source': 'Log thật, tua nhanh · chạy lại toàn bộ MaNguon_Python/run_all.py, 16/12/2026'}, ensure_ascii=False, indent=1)} as const;\n"
)
Path(__file__).resolve().parent.parent.joinpath("src/runlog.ts").write_text(out, encoding="utf-8")
print(label, len(lines), "dòng")
