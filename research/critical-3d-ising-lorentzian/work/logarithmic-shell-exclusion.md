# 排除上端点的一段正对数修正

存在常数 \(\alpha_*>0\)，使三维最近邻临界无限自由态的轴向二点不能满足

\[
q(r)=r^{-3/2}\ell(r),\qquad
\ell(e^s)=s^\alpha L(s),\qquad 0\le\alpha<\alpha_*, \tag{1}
\]

其中 \(L\) 是正慢变函数。特别地，任何正的常数振幅乘 \(r^{-3/2}(\log r)^\alpha\) 的渐近式在这个区间都被排除。这里的结论包含缓慢发散的迭代对数。整个 \(p_*=3/2\) 分支和题面的非高斯子列问题仍未解决。

证明在同一真实整数尺度上比较厚壳清除和给定格点协方差的线性预测。内球按对数速度缩小。为避免要求离散协方差以指定速率趋于各向同性，检验量选为一个内、外支持对偶测试的**有限原格精度配对**，其中外侧测试保持固定。下面所有指数只是有限支付的一个取法。

## 有限强度的双线性误差

反设 (1) 成立。取 \(a_R=\chi_R^{-1}=b_R^2R^3\)，在 \(\ell^2(R^{-1}\mathbb Z^3,R^{-3})\) 中用 \(\langle\ ,\ \rangle_R\) 作内积。原体源读数为 \(b_R\sum_x w_x\sigma_x\)。其协方差算子 \(C_R\) 的格点矩阵为 \(a_R G(x-y)\)，Fourier 乘子为 \(\rho_R(k)=a_R\widehat G(k/R)\)。记精度为 \(Q=C_R^{-1}\)。给任意位于固定宏观立方体内的格点查询集 \(S\)，在 \(S\) 各点开速率 \(a_R\) 的原双真空清除时钟。以 \(\mathcal K_t(u,v)\) 记强度 \(t\) 时余图中两归一化体源的平均二点。精度岭估计算子为

\[
C_t=(Q+t\,{\bf1}_S)^{-1}
=C_R-C_R{\bf1}_S(t^{-1}+C_{R,SS})^{-1}{\bf1}_S C_R. \tag{2}
\]

全格零频用正质量极限理解，右端对于下述 \(\ell^1\cap\ell^\infty\) 体源都有有限二次型。

令 \(\|w\|_*=\|w\|_\infty+R^{-3}\sum_x|w_x|\)。取任意 \(b>\alpha\)、\(2b<\gamma\)，\(\gamma>0\) 为[对数树图](logarithmic-current-mixing.md)中的共同指数，记 \(e_R=R^{-1}+(\log(2+R))^{2b-\gamma}\)。对于 \(\|u\|_*,\|v\|_*\le B\)、\(B\ge1\)，有统一的

\[
|\mathcal K_t(u,v)-\langle u,C_tv\rangle_R|
\le C B^2(1+t)^7 e_R^{1/6}. \tag{3}
\]

给出定量推导。每个 \(R\) 先在有限自由盒做原清除，再耗尽。对非负源系数 \(w'=b_R w\)，在计数测度向量记号下令 \(K_s=a_R G_{H_s,SS}\)、\(f_s=\sqrt{a_R}(G_{H_s}w')|_S\)。原有限图漂移为 \(dK_s=-K_s^2 ds+d\mathsf M_s\)、\(df_s=-K_s f_sds+dN_s\)，且平均源方差损失为 \(\int_0^t E\|f_s\|_2^2 ds\)。对任意 \(0<\eta<1\)、\(\eta R\ge1\)，向量的平方跳跃预算为

\[
E[N]_t\le C t B^2\big(\eta^{5/4}+\eta^{-7/4}e_R\big).
\tag{4}
\]

这里 \([N]\) 为向量各坐标的总平方跳跃。在原末节的根平方预算中，对 \(|y-z|\le\eta R\) 用正源极小配对及 \(\|G*|w|\|_\infty\le CB\chi_R\)。由 (1) 的物理尺度慢变 Potter 界，\(a_R G(z)\le C R^{-3}(R/(1+|z|))^{7/4}\) 于固定倍数大盒内，所以该区行质量至多 \(C\eta^{5/4}\)。较远处取 \(G(y-z)\le C(a_R R^3)^{-1}\eta^{-7/4}\)，余下的是两枚 \(w\) 和两枚 \({\bf1}_S\) 的归一化负四点缺陷，由对数树图的移动源式 (6) 支付。还对 \(w={\bf1}_S\) 使用 (4)，记其向量为 \(f^p\)。取 \(\eta=e_R^{1/3}\)，统一的小量为 \(\mu=e_R^{5/12}\)。对带号源最后用极化及正负部。[原三维根平方预算，式 (2)–(5)](volume-mask-prediction.md) · [原有限图漂移与平方跳跃](https://github.com/TheorySwampland/ising-model/blob/18cfbfb38e5737cf6ed73278376a59634ab1a7a2/research/critical-3d-ising-conformal-limit-2/msg/plane-clearing-covariance-flow.md#quantitative-strength-window-2026-10-07)

定量稳定性只需多项式时间因子。上述 \(K_0\) 的三维卷积上盖的 \(\ell^{4/3}\) 范数至多 \(C R^{-3/4}\)，故 \(\|K_0^2\|_{2\to\infty}\le C R^{-3/2}\)。这里仍用计数测度，行和有共同常数上界。对 \(\|h\|_\infty\le D R^{-3/2}\) 的 \(S\) 上向量，取 \(v_s=(I+sK_0)^{-1}h\)。由 \(v_s=h-sK_0h+s^2K_0^2v_s\) 及 \(\|v_s\|_2\le C D\)，得 \(\|v_s\|_\infty\le CD(1+s)^2R^{-3/2}\)。写 \(\bar K_s=K_0(I+sK_0)^{-1}\)。对固定终点 \(s\)，令 \(Y_r=K_r(I+rK_0)v_s-K_0v_s\)，\(0\le r\le s\)。它的漂移是 \(-K_rY_r\)，而其噪声被测试在 \((1-r/s)v_s+(r/s)h\) 上。每次删点使 \(G_{H_r}\) 逐项不增，故噪声跳量范数至多 \(CD(1+s)^2\|\Delta f^p\|_2\)，这里使用 \(\sqrt{a_R}R^{-3/2}=b_R\)。平方能量恒等式与 \(K_r\succeq0\) 给

\[
E\|(K_s-\bar K_s)h\|_2^2\le C D^2 s(1+s)^4\mu .
\]

\(\bar f_s=(I+sK_0)^{-1}f_0\) 有相同的 \(\ell^\infty\) 界，因 \(\|f_0\|_\infty\le CB R^{-3/2}\)。\(f_s-\bar f_s\) 的漂移为 \(-K_s(f_s-\bar f_s)-(K_s-\bar K_s)\bar f_s\)，噪声为 \(dN_s\)。后一漂移项的均方至多 \(CB^2s(1+s)^8\mu\)。若 \(Y=\sup_{s\le t}(E\|f_s-\bar f_s\|_2^2)^{1/2}\)，平方能量不等式给 \(Y^2\le C YB\sqrt\mu\int_0^t s^{1/2}(1+s)^4ds + CtB^2\mu\)。于是 \(Y\le C B(1+t)^6\sqrt\mu\)。两份源向量 \(f_s,\bar f_s\) 的 \(\ell^2\) 范数至多 \(CB\)，前者用正性和初始势上界，后者用预解收缩。积分两者平方范数的差别给 \(CB^2(1+t)^7 e_R^{5/24}\)，从而给 (3)。原四点缺陷在固定 \(R\) 的外盒耗尽后支付。无限支撑 \(\ell^1\) 源先截断，固定 \(R,t\) 后由共同源方差界移去截断。这一推导对查询集的内边界形状没有参数依赖。

## 真实厚壳对内外源的全部交叉项

内盒 \(I=Q_{\lfloor\delta R\rfloor}\)、查询壳 \(S=Q_R\setminus I\)、外部 \(O=\mathbb Z^3\setminus Q_R\)。设 \(\delta=(\log(2+R))^{-2b}\)。在 \(n=\lfloor R/2\rfloor\) 的六面折叠域选取停止核。总出口期望至多 \(Cq(cR)(\chi_{CR}+RJ_{CR})\le C(\log(2+R))^{2b}\)，\(J_r=\sum_{k\le r}(1+k)q(k)\)。返回内核所需的全部短跳期望至多

\[
C q(cR)\chi_{2\delta R+2}
\le C(\log(2+R))^{2b}(\delta+R^{-1})^{5/4}=o(1).
\]

根未保留概率也趋零。因此可选确定域，使短跳费用至多 \(1/2\)、总出口至多 \(C(\log(2+R))^{2b}\)。对于任一支撑在 \(I\) 的非负源 \(u\)，每张删点余图上有同一停止壳源 \(g\)，\(\|g\|_\infty\le C(\log(2+R))^{2b}\|u\|_\infty\)。几何允许 \(v\) 支撑在整个 \(O\)。源方差 \(V(b_Rv)\le C\|v\|_*^2\) 由势的一致上界支付。壳源自身的清除方差至多 \(\|b_Rg\|_{\ell^2}^2/(ta_R)\)，所以对于任意带号源（按正负部分开），

\[
|\mathcal K_t(u,v)|\le
C\,\|u\|_*\|v\|_*\,(\log(2+R))^{2b} t^{-1/2}
\qquad(\operatorname{supp}u\subset I,\ \operatorname{supp}v\subset O).
\tag{5}
\]

内源无须在固定宏观形状上有正下界。这一步对未除以初始交叉协方差的真实余图二点工作。[折叠逐键费用及壳源方差](stopped-shell-contact.md) · [单尺度预算式 (4)](marginal-shell-scale.md)

## 有统一源费用的原格精度证人

(1) 与正质量表示使任何当前归一化的协方差聚点均为 \(c|z|^{-3/2}\)，其中 \(c>0\) 由单位立方体质量固定。理由是原点外的局部一致核聚点径向，慢变的轴向比给该幂函数，\(a_R\chi_{\eta R}\le C\eta^{5/4}\) 排除接触。坐标谱比值及原格紧性于是给 Brillouin 区 \(\mathcal B_R=[-\pi R,\pi R]^3\) 上的精度乘子

\[
Q_R(k)=\rho_R(k)^{-1}\le C\prod_i(1+k_i^2),\qquad
Q_R(k)\longrightarrow c'|k|^{3/2}
\]

在坐标面以外的固定紧集上局部一致，\(c'>0\)。对固定另两坐标，\(\rho_R\) 关于 \(s=2R^2(1-\cos(k_i/R))\) 是非零 Stieltjes 函数，含允许的常数接触项。因此其倒数 \(F(s)\) 为完全 Bernstein 函数，正测度表示给 \(|F'(s)|\le F(s)/s,\ |F''(s)|\le2F(s)/s^2\)。合成 \(s(k_i)\) 得对几乎所有纤维及 \(k_i\ne0\)

\[
|\partial_{k_i}^j Q_R(k)|\le C_j Q_R(k)|k_i|^{-j},\qquad j=1,2 .
\tag{6}
\]

三个轴只需分别的纯导数。[原格坐标谱、逆谱上界与一致收敛](microscopic-shell-prediction.md) · [Stieltjes 倒数的正测度表示](positive-shell-jump.md)

取 \(D_R=\prod_{i=1}^3[R(\tau_{e_i}-1)]^3\)，其中 \(\tau_{e_i}\) 在格点只移一个格距。取实 \(C_c^\infty\) 单位质量测试 \(\phi\) 支撑在原点附近的小立方，以及支撑在固定外区 \(|z|_\infty>2\) 的实光滑测试 \(\psi\)。令

\[
f=D_R[\delta^{-3}\phi(x/(\delta R))],\qquad
g=D_R[\psi(x/R)] .
\]

对于充分大 \(R\)，\(f,g\) 分别支撑在 \(I,O\)。存在固定整数 \(K\ge1\) 使

\[
\|Qf\|_*+\|Qg\|_*\le C\delta^{-K},\qquad
|\langle f,Qg\rangle_R|\ge c_0>0 . \tag{7}
\]

先看范数。格点 Fourier 变换取 \(R^{-3}\sum_x h_xe^{-ik\cdot x/R}\)。每个轴的差分乘子 \(R(e^{ik_i/R}-1)\) 在零坐标有一阶零点，其绝对值至多 \(|k_i|\)。采样原光滑测试的 Fourier 变换是连续 Fourier 的周期求和。对固定有限个导数和任意固定衰减阶，其半范数至多 \(C\delta^{-K'}\)，因为 \(\delta R\to\infty\)。由 (6)，乘有三个该轴差分因子的 \(Q_R\widehat f\) 及其前两阶纯导数，在每个坐标零面连续拼接到所需的弱导数，零面上不会出现跳跃分布。更具体地，乘积及其一阶导数在该轴趋零，二阶导数可积；剩余频率增长由精度多项式上界和光滑测试快速衰减支付。格点环面的外边界周期拼接。故 \(Q_R\widehat f\) 的 \(L^1,L^2\) 范数及三项纯二阶导数的 \(L^2\) 范数都至多 \(C\delta^{-K}\)。Fourier 反演给目标 \(\ell^\infty\) 界，Plancherel 与 Cauchy–Schwarz 用格胞权 \((1+|x/R|^2)^{-2}\) 的有界总质量给 \(\|Qf\|_{1,R}\)；对 \(g\) 甚至可取 \(\delta=1\)。

为看配对，可取 \(\nu=(3,3,3)\)。\(\widehat f\) 在固定频率趋于 \((ik)^\nu\)（差分约定的符号不影响结论），且全区绝对值至多 \(C(1+|k|)^9\)，因为采样近似恒等元的绝对格胞质量有共同上界。\(\widehat g\) 有一致的任意次快速衰减。支配收敛给极限配对为 \(c'\int |k|^{3/2}\prod_i k_i^6\widehat\psi(k)\,dk/(2\pi)^3\)，至多相差固定符号。该齐次乘子不是多项式，逆 Fourier 分布在零点外非零。由齐次性，在 \(|z|_\infty>2\) 有非零配对，可预先选择这样的 \(\psi\)。这给 (7) 的固定下界，整个步骤没有用核收敛速度。

## 精度配对与矛盾

因 \(f,g\) 在 \(S\) 为零，\(C_tQf=f,\ C_tQg=g\) 在测试配对意义成立，直接把它们代入 (2) 即可。令 \(h_I={\bf1}_I h\) 等表示物理格点截断。将 \(\langle f,(Qg)_I\rangle_R\) 减去 \(\langle g,(Qf)_I\rangle_R=0\)，并在两项分别代入前述恒等式。内盒与内盒的两项由对称性恰好抵消，得

\[
\langle f,Qg\rangle_R
=\langle (Qg)_I,C_t (Qf)_{S\cup O}\rangle_R
-\langle (Qf)_I,C_t (Qg)_{S\cup O}\rangle_R . \tag{8}
\]

所有截断源均满足 (7) 的 \(*\) 预算。对于内盒与壳的两项，\(C_t\preceq C_R\)、\((C_t)_{SS}\preceq t^{-1}I\) 及 Cauchy–Schwarz 给 \(C\delta^{-2K}t^{-1/2}\)。涉及 \(O\) 的两项先用实际有限强度逼近 (3)，再用原格停止核筛分 (5)。所以

\[
|\langle f,Qg\rangle_R|\le C\delta^{-2K}
\left[(1+(\log(2+R))^{2b})t^{-1/2}
                   +(1+t)^7 e_R^{1/6}\right]. \tag{9}
\]

取 \(D=16(K+1)\)、\(t=(\log(2+R))^{Db}\)。右端第一项的对数幂次至多 \(4Kb+2b-Db/2<0\)。第二项的幂次至多 \((4K+7D)b+(2b-\gamma)/6\)。可固定

\[
\alpha_*=\min\left\{\frac12,\frac{\gamma}{12(4K+7D+1)}\right\}>0 .
\]

对于 (1) 的 \(\alpha<\alpha_*\)，选 \(\alpha<b<\alpha_*\)，(9) 遂趋零，与 (7) 矛盾。所用每个时钟终点对每个 \(R\) 均为有限确定值，有限自由盒先耗尽，然后才取尺度极限。结论未给实际临界对数修正的值，也未排除 \(L\) 在对数坐标不规则变化或更大正对数幂的情形。
