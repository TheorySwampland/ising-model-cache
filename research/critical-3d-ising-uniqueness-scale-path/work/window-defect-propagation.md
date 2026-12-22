# 一个窗的缺口控制有符号磁源的复零点和首个非高斯修正

设 $Y=X_a(f)$，$V_a(f)=\mathbb E Y^2$，$\kappa_{j,a}(f)$ 为其累积量，$d_a=3-\mathbb E X_a(\psi)^4$。所有归一化采用原来的 $b(a)$。相邻的[多尺度磁化稿，式 (3)](../../critical-3d-ising-uniqueness-source-flow/work/scale-averaged-fourth-response.md)已经给出非负磁源的四槽 Hölder 界，并用平移覆盖证明原窗零缺口识别高斯切线。这里将其用于所有实 Schwartz 磁源的生成函数，给出复零点排除半径和比较非高斯首项后的跨格距误差。全程使用原格距的真实方差。

## 从正窗覆盖到有符号源

用边长 $1/2$ 的固定物理立方体网格 $\mathcal B$ 定义 $N(f)=\sum_{B\in\mathcal B}\sup_{x\in B}|f(x)|$。该量在有界 Schwartz 集上一致有界。对所有充分小的格距，每一格盒都能用一个格点平移后的 $\psi$ 支配，因为 $\psi$ 的平台含有单位立方体。令 $B_a(P,Q,H,J)=-\kappa_{4,a}(P,Q,H,J)$。源记法中每槽表示相应的归一化磁化。对非负的四个源 $B_a$ 逐格非负，而且
$$
 B_a(P_1,P_2,P_3,P_4)\le \prod_i B_a(P_i,P_i,P_i,P_i)^{1/4}.
$$
后式的输入是原格在零外场处的协方差极大性，它给出固定另外两个非负槽后对剩余两槽的半正定性，再作 Cauchy–Schwarz。用上面的平移覆盖、四线性及平移不变性，得到
$$
 |B_a(f_1,f_2,f_3,f_4)|\le d_a\,\prod_i N(f_i).                  \tag{1}
$$
特别是 $B_a(|f|,|f|,|f|,|f|)\le N(f)^4 d_a$。普通双线性 Cauchy–Schwarz 同样给 $V_a(|f|)\le N(f)^2$。可先截断到有限个盒再取极限。

## 所有高阶累积量与复零点

对正源 $q$，Lee–Yang 乘积给出，对每个 $m\ge2$，
$$
 \frac{|\kappa_{2m,a}(q)|}{(2m)!}
    =\frac1m\sum_j t_j^m
    \le \frac1m\left[\frac{B_a(q,q,q,q)}{12}\right]^{m/2},
 \qquad t_j\ge0,\quad 12\sum_j t_j^2=B_a(q,q,q,q).
$$
高斯因子只贡献二阶项。这里采用正源的[修正 Lee–Yang 输入](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/gaussian-detection-repair.md)。为处理任意实 $f=f_+-f_-$，写 $q_s=f_++s f_-$。在 $0\le s\le1$ 上 $q_s\le |f|$，故上界可统一取成 $[N(f)^4d_a/12]^{m/2}/m$。累积量 $\kappa_{2m,a}(q_s)$ 是 $s$ 的至多 $2m$ 次实多项式。Chebyshev 极值不等式将 $s=-1$ 的值控制为区间内上确界的 $|T_{2m}(-3)|\le(3+\sqrt8)^{2m}$ 倍（仿射映射 $[0,1]$ 到 $[-1,1]$）。因此取 $L_f=(3+\sqrt8)N(f)/12^{1/4}$，
$$
 \frac{|\kappa_{2m,a}(f)|}{(2m)!}
 \le \frac{(L_f^2\sqrt{d_a})^m}{m},\qquad m\ge2.                 \tag{2}
$$
也可用零场 Ising 的 Ursell 符号定理直接把每阶有符号累积量的绝对值支配于正包络的同阶累积量。若定理按不同点陈述，给每个重复标签附一个独立叶自旋，先在不同叶点应用定理，再令各附着键趋于无穷，即恢复原重复标签的累积量。这条路线可将 $L_f$ 取为 $N(f)/12^{1/4}$；上面的多项式推导仅用单正源的 Lee–Yang 乘积。[Shlosman 的符号定理](https://doi.org/10.1007/BF01221652)

奇数阶皆为零；共同正源矩界保证有符号源的 MGF 是整函数。式 (2) 使在 $z=0$ 取值为零的对数 Taylor 级数在 $L_f|z|d_a^{1/4}<1$ 内收敛；将此级数指数化并用恒等定理，得到整个该圆盘内 MGF 均非零。$d_a=0$ 时所有四阶以上的累积量为零。

写 $v=L_f^2 |z|^2\sqrt{d_a}<1$。对数在这个圆盘内有一致的余项界
$$
 \left|\log\mathbb E e^{zX_a(f)}
       -\tfrac12 z^2 V_a(f)-\tfrac1{24}z^4\kappa_{4,a}(f)\right|
 \le \frac{v^3}{3(1-v)} .                                         \tag{3}
$$
更一般地，截到 $2m$ 阶后只需 $v^{m+1}/[(m+1)(1-v)]$。这在源强随格距增大时仍付清误差，只须保留相应的 $v$。对固定 $z$ 和 $f$，普通同方差高斯近似误差为 $O_{f,z}(d_a)$；所有格距可用[修正的正源 Wick 缺口界](../input/foundation.md)直接写成 $|z|^4e^{|z|^2V_a(|f|)/2}N(f)^4 d_a/24$。去掉实际四阶项后，对数响应的误差降至 $O_{f,z}(d_a^{3/2})$。有限组探针取实线性组合，以上常数在系数和 $N(f)$ 一致有界时统一。

## 两个格距的比较与未付项

若两个起点的 $d_a,d_b$ 都足够小，对任一固定复源强 $z$，两份真实对数响应之差满足
$$
 \log\frac{\mathbb E e^{zX_a(f)}}{\mathbb E e^{zX_b(f)}}
 =\tfrac12 z^2[V_a(f)-V_b(f)]
   +\tfrac1{24}z^4[\kappa_{4,a}(f)-\kappa_{4,b}(f)]
   +O_{f,z}(d_a^{3/2}+d_b^{3/2}).                                 \tag{4}
$$
对数取两份从 $z=0$ 延拓的分支之差。在单条 $d_a\to0$ 的序列上，将去掉同格距二次项的对数响应除以 $d_a>0$，其首阶差仍完全由原场的四阶张量决定，余量为 $O_{f,z}(\sqrt{d_a})$。归一化 $\kappa_{4,a}(\psi)/d_a=-1$ 使这项修正有非零基准。式 (1)–(4) 控制高阶误差；是否有 $d_a\to0$ 的晚尺度，以及实际协方差和归一化四阶张量能否选出共同极限，均须另证。上述首阶展开也不假定 $d_a$ 始终趋零。
