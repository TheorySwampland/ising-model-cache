# 穿壳 FK 簇的共同颜色与内缘磁化

取两枚固定、非零、非负光滑磁源，记原归一化磁化为 $U=\Psi_R(u)$、$V=\Psi_R(v)$。让 $u$ 位于隔离壳的内侧，$v$ 严格位于外侧。记 $h=E(UV)$、$s^2=EV^2$、$D_{13}=-\kappa(U,V,V,V)$。在一份普通零场 FK 键图中，可以只取**既碰到壳内缘又碰到外源的簇**，合并它们在内缘的实际接触点。把这些点以原来的跨边耦合置正，其余边界取自由，所得内盒磁化上盖这群簇的联合颜色影响。由此得到原四点的有限尺度下界 (4)，以及只用外磁化正负号的判据 (6)。若这两个固定磁源的联合极限是高斯，该随机边界响应还必须满足 (7) 给出的整族尾部下界。[原场及其归一化](../input/problem.md) · [此前的单簇翻号判据](shell-cluster-threshold.md)

## 一群簇同时改变内缘颜色

令 $D$ 是格点壳的补集中包含 $u$ 的有限内分量。其外邻点集 $I=\{i\notin D:i\sim x\text{ 对某个 }x\in D\}$ 完整包含在壳中。对 $T\subset I$ 置
$$
 j_T(x)=\beta_c\#\{i\in T:i\sim x\},\qquad
 a(T)=\langle U\rangle_{D,j_T},\qquad x\in D .
$$
右侧是自由内盒，只在邻接 $T$ 的点加入所示外场。$a(\varnothing)=0$，且 $a(T)$ 随 $T$ 增大。给整个壳的原条件均值 $m=E[U\mid\sigma|_S]$ 只读 $I$ 上的自旋。如果某组 $T$ 的颜色全由负改正，保持其余颜色任意不动，$m$ 的增量介于 $0$ 与 $2a(T)$ 之间。下界来自单调性。对上界，内盒两组场恰为 $g+j_T$ 和 $g-j_T$，其中 $g$ 是其余内缘颜色所给的共同有符号场。Ding–Song–Sun 定理 1.1 逐个内点将磁化差上盖于 $g=0$ 时的差。以非负 $u$ 求和、自旋翻转即得上界。这一估计一次处理整个 $T$，即使同一内点邻接多个被翻转点也成立。[Ding–Song–Sun，定理 1.1](https://arxiv.org/abs/2107.09243)

给定普通 FK 键图 $\omega$，写 $\epsilon_C$ 为各簇的独立公平颜色，$v_C=b_R\sum_{x\in C}v(x/R)$，$T_C=C\cap I$。定义
$$
 J=\{C:T_C\ne\varnothing,\ v_C>0\},\qquad T=\bigcup_{C\in J}T_C,\qquad
 X=\sum_{C\in J}v_C\epsilon_C,\qquad Y=\sum_{C\notin J}v_C\epsilon_C .
$$
在给定键图的颜色空间中，$X,Y$ 独立且对称，$V=X+Y$。把 $m$ 在 $J$ 以外的颜色积分掉，记 $H_\omega(\epsilon_J)=E_\epsilon[m\mid\epsilon_J,\omega]$。它是奇的单调函数，其最大值在 $J$ 全正处，最小值在全负处。令其余内缘颜色在两个端点取相同值，上段估计给两端差至多 $2a(T)$。由奇性得到
$$
                   |H_\omega(\epsilon_J)|\le a(T). \tag{1}
$$
对任意有界外源函数 $g$，最近邻条件独立先给 $E[U g(V)]=E[m g(V)]$。在固定键图中，$m$ 和 $g(V)$ 除 $J$ 外所用的颜色不相交。因此
$$
 E[U g(V)]=E_\omega E_{\epsilon_J}
       \big[H_\omega(\epsilon_J) E_Y g(X+Y)\big]. \tag{2}
$$
特别地，$|E[U\mid V]|\le E[a(T)\mid V]$ 几乎处处。这个条件不等式由对每个非负有界 $g$ 在 (2) 中分别取两个符号得到。所有等式先在有限自由盒成立。固定 $R$ 时所用的自旋和边界点有限，FK 限制到这些点的连通分割随自由耗尽收敛，有限个簇颜色即可积分。于是 (1)–(2) 传到原无限自由态。

## 只测一次外磁化

令 $S_0=\sum_{C\notin J}v_C^2$。对 $g(V)=V$、$V^3$，外部独有颜色的条件矩分别是 $X$、$X^3+3XS_0$。所以任意实数 $\lambda$ 都有
$$
 D_{13}=(3s^2-\lambda)h-
        E_\omega E_{\epsilon_J}\big[H_\omega X(X^2+3S_0-\lambda)\big]. \tag{3}
$$
例如可以先用 $\lambda=0$。以 $[z]_+=\max(z,0)$ 记正部，得到
$$
 \boxed{\quad -\kappa_4(U+V)\ \ge\ 4D_{13}\ \ge
 4\left[(3s^2-\lambda)h-
 E_\omega a(T) E_{\epsilon_J}\{|X|\,|X^2+3S_0-\lambda|\}\right]_+.\quad} \tag{4}
$$
第一个不等式用非负磁源的 Lebowitz 四点符号。在 $\lambda=0$ 时，完全只看键图的上盖可用 $\sqrt{S_1}(\sqrt{3S_1^2-2Q_1}+3S_0)$ 替代内层颜色期望，其中 $S_1=\sum_{J}v_C^2$、$Q_1=\sum_{J}v_C^4$。这是 $E_\epsilon X^4=3S_1^2-2Q_1$ 和 Cauchy–Schwarz 的直接应用。也可由 (2) 给 $EUV^3\le E[a(T)|V|^3]$，再用 $EV^4\le3s^4$，得到较简洁的
$$
 D_{13}\ge 3s^2 [h-3^{-1/4}s\|a(T)\|_4]_+ . \tag{5}
$$

对外部符号，取 $\operatorname{sgn}(0)=0$。给定 $\omega$，定义
$$
 Q(\omega)=\Pr_\epsilon(|Y|<|X|)+\tfrac12\Pr_\epsilon(0<|Y|=|X|).
$$
这是 $E_{\epsilon_J}|E_Y\operatorname{sgn}(X+Y)|$。固定 $X>0$ 时，将 $Y$ 与 $-Y$ 配对即可看出，$X<0$ 时用奇性，$X=0$ 时内期望为零。由 (1)–(2)，$E[U\operatorname{sgn}V]\le E_\omega[a(T)Q(\omega)]$。令 $\Delta=-\kappa_4(U+V)$。在 $s$ 有正下界且两源方差有共同上界的尺度上，用[原磁源正态阈值估计 (7)](shell-cluster-threshold.md) 取 $A=U$、壳减项为零。由全体自旋翻转，$E[U\operatorname{sgn}V]=2E[U{\bf1}_{V>0}]$，包括有零原子的情形。故
$$
 \boxed{\quad \Delta\ \ge\ c_{u,v}\min\!\left(1,
  [\sqrt{2/\pi}\,h/s-E_\omega\{a(T)Q(\omega)\}]_+^5\right).\quad} \tag{6}
$$
与逐簇计算一次翻号的费用相比，(6) 只给整群穿越簇的实际接触点支付一次正边界响应。即使 $a(I)$ 随尺度发散，$a(T)$ 仍可因接触点稀少而较小。当外部独有簇的符号和淹没共享符号和时，$Q$ 还会减少费用。

沿联合高斯子列记 $h\to h_*>0$、$s\to s_*>0$，令 $Z$ 为标准正态。每个固定 $z\ge0$ 均有
$$
 \liminf_R E_\omega[(a(T)-z)_+]\ \ge\ E[((h_*/s_*)|Z|-z)_+] . \tag{7}
$$
确实，对 $g_\ell(V)=\operatorname{sgn}(V){\bf1}_{|V|>\ell}$，(2) 给 $E[U g_\ell(V)]\le E[a(T){\bf1}_{|V|>\ell}]$。于是 $E(a(T)-z)_+\ge E[U g_\ell(V)]-z\Pr(|V|>\ell)$。固定 $\ell=z s_*^2/h_*$，在联合高斯极限用 $E[U_*\mid V_*]=(h_*/s_*^2)V_*$ 即得 (7)。正态无边界原子、原磁化的统一二阶矩容许传递阈值。对 (7) 积分或用 Fatou 引理得到 $\liminf_R\|a(T)\|_p\ge (h_*/s_*)\|Z\|_p$，适用于每个固定 $1\le p<\infty$。原二点已有 $\|a(T)\|_2\ge h/s$，由 (2) 对 $V$ 取 Cauchy–Schwarz 可得。高斯反设对整个随机接触集额外要求 (7) 中每个阈值以上的平均超额。

## 外磁场随机选取穿越簇

取固定 $t>0$，令 $L_\omega(t)=\prod_C\cosh(tv_C)$，用 $E_t^\omega$ 表示键图按 $L_\omega(t)/E_\omega L_\omega(t)$ 加权后的平均。在这个几何上，将两份有偏符号分布分别取为均值 $\pm\tanh(tv_C)$ 的独立簇颜色。逐簇用同一均匀数作单调耦合，则 $J$ 中两份颜色不同的簇集 $K$，条件于键图按概率 $\tanh(tv_C)$ 各自独立选入。定义
$$
 B_R(t)= E_t^\omega E_K\,a\!\left(\bigcup_{C\in K}T_C\right).
$$
在两个有偏颜色空间之间比较 $H_\omega$。对每次耦合样本，保持相同颜色和其余内缘颜色，只须在 $\bigcup_{C\in K}T_C$ 上一起从负改正。由 (1) 的增量证明，两份均值之差至多 $2 E_K a(\bigcup_{C\in K}T_C)$。负偏的均值由奇性正好是正偏的相反数。于是原有场响应满足
$$
 \frac{E[U e^{tV}]}{E e^{tV}}\le B_R(t),\qquad
 D_{13}\ge \frac{6h}{t^2}\left[\frac{ht}{B_R(t)}-1\right]_+\qquad(h>0). \tag{8}
$$
第二式使用同一原响应的混合 Lee–Yang 下界 $ht/(1+D_{13}t^2/(6h))$。$h>0$ 时 $B_R(t)>0$。$K$ 也有原图解释。给外部格点附加正磁场鬼点，物理键的边际因子是 $L_\omega(t)$。给定物理图，簇 $C$ 有归一化前的两种权重，未接鬼点为 $2e^{-2tv_C}$，接上为 $1-e^{-2tv_C}$，所以接上的概率正是 $\tanh(tv_C)$。故 $\bigcup_{C\in K}T_C$ 是被外磁场选中的簇在内缘的接触点。[混合源正谱估计 MR2](../../critical-3d-ising-conformal-limit-phase-2-session-4/work/mixed-source-response.md)

还可在全部 $J$ 上用最大耦合。记 $\nu_{\pm t,J}$ 为前述两种乘积分布，则 (8) 的第一式同时以上盖 $E_t^\omega[a(T)\|\nu_{t,J}-\nu_{-t,J}\|_{\rm TV}]$ 成立。这来自奇函数 $H_\omega$ 的界 (1)。两分布的 Hellinger 亲和度为 $\prod_{C\in J}\operatorname{sech}(tv_C)$，故其总变差至多 $\sqrt{1-\prod_{C\in J}\operatorname{sech}^2(tv_C)}$。这两项可逐键图取较小值再作加权平均。

## 只用原二点指定自由盒边界场

上述随机接触点还能给出一个确定性试验。令 $\theta=\tanh\beta_c$，$g_i=E(\sigma_i V)$。用原零场二点定义
$$
 H_x(t)=\sum_{i\in I:i\sim x}\operatorname{arctanh}\!\big(\theta\min\{1,t g_i\}\big),
 \qquad \mathcal B_R(t)=\langle U\rangle_{D,H(t)} .
$$
对每个 $t>0$，式 (8) 中的 $B_R(t)$ 均可由较大的 $\mathcal B_R(t)$ 替代。特别地，只需一次自由内盒的确定性弱场计算就得到
$$
 -\kappa_4(U+V)\ge \frac{24h}{t^2}
           \left[\frac{ht}{\mathcal B_R(t)}-1\right]_+ . \tag{8a}
$$

在实际加鬼点的 FK 律中，对每条内外跨边 $e=(x,i)$ 记 $\xi_e={\bf1}_{i\leftrightarrow\mathrm{ghost}}$，其均值 $p_i=\langle\sigma_i\rangle_{tV}$。这些指标都是同一 FK 图上的递增函数，所以联合正关联，重复端点亦然。写 $A(\xi)=\langle U\rangle_{D,\sum_e \xi_e\beta_c{\bf1}_x}$。在所有非负场下，GHS 不等式给 $\partial_{h_x}\partial_{h_y}\langle U\rangle\le0$。对两条跨边的场强积分，得到激活任何一条跨边的边际增量 $\delta_e A$ 随其余指标逐坐标不增。因此 $E[\xi_e\delta_e A]\le p_i E[\delta_e A]$。将 $\xi_e$ 单独换成独立的同均值 Bernoulli 只会增加 $EA$。每次替换后，其余原指标的边际仍正关联，连同新加的独立指标也正关联。逐边完成便得 $B_R(t)\le E_{\rm ind}A$。[Griffiths–Hurst–Sherman 的三点不等式](https://doi.org/10.1063/1.1665211)

在其余任意已给的非负场中，记 $m_x=\langle\sigma_x\rangle\ge0$、$c_x=\operatorname{Cov}(U,\sigma_x)\ge0$。在 $x$ 加场 $b\ge0$ 使均值增加 $c_x\tanh(b)/(1+m_x\tanh(b))$，直接展开 $e^{b\sigma_x}$ 即得。一枚独立的 $\beta_c$ 场以概率 $p_i$ 激活时，其平均增量为 $c_xp_i\theta/(1+m_x\theta)$。在该点加确定场 $\operatorname{arctanh}(p_i\theta)$，分子相同，分母降为 $1+m_xp_i\theta$。依次这样替换全部独立跨边，再用原混合响应的上界 $p_i\le \min(1,t g_i)$ 以及磁化单调，即得 $\mathcal B_R(t)\ge B_R(t)$。在 $t=0$ 取一次导数只给穿过 $I$ 的两点 Simon–Lieb 型上界。(8a) 使用整个有限场响应，其中保留了同一自由内盒中的磁化饱和。

## 壳预测能藏在哪一层

在 $p_*>1$ 的方差记录固定前述壳与两个见证源。记 $L_u$ 为全壳自旋的最优线性预测、$F=m-L_u$，并置 $d_R=E[FV]$。原最近邻分解与正交投影给 $d_R=E[(m_u-L_u)(m_v-L_v)]$，其下极限严格为正。固定 FK 键图后，对 $F$ 按簇符号作 Walsh 展开，记 $b_C=E_\epsilon[F\epsilon_C\mid\omega]$。任意确定的壳点 $i$ 满足 $E_\omega b_{C(i)}=E[F\sigma_i]=0$，但
$$
 E_\omega\sum_C b_C v_C=d_R,\qquad
 E_\omega\sum_C b_C^2\ge d_R^2/s^2 . \tag{9}
$$
因为 $V$ 在颜色中恰为一次，任何更高次字符对这个正残差的贡献都为零。按相关系数 $\rho$ 独立重抽各簇颜色之后，$E[F(\epsilon)V(\epsilon^\rho)]=\rho d_R$。式 (9) 的系数可依赖整个随机壳分割。[固定壳的正残差](positive-shell-jump.md) · [固定邻域原自旋函数的投影](local-spin-projection.md)

对任何外阈值 $G_y={\bf1}_{V>y}$，固定 $\omega$ 是公平符号上的半空间。每个符号以概率 $1/(2k)$ 翻转，Peres 定理给门值改变的概率至多 $C k^{-1/2}$，对 $y,\omega$ 及权重均一致。两门之差的均方是 $2\sum_B(1-(1-1/k)^{|B|})\widehat G_y(B)^2$，所以 $|B|>k$ 的 Fourier 质量至多 $C' k^{-1/2}$。对 $E[FG_y]$，全部超过 $k$ 次的簇颜色项加起来的绝对值至多 $C\|F\|_2 k^{-1/4}$。该论证在阈值有原子时仍适用，因为严格半空间的指示可由包含零值的符号门取函数得到。[Peres，定理 1.1](https://arxiv.org/abs/math/0412377)

对整份 $m$ 还有一个可估的颜色翻转费用。记 $\partial_C m$ 为将颜色 $C$ 从负改正引起的半增量。上文逐配置证明 $0\le\partial_Cm\le a(T_C)$。令 $G_D$ 是自由零场内盒的二点，置 $k_i=\beta_c b_R\sum_{z\in D}u(z/R)\sum_{x\in D:x\sim i}G_D(z,x)$。沿正场 $j_{T_C}$ 从零积分并用零场协方差上界，有 $a(T_C)\le\sum_{i\in T_C}k_i$。于是
$$
 E_\omega\sum_B |B|\widehat m_\omega(B)^2
 =E_\omega\sum_C E_\epsilon(\partial_Cm)^2
 \le E_\omega\sum_C a(T_C)\widehat m_\omega(\{C\})
 \le\sum_{i\in I} k_i E(U\sigma_i). \tag{10}
$$
末步用了 $E_\omega\widehat m_\omega(\{C(i)\})=E(m\sigma_i)$。其中任一费用若一致有界，$m$ 超过 $k$ 次的颜色质量便一致至多 $C/k$。整个预测在普通 FK 重着色下因而有噪声稳定性。对 (9) 的线性配对和外部门的高次误差，则无须假定 (10) 的费用有界。[自由表面通量的既有分支估计](free-surface-flux.md)

颜色次数与原磁化测试的差别可在有限铁磁图中直接计算。取 $N$ 份独立的 $K_{2,3}$，每边耦合相同的 $j>0$。一侧两点 $a,b$ 被另一侧的三个点 $s_1,s_2,s_3$ 隔开。两端条件均值都是 $\tanh(j\sum_i s_i)$，其三次自旋单项式系数为 $(\tanh(3j)-3\tanh j)/4\ne0$。每种壳配置概率为正，故最优线性预测漏掉固定方差 $e>0$。用 $N^{-1/2}$ 分别归一两端的和，两个壳预测残差的协方差仍为 $e$，每份预测在各自给定键图的颜色次数至多三。两端和的联合极限由独立中心极限定理给出高斯，其单份合计磁化的四阶缺口是单图缺口除以 $N$。这一有限图列检验单独以低颜色次数推断原磁化非高斯的步骤。真正三维格点上，(4)、(6)、(8)、(8a) 中任一固定余量都能给固定的 $u+v$ 以严格正下界。目前尚缺实际穿越簇内缘接触集或上述确定性边界场的响应上界。
