"""Chạy lại toàn bộ phần tính toán của luận văn từ hai tệp dữ liệu gốc.

    python run_all.py            # bản đầy đủ, mô phỏng §4.4 với 200 lần lặp (~15 phút)
    python run_all.py --quick    # chạy thử nhanh, mô phỏng 20 lần lặp, lưới 5 lần/ô (~2 phút)

Kết quả nằm trong thư mục outputs/:
    outputs/figures/   các hình của luận văn (PNG, 300 dpi)
    outputs/results/   số liệu gốc của từng bước (JSON) — nguồn cho mọi bảng và mọi con số
    outputs/tables/    các bảng số xuất ra CSV + một tệp Excel tổng hợp (export_tables.py)
    outputs/SoT_SoLieuChuan.md  bảng tóm tắt số liệu chuẩn
    outputs/work/      thư mục làm việc trung gian (có cả mô hình BT2 dạng .pkl)
"""
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
SCRIPTS = ROOT / "scripts"
OUT = ROOT / "outputs"
WORK = OUT / "work"

# (script, nội dung, vị trí trong luận văn). Thứ tự là bắt buộc: các bước sau đọc kết quả của bước trước.
STEPS = [
    ("ch1_stats.py",      "Thống kê mô tả, quy mô dữ liệu",              "Ch.1 (Bảng 1.1, 1.2), Bảng 3.1, Phụ lục B.3"),
    ("bt1_pertask.py",    "BT1: thống kê từng khâu, CV, phân rã phương sai", "§4.1.1, §4.1.3–4.1.4"),
    ("bt1_models.py",     "BT1: so sánh đặc tả, chẩn đoán phần dư, OOF",   "§4.1.2–4.1.5"),
    ("bt1_stage_decomp.py", "BT1: tách tương quan giữa khâu thành phần chung / phần riêng", "§4.1.4 (bổ sung bản 3.1)"),
    ("metric_compare.py", "R² so với R² hiệu chỉnh, pseudo R²",           "Phụ lục A.2, B.1"),
    ("bt3_form2.py",      "BT3: kiểm chứng điều kiện bậc nhất",           "§4.3.1"),
    ("ch4_bt12.py",       "BT2: logistic, hiệu chuẩn, ablation, độ vững", "§4.2; Hình 4.1–4.4"),
    ("ch4_bt3.py",        "BT3: chính sách giá, H1, giả dược, độ nhạy, A/B", "§4.3, §4.6; Hình 4.5–4.7"),
    ("ch4_bt3_ci.py",     "BT3: khoảng tin cậy uplift, giả dược, trọng số số lượng", "§4.3.4, §4.3.6 (bổ sung bản 3.1)"),
    ("ch4_sim.py",        "Mô phỏng liên kỳ P1–P7, mặt phẳng chuyển pha",  "§4.4"),
    ("ch4_sim_figs.py",   "Hình mô phỏng",                                "§4.4; Hình 4.8–4.9"),
    ("ch5_triage.py",     "Giá bóng và ngưỡng hòa vốn",                   "§5.3.4, §6.3"),
    ("ch4_icc_appx.py",   "ICC, hiệu ứng thiết kế",                       "Phụ lục A.1, B.2"),
    ("figs_ch1_ch3.py",   "Hình chương 1",                                "Hình 1.1, 1.2"),
    ("make_sot.py",       "Bảng tóm tắt số liệu chuẩn",                   "toàn luận văn"),
]
INPUTS = ["HeadView_Workload.csv", "ItemView_Workload.csv", "ItemView_TrangThaiTruocDoiSoat.csv"]


def main():
    quick = "--quick" in sys.argv
    env = dict(os.environ, MPLBACKEND="Agg", PYTHONIOENCODING="utf-8")
    if quick:
        env.setdefault("SIM_R", "20")
        env.setdefault("SIM_RG", "5")

    WORK.mkdir(parents=True, exist_ok=True)
    for f in INPUTS:
        src = DATA / f
        if not src.exists():
            sys.exit(f"Thiếu dữ liệu: {src}")
        shutil.copy2(src, WORK / f)

    print(f"Chế độ: {'chạy nhanh (--quick)' if quick else 'đầy đủ'} · Python {sys.version.split()[0]}")
    t_all = time.time()
    for k, (script, what, where) in enumerate(STEPS, 1):
        t = time.time()
        print(f"[{k:2d}/{len(STEPS)}] {what:<48} → {where}", flush=True)
        log = WORK / f"{Path(script).stem}.log"
        with open(log, "w", encoding="utf-8") as fh:
            r = subprocess.run([sys.executable, str(SCRIPTS / script)], cwd=WORK, env=env,
                               stdout=fh, stderr=subprocess.STDOUT)
        if r.returncode != 0:
            print(open(log, encoding="utf-8").read()[-3000:])
            sys.exit(f"Bước {script} lỗi (xem {log}).")
        print(f"        xong sau {time.time() - t:5.1f} s", flush=True)

    for sub in ("figures", "results"):
        (OUT / sub).mkdir(exist_ok=True)
    for p in WORK.glob("FIG_*.png"):
        shutil.copy2(p, OUT / "figures" / p.name)
    for p in (ROOT / "figures_static").glob("*.png"):
        shutil.copy2(p, OUT / "figures" / p.name)
    for p in WORK.glob("*.json"):
        shutil.copy2(p, OUT / "results" / p.name)
    shutil.copy2(WORK / "SoT_SoLieuChuan.md", OUT / "SoT_SoLieuChuan.md")

    subprocess.run([sys.executable, str(ROOT / "export_tables.py")], check=True, env=env)
    print(f"\nHoàn tất sau {(time.time() - t_all) / 60:.1f} phút. Kết quả: {OUT}")
    if quick:
        print("Lưu ý: --quick giảm số lần lặp mô phỏng nên số liệu §4.4 lệch nhẹ so với luận văn. "
              "Chạy lại không có --quick để khớp luận văn.")


if __name__ == "__main__":
    main()
