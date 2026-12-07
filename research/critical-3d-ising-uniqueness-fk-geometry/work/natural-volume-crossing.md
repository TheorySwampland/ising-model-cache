# 自然体积尺度上的穿越簇数与代表点分布

在原三维零场临界无限自由 FK 态令 $S=|C(0)|$、$q(n)=\mathbb P(S>n)$、$B_R=[-R,R]^3\cap\mathbb Z^3$、$\chi_R=\mathbb E|C(0)\cap B_R|$。假设完整簇体积尾 $q$ 以 $-\alpha$ 为指数正则变化，$0<\alpha<1$，定义
\[
 r=r(n)=(n/q(n))^{1/3},\qquad e_n=\chi_r/(nq(n)),\qquad d=3(1-\alpha)/(1+\alpha).
\]
[原点簇的四点估计](root-pair-scaling.md)给 $e_n\le C$。以下推导给 $e_n$ 的小值一个可从原边直接检验的后果，并识别这一分支的极端体积点过程。

## 实际穿越的完整簇

以 $N_n(L)$ 计所有与 $B_r$ 相交、延伸到 $B_{Lr}$ 外且 $n<|C|\le2n$ 的不同完整簇，$L\ge2$。全部充分大 $n$、整数 $K\ge0$ 满足
\[
            \mathbb P(N_n(L)\le K)\le C\big(K+1+L^5\big)e_n.                  \tag{1}
\]
常数与 $L,K$ 无关。写 $W=\sum_{x\in B_r}\mathbf1_{n<|C(x)|\le2n}$。其均值与 $n$ 两侧可比，且 $\operatorname{Var}W\le C r^3\chi_r=C n^2e_n$，因它是两次完整簇门槛观测之差，每个门槛使用[删簇方差界](whole-cluster-count.md)。又 $\mathbb E\sum_C |C\cap B_r|^2\le C r^3\chi_r$。因此除概率 $C(1+K)e_n$ 外，$W\ge c n$，且至少有 $K+1$ 枚该带内的不同簇与 $B_r$ 相交：若只有 $K$ 枚，则 $W^2\le K\sum_C |C\cap B_r|^2$。在扩大盒，$\mathbb E\sum_C|C\cap B_{Lr}|^2\le C L^5 r^3\chi_r$，由[全倍率滑动红外界](fk-response-law.md)。有一枚带内簇完全落在扩大盒内的概率至多 $C L^5 e_n$，证明 (1)。

沿 $e_n\to0$ 的任意子列，窗内属于这段完整体积的格点数除以 $n$ 依概率趋于 $8(1-2^{-\alpha})$，而每枚簇在窗中最多占 $o_{\mathbb P}(n)$ 个点。当 $K_n e_n\to0$、$L_n^5e_n\to0$ 时，至少 $K_n$ 枚不同簇从内盒穿到 $L_n r$ 外的概率趋一。特别地 $\alpha<1/5$ 时，红外界使 $e_n\le n^{-(1-5\alpha)/3+o(1)}$；任给 $\gamma<(1-5\alpha)/3$，固定倍率环带内的此种不同穿越簇数以趋一概率超过 $n^\gamma$。这是原无限自由态中的同一批真实边簇。

## 用穿越数的一个分位点控制单臂与簇质量排序

不设体积尾条件，令 $N(R)$ 为同时交 $B_R$ 和 $B_{2R}^c$ 的不同完整簇数。若有固定有限 $K$、$p>0$ 使所有充分大 $R$ 满足 $\mathbb P(N(R)\le K)\ge p$，则同一自由态单臂概率满足
\[
                  \pi(R)\le C_{p,K}\sqrt{\chi_R/R^3}.                         \tag{2}
\]
确实，令 $W_R$ 为 $B_R$ 内属于这些穿越簇的全部点数。按单簇的内盒点数乘以“在外盒以外有点”的指示量求和，合并簇使权超可加，故 $\operatorname{Var} W_R\le C R^3\chi_R$。可先在有限自由域揭示完整簇再穷尽；外盒以外可达取一个有限路径见证。其期望至少为 $|B_R|\pi(3R+2)$。另一方面 $W_R^2\le N(R)\sum_C|C\cap B_R|^2$。用方差比较到一半均值，再对平方和用 Markov，得到 $\mathbb P(N(R)\le K)\le C(1+K)R^3\chi_R/(\mathbb EW_R)^2$。结合假设，按固定倍数改写半径即得 (2)。该分位点条件允许穿越数均值随尺度增长。

重新加上体积尾正则变化。(1) 取固定 $L=2$，$N_n(2)\le N(r)$，则 $e_n\ge c_{p,K}>0$。用 $r(n)$ 的单调广义逆 $n(R)$ 和固定倍数比较，遂有
\[
 \chi_R\asymp n(R)q(n(R)),\qquad \pi(R)\asymp\sqrt{\chi_R/R^3}
                        \asymp q(n(R)).                                       \tag{3}
\]
首项右侧以 $d$ 为指数正则变化，因而 $\log\chi_R/\log R\to d$，且对每个固定 $0<t<1$，$\chi_{tR}/\chi_R$ 的上下极限在 $[c t^d,Ct^d]$，其中 $c,C$ 与 $t$ 无关。单臂下界取足够大固定 $J$ 使 $\chi_{JR}-\chi_R\ge c\chi_{JR}$，令 $Y=|C(0)\cap(B_{JR}\setminus B_R)|$。由 $\mathbb EY^3\le C_J R^3\chi_R^2$ 及 Hölder 得 $\pi(R)\ge\Pr(Y>0)\ge(\mathbb EY)^{3/2}/(\mathbb EY^3)^{1/2}\ge c_J\sqrt{\chi_R/R^3}$。与原磁化率上增长指数和红外界比较，$3/2\le d\le2$，即 $1/5\le\alpha\le1/3$。

(2) 和固定倍率的 (3) 恰给[原簇排序定理 (3)–(4)](one-arm-rank.md) 的两项假设。因此每个联合切线上都没有小质量簇携带的高斯尘，正窗簇质量几乎处处在充分大秩满足 $u_{(j)}\asymp j^{-1/(1+\alpha)}$。这里不要求均匀根点的位移律已收敛，亦不要求磁化率自身有极限振幅。原自由态的穿越数分位点条件及同尺度簇联合律仍待选择。

## 体积逃逸分支中的极端簇

对每枚完整簇 $C$ 独立均匀选一个真实顶点 $U_C$，并记原自旋颜色 $\sigma_C$。沿 $e_n\to0$ 的任意子列，给定全部原键和全部原自旋，带符号的点过程
\[
               \sum_C\delta_{(U_C/r,\, |C|/n,\,\sigma_C)}
\]
在 $\mathbb R^3\times(0,\infty)\times\{+,-\}$ 上的条件律依概率模糊弱收敛到 Poisson 点过程，强度为
\[
                 dx\;\alpha u^{-2-\alpha}du\;
                             (\delta_++\delta_-)/2 .                           \tag{4}
\]
这里 $e_n\to0$ 可由[根点的体积逃逸判据](root-pair-scaling.md)检查。更确切地，对任意子列有 $e_n\to0$ 当且仅当对每个 $t>0$，给定 $S>n$ 的全簇均匀点落在 $B_{tr}$ 的概率沿该列趋零**并对全部固定倍率门槛 $an$ 也成立**（取其各自自然半径）。正向用固定倍率磁化率比较及 $nq(n)$ 正则变化；反向用该稿的两端一致截断与层积分。对全门槛逃逸，括出的附加量词自动满足。

为证 (4)，先取空间有界盒 $D$ 和体积带 $a<S/n\le b$，$0<a<b<\infty$。设 $p_C=|C\cap rD|\mathbf1_{an<|C|\le bn}/|C|$。则
\[
 \mathbb E\sum p_C^2\le C_{a,D}e_n,\quad
 \operatorname{Var}\sum p_C\le C_{a,D}e_n,\quad
 \mathbb E\sum p_C\longrightarrow |D|\int_a^b\alpha u^{-2-\alpha}du .
\]
第一项用局部同簇点对和。第二项把 $s\mapsto s^{-1}\mathbf1_{an<s\le bn}$ 以总变差 $O(1/(an))$ 分解为完整簇体积门槛，再用删簇方差。第三项用平移不变性及 $q$ 的正则变化，注意 $r^3=n/q(n)$。给定原键，原颜色独立公平，$\mathbb E(\sum_C\sigma_C p_C)^2=\mathbb E\sum p_C^2$，故按任一符号筛选的条件强度也趋于各自确定值。用互不交的长方体网格分割有界空间和远零体积带；每簇至多报告一个点，给定键与自旋时各簇的报告独立。各簇命中并集概率的平方和趋零，取生成函数乘积可得全部格内计数的独立 Poisson 极限。以网格夹逼紧支连续测试并用一致期望数界去细分，得到 (4)。

按完整体积把各代表点的真实颜色加权，对有限个实紧支连续探针，
\[
     n^{-1}\sum_C |C|\sigma_C f(U_C/r)
         \ \Longrightarrow\ Z(f),\qquad
 \mathbb E e^{iZ(f)}
  =\exp\!\left[-\alpha\int dx\int_0^\infty
                    (1-\cos(u f(x)))u^{-2-\alpha}du\right].                    \tag{5}
\]
给定原键和原自旋的条件弱收敛仍依概率成立。确实，$|C|>An$ 的任一代表落在探针支集中的概率至多 $C A^{-1}q(An)/q(n)$。$|C|\le an$ 部分在原律下的二阶矩等于 $n^{-2}\sum_x f(x/r)^2\mathbb E[S;S\le an]$，上极限至多 $C_f a^{1-\alpha}$；由 Markov 也控制典型条件律。对中间带用 (4) 后去掉两端。所得为对称 $(1+\alpha)$ 稳定白噪声，并且与任何同时提取的原键及原自旋观测的极限独立，因为给定它们的极限特征函数是确定的。相同 $n^{-1}$ 定标下，真实窗磁化 $n^{-1}\sum_x f(x/r)\sigma_x$ 的方差至多 $C_f e_n\to0$。因而 (5) 精确量化了将整簇体积集中到一个真实代表点所产生的涨落。

(4) 的条件 Poisson 律也反过来识别 $e_n\to0$。实际只须对内含 $B_2$ 的固定有界盒和每个有理 $0<a<b$ 的体积带验证无色计数的条件生成函数，在 $s=1/2,3/4$ 两点分别趋于同一强度 Poisson 分布的值。其条件生成函数为 $G_n(s)=\prod_C[1-(1-s)p_C]$。由于
\[
 -\log G_n(1/2)+2\log G_n(3/4)\ge c\sum_C p_C^2 ,
\]
左端对 Poisson 极限为零，遂有平方和依概率趋零。$\sum p_C$ 的一致二阶矩界（$e_n\le C$）给一致可积性，平方和的期望也趋零。对 $x\in B_r,\ |y-x|_\infty\le r$ 的同簇对求和，以 $|C|\le bn$ 得
\[
 \frac{\mathbb E[|C(0)\cap B_r|;an<S\le bn]}{nq(n)}
                 \le C_b\mathbb E\sum p_C^2\longrightarrow0 .
\]
小体积端按 $\mathbb E[S;S\le an]/(nq(n))\le C a^{1-\alpha}+o(1)$ 去除。大体积端由[原点簇三阶一致截断 (2)](root-pair-scaling.md) 上盖为 $C b^{-2\alpha/3}+o(1)$。因此 $e_n\to0$。该反向说明完全给定原几何后，两个明确的代表点计数读数就能在每个固定体积带检出逃逸与否。
