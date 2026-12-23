# 两处块内涨落罚项的连通自由能

取三维最近邻、零场、精确临界的无限体积自由态。把 Balaban 分块中的粗磁坐标和块内涨落分别加源。以下比较作用在两处物理距离为 $O(R)$ 的块集合上，真空归一和所有只依赖其中一处的常数都从读数中精确消去。得到原自旋上的有限强度判据，并定位把同协方差高斯参考用于块内涨落时的误差。

## 同一个裸罚项的两种作用

沿[磁腿有正幅度的增长记录](shell-thermal-response.md)，选两个固定分离小立方区域，其合并的 $\ell^1$ 直径小于 $R$。在各区域内放格距对齐的边长 $r$ 的不交子立方，只保留整块，取 $1\le r\le c_0R$，$c_0$ 充分小，保留的体积始终与 $R^3$ 可比。记两支撑 $D_i$，$P_i$ 是各子立方内取平均的 $\ell^2$ 正交投影，$H_i=I_{D_i}-P_i$，都在其余位置延零。置 $\chi=\chi_R$，$C_{xy}=G(x-y)$ 为原协方差在两支撑上的限制。对格点变量 $z$ 记
$$
 E_i(z)=\chi^{-1}z^{\mathsf T}H_i z,\qquad B_i(z)=\chi^{-1}z^{\mathsf T}P_i z.
$$
$E_i$ 只含格块内的平方差。取 $s,t>0$，用
$$
 L_\mu=\log\frac{\mathbb E_\mu e^{-sE_1-tE_2}}
                    {\mathbb E_\mu e^{-sE_1}\,\mathbb E_\mu e^{-tE_2}}
$$
记它们的连通响应。$L_G^-$ 用同协方差的真实高斯向量代入相同两个罚项；$L_G^+$ 则用高斯向量及正的 $s B_1,t B_2$ 作同一连通比。$\sigma_x^2=1$ 精确给出 $-E_i(\sigma)=B_i(\sigma)-|D_i|/\chi$。因此 $L_\mu$ 也是原铁磁模型在两个分离区域各加正磁化平方时的读数，可在增广的普通铁磁 Gibbs 律中计算。

取固定非负光滑磁源 $\Phi_R$ 在两区域均不小于一，$d=-\kappa_4(\Phi_R)/\langle\Phi_R^2\rangle^2$。存在只依赖固定几何和增长记录常数的 $s_0,c,C>0$，对 $0<s,t\le s_0$，
$$
 L_G^+\ge cst,\qquad 0\le L_G^-\le Cst(r/R)^2.                 \tag{1}
$$
若 $C(s+t)^2 d (R/r)^6\le1/2$，还有
$$
 L_\mu\ge L_G^+-C'(s+t)^2 d (R/r)^6 .                          \tag{2}
$$
例如取 $s=t$ 固定。若在一个固定小比例 $r/R$ 和无界记录上把原模型的 $L_\mu-L_G^-$ 独立压到 $c s^2/2$ 以下，就得到 $d\gtrsim (r/R)^6$ 的物理正常数下界（先选比例使 (1) 的误差足够小）。这个反证不使用洛伦兹一倍率定理，也不要求 $p_*<3/2$。

## 两个高斯参照的定量差

$C$ 逐项非负，支撑内行和至多 $C_0\chi$。对 $J=2(sP_1+tP_2)/\chi$，取 $s_0$ 使 $\|CJ\|_\infty\le1/2$。Gaussian 的正二次源自由能为 $\tfrac12\sum_{k\ge1}\operatorname{Tr}[(CJ)^k]/k$；减去单区域响应后，只余跨区闭链，逐项非负。二阶项是 $2st\|P_1 C P_2\|_{\rm HS}^2/\chi^2$。所有跨区格点腿皆至少 $c\chi/R^3$，给 (1) 的第一式。

对负的涨落罚项，先把两个独立支撑的高斯变量投到各自 $H_i$ 上。由分块高斯行列式公式，
$$
 L_G^-=-\tfrac12\log\det(I-AA^{\mathsf T}),\quad
 A=(I+2s H_1 C H_1/\chi)^{-1/2}\frac{2\sqrt{st}}{\chi}
       H_1 C H_2 (I+2t H_2 C H_2/\chi)^{-1/2}.
$$
两个外因子范数均至多一。较小的 $s_0$ 保证 $\|A\|\le1/2$。在 $D_1,D_2$ 间，原二点的单步梯度上盖 $C G(\lfloor cR\rfloor e_1)/R\le C\chi/R^4$；减去一端格块平均用至多 $Cr$ 个格点步，再在另一边用投影收缩。因此 $\|H_1 C H_2\|_{\rm HS}^2\le C\chi^2(r/R)^2$。这项估计只在两支撑间取梯度，对盒内 $G^2$ 的发散不敏感。[原格离对角梯度](../../critical-3d-ising-lorentzian/work/sharp-time-trace.md)

## 在全部扰动阶数只支付一次真四点

令 $Z_\mu(J)=\mathbb E_\mu \exp(\sigma^{\mathsf T}J\sigma/2)$，$Z_G(J)$ 为高斯同式。对任一对称、逐项非负的此类 $J$，写 $K_{ijkl}=-\kappa_4(\sigma_i,\sigma_j,\sigma_k,\sigma_l)$，$T=J(I-CJ)^{-1}$。原 Ising 的全阶 Wick 比较给
$$
 0\le 1-Z_\mu(J)/Z_G(J)
   \le \frac{3}{16}\sum_{i,j,k,l}K_{ijkl}T_{ij}T_{kl}.            \tag{3}
$$
证明是把 $e^{\sigma^{\mathsf T}J\sigma/2}$ 作正系数展开。每个单项的高斯矩减原自旋矩，上界为 $3/2$ 乘对四个位置的无序选择之和，每项取一份 $K$ 再乘全部剩余槽的 Wick 配对。用外磁位移 $h$ 的四阶微分自动枚举这些选择，必须除以 $4!$。而
$$
 \mathbb E_G e^{(z+h)^{\mathsf T}J(z+h)/2}
  =Z_G(J)e^{h^{\mathsf T}Th/2}.
$$
四阶微分在零点给三种配对，$K$ 对称，常数为 $(3/2)\,3/4!$。重复格点仍按位置计数。所用的 $T$ 可按正几何级数展开，有限体积的交换由单调收敛或高斯行列式收敛保证。[Wick 比较的原格形式，式 (6)](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit/work/non-gaussian-route.md) · [Aizenman，命题 7.2](https://arxiv.org/abs/2112.04248)

在上述区域 $\sup_{ij}J_{ij}\le 2(s+t)/(\chi r^3)$，$T=(I-JC)^{-1}J$ 的行估计给同阶的最大元。因 $\sum_{D^4}K\le d\langle\Phi_R^2\rangle^2\lesssim d R^6\chi^2$，(3) 在全部真实扰动阶上给 $C(s+t)^2 d(R/r)^6$ 的相对误差。联合正扰动使用相对下界，两份单扰动使用 $Z_\mu\le Z_G$，并取对数得到 (2)。这消去了大体积单区域高斯行列式，即使它随 $r/R$ 缩小而发散，误差里也没有此因子。对任一 $d\to0$ 的增长记录，可令 $r/R\to0$ 同时 $d(R/r)^6\to0$，例如取 $r/R$ 与 $\max(d^{1/12},R^{-1/2})$ 同阶。

## 原铁磁图的标记表示

在每块每对不同站点之间独立投 Poisson 标记。第一组的每对均值 $4s/(r^3\chi)$，第二组 $s$ 换为 $t$。因为 $\sum_{x\in C}(\sigma_x-\bar\sigma_C)^2=4N_+(C)N_-(C)/r^3$，给定自旋，没有一条标记连着反号站点的概率正好为上述裸罚项的指数。再用同一原自由 FK 图 $\omega$ 独立赋簇号。记 $r_i$ 为第 $i$ 组标记在 $\omega$ 的簇图上合并的独立秩（原簇数减去合并后簇数），$r_{12}$ 为同时加入两组时的秩。有限自由图上精确有
$$
 L_\mu=\log\frac{\mathbb E\,2^{-r_1-r_2}}
                         {\mathbb E\,2^{-r_1}\mathbb E\,2^{-r_2}}
           +\log\mathbb E_* 2^{r_1+r_2-r_{12}},
 \qquad d\mathbb P_* =
      \frac{2^{-r_1-r_2}}{\mathbb E\,2^{-r_1-r_2}}\,d\mathbb P .
                                                                    \tag{4}
$$
这里所有秩只涉及有限端点，可在固定 $R$ 作自由耗尽。第一项非负，因为给定 $\omega$ 的两组标记独立，且两份因子随 FK 图增加而增大；第二项非负来自图秩的次模性。这样，潜在的上界需要同时控制两处局部标记存活率的相关，以及两组标记的冗余约束。只计各区标记总数付出体积费用，只控独立高斯涨落又漏掉 (1)–(2) 的正常数。上述两个连通项才是能逐步调整的原模型输入。
