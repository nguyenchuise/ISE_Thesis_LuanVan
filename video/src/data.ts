// Mọi số trong file này truy được về nguồn ở chú thích bên cạnh.
// DA37 = ChuThaiNguyen_DoAnTotNghiep_v3.7.docx (số trang theo Mục lục) · SL = Slide_BaoVe_v3.7
// Số tuyệt đối về volume, tiền, markup và win rate KHÔNG có ở đây: chỉ dùng chỉ số (index) hoặc tỷ lệ tương đối.

export const hook = {
  tiers: ['Ít', 'Vừa', 'Nhiều'],
  // Index = giá trị tầng / tầng Ít × 100, tính từ DA37 tr.48 Bảng 3.3 (= SL3). Giá trị tuyệt đối không đưa vào clip.
  markupIndex: [100, 99.88, 99.73],
  winIndex: [100, 83.85, 70.51],
  source: 'Chỉ số, tầng ít đối thủ = 100 · Đồ án v3.7, Bảng 3.3',
};

export const process = {
  // Thứ tự theo SL2 (ghi chú: Supply Chain và Pricing có thể đổi chỗ). Trung vị ngày: DA37 tr.48–50; SL2–3
  stages: [
    {name: 'Sales', sub: 'Tiếp nhận', days: 0.8},
    {name: 'WBS', sub: 'Phân rã kỹ thuật', days: 1.7},
    {name: 'Supply Chain', sub: 'Nguồn cung', days: 1.2},
    {name: 'Pricing', sub: 'Tính giá', days: 2.1},
  ],
  slaDays: 7,
  breachLabel: '≈ 4/10', // DA37 tr.48, làm tròn (G-10)
  source: 'Trung vị ngày mỗi khâu · Đồ án v3.7, Mục 3.1–3.2 · Slide 2–3',
};

export const prompt = {
  // Trích nguyên văn 00_START_HERE.md §5 (chỉ phần nguyên tắc, cắt sau dấu gạch ngang)
  lines: [
    'Năm nguyên tắc bắt buộc:',
    '1. Không overclaim — …',
    '2. Chỉ dùng công thức đã được chứng minh trong tài liệu, có trích dẫn.',
    '3. Tách rõ phần thực tập (nền tảng) và phần mở rộng của luận văn.',
    '4. Trung thực về hạn chế — báo cáo cả kết quả âm.',
    '5. Một nguồn số liệu duy nhất — mọi số đọc từ JSON; …',
    'Không bịa dữ liệu; mọi mô phỏng phải ghi rõ là mô phỏng.',
  ],
  problems: ['BT1 · Dự báo thời gian', 'BT2 · Dự báo thắng/thua', 'BT3 · Tối ưu giá'],
  rules: ['Không bịa dữ liệu', 'Mô phỏng ghi rõ là mô phỏng', 'Báo cả kết quả âm'],
  source: 'Trích prompt thật · 00_START_HERE.md §5',
};

export const placebo = {
  // % lợi nhuận kỳ vọng so với thực nhận, tập kiểm tra (mô hình). DA37 tr.76 Bảng 5.4; tr.81; SL9
  rows: [
    {label: 'CBPO', v: 13.91},
    {label: 'CBPO + giá bóng hàng đợi λ(Q)', v: 14.96},
    {label: 'Giả dược: tăng giá đồng loạt', v: 15.14},
  ],
  deltaVsCbpo: 1.05,
  deltaVsPlacebo: -0.18,
  deltaCI: [-0.27, -0.11],
  source: '% lợi nhuận kỳ vọng theo mô hình · Đồ án v3.7, Bảng 5.4, Mục 5.2 · Slide 9',
};

export const result = {
  // MÔ PHỎNG. DA37 tr.88–89 Bảng 5.8–5.9; SL10
  scenarios: ['C1 thận trọng', 'C2'],
  vsPlacebo: [1.91, 6.56],
  ci: [
    [1.13, 2.84],
    [5.09, 8.62],
  ],
  // Tỷ lệ trễ hạn dạng chỉ số: hiện trạng = 100 (DA37 tr.88–89)
  breachIndex: [100, 95.57, 85.51],
  source: 'Mô phỏng 200 lần lặp · Đồ án v3.7, Bảng 5.8–5.9 · Slide 10',
};

export const ab = {
  // DA37 tr.84, tr.96 Bảng 5.13; SL11 (MT5 "ĐẠT · THIẾT KẾ"), SL13. Loại (c): đề xuất, chưa chạy
  arms: 3,
  months: 7.5,
  source: 'Đồ án v3.7, Bảng 5.13 · Slide 11, 13',
};

export const bt2 = {
  // SL7; DA37 tr.64 Bảng 4.9, tr.67–68. Hệ số logistic chuẩn hoá, p < 0,01
  auc: '0,781',
  aucNoPrice: '0,719',
  coef: [
    {k: 'Giá so với kỳ vọng của khách', b: 0.838},
    {k: 'Chất lượng nhà cung cấp', b: 0.41},
    {k: 'Tồn kho cam kết giao', b: 0.285},
    {k: 'Chứng nhận PPAP', b: 0.285},
    {k: 'Khách hàng hiện hữu', b: 0.24},
    {k: 'Phân hạng khách hàng', b: 0.143},
    {k: 'Nhà cung cấp trong nước', b: 0.116},
    {k: 'Thời gian dự báo (BT1)', b: -0.093},
    {k: 'Cường độ cạnh tranh', b: -0.133},
    {k: 'Độ sâu hàng đợi Pricing', b: -0.222},
  ],
  source: 'Hệ số logistic chuẩn hoá · Đồ án v3.7, Bảng 4.9 · Slide 7',
};

export const phase = {
  // DA37 tr.93 Bảng 5.11, kịch bản C1: chênh lệch so với giả dược (điểm %). Hàng: k; cột: π_SLA
  k: ['0', '0,5', '1', '1,5', '2', '3'],
  pi: ['0,5', '1', '2', '3', '5'],
  g2: [
    [0.17, 0.3, 0.41, 0.45, 0.89],
    [0.79, 0.91, 1.23, 1.51, 2.67],
    [1.5, 1.57, 1.81, 2.04, 3.19],
    [2.27, 2.29, 2.46, 2.71, 3.99],
    [3.07, 3.07, 3.19, 3.45, 4.82],
    [4.63, 4.57, 4.61, 4.97, 6.76],
  ],
  g1: [
    [0.1, -0.06, -0.7, -1.5, -2.53],
    [0.26, 0.16, -0.43, -1.24, -2.29],
    [0.49, 0.45, -0.11, -0.93, -2.01],
    [0.78, 0.77, 0.24, -0.6, -1.69],
    [1.1, 1.13, 0.59, -0.26, -1.35],
    [1.83, 1.86, 1.3, 0.39, -0.69],
  ],
  source: 'Mô phỏng, kịch bản C1 · Đồ án v3.7, Bảng 5.11 · Slide D3',
};

export const wait = {
  // DA37 tr.90 Bảng 5.10 (ngày): thay đổi thời gian chờ dưới G2
  top25: [-0.254, -0.863],
  bottom25: [0.179, 0.659],
  source: 'Mô phỏng · Đồ án v3.7, Bảng 5.10',
};

export const drawing = {
  // DA37 tr.57 Bảng 4.5: ngày thêm mỗi lần làm rõ bản vẽ, theo khâu
  rows: [
    {k: 'Sales', v: 0.3},
    {k: 'WBS', v: 0.502},
    {k: 'Supply Chain', v: 0.383},
    {k: 'Pricing', v: 0.619},
  ],
  source: 'Hồi quy từng khâu · Đồ án v3.7, Bảng 4.5 · Slide 6',
};

// Trích nguyên văn mã nguồn (MaNguon_Python/scripts)
export const codePlacebo = {
  file: 'MaNguon_Python/scripts/ch4_bt3.py',
  firstLine: 119, // nguyên văn dòng 119–123
  lines: [
    'def cbpo_on(ceff):',
    '    E=np.array([ (ceff*g-c)*Pwin(ceff*g) for g in gr ])',
    '    return ceff*gr[E.argmax(axis=0)]',
    'lamQ=lam_item(Q); lam_bar=lamQ.mean()',
    'p_cap=cbpo_on(c+lamQ); p_pla=cbpo_on(c+lam_bar)',
  ],
};

export const codeGating = {
  file: 'MaNguon_Python/scripts/ch4_sim.py',
  firstLine: 82, // nguyên văn dòng 82–84, bỏ 4 dấu cách thụt đầu dòng
  lines: [
    '#  G1 — nguong gia bong thuan (Talluri & van Ryzin, 2004) dung lam quy tac HOAN: lan nhanh neu con cuu duoc SLA',
    '#       va gia tri V_j >= gia bong cua suat xu ly; lan nhanh xep theo han chot (EDD), lan chuan FIFO.',
    '#  G2 — chi so uu tien chi phi tre (quy tac c-mu, Cox & Smith, 1961; dang ATC, Vepsalainen & Morton, 1987):',
  ],
};
