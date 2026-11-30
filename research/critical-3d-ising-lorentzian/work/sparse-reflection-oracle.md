# 分别公开两份原自旋时，远窗在 $h_R^{-1}$ 个样本就有宏观信息

在原三维精确临界无限自由态取两份独立自旋。设固定体窗 $A,B$ 位于一个坐标反射面的两侧，彼此及 $B$ 至该面的距离均为正常数乘 $R$，各窗在同一个 $O(R)$ 盒内。可在逐尺度的整数坐标上取该面。以固定非负光滑密度的离散概率 $\pi_A$ 在 $A$ 独立有放回抽 $n$ 个位置，记表为 $S$。$\mathcal O_n$ 公开 $S$ 及每个位置的两份原符号，$\mathcal L_n^A$ 只公开 $S$ 及其乘积。对 $x\in B$ 及 $Y_B=h^{-1}\sum_{x\in B}\pi_B(x)q_x$，每个充分大的原 SQ 半径均有

$$
\begin{aligned}
 E[E(q_x\mid\mathcal O_n)^2]&\asymp \left(\frac{n h^2}{1+nh}\right)^2,\\
 \operatorname{Var}E[Y_B\mid\mathcal O_n]&\asymp \left(\frac{n h}{1+nh}\right)^2 .
\end{aligned} \tag{1}
$$

特别在 $nh\le1$ 的范围，远点预测中的 $n^2h^4$ 项确实出现在原格的加强试验中。它由不同位置的两份原自旋之间可作交叉乘积产生。进一步降低[精确重叠观测的全次数上界](sparse-channel-obstruction.md)需要使用同一位置只公开乘积这一信息限制。

## 一张反射面的原自旋预测

令 $\vartheta$ 为格点坐标面的反射，$\mathcal A$ 为包含采样窗的闭半空间内的全部原自旋。对右半空间的自旋，设 $m_x=E[\sigma_x\mid\mathcal A]$。最近邻空间 Markov 性使条件均值只依赖面上自旋；给定该面，两侧独立且互为反射。于是

$$
                     E[m_xm_y]=G(x,\vartheta y). \tag{2}
$$

可以先在对称有限自由盒直接使用独立性。对无限自由态，精确临界的 Gibbs 唯一性也保证上述半空间 Markov 分解：给定平面自旋时，在越来越远的自由截断面上的边界影响由 Ding–Song–Sun 任意外场比较及原格正边界磁化趋零控制，因此两侧各有唯一条件核。等价地，只需有限盒证明下述有限报告的上界，再耗尽对称盒。[任意外场的边界影响比较](https://arxiv.org/abs/2107.09243) · [临界正边界磁化的使用](infinite-overlap-domain.md)

对固定位置表，记 $v_x(S)=E[E(\sigma_x\mid\sigma|_S)^2]$。由 (2) 及投影收缩，$v_x(S)\le G(x,\vartheta x)\le C h$。逐个报告用[单点边界影响](sparse-channel-obstruction.md)又有 $v_x(S)\le\sum_iG(x,s_i)^2\le C n h^2$。两个副本独立，所以原重叠的解释方差恰为 $E_S v_x(S)^2$。用 Cauchy–Schwarz 处理不同目标点的预测，再用 $\sum\pi_B=1$，得到 (1) 的两个上界。

对固定位置表，在一份原场取 $T=\sum_i\sigma_{s_i}$，$d(S)=E[T^2]=\sum_{i,k}G(s_i,s_k)$。跨窗的原二点均至少 $c h$，所以 $E(\sigma_xT)\ge c n h$。投影到这一个变量给 $v_x(S)\ge c n^2 h^2/d(S)$。SQ 二点包络的一次可积性给 $E_S d(S)\le n+C n(n-1)h$。先条件在 $S$ 上，再对 $1/d(S)^2$ 用 Jensen 得第一行下界。[跨窗二点下界](interior-point-correlation.md) · [SQ 二点包络](ordered-packet-supply.md)

对整窗，直接投影到 $T^1T^2$。给定 $S$ 其方差为 $d(S)^2$，而 $E[Y_B T^1 T^2\mid S]=h^{-1}\sum_x\pi_B(x)(\sum_iG(x,s_i))^2\ge c n^2 h$。同一 Jensen 界给第二行下界。这个证明允许重复位置。给定全部左半空间时的预测仍有界，故 (1) 的加强试验上界可用于全部 SQ 尺度，包括尚未证明平方近对可积的端点情形。

在 $p_*<3/2$ 的严格记录上，原观测仅报乘积时还有 $\operatorname{Var}E[Y_B\mid\mathcal L_n^A]\le C h^2(n+n^{3/2})$，适于 $4nh^2\le1$。确实，用 $\pi=(\pi_A+\pi_B)/2$ 抽 $4n$ 次。按此 $\pi$ 写 $Y_B=h^{-1}\langle w,q\rangle_\pi$，其中 $w=2{\bf1}_B$。已证的[后验算子估计](sparse-channel-obstruction.md)保留 (2)–(3) 原样，对目标一步改用 $\|K_jw\|^2\le\|K_j\|_{\rm op}\langle w,K_jw\rangle$，且 $EY_B^4\le C$。这给混合试验的上界。至少抽到 $n$ 个 $A$ 点的概率大于等于 $1/2$，该事件独立于原自旋。只在这项事件上使用头 $n$ 个 $A$ 点的最优预测，其平方范数与对 $Y_B$ 的协方差均是事件概率乘原解释方差，故混合试验解释方差至少是原试验的一半。在 $n\asymp h^{-1}$，两份原符号分别公开已经能解释远窗正常数方差，只报重叠则至多解释 $Ch^{1/2}$。

## 对远处一个新符号的响应有空间连续模

令 $F$ 为任一有界的双副本左半空间观测，$H$ 为从该半空间已有的任意记录，可包括任意多个精确位置、带噪符号及独立的随机种子。设 $u_z=E[q_z\mid\mathcal A^{(1)},\mathcal A^{(2)}]=m_z^{(1)}m_z^{(2)}$。式 (2) 给 $E[u_z u_w]=G(z,\vartheta w)^2$。令 $c_H(z)=\operatorname{Cov}(F,q_z\mid H)$，因为 $F,H$ 可在左侧读出，$q_z$ 可换为 $u_z$。条件 Cauchy–Schwarz 因而给

$$
\begin{aligned}
 E c_H(z)^2&\le \|F\|_\infty^2 G(z,\vartheta z)^2,\\
 E|c_H(z)-c_H(w)|^2
 &\le\|F\|_\infty^2
 \big[G(z,\vartheta z)^2+G(w,\vartheta w)^2-2G(z,\vartheta w)^2\big].
\end{aligned} \tag{3}
$$

在 $B$ 内，第一项上限为 $C\|F\|_\infty^2 h^2$。若 $|z-w|\le\epsilon R$，固定宏观分离区域的二点格梯度界将第二个上限控制在 $C\|F\|_\infty^2 h^2(\epsilon+R^{-1})$。[原两点远离对角的梯度输入](overlap-square-screen.md) 因此，旧信息及目标全在反射面另一侧时，每个新远点对 $F$ 的平均方差削减至多 $C_\beta\|F\|_\infty^2 h^2$，此前记录的数量不限。这里新点的条件方差由原格有限能下界控制。任意多个点都在查询窗中陆续加入后，后来的旧记录也会落在该窗；(3) 的半空间前提不能在同一未分离的历史中反复套用。
