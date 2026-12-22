# 真实轴谱方差在长尺度区间上的下界

沿用[径向选择稿](relative-momentum-profile.md)的记号。令 $u=e^{-2t}$，$B(t)=S(u)$ 是原临界轴 Stieltjes 响应，$\alpha=2\mathbb E_u z$，$V=\operatorname{Var}_u z$，$z=u/(u+y)$。$t$ 与 $\log R$ 在低动量约定下相差趋零。研究唯一性需要 $V(t)$ 的极限。本稿给出保留模型尺度的另一面约束，说明每隔多长的尺度区间一定能见到谱方差。

采用相邻稿由原格磁四点得到的伸缩红外界，包括其末节 (6) 的对数因子。该输入在相邻单元中标为尚待独立复核。则存在模型常数 $A,T_0>0$，使所有 $T\ge T_0$ 满足
$$
 \int_T^{A T^3[\log(2+T)]^2}V(t)\,dt\ge 1/96 .                   \tag{1}
$$
因此对每个 $Q>3$，上限也可取 $T^Q$（相应增大 $T_0$），并有 $\int_1^T V(t)\,dt\gtrsim\log\log T$。这里被积分的时间本身已经是半径的对数。单元前稿从零留数得到总积分发散，未限制其中一个可能很长的空档。[原格伸缩红外估计，式 (2)、(6)](../../critical-3d-ising-lorentzian/work/stretched-infrared-bound.md) · [该估计的证明状态](../../critical-3d-ising-lorentzian/output/status.md)

取
$$
 D(t)=\int_0^t(2-\alpha(w))\,dw
      =2t-\log B(t)+\log B(0).
$$
由 $0\le\alpha\le2$ 得 $0\le D(t)\le2t$。$\chi_{\lfloor e^t\rfloor}\asymp B(t)$ 及上述红外界给 $D(t)\ge c t^{1/3}/[\log(2+t)]^{2/3}$ 于充分大的 $t$。另一方向，原格全尺度下盖 $\chi_R\gtrsim R^{4/3}$ 给 $\log B(t)\ge 4t/3-O(1)$。[盒磁化率和轴谱的比较](relative-momentum-profile.md) · [原格全尺度下盖](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/susceptibility-growth-refinement.md)

记 $U=A T^3[\log(2+T)]^2$，取 $A$ 充分大使 $D(U/8)\ge3T$。存在 $w\in[U/8,U]$ 使 $\alpha(w)\ge7/6$。否则从零至 $U$ 的平均斜率至多 $2/8+(7/6)(7/8)=61/48<4/3$，违反上述下盖。真实谱恒等式
$$
 \alpha'=8V-\alpha(2-\alpha)
$$
给任意 $T\le v\le w$ 有 $\alpha(v)\ge7/6-8\int_T^U V$。若此积分小于 $1/96$，则 $[T,U/8]$ 上 $\alpha\ge1$，进而
$$
 D(U/8)-D(T)
 \le\int_T^{U/8}\alpha(2-\alpha)\,dt
 \le 8\int_T^U V\,dt+2 <3.
$$
另一方面左端至少 $T$。这便证得 (1)。对任一 $Q>3$ 从固定充分大 $T_1$ 依次取 $T_{i+1}=T_i^Q$，这些区间的数目按 $\log\log T$ 增长。若只采用伸缩红外界的开指数版本，对给定 $Q>3$ 取 $1/Q<\zeta<1/3$，同一证明直接给上限 $T^Q$。

## 有限倍率的判别

若存在固定倍率 $K>1$ 使 $\liminf_{R\to\infty}\chi_{KR}/\chi_R>1$，则存在 $T_1,\alpha_0>0$，使 $t\ge T_1$ 时 $\alpha(t)\ge\alpha_0$。事实上迭代该倍率，吸收 $\chi_R\asymp B(\log R)$ 的比较常数，得到某个固定 $c>1$ 满足 $S(cu)/S(u)\le 1/2$ 于全体小 $u$。真实谱概率给出
$$
 \frac{S(cu)}{S(u)}
 =\mathbb E_u\frac1{1+(c-1)z}
 \ge\frac{1}{1+(c-1)\mathbb E_u z}.
$$
故 $\alpha_0=2/(c-1)$ 可用。积分微分恒等式于是给出
$$
 8\int_{T_1}^{T}V(t)\,dt\ge\alpha_0[D(T)-D(T_1)]-2 .             \tag{2}
$$
若采用伸缩红外界，(2) 的累计下界达到 $cT^{1/3}/[\log(2+T)]^{2/3}$。此处只要求易感率在一个倍率上一致增加某个正比例。

无额外倍率假设也有一个二择。或者晚时刻 $\alpha$ 有严格正下界，此时 (2) 成立，或者 $\liminf_{t\to\infty}\alpha(t)=0$ 且 $\limsup_{t\to\infty}V(t)\ge1/8$。第二种情形中，任意晚的低斜率时刻后都必须再有 $\alpha>1$，否则 $\log B(t)/t$ 的下极限不及 $4/3$。在从下向上第一次达到 $\alpha=1$ 的地方，$\alpha'\ge0$ 给 $8V\ge1$。这一二择只用了原两点下盖和谱恒等式。它仍容许宽谱反复出现或持续维持，(1)–(2) 均未证明 $V(t)$ 收敛。
