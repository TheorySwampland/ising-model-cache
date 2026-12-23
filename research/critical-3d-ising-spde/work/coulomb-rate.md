# 经典四点可和性给出的全尺度红外衰减

2026-11-30，作者推导。取精确临界的三维最近邻 Ising 无限自由态。记 \(q(r)=G_c(re_1)\)、\(\chi_R=\sum_{|x|_\infty\le R}G_c(x)\)、\(S_R=\chi_R/R^2\)。以题面固定正探针的经典四点量及其两个尺度估计为显式前提，

\[
 m_R=R^{-10}[-\kappa_4(M_R(\varphi))]
     =(V_R/R^5)^2D_R,\qquad V_R=\operatorname{Var} M_R(\varphi),
\]
\[
 \sum_{n\ge n_0}m_{2^n}<\infty,\qquad
 \sum_{k\ge n}m_{2^k}\le C_\star S_{2^n}^2\quad(n\ge n_0).           \tag{1}
\]

第一项来自二次反射态对四点顶角的约束，第二项进一步使用窗口相对的反射误差和单腿的尾估计。第一项及原径向路径容量给 \(\sum_{n\ge2} S_{2^n}^2/n<\infty\)，特别地 \(S_R=o((\log\log R)^{-1/2})\)。[经典四点可和性](pair-vertex.md) · [相对尾和式 (4)–(5)](quartic-window.md)

使用第二项的相对尾和，得到严格正的单对数幂

\[
 \boxed{\displaystyle S_R\le C[\log(2+R)]^{-\varepsilon}
       \quad\text{对某个固定 }\varepsilon>0.}                          \tag{2}
\]

两个结论覆盖全部充分大尺度，都无需先确定轴向临界指数 \(p_*\)。在较强前提下，\(rG_c(x)\) 于 \(|x|_\infty=r\) 上一致具有 (2) 的衰减，而近临界的普通易感率满足 \(\chi(\beta)/\xi_\beta^2\le C[\log(2+\xi_\beta)]^{-\varepsilon}\)。这里 \(\xi_\beta\) 是坐标轴方向的指数关联长度。[成对四点顶角的尺度预算](pair-vertex.md) · [半空间反射能量](reflected-laplacian.md)

## 在二点没有迅速下降的尺度支付容量

写 \(s_n=S_{2^n}\)、\(u_n=\sup_{j\ge n}s_j\)。滑动红外界给 \(s_n\le u_n\le C_0s_n\)，全局红外界给 \(u_0<\infty\)。以下使用非增的 \(u_n\)，不要求 \(s_n\) 单调。MMS 给 \(q(|z|_1)\le G_c(z)\le q(|z|_\infty)\)。定义

\[
 B_n=1+\sum_{j=0}^n s_j,\qquad
 L_n=1+\sum_{l=1}^{2^n}q(l),\qquad B_n\asymp L_n.                    \tag{3}
\]

最后的双向比较对每层成立。把 \(s_j\) 的空间和与 \(\sum_{j\le n}2^{-2j}\) 换序，每个 \(|x|_\infty=r\le 2^n\) 的权重与 \((1+r)^{-2}\) 同阶。第 \(r\) 层有 \(\asymp r^2\) 点，其函数值介于 \(q(3r)\) 与 \(q(r)\) 之间。轴向单调性与起始常数一使 \(\sum q(3r)\) 给同阶下界。[滑动红外与 MMS 的尺度形式](../../critical-3d-ising-lorentzian/work/coulomb-scale-selection.md)

在 \(\varphi\) 的一个正平台上固定四个两两分离的小体窗。令 \(a,b\) 很近，\(c,d\) 均相对远离 \(b\)，使 \(b\) 中心的固定比例壳将 \(a\) 与 \(c,d\) 隔开。选定足够大的整数 \(H\)，称 \(n\ge H\) 为好层若 \(u_{n+H}\ge u_{n-H}/2\)。在好层 \(R=2^n\)，上述构型和壳上一访所用全部宏观位移一致有 \(G_c(z)\asymp s_n/R\)。

具体地，在所需固定比例半径 \(r\asymp R\) 及 \(Kr\) 处有 \(\chi_r\asymp r^2 u_n\)、\(\chi_{Kr}\asymp(Kr)^2u_n\)。比较常数只依赖滑动红外常数及向邻近二幂的取整。先取一个固定的大 \(K\) 保证 \(\chi_{Kr}\ge2\chi_r\)，再将 \(H\) 取到覆盖这些半径及其所需的固定范数因子。于是
\[
 c\chi_{Kr}\le\chi_{Kr}-\chi_r\le C(Kr)^3q(r),\qquad
 q(r)\le C\chi_r/r^3 .
\]
后一式取内置的 \(\ell^1\) 球。MMS 将轴向双边估计推到位移集合。

在实际 \(ac\) 有源电流的奇边路径上，于该壳每个整数径向层取一点。这 \(\asymp R\) 个点的均匀概率权的 \(G_c\)-能量至多为 \(C L_n/R\)，因为编号相差 \(l\) 的两层相距至少 \(l\)；可取壳宽小于 \(R\)。独立增广的 \(bd\) 腿在壳上的一访权与 \(s_n/R\) 同阶，二访权至多为 \(C(s_n/R)G_c(x-y)\)。因此原双电流相遇概率至少为 \(c s_n/L_n\)；相关常数一致，且 \(s_n/L_n\) 有界。乘回确切的两腿 \(2G_c(a,c)G_c(b,d)\)，每个四元构型的负累积量至少为 \(c(s_n/R)^2 s_n/L_n\)。四窗总权为 \(\asymp R^{12}\)，原核非负，故由 (3) 得

\[
 m_{2^n}\ge c\,s_n^3/B_n,\qquad
 D_{2^n}\ge c\,s_n/B_n \qquad(n\text{ 为好层}).                     \tag{4}
\]

第二式用固定探针 \(V_R/R^5\asymp s_n\)。此处只需单壳，也只取过一份原生穿越路径。[原双电流的单壳容量式 (3)](../../critical-3d-ising-non-gaussian-tangent/work/ope-current.md#conditional-capacity-over-separated-shells) · [固定正探针与径向路径的转移](coulomb-screen.md)

坏层耗掉的 \(s_n\) 有限。确实，坏层上 \(s_n\le u_{n-H}\le 2(u_{n-H}-u_{n+H})\)，故 \(\sum_{n\text{ 坏}}s_n\le C_Hu_0\)。这一步使 (4) 覆盖剩余层所需的误差，与 \(p_*\) 及所选窗口的密度无关。

## 从累计轴向能量转为单层平方

只用 (1) 第一项、(4) 及坏层估计，
\[
 M=\sum_{n\ge1}\frac{s_n^3}{B_n}<\infty .
\]
令 \(A_n=B_n/n\)、\(J_N=\sum_{n=1}^N s_n^2/n\)。Cauchy–Schwarz 和换序给
\[
 \sum_{n=1}^N\frac{A_n^2}{n}
 \le C+C\sum_{k=1}^Ns_k^2\sum_{n=k}^N n^{-2}
 \le C(1+J_N).
\]
在权 \(1/n\) 下用 Hölder，则
\[
 J_N\le
 \left(\sum_{n=1}^N\frac{s_n^3}{nA_n}\right)^{2/3}
 \left(\sum_{n=1}^N\frac{A_n^2}{n}\right)^{1/3}
 \le C M^{2/3}(1+J_N)^{1/3}.
\]
所以 \(J_N\) 一致有界。再用 \(s_k\ge u_N/C_0\) 对所有 \(k\le N\) 成立，
\[
 u_N^2\log N\le C\sum_{\lceil\sqrt N\rceil\le k\le N}s_k^2/k
 \longrightarrow0 .
\]
易感率随半径递增，\(2^N\le R<2^{N+1}\) 时 \(S_R\le4s_{N+1}\)，证得上述双对数的严格小量。同样有 \(\int_3^\infty S_R^2\,dR/(R\log R)<\infty\)。

即使未使用 (1)，(4) 还给归一化 Binder 缺口的累计下界
\[
 \sum_{n=n_0}^N D_{2^n}\ge c\log B_N-C
 \ge c'\log\!\left(1+\sum_{l\le2^N}q(l)\right)-C'.                  \tag{5}
\]
这是因为 \(s_n/B_{n-1}\) 有界，故 \(s_n/B_n\ge c\log(B_n/B_{n-1})\)，删去坏层只损失有限和。若原临界轴线上二点函数不可和，方差归一的四点缺口之和仍发散，即使经典振幅为零。式 (1) 对经典归一化、式 (5) 对方差归一化，二者之差正是衰减的 \(s_n^2\) 因子。

## 从相对尾和得到正对数幂

令 \(b_n=s_n/B_n\)，故 \(b_n\ge c_0\log(B_n/B_{n-1})\) 且 \(b_n<1\)。有一个对每个充分大起点 \(n\) 一致的估计

\[
 F_n:=\sum_{k\ge n}u_k^2 b_k
 \le C_2\sum_{k\ge n}m_{2^k}+C_3 u_n^3/B_n
 \le C_4 u_n^2.                                                       \tag{6}
\]

在好层用 \(u_k\le C_0s_k\) 及 (4)。对于 \(k\ge n+H\) 的坏层，压半估计从 \(u_n\) 开始求和，给 \(\sum s_k\le C_H u_n\)。在 \([n,n+H)\) 至多有 \(H\) 层，各自 \(s_k\le u_n\)。在两部分上 \(u_k^2/B_k\le u_n^2/B_n\)，故坏层误差即 (6) 的第二项。因 \(B_n\ge c n u_n\)，该误差甚至为 \(O(u_n^2/n)\)。最后一个不等式才使用 (1) 第二项。把 \(C_4\) 加大到至少二，有

\[
 F_{k+1}=F_k-u_k^2 b_k\le e^{-b_k/C_4}F_k,\qquad
 F_r\le C_4 u_n^2\left(\frac{B_{r-1}}{B_{n-1}}\right)^{-\kappa},
 \quad r\ge n,\quad \kappa=c_0/C_4>0.                                 \tag{7}
\]

若 \(B_N\ge4B_n\)，取第一个 \(r\ge n\) 使 \(B_r\ge B_N/2\)。由 \(B_r/B_{r-1}\le 1+\sup s_k\) 得 \(B_{r-1}\asymp B_N\)，且
\[
 F_r\ge u_N^2\sum_{k=r}^N b_k
     \ge c_0u_N^2\log(B_N/B_{r-1})\ge c_0(\log2)u_N^2 .
\]
代进 (7)。若 \(B_N<4B_n\)，用 \(u_N\le u_n\) 即得相同结论。于是任何 \(N\ge n\) 都有

\[
 u_N^2\le C u_n^2(B_N/B_n)^{-\kappa}.                                \tag{8}
\]

固定起点，\(B_N\ge cN u_N\) 给 \(u_N\le C N^{-\kappa/(2+\kappa)}\)。插值到全部半径得到 (2)，可取 \(\varepsilon=\kappa/(2+\kappa)\)。常数通过好层的单壳估计、滑动红外及相对尾和决定。(8) 还约束真正的弱 Coulomb 窗口：若其两端 \(u_N\ge u_n/2\)，就在该窗有 \(B_N/B_n\le C\)，从而 \(N-n\le C B_n/u_n\)。当 \(p_*=1\)，一列真实 GFF 尺度上的 \(S_R\ge R^{-o(1)}\) 仍可能成立，但方差归一相对经典磁化必须至少放大 \(c(\log R)^{\varepsilon/2}\)。[真实 Coulomb 尺度与归一化](coulomb-screen.md)

## 动量与近临界关联长度

MMS 上界及 \(\chi_r\ge c r^3q(r)\) 给
\[
 \sup_{|x|_\infty=r} rG_c(x)\ \le C S_r
       \le C[\log(2+r)]^{-\varepsilon}.                                \tag{9}
\]
对任意固定光滑紧支撑测试，经典归一 \(R^{-5/2}M_R(f)\) 的标准差为 \(O([\log(2+R)]^{-\varepsilon/2})\)，由固定体盒的二点正包络即得。

沿用库中热极限定义的临界傅里叶密度 \(g_c(k)\)。当 \(\|p\|_1\le1\)，有 \(g_c(\|p\|_1 e_1)-C_1\le g_c(p)\le g_c(\|p\|_\infty e_1)\)，且轴向动量函数非增。取 \(t=\|k\|_\infty\)、\(L=\lceil1/t\rceil\)。边长 \(L\) 的格盒磁化方差除以 \(L^3\) 至多为 \(\chi_L\)，在动量端则等于 \(g_c\) 对三个归一 Fejér 核乘积的积分。在 \(\|p\|_\infty\le1/(4L)\) 上该核乘积至少为 \(cL^3\)，且 \(\|p\|_1\le t\)。所以 \(g_c(k)\le C\chi_L+C_1\)，并有全方向界
\[
 |k|^2g_c(k)\le C[\log(1/|k|)]^{-\varepsilon},\qquad k\to0.           \tag{10}
\]
此处使用的轴夹估计包含非零坐标面动量。[临界动量密度与轴夹估计 (9)–(11)](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-3/work/native-momentum-response.md)

在零场 \(\beta<\beta_c\)，记 \(\xi_\beta^{-1}=-\lim_{r\to\infty}r^{-1}\log G_\beta(re_1)\)。轴向正转移谱的支撑能量至少为 \(1/\xi_\beta\)。取出 \(r-\lfloor r/2\rfloor\) 层的指数，再用温度单调性，得 \(G_\beta(re_1)\le e^{-r/(2\xi_\beta)}q(\lfloor r/2\rfloor)\)。MMS 及 (9) 给
\[
 \frac{\chi(\beta)}{\xi_\beta^2}
     \le C[\log(2+\xi_\beta)]^{-\varepsilon}\qquad(\xi_\beta\to\infty).
                                                                         \tag{11}
\]
具体地，\(\chi(\beta)\) 至多为 \(1+C\sum_{r\ge1}r^2e^{-r/(2\xi_\beta)}q(\lfloor r/2\rfloor)\)。在 \(r\le\sqrt{\xi_\beta}\) 用普通红外得到 \(O(\xi_\beta)\)。其余项乘以 \([\log(2+\xi_\beta)]^\varepsilon\) 后至多为 \(C\sum_{r\ge1}r e^{-r/(2\xi_\beta)}=O(\xi_\beta^2)\)。只用 (1) 第一项时，完全相同的空间、动量及热比较将各相应单对数幂上界改为双对数的严格小量。[原生转移质量与温度比较，式 (65)](../../critical-3d-ising-non-gaussian-tangent/work/ope-current.md)

相对尾和对结论的改进可用两个标量例分辨。仅知普通可和时，\(s_n=[\log(n+e)]^{-1/2}[\log\log(n+e^e)]^{-1}\) 非增，\(B_n\asymp n s_n\)，则 \(\sum s_n^3/B_n<\infty\)，但 \(s_n(\log n)^{1/2+\delta}\to\infty\) 对每个 \(\delta>0\) 成立。若要求相对尾和，对任意 \(0<\alpha<1\) 取 \(s_n=(1+n)^{-\alpha}\)、\(m_{2^n}=s_n^3/B_n\)，则 \(\sum_{k\ge n}m_{2^k}/s_n^2\to(1-\alpha)/(2\alpha)\)。这组数量仍有 \(D_{2^n}\asymp1/n\to0\)，且 \(s_n\) 按原半径只衰减一个对数幂。这些例子只校准级数推理。取得正的空间异常幂或尺度无关 Binder 缺口仍需额外的三维原模型输入。
