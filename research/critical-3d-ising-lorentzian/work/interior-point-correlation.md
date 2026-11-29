# 自由盒内任意方向的临界二点下界

取精确临界、零场、最近邻三维 Ising 模型。记 $G_H$ 为有限图 $H$ 的自由二点，$G$ 为全格自由二点，$Q_s=[-\lfloor s\rfloor,\lfloor s\rfloor]^3\cap\mathbb Z^3$。对任意固定 $0<\delta<M$，在每个充分大的 [SQ 半径及其二点标度 $h_R$](ordered-packet-supply.md) 上有

$$
\inf_{x,y\in Q_{(M-\delta)R}}G_{Q_{MR}}(x,y)\ \ge\ c_{M,\delta} h_R. \tag{1}
$$

若另有 $|x-y|_\infty\ge aR$，全格上包络给相应的 $C_a h_R$ 上界。这个结论允许两点相对坐标、方向和至各面的距离分别变化。

## 带两点源的中间访问

以下不等式适用于任意有限铁磁图、自由边界、零场。给定源 $x,y$ 和非负权 $u_v$，写 $f_v=G_H(x,v)$、$g_v=G_H(v,y)$。若分母为正，则

$$
G_H(x,y)\ \ge\
\frac{(\sum_v u_v f_v g_v)^2}
{2\sum_{v,w}u_vu_w f_vG_H(v,w)g_w}. \tag{2}
$$

取一份 $xy$ 电流和独立的无源电流，在并图中记 $K$ 为源分量。交换公式给 $G_H(x,y)\mathbb P(v\in K)=f_vg_v$，而 $G_H(x,y)\mathbb P(v,w\in K)\le G_H(v,w)(f_vg_w+f_wg_v)$，重复访问也适用。对 $Z=\sum_vu_v{\bf1}_{v\in K}$ 用 $(E Z)^2\le E Z^2$ 得 (2)。若两源不通，各项 $f_vg_v$ 均为零。相同证明适用于两枚非负磁化源，把 $G_H(x,y)$ 换为原跨源二点和，$f,g$ 换为各自源势。[有限图一访和二访公式](tetrahedron-contact.md)

## 从近邻域传到整个内盒

记 $I=Q_{(M-\delta)R}$。在 $x\in I$ 周围放半宽 $\lfloor\delta R/2\rfloor$ 的自由盒。对 $|x-y|_\infty\le\epsilon R$，$\epsilon<\delta/8$，该盒六个面像点至 $x$ 均至少 $c\delta R$。SQ 二点上包络及单调性给像点合计费用 $C_\delta h_R$。先选固定 $\lambda$ 使内尺度增长因子 $c/\lambda>2C_\delta+1$，再选 $\epsilon>0$ 使 $3\epsilon<c_0\lambda^{4/3}$，并取 $\epsilon<(M-\delta)/8$。六面镜像不等式、全格内增长及 GKS 得 $G_{Q_{MR}}(x,y)\ge h_R$。这里每个比例先固定再令 $R$ 增大。[六面镜像比较](free-cylinder-variance.md) · [SQ 内增长式 (1)](ordered-packet-supply.md)

设 (1) 已在距离 $\le dR$ 时以常数 $b_d>0$ 成立，$d\ge\epsilon$。给定 $dR<|x-y|_\infty\le3dR/2$ 的一对内点，以 $(x+y)/2$ 为心，取半宽 $\epsilon R/16$ 的立方体，令 $U$ 为它与 $I$ 的格点交。中点在实内盒中，即使靠近角落也有 $|U|\ge c_\epsilon R^3$。对 $v\in U$，至两端的距离均在 $[\epsilon R/3,dR]$ 内，故 $b_dh_R\le f_v,g_v\le C_\epsilon h_R$。另有

$$
\sum_{v,w\in U}G_{Q_{MR}}(v,w)
\le |U|\sum_{|z|_\infty\le\epsilon R}G(z)\le C_\epsilon R^6h_R.
$$

在 (2) 中取 $u={\bf1}_U$，分子至少 $c_\epsilon b_d^4R^6h_R^4$，分母至多 $C_\epsilon R^6h_R^3$。一次迭代将有效距离从 $dR$ 延到 $3dR/2$，仅改变常数。有限次后覆盖内盒直径，证明 (1)。

对[正四面体](tetrahedron-leg.md)中的任一球源 $i$，如球支撑及访问点 $v$ 距面均有固定比例的余量，积分得 $F_i(v)=\sum_z f_i(z/R)G_{Q_{MR}}(z,v)\asymp R^3 h_R$。四源可以同处实际试验的自由盒中。二点磁腿已付清，两个独立的原生带源奇边分量在内区相遇的概率仍需四点信息。
