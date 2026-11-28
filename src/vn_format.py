"""Định dạng số kiểu Việt Nam cho trục của mọi hình matplotlib: dấu phẩy thập phân (1,25 thay cho 1.25).
Chỉ cần `import vn_format` sau khi import matplotlib; không đổi số liệu, chỉ đổi cách hiển thị nhãn trục."""
import matplotlib.ticker as mt


def _comma(cls):
    orig = cls.__call__
    if getattr(orig, "_vn", False):
        return

    def call(self, *a, **k):
        out = orig(self, *a, **k)
        return out.replace(".", ",") if isinstance(out, str) else out
    call._vn = True
    cls.__call__ = call


for _cls in (mt.ScalarFormatter, mt.LogFormatter, mt.LogFormatterSciNotation, mt.LogFormatterMathtext,
             mt.FormatStrFormatter, mt.StrMethodFormatter, mt.PercentFormatter):
    _comma(_cls)
