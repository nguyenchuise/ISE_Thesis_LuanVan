// Build script: Slide bảo vệ đồ án v3.6 (pptxgenjs, structured deck)
const pptxgen = require("pptxgenjs");
const path = require("path");
const { applyTheme } = require("/root/.claude/skills/synced/331252d0-7d8f-432a-99ce-593f56b947a8_85242cee-115d-479b-bf91-155fc3fbd2b5/pptx/scripts/apply_theme.js");
const NOTES = require("./notes.js");

const OUT = process.argv[2] || "deck.pptx";
const MEDIA = path.join(__dirname, "media");

const THEME = {
  name: "BaoVe DoAn",
  headFontFace: "Cambria",
  bodyFontFace: "Calibri",
  colors: {
    dk1: "1D2733", lt1: "FFFFFF", dk2: "16324F", lt2: "F2F4F7",
    accent1: "16324F", accent2: "D4900A", accent3: "B34A3C",
    accent4: "3A8566", accent5: "8796A8", accent6: "DCE3EA",
    hlink: "16324F", folHlink: "5B6B7D",
  },
};
const HX = THEME.colors;

const pres = new pptxgen();
pres.layout = "LAYOUT_16x9"; // 10 x 5.625
pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
pres.author = "Chu Thái Nguyên";
pres.title = "Bảo vệ đồ án tốt nghiệp";
const C = pres.SchemeColor;
const S = pres.shapes;

// ---------- layouts ----------
const FOOT = "Chu Thái Nguyên · Đồ án tốt nghiệp · 12/2026";
pres.defineSlideMaster({
  title: "CONTENT",
  background: { color: HX.lt1 },
  margin: [0.4, 0.55, 0.5, 0.55],
  objects: [
    { placeholder: { options: { name: "kicker", type: "body", x: 0.55, y: 0.3, w: 8.9, h: 0.3,
        fontFace: "Calibri", fontSize: 10, bold: true, color: C.accent2, charSpacing: 1.5, valign: "middle", align: "left", margin: 0 }, text: "" } },
    { placeholder: { options: { name: "title", type: "title", x: 0.55, y: 0.6, w: 8.9, h: 0.62,
        fontFace: "Cambria", fontSize: 24, bold: false, color: C.text2, valign: "top", align: "left", margin: 0 }, text: "" } },
    { text: { text: FOOT, options: { x: 0.55, y: 5.2, w: 6, h: 0.25, fontSize: 8, color: C.accent5, margin: 0 } } },
  ],
  slideNumber: { x: 9.05, y: 5.2, w: 0.4, h: 0.25, fontSize: 8, color: C.accent5, align: "right" },
});
pres.defineSlideMaster({
  title: "DARK",
  background: { color: HX.dk2 },
  objects: [],
});

// ---------- helpers ----------
function content(kicker, title, section) {
  const s = pres.addSlide({ masterName: "CONTENT", sectionTitle: section });
  s.addText(kicker, { placeholder: "kicker" });
  s.addText(title, { placeholder: "title" });
  return s;
}
function card(s, x, y, w, h, fill, name) {
  s.addShape(S.ROUNDED_RECTANGLE, { x, y, w, h, rectRadius: 0.08, fill: { color: fill || C.background2 }, line: { type: "none" }, objectName: name || "card" });
}
function txt(s, text, o) {
  s.addText(text, Object.assign({ isTextBox: true, margin: 0, fontSize: 14, color: C.text1, valign: "top" }, o));
}
function numCircle(s, n, x, y, d, fill) {
  s.addShape(S.OVAL, { x, y, w: d, h: d, fill: { color: fill || C.accent2 }, line: { type: "none" }, objectName: "num" + n });
  s.addText(String(n), { x, y, w: d, h: d, isTextBox: true, margin: 0, align: "center", valign: "middle", fontSize: 13, bold: true, color: C.background1 });
}
function pill(s, text, x, y, w, fill) {
  s.addShape(S.ROUNDED_RECTANGLE, { x, y, w, h: 0.3, rectRadius: 0.15, fill: { color: fill }, line: { type: "none" }, objectName: "pill" });
  s.addText(text, { x, y, w, h: 0.3, isTextBox: true, margin: 0, align: "center", valign: "middle", fontSize: 10, bold: true, color: C.background1, charSpacing: 1 });
}
function arrow(s, x1, y1, x2, y2, color) {
  s.addShape(S.LINE, { x: x1, y: y1, w: x2 - x1, h: y2 - y1, line: { color: color || C.accent5, width: 1.5, endArrowType: "triangle" } });
}
function chartBase(extra) {
  return Object.assign({
    catAxisLabelColor: HX.dk1, valAxisLabelColor: HX.accent5,
    catAxisLabelFontFace: "+mn-lt", valAxisLabelFontFace: "+mn-lt", dataLabelFontFace: "+mn-lt", legendFontFace: "+mn-lt",
    catAxisLabelFontSize: 11, dataLabelFontSize: 11, dataLabelColor: HX.dk1,
    valGridLine: { style: "none" }, catGridLine: { style: "none" },
    valAxisHidden: true, catAxisLineShow: false, showValue: true, showLegend: false,
  }, extra);
}
// Vietnamese decimal comma via literal format on scaled values
const F2 = '0","00;"−"0","00';
const F2S = '"+"0","00;"−"0","00';
const F3S = '"+"0","000;"−"0","000';

// ================= SECTION: Mở đầu =================
pres.addSection({ title: "Mở đầu" });
{
  const s = pres.addSlide({ masterName: "DARK", sectionTitle: "Mở đầu" });
  s.addShape(S.ROUNDED_RECTANGLE, { x: 0.6, y: 0.5, w: 0.62, h: 0.62, rectRadius: 0.08, fill: { color: C.background1 }, line: { type: "none" }, objectName: "logo-bg" });
  s.addImage({ path: path.join(MEDIA, "image-1-1.png"), x: 0.66, y: 0.56, w: 0.5, h: 0.5, altText: "Logo Trường Đại học Bách Khoa TP.HCM" });
  txt(s, [
    { text: "TRƯỜNG ĐẠI HỌC BÁCH KHOA - ĐHQG-HCM", options: { breakLine: true, bold: true } },
    { text: "Khoa Quản lý Công nghiệp" },
  ], { x: 1.4, y: 0.55, w: 6, h: 0.55, fontSize: 11, color: C.background1, valign: "middle" });
  txt(s, "ĐỒ ÁN TỐT NGHIỆP · KỸ THUẬT CÔNG NGHIỆP", { x: 0.6, y: 1.6, w: 8.8, h: 0.3, fontSize: 11, bold: true, color: C.accent2, charSpacing: 1.5 });
  txt(s, "Ứng dụng khai phá dữ liệu trong dự báo thời gian xử lý và tối ưu hóa giá báo thầu",
    { x: 0.6, y: 1.95, w: 8.6, h: 1.25, fontFace: "Cambria", fontSize: 30, color: C.background1, valign: "top" });
  txt(s, "tại doanh nghiệp phân phối vật tư công nghiệp B2B", { x: 0.6, y: 3.2, w: 8.6, h: 0.4, fontFace: "Cambria", italic: true, fontSize: 18, color: C.accent6 });
  const cols = [["Học viên", "Chu Thái Nguyên · 2470590"], ["Giảng viên hướng dẫn", "TS. Nguyễn Vạng Phúc Nguyên"], ["Thời gian", "Tháng 12/2026"]];
  cols.forEach((c, i) => {
    txt(s, [
      { text: c[0].toUpperCase(), options: { breakLine: true, fontSize: 9, color: C.accent5, bold: true, charSpacing: 1 } },
      { text: c[1], options: { fontSize: 13, color: C.background1 } },
    ], { x: 0.6 + i * 3.0, y: 4.45, w: 2.9, h: 0.6 });
  });
  s.addNotes(NOTES[1]);
}

// ================= SECTION: Vấn đề =================
pres.addSection({ title: "Bối cảnh và vấn đề" });
{
  const s = content("BỐI CẢNH", "Khoảng 39 quyết định giá mỗi ngày, qua bốn khâu nội bộ", "Bối cảnh và vấn đề");
  const stages = [["Sales", "Tiếp nhận", "0,8"], ["WBS", "Phân rã kỹ thuật", "1,7"], ["Pricing", "Tính giá", "2,1"], ["Supply Chain", "Nguồn cung", "1,2"]];
  const x0 = 0.55, w = 1.85, gap = 0.5, y = 1.55;
  stages.forEach((st, i) => {
    const x = x0 + i * (w + gap);
    const hot = st[0] === "Pricing";
    card(s, x, y, w, 1.55, hot ? C.text2 : C.background2, "stage-" + st[0]);
    txt(s, st[0], { x: x + 0.18, y: y + 0.16, w: w - 0.3, h: 0.3, fontSize: 15, bold: true, color: hot ? C.background1 : C.text2 });
    txt(s, st[1], { x: x + 0.18, y: y + 0.46, w: w - 0.3, h: 0.28, fontSize: 11, color: hot ? C.accent6 : C.accent5 });
    txt(s, [{ text: st[2], options: { fontSize: 28, bold: true, color: hot ? C.accent2 : C.text2 } }, { text: "  ngày", options: { fontSize: 11, color: hot ? C.accent6 : C.accent5 } }],
      { x: x + 0.18, y: y + 0.85, w: w - 0.3, h: 0.5, valign: "bottom" });
    if (i < 3) arrow(s, x + w + 0.08, y + 0.78, x + w + gap - 0.08, y + 0.78);
  });
  txt(s, "Trung vị thời gian mỗi khâu · cam kết phản hồi (SLA) 7 ngày làm việc", { x: 0.55, y: 3.18, w: 8.9, h: 0.3, fontSize: 11, italic: true, color: C.accent5 });
  const stats = [["1.500", "hồ sơ báo giá (RFQ)"], ["8.249", "dòng hàng"], ["220", "khách hàng"], ["299", "ngày quan sát"]];
  stats.forEach((st, i) => {
    const x = 0.55 + i * 2.25;
    txt(s, st[0], { x, y: 3.85, w: 2.1, h: 0.55, fontSize: 30, bold: true, color: C.text2, fontFace: "Cambria" });
    txt(s, st[1], { x, y: 4.42, w: 2.1, h: 0.3, fontSize: 12, color: C.accent5 });
  });
  s.addNotes(NOTES[2]);
}
{
  const s = content("VẤN ĐỀ", "Hồ sơ trễ hạn, còn giá chào gần như không đổi theo cạnh tranh", "Bối cảnh và vấn đề");
  // left: time
  card(s, 0.55, 1.5, 3.6, 3.45, C.background2, "time-card");
  txt(s, "THỜI GIAN", { x: 0.8, y: 1.68, w: 3.2, h: 0.25, fontSize: 10, bold: true, color: C.accent5, charSpacing: 1.5 });
  txt(s, "37,67%", { x: 0.8, y: 1.98, w: 3.2, h: 0.8, fontSize: 44, bold: true, color: C.accent3, fontFace: "Cambria" });
  txt(s, "hồ sơ vượt cam kết 7 ngày (565 / 1.500)", { x: 0.8, y: 2.8, w: 3.2, h: 0.3, fontSize: 13, color: C.text1 });
  txt(s, [
    { text: "Trung vị 6,20 ngày", options: { bold: true, breakLine: true } },
    { text: "chỉ còn 0,8 ngày dự phòng", options: { color: C.accent5, breakLine: true } },
    { text: " ", options: { fontSize: 6, breakLine: true } },
    { text: "Pricing chậm nhất", options: { bold: true, breakLine: true } },
    { text: "cũng là khâu ra quyết định giá", options: { color: C.accent5 } },
  ], { x: 0.8, y: 3.35, w: 3.2, h: 1.5, fontSize: 13 });
  // right: price
  txt(s, "GIÁ", { x: 4.55, y: 1.55, w: 4.9, h: 0.25, fontSize: 10, bold: true, color: C.accent5, charSpacing: 1.5 });
  txt(s, "Tỷ lệ thắng theo cường độ cạnh tranh (%)", { x: 4.55, y: 1.82, w: 4.9, h: 0.25, fontSize: 12, color: C.text1 });
  s.addChart(pres.charts.BAR, [{ name: "Tỷ lệ thắng", labels: ["Thấp", "Trung bình", "Cao"], values: [7494, 6284, 5284] }],
    chartBase({ x: 4.45, y: 2.05, w: 5.0, h: 1.75, barDir: "col", barGapWidthPct: 70, chartColors: [HX.accent5, HX.accent5, HX.accent3],
      dataLabelPosition: "outEnd", dataLabelFormatCode: F2, valAxisMinVal: 0, valAxisMaxVal: 9000 }));
  txt(s, [
    { text: "−22,10", options: { fontSize: 24, bold: true, color: C.accent3, fontFace: "Cambria", breakLine: true } },
    { text: "điểm % tỷ lệ thắng", options: { fontSize: 11, color: C.accent5 } },
  ], { x: 4.55, y: 4.0, w: 2.3, h: 0.9 });
  txt(s, [
    { text: "0,35", options: { fontSize: 24, bold: true, color: C.text2, fontFace: "Cambria", breakLine: true } },
    { text: "điểm % thay đổi của markup", options: { fontSize: 11, color: C.accent5 } },
  ], { x: 7.0, y: 4.0, w: 2.45, h: 0.9 });
  s.addNotes(NOTES[3]);
}
{
  const s = content("CÂU HỎI NGHIÊN CỨU", "Ba bài toán nối tiếp và hai giả thuyết kiểm định", "Bối cảnh và vấn đề");
  const bt = [
    ["BT1", "Thời gian xử lý", "Biến động thời gian nằm ở khâu nào, vì sao?", "Thời gian dự báo"],
    ["BT2", "Xác suất thắng", "Yếu tố nào quyết định thắng hay thua?", "P(thắng) đã hiệu chuẩn"],
    ["BT3", "Giá chào", "Giá nào cho lợi nhuận kỳ vọng cao nhất?", "Chính sách giá"],
  ];
  const w = 2.6, gap = 0.55, y = 1.5;
  bt.forEach((b, i) => {
    const x = 0.55 + i * (w + gap);
    card(s, x, y, w, 2.05, C.background2, "bt-" + b[0]);
    txt(s, [{ text: b[0] + "  ", options: { bold: true, color: C.accent2 } }, { text: b[1], options: { bold: true, color: C.text2 } }],
      { x: x + 0.2, y: y + 0.18, w: w - 0.4, h: 0.32, fontSize: 15 });
    txt(s, b[2], { x: x + 0.2, y: y + 0.6, w: w - 0.4, h: 0.75, fontSize: 13 });
    txt(s, "→ " + b[3], { x: x + 0.2, y: y + 1.55, w: w - 0.4, h: 0.3, fontSize: 12, italic: true, color: C.accent5 });
    if (i < 2) arrow(s, x + w + 0.08, y + 1.02, x + w + gap - 0.08, y + 1.02, C.accent2);
  });
  // hypotheses
  card(s, 0.55, 3.8, 8.9, 1.2, C.text2, "hyp");
  txt(s, [
    { text: "H1  ", options: { bold: true, color: C.accent2 } },
    { text: "Giá cân bằng Nash cho lợi nhuận cao hơn định giá best-response.", options: { color: C.background1, breakLine: true } },
    { text: " ", options: { fontSize: 6, breakLine: true } },
    { text: "H2  ", options: { bold: true, color: C.accent2 } },
    { text: "Cộng giá bóng năng lực (capacity shadow price) vào giá chào vừa tăng lợi nhuận vừa giảm trễ hạn.", options: { color: C.background1 } },
  ], { x: 0.8, y: 3.95, w: 8.4, h: 0.95, fontSize: 13, valign: "middle" });
  s.addNotes(NOTES[4]);
}
{
  const s = content("PHƯƠNG PHÁP VÀ DỮ LIỆU", "Hai trục phương pháp trên dữ liệu hai cấp", "Bối cảnh và vấn đề");
  const colw = 4.15;
  card(s, 0.55, 1.5, colw, 2.4, C.background2, "axis1");
  txt(s, "TRỤC 1 · CRISP-DM", { x: 0.78, y: 1.66, w: 3.8, h: 0.25, fontSize: 10, bold: true, color: C.accent2, charSpacing: 1.5 });
  txt(s, [
    { text: "BT1  ", options: { bold: true, color: C.text2 } }, { text: "Hồi quy tuyến tính theo khâu, chẩn đoán giả định, sai số vững HC3", options: { breakLine: true } },
    { text: " ", options: { fontSize: 6, breakLine: true } },
    { text: "BT2  ", options: { bold: true, color: C.text2 } }, { text: "Logistic sáu nhóm biến, hiệu chuẩn, XGBoost đối chứng" },
  ], { x: 0.78, y: 2.0, w: 3.75, h: 1.3, fontSize: 13 });
  txt(s, "→ thời gian dự báo, P(thắng)", { x: 0.78, y: 3.45, w: 3.75, h: 0.3, fontSize: 12, italic: true, color: C.accent5 });
  arrow(s, 0.55 + colw + 0.06, 2.7, 0.55 + colw + 0.54, 2.7, C.accent2);
  const x2 = 0.55 + colw + 0.6;
  card(s, x2, 1.5, colw, 2.4, C.background2, "axis2");
  txt(s, "TRỤC 2 · VẬN TRÙ HỌC, KINH TẾ LƯỢNG", { x: x2 + 0.23, y: 1.66, w: 3.8, h: 0.25, fontSize: 10, bold: true, color: C.accent2, charSpacing: 1.5 });
  txt(s, [
    { text: "BT3  ", options: { bold: true, color: C.text2 } }, { text: "max (p − c) · P(thắng | p, x)", options: { breakLine: true } },
    { text: "Kiểm định H1, H2 có nhánh giả dược (placebo)", options: { bullet: true, breakLine: true } },
    { text: "Mô phỏng phát lại 1.500 hồ sơ thực", options: { bullet: true, breakLine: true } },
    { text: "Thiết kế A/B ba nhánh", options: { bullet: true } },
  ], { x: x2 + 0.23, y: 2.0, w: 3.75, h: 1.75, fontSize: 13, paraSpaceAfter: 3 });
  const d = [["ERP · CRM · Sourcing", "dữ liệu cấp hồ sơ và cấp dòng hàng"], ["7.519 dòng / 1.475 hồ sơ", "sau làm sạch, khuyết dưới 5%"], ["Tách 80/20 theo hồ sơ", "6.153 / 1.366 dòng, chống rò rỉ"]];
  d.forEach((r, i) => {
    const x = 0.55 + i * 3.0;
    txt(s, [{ text: r[0], options: { bold: true, color: C.text2, breakLine: true } }, { text: r[1], options: { fontSize: 11, color: C.accent5 } }],
      { x, y: 4.15, w: 2.85, h: 0.75, fontSize: 14 });
  });
  s.addNotes(NOTES[5]);
}

// ================= SECTION: Kết quả =================
pres.addSection({ title: "Kết quả" });
{
  const s = content("KẾT QUẢ · BT1 THỜI GIAN XỬ LÝ", "Biến động thời gian đến từ độ phức tạp chung của hồ sơ", "Kết quả");
  txt(s, "Hệ số biến thiên (CV) theo khâu", { x: 0.55, y: 1.5, w: 4.5, h: 0.25, fontSize: 12, color: C.text1 });
  s.addChart(pres.charts.BAR, [{ name: "CV", labels: ["Sales", "Pricing", "Supply Chain", "WBS"], values: [760, 521, 498, 478] }],
    chartBase({ x: 0.45, y: 1.8, w: 4.6, h: 2.6, barDir: "bar", barGapWidthPct: 55, catAxisOrientation: "maxMin",
      chartColors: [HX.accent2, HX.accent5, HX.accent5, HX.accent5], dataLabelPosition: "outEnd", dataLabelFormatCode: '0","000', valAxisMinVal: 0, valAxisMaxVal: 950 }));
  txt(s, "Sales khác biệt có ý nghĩa (bootstrap 2.000 lần); ba khâu còn lại tương đồng", { x: 0.55, y: 4.5, w: 4.5, h: 0.45, fontSize: 11, italic: true, color: C.accent5 });
  const st = [
    ["47,4%", "phương sai tổng là hiệp phương sai giữa các khâu"],
    ["0,619 ngày", "thêm mỗi lần làm rõ bản vẽ tại Pricing; biến mạnh nhất ở cả bốn khâu"],
    ["0,84 ngày", "MAE ngoài lớp. Breusch-Pagan p = 0,609: giữ thang gốc + HC3, bỏ log"],
  ];
  st.forEach((r, i) => {
    const y = 1.5 + i * 1.18;
    card(s, 5.45, y, 4.0, 1.04, C.background2, "bt1-stat" + i);
    txt(s, r[0], { x: 5.65, y: y + 0.12, w: 3.6, h: 0.45, fontSize: 22, bold: true, color: C.text2, fontFace: "Cambria" });
    txt(s, r[1], { x: 5.65, y: y + 0.56, w: 3.65, h: 0.45, fontSize: 11, color: C.text1 });
  });
  s.addNotes(NOTES[6]);
}
{
  const s = content("KẾT QUẢ · BT2 XÁC SUẤT THẮNG", "Giá quan trọng nhất, nhưng yếu tố phi giá cũng đủ dự báo", "Kết quả");
  txt(s, "Hệ số logistic chuẩn hóa (mỗi 1 độ lệch chuẩn), p < 0,01", { x: 0.55, y: 1.45, w: 5.6, h: 0.25, fontSize: 12, color: C.text1 });
  const labels = ["Giá so với kỳ vọng của khách", "Chất lượng nhà cung cấp", "Tồn kho cam kết giao", "Chứng nhận PPAP", "Khách hàng hiện hữu", "Phân hạng khách hàng", "Nhà cung cấp trong nước", "Thời gian dự báo (BT1)", "Cường độ cạnh tranh", "Độ sâu hàng đợi Pricing"];
  const vals = [838, 410, 285, 285, 240, 143, 116, -93, -133, -222];
  s.addChart(pres.charts.BAR, [{ name: "Hệ số", labels, values: vals }],
    chartBase({ x: 0.45, y: 1.7, w: 5.75, h: 3.35, barDir: "bar", barGapWidthPct: 40, catAxisOrientation: "maxMin", catAxisLabelFontSize: 10, dataLabelFontSize: 10,
      catAxisLabelPos: "low",
      chartColors: vals.map(v => v > 0 ? (v > 800 ? HX.accent2 : HX.accent1) : HX.accent3), dataLabelPosition: "outEnd", dataLabelFormatCode: F3S, valAxisMinVal: -400, valAxisMaxVal: 1100 }));
  card(s, 6.55, 1.5, 2.9, 1.55, C.text2, "auc");
  txt(s, "0,781", { x: 6.75, y: 1.62, w: 2.5, h: 0.6, fontSize: 34, bold: true, color: C.accent2, fontFace: "Cambria" });
  txt(s, [{ text: "AUC ngoài mẫu", options: { bold: true, breakLine: true } }, { text: "KTC 95% [0,758; 0,805] · Brier 0,181" }],
    { x: 6.75, y: 2.27, w: 2.6, h: 0.7, fontSize: 11, color: C.background1 });
  card(s, 6.55, 3.2, 2.9, 1.0, C.background2, "auc2");
  txt(s, "0,719", { x: 6.75, y: 3.28, w: 2.5, h: 0.45, fontSize: 24, bold: true, color: C.text2, fontFace: "Cambria" });
  txt(s, "AUC khi bỏ toàn bộ biến giá", { x: 6.75, y: 3.75, w: 2.6, h: 0.3, fontSize: 11 });
  txt(s, "Hệ số hàng đợi và thời gian là liên hệ có điều kiện trên dữ liệu quan sát, chưa phải nhân quả.",
    { x: 6.55, y: 4.35, w: 2.9, h: 0.7, fontSize: 11, italic: true, color: C.accent5 });
  s.addNotes(NOTES[7]);
}
{
  const s = content("KẾT QUẢ · BT3 GIÁ CHÀO", "Định giá theo xác suất thắng: +13,91% lợi nhuận kỳ vọng", "Kết quả");
  card(s, 0.55, 1.45, 8.9, 0.62, C.background2, "formula");
  txt(s, [{ text: "E[π](p) = (p − c) · P(thắng | p, x)", options: { fontFace: "Cambria", fontSize: 17, color: C.text2 } },
    { text: "     p giới hạn trong dải giá lịch sử P5-P95 · tập kiểm tra 1.366 dòng", options: { fontSize: 11, color: C.accent5 } }],
    { x: 0.8, y: 1.45, w: 8.5, h: 0.62, valign: "middle" });
  txt(s, "Uplift lợi nhuận kỳ vọng so với giá lịch sử (%)", { x: 0.55, y: 2.25, w: 5.6, h: 0.25, fontSize: 12 });
  s.addChart(pres.charts.BAR, [{ name: "Uplift", labels: ["Cost-plus (markup trung vị)", "Nash A · kẹp 85%", "Nash C · kẹp 32%", "CBPO · kẹp 36%"], values: [27, 406, 1045, 1391] }],
    chartBase({ x: 0.45, y: 2.5, w: 5.75, h: 2.2, barDir: "bar", barGapWidthPct: 45, catAxisOrientation: "maxMin",
      chartColors: [HX.accent5, HX.accent5, HX.accent5, HX.accent2], dataLabelPosition: "outEnd", dataLabelFormatCode: '"+"0","00"%"', valAxisMinVal: 0, valAxisMaxVal: 1750 }));
  txt(s, "Nash B: −29,90%, kẹp 100%, nằm ngoài thang", { x: 0.55, y: 4.72, w: 5.6, h: 0.3, fontSize: 11, italic: true, color: C.accent5 });
  card(s, 6.55, 2.25, 2.9, 1.25, C.text2, "ci");
  txt(s, "[9,05; 18,99]", { x: 6.75, y: 2.37, w: 2.6, h: 0.5, fontSize: 22, bold: true, color: C.accent2, fontFace: "Cambria" });
  txt(s, "KTC 95% theo hồ sơ, bootstrap 2.000 lần", { x: 6.75, y: 2.9, w: 2.6, h: 0.5, fontSize: 11, color: C.background1 });
  card(s, 6.55, 3.65, 2.9, 1.25, C.background2, "model");
  txt(s, "+11,74%", { x: 6.75, y: 3.77, w: 2.6, h: 0.5, fontSize: 22, bold: true, color: C.text2, fontFace: "Cambria" });
  txt(s, "so với kỳ vọng của chính mô hình tại giá lịch sử", { x: 6.75, y: 4.3, w: 2.6, h: 0.5, fontSize: 11 });
  s.addNotes(NOTES[8]);
}
{
  const s = content("KẾT QUẢ · KIỂM ĐỊNH H1, H2", "Cả hai giả thuyết bị bác bỏ, và lý do chỉ ra hướng đi", "Kết quả");
  const w = 4.3;
  // H1
  card(s, 0.55, 1.45, w, 2.55, C.background2, "h1");
  txt(s, "H1 · Giá cân bằng tốt hơn?", { x: 0.78, y: 1.6, w: 2.8, h: 0.3, fontSize: 14, bold: true, color: C.text2 });
  pill(s, "BÁC BỎ", 3.6, 1.6, 1.05, C.accent3);
  txt(s, "Độ dốc log-log của biên giá theo số đối thủ", { x: 0.78, y: 2.0, w: 3.9, h: 0.25, fontSize: 11, color: C.accent5 });
  const rows = [["Giá lịch sử", "−0,003"], ["Giá tối ưu (CBPO)", "−0,37"], ["Lý thuyết cân bằng", "−1"]];
  rows.forEach((r, i) => {
    txt(s, r[0], { x: 0.78, y: 2.32 + i * 0.36, w: 2.6, h: 0.3, fontSize: 13 });
    txt(s, r[1], { x: 3.4, y: 2.32 + i * 0.36, w: 1.25, h: 0.3, fontSize: 13, bold: true, align: "right", color: C.text2 });
  });
  txt(s, "Nash C thấp hơn CBPO 3,46 điểm % [−4,30; −2,72]", { x: 0.78, y: 3.5, w: 3.9, h: 0.4, fontSize: 11, italic: true, color: C.accent5 });
  // H2
  const x2 = 0.55 + w + 0.3;
  card(s, x2, 1.45, w, 2.55, C.background2, "h2");
  txt(s, "H2 · Cộng giá bóng vào giá?", { x: x2 + 0.23, y: 1.6, w: 2.8, h: 0.3, fontSize: 14, bold: true, color: C.text2 });
  pill(s, "BÁC BỎ", x2 + 3.05, 1.6, 1.05, C.accent3);
  txt(s, "So với nhánh giả dược nâng giá đồng loạt", { x: x2 + 0.23, y: 2.0, w: 3.9, h: 0.25, fontSize: 11, color: C.accent5 });
  txt(s, [{ text: "−0,18", options: { fontSize: 34, bold: true, color: C.accent3, fontFace: "Cambria" } }, { text: "  điểm %", options: { fontSize: 13, color: C.text1 } }],
    { x: x2 + 0.23, y: 2.3, w: 3.9, h: 0.7, valign: "middle" });
  txt(s, "KTC 95% [−0,27; −0,11]", { x: x2 + 0.23, y: 3.0, w: 3.9, h: 0.3, fontSize: 12 });
  txt(s, "Tỷ lệ trễ giữ nguyên 37,67% ở cả hai nhánh", { x: x2 + 0.23, y: 3.5, w: 3.9, h: 0.4, fontSize: 11, italic: true, color: C.accent5 });
  // insight
  card(s, 0.55, 4.15, 8.9, 0.85, C.text2, "insight");
  txt(s, [{ text: "Giá được quyết định khi hồ sơ đã nằm trong hàng đợi. ", options: { color: C.background1 } },
    { text: "Giá bóng phải dùng sớm hơn: để xếp thứ tự xử lý.", options: { bold: true, color: C.accent2 } }],
    { x: 0.8, y: 4.15, w: 8.4, h: 0.85, fontSize: 14, valign: "middle" });
  s.addNotes(NOTES[9]);
}
{
  const s = content("KẾT QUẢ · MÔ PHỎNG LIÊN KỲ", "Giá bóng tạo giá trị khi dùng để xếp thứ tự hồ sơ", "Kết quả");
  txt(s, "Chênh lợi nhuận ròng sau chi phí trễ (điểm %) · 200 lần lặp", { x: 0.55, y: 1.45, w: 5.8, h: 0.25, fontSize: 12 });
  s.addChart(pres.charts.BAR, [
    { name: "C1 thận trọng", labels: ["Đồng bộ (P4) so với giả dược", "Chỉ phân luồng G2", "Chỉ giá bóng trong giá"], values: [191, 240, -41] },
    { name: "C2 lạc quan", labels: ["Đồng bộ (P4) so với giả dược", "Chỉ phân luồng G2", "Chỉ giá bóng trong giá"], values: [656, 710, -41] },
  ], chartBase({ x: 0.45, y: 1.7, w: 5.9, h: 3.0, barDir: "col", barGapWidthPct: 60, chartColors: [HX.accent5, HX.accent2],
    dataLabelPosition: "outEnd", dataLabelFormatCode: F2S, valAxisMinVal: -150, valAxisMaxVal: 850, showLegend: true, legendPos: "t", legendFontSize: 11,
    catAxisLabelFontSize: 10 }));
  txt(s, "Phát lại 1.500 hồ sơ thực; hai kịch bản hiệu chỉnh hàng đợi C1, C2", { x: 0.55, y: 4.72, w: 5.8, h: 0.3, fontSize: 11, italic: true, color: C.accent5 });
  card(s, 6.65, 1.5, 2.8, 2.0, C.text2, "viol");
  txt(s, "TỶ LỆ TRỄ CAM KẾT", { x: 6.85, y: 1.65, w: 2.5, h: 0.25, fontSize: 10, bold: true, color: C.accent6, charSpacing: 1.5 });
  txt(s, [{ text: "37,67%", options: { color: C.accent6, fontSize: 16 } }, { text: "  →", options: { color: C.accent6, fontSize: 16 } }],
    { x: 6.85, y: 1.98, w: 2.5, h: 0.35 });
  txt(s, "32,2%", { x: 6.85, y: 2.35, w: 2.5, h: 0.6, fontSize: 34, bold: true, color: C.accent2, fontFace: "Cambria" });
  txt(s, "C2; kịch bản C1: 36,0%", { x: 6.85, y: 2.98, w: 2.5, h: 0.3, fontSize: 11, color: C.background1 });
  txt(s, [{ text: "Dương ở 200/200 lần lặp.", options: { bold: true, breakLine: true } },
    { text: "Kết quả mô phỏng, cần thử nghiệm A/B để xác nhận.", options: { italic: true, color: C.accent5 } }],
    { x: 6.65, y: 3.7, w: 2.8, h: 1.1, fontSize: 12 });
  s.addNotes(NOTES[10]);
}
{
  const s = content("ĐỐI CHIẾU MỤC TIÊU", "Ba mục tiêu đạt, hai mục tiêu đạt có điều kiện", "Kết quả");
  const rows = [
    ["MT1", "Dự báo thời gian, tìm khâu gây biến động", "MAE 0,84 ngày; Sales CV 0,760; 47,4% hiệp phương sai", "ĐẠT", C.accent4],
    ["MT2", "Xác suất thắng có hiệu chuẩn", "AUC 0,781 ≥ 0,70; Brier 0,181; hệ số đúng dấu", "ĐẠT", C.accent4],
    ["MT3", "Tối ưu giá, kiểm định H1", "+13,91% [9,05; 18,99]; H1 bị bác bỏ", "ĐẠT PHẦN GIÁ", C.accent2],
    ["MT4", "Giá bóng năng lực, kiểm định H2", "Trong giá −0,18 điểm; phân luồng +1,91 đến +6,56 (mô phỏng)", "TÁCH ĐÔI", C.accent2],
    ["MT5", "Phương án thử nghiệm A/B", "Ba nhánh, 382 hồ sơ/nhánh, 7,5 tháng", "ĐẠT · THIẾT KẾ", C.accent4],
  ];
  rows.forEach((r, i) => {
    const y = 1.45 + i * 0.71;
    if (i % 2 === 0) card(s, 0.55, y, 8.9, 0.63, C.background2, "row" + i);
    txt(s, r[0], { x: 0.75, y, w: 0.6, h: 0.63, fontSize: 14, bold: true, color: C.accent2, valign: "middle" });
    txt(s, r[1], { x: 1.4, y, w: 2.75, h: 0.63, fontSize: 13, bold: true, color: C.text2, valign: "middle" });
    txt(s, r[2], { x: 4.25, y, w: 3.35, h: 0.63, fontSize: 12, valign: "middle" });
    pill(s, r[3], 7.75, y + 0.165, 1.55, r[4]);
  });
  s.addNotes(NOTES[11]);
}

// ================= SECTION: Kiến nghị và kết luận =================
pres.addSection({ title: "Kiến nghị và kết luận" });
{
  const s = content("KIẾN NGHỊ", "Bốn việc theo dòng chảy của hồ sơ", "Kiến nghị và kết luận");
  const items = [
    ["Giảm làm rõ bản vẽ", "Chuẩn hóa yêu cầu kỹ thuật lúc tiếp nhận để cắt chính khối lượng việc."],
    ["Bộ lọc phân luồng tại Sales-WBS", "Xếp thứ tự theo giá bóng (quy tắc G2), chưa từ chối hồ sơ."],
    ["Không dùng giá để điều tiết hàng đợi", "Bỏ mọi công thức giá có gắn hệ số hàng đợi."],
    ["Định giá theo xác suất thắng", "Áp cho hồ sơ đã xếp lịch; đặc tả C làm điểm neo khi có từ 3 đối thủ."],
  ];
  items.forEach((it, i) => {
    const col = i % 2, row = Math.floor(i / 2);
    const x = 0.55 + col * 4.55, y = 1.45 + row * 1.35;
    card(s, x, y, 4.35, 1.2, C.background2, "rec" + i);
    numCircle(s, i + 1, x + 0.2, y + 0.2, 0.42);
    txt(s, it[0], { x: x + 0.8, y: y + 0.18, w: 3.4, h: 0.35, fontSize: 14, bold: true, color: C.text2 });
    txt(s, it[1], { x: x + 0.8, y: y + 0.55, w: 3.4, h: 0.6, fontSize: 12 });
  });
  card(s, 0.55, 4.25, 8.9, 0.75, C.text2, "measure");
  txt(s, [{ text: "Cần đo ngay  ", options: { bold: true, color: C.accent2 } },
    { text: "chi phí thực của một lần trễ (hòa vốn ≈ 149 USD) và độ nhạy thời gian của khách hàng", options: { color: C.background1 } }],
    { x: 0.8, y: 4.25, w: 8.4, h: 0.75, fontSize: 13, valign: "middle" });
  s.addNotes(NOTES[12]);
}
{
  const s = content("KẾ HOẠCH THỰC HIỆN", "Lộ trình khoảng 15 tháng, có nhánh đối chứng", "Kiến nghị và kết luận");
  const X0 = 0.75, X1 = 9.25, M = 16; // months 0..16
  const mx = m => X0 + (X1 - X0) * m / M;
  // axis
  s.addShape(S.LINE, { x: X0, y: 2.05, w: X1 - X0, h: 0, line: { color: C.accent6, width: 1.25 } });
  [0, 3, 6, 9, 12, 15].forEach(m => {
    s.addShape(S.LINE, { x: mx(m), y: 1.97, w: 0, h: 0.16, line: { color: C.accent5, width: 1 } });
    txt(s, "T" + m, { x: mx(m) - 0.3, y: 1.62, w: 0.6, h: 0.28, fontSize: 11, color: C.accent5, align: "center" });
  });
  const ph = [
    [0, 1, "GĐ1 · Chuẩn bị", "1 tháng", "Xác nhận dữ liệu, đăng ký trước chỉ tiêu", C.accent5],
    [1, 3, "GĐ2 · Thí điểm", "2 tháng", "Bộ lọc G2, giảm làm rõ bản vẽ, đo chi phí trễ", C.accent1],
    [3, 15.3, "GĐ3 · A/B ba nhánh", "7,5 → 12,3 tháng", "Hiện trạng · định giá mới · giả dược", C.accent2],
  ];
  ph.forEach((p, i) => {
    s.addShape(S.ROUNDED_RECTANGLE, { x: mx(p[0]) + 0.02, y: 2.3, w: mx(p[1]) - mx(p[0]) - 0.04, h: 0.36, rectRadius: 0.06, fill: { color: p[5] }, line: { type: "none" }, objectName: "phase" + i });
  });
  const lab = [[0.55, 2.05], [2.7, 2.3], [5.15, 4.3]];
  ph.forEach((p, i) => {
    txt(s, [{ text: p[2], options: { bold: true, color: C.text2, breakLine: true } }, { text: p[3], options: { color: C.accent2, bold: true, breakLine: true } }, { text: p[4], options: { fontSize: 11 } }],
      { x: lab[i][0], y: 2.85, w: lab[i][1], h: 1.0, fontSize: 13 });
  });
  // milestones in phase 3
  [[10.5, "lợi nhuận"], [15.3, "tỷ lệ thắng"]].forEach(m => {
    s.addShape(S.OVAL, { x: mx(m[0]) - 0.08, y: 2.4, w: 0.16, h: 0.16, fill: { color: C.background1 }, line: { color: C.text2, width: 1.25 }, objectName: "ms" });
  });
  txt(s, "Mốc kết luận: tháng 10,5 về lợi nhuận, tháng 15,3 về tỷ lệ thắng (không giảm quá 5 điểm)", { x: 5.15, y: 3.85, w: 4.3, h: 0.5, fontSize: 11, italic: true, color: C.accent5 });
  card(s, 0.55, 4.45, 8.9, 0.6, C.background2, "gd4");
  txt(s, [{ text: "GĐ4 · Triển khai nhánh thắng  ", options: { bold: true, color: C.text2 } },
    { text: "huấn luyện lại định kỳ; chỉ bật chế độ từ chối khi chi phí trễ thực vượt ≈ 149 USD", options: { fontSize: 12 } }],
    { x: 0.75, y: 4.45, w: 8.6, h: 0.6, fontSize: 13, valign: "middle" });
  s.addNotes(NOTES[13]);
}
{
  const s = content("GIỚI HẠN", "Bốn giới hạn quyết định phạm vi của kết luận", "Kiến nghị và kết luận");
  const items = [
    ["Một doanh nghiệp, 299 ngày", "Dữ liệu ẩn danh có tiêm nhiễu: kết luận định tính bền hơn từng con số."],
    ["Không thấy giá đối thủ", "Số đối thủ hiệu dụng là hiệu chỉnh, chưa phải nhận dạng."],
    ["Chưa phải quan hệ nhân quả", "Hệ số hàng đợi, thời gian là liên hệ có điều kiện; mô phỏng có thể đánh giá cao phân luồng."],
    ["Mô phỏng một tầng", "C1 và C2 là một khoảng định hướng, không phải dự báo điểm."],
  ];
  items.forEach((it, i) => {
    const col = i % 2, row = Math.floor(i / 2);
    const x = 0.55 + col * 4.55, y = 1.45 + row * 1.35;
    card(s, x, y, 4.35, 1.2, C.background2, "lim" + i);
    numCircle(s, i + 1, x + 0.2, y + 0.2, 0.42, C.accent5);
    txt(s, it[0], { x: x + 0.8, y: y + 0.18, w: 3.4, h: 0.35, fontSize: 14, bold: true, color: C.text2 });
    txt(s, it[1], { x: x + 0.8, y: y + 0.55, w: 3.4, h: 0.6, fontSize: 12 });
  });
  txt(s, [{ text: "Hướng tiếp theo  ", options: { bold: true, color: C.accent2 } },
    { text: "ngẫu nhiên hóa thứ tự xử lý để đo độ nhạy thời gian · đấu giá chấm điểm (Che, 1993) · tối ưu giá cấp hồ sơ" }],
    { x: 0.55, y: 4.3, w: 8.9, h: 0.65, fontSize: 12, valign: "middle" });
  s.addNotes(NOTES[14]);
}
{
  const s = pres.addSlide({ masterName: "DARK", sectionTitle: "Kiến nghị và kết luận" });
  txt(s, "KẾT LUẬN", { x: 0.6, y: 0.55, w: 8.8, h: 0.3, fontSize: 11, bold: true, color: C.accent2, charSpacing: 1.5 });
  txt(s, [{ text: "Giá điều khiển biên lợi nhuận.", options: { breakLine: true } }, { text: "Thứ tự xử lý điều khiển năng lực.", options: { color: C.accent2 } }],
    { x: 0.6, y: 0.95, w: 8.8, h: 1.3, fontFace: "Cambria", fontSize: 30, color: C.background1 });
  txt(s, "Hai đòn bẩy cần chạy đồng bộ, không thay thế nhau.", { x: 0.6, y: 2.3, w: 8.8, h: 0.4, fontSize: 15, italic: true, color: C.accent6 });
  const cols = [
    ["THỰC TIỄN", "Khung định giá theo xác suất thắng, bộ lọc phân luồng theo giá bóng, thiết kế A/B ba nhánh"],
    ["HỌC THUẬT", "Ranh giới áp dụng của cân bằng thuần giá trên danh mục B2B dị chất"],
    ["PHƯƠNG PHÁP", "Giả thuyết đặt trước, tách tập theo hồ sơ, nhánh giả dược, mã nguồn tái lập"],
  ];
  cols.forEach((c, i) => {
    const x = 0.6 + i * 3.0;
    s.addShape(S.LINE, { x, y: 3.2, w: 2.7, h: 0, line: { color: C.accent5, width: 0.75 } });
    txt(s, [{ text: c[0], options: { bold: true, color: C.accent2, fontSize: 10, charSpacing: 1.5, breakLine: true } }, { text: c[1], options: { color: C.background1, fontSize: 13 } }],
      { x, y: 3.35, w: 2.75, h: 1.5 });
  });
  s.addNotes(NOTES[15]);
}
{
  const s = pres.addSlide({ masterName: "DARK", sectionTitle: "Kiến nghị và kết luận" });
  txt(s, "Xin cảm ơn Quý Thầy Cô", { x: 0.6, y: 1.7, w: 8.8, h: 0.9, fontFace: "Cambria", fontSize: 36, color: C.background1 });
  txt(s, "Em rất mong nhận được câu hỏi và góp ý của Hội đồng.", { x: 0.6, y: 2.6, w: 8.8, h: 0.4, fontSize: 16, color: C.accent6 });
  txt(s, "Chu Thái Nguyên · 2470590  ·  GVHD: TS. Nguyễn Vạng Phúc Nguyên", { x: 0.6, y: 4.5, w: 8.8, h: 0.3, fontSize: 12, color: C.accent5 });
  s.addNotes(NOTES[16]);
}

// ================= SECTION: Dự phòng =================
pres.addSection({ title: "Dự phòng" });
{
  const s = content("DỰ PHÒNG · D1 BA ĐẶC TẢ CÂN BẰNG", "Hai đặc tả suy biến, một đặc tả phục hồi", "Dự phòng");
  txt(s, [{ text: "β*(c) = c + (c̄ − c) / N", options: { fontFace: "Cambria", fontSize: 16, color: C.text2 } },
    { text: "     nghiệm dạng đóng, chi phí phân phối đều (Krishna, 2009), áp cho từng dòng hàng", options: { fontSize: 11, color: C.accent5 } }],
    { x: 0.55, y: 1.45, w: 8.9, h: 0.4, valign: "middle" });
  const H = { bold: true, color: C.background1, fill: { color: C.text2 }, fontSize: 11 };
  const rows = [
    [{ text: "Đặc tả", options: H }, { text: "Cận trên chi phí c̄", options: H }, { text: "Uplift", options: H }, { text: "Kẹp biên", options: H }, { text: "Đọc", options: H }],
    ["Nash A", "Miền tuyệt đối chung cho mọi mặt hàng", "+4,06%", "85,4%", "Suy biến"],
    ["Nash B", "Miền tỷ lệ theo biến thiên giá mục tiêu", "−29,90%", "100%", "Suy biến"],
    ["Nash C", "Cận dự trữ cấp dòng hàng (Sourcing), N thực tế (CRM)", "+10,45%", "32,4%", "Phục hồi"],
    ["CBPO", "Tham chiếu: định giá theo xác suất thắng", "+13,91%", "36,4%", "Tốt nhất"],
  ];
  s.addTable(rows, { x: 0.55, y: 2.0, w: 8.9, colW: [1.0, 4.3, 1.1, 1.1, 1.4], fontSize: 12, color: HX.dk1, fontFace: "Calibri",
    border: { type: "solid", pt: 0.5, color: HX.accent6 }, rowH: 0.42, valign: "middle", margin: [0.04, 0.1, 0.04, 0.1] });
  txt(s, "Độ dốc ≈ −1 của đặc tả C là đồng nhất thức theo định nghĩa, nên không dùng làm bằng chứng cho H1. Ở N = 2, đặc tả C chạm biên trên 99%: chỉ dùng làm neo khi có từ 3 đối thủ.",
    { x: 0.55, y: 4.3, w: 8.9, h: 0.7, fontSize: 12, italic: true, color: C.accent5 });
  s.addNotes(NOTES.D1);
}
{
  const s = content("DỰ PHÒNG · D2 HIỆU CHUẨN VÀ ROC", "Xác suất dự báo bám sát tỷ lệ thắng thực tế", "Dự phòng");
  const w = 8.9, h = w * 1232 / 3270;
  s.addImage({ path: path.join(MEDIA, "image-23-1.png"), x: 0.55, y: 1.4, w, h, altText: "Hình 4.4: (A) đường cong hiệu chuẩn trên tập kiểm tra; (B) đường cong ROC ngoài mẫu, AUC 0,781" });
  txt(s, "Hình 4.4 · tập kiểm tra 1.366 dòng hàng · AUC 0,781 [0,758; 0,805], Brier 0,181 · XGBoost đối chứng AUC 0,784",
    { x: 0.55, y: 4.85, w: 8.9, h: 0.3, fontSize: 11, italic: true, color: C.accent5 });
  s.addNotes(NOTES.D2);
}
{
  const s = content("DỰ PHÒNG · D3 MẶT PHẲNG CHUYỂN PHA", "Quy tắc G2 dương ở cả 30 ô của mặt phẳng chuyển pha", "Dự phòng");
  const w = 8.9, h = w * 1351 / 4470;
  s.addImage({ path: path.join(MEDIA, "image-24-1.png"), x: 0.55, y: 1.45, w, h, altText: "Hình 5.5: mặt phẳng chuyển pha theo độ nhạy thời gian k và chi phí vi phạm π_SLA" });
  txt(s, [{ text: "Trục: ", options: { bold: true } }, { text: "hệ số nhân k cho độ nhạy thời gian (0 đến 3) × chi phí một lần trễ π_SLA (0,5 đến 5 lần biên).", options: { breakLine: true } },
    { text: "Đọc: ", options: { bold: true } }, { text: "G2 vượt giả dược ở 30/30 ô; biến thể G1 đổi dấu ở 15/30 ô, nên quy tắc phải tính đến hạn chót." }],
    { x: 0.55, y: 4.3, w: 8.9, h: 0.75, fontSize: 12 });
  s.addNotes(NOTES.D3);
}
{
  const s = content("DỰ PHÒNG · D4 CỠ MẪU THỬ NGHIỆM A/B", "Thời gian chạy bị ràng buộc bởi chỉ tiêu bảo vệ tỷ lệ thắng", "Dự phòng");
  const st = [["0,200", "ICC lợi nhuận"], ["1,818", "hiệu ứng thiết kế"], ["5,10", "dòng hàng mỗi hồ sơ"], ["152,5", "hồ sơ mỗi tháng"]];
  st.forEach((r, i) => {
    const x = 0.55 + i * 2.25;
    txt(s, [{ text: r[0], options: { fontSize: 24, bold: true, color: C.text2, fontFace: "Cambria", breakLine: true } }, { text: r[1], options: { fontSize: 11, color: C.accent5 } }],
      { x, y: 1.4, w: 2.1, h: 0.8 });
  });
  const H = { bold: true, color: C.background1, fill: { color: C.text2 }, fontSize: 11, align: "center" };
  const rows = [
    [{ text: "Chỉ tiêu, hiệu ứng cần phát hiện", options: Object.assign({}, H, { align: "left" }) }, { text: "2 nhánh: hồ sơ", options: H }, { text: "Tháng", options: H }, { text: "3 nhánh: hồ sơ", options: H }, { text: "Tháng", options: H }],
    ["Lợi nhuận, uplift 14% (mức CBPO)", "316", "4,1", "382", "7,5"],
    ["Lợi nhuận, uplift 5%", "2.476", "32,5", "2.998", "59,0"],
    ["Tỷ lệ thắng không giảm quá 5 điểm %", "516", "6,8", "625", "12,3"],
    ["Tỷ lệ thắng không giảm quá 3 điểm %", "1.434", "18,8", "1.737", "34,2"],
  ].map((r, i) => i === 0 ? r : r.map((c, j) => ({ text: c, options: { align: j === 0 ? "left" : "center" } })));
  s.addTable(rows, { x: 0.55, y: 2.35, w: 8.9, colW: [3.9, 1.25, 1.25, 1.25, 1.25], fontSize: 12, color: HX.dk1, fontFace: "Calibri",
    border: { type: "solid", pt: 0.5, color: HX.accent6 }, rowH: 0.38, valign: "middle", margin: [0.04, 0.1, 0.04, 0.1] });
  txt(s, "α = 0,05 (Bonferroni α/2 cho ba nhánh), công suất 0,80 · ngẫu nhiên hóa theo hồ sơ · Bảng 5.13", { x: 0.55, y: 4.4, w: 8.9, h: 0.3, fontSize: 11, italic: true, color: C.accent5 });
  s.addNotes(NOTES.D4);
}
{
  const s = content("DỰ PHÒNG · D5 ĐỘ LỚN CỦA GIÁ BÓNG", "Đủ để xếp thứ tự, chưa đủ để từ chối hồ sơ", "Dự phòng");
  const H = { bold: true, color: C.background1, fill: { color: C.text2 }, fontSize: 11 };
  const rows = [
    [{ text: "Đại lượng", options: H }, { text: "Giá trị", options: H }, { text: "Ghi chú", options: H }],
    ["Lợi nhuận kỳ vọng trung vị mỗi hồ sơ", "81,9 USD", "Theo CBPO, tập kiểm tra"],
    ["Giá bóng mỗi hồ sơ tại hàng đợi trung vị (Q = 9)", "9,65 USD", "11,8% lợi nhuận trung vị"],
    ["Hồ sơ có lợi nhuận dưới giá bóng", "9 / 295 = 3,1%", "Ứng viên từ chối"],
    ["Phần lợi nhuận / khối lượng của nhóm đó", "0,27% / 0,81%", "Từ chối gần như không giải phóng năng lực"],
    ["Chi phí trễ hòa vốn", "149 USD", "≈ 4,2 lần biên; cần số liệu kế toán"],
  ];
  s.addTable(rows, { x: 0.55, y: 1.45, w: 8.9, colW: [4.0, 1.7, 3.2], fontSize: 12, color: HX.dk1, fontFace: "Calibri",
    border: { type: "solid", pt: 0.5, color: HX.accent6 }, rowH: 0.42, valign: "middle", margin: [0.04, 0.1, 0.04, 0.1] });
  card(s, 0.55, 4.2, 8.9, 0.75, C.text2, "d5");
  txt(s, "Bộ lọc chạy ở chế độ xếp thứ tự. Chỉ cân nhắc chế độ từ chối khi đo được chi phí thực của một lần trễ.",
    { x: 0.8, y: 4.2, w: 8.4, h: 0.75, fontSize: 13, color: C.background1, valign: "middle" });
  s.addNotes(NOTES.D5);
}

(async () => {
  await pres.writeFile({ fileName: OUT });
  await applyTheme(OUT, THEME);
  console.log("wrote", OUT);
})();
