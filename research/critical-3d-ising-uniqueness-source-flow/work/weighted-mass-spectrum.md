# 从实际二点增长记录抽取磁场与质量谱

设 $G$ 为原临界自由态的两点函数，$q(r)=G(\lfloor r\rfloor e_1)$，$Q_R=[-R,R]^3\cap\mathbb Z^3$，$\chi_R=\sum_{Q_R}G$，$B_R=\sum_{Q_R}G^2$。定义
$$
 P=\limsup_{R\to\infty}\frac{\log\chi_R}{\log R},\qquad a=3-P .
$$
原红外上界及三维临界平方泡发散给 $1\le a\le3/2$。在 $a>1$ 时以下质量和公式不需反泡或四叶输入；采用本单元的[绝对异常幂](susceptibility-power-bound.md)可进一步排除 $a=1$。下文构造的尺度概率可以直接用 $q$ 计算。在任一取样极限中，一枚实际场切线的径向核记为 $K(r)$，定标为 $K(1)=1$。当 $a>1$ 时，对这枚核独立抽取两个倾斜 Yukawa 质量后，它们的和服从形状 $2a-2$、速率一的 Gamma 律，且独立于它们所占的比例。若 $P>3/2$ 且采用反泡下界，则同一取样概率下几乎每枚完整场切线均非高斯。这推广了[边际动能稿](../../critical-3d-ising-yang-mills-transfer/work/marginal-kinetic-matching.md)在 $a=3/2$、平方泡慢变下取得的指数质量和。下文使用的反泡图及异常幂是仓内研究输入，尚待独立复核。

## 用原格增长的上极限选尺度

MMS 给 $\chi_R\ge c R^3 q(R)$，也给 $G(x)\le q(c|x|_\infty)$（可减小固定 $c$ 吸收取整）。若 $b<\liminf[-\log q(R)]/\log R$ 且 $b<3$，按壳求和有 $\chi_R\le C_b R^{3-b}$。临界泡图发散给 $P\ge3/2$，否则由 $G(x)\lesssim\chi_{|x|_\infty}/|x|_\infty^3$ 的平方壳和得矛盾。结合上述两侧可得
$$
 a=\liminf_{r\to\infty}\frac{-\log q(r)}{\log r}.
$$
任取 $\epsilon_i\downarrow0$，令 $w(t)=e^{at}q(e^t)$。选 $T_i\to\infty$，使 $w(T_i)\ge e^{-\epsilon_i T_i/10}$、$\epsilon_i T_i\to\infty$。对 $-\infty<t<\infty$ 取概率
$$
 dW_i(t)=Z_i^{-1}e^{-\epsilon_i|t-T_i|}w(t)^2\,dt,\qquad R=e^t.       \tag{1}
$$
因 $\limsup_{t\to\infty}t^{-1}\log w(t)=0$，且 $q\le1$，对每个 $i$ 归一化有限。由 $q$ 单调，在 $[T_i-1,T_i]$ 上积分给 $Z_i\gtrsim w(T_i)^2$。固定 $C$ 时 $W_i(R\le C)\lesssim_C e^{-\epsilon_i T_i}w(T_i)^{-2}\to0$。下文的格观测只在 $R\ge1$ 读取。对任何 $s>0$，尽管 $q$ 为阶梯函数，平移 $t\mapsto t+\log s$ 仍精确给出
$$
 e^{-\epsilon_i|\log s|}
 \ \le\ s^{2a}\,\mathbb E_i\!\left[\left(\frac{q(sR)}{q(R)}\right)^2\right]
 \ \le\ e^{\epsilon_i|\log s|}.                                        \tag{2}
$$

## 取样给出实际场切线且无接触项

在每个 $R$ 同时记录题面以固定窗 $\psi$ 归一的完整场律、以 $q(R)$ 归一的分离点空间核、以及位移协方差测度
$$
 \frac{1}{R^3q(R)}\sum_xG(x)\,\delta_{x/R}.
$$
MMS 的内盒下界给 $\chi_R/(R^3q(R))\ge c$。对 $0<e\le1$ 用边长 $2^{-j}eR$ 的壳和 (2) 的平方根，上界为
$$
 \limsup_i \mathbb E_i\!\left[\frac{\chi_{eR}}{R^3q(R)};\ R\ge1\right]
 \le C_a e^{3-a}.                                                       \tag{3}
$$
具体地，在 $eR\ge1$ 的半径上，各壳的上盖为 $C(2^{-j}e)^3q(c2^{-j}eR)/q(R)$。选最后一档 $2^{-j}eR\in[1,2)$，把中心格点也计入常数倍的这档，随后可将正项延长到无限和。$1\le R<1/e$ 的贡献对固定 $e$ 趋零，因被积函数在此有界。由 (2)，充分晚的各档均能以指数 $3-a-\delta>0$ 的几何级数支配，逐档取上界再求和给 (3)。固定更大盒同理。参考窗方差与 $\chi_R/R^3$ 的比较针对 $R^{-3}\sum_x\psi(x/R)\sigma_x$，故核定标相对于标准场协方差的换算系数及其倒数在概率中紧。[磁场紧性与矩](../input/foundation.md)

于是任一子列还可取联合弱极限。位移测度在每个紧集上的质量紧；用连续小帽及 (3) 令帽半径趋零，原点原子几乎必为零。标准场在 $R\to\infty$ 的各收敛序列有穿孔紧集上一致的径向二点密度极限。把换算系数一并取极限，得到同一枚实际场的协方差到正倍数，单位轴值为一。这一步采用的穿孔空间核收敛及正质量表示，见[径向正质量表示](../../critical-3d-ising-lorentzian/work/positive-shell-jump.md)及[边际动能稿的换算](../../critical-3d-ising-yang-mills-transfer/work/marginal-kinetic-matching.md)。标准场的实际切线性来自 $W_i(R\le C)\to0$ 与原场律紧性。令
$$
 K(s)=s^{-1}\int e^{-(s-1)m}\,\pi_K(dm),\qquad
 \pi_K(dm)=\frac{e^{-m}\rho_K(dm)}{\int e^{-v}\rho_K(dv)} .            \tag{4}
$$
这里 $\rho_K$ 为 Yukawa 质量参数 $m$ 上的谱。每个 $s>0$ 有 $0<K(s)<\infty$。特别地 $s\ge1$ 时，可用有界观测传递 (2)，有 $\mathbb E K(s)^2=s^{-2a}$。$s<1$ 时 Fatou 给 $\mathbb E K(s)^2\le s^{-2a}$，足以作下文的齐次指数选择。

## 两枚质量的和及其角向分布

记 $K_s(r)=K(sr)/K(s)$。对任意 $s\ge1$，在 (2) 的换元中保留有界连续的取样核测试 $\Phi$，得到
$$
 \mathbb E\,\Phi(K)=\mathbb E\big[s^{2a}K(s)^2\Phi(K_s)\big].          \tag{5}
$$
换元的相对误差对非负测试位于 $e^{\pm\epsilon_i|\log s|}$ 之间。固定 $s\ge1$ 时 $q(sR)/q(R)\le1$，故传递带权极限；再按测度相等扩展到有界 Borel 测试。取样也可联立完整场律及其固定倍率伸缩。

从 $\pi_K$ 条件独立抽 $m_1,m_2$，以 $\nu$ 记去条件后的联合概率，$T=m_1+m_2$。$\pi_{K_s}$ 是以 $e^{-(s-1)m}$ 再倾斜 $\pi_K$ 后乘 $s$ 的推前。选择 $\Phi(K)=\int f(m_1,m_2)\pi_K(dm_1)\pi_K(dm_2)$ 于 (5) 中，给
$$
 \int f\,d\nu=s^{2a-2}\int e^{-(s-1)T} f(sm_1,sm_2)\,d\nu .
$$
这对所有有界 Borel $f$ 成立，正测试允许单调逼近。若 $a=1$，取 $f=1$ 即有 $E e^{-(s-1)T}=1$，故 $T=0$、$\pi_K=\delta_0$ 几乎处处。此时所选协方差全为库仑核，切线刚性给出高斯自由场。此端点选择不依赖严格异常幂。以下设 $a>1$。令 $k=2a-2>0$，则 $\lambda=e^T\nu$ 满足 $\lambda(sA)=s^k\lambda(A)$，先得 $s\ge1$，再得其逆。$\lambda$ 在有界集有限且在原点无原子。对任意角集 $D\subset[0,1]$，
$$
 \lambda(0<T\le t,\ m_1/T\in D)=t^k\lambda(0<T\le1,\ m_1/T\in D).
$$
还原 $\nu=e^{-T}\lambda$ 并归一，即得 $T\sim\operatorname{Gamma}(k,1)$，独立于 $m_1/T$。特别地，$\mathbb E[\pi_K(\{0\})^2]=0$，故这些实际切线均在取样几乎处处没有零质量原子。

若取样内一枚核恰为 $K(r)=r^{-b}$，则几乎处处有 $b=a$。事实上变量 $s^{2a}K(s)^2$ 的期望对任何 $s>0$ 至多一；对于 $b<a$ 在 $s\to\infty$ 发散，对于 $b>a$ 在 $s\downarrow0$ 发散，各取可数尺度再用 Fatou。于是即使题面全部切线具有未经统一的齐次协方差，(1) 仍以概率选择指数 $a$ 的原场协方差。若全部切线还均高斯，则反泡前缀界给 $P=3/2$，对应的完整高斯切线由 (1) 以概率选出。[原前缀反泡界](recurrent-interacting-field.md)

## 严格内部指数几乎处处选择非高斯场

本节采用反泡图下界及其推出的 $a>1$。若 $P>3/2$，则 $2a<3$。在 (3) 的同一壳分解中用 (2) 处理 $G^2$，把中心格点计入最后一档，得
$$
 \limsup_i\mathbb E_i\!\left[\frac{B_{eR}}{R^3q(R)^2};\ R\ge1\right]
 \le C_a e^{3-2a}\qquad(0<e\le1).                                     \tag{6}
$$
故极限核在原点附近局部平方可积，格协方差的平方在原点亦无剩余集中。令 $d_R=3-\mathbb E X_{1/R}(\psi)^4$。[原格反泡图界](susceptibility-power-bound.md)给 $d_R\ge c_\psi\chi_R^2/(R^3B_R)$。用 $\chi_R\ge c R^3q(R)$ 及 (6) 的 $e=1$ 得
$$
 \limsup_i W_i(d_R\le v,\ R\ge1)\le C_{a,\psi}v .
$$
按矩收敛及开集 $d<v$ 的 Portmanteau 不等式，任一联合极限中 $\mathbb P(d=0)=0$。这将内部指数的精确 Gamma 质量和落实到取样几乎处处的非高斯场。原先的[非高斯复返选择](recurrent-interacting-field.md)能另选到双向复返场；此处的取样满测度结论不要求该复返性。

实际原格的两点比还满足一个严格的矩界。设 $s>1$ 固定，
$$
 A_i(s)=s^a\,\mathbb E_i[q(sR)/q(R)] .
$$
当 $P>3/2$，
$$
 \left(\frac{2\sqrt{s}}{1+s}\right)^{2(a-1)}
 \ <\ \liminf_i A_i(s)\ \le\ \limsup_i A_i(s)\ \le\ 1 .                \tag{7}
$$
取任一联合极限，$\lambda=s-1$，写 $L_K(v)=\int e^{-vm}\pi_K(dm)$。由 (4) 及 (2)，$\mathbb E L_K(v)^2=(1+v)^{-2(a-1)}$ 对 $v\ge0$ 成立。条件 Cauchy–Schwarz 给 $L_K(\lambda)\ge L_K(\lambda/2)^2$，除非 $\pi_K$ 为点质量，否则严格。单一 Yukawa 协方差且无接触项的实际场由[单质量刚性](relative-momentum-profile.md)必高斯，故本分支几乎处处严格。于是 $s^{a-1}\mathbb E L_K(\lambda)$ 严格大于 (7) 左端。对实现下极限的子列再取联合极限即得严格下界；上界由 (2) 给出。

最后，(7) 的上端也读出一个特定协方差。若同一子列上 $A_i(2),A_i(3)\to1$，则 $K(2)=2^{-a}$、$K(3)=3^{-a}$ 几乎处处。由 (5) 的密度严格正，$K_r$ 与 $K$ 的概率律相互绝对连续，对 $r\ge1$ 成立，对逆伸缩也成立。因此对可数稠密的 $r>0$ 同时有 $K(2r)=2^{-a}K(r)$、$K(3r)=3^{-a}K(r)$。连续性及 $\{2^m3^n:m,n\in\mathbb Z\}$ 稠密迫 $K(r)=r^{-a}$。反向，取样律若只集中在此核，两个 $A_i$ 在其收敛子列即趋一。一般临界模型中这两个原格读数是否同时饱和、其它实际半径是否给相同协方差，以及高阶磁源能否全尺度选择，均仍开放。
