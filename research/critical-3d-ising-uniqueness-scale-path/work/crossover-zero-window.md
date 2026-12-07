# 有限磁压交叉中的原场零点窗口

取[有限磁压交叉](magnetic-crossover.md)中的内尺度切线 \(\nu\)。其单位均匀磁场的体积压力 \(P_\nu(1)<\infty\)，二点谱在质量零处有正原子，因而原窗归一的远红外场趋于无质量高斯自由场。固定一个非零、非负、紧支光滑源 \(g\)，或一枚单位立方指标。写
\[
 M_s=X_\nu(g(\cdot/s)),\quad V_s=E M_s^2,\quad Z_s=M_s/\sqrt{V_s},
 \quad d_s=-\kappa_4(Z_s),\quad s\ge1 .
\]
这里 \(V_s\asymp_g s^5\)，且 \(d_s\to0\)。下列估计在**同一个**放大源上限制趋近高斯的速率：
\[
 d_s\ge c/s,\qquad
   (-1)^{m-1}\kappa_{2m}(Z_s)\ge c_m s^{1-m}\quad (m=2,3,\ldots) .    \tag{1}
\]
它们对所有充分大的 \(s\) 成立。除第一条的四阶读数，还有一整批同时可读的正虚 Lee–Yang 零点。记 \(i\alpha_{j,s}\) 为窗分布矩母函数的正虚零点，\(\alpha_{j,s}>0\) 按重数计，\(w_{j,s}=2/\alpha_{j,s}^2\) 为其在归一方差中的份额。对每个固定 \(0<\epsilon<1/2\)，有常数 \(a_\epsilon,A_\epsilon>0\)，使
\[
 \sum_{\;a_\epsilon/\sqrt{d_s}\le\alpha_{j,s}\le A_\epsilon\sqrt s}
                     w_{j,s}\ge1-\epsilon,\qquad
 \frac{c_\epsilon}{d_s}\le
 \#\{j:a_\epsilon/\sqrt{d_s}\le\alpha_{j,s}\le A_\epsilon\sqrt s\}
                   \le C_\epsilon s .                                \tag{2}
\]
尤其第一枚正零点虽然必须逃向无穷远，却至多在 \(O(\sqrt s)\) 的距离。零点承载的方差大部也须在这个窗口内，可能有少数更早的零点。这里计窗磁化分布的整函数零点，不需要均匀热力学零点密度。结论直接传到一次[原格强源记录](magnetic-crossover.md)的整段中间尺度，见下节。该稿的有限范围反泡图估计与本篇 (1)–(2) 的证明相互独立。

## 从体积压力给零点方差定价

对原正源及其场律极限，Lee–Yang–Hadamard 乘积在方差归一后给
\[
 \log E e^{tZ}=\tfrac12 a t^2+\sum_j\log(1+t^2/\alpha_j^2),\qquad
             a+\sum_j w_j=1,\qquad a\ge0,\quad w_j=2/\alpha_j^2 .
\]
有限零点亦可。标准正态对应空的零点集。极限中的 \(a\) 是整函数的二次指数系数，不需要把它解释成独立可拆的随机场。[原窗正源及切线的整函数乘积](magnetic-zero.md) · [窗缺口的全源传播](window-defect-propagation.md)

置 \(W(A)=a+\sum_{\alpha_j\ge A}w_j\)。由于 \(\log(1+u)/u\ge\log2\) 于 \(0\le u\le1\)，任意 \(A>0\) 有
\[
 W(A)\le\frac{2}{\log2}\,\frac{\log E e^{A Z}}{A^2}.                \tag{3}
\]
将 \(g(\cdot/s)\) 用边长 \(O_g(s)\) 的正盒指标乘 \(\|g\|_\infty\) 盖住，利用原态传来的正源单调性、以及有限分支的 \(P_\nu(h)<\infty\)（各固定 \(h>0\)），可得
\(\log E e^{h M_s}\le C_g P_\nu(h\|g\|_\infty)s^3\)。
凸性且原点值为零，故对 \(0<A\le h\sqrt{V_s}\) 有
\[
 W_s(A)\le C_g\frac{P_\nu(h\|g\|_\infty)}h
                      \frac{s^3}{A\sqrt{V_s}} .                     \tag{4}
\]
固定 \(h=1\)，可读为 \(W_s(A)\le C\sqrt{s}/A\) 至 \(A=\sqrt{V_s}\asymp s^{5/2}\)；特别 \(a_s\le C/s^2\)。取 \(A=A_\epsilon\sqrt s\)，再令 \(s\) 充分大以保证 \(A\le\sqrt{V_s}\)，则 \(W_s(A)\le\epsilon/2\)。这是方差的大部分不能藏入远端零点的上界。

第 \(2m\) 阶导数给出
\[
 (-1)^{m-1}\kappa_{2m}(Z_s)
             =\frac{(2m)!}{m\,2^m}\sum_j w_{j,s}^{\,m}
                        \quad (m\ge2);
 \qquad   d_s=3\sum_j w_{j,s}^2.                                    \tag{5}
\]
上段保留的每份 \(w_{j,s}\) 至少为 \(2/(A_\epsilon^2s)\)，所以取固定 \(\epsilon\) 即得 (1)。另一端，对 \(\alpha_j<a_\epsilon/\sqrt{d_s}\)，其方差权重大于 \(2d_s/a_\epsilon^2\)，其总和至多 \(a_\epsilon^2\sum w_j^2/(2d_s)=a_\epsilon^2/6\)。取 \(a_\epsilon\) 足够小即得到 (2) 的质量界。窗口内每份权重介于 \(2/(A_\epsilon^2s)\) 与 \(2d_s/a_\epsilon^2\)，给出计数的两边。另由 \(3w_{1,s}^2\le d_s\to0\)，第一零点确实趋于无穷。若有一段中间尺度的实测高斯趋近比 (1) 更快，就排除了满足这些压力条件且保持正质量零原子的交叉。

(4) 还记录了零场磁化的影响。若在这条切线上 \(P_\nu'(0+)=0\)，先取任意固定很小的 \(h>0\)，再送 \(s\to\infty\)。对于固定 \(\epsilon\)，(2) 中承载 \(1-\epsilon\) 方差所需的上端可以取为 \(o(\sqrt s)\)：对每个固定小系数选择 \(P_\nu(h\|g\|_\infty)/h\) 更小，再作对角化。这时 \(s d_s\to\infty\)，且每个 \(m\ge2\) 的 \(s^{m-1}(-1)^{m-1}\kappa_{2m}(Z_s)\to\infty\)，由相同方差量落在 \(\alpha_j=o(\sqrt s)\) 内及 (5) 得到。该附加分支没有预设有限磁压本身保证在零场可微。

## 同一次原格强源记录的所有中间尺度

设某固定非零非负紧支 \(f\) 在 \(R_i,t_i\to\infty\) 满足
\[
 \log E e^{t_i X_{R_i}(f)}\le C t_i^{6/5},\qquad
 L_i=t_i^{2/5},\quad r_i=R_i/L_i\to\infty .
\]
取内窗归一 \(b_{r_i}\)。既有交叉定理在这一真实区间给
\(t_i b_{R_i}/b_{r_i}\asymp1\) 和 \(H_{s r_i}/H_{r_i}\asymp s^2\)，对 \(1\le s\le L_i\) 使用同一常数。给定上面的 \(g\)，可取固定 \(\delta_f>0\)（亦可依赖 \(g\) 的支撑）及 \(h_0>0\)，使对**所有** \(1\le s\le\delta_f L_i\)，有
\[
 M_{i,s}=b_{r_i}\sum_x g(x/(s r_i))\sigma_x,\qquad
 \log E e^{h_0 M_{i,s}}\le C_f s^3,\qquad E M_{i,s}^2\asymp_g s^5.    \tag{6}
\]
确实，在 \(f\) 有正平台的外尺度子盒内，同时可容纳至少 \(c(L_i/s)^3\) 个相互不交的 \(g\) 支撑格点平移。小的 \(h_0\) 使这些源的和逐点受已付的外源支配。正源单调性、平移不变及盒间 FKG 给出 (6) 的压力界，格点计数误差在 \(r_i\to\infty\) 时对该范围一致。方差的上下界由 \(g\) 的正平台、紧支集、固定倍率比较及 \(H_{s r_i}/H_{r_i}\asymp s^2\) 得到。把 \(g\) 换成固定立方指标也成立。

于是将 (3)–(5) 原样用于 \(Z_{i,s}=M_{i,s}/\sqrt{E M_{i,s}^2}\)，得到 (1)–(2) 及 (4) 的 \(h=h_0\) 版本，其常数与 \(i,s\) 无关，只要求 \(s_\epsilon\le s\le\delta_f L_i\)。特别，若在任一候选记录的区间内存在 \(s_i\to\infty,\ s_i\le\delta_f L_i\)，使同窗实测 \(s_i d_{i,s_i}\to0\)，这批外尺度记录不可能满足该强源上界。对最外点直接用 \(g=f\)，\(Z=X_{R_i}(f)/\sqrt{E X_{R_i}(f)^2}\)，在强度 \(t_i\sqrt{E X_{R_i}(f)^2}\asymp L_i^{5/2}\) 已付 \(O(L_i^3)\)；相同结论取 \(s=L_i\) 成立。因此记录本身还必须有
\[
       d_{i,\mathrm{out}}\ge c L_i^{-1}=c t_i^{-2/5}.
\]
若由六次尾记录 \(\Pr(X_{R_i}(f)>T_i)\le e^{-cT_i^6}\) 启动，原强度转换给 \(L_i\asymp T_i^2\)，上式即 \(d_{i,\mathrm{out}}\ge c'/T_i^2\)。这些是原有限格距上的必要条件，没有假设该记录实际存在。

## 加入反泡图后的两侧尺度限制

另采用[原球平方和与 Coulomb 损失 (1)](bubble-coulomb-loss.md)和[反泡图四点下界 (7)](participation-ratio.md)。在上述真实记录上写 \(r=r_i,L=L_i\)，\(c_u=H_u^2/(\omega u^3B_u)\)。其全部 \(1\le s\le L\) 满足
\[
              B_{sr}\asymp B_r,\qquad c_{sr}\asymp s\,c_r.            \tag{7}
\]
事实上 \(H_{sr}\asymp s^2 H_r\) 与两起点界
\(H_{sr}B_{sr}^\theta/(sr)^2\le(1+O(r^{-1/3}))H_r B_r^\theta/r^2\)
一起给 \(B_{sr}\le C B_r\)，相反方向由单调性。代入参与比即得第二式。反泡图界对固定非负正平台窗给 \(d_{i,s}\ge c_g c_{sr}\)。合并 (1) 的原格版本得到
\[
        d_{i,s}\ge c_g\max(s^{-1},s c_r)\ge c_g\sqrt{c_r},
           \qquad s_0\le s\le\delta_f L .                            \tag{8}
\]
最外点取 \(g=f,s=L\) 也成立。于是若在这段交叉区间实测 \(d_{i,s}\le\varepsilon\)，该尺度必须满足 \(c/\varepsilon\le s\le C\varepsilon/c_r\)。一个限制来自内尺度的有限正磁压力，另一个来自原重叠泡图及临界四点。因此两者可以在同一个原场窗上相加到常数倍，并约束可能出现的近高斯区间。这一节继承所引反泡图与原格 Yukawa 展开的研究地位。
