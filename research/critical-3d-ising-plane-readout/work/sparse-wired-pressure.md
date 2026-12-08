# 稀疏接线磁窗的真实连通率与四阶缺口

在三维最近邻临界零场无限自由态取原非负镜像磁窗 $X=\sum a_x\sigma_x,Y=\sum b_y\sigma_y$，分别方差一，两个支撑相距固定倍的 $R$。置 $B=\sum a_x=\sum b_y\asymp(R^3/\chi_R)^{1/2}$、$c=EXY$、$d=3-EX^4$、$D=3c-EXY^3$。每侧独立抽 $n$ 枚站，允许重复，单次分布分别为 $a_x/B,b_y/B$。设 $\mathcal S$ 为布局。将正侧抽到的全部站内部接线，负侧抽到的站也内部接线；两个端子保持分离。令 $p_{\mathcal S}$ 为这张零场 FK 图的实际跨端连通率。其余格键保持原强度，$\mathcal S$ 由独立于自旋和 FK 图的原抽样给出。

给定布局可由两个定色配分权求 $J_{\mathcal S}=\operatorname{artanh}p_{\mathcal S}$。写 $t=n/B$，并设
\[
 H(t)=\tfrac12\log\frac{E e^{t(X+Y)}}{E e^{t(X-Y)}}.
\]
对所有充分大的宽，$1\le t\le c_0 B$（$c_0>0$ 为小常数），有
\[
 \left|E_{\mathcal S}J_{\mathcal S}-H(t)\right|
       \le C t^2\sqrt{t/B},\qquad
 \Pr_{\mathcal S}(|J_{\mathcal S}-E_{\mathcal S}J_{\mathcal S}|>s)
       \le 2\exp[-c_1s^2 B^4/n^3].                                    \tag{1}
\]
这里常数只依赖模型、窗及其间距。对于任一固定 $t_0>0$，取 $n=\lfloor t_0 B\rfloor$，第一式的右侧可用 $O_{t_0}(B^{-1/2})$，且可把 $H(t)$ 换为 $H(t_0)$。在端点 $B=R^{3/4+o(1)}$，故每个整数宽只抽一次布局，$J_{\mathcal S}-H(t_0)\to0$ 几乎必然成立。

## 一个固定剂量就能检验非高斯子列

任一宽度、每个 $t>0$ 都有
\[
 \frac{D t^4}{12(1+t^2/2)}
           \le c t^2-H(t)\le C d t^4.                                 \tag{2}
\]
事实上以 $uX+vY$ 作实场，记其交叉协方差为 $\Gamma_{u,v}(X,Y)$。压力的四角差及整体翻色给
\[
 H(t)=\tfrac14\int_{-t}^t\!\int_{-t}^t\Gamma_{u,v}(X,Y)\,du\,dv .
\]
Ding–Song–Sun 的任意实场比较使 $c-\Gamma_{u,v}(X,Y)\ge0$；带号实场的四阶损失上界及正窗包络给 $c-\Gamma_{u,v}(X,Y)\le C d (|u|+|v|)^2$。在第一象限 GHS 给 $\Gamma_{u,v}\le\Gamma_{u,0}$，第三象限整体翻色相同。只取这两个象限并积分，得到差额至少 $t[ct-E_{tX}Y]/2$。原混合 Lee–Yang 表示为 $E_{tX}Y=ct\int(1+\ell t^2)^{-1}d\mu$，$\mu$ 为概率且 $\int\ell\,d\mu=D/(6c)$。所有 $\ell$ 来自 $X$ 的单源零点，$0\le\ell\le1/2$，因为单源乘积中这些参数之和为 $EX^2/2=1/2$。于是得到 (2) 第一式。[混合实磁响应](mirror-regression.md) · [带号实场与四端损失](signed-field-fluctuation.md) · [任意实磁场的比较](https://arxiv.org/abs/2107.09243)

固定任意 $t_0>0$。在高斯场子列 $d\to0$ 上，布局的连通率趋近 $\tanh(t_0^2 c)$。在收敛到非高斯场的实际子列上，正窗检出四阶缺口后，原四端逐点传递给 $\liminf D>0$：在两窗及三份镜像窗的原端点权下积分即可。因此 (1)–(2) 使 $\tanh(t_0^2c)-p_{\mathcal S}$ 在同列有几乎必然的正下极限。$c$ 可随宽度改变，严格差额的传递用到 $H(t_0)\in[0,t_0^2]$ 上 $\tanh$ 导数有统一正下界。反过来，这一差额在某组实际宽上有正下界就迫使原窗 $d$ 有正下界。这样仅用稀疏接线后的普通 FK 连通率和未接线的原二点，即可检验原磁场的非高斯子列。接线图为规定好的一次几何实验，子列判别涉及原临界态。[四端逐点转移与非高斯子列](rooted-cluster-loss.md) · [原模型固定噪声的判别](mirror-regression.md)

## 固定布局的影响与平均布局的压强

先在有限自由宿主中给每个抽中站定色，按允许的重复次数写
\[
 F_+(\mathcal S)=E\!\prod_{i=1}^n(1+\sigma_{x_i})(1+\sigma_{y_i}),\qquad
 F_-(\mathcal S)=E\!\prod_{i=1}^n(1+\sigma_{x_i})(1-\sigma_{y_i}).
\]
布局中两侧不重叠，所以 $F_\pm>0$。这些量等于相应定色概率乘 $2^{2n}$。按两端的自由整体符号求和，$J_{\mathcal S}=\frac12\log(F_+/F_-)$。[两端接线的磁相关](two-region-prediction.md)

已知任意其它站的钉色，任一未定站出现任一符号的条件概率仍至少 $\epsilon_\beta=(1+e^{12\beta_c})^{-1}$，可由给定六邻居的单站律再平均。若把另一枚未定站 $w$ 分别钉为正负，本站 $z$ 的条件磁化差为 $2\operatorname{Cov}(\sigma_z,\sigma_w)/(1-m_w^2)$，协方差和 $m_w$ 在先前钉值下计算。分母一致离零；分子由任意场比较与删域单调性至多为原零场 $G(z-w)$。因此改变一枚负侧钉色时，正侧尚未钉站的规定符号之条件概率的对数最多改变 $C_\beta G(z-w)$。依次翻转负侧全部钉色，增添正侧一站对 $2J$ 的贡献绝对值至多 $C_\beta\sum_{w\in\mathcal S_-}G(z-w)$。同侧重复钉站时该增量为零。对负侧的增添交换两端并用整体翻色。两窗相隔固定宏观距离，MMS 及壳求和给跨窗 $G(z-w)\le C\chi_R/R^3\le C/B^2$。由此对任意布局及两端任意枚数都有
\[
       0\le J_{\mathcal S}\le C n_+n_-/B^2 .                           \tag{3}
\]
等枚数时，更换一个站的影响至多 $Cn/B^2$。McDiarmid 有界差分不等式直接给 (1) 的尾界，以及 $\log E_{\mathcal S}e^{v(J-EJ)}\le C v^2 n^3/B^4$。各步在有限宿主使用无限原二点上盖，固定宽耗尽即可。

独立抽点的平均很简单，$E_{\mathcal S}F_\pm=E[(1+X/B)^n(1\pm Y/B)^n]$。上界是 $M_\pm(t)=Ee^{t(X\pm Y)}$。为给下界，用 $e^{t(X\pm Y)}/M_\pm(t)$ 倾斜原自旋。任一带号实背景下，$X,Y$ 的方差各至多一，两者在该倾斜下的均值模各至多 $2t$（从零积分相应协方差）；再沿单个磁窗加场，居中指数矩也至多 $e^{v^2/2}$。因此当 $t\le c_0B$，区域 $E_0=\{|X|,|Y|\le B/2\}$ 的倾斜概率至少 $1-Ce^{-cB^2}$，两个平方的倾斜均值各为 $O(1+t^2)$。在 $E_0$ 用 $\log(1+y)\ge y-C y^2$ 并在条件倾斜律用 Jensen，得
\[
 0\le\log M_\pm(t)-\log E_{\mathcal S}F_\pm
       \le C n(1+t^2)/B^2+C e^{-cB^2}.                                \tag{4}
\]

(4) 比较的是两项平均配分，固定布局需要控制它们对抽样律的偏权。令 $V=n^3/B^4$，$W_\pm=F_\pm/(E_{\mathcal S} F_\pm)$。有 $\log E_{\mathcal S}W_\pm^2\le C(1+t^2)$。为证，取两份独立原自旋 $\sigma,\sigma'$。平均同一枚正侧钉后，因子为 $1+(X+X'+Q_a)/B$，其中 $Q_a=\sum_x a_x\sigma_x\sigma'_x$；负侧因子为 $1+[\pm(Y+Y')+Q_b]/B$。两项均非负，取 $n$ 次方后由指数上盖。对这六个原窗或重叠窗用 Hölder，每个未组合项的母函数上盖是 $e^{v^2/2}$；对 $Q_a,Q_b$ 固定第二份自旋后，系数绝对值是对应非负原窗，沿任意带号场积分协方差界给同一上盖。故 $E_{\mathcal S} F_\pm^2\le e^{Ct^2}$。结合 (4)、$M_\pm(t)\ge1$ 即得偏权的二阶界。

现在 $E_{\mathcal S}W_- e^{2J}=E_{\mathcal S}F_+/E_{\mathcal S}F_-$；反向对 $W_+$ 和 $-2J$ 同理。对 $p\ge2$、$q=p/(p-1)$，由 $EW_\pm=1$ 与二阶界插值给 $\log\|W_\pm\|_q\le C(1+t^2)/p$。用 Hölder 再用有界差分母函数，得
\[
 \left|\log\frac{E_{\mathcal S}F_+}{E_{\mathcal S}F_-}-2E_{\mathcal S}J\right|
      \le C\{p V+(1+t^2)/p\}.
\]
取 $p=\max(2,\sqrt{(1+t^2)/V})$ 并用 (4)，得到 (1)。在每个整数宽独立布点或任意耦合各宽的布点时，(1) 对固定 $t_0,s>0$ 的坏概率可求和，故上述固定布局的几乎必然结论也随之成立。

## 高可靠连通需要的针数

取 $c\ge\delta>0$ 的宽度。任意 $k\ge1$，若要求两块分别接线后的原 FK 连通率至少 $1-e^{-k}$，(3) 迫使每一可行布局满足 $n_+n_-\ge c' B^2 k$。在 $1\le k\le c_\delta/d$ 范围，此针数乘积也足够。两侧各用 $n=\lceil C_\delta B\sqrt{k}\rceil$ 个独立原窗抽点，便有
\[
             \Pr_{\mathcal S}(p_{\mathcal S}\ge1-e^{-k})
                        \ge1-2e^{-c'_\delta n}.                       \tag{5}
\]
为证，单窗正响应 $E_{uY}Y\ge u-du^3/6$ 而 $Y\le B$。取 $u=2B$ 得 $dB^2\ge 3/4$。故取 $C_\delta$ 充分大、$c_\delta$ 随后充分小时，$t\asymp C_\delta\sqrt{k}$ 有 $t/B$ 和 $d t^2$ 同时充分小。由 (1)–(2) 得 $E_{\mathcal S}J\ge 3\delta t^2/4$。以 (1) 去掉 $\delta t^2/4$ 的波动，余下 $J\ge \delta t^2/2$，故 $1-p_{\mathcal S}\le 2e^{-2J}\le e^{-k}$。若 $d\to0$，这包括取 $k\asymp1/d$ 的发散剂量。

更精确地，当 $t\to\infty,dt^2\to0$，同样估计给 $t^{-2}\log(1-p_{\mathcal S})=-2c+o_P(1)$，仍取 $c\ge\delta$。故在高斯化原宽上，两枚各有 $O(B)$ 个钉站的有限剂量端子就能传递可调的固定相关；要把几何失败率压至 $e^{-k}$，匹配的两侧预算随 $\sqrt{k}$ 增长。普通自由图上同一批点之间的开路与分别接线后的连通率有不同的取权；这里的常数来自两种实际定色配分的比值。端点非高斯性的原难点是给 (2) 中的差额一个沿无界宽列的固定正下界。

## 在未接线的原自由图上只数重复命中的簇

还可把同一稀疏实验送回一张**没有加场、接线或额外偏权**的原 FK 图。先在一枚原正窗按 $a_x/B$ 独立抽 $n$ 枚站，记 $S=n-\#\{\text{被击中的不同原簇}\}$；重复抽同站亦计在 $n$ 中。给定布局 $\mathcal S$，设 $F(\mathcal S)=E_\omega 2^S$。抽中的簇各有一个独立公平号，故 $F(\mathcal S)$ 恰为 $2^n$ 乘这批站自旋同时为正的原概率。从而 $E_{\mathcal S}F=E(1+X/B)^n$。取固定小剂量 $t=n/B$ 与 (4) 的单窗版，用单源 Lee–Yang 乘积求和 $\ell t^2-\log(1+\ell t^2)$，得
\[
 \frac{t^4 d}{24(1+t^2/2)}
 \le \frac{t^2}{2}-\log E_{\mathcal S,\omega}2^S
 \le \frac{t^4 d}{24}+O_t(B^{-1}).                                   \tag{6}
\]
此处 $\sum\ell^2=d/12$，并用 $x^2/[2(1+x)]\le x-\log(1+x)\le x^2/2$。低预算 $n=o(B)$ 时，任意一对抽点处在同一原簇的概率是 $EX^2/B^2=B^{-2}$，所以 $\Pr(S>0)\le n(n-1)/(2B^2)\to0$。因此对这种只报告抽点所属簇划分的实验，约 $B$ 枚站是看到非平凡划分的最小尺度。在 $n\asymp B$ 下，(6) 的整个统计量只需求一个实际簇数。

估计 (6) 无需求解稀有同色事件。对每个固定 $0<t<1/2$（或固定在其紧子区间内）有
\[
                       E_{\mathcal S,\omega}4^S\le C_t.               \tag{7}
\]
给图上每个簇另赋独立的四种等概颜色，用 $I_C$ 指示其中一个预定色。给定图和布局，$4^S$ 是 $\prod_{i=1}^n4I_{C(x_i)}$ 的颜色平均。再平均独立抽点，所得至多 $E_I\exp[t\sum_C a_C(4I_C-1)]$。各项均中心化，Hoeffding 引理上盖为 $\exp(2t^2 Q_a)$，其中 $Q_a=\sum_C a_C^2=E[X^2\mid\omega]$。由 Jensen 及原磁窗次高斯界，$E\exp(2t^2 Q_a)\le E\exp(2t^2 X^2)\le(1-4t^2)^{-1/2}$。这些额外颜色只用来证明 (7)，实际抽样量就是 $2^S$。对于 $c\ge\delta$，反泡下界给 $d\gtrsim (\chi_R/R^{3/2})^2/\mathcal B_R=R^{-o(1)}$；$\mathcal B_R=\sum_{|z|\le R}G(z)^2=R^{o(1)}$ 来自端点轴向幂界。[同宽反泡估计](spectral-split-budget.md) 因此 $B^{-1}=o(d)$，(6) 的压强损失与 $d$ 同阶。以任意固定置信概率分辨此量，只需 $O_t(d^{-2})$ 张独立原图，每张另抽 $n$ 个站，直接由 (7) 对样本均值用 Chebyshev 即可。两档镜像的最优增益因而与该原几何压力损失的平方同阶。[两档回归](mirror-regression.md)

例如记 $P$ 为 $S$ 的原分布，$P_0$ 为均值 $t^2/2$ 的 Poisson 律。$E_{P_0}2^S=e^{t^2/2}$，(6)–(7) 表明 $\|P-P_0\|_{\rm TV}\ge c_t d^2$。在两律的共同部分外对 $2^S$ 用 Cauchy–Schwarz 即得。反向检验使用 (6) 指定的加权均值；偏离 Poisson 的其它细节可能仍与高斯磁窗相容。

固定布局的一致性还可直接控制同色权的相对误差。设 $V_a=\sum_{x,y}a_xa_yG(x,y)^2$，$K=(\sqrt{a_x}G(x,y)\sqrt{a_y})_{xy}$。原窗的平滑权及固定倍径行和给 $\|K\|\le C/B$，$V_a=\operatorname{Tr}K^2\le C\mathcal B_{CR}/\chi_R$；在端点 $V_a\le R^{-3/2+o(1)}$。对于两份独立原自旋形成的 $Q=\sum_x a_x\sigma_x\sigma'_x$，
\[
       \log E e^{vQ}\le -\tfrac12\log\det(I-v^2 K^2)
                  \le C v^2 V_a,\qquad |v|\le cB.
\]
确实，将每枚 $2j$ 阶原自旋相关逐点用 Wick 配对和上盖，在乘积测度取平方后求和。所有系数非负，所得正是两份独立同协方差高斯向量的带权双线性型的 $2j$ 阶矩。奇次为零，展开指数即得第一式。

平均两份同布局的同色权后，$E_{\mathcal S}F^2\le E\exp[t(X+X'+Q)]$。取 $q\ge2$、$p=q/(q-1)$；Hölder 将右边对数上盖为 $2p^{-1}\log M(pt)+Cqt^2 V_a$，这里 $M(t)=Ee^{tX}$，且要求 $qt\le cB$。由磁窗带场方差至多一，$p^{-1}\log M(pt)-\log M(t)\le C t^2/q$。对 $1\le t\le c_0B$ 取 $q=\min(V_a^{-1/2},cB/t)$（可缩小 $c_0$），再用 (4) 的单窗版，得到
\[
   0\le\log\frac{E_{\mathcal S}F^2}{(E_{\mathcal S}F)^2}
       \le C t^2(\sqrt{V_a}+t/B).                                    \tag{8}
\]
固定 $t>0$ 时同理有 $O_t(\sqrt{V_a}+B^{-1})$。因此固定剂量下，绝大多数一次抽定的点表各自的同色权就有 $\log F=\log M(t)+o_P(d)$（在上述 $c\ge\delta$ 宽上）；在实际二幂宽列此结论也几乎必然成立，因 (8) 与反泡下界给可求和的坏概率。增长剂量只要 $t^2\sqrt{V_a}+t^3/B\to0$，仍有 $F/M(t)\to1$ 于布局的相对均方。对 $c\ge\delta$ 的端点宽，这包含 $t\asymp d^{-1/2}$。这样可在固定稀疏点表上读取单窗的原压强，或用 (6)–(7) 在原图和点表的联合抽样中直接检验四阶缺口。
