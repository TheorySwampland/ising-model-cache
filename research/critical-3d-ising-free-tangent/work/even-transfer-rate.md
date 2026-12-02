# 分离热偶极的一步转移率

将分离偶极的热关联与两份独立磁腿置于同一原时间转移上。只要在一个宏观传播时刻发现两种态的一步相对衰减相差固定的 $1/R$，就足以证明非高斯子列。以下估计保留真实方差单位，允许这个时刻随尺度改变。[原偶态与双磁卷积谱](../../critical-3d-ising-lorentzian/work/two-scale-thermal-spectrum.md)

## 固定试验

取一枚坐标反射 $\theta$。在严格正时间半空间内放两枚非负、光滑、非零的小体源 $P_R,Q_R$，各由固定形状 $p(x/R),q(x/R)$ 求和，支撑直径和两支撑间距与 $\rho R$ 可比，两者支撑不交。$\rho>0$ 先固定，可取得很小。镜侧用同样的一对源。在正侧额外平移时间 $n$，取 $n/R$ 在固定紧区间 $[a,b]\subset(0,1)$ 内。最初的支撑、$a,b$ 和一点正余量选得够小，使这四片合起来的 $\ell^1$ 直径严格小于 $R$。在所有这些支撑上预放一枚固定平滑包络磁源 $\Phi_R$，其系数逐点支配四个源，记 $V_R=\mathbb E\Phi_R^2$ 和 $d_R=-\kappa_4(\Phi_R)/V_R^2$。沿[易感率增长记录](shell-thermal-response.md)，$V_R\asymp R^3\chi_R$；允许探针形状和 $\rho$ 进入全部常数。

置 $F_R=P_R Q_R-\mathbb E[P_R Q_R]$。记 $H(n)=\langle\theta F_R,\tau_nF_R\rangle/V_R^2$ 为真实偶态关联，$W(n)$ 为同一四源两种跨镜磁二点乘积之和除以 $V_R^2$。例如其中一项为 $\langle\theta P_R,\tau_nP_R\rangle\langle\theta Q_R,\tau_nQ_R\rangle/V_R^2$。GKS、Lebowitz 与逐项比较精确给出
$$
 0\le H(n)\le W(n),\quad 0\le W(n)-H(n)\le d_R .
                                                                    \tag{1}
$$
在给定区间及微小加宽的区间，$W(n)\ge c_\rho>0$，因为所有跨镜磁配对都有宏观幅度。$W(n)$ 在较早的正时间亦由 $C_\rho$ 上盖，可用零时磁方差及 Cauchy–Schwarz。

$H$ 与 $W$ 都是正转移 $T$ 的热矩。$H$ 的向量是正时间半空间观测 $[F_R]/V_R$；$W$ 的向量是在两份独立磁层中以 $([P_R]\otimes[Q_R]+[Q_R]\otimes[P_R])/(\sqrt2 V_R)$ 取对称组合，转移为 $T\otimes T$。因此 $H(n),W(n)$ 均写成 $\int_0^1 x^n d\mu(x)$，测度随形状和 $R$ 改变。可用最近邻有限截面正转移证明，再固定 $R$ 取无限体积；也可直接在原态反射正空间计算。这里只需要有限个局域测试及有限格距平移的期望。[原模型的正时间转移](https://arxiv.org/html/1912.07973v4#S5.SS3)

## 由一步衰减估计真正的四点

对正的 $Z(n)$ 定义 $e_Z(n)=1-Z(n+1)/Z(n)$。存在 $d_0,c,C>0$ 只依赖所选几何，使在上述充分大增长记录、$d_R\le d_0$ 时，有
$$
 \sup_{aR\le n\le bR} R\,|e_H(n)-e_W(n)|\le C\sqrt{d_R}.         \tag{2}
$$
特别地，若在无界记录上某个允许时刻满足 $R|e_H-e_W|\ge\zeta>0$，则 $d_R\ge\min(d_0,c\zeta^2)$。若其中 $H(n)=0$，(1) 已给出 $d_R\ge c_\rho$。

为证 (2)，令 $D=W-H$，$\Delta Z(n)=Z(n+1)-Z(n)$。在加宽的宏观时间窗，对 $Z=H,W$ 与 $k=1,2$，用 $x^{n-\lfloor n/2\rfloor}(1-x)^k\le C_k n^{-k}$ 积分，有 $|\Delta^k Z(n)|\le C_{k,\rho}R^{-k}$。任取整数 $l\ge1$ 且 $n+l$ 留在加宽区间内，用向前 $l$ 步的割线及二阶差分上盖得
$$
 |\Delta D(n)|\le d_R/l+C_\rho(l-1)/R^2 .
$$
若 $R\sqrt{d_R}\le1$，直接用 $|\Delta D|\le d_R$。否则取 $l=\lceil R\sqrt{d_R}\rceil$，预先把 $d_0$ 选得足以留在加宽区间内，即有 $R|\Delta D|\le C_\rho\sqrt{d_R}$。最后用 $H\ge c_\rho/2$、$R|\Delta W|\le C_\rho$ 比较两个分母，得到 (2)。这一步用正热矩控制差分的变化，避免将一次 $O(d_R)$ 的误差粗放大成 $O(Rd_R)$。

在偶数 $n$，令 $v_n=T^{n/2}v$ 为对应的阻尼态；双磁情形使用乘积转移。则
$$
 e_Z(n)=\frac{\langle v_n,(I-T)v_n\rangle}{\|v_n\|^2}.
$$
在圆柱平稳层链上，分子恰为 $\tfrac12\mathbb E|v_n(S_1)-v_n(S_0)|^2$，采用 Perron 归一的 $L^2$ 层函数。奇数时间的谱计算同样有效。由此可把细部任务转到两枚指定的阻尼态在一次真实层更新中的归一均方变化。先有宏观时间阻尼，再读单步；单独的微观偶激发能隙在临界点不足以提供 (2) 所需的信号。[局部键谱支撑与两磁阈值](../../critical-3d-ising-non-gaussian-tangent/work/bond-spectral-gap.md)

还有一个较粗的检验：若 $H(n)/W(n)$ 在整个窗内始终比一小一份固定量，即使两率相同，(1) 仍直接给物理四点。一步衰减差只检测随传播距离发生的形状变化。四维临界高斯化在相同的非退化测试上按 (2) 强迫该差为 $o(R^{-1})$。在三维，本笔记给出充分的差额和准确的测量次序；该差额在原模型某条子列上是否达到 $c/R$，仍无证明。
