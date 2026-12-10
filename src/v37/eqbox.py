# -*- coding: utf-8 -*-
"""Ban 3.7: chuyen 27 khung cong thuc (doan nen xanh nhat F2F6F9) sang phuong trinh Word (OMML).

Moi khung duoc viet lai thanh mot nhom doan co cung vien va nen (Word gop thanh mot khung):
  ('L', text)        dong nhan/van ban sat le trai; $...$ la cong thuc trong dong, \t canh cot cong thuc
  ('I', text)        nhu L nhung thut vao mot nac tab
  ('D', latex[, jc]) phuong trinh hien thi (display), mac dinh can giua; jc = left/right cho cong thuc hai dong
  ('G',)             khoang cach nhom (thay cho dong trong cu)
LaTeX duoc pandoc (texmath) chuyen sang OMML, sau do gop run, khoa dau phay thap phan va gan co chu 11.
Noi dung chu giu nguyen; chi doi cach trinh bay cong thuc.
"""
import copy, os, re, subprocess, tempfile, zipfile
from lxml import etree

W = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
M = 'http://schemas.openxmlformats.org/officeDocument/2006/math'


def q(t, ns=W):
    return '{%s}%s' % (ns, t)


def mq(t):
    return '{%s}%s' % (M, t)


SZ = '22'          # co chu trong khung (11 pt), nhu ban cu
MATH_FONT = 'Cambria Math'
TEXT_FONT = 'Times New Roman'

# ---------------------------------------------------------------------------
# Dac ta 27 khung. Khoa = chi so doan trong tep cua thay (advisor_v36.docx) + dau chuoi de doi chieu.
# ---------------------------------------------------------------------------
BOXES = [
    (560, 'Mô hình:', [
        ('L', r'Mô hình:	$y_i = \beta_0 + \sum_{k=1}^{K} \beta_k \cdot x_{ki} + \varepsilon_i, \quad i = 1, \dots, n$'),
        ('L', r'Dạng ma trận:	$y = X\beta + \varepsilon$'),
        ('L', r"Nghiệm OLS:	$\hat{\beta} = (X'X)^{-1} X'y$"),
        ('G',),
        ('L', r'Bốn giả định Gauss-Markov:'),
        ('I', r'(G1) Đặc tả đúng:	$E[\varepsilon \mid X] = 0$'),
        ('I', r'(G2) Phương sai không đổi:	$\operatorname{Var}(\varepsilon_i \mid X) = \sigma^2 \quad \forall i$'),
        ('I', r'(G3) Không tự tương quan:	$\operatorname{Cov}(\varepsilon_i, \varepsilon_j) = 0 \quad \forall i \neq j$'),
        ('I', r'(G4) Không đa cộng tuyến:	$\operatorname{rank}(X) = K + 1$'),
    ]),
    (564, 'Kiểm định Breusch-Pagan', [
        ('L', r'Kiểm định Breusch-Pagan (Breusch & Pagan, 1979):'),
        ('I', r'Hồi quy $e_i^2$ theo biến độc lập; thống kê $\mathrm{LM} = n \cdot R^2_{\mathrm{aux}} \sim \chi^2(K)$'),
        ('I', r'$H_0$: phương sai sai số không đổi'),
        ('G',),
        ('L', r'Kiểm định White (White, 1980):'),
        ('I', r'Hồi quy $e_i^2$ theo biến độc lập, bình phương và tích chéo'),
        ('I', r'Không đòi hỏi dạng cụ thể của phương sai thay đổi (heteroskedasticity)'),
        ('G',),
        ('L', r'Kiểm định Jarque-Bera (Jarque & Bera, 1980) - tính chuẩn của phần dư:'),
        ('D', r'\mathrm{JB} = \frac{n}{6} \cdot \left[ S^2 + \frac{(K-3)^2}{4} \right] \sim \chi^2(2)'),
        ('I', r'với $S$ là hệ số bất đối xứng, $K$ là hệ số nhọn'),
    ]),
    (580, 'HC3:', [
        ('L', r'HC3:'),
        ('D', r"\operatorname{Var}(\hat{\beta}) = (X'X)^{-1} \cdot \left[ \sum_i \frac{e_i^2}{(1 - h_{ii})^2} \cdot x_i x_i' \right] \cdot (X'X)^{-1}"),
        ('I', r"$h_{ii}$ = phần tử đường chéo của ma trận chiếu $H = X (X'X)^{-1} X'$"),
    ]),
    (584, 'Standardize', [
        ('L', r'Standardize (chuẩn hóa Z-score):'),
        ('D', r'z_k = \frac{x_k - \operatorname{mean}(x_k)}{\operatorname{sd}(x_k)} \quad \rightarrow \quad \text{trung bình 0, độ lệch chuẩn 1}'),
        ('I', r'Miền giá trị không bị chặn; giữ nguyên hình dạng phân phối'),
        ('G',),
        ('L', r'Normalize (co giãn Min-Max):'),
        ('D', r"x'_k = \frac{x_k - \min(x_k)}{\max(x_k) - \min(x_k)} \quad \rightarrow \quad \text{miền } [0, 1]"),
        ('I', r'Bị chi phối mạnh bởi giá trị ngoại lai ở hai đầu'),
    ]),
    (588, 'Chỉ số tuyến tính:', [
        ('L', r'Chỉ số tuyến tính:	$\eta_i = \beta_0 + \sum_{k=1}^{K} \beta_k \cdot x_{ki}$'),
        ('L', r'Hàm liên kết logit:	$\ln\left[ \frac{p_i}{1 - p_i} \right] = \eta_i$'),
        ('L', r'Xác suất:	$p_i = P(Y_i = 1 \mid x_i) = \frac{1}{1 + \exp(-\eta_i)}$'),
        ('G',),
        ('L', r'Ước lượng hợp lý cực đại:'),
        ('D', r'\ell(\beta) = \sum_i \left[ y_i \cdot \ln(p_i) + (1 - y_i) \cdot \ln(1 - p_i) \right]'),
        ('D', r'\hat{\beta} = \underset{\beta}{\operatorname{arg\,max}}\, \ell(\beta) \quad \text{(giải bằng Newton-Raphson hoặc IRLS)}'),
        ('G',),
        ('L', r'Diễn giải hệ số - tỷ số chênh:'),
        ('D', r'\mathrm{OR}_k = \exp(\beta_k)'),
    ]),
    (593, 'R² hiệu chỉnh:', [
        ('L', r'R² hiệu chỉnh:	$R^2_{\mathrm{adj}} = 1 - \frac{(1 - R^2)(n - 1)}{n - K - 1}$'),
        ('L', r'AIC (Akaike, 1974):	$\mathrm{AIC} = n \cdot \ln(\mathrm{SSE}/n) + 2(K + 1)$'),
        ('L', r'BIC (Schwarz, 1978):	$\mathrm{BIC} = n \cdot \ln(\mathrm{SSE}/n) + (K + 1) \cdot \ln(n)$'),
        ('L', r'VIF (đa cộng tuyến):	$\mathrm{VIF}_k = \frac{1}{1 - R^2_k}$'),
        ('G',),
        ('L', r'Với hồi quy logistic - các pseudo R²:'),
        ('I', r'McFadden (1974):	$R^2_{\mathrm{McF}} = 1 - \frac{\ell(\hat{\beta})}{\ell(\hat{\beta}_0)}$'),
        ('I', r'McFadden h.chỉnh:	$R^2_{\mathrm{adj}} = 1 - \frac{\ell(\hat{\beta}) - K}{\ell(\hat{\beta}_0)}$'),
        ('I', r'Cox-Snell:	$R^2_{\mathrm{CS}} = 1 - \exp\left[ \frac{2(\ell_0 - \ell)}{n} \right]$'),
        ('I', r'Nagelkerke (1991):	$R^2_{N} = \frac{R^2_{\mathrm{CS}}}{1 - \exp(2 \ell_0 / n)}$'),
        ('I', r'Brier (1950):	$\mathrm{BS} = \frac{1}{n} \sum_i (p_i - y_i)^2$'),
    ]),
    (612, 'VarΣsTs', [
        ('D', r'\operatorname{Var}\left( \sum_s T_s \right) = \sum_s \operatorname{Var}(T_s) + 2 \cdot \sum_{s<t} \operatorname{Cov}(T_s, T_t)'),
    ]),
    (616, 'p*=argmax', [
        ('D', r'p^{*} = \underset{p}{\operatorname{arg\,max}}\, (p - c) \cdot P(\mathrm{Win} \mid p, x)'),
        ('G',),
        ('L', r'$c$ = chi phí biên đầy đủ ;  $p$ = giá chào'),
        ('L', r'$P(\mathrm{Win} \mid p, x)$ = xác suất thắng ước lượng từ dữ liệu lịch sử'),
    ]),
    (620, 'Cân bằng Bayesian Nash', [
        ('L', r'Cân bằng Bayesian Nash - điều kiện định nghĩa:'),
        ('D', r'\beta_i^{*} \in \underset{\beta_i}{\operatorname{arg\,max}}\, E\left[ u_i(\beta_i, \beta_{-i}^{*}) \mid c_i \right] \quad \forall i'),
        ('G',),
        ('L', r'Mỗi bên tối ưu đồng thời trước chiến lược cân bằng của bên còn lại, thay vì trước hành vi lịch sử của họ.'),
    ]),
    (624, 'β*(c) = c + ∫', [
        ('D', r'\beta^{*}(c) = c + \int_{c}^{c_{\max}} \left[ \frac{1 - F(x)}{1 - F(c)} \right]^{N-1} dx'),
        ('G',),
        ('L', r'Trường hợp chi phí phân phối đều trên $[c_{\min}, c_{\max}]$:'),
        ('D', r'\beta^{*}(c) = c + \frac{c_{\max} - c}{N}'),
        ('G',),
        ('L', r'Diễn giải xác suất: biên giá = kỳ vọng chi phí thấp nhất trong $N - 1$ đối thủ, với điều kiện tất cả đều cao hơn $c$.'),
    ]),
    (626, 'Vận hành hóa ở cấp dòng hàng', [
        ('L', r'Vận hành hóa ở cấp dòng hàng (chi phí đều trên $[c_{\min,i}, \bar{c}_i]$):'),
        ('D', r'p_i^{*} = c_i + \frac{\bar{c}_i - c_i}{N_i}'),
        ('G',),
        ('L', r'Biên giá tương đối:	$\frac{p_i^{*}}{c_i} - 1 = \frac{\delta_i}{N_i}$, với $\delta_i = \frac{\bar{c}_i}{c_i} - 1$'),
        ('L', r'Logarit hóa:	$\ln\left( \frac{p_i^{*}}{c_i} - 1 \right) = \ln \delta_i - \ln N_i$'),
        ('G',),
        ('L', r'→ Độ co giãn theo $N$ bằng $-1$ khi $\delta_i$ không tương quan với $N_i$.'),
    ]),
    (630, 'Gallego và van Ryzin (1994):', [
        ('L', r'Gallego và van Ryzin (1994):'),
        ('D', r'p^{*}(t, C) = c + \frac{\partial V(t, C)}{\partial C}'),
        ('I', r'$V(t, C)$ = hàm giá trị khi còn thời gian $t$ và năng lực $C$'),
        ('G',),
        ('L', r'Talluri và van Ryzin (2004) - bid-price control, dạng vận hành:'),
        ('I', r'Chấp nhận yêu cầu khi và chỉ khi $r \ge \sum_j a_j \cdot \lambda_j$'),
        ('G',),
        ('I', r'$r$ = giá trị yêu cầu ; $a_j$ = lượng tài nguyên $j$ mà nó tiêu thụ'),
        ('I', r'$\lambda_j$ = giá bóng của tài nguyên $j$'),
    ]),
    (632, 'Quy tắc cμ', [
        ('L', r'Quy tắc cμ (Cox & Smith, 1961):	ưu tiên $\max_j \, c_j \cdot \mu_j = \frac{c_j}{w_j}$'),
        ('G',),
        ('L', r'Quy tắc ATC (Vepsalainen & Morton, 1987):'),
        ('D', r'I_j(t) = \frac{\omega_j}{w_j} \cdot \exp\left( -\frac{\max(d_j - w_j - t, 0)}{K \cdot \bar{w}} \right)'),
        ('G',),
        ('I', r'$\omega_j$ = trọng số chi phí trễ ;  $w_j$ = thời gian xử lý ;  $d_j$ = hạn chót'),
        ('I', r'$\bar{w}$ = thời gian xử lý trung bình ;  $K$ = tham số chiết khấu'),
    ]),
    (937, 'Urgency_SLA_Sensitivity =', [
        ('D', r'\mathrm{Urgency\_SLA\_Sensitivity} = (1 + 0{,}5 \cdot \mathrm{Is\_Strategic})', 'left'),
        ('D', r'\times (1 + 0{,}25 \cdot \mathbb{1}[\mathrm{Required\_Approval\_Levels} \ge 3])', 'right'),
        ('G',),
        ('L', r'Giá trị: { 1,00 ; 1,25 ; 1,50 ; 1,88 } với số hồ sơ tương ứng { 859 ; 261 ; 284 ; 96 } ;  trung bình 1,194'),
    ]),
    (947, 'Chuẩn hóa biến độc lập (Z-score):', [
        ('L', r'Chuẩn hóa biến độc lập (Z-score):'),
        ('D', r'z_{kj} = \frac{x_{kj} - \operatorname{mean}(x_k)}{\operatorname{sd}(x_k)}'),
        ('G',),
        ('L', r'Mô hình cho từng khâu - bốn mô hình độc lập:'),
        ('D', r'T_{sj} = \beta_{0s} + \sum_{k=1}^{K} \beta_{ks} \cdot z_{kj} + \varepsilon_{sj}'),
        ('D', r'\quad s \in \{ \text{Sales}, \text{WBS}, \text{SC}, \text{Pricing} \}, \quad j = 1, \dots, 1500'),
        ('G',),
        ('L', r'Thời gian tổng - hai đường tính đối chiếu chéo:'),
        ('I', r'(a) cộng dồn:	$\mathrm{TAT}_j = \sum_s \hat{T}_{sj}$'),
        ('I', r'(b) trực tiếp:	$\mathrm{TAT}_j = \beta_0 + \sum_k \beta_k \cdot z_{kj} + \varepsilon_j$'),
    ]),
    (1200, 'Hàm thắng/thua:', [
        ('L', r'Hàm thắng/thua:'),
        ('D', r'Y_i = \begin{cases} 1 & \text{nếu dòng hàng } i \text{ thắng thầu} \\ 0 & \text{nếu thua} \end{cases}'),
        ('G',),
        ('L', r'Chỉ số tuyến tính và hàm liên kết logit:'),
        ('D', r'\eta_i = \beta_0 + \sum_{k=1}^{K} \beta_k \cdot x_{ki}'),
        ('D', r'\ln\left[ \frac{p_i}{1 - p_i} \right] = \eta_i'),
        ('D', r'p_i = P(Y_i = 1 \mid x_i) = \frac{1}{1 + \exp(-\eta_i)}'),
        ('G',),
        ('L', r'Ước lượng hợp lý cực đại:'),
        ('D', r'\ell(\beta) = \sum_i \left[ y_i \cdot \ln(p_i) + (1 - y_i) \cdot \ln(1 - p_i) \right]'),
        ('D', r'\hat{\beta} = \underset{\beta}{\operatorname{arg\,max}}\, \ell(\beta)'),
        ('G',),
        ('L', r'Diễn giải hệ số:	$\mathrm{OR}_k = \exp(\beta_k)$'),
    ]),
    (1425, 'Xác suất thắng theo giá', [
        ('L', r'Xác suất thắng theo giá - thừa hưởng từ BT2:'),
        ('D', r"\eta(p) = \alpha + \gamma \cdot \frac{T}{p} + x'\delta"),
        ('D', r'P(\mathrm{Win} \mid p, x) = \frac{1}{1 + \exp(-\eta(p))}'),
        ('G',),
        ('L', r'Đạo hàm của xác suất theo giá:'),
        ('D', r'\frac{\partial P}{\partial p} = P \cdot (1 - P) \cdot \left( -\frac{\gamma \cdot T}{p^2} \right)'),
        ('I', r'Với $\gamma > 0$ thì $\partial P / \partial p < 0$ - đúng chiều kinh tế'),
        ('G',),
        ('L', r'Hàm mục tiêu - lợi nhuận kỳ vọng:'),
        ('D', r'E[\pi(p)] = (p - c) \cdot P(\mathrm{Win} \mid p, x)'),
        ('D', r'p^{*} = \underset{p}{\operatorname{arg\,max}}\, (p - c) \cdot P(\mathrm{Win} \mid p, x)'),
    ]),
    (1428, '∂E[π]/∂p', [
        ('D', r'\frac{\partial E[\pi]}{\partial p} = P + (p - c) \cdot P \cdot (1 - P) \cdot \left( -\frac{\gamma \cdot T}{p^2} \right) = 0'),
        ('G',),
        ('L', r'Chia hai vế cho $P$ và sắp xếp lại:'),
        ('D', r'\gamma \cdot T \cdot (p - c) \cdot (1 - P(p)) = p^2'),
        ('G',),
        ('L', r'Nghiệm $p^{*}$ nằm ẩn trong phương trình → giải bằng phương pháp số.'),
    ]),
    (1434, 'Đặc tả A - cận tuyệt đối', [
        ('L', r'Đặc tả A - cận tuyệt đối theo nhóm vật liệu, $N$ hiệu chỉnh lai:'),
        ('D', r'p_{A,i}^{*} = c_i + \frac{\mathrm{P99}_{\mathrm{cat}}(c) - c_i}{N_{\mathrm{hyb}}(\text{tầng})}'),
        ('L', r'Đặc tả B - cận tỷ lệ cố định, $\delta$ từ độ phân tán $T/c$:'),
        ('D', r'p_{B,i}^{*} = c_i + \frac{\delta \cdot c_i}{N_{\mathrm{hyb}}(\text{tầng})}, \qquad \delta = \mathrm{CV}(T/c) \cdot \sqrt{3}'),
        ('L', r'Đặc tả C - cận dự trữ cấp dòng hàng, số đối thủ thực tế:'),
        ('D', r'p_{C,i}^{*} = c_i + \frac{\mathrm{Market\_Reserve\_Bound}_i - c_i}{\mathrm{Effective\_Competitors\_N}_i}'),
        ('G',),
        ('L', r'Mọi đặc tả được đánh giá ở hai dạng: kẹp trong [P5 ; P95] markup lịch sử, và dạng đóng thuần (không kẹp); báo cáo tỷ lệ khuyến nghị nằm ngoài dải.'),
    ]),
    (1439, 'Mặt (1) - hành vi lịch sử:', [
        ('L', r'Mặt (1) - hành vi lịch sử:'),
        ('D', r'\ln(\mathrm{Markup}_i) = a + b \cdot \ln(N_i) + u_i \qquad (\text{và } \ln(\mathrm{Markup}_i - 1))'),
        ('D', r'H_0(\text{cost-plus})\colon\; b = 0 \qquad H_0(\text{BNE})\colon\; b = -1'),
        ('G',),
        ('L', r'Mặt (2) - giá do mô hình sinh ra:'),
        ('I', r'(2a) Tối ưu FOC:	$\ln\left( \frac{p_{\mathrm{FOC},i}^{*}}{c_i} - 1 \right) = a + b \cdot \ln(N_i) + u_i$'),
        ('I', r'(2b) Đặc tả C:	$\ln\left( \frac{p_{C,i}^{*}}{c_i} - 1 \right) = a + b \cdot \ln(N_i) + u_i$'),
        ('G',),
        ('L', r'$N_i$ = Effective_Competitors_N ;  $n$ = 7.519 dòng hàng ;  SE cụm theo hồ sơ'),
    ]),
    (1443, 'Bước 1 - ước lượng xác suất vi phạm', [
        ('L', r'Bước 1 - ước lượng xác suất vi phạm theo độ sâu hàng đợi:'),
        ('D', r'P_{\mathrm{breach}}(Q) = \frac{1}{1 + \exp\left( -(\alpha_0 + \alpha_1 \cdot Q) \right)}'),
        ('G',),
        ('L', r'Bước 2 - ngoại tác tắc nghẽn, sai phân bậc nhất:'),
        ('D', r'\Delta(Q) = (Q + 1) \cdot P_{\mathrm{breach}}(Q + 1) - Q \cdot P_{\mathrm{breach}}(Q)'),
        ('G',),
        ('L', r'Bước 3 - quy ra tiền:'),
        ('D', r'\lambda(Q) = \pi_{\mathrm{SLA}} \cdot \Delta(Q)'),
        ('I', r'với $\pi_{\mathrm{SLA}}$ là chi phí một lần vi phạm cam kết thời gian'),
    ]),
    (1445, 'λ_U,j(Q)', [
        ('D', r'\lambda_{U,j}(Q) = U_j \cdot \pi_{\mathrm{SLA}} \cdot \Delta(Q),'),
        ('D', r'U_j = \mathrm{Urgency\_SLA\_Sensitivity}_j \in \{ 1{,}00;\ 1{,}25;\ 1{,}50;\ 1{,}88 \}'),
        ('L', r'Giả dược tương ứng:	$\bar{\lambda}_U$ = trung bình của $\lambda_{U,j}(Q)$ trên tập kiểm tra, cộng như một hằng số'),
    ]),
    (1546, 'Đặc tả A:', [
        ('L', r'Đặc tả A:	$\bar{c}_i$ = P99 giá vốn trong nhóm vật liệu (tập huấn luyện);  $N$ = $N$ lai'),
        ('L', r'Đặc tả B:	$\bar{c}_i = c_i \cdot (1 + \delta)$,  $\delta = 0{,}1812$;  $N$ = $N$ lai'),
        ('L', r'Đặc tả C:	$\bar{c}_i = \mathrm{Market\_Reserve\_Bound}_i$,  $\delta_{C,i} = \bar{c}_i / c_i - 1$ (trung vị 0,991);  $N$ = $N$ thực tế'),
        ('G',),
        ('L', r'Markup dạng đóng trung vị của đặc tả C theo $N$:  $N = 2$: 1,526   $N = 3$: 1,326   $N = 4$: 1,238   $N = 5$: 1,188'),
    ]),
    (1549, 'P_breach(Q) = 1 /', [
        ('D', r'P_{\mathrm{breach}}(Q) = \frac{1}{1 + \exp\left( -(-1{,}3870 + 0{,}0863 \cdot Q) \right)}'),
        ('L', r'Hệ số của $Q$ có $p$ = 6,6e-22 ;  tỷ lệ vi phạm mẫu 37,67%'),
        ('L', r'$\pi_{\mathrm{SLA}} = 0{,}50 \times$ biên lợi nhuận trung bình 35.01 USD = 17.51 USD / lần vi phạm'),
        ('L', r'Quy về cấp dòng hàng: chia cho 5,10 dòng hàng mỗi hồ sơ'),
        ('L', r'(35.01 USD và 5,10 dòng/hồ sơ tính trên 7.519 dòng hàng của 1.475 hồ sơ sau khi loại giá trị thiếu, khác với 34.92 USD và 5,50 dòng/hồ sơ trên toàn mẫu 8.249 dòng hàng ở Bảng 3.2)'),
        ('L', r'Bản trọng số SLA: $\lambda_U = U \cdot \lambda(Q)$;  $U$ trung bình trên tập kiểm tra = 1,184'),
    ]),
    (1758, 'P1  Hiện trạng', [
        ('L', r'P1	Hiện trạng: giá lịch sử (thực chất cost-plus) + FIFO'),
        ('L', r'P2	CBPO Realistic + FIFO'),
        ('L', r'P3	Giả dược: CBPO trên $c + \bar{\lambda}$ (hằng số) + FIFO'),
        ('L', r'P4	Đồng bộ: phân luồng G2 tại pha Sales-WBS + CBPO trên $c + \lambda_U(Q)$ động'),
        ('L', r'P5	Phân rã: chỉ phân luồng G2 + CBPO (không cộng $\lambda$ vào giá)'),
        ('L', r'P6	Phân rã: CBPO + $\lambda_U(Q)$ động + FIFO (chỉ tín hiệu giá)'),
        ('L', r'P7	Biến thể: phân luồng G1 (ngưỡng giá bóng thuần) + CBPO + $\lambda_U(Q)$'),
    ]),
    (1760, 'Hồ sơ còn kịp cam kết', [
        ('L', r'Hồ sơ còn kịp cam kết ($d_j - \hat{w}_j - t \ge 0$):'),
        ('D', r'I_j(t) = \frac{\lambda_{U,j}(Q_t) \cdot \exp\left( -\frac{d_j - \hat{w}_j - t}{\bar{w}} \right) + r_j \cdot \bar{w}}{\hat{w}_j}'),
        ('L', r'Hồ sơ không còn kịp:	$I_j(t) = \frac{r_j \cdot \bar{w}}{\hat{w}_j}$ (luôn xếp sau làn nhanh)'),
        ('G',),
        ('D', r'r_j = -\sum_{i \in j} (p_i - c_i) \cdot P_i (1 - P_i) \cdot \left( \frac{\beta_{\mathrm{TAT}}}{\mathrm{sd}_{\mathrm{TAT}}} + \frac{\beta_Q \cdot \mu}{\mathrm{sd}_Q} \right)'),
        ('L', r'$\hat{w}_j, d_j$: thời gian Pricing và hạn chót DỰ BÁO tại thời điểm tiếp nhận (không dùng thông tin tương lai)'),
    ]),
    (2000, 'Hiệu ứng thiết kế:', [
        ('L', r'Hiệu ứng thiết kế:'),
        ('D', r'\mathrm{DEFF} = 1 + (\bar{m} - 1) \cdot \mathrm{ICC}'),
        ('I', r'$\bar{m}$ = số dòng hàng trung bình mỗi hồ sơ ;  ICC = tương quan nội cụm'),
        ('G',),
        ('L', r'Hiệu ứng tối thiểu phát hiện được:'),
        ('D', r'\mathrm{MDE} = (z_{1-\alpha/2} + z_{1-\beta}) \cdot \sigma \cdot \sqrt{\frac{2 \cdot \mathrm{DEFF}}{n}}'),
    ]),
]

# ---------------------------------------------------------------------------
# LaTeX -> OMML qua pandoc
# ---------------------------------------------------------------------------
INLINE = re.compile(r'\$([^$]+)\$')


def all_latex():
    out = []
    for _, _, lines in BOXES:
        for ln in lines:
            if ln[0] == 'D':
                out.append(ln[1])
            elif ln[0] in ('L', 'I'):
                out.extend(INLINE.findall(ln[1]))
    return out


def pandoc_omml(snippets):
    """Tra ve dict latex -> phan tu m:oMath (da xu ly)."""
    uniq = list(dict.fromkeys(snippets))
    with tempfile.TemporaryDirectory() as td:
        md = os.path.join(td, 'm.md')
        with open(md, 'w', encoding='utf-8') as fh:
            for s in uniq:
                # dau phay thap phan viet {,} trong LaTeX -> ky tu tam U+201A de phan biet voi dau phay liet ke
                fh.write('$' + s.replace('{,}', DEC) + '$\n\n')
        out = os.path.join(td, 'm.docx')
        subprocess.run(['pandoc', md, '-f', 'markdown', '-o', out], check=True)
        root = etree.fromstring(zipfile.ZipFile(out).read('word/document.xml'))
    paras = [p for p in root.iter(q('p'))]
    assert len(paras) == len(uniq), (len(paras), len(uniq))
    res = {}
    for s, p in zip(uniq, paras):
        oms = p.findall(mq('oMath'))
        assert len(oms) == 1 and len(p) == len(oms) + (1 if p.find(q('pPr')) is not None else 0), ('pandoc', s)
        om = oms[0]
        polish(om)
        assert not any(DEC in (t.text or '') for t in om.iter(mq('t'))), ('con dau tam', s)
        res[s] = om
    return res


DIGITS = re.compile(r'^\d+$')
DEC = '\u201a'   # dau phay thap phan tam thoi (chi sinh tu {,} trong nguon LaTeX)
WORD = re.compile('^[A-Za-z0-9_\u2006]+$')
IDENT = re.compile('^[A-Za-z][A-Za-z0-9_\u2006]*[A-Za-z0-9]$')
PR_OF = {n: n + 'Pr' for n in ('acc', 'bar', 'box', 'borderBox', 'd', 'eqArr', 'f', 'func', 'groupChr', 'limLow',
                                 'limUpp', 'm', 'nary', 'phant', 'rad', 'sPre', 'sSub', 'sSubSup', 'sSup')}


def rtext(r):
    t = r.find(mq('t'))
    return (t.text or '') if t is not None else None


def rkey(r):
    rp = r.find(mq('rPr'))
    return etree.tostring(rp) if rp is not None else b''


def mk_wrpr(font, italic=False):
    rp = etree.Element(q('rPr'))
    f = etree.SubElement(rp, q('rFonts'))
    f.set(q('ascii'), font); f.set(q('hAnsi'), font)
    if italic:
        etree.SubElement(rp, q('i'))
    etree.SubElement(rp, q('sz')).set(q('val'), SZ)
    etree.SubElement(rp, q('szCs')).set(q('val'), SZ)
    return rp


def polish(om):
    # 1) so thap phan kieu Viet: "0" "," "5" -> mot run van ban thuong (khong chen khoang sau dau phay)
    for parent in list(om.iter()):
        kids = list(parent)
        i = 0
        while i + 2 < len(kids):
            a, b, c = kids[i:i + 3]
            if all(k.tag == mq('r') for k in (a, b, c)) and DIGITS.match(rtext(a) or '') and rtext(b) == DEC \
                    and DIGITS.match(rtext(c) or ''):
                nr = etree.Element(mq('r'))
                rp = etree.SubElement(nr, mq('rPr'))
                etree.SubElement(rp, mq('nor'))   # schema: m:nor va m:sty loai tru nhau
                etree.SubElement(nr, mq('t')).text = rtext(a) + ',' + rtext(c)
                a.addprevious(nr)
                for k in (a, b, c):
                    parent.remove(k)
                kids = list(parent)
            i += 1
    # 2) gop cac run lien ke cung thuoc tinh (pandoc tach tung ky tu cua \mathrm{...})
    for parent in list(om.iter()):
        kids = list(parent)
        i = 0
        while i + 1 < len(kids):
            a, b = kids[i], kids[i + 1]
            if a.tag == mq('r') and b.tag == mq('r') and rtext(a) is not None and rtext(b) is not None \
                    and rkey(a) == rkey(b) and WORD.match(rtext(a)) and WORD.match(rtext(b)):
                a.find(mq('t')).text = rtext(a) + rtext(b)
                parent.remove(b)
                kids = list(parent)
            else:
                i += 1
    # 3) giu khoang trang trong m:t
    for t in om.iter(mq('t')):
        if t.text and (t.text != t.text.strip() or '  ' in t.text):
            t.set('{http://www.w3.org/XML/1998/namespace}space', 'preserve')
    # 4) phong chu va co chu cho moi run; chu thuong (\text) dung Times New Roman
    for r in om.iter(mq('r')):
        rp = r.find(mq('rPr'))
        is_text = rp is not None and rp.find(mq('nor')) is not None and re.search(r'[^\d,.\s]', rtext(r) or '')
        wr = mk_wrpr(TEXT_FONT if is_text else MATH_FONT)
        if rp is not None:
            rp.addnext(wr)
        else:
            r.insert(0, wr)
    # 4b) ten ham/ten bien nhieu chu (Var, mean, OR, TAT, Urgency_SLA_Sensitivity...): chu thuong dung,
    #     danh dau m:nor de Word va LibreOffice deu in dung (LibreOffice hieu nham OR, mean... neu de m:sty)
    for r in om.iter(mq('r')):
        rp = r.find(mq('rPr'))
        tx = rtext(r) or ''
        if rp is None or rp.find(mq('nor')) is not None or rp.find(mq('sty')) is None:
            continue
        if rp.find(mq('sty')).get(mq('val')) == 'p' and IDENT.match(tx):
            rp.remove(rp.find(mq('sty')))
            rp.insert(0, etree.Element(mq('nor')))
    # 5) ctrlPr cho moi cau truc (co dau ngoac, gach phan so, dau tong theo co 11)
    for el in list(om.iter()):
        if not isinstance(el.tag, str) or not el.tag.startswith('{%s}' % M):
            continue
        name = etree.QName(el).localname
        if name not in PR_OF:
            continue
        pr = el.find(mq(PR_OF[name]))
        if pr is None:
            pr = etree.Element(mq(PR_OF[name]))
            el.insert(0, pr)
        cp = pr.find(mq('ctrlPr'))
        if cp is None:
            cp = etree.SubElement(pr, mq('ctrlPr'))
        if cp.find(q('rPr')) is None:
            cp.append(mk_wrpr(MATH_FONT, italic=True))
    # 5b) \text{...} cua pandoc ghi ca m:nor lan m:sty; schema chi cho mot trong hai -> giu m:nor
    for rp in om.iter(mq('rPr')):
        if rp.find(mq('nor')) is not None:
            for k in rp.findall(mq('sty')) + rp.findall(mq('scr')):
                rp.remove(k)
    # 6) dau sao mu (^*): dung U+2217 nhu Word tu doi khi go '*' trong equation
    for t in om.iter(mq('t')):
        if t.text == '*':
            t.text = '\u2217'
    # 6b) dau gach tren \bar: pandoc ghi U+203E; Word dung U+0305 cho dau "Bar" cua chinh no
    for acc in om.iter(mq('accPr')):
        ch = acc.find(mq('chr'))
        if ch is not None and ch.get(mq('val')) == '\u203e':
            ch.set(mq('val'), '\u0305')
    # 7) sap thu tu phan tu con dung schema OMML (pandoc ghi endChr truoc sepChr, mcJc truoc count,
    #    sty truoc scr; Word/LibreOffice doc theo thu tu schema nen co the bo qua dau ngoac dong)
    for el in list(om.iter()):
        if not isinstance(el.tag, str) or not el.tag.startswith('{%s}' % M):
            continue
        order = SCHEMA_ORDER.get(etree.QName(el).localname)
        if not order:
            continue
        kids = list(el)
        if not all(isinstance(k.tag, str) and k.tag.startswith('{%s}' % M) for k in kids):
            continue
        key = {n: i for i, n in enumerate(order)}
        names = [etree.QName(k).localname for k in kids]
        assert all(n in key for n in names), (etree.QName(el).localname, names)
        srt = sorted(kids, key=lambda k: key[etree.QName(k).localname])
        if srt != kids:
            for k in kids:
                el.remove(k)
            for k in srt:
                el.append(k)
    return om


# thu tu phan tu con theo shared-math.xsd (ISO/IEC 29500-1)
SCHEMA_ORDER = {
    'dPr': ['begChr', 'sepChr', 'endChr', 'grow', 'shp', 'ctrlPr'],
    'mcPr': ['count', 'mcJc'],
    'mPr': ['baseJc', 'plcHide', 'rSpRule', 'cGpRule', 'rSp', 'cSp', 'cGp', 'mcs', 'ctrlPr'],
    'naryPr': ['chr', 'limLoc', 'grow', 'subHide', 'supHide', 'ctrlPr'],
    'accPr': ['chr', 'ctrlPr'],
    'fPr': ['type', 'ctrlPr'],
    'radPr': ['degHide', 'ctrlPr'],
    'sSubSupPr': ['alnScr', 'ctrlPr'],
    'groupChrPr': ['chr', 'pos', 'vertJc', 'ctrlPr'],
    'barPr': ['pos', 'ctrlPr'],
    'eqArrPr': ['baseJc', 'maxDist', 'objDist', 'rSpRule', 'rSp', 'ctrlPr'],
}
# m:rPr: lit, (nor | scr, sty), brk, aln  -> xu ly rieng vi cung ten w:rPr
SCHEMA_ORDER_MRPR = ['lit', 'nor', 'scr', 'sty', 'brk', 'aln']
SCHEMA_ORDER['rPr'] = SCHEMA_ORDER_MRPR   # chi ap cho m:rPr (vong lap chi xet namespace M)


# ---------------------------------------------------------------------------
# Dung doan
# ---------------------------------------------------------------------------
def measure_twips(text):
    """Do rong chu Times New Roman 11 pt (dung Liberation Serif, cung so do)."""
    from PIL import ImageFont
    f = ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf', 220)
    w = f.getlength(text)  # pixel o co 220 px ~ 11 pt * 20
    return int(w * 11 * 20 / 220 + 0.5)


IND1 = 284   # tab thut dong cap 1 (0,5 cm)


def box_tabs(lines):
    ends = []
    has_i = any(ln[0] == 'I' for ln in lines)
    for ln in lines:
        if ln[0] in ('L', 'I') and '\t' in ln[1]:
            lab = ln[1].split('\t')[0]
            lab_txt = INLINE.sub(lambda m: m.group(1), lab)
            ends.append(measure_twips(lab_txt) + (IND1 if ln[0] == 'I' else 0))
    stops = [IND1] if has_i else []
    if ends:
        col = max(ends) + 200
        col = ((col + 56) // 57) * 57
        stops.append(col)
        if has_i:
            for ln in lines:
                if ln[0] == 'L' and '\t' in ln[1]:
                    assert measure_twips(ln[1].split('\t')[0]) > IND1 + 60, ('nhan qua ngan', ln[1][:30])
    return stops


def make_ppr(tpl_ppr, tabs, before, after, keep_next):
    ppr = etree.Element(q('pPr'))
    if keep_next:
        etree.SubElement(ppr, q('keepNext'))
    etree.SubElement(ppr, q('keepLines'))
    ppr.append(copy.deepcopy(tpl_ppr.find(q('pBdr'))))
    ppr.append(copy.deepcopy(tpl_ppr.find(q('shd'))))
    if tabs:
        tb = etree.SubElement(ppr, q('tabs'))
        for pos in tabs:
            t = etree.SubElement(tb, q('tab'))
            t.set(q('val'), 'left'); t.set(q('pos'), str(pos))
    sp = etree.SubElement(ppr, q('spacing'))
    sp.set(q('before'), str(before)); sp.set(q('after'), str(after))
    sp.set(q('line'), '280'); sp.set(q('lineRule'), 'auto')
    ind = copy.deepcopy(tpl_ppr.find(q('ind')))
    ppr.append(ind)
    rpr = etree.SubElement(ppr, q('rPr'))
    etree.SubElement(rpr, q('sz')).set(q('val'), SZ)
    etree.SubElement(rpr, q('szCs')).set(q('val'), SZ)
    return ppr


def text_run(s):
    r = etree.Element(q('r'))
    rp = etree.SubElement(r, q('rPr'))
    etree.SubElement(rp, q('sz')).set(q('val'), SZ)
    etree.SubElement(rp, q('szCs')).set(q('val'), SZ)
    parts = s.split('\t')
    for k, part in enumerate(parts):
        if k:
            etree.SubElement(r, q('tab'))
        if part:
            t = etree.SubElement(r, q('t'))
            t.text = part
            if part != part.strip() or '  ' in part:
                t.set('{http://www.w3.org/XML/1998/namespace}space', 'preserve')
    return r


def build_box(tpl_p, lines, omml):
    tpl_ppr = tpl_p.find(q('pPr'))
    tabs = box_tabs(lines)
    real = [ln for ln in lines if ln[0] != 'G']
    out = []
    gap = False
    for ln in lines:
        if ln[0] == 'G':
            gap = True
            continue
        first, last = not out, len(out) == len(real) - 1
        before = 80 if first else (120 if gap else (40 if ln[0] == 'D' else 0))
        after = 100 if last else (40 if ln[0] == 'D' else 0)
        gap = False
        p = etree.Element(q('p'))
        p.append(make_ppr(tpl_ppr, tabs, before, after, keep_next=not last))
        if ln[0] == 'D':
            omp = etree.SubElement(p, mq('oMathPara'))
            opr = etree.SubElement(omp, mq('oMathParaPr'))
            etree.SubElement(opr, mq('jc')).set(mq('val'), ln[2] if len(ln) > 2 else 'center')
            omp.append(copy.deepcopy(omml[ln[1]]))
        else:
            s = ln[1]
            if ln[0] == 'I':
                s = '\t' + s
            pos = 0
            for m in INLINE.finditer(s):
                if m.start() > pos:
                    p.append(text_run(s[pos:m.start()]))
                p.append(copy.deepcopy(omml[m.group(1)]))
                pos = m.end()
            if pos < len(s):
                p.append(text_run(s[pos:]))
        out.append(p)
    return out


def plain_of_lines(lines):
    """Chuoi van ban (bo $) cua phan nhan - de doi chieu tu ngu khong bi mat."""
    words = []
    for ln in lines:
        if ln[0] in ('L', 'I'):
            words.append(INLINE.sub(' ', ln[1]))
    return ' '.join(words)


# ---------------------------------------------------------------------------
# Khung = bang 1 o (ban 3.7, sau phan hoi): Word ve vien doan van theo tung doan, nen doan chua
# phuong trinh hien thi va doan chu bi lech mep. Bang 1 o ve mot khoi, mep thang.
# ---------------------------------------------------------------------------
BOX_W = 9072          # do rong vung chu (twip) = 11905 - 1700 - 1133


def _bdr(parent, side, sz, color):
    e = etree.SubElement(parent, q(side))
    e.set(q('val'), 'single'); e.set(q('sz'), str(sz)); e.set(q('space'), '0'); e.set(q('color'), color)


def wrap_table(paras):
    """Dua cac doan cua khung vao bang 1 o: vien trai xanh dam, vien manh xam xanh, nen F2F6F9."""
    tbl = etree.Element(q('tbl'))
    tp = etree.SubElement(tbl, q('tblPr'))
    w = etree.SubElement(tp, q('tblW')); w.set(q('w'), str(BOX_W)); w.set(q('type'), 'dxa')
    ti = etree.SubElement(tp, q('tblInd')); ti.set(q('w'), '0'); ti.set(q('type'), 'dxa')
    b = etree.SubElement(tp, q('tblBorders'))
    _bdr(b, 'top', 2, 'DCE6EE'); _bdr(b, 'left', 14, '004774'); _bdr(b, 'bottom', 2, 'DCE6EE'); _bdr(b, 'right', 2, 'DCE6EE')
    for side in ('insideH', 'insideV'):
        etree.SubElement(b, q(side)).set(q('val'), 'nil')
    etree.SubElement(tp, q('tblLayout')).set(q('type'), 'fixed')
    cm = etree.SubElement(tp, q('tblCellMar'))
    for side, v in (('top', 0), ('left', 140), ('bottom', 0), ('right', 100)):
        e = etree.SubElement(cm, q(side)); e.set(q('w'), str(v)); e.set(q('type'), 'dxa')
    lk = etree.SubElement(tp, q('tblLook')); lk.set(q('val'), '0000')
    for a in ('firstRow', 'lastRow', 'firstColumn', 'lastColumn', 'noHBand', 'noVBand'):
        lk.set(q(a), '0' if a.startswith(('first', 'last')) else '1')
    gc = etree.SubElement(etree.SubElement(tbl, q('tblGrid')), q('gridCol')); gc.set(q('w'), str(BOX_W))
    tr = etree.SubElement(tbl, q('tr'))
    etree.SubElement(etree.SubElement(tr, q('trPr')), q('cantSplit'))
    tc = etree.SubElement(tr, q('tc'))
    tcp = etree.SubElement(tc, q('tcPr'))
    cw = etree.SubElement(tcp, q('tcW')); cw.set(q('w'), str(BOX_W)); cw.set(q('type'), 'dxa')
    sh = etree.SubElement(tcp, q('shd')); sh.set(q('val'), 'clear'); sh.set(q('color'), 'auto'); sh.set(q('fill'), 'F2F6F9')
    for p in paras:
        ppr = p.find(q('pPr'))
        for tag in ('keepNext', 'pBdr', 'shd', 'ind'):
            for e in ppr.findall(q(tag)):
                ppr.remove(e)
        ind = etree.Element(q('ind')); ind.set(q('left'), '0'); ind.set(q('right'), '0')
        ppr.find(q('rPr')).addprevious(ind)
        tc.append(p)
    return tbl
