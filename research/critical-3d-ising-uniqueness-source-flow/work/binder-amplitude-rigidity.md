# 一个固定窗的四阶响应迫使体场趋于 Coulomb 极限

令 \(A_R=\chi_R/R^{3/2}\)，使用方差为一的题面固定非负非零光滑参考窗 \(g\)，记 \(d_R=3-E X_{1/R}(g)^4\)。在最近邻三维临界无限自由态，存在固定 \(N<\infty\)，使任一整数原宽序列都满足
\[
         (2+A_R)^N d_R\longrightarrow0\quad\Longrightarrow\quad
         X_{1/R}\Longrightarrow\text{题面归一化的无质量 GFF}.            \tag{1}
\]
收敛保留每组固定光滑窗的全部混合矩。特别地，在趋于任何非 Coulomb 协方差的序列上，\(\liminf_R(2+A_R)^N d_R>0\)。对固定实磁强 \(h\ne0\)，同一下盖适用于 \(h^2/2-\log E\exp(hX_{1/R}(g))\)，常数可依 \(h\)。以下证明采用本单元的滑动下指数、壳清除耗散以及原格精度证人。用于 (1) 的四点小量直接取自该窗的原格四阶响应。[平面分离的滑动下界](separator-scale-rigidity.md) · [有限实磁强的 Lee–Yang 两侧比较](recurrent-interacting-field.md)

## 一枚正窗支付移动源

记有限零场自由图的正四线性型为 \(W(f_1,f_2,f_3,f_4)=-\kappa_4(\sum f_{1x}\sigma_x,\ldots,\sum f_{4x}\sigma_x)\)。其格点系数非负。Ding–Song–Sun 的原协方差比较 \(C_{tw}(i,j)\le C_0(i,j)\) 对任意带号 \(w\) 成立；在零场对 \(t\) 求二阶导数，得 \(W(e_i,e_j,w,w)\ge0\)。所以固定任意非负源 \(c,d\) 时，\(W(\cdot,\cdot,c,d)\) 为正半定双线性型。对非负 \(f_i\) 得到
\[
 W(f_1,f_2,f_3,f_4)
   \le \prod_{i=1}^4 W(f_i,f_i,f_i,f_i)^{1/4}.                          \tag{2}
\]
先分别对前两槽和后两槽用 Cauchy–Schwarz，右边为四个 \(W(f_i,f_i,f_j,f_j)\) 的四次根之积，\(i\in\{1,2\},j\in\{3,4\}\)。再对固定 \(u,v\ge0\) 的 \(w_k=W(u^{4-k},v^k)\) 应用同一不等式，获 \(w_k^2\le w_{k-1}w_{k+1}\) 于 \(1\le k\le3\)，故 \(w_2\le\sqrt{w_0 w_4}\)。零值由连续性处理。有限支撑下先耗尽自由盒，再用格点核的正性。 [Ding–Song–Sun，定理 1.1 及协方差比较](https://arxiv.org/abs/2107.09243) · [本单元的四槽 Hölder，式 (3)](scale-averaged-fourth-response.md)

用边长 \(\lfloor\rho R\rfloor\) 的不交格盒 \(T_j\) 铺满全格。固定 \(\rho>0\) 足够小，使每盒可由 \(g(\cdot/R)\) 的一个格点平移以共同正平台支配。令 \(\|w\|_{\rm box}=\sum_j\sup_{x\in T_j}|w_x|\)，这范数上盖 \(\|w\|_*=\|w\|_\infty+R^{-3}\|w\|_1\) 至常数。任意带号可动源按这些格盒分解，逐项用绝对值、(2)、平移不变性，得到
\[
 |\kappa_4(X_R(w_1),\ldots,X_R(w_4))|
       \le C_g d_R\prod_i\|w_i\|_{\rm box}.                             \tag{3}
\]
这里 \(X_R(w)=b_R\sum w_x\sigma_x\)，改用 \(b_R=(R^3\chi_R)^{-1/2}\) 仅改变一致常数。还有 \(d_R\ge c_g R^{-3}\)。确实 \(-U_4(x,x,y,z)=2G(x-y)G(x-z)\)，在 \(g\) 的正平台内取 \(\asymp R^3\) 个内点 \(x\)，\(y,z\) 在其小固定相对半径盒内各收 \(\gtrsim\chi_R\) 的质量。其余格点四元组皆同号。于是若 (1) 的前提成立且 \(N\ge24\)，最终有 \(U=2+A_R<R^{1/8}\)。本单元已得 \(A_R\to\infty\)。

## 有可加格盒上界的精度源

沿上述记录取 \(\delta=U^{-4}\)，故 \(\delta R\to\infty\)。反设某个协方差聚点的逆谱 \(P(|k|^2)\) 非仿射。选固定紧支撑外测试及宽 \(\delta\) 的内近似单位元；把原证人的三轴差分阶数从三提高至五，记两测试的差分为 \(g_{\rm out},f\)。以 \(Q\) 表示原格归一协方差的逆算子。则
\[
 |\langle f,Qg_{\rm out}\rangle_R|\ge c_0>0,\qquad
 |Qf(x)|+|Qg_{\rm out}(x)|
       \le C\delta^{-K}(1+|x|_\infty/R)^{-4}.                           \tag{4}
\]
\(K\) 是固定有限阶数，与具体聚点无关。验证第二式时，在动量环面各轴分别作四次分部积分。正质量表示给单轴纯导数 \(|\partial_{k_i}^j Q_R(k)|\le C_j Q_R(k)|k_i|^{-j}\) 于 \(1\le j\le4\)；这是对完全 Bernstein 表示逐阶微分后，与 \(2R^2(1-\cos(k_i/R))\) 的导数复合的直接估计。每轴五个差分零点使乘积至三阶导数跨坐标零面取相同零值，第四阶为可积弱导数。结合 \(Q_R(k)\le C\prod_i(1+k_i^2)\) 及采样测试的快速衰减，各项 \(L^1\) 范数至多 \(C\delta^{-K}\)。零阶反演与沿最大的坐标四次分部积分即给 (4)。第一式沿用非仿射乘子的整除论证，改用 \(\prod_i k_i^{10}P(|k|^2)\)；若为多项式，则 \(P(|k|^2)\) 是径向至多二次多项式，与假设冲突。取支撑于原点外且配对非零的一个固定测试，通过支配收敛传到同一格宽。于是 \(Qf,Qg_{\rm out}\) 及其任意空间限制都有 \(\|\cdot\|_{\rm box}\le C\delta^{-K}\)，因为三维的 \((1+|j|)^{-4}\) 可和。[原格乘子、精度源及对偶恒等式](../../critical-3d-ising-lorentzian/work/logarithmic-shell-exclusion.md) · [一般非仿射乘子的证人](../../critical-3d-ising-lorentzian/work/bubble-growth-window.md)

在[当前振幅的壳估计 (5)](all-scale-marginal-amplitude.md)中，对 \(\|w\|_{\rm box}\le D\) 取 \(e_R=C_g d_R\)。有限强度耗散只调用初始确定源（以及有界壳的指示源）的四阶估计与势上界；(3) 支付全部这些四阶项。分割距离 \(\varepsilon R\) 取 \(\varepsilon=(C_g d_R)^{1/3}\)，由上述 \(d_R\ge c_gR^{-3}\) 可使 \(\varepsilon R\ge1\)。选 \(1<s<\min(p_-,3/2)\)，近场行质量和远处乘以四阶误差的费用均为 \(O(e_R^{s/3})\)。真实穿壳费用仍为 \(O(U^2 t^{-1/2})\)，与四阶小量无关。将 (4) 的精度源代入对偶恒等式，获得
\[
 c_0\le C U^{8K}\left[(1+U^2)t^{-1/2}
                            +(1+t)^7 d_R^{1/6}\right].                  \tag{5}
\]
取 \(D_0=20(K+1)\)，\(t=U^{D_0}\)，\(N=6(8K+7D_0+1)\)。第一项趋零，而第二项由 (1) 的前提亦趋零。故每枚聚点逆谱皆为 \(\alpha+\beta |k|^2\)。滑动下界保证任意聚点盒质量在半径趋零时至多为 \(C v^s\)，在半径趋于无穷时至少为 \(c v^s\)。前者除去白噪声，后者除去有正质量的 Yukawa 核，余下 Coulomb 协方差。 (3) 使每组固定测试的四阶缺陷趋零，原 Ising Wick 上盖给联合高斯及各阶混合矩收敛。题面方差归一确定 Coulomb 系数，由紧性得到整条记录的 (1)。[四阶缺陷至整场的矩公式](reflected-source-plateau.md)

因此对任意与该 GFF 隔开固定弱邻域的一列原场，\(\liminf (2+A_R)^N d_R>0\)。此下界与 \(d_R\ge c_g A_R^2/B_R\) 使用不同的原格量，前者只涉及当前盒的两点及四点，并仅在排除 Coulomb 的序列上适用。[反泡下界及证明状态](susceptibility-power-bound.md)
