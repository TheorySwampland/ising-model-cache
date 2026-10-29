# 真实 plus-pin 记录的相对熵与独立稀疏实现

日期：2026-10-29（UTC）。第四批研究基线：
`ising-model-cache/main@51f508d6adac2c2e2b56461c02457646da5acf4b`。
状态：本批作者完整推导；未安排独立复核，不声称文献首创。
本稿保持题面原临界自由态、固定非负光滑源及实际方差归一化。

## 结果

此前 PE26 的真实记录律必须包含 all-plus 条件概率的重加权。
本稿没有删除这个精确因子，而是证明在一个明确时间窗口里，整个
记录律与独立记录的距离趋零。这个结论强于少数宏观条件观测的集中。

设下文的平方相关预算为

$$
\mathfrak b_R=\sum_{i,j}w_{R,i}w_{R,j}G(i,j)^2.
\tag{PP1}
$$

它不是 Binder 亏损 $B_R$。真实记录 $\pi_{R,t}$ 的各单点边缘记为
$q_{R,i}(t)=\pi_{R,t}(i\in A)$。本稿证明

$$
\boxed{
D\!\left(\pi_{R,t}\middle\|
      \bigotimes_i\operatorname{Bernoulli}(q_{R,i}(t))\right)
\le\frac{t^2}{4}\mathfrak b_R,
\qquad \mathfrak b_R\le C_f\chi_R^{-1/2}\longrightarrow0.
}
\tag{PP2}
$$

因此 $t_R^2\mathfrak b_R\to0$ 时，**完整记录集合**渐近独立，
并非只控制固定数目的 pin。若希望 pin 概率无需预先知道实际场中的
磁化，可用完全明确的独立记录

$$
Q_{R,t}^{0}=\bigotimes_i\operatorname{Bernoulli}(1-e^{-tw_{R,i}}).
\tag{PP3}
$$

它满足

$$
\boxed{
D(\pi_{R,t}\|Q_{R,t}^{0})
\le\frac{t^3}{2}M_R+\frac{t^2}{4}\mathfrak b_R.
}
\tag{PP4}
$$

这里 $M_R=\max_{w_{R,i}>0}\mu(X_R\sigma_i)$，已有 $M_R\to0$。
特别地每个固定紧时间区间都适用。通过**相同的真实条件核**
$A\mapsto\mu(\,\cdot\mid\sigma_A=+)$，PP4 同时给原外场自旋律
在整个配置空间上的相对熵与全变差逼近。

再沿同一个独立 pin 出生过程，得到紧时间区间上一致的 quenched
磁化分布流，以及随机 all-plus 形成概率的自平均公式。这提供一个
真正独立的原模型 pin 增长对象，但不证明全部非线性响应位于这个
窗口，更未得到正 Binder 幅度。

## 1. 固定源和实际记录

先固定有限零场铁磁 Ising 图，非零有限源 $w_i\ge0$，
$S=\{i:w_i>0\}$。写

$$
\begin{gathered}
X=\sum_iw_i\sigma_i,\quad \mu X^2=1,\quad
W=\sum_iw_i,\quad c_i=\mu(X\sigma_i),\quad M=\max_{i\in S}c_i,\\
F(t)=\log\mu e^{tX},\quad \mu_t=e^{tX-F(t)}\mu,
\quad \bar m_i(t)=\mu_t\sigma_i,\quad G(i,j)=\mu(\sigma_i\sigma_j).
\end{gathered}
\tag{PP5}
$$

实际无限自由态的结论在固定有限 $S$ 下由自由盒耗尽得到。
对 $A\subset S$ 记 $a(A)=\mu(\sigma_A=+)>0$、$\mu_A=\mu(\cdot\mid\sigma_A=+)$。
采用 [pin-evolution.md](pin-evolution.md) PE26 的精确混合：

$$
\pi_t(A)=\frac{a(A)\mathsf B_t(A)}{e^{-tW+F(t)}},\qquad
\mathsf B_t=\bigotimes_i\operatorname{Bernoulli}(1-e^{-2tw_i}),
\qquad \sum_A\pi_t(A)\mu_A=\mu_t.
\tag{PP6}
$$

其精确单点边缘为

$$
q_i(t)=\frac{1-e^{-2tw_i}}2\,[1+\bar m_i(t)].
\tag{PP7}
$$

PP3 的独立概率是 $1-e^{-tw_i}$，不是 PE26 中未重加权的
$1-e^{-2tw_i}$。两者的强度相差二倍，不能混用。

## 2. 固定终点后验过程和坐标二次变差

固定终点 $u>0$，先取 $\sigma\sim\mu_u$。给定自旋，各坐标独立
产生速率 $2w_i\mathbf1_{\{\sigma_i=+\}}$ 的 Poisson 记录，保留
全部到达时间和重复次数。令 $\mathcal F_s$ 为 $s\le u$ 时的记录，
$A_s$ 为至少出现一次的源点集。[pin-selection.md](pin-selection.md)
PS9–PS13 给真实后验

$$
\mathcal L(\sigma\mid\mathcal F_s)=\mu_{A_s,u-s},\qquad
\mu_{A,h}\propto\mathbf1_{\{\sigma_A=+\}}e^{hX}\mu.
\tag{PP8}
$$

中间边缘不是 $\pi_s$；终点 $A_u$ 才服从 $\pi_u$。
每个坐标均值
$Z_i(s)=\mu_{A_s,u-s}\sigma_i=\mathbb E[\sigma_i\mid\mathcal F_s]$
是真正有界鞅。非负场及 plus pin 给 $0\le Z_i(s)\le1$，其初值
为 $\bar m_i(u)$。可预测记录强度及新 pin 对该鞅的跳跃分别为

$$
\lambda_j(s)=w_j[1+Z_j(s-)],\qquad
\delta_{j,i}(s)=\frac{\operatorname{Cov}_{\mu_{A_s,u-s}}(\sigma_i,\sigma_j)}
                         {1+Z_j(s)}.
\tag{PP9}
$$

已经 pinned 的点仍可有重复 Poisson 到达，但对后验的跳跃为零。
普通 GHS 给后验协方差不超过原零场 $G(i,j)$。故

$$
\begin{aligned}
\operatorname{Var} Z_i(s)
&=\int_0^s\mathbb E\sum_j
 \frac{w_j\operatorname{Cov}_{\mu_{A_v,u-v}}(\sigma_i,\sigma_j)^2}
      {1+Z_j(v)}\,dv\\
&\le s\sum_jw_jG(i,j)^2.
\end{aligned}
\tag{PP10}
$$

初始值是确定的，所以没有额外初始方差。将 PP10 乘以 $w_i$ 求和，
得到全部坐标滤波误差的可积界

$$
\sum_iw_i\operatorname{Var}Z_i(s)\le s\mathfrak b,
\qquad \mathfrak b=\sum_{i,j}w_iw_jG(i,j)^2.
\tag{PP11}
$$

这控制的是原两点函数的平方预算，不需要任何四点幅度下界。

## 3. 路径相对熵和完整记录的渐近独立

令 $P^{[u]}$ 为上述固定终点过程的记录路径律。比较律
$\mathsf Q^{[u]}$ 取独立 Poisson 过程，常速率为

$$
\lambda_i^*=w_i[1+\bar m_i(u)].
\tag{PP12}
$$

这里速率匹配 $P^{[u]}$ 的各坐标平均强度。
有限标记空间上，点过程的似然公式给

$$
\begin{aligned}
D(P^{[u]}\|\mathsf Q^{[u]})
=\mathbb E\int_0^u\sum_i
\left[\lambda_i(s)\log\frac{\lambda_i(s)}{\lambda_i^*}
      -\lambda_i(s)+\lambda_i^*\right]ds.
\end{aligned}
\tag{PP13}
$$

完整依据如下。对实际可预测强度和比较常速率，路径对数密度为
$\sum_i\int\log(\lambda_i/\lambda_i^*)dN_i
-\sum_i\int(\lambda_i-\lambda_i^*)ds$；取期望时，用实际补偿子
$\lambda_i ds$ 替换 $dN_i$。两种强度均在 $[w_i,2w_i]$，源集有限，
所以对数比有界，补偿和换序合法。这个标准点过程公式亦见 [P1]
§7.1–§7.2；本稿的新部分是 PP10–PP11 的 Ising 支付。

对 $x,y\in[1,2]$，二阶 Taylor 公式及 $(x\log x)''=1/x\le1$ 给

$$
x\log(x/y)-x+y\le\frac12(x-y)^2.
\tag{PP14}
$$

应用于 $x=1+Z_i(s)$、$y=1+\bar m_i(u)$。鞅均值不变，
PP11 因而给

$$
\boxed{
D(P^{[u]}\|\mathsf Q^{[u]})
\le\frac12\int_0^u\sum_iw_i\operatorname{Var}Z_i(s)ds
\le\frac{u^2}{4}\mathfrak b.
}
\tag{PP15}
$$

这个估计已经保留全部到达时间、位置和重复次数。数据处理至
$A_u=\{i:N_i(u)>0\}$ 后，比较记录是概率
$1-e^{-uw_i(1+\bar m_i(u))}$ 的独立 Bernoulli 集合。

还可改用具有**精确实际边缘** PP7 的乘积律
$Q_u^{\rm marg}=\bigotimes_i\operatorname{Bernoulli}(q_i(u))$。
任意全支撑乘积律 $\bigotimes_iQ_i$ 都满足

$$
D(\pi_u\|\bigotimes_iQ_i)
=D(\pi_u\|Q_u^{\rm marg})
 +\sum_iD(\operatorname{Bernoulli}(q_i(u))\|Q_i).
\tag{PP16}
$$

所以由 PP15 及非负性得到

$$
\boxed{
D(\pi_u\|Q_u^{\rm marg})\le\frac{u^2}{4}\mathfrak b,
\qquad
d_{\rm TV}(\pi_u,Q_u^{\rm marg})\le u\sqrt{\mathfrak b/8}.
}
\tag{PP17}
$$

全变差距离采用事件概率差的上确界。PP17 左侧 KL 是所有 pin
坐标的 total correlation；维数可随尺度发散。

## 4. 无需场磁化校准的独立出生率

若把路径比较律改为各点常速率 $w_i$ 的独立 Poisson 过程
$\mathsf Q_0^{[u]}$，还可直接写出完整路径密度。令
$N(u)=\sum_iN_i(u)$，则

$$
\frac{dP^{[u]}}{d\mathsf Q_0^{[u]}}
=2^{N(u)}a(A_u)e^{-F(u)}.
\tag{PP18a}
$$

给定自旋时，各点的 Poisson 密度比相乘为
$2^{N(u)}\mathbf1_{\{\sigma_{A_u}=+\}}e^{-uX}$；在 $\mu_u$ 下
平均即证 PP18a。它也直接检验了比较出生率中的因子。
使用 PP14 的 $y=1$，路径熵满足

$$
\begin{aligned}
D(P^{[u]}\|\mathsf Q_0^{[u]})
&\le\frac12\int_0^u\sum_iw_i\mathbb E Z_i(s)^2ds\\
&\le\frac u2\sum_iw_i\bar m_i(u)^2+\frac{u^2}{4}\mathfrak b.
\end{aligned}
\tag{PP18}
$$

正场 GHS 给 $\bar m_i(u)\le uc_i$，并且
$\sum_iw_i c_i=1$。因此

$$
\sum_iw_i\bar m_i(u)^2\le u^2\sum_iw_ic_i^2\le u^2M.
\tag{PP19}
$$

PP18 推到终点集合即得 PP4。更精细的第一项
$u\sum_iw_i\bar m_i(u)^2/2$ 也可直接保留。记

$$
\epsilon_R(t)=
\sqrt{\frac{t^3M_R}{4}+\frac{t^2\mathfrak b_R}{8}}.
\tag{PP20}
$$

则 $d_{\rm TV}(\pi_{R,t},Q_{R,t}^0)\le\epsilon_R(t)$。
这一区分很重要：匹配实际单点概率时只需 $t^2\mathfrak b_R\to0$；
完全明确、未经场磁化校准的出生率还需支付 $t^3M_R$。

## 5. 原临界源的平方相关预算与时间范围

取原临界自由态中的固定非负紧支光滑 $f$，
$w_{R,i}=f(i/R)/\sqrt{V_R}$。SS12–SS13、PB21–PB25 已给

$$
V_R\asymp_fR^3\chi_R,\quad
W_R\|w_R\|_\infty\le C_f/\chi_R,\quad
M_R\le C_f\sqrt{\chi_R/R^3},\quad cR\le\chi_R\le CR^2.
\tag{PP21}
$$

三维原模型的红外点态界为 $G(z)\le C/(1+\|z\|_\infty)$。
对任意 $r\ge1$，将 PP1 分为近、远两部分。近部使用
$\sum_{\|z\|\le r}G(z)^2\le C(r+1)$，远部使用
$G(z)^2\le(C/r)G(z)$，得到

$$
\begin{aligned}
\mathfrak b_R
&\le W_R\|w_R\|_\infty
       \sum_{\|z\|_\infty\le r}G(z)^2
   +\frac Cr\sum_{i,j}w_{R,i}w_{R,j}G(i,j)\\
&\le C_f\left(\frac{r+1}{\chi_R}+\frac1r\right).
\end{aligned}
\tag{PP22}
$$

选 $r=\lceil\sqrt{\chi_R}\rceil$，即得 PP2 的
$\mathfrak b_R\le C_f\chi_R^{-1/2}$。
此处不需要更强的 susceptibility 指数下界，也没有把平方相关预算
等同于四点亏损。

明确的充分窗口为

$$
\begin{array}{ll}
Q_{R,t}^{\rm marg}:&t_R=o(\chi_R^{1/4}),\\[2pt]
Q_{R,t}^{0}:&
t_R=o\!\left(\min\{(R^3/\chi_R)^{1/6},\chi_R^{1/4}\}\right).
\end{array}
\tag{PP23}
$$

例如仅用 PP21 的粗界，$t_R=o(R^{1/6})$ 就足以保证第二个比较。
对每个固定 $T$，两种比较都统一于 $0\le t\le T$；PP20 给
$\sup_{t\le T}\epsilon_R(t)\le C_{f,T}R^{-1/4}$。

没有证明第三批几乎全响应的上端 $W_R\sqrt{\eta_R}$ 属于 PP23。
也没有由 PP2 推出 $\mathfrak b_R=o(B_R)$。这两个比较若未另行支付，
不能将独立记录替换用于整个响应时间轴。

## 6. 整个自旋配置的独立 plus-pin 实现

对任意比较记录律 $Q_t$，定义联合律及其自旋边缘

$$
\widetilde J_t(dA,d\sigma)=Q_t(dA)\mu_A(d\sigma),\qquad
\widetilde\mu_t=\sum_AQ_t(A)\mu_A.
\tag{PP24}
$$

实际联合律为 $J_t(dA,d\sigma)=\pi_t(dA)\mu_A(d\sigma)$。
两者共享真实条件核，因此相对熵链式公式和数据处理给

$$
\boxed{
D(\mu_t\|\widetilde\mu_t)
\le D(J_t\|\widetilde J_t)=D(\pi_t\|Q_t),
\qquad d_{\rm TV}(\mu_t,\widetilde\mu_t)
\le d_{\rm TV}(\pi_t,Q_t).
}
\tag{PP25}
$$

联合律的 TV 距离实际上也等于记录的 TV 距离，因为记录坐标保留。
于是 PP17 或 PP4 直接成为完整自旋实验的误差。这个结论覆盖所有
有界配置观测，不限于 $X_R$，也不限于预先选定数量的平滑探针。

特别地，先按完全明确的 PP3 独立选择稀疏位置，再在原模型中将
这些位置固定为 plus 并取其条件律，就在 PP23 的第二窗口内实现
原 $e^{tX_R}$ 外场实验，误差至多 PP20。
条件 Ising 律本身仍是一个集体对象；本稿没有提供高效抽样算法，
也没有将其替换为独立自旋。

## 7. 随机 all-plus 形成概率的自平均

对 PP3 有一个精确密度，所有常数均可直接检查：

$$
\boxed{
\frac{\pi_t(A)}{Q_t^0(A)}
=e^{-F(t)}a(A)\prod_{i\in A}(1+e^{tw_i}).
}
\tag{PP26}
$$

证明只需把两种集合概率写成
$\pi_t(A)=a(A)e^{-tW-F(t)}\prod_{i\in A}(e^{2tw_i}-1)$ 和
$Q_t^0(A)=e^{-tW}\prod_{i\in A}(e^{tw_i}-1)$。

令

$$
C_R(t,A)=2^{|A|}\mu(\sigma_A=+),\qquad
H_R(t,A)=e^{-F_R(t)}C_R(t,A).
\tag{PP27}
$$

$H_R$ 不依赖 pin 的具体顺序。PP26 的密度记为 $L_R$；则
$H_R=L_R\prod_{i\in A}2/(1+e^{tw_i})\le L_R$。用
$1-\prod_i(1-d_i)\le\sum_id_i$、
$1-2/(1+e^h)=\tanh(h/2)\le h/2$ 和 PP7 的 $q_i(t)\le2tw_i$，有

$$
\begin{aligned}
\mathbb E_{Q_{R,t}^0}|H_R-1|
&\le2d_{\rm TV}(\pi_{R,t},Q_{R,t}^0)
       +\mathbb E_{\pi_{R,t}}\left[1-\prod_{i\in A}\frac2{1+e^{tw_i}}\right]\\
&\le2\epsilon_R(t)+t^2\sum_iw_{R,i}^2
\le2\epsilon_R(t)+t^2\mathfrak b_R.
\end{aligned}
\tag{PP28}
$$

因此独立随机位置的 all-plus 形成概率，在移除显然的 $2^{-|A|}$
成本后，自平均到**实际原模型**的有限源配分函数 $e^{F_R(t)}$。
这不是将 $F_R$ 先验取为二次函数；Gaussian 与非 Gaussian 分支
都包含在公式中。

还可沿一个共同的独立出生过程取 $A_t^0$：每个点以速率 $w_{R,i}$
独立到达，首次到达后保留。$C_R(t,A_t^0)$ 随 $t$ 非减，因为增加
一个 plus pin 时乘以 $2\mu_A(\sigma_i=+)=1+\mu_A\sigma_i\ge1$。
另一方面 $F_R'(t)\le t$，所以 $e^{F_R(t)}$ 在固定 $[0,T]$ 上
具有统一 Lipschitz 常数。对有限时间网格使用 PP28，再用单调夹逼，
得到

$$
\boxed{
\sup_{0\le t\le T}
\left|\log\!\left[2^{|A_t^0|}\mu(\sigma_{A_t^0}=+)\right]-F_R(t)\right|
\xrightarrow[ R\to\infty]{Q^0\text{-prob.}}0
\quad(T<\infty).
}
\tag{PP29}
$$

取对数无近零问题：两边取对数前都至少为一。

## 8. 同一个独立 pin 过程实现紧时间上的条件分布流

令 $\mathcal L_{R,A}(X_R)$ 为原 hard-pin 条件下的标量分布，
$\mathcal L_{R,t}(X_R)$ 为实际外场分布。沿上一节的同一个
$A_t^0$，本稿得到

$$
\boxed{
\sup_{0\le t\le T}
W_1\!\left(\mathcal L_{R,A_t^0}(X_R),\mathcal L_{R,t}(X_R)\right)
\xrightarrow[ R\to\infty]{Q^0\text{-prob.}}0
\qquad(T<\infty).
}
\tag{PP30}
$$

这里是 Wasserstein-1 距离，不是随机条件律本身的 TV 断言。
证明分为两个已支付的步骤。

首先固定一个 $t$。PS47–PS51 的 quenched 有界 Lipschitz 集中与
固定矩截断，给 $\pi_{R,t}$ 下相同的 $W_1\to0$ 依概率结论。
具体地，精确混合的实际场分布有统一中心化次高斯尾，条件二阶矩
尾部在平均中受控；在紧区间上用有限 Lipschitz 网，区间外用该
二阶矩尾支付，即把 PS 的 BL 收敛提升为 $W_1$。条件均值变化由
$r_t\le M_RF_R'(t)\to0$ 支付。这个事件仅依赖 $A$，所以 PP4 将
固定时刻的结论原样转给 $Q_{R,t}^0$。

其次，条件分布随 $A$ 按随机序非减；实际场分布随 $t$ 也如此。
故两个同方向时间点之间的 $W_1$ 恰为其均值差，且实际均值满足
$0\le F_R'(t)-F_R'(s)\le t-s$。
给定时间网格步长 $\delta$，记网格上最大分布误差为 $e_R$。
在任意相邻网格区间，利用这两个单调性及均值误差至多 $W_1$，可得

$$
\sup_{0\le t\le T}W_1(\mathcal L_{R,A_t^0},\mathcal L_{R,t})
\le3e_R+2\delta.
\tag{PP31}
$$

固定网格的 $e_R\to0$ 依概率，再令 $\delta\downarrow0$，即证 PP30。
没有将各个不同终点的后验桥错误拼接成一条 $\pi_t$ Markov 路径；
共同的路径在此是明确定义的独立出生过程。

## 9. 对正非线性响应与原题的范围

上述结果解决了一个此前不能省略的统计成本：在 PP23 的窗口里，
实际全体 pin 记录之间的依赖可以按相对熵支付；在更明确的子窗口，
可直接使用出生率 $w_{R,i}$ 的独立位置。它们的形成概率和条件
磁化分布流自平均到真实磁场实验。

这不把条件 Ising 律的响应变成局部响应。每个独立 pin 集仍通过
原临界相互作用产生一个集体条件律。第三批的全时间非线性测度
总质量趋一，但可能主要落在 PP23 之外；即便只用固定时间，独立
出生也没有给其条件第三累积量的正下界。

同样，PP25 的全变差不能无条件转移 $W_R$ 量级的无界响应观测或
无限时间积分。[response-record.md](response-record.md) 另行在
真实响应加权法则下支付记录偏置；不能用本稿普通记录的独立性
代替那里的论证。剩下的实质问题仍是固定时间捕获，或原电流的
正集体接触幅度。原始非高斯共形极限命题保持未解。

## 来源和已尝试路线

- [R1] 本单元 [pin-evolution.md](pin-evolution.md)，PE26–PE28：
  正确重加权记录、反向条件自旋表示及精确单点概率。
- [R2] 本单元 [pin-selection.md](pin-selection.md)，PS9–PS25、
  PS47–PS51：固定终点后验桥、GHS 坐标比较及 quenched 集中。
  本稿新增的是全部坐标平方相关预算及路径 KL，由此控制整个记录。
- [R3] 本单元 [source-separation.md](source-separation.md)，
  SS12–SS13，以及 [pin-budget.md](pin-budget.md)，PB21–PB25：
  原源方差、行和和 susceptibility 的明确估计。
- [P1] R. Atar and T. Weissman, *Mutual Information, Relative Entropy,
  and Estimation in the Poisson Channel*,
  [arXiv:1101.0302](https://arxiv.org/abs/1101.0302)，§7.1 的
  Theorem 7.6 及 §7.2 的 (91)–(96)。读取原始论文，采用其标准
  可预测强度相对熵公式；PP13 已在本有限标记设置下写出完整理由。
- 普通 GHS、FKG 与三维红外界的原始来源沿用 R1–R3 的来源账本。
  这里仅使用非负剩余场与 plus pin；不需要在混合符号场中扩展 GHS。

本批还检查了源—零点重心和 FK 子簇按质量继承符号的方向：两者
在 Phase 1 已有完整证明，未重记为本稿结果。有限维路径熵在固定
源下取自由态极限可直接通过实际有限自旋边缘建立；记录数、条件
概率与点过程强度均保持上述定义。没有额外改变原边界态或源剖面。
