# 保全二点的四次冻结在硬端的局部响应

在有限自由图上，硬律为 \(\mu(\sigma)\propto\exp\sum_{i<j}J_{ij}\sigma_i\sigma_j\)。软律固定每个 \(Ex_i^2=1\) 和所有 \(Ex_i x_j=G_{ij}=\mu(\sigma_i\sigma_j)\)，四次势为 \(\lambda\sum_i(x_i^2-1)^2\)。取 \(\epsilon=(2\lambda)^{-1}\)，正方向从硬自旋走向连续场。这里的导数用真硬协方差作归一，四站累积量沿途减去的三项二点配对因此恒定。[约束扩散及四阶积分](covariance-freezing.md) · [最近邻方盒的证书与软测量](../output/hard-freeze-probe.md)

## 从模长解出符号补偿

写 \(t=\sqrt\epsilon\)、\(x_i=\sigma_i(1+t z_i)^{1/2}\)。四次势给出精确的标准高斯权 \(\exp(-\sum_i z_i^2/2)\)，另有雅可比 \(\prod_i(1+t z_i)^{-1/2}\) 和各下界 \(1+t z_i>0\)。令 \(\alpha_i(t)\) 为 \(z_i\) 的线性系数，\(\theta_{ij}(t)\) 为 \(x_ix_j\) 的系数，指数中的符号约定为 \(+\theta_{ij}x_ix_j\)。约束是 \(Ez_i=0\) 与所有非对角二点。在 \(t=0\) 取 \(\alpha_i=0,\theta_{ij}=J_{ij}\)，径向变量与原符号独立。约束对这些参数的导数为分块矩阵 \(I\oplus C\)，其中
\[
 C_{ef}=\operatorname{Cov}_\mu(\sigma_e,\sigma_f),\qquad
 \sigma_{\{i,j\}}=\sigma_i\sigma_j,\quad i\ne j.
\]
硬律有全支撑，这些不同的二次 Walsh 单项式模常数线性无关，故 \(C\) 正定，参数由隐函数定理局部确定。对 \(t\mapsto-t,\ z\mapsto-z\)，\(\alpha\) 奇、\(\theta\) 偶。有限阶展开可先截在 \(|tz_i|\le1/2\)。在外部改用 \(y_i=1+tz_i\) 积分，边界的 \(y_i^{-1/2}\) 可积，径向高斯给出有限阶微分后仍为 \(O(t^{-K}e^{-c/t^2})\) 的尾项。有限图矩与参数因而具有下文所需的有限阶光滑展开。

令 \(H_i=\sum_jJ_{ij}\sigma_i\sigma_j\)，\(h_i=H_i-\mu H_i\)。一阶的径向线性项为 \((\alpha_i'(0)-1/2+H_i/2)t z_i\)。由 \(Ez_i=0\)，\(\alpha_i'(0)=(1-\mu H_i)/2\)，因而给定符号后 \(E[z_i\mid\sigma]=t h_i/2+O(t^3)\)。对连续多项式 \(A\)，在符号处的模长漂移与方差给出
\[
 {\cal D}A=\sum_i\left[(h_i/4-1/8)\sigma_i\partial_i A+
                                         \tfrac18\partial_i^2 A\right].
\]
把径向变量积掉，在 \(\epsilon\) 阶留下的裸符号权修正模常数为 \(\sum_i(h_i^2-H_i)/8\)。因 \(H_i^2=(\sum_jJ_{ij}\sigma_j)^2\)，上述修正及二次调节的贡献均在常数与全部非对角二次符号张成的空间中。

令 \(w_e=\mu{\cal D}(x_i x_j)\) 对应 \(e=\{i,j\}\)，取 \(c=-C^{-1}w\)。符号边际的一阶对数导数是 \(\sum_e c_e(\sigma_e-G_e)\)。于是
\[
 S(A):=\partial_{\epsilon+}E_{\nu_\epsilon}A\big|_{0}
       =\mu{\cal D}A+\sum_e c_e\operatorname{Cov}_\mu(A(\sigma),\sigma_e)
       =\mu{\cal D}(A-P_{\rm hard}A).
\]
硬投影的常数按常数延拓，每个不同站点对按 \(x_i x_j\) 延拓。同点平方的约束已在模长方程中实施。按该式算任意四次源，均可共用同一个 \(c\)。

## 一阶为零的振幅对

记 \(g_D=\mu\prod_{i\in D}\sigma_i\)。若 \(A=x^\gamma,\ D=\{i:\gamma_i\text{ 为奇数}\}\)，则
\[
 \mu{\cal D}A=\tfrac18\sum_i\gamma_i(\gamma_i-2)g_D+
               \tfrac14\sum_i\gamma_i\sum_{e\ni i}J_e
                       (g_{D\triangle e}-g_Dg_e).
\]
对不同的 \(i,j,k\)，投影恒等式直接给
\[
 S(x_i^4)=1,\quad S(x_i^2x_j^2)=0,\quad
 S(x_i^3x_j)=\tfrac12\{G_{ij}+\mu(h_i\sigma_i\sigma_j)\},\quad
 S(x_i^2x_jx_k)=\tfrac12\mu(h_i\sigma_j\sigma_k).
\]
后两式中的协方差由 GKS 非负。四个相异标签的计算保留了 \(C^{-1}\) 中的全部点对。

两个不同站点的振幅平方之积也有下一阶局部公式。给定符号，径向指数中乘 \(t^2z_i z_j\) 的直接项为 \(J_{ij}\sigma_i\sigma_j/4\)，两个径向线性项相乘另给 \(h_i h_j/4\)。一阶符号重权乘上未扰动的 \(E(z_i z_j)=0\)。由于两个 \(Ez_i\) 恒为零，得到
\[
 E_{\nu_\epsilon} x_i^2x_j^2
 =1+\frac{\epsilon^2}{4}\{\operatorname{Cov}_\mu(H_i,H_j)+J_{ij}G_{ij}\}
      +O_V(\epsilon^3).
\]
其中的每个原边能量协方差均由 GKS 非负。四个被测方盒中，这个二阶系数对所有不同点对严格为正。[逐点对二阶系数](../output/hard-freeze-probe.amplitude.csv)

## 实际连续耦合的方向

把裸符号权修正展开到二次单项式，对点对 \(u,v\) 的系数为
\[
 b_{uv}=\tfrac14\sum_i J_{iu}J_{iv}
              -\tfrac14J_{uv}(1+\mu H_u+\mu H_v).
\]
所以 \(\theta'_{uv}(0)=c_{uv}-b_{uv}\)，这里取 \(\epsilon\) 导数。四盒逐项计算给出每条原边的导数为正，每个原非边的导数为负。原非边的 \(\theta_{uv}(0)=0\)，故在各固定盒的充分小正 \(\epsilon\) 区间中，所有非邻对在真实软密度中的双线性系数都为负。给定其余连续坐标后，若 \(X=x_u,\ Y=x_v\)，则
\[
 \frac{d}{dx}E[Y\mid X=x,\text{其余坐标}]
        =\theta_{uv}\operatorname{Var}(Y\mid X=x,\text{其余坐标})<0 .
\]
条件分布有正密度，故 \(\operatorname{Cov}(X,Y\mid\text{其余坐标})<0\)。沿同一条约束曲线，未条件化的二点仍等于 \(G_{uv}>0\)。这给出在固定全部二点的软 Langevin 律上使用条件铁磁正关联时的一项实际障碍。[调节系数与严格区间](../output/hard-freeze-probe.score.csv) · [立方体独立软参数检验](../output/hard-freeze-probe.coupling-check.csv)

## 用整数权包围真导数

令 \(\beta=221654626/10^9\)，\(a=e^{-2\beta}\)。有 \(u\) 条反向键的构形权可统一取为 \(a^u\)。设 \(B=2^{112}\)，用 \(e^{-2\beta}\) 的有理 Taylor 奇偶截断得到 \(a_-\le a\le a_+\)，记 \(L_u=\lfloor B a_-^u\rfloor\)。程序用有理数检查所有 \(Ba^u\in[L_u,L_u+\delta]\)，\(\delta\le2\)。将所有构形的 \(L_u\) 作全 Walsh 变换得到精确整数 \(M_D\)，\(Z=M_\varnothing\)。变换分成 24 位整数块，每个中间和的绝对值小于 \(2^{24+n}\)。若 \(s=2^n\)，则
\[
 |g_D-M_D/Z|\le\eta=2\delta s/Z,\qquad
 C\succeq m_* I,\quad m_*=\frac{s L_{|E|}}{Z+\delta s}.
\]
第二式因 \(\mu\) 相对独立公平律的密度至少为 \(m_*\)，在公平律下不同二次 Walsh 单项式正交。

取 \(\widehat c\in2^{-96}\mathbb Z^{\binom n2}\)，以整数权的二次协方差 \(C_0\) 与径向漂移 \(w_0\) 核对残差 \(r=\|C_0\widehat c+w_0\|_\infty\)。浮点求解只生成候选，核对使用整数。令 \(p=\binom n2,\ d_*=\max_i\deg i\)，则
\[
 \|\widehat c-c\|_1\le
 \frac p{m_*}\left[r+\eta\left(3\|\widehat c\|_1+
                  \frac{6d_*\beta+1}{4}\right)\right]=:e_c .
\]
这是因每个协方差的误差至多 \(3\eta\)，\(\|C^{-1}\|_2\le1/m_*\)。将整数矩与 \(\widehat c\) 代入四次单项式，每个有理中心的绝对误差至多
\[
 \eta(1+3\beta d_*+3\|\widehat c\|_1)+2e_c .
\]
发布的逐项区间向外取整至小数点后 35 位。磁源的指数权也用有理 Taylor 上下界，并同时包围其硬方差。所有证书指明规定的有限自由图和精确输入的十进制耦合。[每盒残差与误差预算](../output/hard-freeze-probe.certificate.csv) · [四阶张量的全部区间](../output/hard-freeze-probe.tensor.csv.gz)
