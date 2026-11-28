"""Xuất các bảng số của luận văn từ outputs/results/*.json sang CSV và một tệp Excel.

Mỗi danh sách bản ghi trong JSON (ví dụ hệ số BT2, bảng chính sách giá) thành một bảng riêng;
các giá trị đơn lẻ còn lại gom thành bảng hai cột "khóa — giá trị" cho từng tệp JSON.
Chạy tự động ở cuối run_all.py; có thể chạy riêng: python export_tables.py
"""
import json
import re
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent
RES = ROOT / "outputs" / "results"
TAB = ROOT / "outputs" / "tables"
SKIP = {"bt2_model.json"}  # ma trận hiệp phương sai thô, không phải bảng trình bày


def is_records(v):
    return isinstance(v, list) and v and all(isinstance(x, dict) for x in v)


def walk(node, path, tables, scalars):
    if is_records(node):
        tables[path or "root"] = pd.json_normalize(node)
    elif isinstance(node, dict):
        if node and all(isinstance(x, dict) for x in node.values()) and \
                all(not any(isinstance(y, (dict, list)) for y in x.values()) for x in node.values()) and len(node) > 1:
            tables[path or "root"] = pd.DataFrame.from_dict(node, orient="index").rename_axis("muc").reset_index()
            return
        for k, v in node.items():
            walk(v, f"{path}.{k}" if path else str(k), tables, scalars)
    elif isinstance(node, list) and node and all(not isinstance(x, (dict, list)) for x in node):
        scalars.append((path, ", ".join(map(str, node))))
    elif isinstance(node, list):
        for i, v in enumerate(node):
            walk(v, f"{path}[{i}]", tables, scalars)
    else:
        scalars.append((path, node))


def safe(name):
    return re.sub(r"[^A-Za-z0-9_.-]+", "_", name)[:80]


def main():
    TAB.mkdir(parents=True, exist_ok=True)
    sheets = {}
    for jf in sorted(RES.glob("*.json")):
        if jf.name in SKIP:
            continue
        data = json.loads(jf.read_text(encoding="utf-8"))
        tables, scalars = {}, []
        walk(data, "", tables, scalars)
        stem = jf.stem
        for path, df in tables.items():
            name = safe(f"{stem}__{path}")
            df.to_csv(TAB / f"{name}.csv", index=False, encoding="utf-8-sig")
            sheets[name] = df
        if scalars:
            df = pd.DataFrame(scalars, columns=["khoa", "gia_tri"])
            df.to_csv(TAB / f"{safe(stem)}__gia_tri.csv", index=False, encoding="utf-8-sig")
            sheets[safe(f"{stem}__gia_tri")] = df
    try:
        with pd.ExcelWriter(TAB / "TongHop_BangSo.xlsx") as xw:
            index = pd.DataFrame({"sheet": [f"S{i:02d}" for i in range(1, len(sheets) + 1)],
                                  "bang": list(sheets)})
            index.to_excel(xw, sheet_name="MucLuc", index=False)
            for sid, (name, df) in zip(index["sheet"], sheets.items()):
                df.to_excel(xw, sheet_name=sid, index=False)
        xl = " + TongHop_BangSo.xlsx"
    except ImportError:
        xl = " (không có openpyxl nên bỏ qua Excel)"
    print(f"Đã xuất {len(sheets)} bảng CSV{xl} vào {TAB}")


if __name__ == "__main__":
    main()
