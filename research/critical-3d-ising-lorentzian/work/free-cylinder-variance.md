# 固定宽度比自由圆柱保留原临界归一化

把宽度选为探针尺度的一个充分大的固定倍数，满耦合自由圆柱可使用自己的可测方差来做[子图下行跃迁检验](embedded-cylinder-transfer.md)。这一归一化比较在**所有充分大整数尺度**成立。

## 两点的镜像费用

令 $\varphi\ge0$ 为题面的固定光滑非零 bump，支撑在 $[-a,a]^3$，$V_\infty(R)=\operatorname{Var}_{\beta_c}M_R(\varphi)$，$\chi_R=\sum_{|z|_\infty\le R}G(z)$。取自由立方体 $C=[-L,L]^3\cap\mathbb Z^3$，$L=\lceil MR\rceil$，$M\ge 2a+2$。对于齐次精确临界耦合，包含 $C$ 的满耦合自由圆柱 $\Gamma\times\mathbb Z$ 有

$$
1-C_\varphi/M\ \le\
\frac{\operatorname{Var}_{C,\beta_c}M_R(\varphi)}{V_\infty(R)}
\ \le\
\frac{\operatorname{Var}_{\Gamma,\beta_c}M_R(\varphi)}{V_\infty(R)}
\ \le 1 .
\tag{1}
$$

Camia–Jiang–Newman 的自由边界骨架反射比较，在代入其高维幂律假设**之前**，给内点 $x,y$ 的误差上界

$$
0\le G(x-y)-G_C(x,y)\le\sum_{i=1}^6 G(x-y^{(i)}),
\tag{2}
$$

其中 $y^{(i)}$ 是经外立方体第 $i$ 个面反射的像点。这一步仅用最近邻格的骨架分解、GKS 及面反射，逐面证明对 $d=3$ 同样成立。具体是把离盒骨架按首次接触的面分配，将余段的终点反射，再以通往该像点的全部骨架支付。外盒先耗尽，保留下来的六项都是同一无限态的二点。[原论文，式 (38)–(58)](https://arxiv.org/html/2011.02814#S3)

当 $x,y$ 位于 bump 支撑，每个像点的距离 $r=|x-y^{(i)}|_\infty\ge M R$。MMS 及滑动红外界给 $G(x-y^{(i)})\le C\chi_r/r^3\le C\chi_R/(R^2r)$。整个方差和的镜像费用因此至多 $C_\varphi R^3\chi_R/M$。另一方面，在 $\varphi$ 为正下界的立方体内对 $O(R^3)$ 个起点及其小立方体位移求和，得 $V_\infty(R)\ge c R^3\chi_{c'R}\ge c_\varphi R^3\chi_R$，最后一步仍用滑动红外。圆柱夹在自由立方体与全格之间，GKS 即给 (1)。[滑动红外界，定理 5.6](https://arxiv.org/html/1912.07973v4#S5.Thmtheorem6)

故固定 $M\ge M_\varphi$ 便可令方差比 $\ge1/2$。用圆柱自己方差计算的四次返回量乘上该比的平方，就回到 (2) 型子图传递所需的原归一化，至少保住四分之一。这里固定的是**半宽**与 $R$ 的比。对探针另作固定宏观平移，只需将支撑与边界留出同样的裕量。

## 从较小逆温接近精确临界耦合

用逆温 $\beta'\le\beta_c$ 的满耦合自由圆柱时，(1) 的最左端可改为

$$
1-C_\varphi/M-C_{M,\varphi}(\beta_c-\beta')\chi_R .
\tag{3}
$$

在有限立方体 $C$ 内沿均匀耦合从 $\beta'$ 积分到 $\beta_c$。对一个边 $uv$，磁化方差的导数为双源与 $\sigma_u\sigma_v$ 的协方差，Lebowitz 给其上界 $2\sum_x\varphi(x/R)G(x-u)\sum_y\varphi(y/R)G(y-v)$，以 GKS 将每腿换成全格临界二点。$u,v\in C$，每个和至多 $C_\varphi\chi_{\lceil(M+a+1)R\rceil}\le C_{M,\varphi}\chi_R$。共有 $O_M(R^3)$ 条边。因此从立方体方差中扣除至多 $C_{M,\varphi}(\beta_c-\beta')R^3\chi_R^2$，除以之前的方差下界即得 (3)。子临界圆柱的方差仍由同温自由立方体从下方控制。

选定足够大的 $M$ 后，只要 $(\beta_c-\beta'_R)\chi_R$ 充分小，子图自己的方差仍能使用。由于 $\chi_R\le C R^2$，一个较保守的充分条件是 $0\le\beta_c-\beta'_R\le c_{M,\varphi}/R^2$。这个估计不假定临界指数或给出真实临界窗宽。

## 自由圆柱自己的高斯符号间隔

对[实时间读数](ordered-energy-sign.md)，在精确临界 SQ 序列上，把两块放在自由圆柱内部相距固定倍数 $R$，并使圆柱与形状关于两块的中间反射面对称，故各单粒子能量谱相同。可选偶的固定形状和整数或半整数反射面。取固定充分大的 $M$。时间相距 $R$ 的一枚非负小块自身两点，在无限体积按原归一化有正常数下界。对这些点对，(2) 的原始误差至多 $C\chi_R/(M R^3)\le C h_R/M$，经切片空间求和及原归一化后损失至多 $C/M$。对任意固定大 $T$，圆柱内时间相距 $TR$ 的同一块两点至多其全格值 $C/T$；同层方差也以全格 SQ 上界控制。于是同一正能量区间内，圆柱自己的单粒子测度保留了与 $R$ 无关的质量。[正能量区间的选取](ordered-energy-sign.md)

将此测度代入该圆柱自己的 (2) 型正二粒子联合谱，得到 $W_{\Gamma,R}^{\rm G}\le-\delta$，$\delta>0$ 与 $R$ 无关。用 (1) 改作圆柱单位方差仍保留间隔。因此在这一固定宽度比、反射对称的临界自由圆柱族上，证明实际 $W_{\Gamma,R}$ 沿 SQ 子列趋零或变正就足够。此处未用沿横向的平移投影；自由边界会破坏该对称性。待证量已限于一个有物理归一化的有限横截面谱问题，横截面仍随 $R$ 增长。
