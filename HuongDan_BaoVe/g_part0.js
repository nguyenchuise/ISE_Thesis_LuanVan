// PHAN A: cap nhat theo ban luan van 3.1 — doc truoc
module.exports=function(G){
const {L,D,f,fs_,fp,pct,pv,n0,coef,POL,note,warn,Q}=G;
const {C,run,p,h1,h2,mkTable,cap}=L;
const k=[]; const S1=D.S1, B3=D.B3, SIM=D.SIM, CI=D.CI, SD=D.SD, B12=D.B12;
const cb=POL["CBPO Realistic (kẹp P5–P95)"], M1=SIM.main.C1["1.0"], M2=SIM.main.C2["1.0"];
const K=CI.CI95_bootstrap_ho_so, KC=CI.CI95_ket_hop_beta_va_ho_so, P0=CI.point, KQ=CI.trong_so_so_luong;
const iv=(a,d=2)=>`[${f(a[0],d)}; ${f(a[1],d)}]`;
const sp=SD.cap["Sales-Pricing"], tv=SD.tat_vs_tong4;

k.push(h1("PHẦN A. CẬP NHẬT THEO BẢN LUẬN VĂN 3.2 — ĐỌC TRƯỚC"));
k.push(p("Bản 3.2 (28-11-2026) sắp xếp lại toàn bộ luận văn theo khung báo cáo bảy chương của thầy hướng dẫn; nội dung phân tích và mọi con số của bản 3.1 giữ nguyên. Mục A.0 đối chiếu cấu trúc mới với cấu trúc cũ. Các mục A.1–A.5 tóm lại những gì bản 3.1 đã sửa so với bản 3.0, với số mục đã đổi theo bản 3.2. Các phần 0–XI phía sau cũng đã được cập nhật số mục, số bảng và số hình."));

k.push(h2("A.0. Bản 3.2: cấu trúc bảy chương"));
k.push(p("Khung mới tách phần mô tả đối tượng và chứng minh vấn đề thành một chương riêng (Chương 3), gom lý thuyết, nghiên cứu liên quan và phương pháp luận về Chương 2, và chia phần giải quyết vấn đề thành hai chương: Chương 4 cho hai bài toán dự báo, Chương 5 cho bài toán tối ưu giá cùng mô phỏng và thiết kế thực nghiệm. Mỗi bài toán giờ được trình bày liền mạch từ đặc tả tới kết quả, thay vì tách phương pháp (Chương 3 cũ) khỏi kết quả (Chương 4 cũ)."));
k.push(mkTable(["Bản 3.2","Nội dung","Lấy từ bản 3.1"],[
  ["Chương 1. Giới thiệu","Ngữ cảnh; vấn đề ứng dụng và khoảng trống; câu hỏi nghiên cứu; năm mục tiêu đo lường được (mới, Bảng 1.3); phạm vi và giới hạn; cấu trúc báo cáo","§1.1, §1.3–1.6, §1.8; đoạn học thuật của §1.2.4"],
  ["Chương 2. Cơ sở lý thuyết","2.1 lý thuyết thống kê và đấu thầu; 2.2 nghiên cứu liên quan, ưu nhược điểm và điểm kế thừa (mới, Bảng 2.3), định vị, đóng góp mới; 2.3 phương pháp luận: khung hai trục, quy trình gắn mục tiêu (mới, Bảng 2.5), bộ chỉ số, ba lớp kiểm chứng (mới, Bảng 2.7)","§2.1–2.5, §1.7, §3.5, Hình 3.1"],
  ["Chương 3. Đối tượng nghiên cứu","Doanh nghiệp, quy trình báo giá, hệ thống dữ liệu, quy mô; các biểu hiện của vấn đề kèm số liệu; hướng giải pháp (mới, Bảng 3.4)","đoạn 2–3 của §1.1, §1.2, §3.1.1"],
  ["Chương 4. Giải quyết vấn đề (I)","Chuẩn bị dữ liệu; BT1 và BT2 từ đặc tả tới kết quả; kết quả sơ bộ (mới, Mục 4.4)","§3.1.2–3.3, §4.1–4.2"],
  ["Chương 5. Giải quyết vấn đề (II)","BT3: mô hình và kết quả; mô phỏng liên kỳ; tổng hợp ba bài toán; thiết kế thực nghiệm A/B","§3.4, §3.6, §4.3–4.6"],
  ["Chương 6. Phân tích kết quả và thảo luận","Ba trụ cột biện luận, hạn chế, đóng góp thực chất","Chương 5"],
  ["Chương 7. Kết luận và kiến nghị","Kết luận; mức độ đạt mục tiêu (mới, Bảng 7.1); khung ứng dụng; kiến nghị; hướng tiếp theo; kế hoạch thực hiện (mới, Mục 7.5)","Chương 6"],
  ["Tài liệu tham khảo, Phụ lục","Một danh sách APA 7 xếp theo chữ cái, có DOI khi xác minh được; trang phụ lục đánh số A1, B1, C1","ba nhóm tài liệu cũ gộp lại"]],[2300,4500,2200]));
k.push(cap("Bảng A.0: Đối chiếu cấu trúc bản 3.1 và bản 3.2"));
k.push(Q("Năm mục tiêu ở Bảng 1.3 được đo thế nào, và mục tiêu nào không đạt?",
  "Mỗi mục tiêu có chỉ tiêu và tiêu chí cụ thể; Bảng 7.1 đối chiếu kết quả. MT1, MT2 và MT5 đạt. MT3 đạt ở phần chính sách giá (CBPO dương, khoảng tin cậy không chứa 0) nhưng giả thuyết H1 bị bác bỏ. MT4 tách đôi: giá bóng gắn vào giá chào không tạo giá trị, dùng làm quy tắc phân luồng thì vượt giả dược trong mô phỏng. Nếu bị hỏi tiêu chí có đặt trước không, trả lời trung thực: hai giả thuyết H1, H2 và khung diễn giải BT1 có từ các bản trước; các ngưỡng cụ thể như AUC từ 0,70 (theo Hosmer và cộng sự, 2013) hay tỷ lệ kẹp dưới 50% được nêu tường minh ở bản 3.2 để mục tiêu đo lường được."));
k.push(Q("Chương 3 khác gì phần bối cảnh ở Chương 1?",
  "Chương 1 nêu vấn đề ngắn gọn để đặt câu hỏi và mục tiêu. Chương 3 mô tả kỹ đối tượng (doanh nghiệp, quy trình bốn khâu, hệ thống dữ liệu hai cấp) và dùng số liệu để chứng minh từng biểu hiện, rồi nối mỗi vấn đề với hướng giải pháp và chương giải quyết (Bảng 3.4)."));

k.push(h2("A.1. Luận văn nói gì, bằng ngôn ngữ phổ thông"));
k.push(p([run("Chuyện của doanh nghiệp. ",{bold:true}),run(`Mỗi ngày làm việc, doanh nghiệp phải đưa ra khoảng ${f(S1.tan_suat.quyet_dinh_gia_moi_ngay_lam_viec,0)} quyết định giá. Trong ${S1.quy_mo.ky_quan_sat_ngay} ngày, ${pct(S1.sla.ty_le_vi_pham,1)} hồ sơ trả lời chậm hơn cam kết 7 ngày, và giá chào gần như luôn bằng giá vốn nhân một hệ số cố định – dù khách hàng có nhiều hay ít đối thủ để so sánh. Nói gọn: vừa chậm, vừa chào giá như nhau cho mọi tình huống.`)]));
k.push(p([run("Luận văn làm ba việc nối tiếp. ",{bold:true}),run("(1) Tìm xem hồ sơ chậm ở khâu nào và vì sao. (2) Tìm xem điều gì làm một dòng hàng thắng hay thua. (3) Dùng hai kết quả đó để chọn giá chào, và kiểm tra xem năng lực xử lý có nên ảnh hưởng tới giá hay không.")]));
k.push(p([run("Điều tìm được. ",{bold:true}),run(`Khâu định giá chậm nhất, khâu tiếp nhận khó đoán nhất; nhiều nhất là do hồ sơ phức tạp, cụ thể là số lần phải làm rõ bản vẽ. Giá so với mức khách kỳ vọng quan trọng nhất, nhưng chất lượng nhà cung cấp, hàng sẵn có và quan hệ khách hàng cũng rất quan trọng. Chọn giá theo xác suất thắng cho lợi nhuận kỳ vọng cao hơn khoảng ${f(cb.uplift_pct,0)}%. Còn “chi phí tắc nghẽn” thì không nên cộng vào giá – nó chỉ có ích khi dùng để quyết định hồ sơ nào được làm trước.`)]));
k.push(note("Doanh nghiệp nên làm gì ngày mai",[
  "Chạy thử nghiệm A/B ba nhánh (hiện trạng – giá theo xác suất thắng – tăng giá đồng loạt) trước khi áp dụng rộng.",
  "Đặt bộ lọc ưu tiên ở khâu tiếp nhận: hồ sơ giá trị cao còn kịp hạn được định giá trước.",
  "Chuẩn hóa yêu cầu kỹ thuật lúc nhận hồ sơ để giảm số lần làm rõ bản vẽ – cách duy nhất giảm khối lượng việc.",
  "Đo hai con số còn thiếu: chi phí thật của một lần trễ hạn, và khách hàng nhạy với thời gian phản hồi tới mức nào."]));

k.push(h2("A.2. Bản 3.1 đã sửa gì và vì sao"));
k.push(mkTable(["Mã","Vấn đề phát hiện khi rà soát","Đã sửa trong luận văn","Nói gì khi bị hỏi"],[
  ["A1","Ba trường CRM/Sourcing gần như suy ra từ dữ liệu sẵn có (N trùng tầng cạnh tranh; cận dự trữ ≈ 1,99 × giá vốn; U là công thức)","Lời cam đoan, §1.5 (giới hạn thứ tư), §4.1.2, §6.5.1 mô tả đúng cấu trúc; Nash C và H1-N thực đọc như kiểm tra nhất quán","Thừa nhận ngay, nói rõ kết luận chính (CBPO) không dựa trên ba trường này"],
  ["A2","Kết luận “chờ lâu → khó thắng” chỉ có ý nghĩa trên nhãn đã đối soát","Tóm tắt, Abstract, §7.1, Bảng 5.12 thêm “nhạy với cách chốt nhãn”","Đưa hồ sơ đối soát; nhắc mặt phẳng chuyển pha quét k từ 0"],
  ["A3",`r(Sales, Pricing) ≈ 0 từng bị diễn giải là “độc lập”`,`§4.2.7–4.2.8, Bảng 6.1, 6.2, §6.6, §7.1: phần chung tương quan ${f(sp.r_phan_du_bao,3)}, phần dư ${f(sp.r_phan_du,2)}`,"Hai lực ngược chiều triệt tiêu; Pricing bị nén khi khâu trước chậm"],
  ["A4","Khai báo dùng AI; trích dẫn công trình trước","Lời cam đoan có đoạn khai báo; §1.2.2 có chỗ đánh dấu vàng chờ điền trích dẫn","Trả lời trung thực, đúng như Lời cam đoan"],
  ["B1","Uplift không có khoảng tin cậy; tối ưu và đánh giá cùng mô hình",`§5.2.4–5.2.6: CBPO ${iv(K["uplift.CBPO"])}; so với kỳ vọng mô hình ${fp(P0["uplift_vs_model.CBPO"],2)}; giả dược ${iv(K.lam_minus_placebo_pp)} pp`,"Kể cả cận dưới (≈ +9%) vẫn dương; thổi phồng do tối ưu cùng mô hình chỉ ≈ 0,1 điểm"],
  ["B2","Lợi nhuận không nhân số lượng",`§5.2: giá tối ưu không đổi; có trọng số: ${fp(KQ.uplift_CBPO,2)} ${iv(KQ.CI95_CBPO)}`,"Chỉ tiêu chính vẫn theo dòng; A/B đo thêm lợi nhuận có nhân số lượng"],
  ["B3","Giá mục tiêu có biết lúc chào giá không?","§1.5 (giới hạn thứ năm), §6.5.1 nêu rõ giả định","Phải xác nhận với doanh nghiệp; nếu không có trước thì BT2–BT3 làm lại"],
  ["B4","π_SLA khác nhau giữa phân tích tĩnh (0,5) và mô phỏng (1,0)","§5.3 giải thích lý do, cả hai đều quét toàn dải","Kết luận không phụ thuộc mức chọn"],
  ["B5","Phân rã phương sai thực ra trên tổng bốn khâu, không trên TAT",`§4.2.3, §4.2.7, Hình 4.3 sửa câu chữ; Var tổng 4 khâu ${f(tv.var_tong4,2)} so với Var TAT ${f(tv.var_TAT,2)}`,"TAT còn gồm thời gian chuyển giao giữa các khâu"],
  ["B6","BT1 dễ bị coi là “không có ý nghĩa”","§4.2.6, §7.1: giá trị là chẩn đoán + đòn bẩy làm rõ bản vẽ","Không bán BT1 bằng độ chính xác; bán bằng đòn bẩy vận hành"],
  ["B7","Chữ “đăng ký trước” khi không có đăng ký công khai","Đổi thành “xác định trước khi xem kết quả”; giữ nguyên cho A/B tương lai","G2 được thêm sau chạy thử – đã khai báo"],
  ["B8","Số đóng góp không thống nhất","Năm đóng góp (§6.6) gói thành bốn công cụ (Tóm tắt, §7.2)","—"],
  ["B9","Tổng quan thiếu nghiên cứu gần đây","Thêm §2.2.1 với 9 tài liệu đã xác minh (2005–2022)","Nêu điểm luận văn kế thừa từ từng nhóm"],
  ["B10","So sánh “gấp 60 lần” khác thứ nguyên","Đã bỏ (§3.2.1)","—"],
  ["C1–C7","Hình thức","Danh sách hình/bảng có số trang; chương sang trang mới; tên bảng trên bảng; A.1; Phụ lục C mới; trục số dùng dấu phẩy","Mở file, chọn Update Field khi Word hỏi"],
],[700,2700,3000,2600]));
k.push(cap("Bảng A.1: Các thay đổi của bản 3.1"));

k.push(h2("A.3. Các con số mới cần thuộc"));
k.push(mkTable(["Nội dung","Giá trị","Ở đâu"],[
  ["CBPO, khoảng tin cậy 95% (bootstrap theo hồ sơ)",`${fp(P0["uplift.CBPO"],2)} ${iv(K["uplift.CBPO"])}`,"§5.2.4"],
  ["CBPO, thêm bất định hệ số BT2",iv(KC["uplift.CBPO"]),"§5.2.4"],
  ["CBPO so với kỳ vọng của chính mô hình",`${fp(P0["uplift_vs_model.CBPO"],2)} ${iv(K["uplift_vs_model.CBPO"])}`,"§5.2.4"],
  ["Thổi phồng do tối ưu và đánh giá cùng mô hình",`${fs_(CI.toi_uu_cung_mo_hinh.chenh_pp,2)} điểm`,"§5.2.4"],
  ["Nash C − CBPO",`${fs_(P0.NashC_minus_CBPO_pp,2)} pp ${iv(K.NashC_minus_CBPO_pp)}`,"§5.2.5"],
  ["λ(Q) − giả dược; λ(Q)·U − giả dược",`${fs_(P0.lam_minus_placebo_pp,2)} ${iv(K.lam_minus_placebo_pp)}; ${fs_(P0.lamU_minus_placeboU_pp,2)} ${iv(K.lamU_minus_placeboU_pp)}`,"§5.2.6"],
  ["CBPO có trọng số số lượng",`${fp(KQ.uplift_CBPO,2)} ${iv(KQ.CI95_CBPO)}`,"§5.2.4"],
  ["Sales–Pricing: biên / phần chung / phần dư",`${f(sp.r_bien,3)} / ${f(sp.r_phan_du_bao,3)} / ${f(sp.r_phan_du,3)} (n = ${n0(SD.n)})`,"§4.2.7"],
  ["Pricing – WBS, Pricing – SC (phần dư)",`${f(SD.cap["WBS-Pricing"].r_phan_du,2)}; ${f(SD.cap["SC-Pricing"].r_phan_du,2)}`,"§4.2.7"],
],[3600,3600,1800]));
k.push(cap("Bảng A.2: Số liệu bổ sung ở bản 3.1 (đọc từ ch4_bt3_ci.json và bt1_stage_decomp.json)"));
k.push(p(`Lưu ý: tương quan biên Sales–Pricing ở bảng trên (${f(sp.r_bien,3)}) tính trên ${n0(SD.n)} hồ sơ đủ dữ liệu cho phép tách; con số −0,037 trong luận văn tính trên toàn bộ 1.500 hồ sơ. Hai con số khác nhau nhỏ và cùng nghĩa.`));

k.push(h2("A.4. Việc anh phải tự làm trước khi nộp"));
k.push(warn("Không thể làm thay – cần anh hoặc doanh nghiệp xác nhận",[
  "Tên đề tài trên bìa (“Ứng dụng khai phá dữ liệu trong dự báo thời gian xử lý và tối ưu hóa giá báo thầu…”) khác tên trong Báo cáo giữa kỳ (“Tích hợp Khai phá Dữ liệu và Lý thuyết Đấu giá trong Tối ưu hóa Giá Báo thầu có Xét Ràng buộc Năng lực Xử lý…”). Tên trên bìa phải trùng tên trong quyết định giao đề tài – kiểm tra và thống nhất.",
  "Mục 1.2.2 (bản 3.1 là §1.3) nhắc tới công trình nghiên cứu trước của anh nhưng chưa trích dẫn: nếu công trình đã nộp hoặc công bố, thêm trích dẫn APA và đưa vào Tài liệu tham khảo; nếu chưa, giữ như hiện tại và nói rõ khi được hỏi.",
  "Xác nhận với doanh nghiệp nguồn gốc của số đối thủ (CRM) và cận dự trữ (Sourcing), và việc giá mục tiêu có sẵn lúc chào giá.",
  "Chuẩn bị hồ sơ đối soát trạng thái đơn hàng (ai đổi, khi nào, lý do).",
  "Đọc lại đoạn khai báo AI trong Lời cam đoan và chỉnh theo quy định của Trường.",
  "Đọc kỹ các phần viết mới của bản 3.2 (Mục 1.1, 1.2.1, 1.4, 1.6, 2.2.3, 2.3.2, 2.3.4, 3.1.1, 3.2.4, 4.4, 5.5, Bảng 7.1, Mục 7.5) và chỉnh văn phong theo ý anh.",
  "Mở file trong Word, chọn Yes khi được hỏi cập nhật trường (mục lục, danh sách hình/bảng), rồi xuất PDF.",
  "Đối chiếu mẫu trình bày của Phòng Đào tạo Sau đại học: lời cảm ơn, trang nhiệm vụ luận văn, lý lịch trích ngang, mã số ngành trên bìa, đánh số trang phần đầu."]));

k.push(h2("A.5. Câu hỏi mới phát sinh từ bản 3.1"));
k.push(Q("Tương quan Sales–Pricing gần bằng 0, vậy hai khâu độc lập phải không?",
  `Không. Tách mỗi khâu thành phần do năm biến lúc tiếp nhận giải thích và phần còn lại: phần được giải thích của hai khâu tương quan ${f(sp.r_phan_du_bao,3)} (cùng tăng theo độ phức tạp hồ sơ), còn phần còn lại tương quan ${f(sp.r_phan_du,2)}. Hai lực ngược chiều triệt tiêu nên tương quan biên gần 0. Diễn giải hợp lý: khi các khâu trước chậm, đội định giá làm nhanh hơn để giữ hạn. Cũng có thể một phần do bước tiêm nhiễu khi ẩn danh – luận văn không phân định được.`));
k.push(Q("Nếu không độc lập, sao vẫn mô hình hóa Pricing như một hàng đợi riêng?",
  "Vì Pricing là nút thắt về thời gian tuyệt đối và có hàng chờ riêng được đo (độ sâu hàng đợi tại thời điểm tiếp nhận). Đó mới là cơ sở; tương quan gần 0 không phải."));
k.push(Q("Uplift +13,91% có khoảng tin cậy không?",
  `Có: bootstrap theo hồ sơ cho ${iv(K["uplift.CBPO"])}%; thêm bất định của hệ số BT2 thì ${iv(KC["uplift.CBPO"])}%. So với kỳ vọng của chính mô hình tại giá lịch sử, uplift là ${fp(P0["uplift_vs_model.CBPO"],2)} – phần chênh chính là độ lạc quan +1,94% của mô hình.`));
k.push(Q("Tối ưu giá và chấm điểm bằng cùng một mô hình thì có thổi phồng không?",
  `Có rủi ro đó (“lời nguyền của bộ tối ưu”, Smith & Winkler, 2006). Luận văn kiểm tra bằng cách giữ nguyên giá đã tối ưu và đánh giá lại dưới 2.000 bộ hệ số rút ngẫu nhiên: uplift trung bình ${fp(CI.toi_uu_cung_mo_hinh.uplift_CBPO_trung_binh_khi_rut_beta,2)}, chỉ chênh ${fs_(CI.toi_uu_cung_mo_hinh.chenh_pp,2)} điểm. Mức thổi phồng nhỏ; kiểm chứng cuối cùng vẫn là A/B.`));
k.push(Q("Sao lợi nhuận không nhân số lượng đặt hàng?",
  `Giá tối ưu của từng dòng không phụ thuộc số lượng (hàm mục tiêu tách rời theo dòng), nên khuyến nghị giá không đổi. Khi cộng gộp có nhân số lượng, uplift điểm ${fp(KQ.uplift_CBPO,2)} nhưng khoảng tin cậy ${iv(KQ.CI95_CBPO)}% chứa 0, vì số lượng rất lệch (trung vị ${n0(KQ.q_median)}, phân vị 90 bằng ${n0(KQ.q_p90)}) và mô hình hiệu chuẩn kém hơn ở dòng số lượng lớn. Vì vậy luận văn giữ chỉ tiêu theo dòng và đề nghị A/B đo thêm lợi nhuận có nhân số lượng.`));
k.push(Q("Giá bóng trong giá thua giả dược có ý nghĩa thống kê không?",
  `Có: chênh lệch ${fs_(P0.lam_minus_placebo_pp,2)} điểm, khoảng tin cậy ${iv(K.lam_minus_placebo_pp)} nằm hoàn toàn dưới 0; không lần bootstrap nào cho chính sách động vượt giả dược.`));
k.push(Q("Ba trường CRM/Sourcing có phải dữ liệu thật không?",
  "Trả lời đúng theo những gì doanh nghiệp xác nhận. Về cấu trúc: số đối thủ trùng tầng cạnh tranh ở hai tầng dưới; cận dự trữ ≈ 1,99 lần giá vốn, gần như không đổi giữa nhóm vật liệu; chỉ số U là công thức. Vì vậy luận văn coi kết quả dựa trên chúng là kiểm tra nhất quán, và kết luận chính (CBPO, giả dược, phân luồng) không dựa vào chúng."));
k.push(Q("Giá mục tiêu của khách có biết trước khi chào giá không?",
  "Đây là giả định được nêu rõ ở §1.5: khách nêu trong RFQ hoặc Sales ghi nhận trước khi Pricing định giá. Nếu không đúng, biến giá chứa thông tin tương lai và BT2–BT3 phải làm lại – điều cần xác nhận với doanh nghiệp."));
k.push(Q("Hàng đợi Pricing sao lại làm các khâu trước chậm hơn?",
  "Hàng đợi được đo lúc tiếp nhận nên là chỉ báo tải chung của cả hệ thống, không phải tác động trực tiếp của hàng chờ Pricing lên Sales/WBS/SC (§4.2.6, Phụ lục A)."));
return k;
};
