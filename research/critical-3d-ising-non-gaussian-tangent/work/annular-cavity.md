# 外移空腔与权重障碍

**结论。** 可以把普通加号盒边界外移，并在明确的正密度尺度集上使用 \(u_{2R}\) 或 \(u_{3R}\) 检验。对原来的 \(B_{2R}\) 空腔，即使同时优化非负内源和任意有限非负外源，也不能在 \(u_{3R}\to\infty\) 的尺度上挽救 MR4 给出的证书。两个结论都不证明 Binder 本身消失或不消失。

## 外移空腔的好尺度

沿用 [AV4–AV14](../../critical-3d-ising-conformal-limit-phase-2-session-4/work/annular-variance.md#3-a-finite-annulus-and-an-exact-covariance-sum)，取偶数网格倍数 \(k\)、\(K=k+3\) 和平铺 \(A_d=B_R+(2R+1)d\)。固定整数 \(1\le L<K-1\)，令 \(G_R^{[L]}\) 为偏移 \(L<\|d\|_\infty\le K-1\) 的瓦片之和，\(C_R^{[L]}=\operatorname{Cov}(S_R,G_R^{[L]})\)。被省略的中心瓦片并为 \(B_{(2L+1)R+L}\)。重复 AV9 的差偏移计数，只把 27 个中心项改成 \((2L+1)^3\) 个中心项：
\[
V_{R'}\le K^3((2L+1)^3V_R+C_R^{[L]}),\qquad V_{R'}\le K^6V_R
\]
当 \(kR\le R'\le kR+k\) 时成立。设 \(a=\log((2L+1)^3+1)\)、\(b=3\log K\)、\(\lambda=(13/3)\log k-3\log K\)。原 AV14 沿用：前 \(N\) 个索引中 \(C_R^{[L]}>V_R\) 的数量至少为
\[
\frac{\lambda-a}{b-a}N-\frac{D_0}{b-a},
\qquad D_0=\log\bigl(V_{R_0}/(c_v R_0^{13/3})\bigr),
\]
若 \(\lambda>a\)。这来自把每步的 \(\log(V_{R'}/(K^3V_R))\) 分别用 \(a\) 或 \(b\) 上界。

- \(k=64,L=2\)：下密度超过 \(0.07347\)，环带在 \(B_{5R+2}\) 之外，故可用普通 \(B_{4R}\) 加号盒，外源不触碰其外邻层。
- \(k=128,L=3\)：下密度超过 \(0.06365\)，环带在 \(B_{7R+3}\) 之外，故可用 \(B_{6R}\) 加号盒。

在两种情形，\(E_{B_{2LR},+}S_R\le E_{B_{2LR},+}S_{LR}=u_{LR}\sqrt{V_{LR}}\)。固定倍数平铺给 \(V_{LR}\lesssim_L V_R\)。所以 [MR4–MR5](../../critical-3d-ising-conformal-limit-phase-2-session-4/work/mixed-source-response.md) 与 AV17–AV19 在相应好尺度上给 \(B_R(\varphi)\gtrsim u_{LR}^{-2}\)，抹平可取一个覆盖固定外环带的光滑函数。只需同一批好尺度上的有界子列；不存在把一批尺度的好协方差和另一批尺度的有界比值拼起来的推论。

若要更大的固定 \(L\)，可取足够大的偶数 \(k\)。也可用 [sliding-scale infrared bound](https://arxiv.org/html/1912.07973v4#S5.SS3) 与 MMS 推出的 \(V_{R'}/V_R\le C(R'/R)^5\) 取代 \(K^6\)：该定理直接给 \(\chi_{R'}\lesssim (R'/R)^2\chi_R\)，再用 \(V_R\asymp R^3\chi_R\)。于是 \(b=2\log k+O(1)\)，在固定 \(L\)、大 \(k\) 时，上述密度证书趋于 \(2/3\)。这不替换前两个无隐藏常数的数值。

## 同时优化内外源也不能挽救原证书

保持原 \(B_{2R}\) 加号盒。令 \(F=\sum_{x\in B_R}f_x\sigma_x\)、\(G=\sum_{y\notin B_{2R}}h_y\sigma_y\) 非零，\(f,h\ge0\)。两个权重均可随尺度变化；只要求有限支撑，不限定外源半径。记
\[
r=\frac{\operatorname{Cov}(F,G)}{\sqrt{\operatorname{Var}F\operatorname{Var}G}},
\quad u(F)=\frac{E_{B_{2R},+}F}{\sqrt{\operatorname{Var}F}},
\quad q=\frac{\sum f_x}{\sqrt{\operatorname{Var}F}} .
\]
令 \(G_{\rm spin}(z)=\mu(\sigma_0\sigma_z)\)。对 \(j\ge1\)，将外源按 \(2^jR<\|y\|_\infty\le2^{j+1}R\) 分壳，记每壳的权重和为 \(b_j\)，以及 \(d_j=2^{j-1}R,\ g_j=G_{\rm spin}(d_je_1)\)。由 [MMS 比较](https://arxiv.org/html/1912.07973v4#S5.SS1)，内外点在第 \(j\) 壳的关联至多 \(g_j\)。每壳可用绝对常数个互不相交的格盒覆盖，使各小盒的 \(\ell^1\) 直径不超过 \(d_j\)（用边长 \(\lfloor d_j/3\rfloor+1\) 平铺，再取与壳的交）。小盒内两点关联至少 \(g_j\)。保留同盒项，再按壳对质量用 Cauchy–Schwarz，给出
\[
\operatorname{Cov}(F,G)\le\|f\|_1\sum_j g_j b_j,\qquad
\operatorname{Var}G\gtrsim\sum_j g_j b_j^2,\qquad
r\lesssim q\sqrt{\sum_j g_j}.
\]
最后一步是加权 Cauchy–Schwarz。由 MMS，在 \(\ell^1\) 半径 \(d_j\) 内至少 \(c d_j^3\) 个点的关联不小于 \(g_j\)，所以 \(g_j\lesssim\chi_{d_j}/d_j^3\)。用 (5.24)，
\[
\sum_{j\ge1}g_j\lesssim\frac{\chi_R}{R^2}\sum_{j\ge1}\frac1{d_j}
\lesssim\frac{\chi_R}{R^3}\asymp\frac{V_R}{|B_R|^2}.
\]
这一步用到目标模型的点态比较与跨尺度红外界。
另一方面 \(B_{2R}\subset x+B_{3R}\)，故 \(u(F)\ge q m_{3R}\)，其中 \(m_s=E_{B_s,+}\sigma_0\)。对归一化为单位方差的 \(F,G\)，MR4 右端满足
\[
\frac32\,\frac{r^3}{u(F)^2}\le C\frac{V_R}{|B_R|^2m_{3R}^2}\le \frac{C'}{u_{3R}^{\,2}}.
\]
第一步用 \(r\le 1\)；第二步用 \(u_{3R}\le |B_{3R}|m_{3R}/\sqrt{V_{3R}}\)（对 \(x\in B_{3R}\)，\(x+B_{3R}\subset B_{6R}\)）和 \(V_{3R}\ge V_R\)。若 \(u_{3R}\) 沿某尺度集发散，则在原空腔上，即便同时优化两端非负权重，也得不到该表达式的正下限。此结论不控制真正的四阶累积量、进入 \(B_{2R}\) 的外源或有符号权重。MR5 也不能靠重新平衡两源幅度避开它：对单位方差 \(X,Y\)，令 \(F=aX,G=bY\)，\(a,b>0\)，则 MR5 除以 \(\operatorname{Var}(F+G)^2\) 的下界表达式恰为
\[
6\,\frac{a b^3}{(a^2+b^2+2ab r)^2}\,\frac{r^3}{u(X)^2}
\le C\frac{r^3}{u(X)^2}.
\]
分式一致有界，因为 \(r\ge 0\) 且 \(ab^3/(a^2+b^2)^2\le 3\sqrt3/16\)。用系数逐点支配 \(F+G\) 的非负抹平替代它，证书的方差分母只会增大。

同一组 \(k=128,L=3\) 好尺度上，若 \(u_{3R}\) 有界于一子列，就用外移空腔；若没有这样的子列，原空腔的上述双端权重优化不能奏效。它提供路线取舍，不是已证哪一种情况发生。

## 原二进网格的密度判据

固定通常的圆整网格 \(r_j=\lfloor 2^{j+j_0}/3\rfloor\)。若存在常数 \(U\)，使集合
\(\mathcal A=\{j:u_{r_j}\le U\}\) 的上密度超过 \(1/3\)，则已经足以交付非高斯子列；不必预先让 \(\mathcal A\) 与某个指定的好环带子网格对齐。

证明：取大的整数 \(m\)，在模 \(m\) 的各剩余类上切出子网格，步长倍数 \(k=2^m\)。圆整只产生 \(k r_j\le r_{j+m}\le k r_j+k\) 的允许误差。取 \(L=1\)，由上面的 sliding-scale 版本，每个剩余类有同一个好尺度下密度 \(\theta_m\to2/3\)。设原集合上密度为 \(\delta>1/3\)。选 \(\epsilon>0\) 使 \(\delta+2/3-2\epsilon>1\)，再取 \(m\) 使 \(\theta_m\ge2/3-\epsilon\)。在达到 \(\delta-\epsilon\) 的任意大前缀中，至少一个剩余类的密度不低于这个数；取无限子序列固定该剩余类。于是两集合在该类上的交集有正的上密度，AV19 适用。

更一般地，若后来能证明 \(\chi_R\ge c R^\gamma\)（\(0<\gamma\le2\)），将密度证明中的 \(13/3\) 改成 \(3+\gamma\)，可把门槛 \(1/3\) 改为 \(1-\gamma/2\)。本段没有证明 \(\mathcal A\) 有正密度；它只减少上界估计所需的尺度覆盖量，且不把两个任意正密度集合误当成必相交。
