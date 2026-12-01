# 固定磁均值时可测的余热及其冷侧增长

2026-12-01，作者推导。对原三维自由盒，在假设临界缺口趋零的严格记录上，固定任意非零宏观磁均值。存在三个均从下方趋于 \(\beta_c\) 的实际温度，其零场与固定均值热费之差发散。该区间内至少一个温度的两种热容之差达到截断易感率的量级。若把三温的磁方差都限制在固定正区间，两次均值实验则可消去全部二阶磁响应，在 \(O(D_R^{3/2})\) 的精度内读出真实四阶热反馈。另有从实际格点 Langevin 的一个单位时长直接测定固定均值热容的方法。

## 中心恰在临界温度的两个试验

记 \(B_m=A_0-A_m\)，\(v_b={\rm Var}_{b,0}Y\)。取容纳题面光滑正探针的固定倍自由盒并以本盒的临界方差归一 \(v_c=1\)。足够大的固定倍数使使用题面原分母也只改常数。对称选三个温度 \(\beta_c-s,\beta_c,\beta_c+s\)。若 \(s=s_R\downarrow0\) 且 \(s_R^2\chi_R\to\infty\)，那么对每个固定、充分小的 \(m\ne0\)，所有充分大尺度都满足
\[
 B_m\ge c m^2\frac{\chi_R}{\chi(\beta_c-s_R)}
       \ge c' m^2 s_R^2\chi_R,\qquad
 \sup_{|b-\beta_c|\le s_R}[C_0(b)-C_m(b)]
       \ge c m^2\frac{\chi_R}{s_R^2\chi(\beta_c-s_R)}
       \ge c' m^2\chi_R.                                               \tag{A}
\]
例如 \(s_R=1/\log(2+\chi_R)\) 给固定均值压力差至少 \(c m^2\chi_R/\log^2(2+\chi_R)\)。这不以严格记录或缺口趋零为前提。若原缺口趋零，同一证明覆盖每个固定 \(m\)。其依据仅为 \(v_{\beta_c-s}\le C_\varphi\chi(\beta_c-s)/\chi_R\)、亚临界上界 \(\chi(\beta_c-s)\le C/s^2\)，以及三温恒等式中 \(I_-(m)\ge m^2/(2v_-),\ I_+(m)\ge0,\ I_c(m)\le C m^2\)。中心的最后一式在小 \(m\) 直接用 \(d_c\le2\) 及 Lee–Yang 反解。三角核面积为 \(s^2/2\)，再除便给逐温结论。[原温度压力恒等式与反解 (2)、(4)](rotor-constrained-pressure.md) · [三维热侧易感率上界 (5)](thermal-window.md)

另可只用真实磁方差确定温宽。固定 \(0<\eta<1/2\)，取 \(s_R\) 使 \(v_{\beta_c-s_R}=\eta\)，上端仍为 \(\beta_c+s_R\)。此时 \(s_R\to0\)，因为每个固定严格亚临界温度的易感率有限而 \(\chi_R\to\infty\)。对于只依赖 \(\eta\) 的小区间 \(0<|m|\le m_\eta\)，实际有
\[
 c_\eta m^2\le B_m\le C_\eta m^2,\qquad
 \sup_{|b-\beta_c|\le s_R}[C_0(b)-C_m(b)]\ge c_\eta m^2/s_R^2.         \tag{B}
\]
确实 \(v_+\ge1\)，而 \(I_j(m)=m^2/(2v_j)+O(m^4/v_j^2)\) 在三个温度一致成立，直接将真实标准化缺口 \(\le2\) 用于 Lee–Yang 反解。二次系数 \(\tfrac12(1/v_-+1/v_+)-1\ge1/(2\eta)-1>0\)。该界在具有固定磁方差损失的真实温窗内给固定均值费用差以明确量级；四次剩余的符号才决定能否由此推出临界 Binder 正下界。

## 三个严格亚临界温度

沿用 \(I_b(m)\) 表示将磁化均值调到 \(m\) 的真实磁场 Legendre 代价，\(C_m(b)=\inf_{c\in\mathbb R}{\rm Var}_{b,h_b(m)}(\mathcal E-cY)\)，\(B_m=A_0-A_m\)。下面用已建立的确切三温表示及其三角形权核，记加权弦差为 \(\Delta_\alpha f=\alpha f(b_-)+(1-\alpha)f(b_+)-f(b)\)。核的面积是 \(\alpha(1-\alpha)(b_+-b_-)^2/2\)。[原温度与固定均值的等式 (1)–(2)](rotor-constrained-pressure.md)

在含原正光滑探针支撑的固定倍自由盒 \(\Gamma_R\) 取题面归一化的 \(Y=\sum a_i\sigma_i\)，\(N=|\Gamma_R|\asymp R^3\)，\(v_b={\rm Var}_{\Gamma_R,b}Y\)。固定 \(\max(1,p_*)<p'<3/2\) 的严格记录，记题面缺口为 \(D\)，令 \(U=D[1+\log(1/D)]^2\)，\(w=1/(\chi_R U^{5/9})\)，考虑 \(D\downarrow0\)。在 \(0\le\beta_c-b\le c w\) 内，\(v_b\) 有固定正下界，同一个分母下的 \(d_b=-\kappa_{4,b}(Y)\) 至多为 \(CD\)。为将已证的全盒平源温窗用于光滑原源，令 \(M=(N\chi_R)^{-1/2}\sum_{i\in\Gamma_R}\sigma_i\)。选固定够大的盒使 \(v_{\beta_c}\ge c_0>0\)，这由六面镜像比较得到。由于 \(0\le a_i\le C_\varphi(N\chi_R)^{-1/2}\)，GKS 对每对磁腿及每条热键给 \(0\le\partial_b v_b\le C_\varphi\partial_b\mu_b M^2\)。平源在该窗内的斜率至多 \(C/w\)，缩小窗前常数即保留 \(v_b\ge c_0/2\)。固定扩大几何时的平方泡与过去二点上盖只改常数，平源四阶缺口由题面源的有限个平移正平台上盖。原四点核的铁磁单调性给所用 \(d_b\) 上界。也可直接选 \(Y=M\)。[自由盒温窗及 (13) 的磁源构造](rotor-pressure-scale.md) · [固定探针的自由盒方差截取](thermal-window.md)

令
\[
 s=U^{1/4},\quad b_-=\beta_c-s,\quad b_+=\beta_c-\chi_R^{-1},
 \quad K=k\,s U^{-5/9},\quad
 \alpha=K\frac{\chi(b_-)}{\chi_R},\quad
 b=\alpha b_-+(1-\alpha)b_+,                                          \tag{1}
\]
其中 \(k>0\) 是足够小的固定常数。则对于每个固定 \(m\ne0\) 及充分大记录，
\[
 B_m\ \ge c m^2 U^{-11/36},\qquad
 \sup_{b_-\le b'\le b_+}[C_0(b')-C_m(b')]
       \ \ge\ c m^2\frac{\chi_R}{s^2\chi(\beta_c-s)}
       \ \ge\ c' m^2\chi_R.                                          \tag{2}
\]
三维普通红外界和易感率微分不等式给 \(\chi(\beta_c-s)\le C/s^2\)。于是 \(\alpha\le C k w/s\to0\)，\(\beta_c-b\le \chi_R^{-1}+Ck w\le c w\)。这里可用严格记录的 \(\chi_R\ge cR^{3-p'}\) 和 \(D\ge c\chi_R/N\) 验证 \(w/s\to0\)。因此三个实际温度全为严格亚临界且趋于临界。若另用本单元的 \(\chi(\beta_c-s)\le C s^{-2}[\log(1/s)]^{-3\varepsilon}\)，(2) 的最后一项还可乘 \([\log(1/U)]^{3\varepsilon}\)。[热侧易感率上界 (5) 及其输入](thermal-window.md)

低逆温端的磁方差有 \(v_-\le\chi(b_-)\sum_i a_i^2\le C_\varphi\chi(b_-)/\chi_R\)，所以 \(\alpha/v_-\ge K/C_\varphi\)。每个端点均有 \(I_{b_\pm}(m)\ge m^2/(2v_\pm)\)。中心的小缺口与 \(v_b\ge c_0\) 给 \(I_b(m)\le C m^2\)，对固定 \(m\) 可直接使用中心磁场的 Lee–Yang 反解。故 \(B_m=\Delta_\alpha I(m)\ge (K/(2C_\varphi)-C)m^2\)。由于 \(K=kU^{-11/36}\to\infty\)，得到第一项。将此下界除以真正的三角核面积，并使用 \(b_+-b_-\le s\)，正给 (2) 的第二项。所有比较使用同一组系数、同一个指定的磁均值，低逆温端点的 \(v_-\to0\) 是这条真实发散机制的一项实验特征。若每个尺度再以该盒的临界方差归一，上述结论只改固定常数。

## 磁方差有正下界时的四阶读数

现在取任意三份真实零外场铁磁态，位于同一自由盒的温度弦上，使用同一个非负磁源。设三处 \(0<c_0\le v_j\le C_0\)，\(d_j=-\kappa_{4,j}(Y)\le D_\star\)，其中 \(D_\star\) 可取 \(CD\) 于上述亚临界盒。对任何固定非零 \(m\)，有
\[
 \frac{2}{m^4}\,[B_{2m}-4B_m]
       =\Delta_\alpha(d_j/v_j^4)+O_{c_0,C_0}(D_\star^{3/2}m^2).
                                                                         \tag{3}
\]
令 \(D_\star^{1/2}m^2\) 有充分小的固定上界时，同一误差估计对变化的 \(m\) 也成立。磁方差的弦差完全抵消，无需通过温度差分估计其二阶导数。

证明在一份态上写 \(L(x)=\log\mu e^{xY}\)。Lee–Yang 乘积给
\[
 L(x)=v x^2/2-d x^4/24+O(d^{3/2}|x|^6),\qquad
 L'(x)=v x-d x^3/6+O(d^{3/2}|x|^5).
\]
确实若零点贡献写作 \(\sum_\nu\log(1+c_\nu x^2)\)，有 \(\sum c_\nu^2=d/12\)，故 \(\sum c_\nu^3\le(d/12)^{3/2}\)，来自可能高斯因子的二次项计入 \(v\)。正实轴上所用的三次 Taylor 余项由这一和直接上盖。中心反解给 \(|h(m)|\le C|m|\) 和 \(|h(m)-m/v|\le C d|m|^3\)；后者亦可直接用 \(0\le vx-L'(x)\le d|x|^3/6\)（写在 \(x\ge0\)）。将配方 \(hm-vh^2/2=m^2/(2v)-v(h-m/v)^2/2\) 代入，得到
\[
 I(m)=\frac{m^2}{2v}+\frac{d\,m^4}{24v^4}
                   +O_{c_0,C_0}(d^{3/2}|m|^6).
\]
取 \(2m\) 与 \(m\) 的组合及三温弦差即证 (3)。这个读数在热磁方差正常时直接检验四阶量的温度曲率，符号仍需从原磁化动力或磁律判定。[原正源 Lee–Yang 乘积](magnetic-tail.md)

## 原高温端的精确硬自旋计算

在 \(b=0\)，给定任意实际场 \(h a_i\)，记 \(p_i=\tanh(h a_i)\)，\(r_i=1-p_i^2\)，\(A\) 为自由盒的邻接矩阵。在 \(a\cdot p=m\) 时精确有
\[
 C_m(0)=\sum_{ij\in E}r_i r_j+
             \min_{c\in\mathbb R}\sum_i r_i[(Ap)_i-c a_i]^2 .          \tag{4}
\]
因为独立中心自旋 \(\eta_i=\sigma_i-p_i\) 给
\(\mathcal E-\mu\mathcal E=\sum_i(Ap)_i\eta_i+\sum_{ij\in E}\eta_i\eta_j\)，其中每条无向键只数一次。二次项同一阶及不同键的二次项都正交。公式保留了所有自由面。

对于全盒等系数 \(a_i=a>0\)，\(p=m/(Na)\)。令 \(d_i=\deg_{\Gamma_R}(i)\)，\(T_\partial=\sum_i(d_i-N^{-1}\sum_jd_j)^2=O(R^2)\)。则任何可达 \(m\) 均满足
\[
 C_0(0)-C_m(0)=(2|E|-T_\partial)p^2-(|E|-T_\partial)p^4.              \tag{5}
\]
逐温符号不能推广到所有正源。例如原三维大自由盒内沿坐标轴相隔两步的两枚自旋取源 \(Y=\sigma_x+\sigma_y\)，其唯一共同邻点在盒内，且各有六个邻点。在 \(b=0,\ p=m/2\) 时 (4) 给 \(C_0(0)-C_m(0)=-2p^2<0\)。这两项均是在原最近邻三维图上改变真实磁均值所得。

对题面平滑正源 \(a_i=\varphi(i/R)/\sqrt{V_R}\)，将固定倍自由盒选为在其支撑外留出格距至少二。写 \(S=\sum_i a_i^2\asymp\chi_R^{-1},\ Q_4=\sum_i a_i^4\asymp S^2/N\)。对固定 \(m\)，在精确独立温度有
\[
 C_0(0)-C_m(0)=\frac{6m^2}{S}
                  -3m^4\frac{Q_4}{S^4}+O_{m,\varphi}(1).             \tag{6}
\]
令 \(t=m/S\)。从 \(a\cdot p=m\) 得
\(h=t+O_m(t^3\|a\|_\infty^2)\)，\(\|p-ta\|_2\le C_m |t|^3\|a\|_\infty^2\sqrt S\)，且 \(a\cdot(p-ta)=0\)。这些式子可先以 \(|t|\|a\|_\infty=O_m((NS)^{-1/2})=o(1)\) 在 \([0,2|t|]\) 反解。因而 \(\sum_i p_i^2=t^2 S+O_m(1/(N^2S^3))\)。边缺口的和等于 \(6\sum_i p_i^2-\sum_{ij\in E}p_i^2p_j^2\)。平滑性给
\(\sum_{ij\in E}a_i^2a_j^2=3Q_4+O_\varphi(Q_4/R^2)\)，和 \(\|Aa-6a\|_2\le C_\varphi\sqrt S/R^2\)。故 (4) 的投影余项至多 \(C_m[1/(S R^4)+1/(N^2 S^3)]\)，键上四次乘积与 \(3t^4Q_4\) 的差至多 \(C_m[Q_4/(S^4R^2)+1/(N^2S^3)]\)。三维红外 \(\chi_R\le C R^2\) 支付全部这些误差。即使原源在一份强度固定的光滑空间形状上，余热差也会增长为 \(\asymp m^2\chi_R\)。

## 一整个真实高温区间的符号

有固定 \(b_*>0\)，使在 \(0\le b\le b_*\) 以及所有充分大的题面尺度上，
\[
 C_0(b)-C_m(b)\asymp_{\varphi,m} m^2/S .
\]
对 \(J_R=1/(N S^2)\to\infty\) 的尺度（包括上述严格记录），在同一个区间还可取
\[
 \partial_b^2\!\left[I_b(m)-\frac{m^2}{2v_b}\right]
       \le -c_{\varphi} m^4 J_R .                                      \tag{7}
\]
因此对任何固定的这类三温弦，中心非二次磁响应超过两个端点的凸组合至少 \(c_\varphi m^4 J_R\,\alpha(1-\alpha)(b_+-b_-)^2/2\)。此信号有原 Binder 判据需要的符号。这里三处温度都在固定高温区，若改用所在温度的磁方差归一，需要同时更改约束均值。

以下证明 (7) 的一致性。令 \(c_R=\sqrt{S/N},\ f_i=a_i/c_R\)，故 \(\max|f_i|\le C_\varphi\)、\(N^{-1}\sum f_i^2=1\)。令
\(P(b,z)=N^{-1}\log\mu_{b,0}\exp(z\sum_i f_i\sigma_i)\)。
在原点附近两个不随盒长改变的复圆盘内，\(P\) 是一致有界的偶 \(z\) 解析函数。确实低阶高温展开用每条键的 \(\tanh b\) 和每个奇边界的 \(\tanh(zf_i)\)。连通边集作聚合物，含固定顶点的 \(k\) 边集至多 \(C^k\)，活动绝对值至多 \(|\tanh b|^k\)；两圆盘足够小时，按顶点删去不相容聚合物的收敛展开给整个对数配分至多 \(CN\)。前置单点 \(\log\cosh(zf_i)\) 同样有界。自由边界与这些估计相容。[聚合物绝对收敛定理](https://doi.org/10.1007/BF01211762)

取 \(\bar m=m/\sqrt{NS}\)，因 \(P_{zz}(0,0)=1\)，缩小圆盘可将 \(P_z(b,z)=\bar m\) 局部解析反解，逆函数的圆盘及界也统一于体积。原 \(I_b(m)\) 是所得每站共轭函数的 \(N\) 倍。至四阶展开后，用稍大 \(b\) 圆盘的 Cauchy 估计同时控制误差的头两个温导，
\[
 I_b(m)=\frac{m^2}{2v_b} + m^4 L_b+
       O_\varphi\!\left(\frac{|m|^6}{N^2 S^3}\right),\qquad
 L_b=\frac{-\kappa_{4,b}(Y)}{24v_b^4},\qquad
      |\partial_b^j L_b|\le C_\varphi J_R\quad(0\le j\le3).           \tag{8}
\]
原点的二点高温系数为 \(I+bA+b^2(A^2-\operatorname{diag}d_i)\) 至二阶，长二的回头步必须删去。故
\((S/v_b)''|_{b=0}=12+O_\varphi(R^{-2})\)。同一圆盘上的第三导数有固定上界，所以在固定的 \(0\le b\le b_*\) 保持上下正常数。这里 \(J_R=o(1/S)\)，(8) 即给总余热差的双边界。

为检查 (7) 的符号，在 \(b=0\) 更精确有
\[
 \tfrac12(1/v_b)''|_{b=0}
  =\frac{6}{S}-
     \frac{\|Aa-a(a^{\mathsf T}Aa)/S\|_2^2}{S^2}
  =\frac6S+O_\varphi(1/(SR^4)).
\]
在 (6)、(8) 取 \(m=1\)，有 \(L''_0=-3Q_4/S^4+O_\varphi(1)\)，而 \(Q_4/S^4\ge J_R\)。借助 (8) 中统一的第三温导界，再把固定 \(b_*\) 缩小，就得 \(L_b''\le-cJ_R\)。每个固定 \(m\ne0\) 时二次温导的六阶余项是 \(O_{m,\varphi}(1)\)，在 \(J_R\to\infty\) 的尺度上给 (7)。在三维严格记录上 \(J_R\gtrsim R^{3-2p'}\to\infty\)。这个固定高温区间同时出现发散的正总余热差、以及扣除逆磁方差曲率后发散的负修正。

## 固定均值所需的局部外场与热浴路径

对于 \(m>0\)，GKS 给 \(\partial_b\mu_{b,h}Y={\rm Cov}_{b,h}(Y,\mathcal E)\ge0\) 于 \(h\ge0\)。因此 \(0<h_b(m)\le h_0(m)\)，负 \(m\) 由翻号处理。(6) 的独立反解说明整个 \(0\le b\le\beta_c\) 上同时有
\[
 \max_i |h_b(m)a_i|\le C_\varphi |m|/\sqrt{NS}.
\]
该界对固定 \(m\) 趋零。这包括 (2) 中产生大余热差的真实温度。低逆温端却满足 \(h_{b_-}(m)\ge m/v_-\)（对 \(m>0\)），所以集体共轭场可随盒长发散，输入到任一站点的实际外场仍小。

在原速率一条件热浴中，完整报告自旋路径及初态、只记录实际翻号。写 \(k_i=\sum_{j\sim i}\sigma_j\)、\(z_i=\tanh(b k_i+h_ba_i)\)，\(c_b={\rm Cov}_{b,h_b}(\mathcal E,Y)/{\rm Var}_{b,h_b}Y\)。沿固定均值曲线的局部 Fisher 信息在物理时间 \(T\) 内恰为
\[
 {\cal I}_{[0,T]}= C_m(b)+
       \frac T2 \sum_i \mu_{b,h_b}
                 [(1-z_i^4)(k_i-c_b a_i)^2] .
\]
原翻率 \(r_i=(1-\sigma_i z_i)/2\) 的对数温导为
\(-(\sigma_i+z_i)(k_i-c_b a_i)\)。停留时间补偿使动态得分成为鞅，正交于初态得分。条件于邻居的平衡平均满足
\(\mathbb E[r_i(\sigma_i+z_i)^2\mid\sigma_{\ne i}]=(1-z_i^4)/2\)，给出所示公式。对固定 \(m\) 和上述温段，单位时长的动态项在 \(c_\varphi(N+c_b^2 S)\) 与 \(C_\varphi(N+c_b^2 S)\) 之间。上界用有界度数。下界来自 \(1-z_i^4\ge c>0\)，且有限能量保证邻居全正或全负均有固定正概率，所以每个 \(\mathbb E(k_i-c_b a_i)^2\ge c[1+(c_ba_i)^2]\)。实际局部时钟贡献和初态余热可通过改变观测时长区分。

## 一段真实 Langevin 路径的测量

在任一有限盒、任意 \(b\ge0\) 与校准实场 \(h a_i\) 下运行平稳的站点与键 Langevin 提升。站点行系数为 \(\ell>1\)。令
\[
 C_i=(z_{{\rm site}\,i}-h a_i/\ell)/\ell,\qquad
 n_i=\tanh (Q_b^{\mathsf T}z)_i .
\]
给定硬自旋，\(C_i=\sigma_i+\xi_i/\ell\)，各 \(\xi_i\) 独立标准高斯；给定 \(z\)，所有硬自旋条件独立且均值为 \(n_i\)。对投影系数 \(c\) 取
\[
 f_c=\sum_{ij\in E}C_iC_j-c\sum_i a_i C_i,\qquad
 g_c=\sum_{ij\in E}n_in_j-c\sum_i a_i n_i .
\]
因为键的两个端点各不相同，\(\mathbb E[f_c\mid\sigma]=\mathcal E-cY\)，且 \(\mathbb E[\mathcal E-cY\mid z]=g_c\)。从而真实连续边际有 \({\rm Cov}_{\rho}(f_c,g_c)={\rm Var}_{b,h}(\mathcal E-cY)\)。这省去了用连续行的自身方差会带入的广延高斯项。

在同场两条独立平稳路径上写 \(\delta f=(f^1-f^2)/\sqrt2\)，令 \(A\) 为原扩散生成元的负。任意指定物理时长 \(t>0\) 都有
\[
 \mathbb E\frac{\delta g_c(t)}{2}
   \left[\delta f_c(0)+\delta f_c(t)+\int_0^t\delta(Af_c)(u)\,du\right]
           ={\rm Var}_{b,h}(\mathcal E-cY).                            \tag{9}
\]
确实，积分项与 \(\delta g_c(t)\) 的内积为等时协方差减去滞后 \(t\) 的协方差，两个端点补全所需一时值。这里 \(A C_i=C_i-n_i\)，对 \(i\ne j\) 有
\(A(C_i C_j)=2C_iC_j-n_iC_j-C_i n_j\)，可由同一轨迹的局部读数积分。作为 \(c\) 的二次式，(9) 在三个预定 \(c\) 值测量即可确定其期望后取最小，得到 \(C_m(b)\)。逐样本取最小会改变该估计量。原零场另以同一时长测量，便可得到三温核所需的逐温余热差。[原局域提升及真实动态](lattice-langevin.md) · [单点端点校正的可逆公式](local-time-mixture.md)

(2) 使两种热费之差在真正亚临界端点逼近临界时仍可发散。(7) 的有向非二次信号已在一个高温区间成立。把该信号转移到中心为 \(\beta_c\)、磁方差归一后不退化的三温实验，仍缺临界区中同号且有足够幅度的四阶温度响应。[原 Binder 判据](rotor-constrained-pressure.md)
