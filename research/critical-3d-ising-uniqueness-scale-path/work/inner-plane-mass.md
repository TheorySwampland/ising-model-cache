# 有界的平面磁化率费用迫使内外两条不同的体协方差

在原三维临界无限自由态记 \(q(k)=G(ke_1)\)，并区分轴向和与欧氏分离壳读数
\[
 M_R=\sum_{k=0}^{\lfloor R\rfloor}(1+k)q(k),\qquad P_R=M_R/\sqrt R,
 \qquad J_R=\frac{\sum_{R<|x|\le3R}G(x)^2}{\sum_{R<|x|\le2R}G(x)^2}.
\]
若有任一列整数半径 \(R_n\to\infty\) 满足 \(\sup_n P_{R_n}<\infty\)，则 \(J_{R_n}\to2\)。在其一条子列之内可取 \(T_n\to\infty\)、\(T_n/R_n\to0\)，使
\[
 T_n^{3/2}q(T_n)\to\infty,\qquad
 \frac{G(\lfloor T_n z\rfloor)}{q(T_n)}\longrightarrow g(|z|),
 \qquad g(1)=1,\quad 0\le g(t)\le t^{-2}\quad(0<t<\infty).       \tag{1}
\]
收敛在穿孔紧集上一致；固定窗归一的原场在这条内子列有无接触项的体极限，其协方差是 \(g\) 的一个正倍数。外子列的体极限是无质量 GFF。在这两种协方差的轴向半径二与一之间，原二点比值分别至多 \(1/4\) 与等于 \(1/2\)。还有内半径 \(S_n\to\infty\)、\(S_n/R_n\to0\) 满足
\[
                         \limsup_n J_{S_n}\le 4/3 .                 \tag{2}
\]
所以真实有界 \(P_R\) 子列一旦存在，就否定题设全尺度唯一性，且给出同一个原双副本球壳读数的固定间隔。这里采用[单尺度折叠壳与平面接触稿 (1)](../../critical-3d-ising-lorentzian/work/marginal-shell-scale.md)及其原四点与壳清除输入的研究地位。结论不预设此类半径存在。

## 从缩向原点的平面质量选择内半径

由所引单尺度结果，在任一所述半径列抽取后，存在 \(\lambda,\zeta>0\)，满足
\[
 R^{3/2}q(\lfloor tR\rfloor)\to\lambda/t,\qquad
 M_{sR}/\sqrt R\to \zeta+s\lambda \quad(s>0).
\]
第一式在固定正紧区间局部一致，且外尺度的未归一协方差具有同一径向 Coulomb 轮廓。两段平方壳作黎曼和即得 \(J_R\to2\)，与所抽系数无关，故对给定的整条外子列成立。

固定 \(0<\epsilon<1/2\)，写 \(F(k)=k^{2-\epsilon}q(k)\)，取 \(T\) 为 \([1,R]\) 整数内任一最大点。则 \(F(T)/F(R)\to\infty\)。否则在某条子列上该比值至多 \(A\)。对固定 \(0<\delta<1\)，
\[
 M_{\delta R}\le 1+C_\epsilon A F(R)(\delta R)^\epsilon.
\]
除以 \(\sqrt R\) 再令 \(R\to\infty\)，得到 \(\zeta+\delta\lambda\le C_\epsilon A\lambda\delta^\epsilon\)。令 \(\delta\downarrow0\) 与 \(\zeta>0\) 矛盾。因 \(F(R)\sim\lambda R^{1/2-\epsilon}\to\infty\)，必有 \(T\to\infty\)；外环带上一致的 Coulomb 渐近使 \(T/R\to0\)。此外
\[
 \frac{T^{3/2}q(T)}{R^{3/2}q(R)}
 =\frac{F(T)}{F(R)}(R/T)^{1/2-\epsilon}\to\infty .
\]
现在令 \(\epsilon_j\downarrow0\)，逐项在前一固定外子列中把 \(R_j\) 取得足够靠后，使 \(T_j\ge j\)、\(T_j/R_j\le 1/j\) 且 \(T_j^{3/2}q(T_j)\ge j\)。这些最大点同时控制自己的所有固定倍率，
\[
              q(k)/q(T_j)\le (k/T_j)^{-2+\epsilon_j}
                   \qquad(1\le k\le R_j).                            \tag{3}
\]

由 MMS，\(G(x)\le q(\|x\|_\infty)\) 且 \(G(x)\ge q(|x|_1)\)。第一式与 (3) 使 \(\sum_{|x|\le\delta T_j}G(x)/(T_j^3q(T_j))\le C\delta+o(1)\)（\(0<\delta\le1\)），同样给出每个固定窗的质量上界。第二式在 \(|x|_1\le T_j\) 给该质量正下界。因此题设光滑窗的方差与 \(T_j^6q(T_j)\) 可比。固定窗取一条原场律收敛子列，并抽取这两个方差尺度之比。[原分离点收敛、径向性与紧性](../input/foundation.md)遂给 (1) 的局部一致极限。轴点在每个固定倍率都可用 (3)，得到系数恰为一的上盖，半径一处取等。近原点质量估计消去体接触项。由分离点实解析，\(t^2g(t)\) 在一处取全局最大值，故 \(g'(1)=-2\)。这只指定一个半径的斜率，未要求内切线齐次。

## 内外两次原平方壳读数

对内切线置 \(d\sigma(v)=4\pi e^{3v}g(e^v)^2dv\)，故 \(d\sigma/dv\le4\pi e^{-v}\)。取 \(-1<\gamma<0\)，设 \(a=\log3,b=\log2\) 及
\[
 d(\gamma)=\frac{\int_0^a e^{\gamma t}dt}{\int_0^b e^{\gamma t}dt},\qquad
 h=1_{(0,a)}-d(\gamma)1_{(0,b)},\qquad
 K(v)=-e^{-\gamma v}\int_{-\infty}^v e^{\gamma t}h(t)dt.
\]
这个核在 \((0,a)\) 严格为正、在其外为零。\(g\) 非负实解析且 \(g(1)=1\)，所以每个开环带的平方质量都为正。记 \(W(x)=e^{-\gamma x}\int K(v-x)d\sigma(v)\)，则
\[
 0<W(x)\le C_\gamma e^{-(1+\gamma)x},\qquad
 W'(x)=e^{-\gamma x}\sigma((x,x+b])\left[
          \frac{\sigma((x,x+a])}{\sigma((x,x+b])}-d(\gamma)\right].
\]
导数由 \(K'+\gamma K=-h\) 直接得到，与[原壳的加权和](shell-amplitude.md)同一恒等式。正的 \(W\) 在正无穷趋零，故在任意晚处之后都有一点 \(x\) 使方括号严格小于零。令 \(\gamma\downarrow-1\) 得 \(d(\gamma)\to4/3\)。对每个所选的固定 \(s=e^x\)，先在半径 \(sT_j\) 以 (1) 和黎曼和把两枚原平方壳比值传到内切线。再对一列 \(\gamma\downarrow-1\) 逐项选 \(j\)，使误差趋零且 \(sT_j/R_j\to0\)，即为 (2) 的 \(S_n\)。

## 内切线覆盖一整段轴向斜率

同一有界 \(P_R\) 子列还迫使每个 \(1<b\le2\) 都有一条无接触原切线，将其径向协方差在一处定为一，有
\[
 g_b(t)\le t^{-b}\quad(t>0),\qquad g_b(1)=1,\qquad g_b'(1)=-b .
\]
故不同 \(b\) 给不同的体协方差，\(b=1\) 可由外 GFF 补上。对 \(3/2<b<2\) 固定取前证的 \(\epsilon=2-b\) 即可；\(b=2\) 是 (1)。

对 \(1<b\le3/2\) 改从两枚有界费用半径之间选最大点。仍在上述同一 \(\lambda,\zeta\) 子列中，先以固定整数 \(j\) 的外 Coulomb 轮廓选 \(L_j\to\infty\) 使 \(q(jL_j)/q(L_j)\ge1/(2j)\)，再在其后选 \(R_j\ge j^2 L_j\)。令 \(F_b(k)=k^bq(k)\)，取 \(T_j\) 为 \([L_j,R_j]\) 的整数最大点。因 \(F_b(jL_j)/F_b(L_j)\ge j^{b-1}/2\) 而 \(F_b(R_j)/F_b(L_j)\le C(R_j/L_j)^{b-3/2}\le C\)，最大值超过两个端点的倍数都趋于无穷。由 \(q\) 单调和外环带的 Coulomb 渐近，分别有 \(T_j/L_j\to\infty\) 和 \(R_j/T_j\to\infty\)。又
\[
 T_j^{3/2}q(T_j)
 =L_j^{3/2}q(L_j)(T_j/L_j)^{3/2-b}F_b(T_j)/F_b(L_j)\to\infty .
\]
在 \([L_j,R_j]\) 有与 (3) 相同的 \(b\) 次幂上盖。剩下的 \(\|x\|_\infty<L_j\) 由有界 \(P_{L_j}\) 的磁化率上盖至多 \(C L_j^{3/2}\)，除以 \(T_j^3q(T_j)\) 后趋零。于是同一紧性与去接触论证给所述 \(g_b\)。全局上盖在半径一处取等，实解析性给其对数斜率。这些斜率由原半径选择实现，未推出对应齐次幂律本身是切线。

由此，若所有充分晚的原壳均有 \(J_R\ge4/3+\eta\)（某个固定 \(\eta>0\)），就必须 \(P_R\to\infty\)。即使排除有界 \(P_R\) 子列，这份结论仍留下发散费用下的尺度选择问题。

## 正谱与点态下界仍容许有界子列

能否从轴向正谱和 Duminil-Copin–Panis 的标量推论 $q(r)\ge c/(r M_r)$ 直接推出 $P_R\to\infty$？以下三维连续协方差给出这一步的反例。它同时具有确定的对数衰减指数和严格的红外幂损失。它用来检验这组输入的强度，未实现为原模型的自旋二点。

取 $a_j=(j!)^{-2}$、$\tau_j=(a_j a_{j+1})^{-1}$（$j\ge1$），置
$$
 B(r)=\sum_{j\ge1}a_j e^{-r/\tau_j},\qquad q_*(r)=B(r)/r,\qquad
 I(r)=\int_0^r B(u)\,du .
$$
这是质量 $1/\tau_j$、正权重 $a_j$ 的 Yukawa 核之和。因而 $B$ 完全单调，$q_*$ 是一个正的 Källén–Lehmann 协方差（整体常数任意）。在 $\tau_{j-1}\le r\le\tau_j$，第 $j$ 项给 $B(r)\ge a_j/e$，前一项给 $I(r)\ge(1-e^{-1})a_{j-1}\tau_{j-1}=(1-e^{-1})/a_j$。故 $q_*(r)\ge c/[r I(r)]$。取整数半径并将 $q_*(0)$ 赋一个正的有限值时，单调积分比较给 $\sum_{1\le k\le R}(1+k)q_*(k)\asymp I(R)$，相同的标量下界仍成立。这一步仅比较轴向数列。

对每个 $0<\eta<1/2$，有 $\sum_j a_j\tau_j^\eta=\sum_j a_j^{1-2\eta}(j+1)^{2\eta}<\infty$，因此 $B(r)\le C_\eta r^{-\eta}$。反向在上述区间有 $r^{1/2+\epsilon}B(r)\ge \tau_{j-1}^{1/2+\epsilon}a_j/e\to\infty$ 对任意 $\epsilon>0$ 成立。这给 $q_*(r)=r^{-3/2+o(1)}$，并且球内磁化率有上盖 $C_\eta R^{2-\eta}$。

令 $R_j=a_{j+1}^{-2}$。对每个固定 $s>0$，
$$
 \frac{B(sR_j)}{a_{j+1}}\to1,\qquad
 \frac{I(sR_j)}{\sqrt{R_j}}\to 1+s .
$$
第一式中，指标 $\le j$ 的部分除以 $a_{j+1}$ 至多为 $C a_{j+1}^{-1}e^{-s(j+1)^2}\to0$；$R_j/\tau_{j+1}=(j+2)^{-2}$，后续权重和是 $o(a_{j+1})$。积分中旧项的饱和值之和 $\sum_{k\le j}a_k\tau_k=\sum_{k\le j}a_{k+1}^{-1}\sim a_{j+1}^{-1}$，且旧项的相对截断误差趋零；新项在 $[0,sR_j]$ 上一致等于 $(1+o(1))a_{j+1}$。取离散的 $M_R$ 也保留这个极限：单调积分误差有界，而 $\sum_{k\ge1}B(k)/k<\infty$。从而同一正谱确实容许 $P_{R_j}$ 有界、外部 Coulomb 轮廓以及正的平面接触系数。要在原模型中排除此分支，还须利用这些标量输入以外的自旋关联。
