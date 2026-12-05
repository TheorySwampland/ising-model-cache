# 一枚普通无序侧 FK 簇的体量与齐次实场割线

设三维最近邻 Ising 的 $\beta<\beta_c$，$\chi=\chi_\beta$，在无限体积零场自由 FK 中只取原点所属簇 $C_0$，$N=|C_0|$，$EN=\chi$。记 $u_r=\sum_{Q_r}G_{\beta_c}(0,x)$。仍以 $\ell=\ell_\beta$ 表保住 $0.9\chi$ 的最小半宽。固定 $K\ge4$，$R=\lceil K\ell\rceil$、$Q=Q_R$、$W=|Q|$，取
$$
 S=\sqrt{W u_{2R}},\qquad
 \delta=1-\chi^{-1}\sum_{x\in Q}G_\beta(0,x)\le0.1,\qquad
 \overline\Phi(z)=\Pr\{\mathcal N(0,1)>z\}.
$$
若精确临界场的每个标度子列都高斯，则对任何固定 $z>0$，
$$
 \limsup_{\beta\uparrow\beta_c}
 \left[\frac{E_\beta(N-zS)_+}{\chi}
              -\delta-(1-\delta)\,2\overline\Phi(z)\right]\le0.     \tag{1}
$$
只需一枚**普通、未经偏置的零场暖 FK 原点簇**。例如 $z=2$ 时右边的容许份额至多 $0.1+0.9\cdot2\overline\Phi(2)<0.141$。沿一列 $E(N-2S)_+\ge0.15\chi$ 就足以给三维临界非高斯子列。下面给定量形式，不预设 $\chi/u_{2R}$ 的下盖。[实际暖温磁窗与匀场割线](warm-magnetic-field-scale.md)

## 有限块的割线损失可以按比例送回匀场

写 $F=\sum_{x\in Q}\sigma_x$、$V=E_\beta F^2$、$d=-\kappa_{4,\beta}(F)/V^2$，$0< V\le W\chi$、$V\le S^2$。在所有离边界至少 $\ell$ 的站，盒内行和至少为 $0.9\chi$，故 $V/(W\chi)\ge c_K>0$。令 $r_Q(t)=\langle F\rangle_{\beta,t\mathbf1_Q}/(tV)$。在补集从零逐步加回匀场，GHS 使每条磁导至多为零场两点。因而对所有 $t>0$，
$$
 1-\frac{m_\beta(t)}{t\chi}
       \ge \frac{V}{W\chi}[1-r_Q(t)] .                              \tag{2}
$$
确实 $0\le Wm_\beta(t)-\langle F\rangle_{\beta,t\mathbf1_Q}
\le t\sum_{x\in Q,y\notin Q}G_\beta(x,y)=t(W\chi-V)$。无需先把未覆盖的两点份额做好到小于待测的磁损。实轴 Lee–Yang 乘积还给
$$
          1-r_Q(t)\ge\frac{t^2V}{6(1+t^2V/2)}\,d.                   \tag{3}
$$
若 $\alpha_j>0$ 是 $F$ 的正虚零点高度，$V=2\sum_j\alpha_j^{-2}$、$dV^2=12\sum_j\alpha_j^{-4}$，而 $r_Q(t)$ 是 $1/(1+t^2\alpha_j^{-2})$ 按 $2\alpha_j^{-2}/V$ 的加权平均。用 $\alpha_j^{-2}\le V/2$ 即得。

## 给固定原点簇换一个连续号

令 $n_C=|C\cap Q|$，$n=|C_0\cap Q|$，$A=En=G_\beta(0,F)=(1-\delta)\chi$。在普通 FK 整图上以 $n/A$ 倾斜，即得固定原点簇的一次体量偏置。其余物理簇仍各取独立公平号，原点簇的号另取 $U\sim{\rm Unif}[-1,1]$，独立于整图及所有其余号。记
$$
             Y=\frac{U n+\sum_{C\ne C_0}\epsilon_C n_C}{\sqrt V}.
$$
给定分割及其余全部号，$Y$ 的条件律是长 $2n/\sqrt V$ 的均匀区间。因此对任意 $z>0$，
$$
             \Pr(|Y|\le z)\le E_*\min(1,z\sqrt V/n),\qquad
             \frac{E(n-z\sqrt V)_+}{A}
                        \le \Pr(|Y|>z).                              \tag{4}
$$
偏置态中 $n$ 正。将原点号从 $-1$ 翻至 $+1$，对可微测试函数 $g$ 积分该翻差，得到 $E[\sigma_0 g(F/\sqrt V)]=(A/\sqrt V)E[g'(Y)]$。对一般两个不同的观测，这里使用的是混合源；只需一个物理根带连续号。

有一个对所选观测点一致的分布上盖
$$
 \sup_y\big|\Pr(Y\le y)-\Phi(y)\big|\le C d^{1/4},                 \tag{5}
$$
$\Phi=1-\overline\Phi$。详证如下。取 $X=F/\sqrt V$、$b_j=1/(V\alpha_j^2)$，$\sum b_j=1/2$，$\max b_j\le\sqrt{d/12}$。记 $r_0(w)=\langle\sigma_0\rangle_{\beta,w\mathbf1_Q}$。上述混合积分给出
$$
 \phi_Y(t)=\phi_X(t)\,
      \frac{r_0(it/\sqrt V)}{(it/\sqrt V)A}.
$$
混合 Lee–Yang 正谱把最后一项写成 $(1-t^2 b)^{-1}$ 的概率平均；其非零支撑均来自同一 $Z_F$ 的零点，允许有的零点在该比值中抵消。若谱表示保留零处质量，对应常数一。该支撑性质由混合比的分子整、分母 $Z_F$ 及正谱的无抵消直接得到。可先在有限图取正源（含零系数），再固定 $Q$ 自由耗尽，所有估计一致。[混合源的正谱与实轴读数](../../critical-3d-ising-conformal-limit-phase-2-session-4/work/mixed-source-response.md)

当 $|t|\le c d^{-1/4}$ 时 $t^2\max b_j\le1/2$。由 $\phi_X(t)=\prod_j(1-t^2 b_j)$，
$$
 |\phi_X(t)-e^{-t^2/2}|\le C d t^4 e^{-t^2/2},\qquad
 1\le \frac{r_0(it/\sqrt V)}{(it/\sqrt V)A}\le1+C t^2\sqrt d .
$$
第一项用 $0\le-\log(1-x)-x\le Cx^2$，第二项在相同的无零区用混合正谱。因而 $|\phi_Y(t)-e^{-t^2/2}|\le C(dt^4+\sqrt d\,t^2)e^{-t^2/2}$。Esseen 平滑不等式取截频 $c d^{-1/4}$，积分该差除以 $|t|$，误差至多 $C(\sqrt d+d+d^{1/4})$。$d\le2$，证 (5)。原正场下各个 FK 簇的分布可以集体倾斜；(4)–(5) 直接使用零场等式保住了这项影响。

## 从单簇的平均超额回到真实场强

由 (4)、(5) 及 $S\ge\sqrt V$，
$$
 \frac{E(N-zS)_+}{\chi}
      \le \delta+(1-\delta)\,[2\overline\Phi(z)+C d^{1/4}].          \tag{6}
$$
这里用 $E(N-n)=\delta\chi$，正部函数的 Lipschitz 常数为一。若 (1) 方括号沿一列至少为 $\eta>0$，即有 $d\ge c\eta^4$。同一条件给 $E(n-zS)_+\ge\eta\chi$。另一方面，
$$
 E n^3\le E[\sigma_0 F^3]\le3AV,\qquad
         (x-a)_+\le 4x^3/(27a^2)\quad (a>0).
$$
首个不等式在同一普通 FK 分割先作号平均，所得是 $3n\sum_C n_C^2-2n^3\ge n^3$；第二个是普通 Lebowitz 交叉配对。故 $V/S^2\ge c z^2\eta$。在 (2)–(3) 选实际匀场 $t=1/S$，得
$$
             1-\frac{m_\beta(1/S)}{\chi/S}
                         \ge c_K z^2\eta^5.                          \tag{7}
$$
$S\asymp_K\sqrt{\ell^3 u_\ell}$。也可直接将本块的 $dV^2$ 由增加耦合转给临界，放在覆盖 $Q$ 的固定倍非负光滑窗内，临界方差至多 $C_K S^2$。于是那枚临界窗的归一缺口至少为 $c_K z^4\eta^6$。这既证明 (1)，也说明检验不依赖另一个未证的暖临界振幅比较。固定份额的割线下降足够；(7) 单独并不保证下降恰好达到 $1/2$。

若能直接记录 $n$ 的偏置尾，(4)–(5) 给任意 $L>z>0$ 的必要上盖
$$
      \Pr_*\{n\ge L\sqrt V\}
             \le \frac{2\overline\Phi(z)+Cd^{1/4}}{1-z/L}.          \tag{8}
$$
例如 $L=2$、$z=1.5$，小缺口时右侧趋于 $8\overline\Phi(1.5)<0.535$。要用暖单位的这一偏置读数直接返回临界，可在同一事件中另要求 $n\ge aS$，$a>0$ 固定。若概率超过 $0.535$ 一个固定量，$E_*n^2\le3V$ 将像 (7) 一样校准 $V/S^2$。式 (1) 已将这种校准包含在单枚普通整簇的读数内。该读数是否在三维暖温实际越过门槛仍待证明。

## 固定分位簇体量可以令真实匀场恰好减半

若取 $K$ 充分大使 $V/(W\chi)\ge0.85$，还有只需一次普通整图报告的充分条件。假设沿暖温列有固定 $a>0$ 使
$$
 \Pr_\beta\!\left\{\exists C\quad
     0.98\sqrt V\le n_C\le1.02\sqrt V,\quad n_C\ge aS\right\}\ge0.95.
                                                                         \tag{9}
$$
则 $H_{1/2}(\beta)\le10/\sqrt V\le C_a/S$。这些数值只是可直接用的一组常数。事实上，对 $t=\pi/(2\sqrt V)$ 的真实特征函数，普通零场赋号给
$$
 \langle\cos(tF)\rangle=E_{\rm FK}\prod_C\cos(t n_C)
                  \le0.05+0.95\sin(0.01\pi)<0.08 .
$$
若第一枚正虚零点至少为 $1.8/\sqrt V$，所有 $x_j=t^2/\alpha_j^2$ 都至多 $q=(\pi/3.6)^2<1$，且 $\sum_j x_j=t^2V/2$。$\log(1-x)/x$ 在 $0\le x<1$ 上递减，Lee–Yang 正乘积遂给
$$
                 \langle\cos(tF)\rangle
                   \ge(1-q)^{1.8^2/2}>0.09 .
$$
故第一零点的方差谱权 $2/(V\alpha_1^2)>2/1.8^2$。改测真正实场 $10/\sqrt V$，(2) 左边至少为 $0.85(2/1.8^2)100/(100+1.8^2)>1/2$。此外 $V=E\sum_C n_C^2\ge0.95 a^2 S^2$，故原场强范数得到所述上盖。此检验的费用与其它簇同时重合或彼此分离无关，它们各自的余弦绝对值都至多一。然而在九成磁量半径的充分大固定倍盒中，真实暖两点的空间分布给最大簇方差份额至多 $1/9+o_K(1)$；条件 (9) 与这一分支不相容。[最大簇的无条件上盖 (1)](warm-cluster-magnetic-support.md)

式 (1) 的单根上盖亦有同图的无条件参照。令 $t=z/\sqrt V$。在真实零场先作 FK 号平均，再用 GHS 于正实场，得到
$$
 E\sinh(t n)\le E[\sigma_0 e^{tF}]
                \le tA\, e^{t^2V/2},\qquad
 \frac{E(n-z\sqrt V)_+}{A}
           \le\frac{2e^{-1-z^2/2}}{1-e^{-2z^2}} .                    \tag{10}
$$
对于 $n\ge z\sqrt V$，有 $(n-z\sqrt V)\le e^{t(n-z\sqrt V)}/(et)$ 且 $e^{tn}\le2\sinh(tn)/(1-e^{-2z^2})$。这证明第二式。当 $z$ 大时，(6) 在块缺口趋零后给 $2\overline\Phi(z)\sim\sqrt{2/\pi}\,z^{-1}e^{-z^2/2}$，比这条普适上盖多省 $1/z$。在 $z=2$ 的原点簇例子里，(10) 给盒内超额至多约 $0.0997A$，而 (6) 在 $d\to0$ 后只允许约 $0.0455A$。

## 用一次普通空间命中代替簇体量测量

任给 $U\subset Q$，记 $a_U=G_\beta(0,U)/A$、$p_U=\Pr_\beta(C_0\cap U\ne\varnothing)$。在同一普通样本，$E[n\mathbf1_{C_0\cap U\ne\varnothing}]\ge G_\beta(0,U)$。对任何 $z>0$，扣去小于 $zS$ 的质量，由 (4)–(5) 有
$$
          a_U\le \frac{zS}{A}\,p_U+2\overline\Phi(z)+Cd^{1/4}.       \tag{11}
$$
若 $(a_U- zS p_U/A)-2\overline\Phi(z)\ge\eta>0$，则 $E(n-zS)_+\ge A\eta$，故同一 $V/S^2\ge c z^2\eta$ 的校准以及 (7) 的固定比例损失仍成立，常数可吸收 $A/\chi\ge0.9$。

例如 $r$ 为最小的半宽使 $G_\beta(0,Q_r)\ge\chi/2$。取 $U=Q_R\setminus Q_{r-1}$；$r$ 以内、$R$ 以外的磁量均已知，故 $Aa_U\ge(1/2-\delta)\chi$。最近邻连通性使 $p_U$ 恰为这枚普通暖簇从原点达到 $\ell^\infty$ 半径 $r$ 的一次一臂率 $p_r$。全高斯因而要求
$$
 \liminf_{\beta\uparrow\beta_c}
   \left[\frac{S p_r}{\chi}
    -\frac{1/2-\delta-(1-\delta)\,2\overline\Phi(z)}{z}\right]\ge0 .
                                                                         \tag{12}
$$
取 $z=1.6$，由 $\delta\le0.1$，后一项至少为 $[0.4-1.8\overline\Phi(1.6)]/1.6>0.188$。沿任何暖温列，若 $p_r\le0.18\chi/S$，故无需抽簇体量或加真实场，即得到上述匀场磁损和临界非高斯子列。一臂的距离由暖两点的半质量指定；$S$ 仍使用能容纳首个九成质量半径的同一盒，不能把两个分位任意对换。
