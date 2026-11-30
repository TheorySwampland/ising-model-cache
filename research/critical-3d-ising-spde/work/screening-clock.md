# 独立随机场下原逐点热浴的屏蔽与慢谱

2026-11-30，作者推导。令 $F=f\cdot X$、$G=g\cdot X$ 为[屏蔽下界](screening-floor.md)的两枚非负体源，支撑的图距离 $L\ge c_0R$，欧氏源范数至多一，零场跨窗协方差至少为固定正数。$X_i=\sqrt{w_i}\sigma_i$，$K=E_0XX^{\mathsf T}$，$0\preceq K\preceq I$、$\operatorname{Tr}K^2\le B$。真实外场可以是任意给定的 $h$，无序实验时才取 $h_i=\sqrt{Tv_i w_i}\,g_i$，其中 $0\le v_i\le1$，$g_i$ 独立标准正态，$T$ 为场方差强度。$H_h=\sum_i(I-P_i^h)$ 是这个场的真实连续时间每点率一热浴，$V_F=\operatorname{Var}_hF$、$\bar F=F-E_hF$，$\mu_F^h(I)=\langle\bar F,\mathbf1_I(H_h)\bar F\rangle_h$ 为以物理热方差作总质量的谱测度。DSS 给 $V_F,V_G\le1$。先在有限自由盒推导；所有传播常数与格点数、场大小及盒边界无关。[任意实场的二点上界](https://arxiv.org/abs/2107.09243)

## 实际热浴的空间传播与谱隙

对 $u\ge0$ 写 $C_h(u)=\langle\bar F,e^{-uH_h}\bar G\rangle_h$、$C_h=C_h(0)$。下列界只以两个源各自的热标准差为因子，支撑可以随 $R$ 增大：

$$
 \begin{aligned}
 0\le C_h-C_h(u)&\le C\sqrt{V_FV_G}\exp[-c\min\{L,L^2/(1+u)\}],\\
 0\le\langle\bar F,H_h(H_h+\lambda)^{-1}\bar G\rangle_h
 &\le C\sqrt{V_FV_G}\,e^{-cL\sqrt\lambda},\qquad 0<\lambda\le1,\\
 C_h&\le C\sqrt{V_FV_G}\,\exp[-cL\sqrt{\operatorname{gap}(H_h)\wedge1}].
 \end{aligned} \tag{1}
$$

最后一式的平方根谱隙与 Gosset–Huang 的局部无挫折谱隙聚类相符。这里的证明用更新边的实际生成元，同时给出前两式及下文的源谱权。直接在量子聚类定理中用两枚磁化的算子范数会引入随体积增大的因子。[Gosset–Huang](https://arxiv.org/abs/1509.06360) · [Anshu–Arad–Vidick 的投影谱隙比较](https://arxiv.org/abs/1602.01210)

使用[真实热浴的局部更新边公式 (7)](temporal-wick.md)。该式只用一个两自旋方块的四个正权 $a,b,c,d$ 满足 $ad\ge bc$，在全部普通实场下仍然成立。以 $D$ 为取自旋正负差的算子、$m_e=\mu_{h,-i}p_i(1-p_i)$ 为边权、$A$ 为对应的可逆边生成元，有 $D e^{-uH_h}=e^{-uA}D$、$\mathcal E_h(F,G)=\langle DF,DG\rangle_m$。$A$ 非对角元非正。其非对角转移要么固定根 $i$ 只改环境，要么把根换到原图近邻 $j$，后一种对每个 $j$ 的总率为 $p_j^+-p_j^-\le1$。邻数至多六。实际时滞损失的导数为 $\langle DF,e^{-uA}DG\rangle_m\ge0$。$C_h(u)\ge0$ 还由保序与平衡 FKG 得到。

在有限图上 $\inf\operatorname{spec}A=\operatorname{gap}(H_h)>0$。确实，$A$ 的底本征空间有非零非负向量（在分量上取 Perron 向量）；它与 $D\sum_i\sigma_i$ 这枚处处严格正的梯度配对非零。梯度空间在自伴 $A$ 下不变，故其在该本征空间上的投影也是梯度。$D$ 对中心化函数单射，缠结说明这个本征值属于物理 $H_h$ 的中心化谱。反向，对物理谱隙的本征函数取梯度即可。尤其对两源有 $C_h=\langle DF,A^{-1}DG\rangle_m$、$V_F=\langle DF,A^{-1}DF\rangle_m$。

具体估计取 $0\le\psi(i)\le L$ 为一枚根距函数，在 $G$ 的支撑为零，在 $F$ 的支撑为 $L$，格邻增量至多一。令 $Q=A+\lambda$，$z=Q^{-1}DG$、$y=e^{k\psi}z$。对称化 $\langle e^{2k\psi}z,Qz\rangle_m$，与 $\langle y,Qy\rangle_m$ 的差只含换根边，每边系数增加 $\cosh(k(\psi_i-\psi_j))-1$。用 $2|y_e y_{e'}|\le y_e^2+y_{e'}^2$、可逆性及换根率上界，差的绝对值至多 $Ck^2\|y\|_m^2$，$0\le k\le1$。若 $Q\succeq\gamma I$，取 $k=c\sqrt{\gamma\wedge1}$ 即得 $\langle y,Qy\rangle_m\le2\langle DG,Q^{-1}DG\rangle_m$；支撑条件与型 Cauchy 给

$$
 |\langle DF,Q^{-1}DG\rangle_m|\le \sqrt2 e^{-kL}
  \sqrt{\langle DF,Q^{-1}DF\rangle_m\,\langle DG,Q^{-1}DG\rangle_m}.
$$

取正 $\lambda$ 或取 $\lambda=0,\gamma=\operatorname{gap}(H_h)$，利用缠结即得 (1) 后两式。第一式再用年龄密度非负，$\int_0^u\langle DF,e^{-vA}DG\rangle_m dv\le e^{\lambda u}\langle DF,(A+\lambda)^{-1}DG\rangle_m$，优化 $\sqrt\lambda\asymp\min(1,L/(1+u))$。这里的 $\lambda$ 是实际热浴的谱参数；普通外场强度 $T$ 保持不动。

## 什么样的物理松弛数据能排除高斯候选

以 $0<\lambda\le1$ 截谱，在 (1) 第一式中取 $u\asymp L/\sqrt\lambda$（当 $L\sqrt\lambda\le1$ 时直接用平凡界）。高频的两源配对的绝对值至多 $\sqrt{V_FV_G}e^{-u\lambda}$，低频用 Cauchy，故有逐场式

$$
 C_h\le\sqrt{\mu_F^h((0,\lambda])\mu_G^h((0,\lambda])}
          +C\sqrt{V_FV_G}e^{-cL\sqrt\lambda}. \tag{2}
$$

若原磁化沿严格记录高斯化，令 $b_T=c\,e^{-C_0\sqrt{1+T}}$，把常数取得使高斯屏蔽界留有固定倍数余量。在每个固定 $T$ 上，实际场以趋一的概率有 $C_h\ge 3b_T$。证明中确定性高斯预解的跨窗值沿该列下极限有屏蔽正下界，再用 $E_g\|H_T(g)-C_T\|_{\rm HS}\to0$ 即得；此处 $H_T(g)$ 为之前的静态热协方差矩阵。在 $T=T_R\le c_1\log\log(e^e/D_R)$ 的增长时窗中也成立，$c_1$ 取充分小：近似正性的确定性预解下界和 (3a) 的 HS 误差相对于 $b_{T_R}$ 均可用，Markov 不等式给例外概率 $o(1)$。[独立场下的屏蔽下界、定量淬火误差 (1)–(3b)](screening-floor.md)

在此同一组典型场，取足够大的固定 $A_0$、$\lambda_T=A_0(1+T)/R^2\le1$，以及充分小的固定 $a_0$、$u_T=a_0R^2/\sqrt{1+T}$。式 (1)–(2) 给

$$
 \begin{aligned}
 \sqrt{\mu_F^h((0,\lambda_T])\mu_G^h((0,\lambda_T])}&\ge b_T,\qquad
             \operatorname{gap}(H_h)\le \lambda_T,\\
 C_h(u)&\ge b_T\qquad(0\le u\le u_T),\qquad
 \langle\bar F,H_h^{-1}\bar G\rangle_h\ge u_T b_T .
 \end{aligned} \tag{3}
$$

最后用全部时滞协方差非负。更细地，必有某个 $m\le\lambda_T$ 使真正的有符号配对 $\langle\bar F,\mathbf1_{(0,m]}(H_h)\bar G\rangle_h\ge b_T$。在 $u\asymp L/\sqrt{\lambda_T}$ 上扣掉高频后，低频的指数配对是这些累计配对的凸组合，由分部积分可见。该 $m$ 可依赖已抽的场。

因此，只要对某个固定且足够大的 $T$，实际 iid 场在非消失比例的样本上给出两源慢谱乘积小于 (3) 的阈值，就能排除该高斯化记录；在同一有限图上证明谱隙大于 $\lambda_T$ 也足够。若只控制无序平均，可在 (2) 中先平均，以 $o(e^{-C\sqrt T})$ 的平均慢谱量及 $R\sqrt\lambda/\sqrt T\to\infty$ 取得相同矛盾。只在有限支撑中施场而自由外盒趋于无穷时，全图谱隙也会看到任意远的慢模。两枚源各自的谱测度与 (3) 的时间协方差在这种次序中仍是原实验的有限观测。有限盒耗尽中的带端点原子的谱投影可用连续滤波或稍放大的截止传递。

## 各场样本上单枚体磁化的谱尾

对一枚固定光滑体探针，允许系数换号，原自旋系数在直径 $O(R)$ 的窗内受 $C/(R^3\sqrt{h_R})$ 上盖，$h_R=\chi_R/R^3$。严格记录有 $G(x,y)\le C h_R[R/(1+|x-y|)]^p$ 于所需位移，取 $1<p<3/2$ 的包络指数。把源分到边长 $\ell=\lceil\sqrt{1+u}\rceil$ 的格块；若换号，先在格块内分为正、负两源。每个子源的热方差 $V_B$ 在任何场中至多 $C(\ell/R)^{6-p}$，由任意场的二点上界和零场严格包络直接求和。对相邻或次相邻格块，用 $\|I-P_u^h\|\le1$ 及 Cauchy；对其余块，(1) 给 $C\sqrt{V_BV_{B'}}\exp[-c\min(r,r^2/(1+u))]$，$r$ 是这两块的实际距离。距第一个块 $k$ 个块宽的块数是 $O((1+k)^2)$，上述指数至多 $Ce^{-ck}$。所以该权的整行和有体积一致上界，$2\sqrt{V_B V_{B'}}\le V_B+V_{B'}$ 给总和至多 $C\sum_BV_B$。只需 $O((R/\ell)^3)$ 个格块，得无对数的逐样本界

$$
 \langle\bar F,(I-e^{-uH_h})\bar F\rangle_h\le
   C\left(\frac{\sqrt{1+u}}R\right)^{3-p}\qquad (0\le u\le R^2). \tag{4}
$$

在 $R^{-2}\le\lambda\le1$ 用 $u=1/\lambda$ 及 $1-e^{-1}>0$，得 $\mu_F^h([\lambda,\infty))\le C(R\sqrt\lambda)^{-(3-p)}$。$\lambda\ge1$ 时由实际磁化的逐点能量 $\mathcal E_h(F,F)\le C/\chi_R$ 得高频尾 $C/(\lambda\chi_R)$。特别，对任意 $0<q<(3-p)/2$，

$$
 \langle\bar F,(R^2H_h)^q\bar F\rangle_h\le C_q . \tag{5}
$$

谱积分在 $R^2\lambda\le1$ 付 $V_F\le C$；到 $R^2$ 的积分用 (4) 的负幂，剩余上盖为 $C_q R^{2q}/\chi_R$，由严格记录 $\chi_R\gtrsim R^{3-p}$ 有界。此式不使用任何高斯化假设。

若 $d_R\to0$ 且零场探针有 $f^{\mathsf T}K f\ge v_0>0$，匹配的 $C_T\succeq K/(1+T)$。固定强度或上述慢增长强度下，在趋一的实际场概率上 $V_F\ge c v_0/(1+T)$。于是对 $0<\eta\le1/2$、使下示截止落在 $[R^{-2},1]$ 的参数，有

$$
 \mu_F^h\!\left(\left(0,\ \frac{C}{R^2}
       \Big[\frac{1+T}{\eta v_0}\Big]^{2/(3-p)}\right]\right)
       \ge(1-\eta)V_F . \tag{6}
$$

若有限组固定光滑源在零场的 Gram 矩阵最小特征值至少 $v_0$，同一推导作用于它们的全部单位线性组合。绝对系数有共同上包络，静态 HS 误差也同时控制这些方向。故在共同的截止下，谱投影在这组源的张成空间上为单射，且低频 Gram 矩阵至少保留 $1-\eta$ 倍的原热方差型。这区分了多个被测磁化方向共同变慢与远处个别陷阱给出的全图小谱隙。

## 不预设高斯化的异常场概率

两正源的 $C_h$ 本身有一个维数一致的无序左尾。若其零场值至少 $c_0$，则对任意 $T\ge0,x\ge0$，

$$
 E_g[C_h^{-1/4}]\le e^{C(1+T^2)},\qquad \mathbb P_g\big\{C_h<c\exp[-C(1+T^2)-4x]\big\}\le e^{-x}. \tag{7}
$$

给定同一 $h$ 抽两份原自旋，$q_i=\sigma_i^1\sigma_i^2$。记 $B(q)$ 为异号域内零场 $2\beta_c$ 的两源相关，包括两源系数；则 $C_h=2E_{\mu_h^2}B(q)$、$B(q)\ge0$。这个函数与 $h$ 无关。它等于给定 $q$ 后 $(F^1-F^2)(G^1-G^2)/4$ 的条件均值。两独立热样本之差在任意普通场中都是中心化的，DSS 的全方向协方差算子上界给一致次高斯矩。因此 $E_{\mu_h^2}B^2\le C$，也适用于零场。[共有 iid 场的异号域公式](disorder-release.md)

在两份独立零场输入上记 $I_v=(X^1)^{\mathsf T}vX^2$，$E I_v^2\le B_0=\sup\operatorname{Tr}K^2$。零场的 $EB\ge c_0/2$ 和二阶矩给 $P(B>c')\ge c'>0$。因此可取固定 $M$ 使 $A_*=\{B(q)>c',\ |I_v|\le M\}$ 仍有固定正概率 $p_A\ge c''$。令 $S=\sqrt v(X^1+X^2)$。以零场双输入给定 $A_*$ 的律为先验，记 $L^A_z(g)=E[\exp(\sqrt z\,g\cdot S-z|S|^2/2)\mid A_*]$ 为强度 $z$ 的植入似然。单份零场输入 $\sqrt v X$ 的相应似然记 $L_z$。单份输入长度确定，$|S|^2=2|\sqrt v X|^2+2I_v$；在白数据中精确的物理后验遂给

$$
 C_h\ge c e^{-MT} L^A_T(g)/L_T(g)^2 .
$$

强度 $z$ 的单份植入观测满足 $H(L_z\gamma\mid\gamma)\le B_0 z^2/4$。植入布朗滤波的后验均值为鞅，其括号迹率是后验协方差平方迹，至多 $B_0$。从零初均值得 $E_{\rm pl}|m_s|^2\le s B_0$，Girsanov 熵为其从零到 $z$ 的半积分。未经 $A_*$ 条件化的信号 $S$ 在 $4T$ 的观测，分布等于两份独立的 $8T$ 植入数据之和除以 $\sqrt2$。其密度 $P$ 相对白底的熵至多 $2H(L_{8T}\gamma\mid\gamma)$。有 $L^A_{4T}\le P/p_A$。故

$$
 H(L^A_{4T}\gamma\mid\gamma)\le\log(1/p_A)+\frac{H(P\gamma\mid\gamma)+1/e}{p_A}
 \le C(1+T^2).
$$

第一步把 $\log P$ 的正部在 $P\gamma$ 下积分，负部绝对值至多 $1/e$。对概率密度 $L$ 和 $0<p<1$，Jensen 给 $\|L\|_p\ge\exp[-(1-p)H(L\gamma\mid\gamma)/p]$。白高斯 OU 核将 $4T$ 的植入密度变为 $T$ 的植入密度，保留相关系数 $1/2$。其反向超可积估计取 $p=1/4,q=-1/2$，给 $\|L_T^A\|_{-1/2}\ge\|L_{4T}^A\|_{1/4}$。因此 $E_\gamma(L_T^A)^{-1/2}\le e^{C(1+T^2)}$。上面的后验不等式取负四分之一次方，Cauchy 只需另一个因子 $E_\gamma L_T=1$，遂得 (7)。该证明允许有任意零强度坐标。[原布朗滤波括号](localization-bracket.md) · [Mossel–Oleszkiewicz–Sen 的反向超可积不等式](https://arxiv.org/abs/1108.1210)

还可对实际样本给出局部灵敏度。固定 $h$，以 $B(q)/(E_{\mu_h^2}B)$ 加权两份热自旋，记所得概率为 $\nu_B$。二阶矩界给 $H(\nu_B\mid\mu_h^2)\le 2\log(C/C_h)$。$S=\sqrt v(X^1+X^2)$ 在 $\mu_h^2$ 下的每个中心化单位投影有一致次高斯常数，因为任意物理磁场中 $\operatorname{Cov}X\preceq I$。熵变分不等式沿每个方向优化给 $|E_{\nu_B}S-E_{\mu_h^2}S|\le C\sqrt{\log(C/C_h)}$。直接对原磁场求导，$\nabla_g\log C_h=\sqrt T(E_{\nu_B}S-E_{\mu_h^2}S)$，故

$$
 g\longmapsto U(g)=\sqrt{\log(C/C_h)}\quad\text{的 Lipschitz 常数至多 }C\sqrt T . \tag{8}
$$

取 $C$ 使 $U\ge1$。有限连通图内 $C_h>0$；零场跨窗正的情形可只保留相应连通分量。因此若有物理中位数数据，(8) 还可把它直接转成尾宽 $O(\sqrt{Tx})$ 的 $U$ 概率界。

因此在不对 $D_R$ 作任何假设时，置 $b=C(1+T^2)+4x$。只要 $b\ge1$、$A b^2/R^2\le1$，概率至少 $1-e^{-x}$ 的实际场样本都满足

$$
 \sqrt{\mu_F^h((0,A b^2/R^2])\mu_G^h((0,A b^2/R^2])}\ge c e^{-b},\qquad
 C_h(u)\ge c e^{-b}\quad\big(0\le u\le aR^2/b\big) . \tag{9}
$$

这项无条件的时间、频率常数比 (3) 弱，却已涵盖任意固定的 iid 场强与预设的低例外概率。式 (8) 还能直接使用具体测得的中位数来替换 (7) 的保守二次幂。

在随机场 Ising 的已发表动力学结果中，El Alaoui、Eldan、Gheissari、Piana 从无序平均的弱空间混合推出弱 Poincaré 估计，从强空间混合推出全 Poincaré 估计；他们也讨论了低温下的弱场区域对全图谱隙的影响。这里的单点场标准差为 $O(\sqrt{T/\chi_R})$，对每个固定 $T$ 都随 $R$ 趋零。该文的充分强场混合实例没有提供 (3) 所需的三维临界快松弛。尚需在这个实际弱场交叉窗口独立估计远源共用的慢谱量，或在合适的原物理盒上证明足够强的谱隙下界。[El Alaoui 等的 RFIM 松弛定理](https://arxiv.org/abs/2311.06171)
