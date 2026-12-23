# 用唯一的首次相遇点分解四盘响应

在同一个有限自由图 $H$ 中先固定四个互异源 $a,b,c,d$。写 $C_\pi=G(a,b)G(c,d)$，$p$ 为原 $ab,cd$ 两电流的四标记接通概率。另独立抽一份 $ab$ 奇边电流的有序骨架 $\Gamma_{ab}$，以及一份 $cd$ 电流加一份真空的完整标记分量 $K$。骨架从 $a$ 走向 $b$，在每处按预定顺序检查尚未检查的边，走过所见第一条奇边，在首次到达终点时停止。它可以再次访问顶点。设 $h=\mathbb P(\Gamma_{ab}\cap K\ne\varnothing)$，则有

$$
p\le h\le 2p-p^2. \tag{1}
$$

上界来自[原生奇边分量与独立增广分量的单侧比较](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/fixed-endpoint-path-defect.md)，骨架包含在原生分量内。下界可对每个确定的 $K$ 证明。记 $z_L$ 为图 $L$ 的偶子图高温配分和。骨架 $\gamma$ 在原自旋二点中的未归一权重为 $t^{|\gamma|}z_{H-I_\gamma}/z_H$，$I_\gamma$ 是到终点为止检查过的全部边。对未到达 $K$ 的骨架，限制顺序到 $H-K$ 后，同一条骨架仍可行，检查集也相应限制。对两个不同的键，$\partial_{J_e}\partial_{J_f}\log z_H$ 等于原自旋两键能量的协方差，由 GKS 非负；$z_H$ 也随单键增加。故对任意两组删键，$\log z$ 对保留边集超模，重叠的删边可先从较小边集补回。这给 $z_{H-I_\gamma}/z_H\le z_{(H-K)-I_\gamma}/z_{H-K}$。按全部避开 $K$ 的骨架求和，便有 $G_H(a,b)\mathbb P(\Gamma_{ab}\cap K=\varnothing)\le G_{H-K}(a,b)$。端点落在 $K$ 时右边按零处理。平均并使用[原四点的精确删域式](magnetic-component-deletion.md)，得到 (1)。[骨架权重和连接律，命题 1](https://arxiv.org/html/2011.02814#S2.SS2)

## 在相遇点发出四条原磁腿

取任意顶点集 $U$。对每个 $z\in U$，在 $H$ 独立抽四份整数电流，源分别为 $az,zb,cz,zd$。从第一份取 $a\to z$ 的骨架 $\gamma$，记 $\gamma^-$ 为最后一次到达终点以前的顶点集；此骨架只在终点访问 $z$。取后两份之和含 $z$ 的完整分量 $K_z$。定义 $e(z)$ 为这两件事同时成立的概率：

* $\gamma^-$ 避开 $K_z$ 和 $b$；
* 从前两份的整数并图中删掉 $I_\gamma$ 后，$z$ 到 $b$ 仍相通。

则在最初的 $ab$ 骨架与 $cd$ 增广相遇实验中，

$$
\boxed{\displaystyle
\mathbb P(\text{首次相遇在 }U)=
\frac{1}{C_\pi}\sum_{z\in U}G(a,z)G(z,b)G(c,z)G(z,d)\,e(z).} \tag{2}
$$

当 $z=a$ 时取空骨架，$\gamma^-=\varnothing$；$z=b$ 时第二个条件自动成立。其它重合标签按模二消去，原标记仍保留。用 $\gamma^-$ 时包括起点 $a$，除非骨架为空。

为证 (2)，固定原蓝分量 $K$ 和首次到达点 $z$。红色此前的轨迹必为一条完整的 $az$ 骨架，且未先见 $b$ 或 $K$。固定其检查结果，在 $L=H-I_\gamma$ 的红色剩余是 $zb$ 电流；对所有可行续段求和，该项未归一权为 $\rho_H(\gamma)G_L(z,b)$。反向每个这样的前缀和续段都给出指定首次到达。蓝色在 $z\in K$ 上换源，因换色保持整数总图，$G(c,d)$ 乘蓝事件质量恰成为 $G(c,z)G(z,d)$ 乘两份 $cz,zd$ 电流的相应概率。这时 $K_z$ 确定包含 $z,c,d$。

最后补入 $G_H(z,b)$，留下 $G_L(z,b)/G_H(z,b)$。给定一份 $az$ 电流的骨架 $\gamma$，该电流在未检查的 $L$ 上正好是一份无源整数电流，独立于另抽的 $zb$ 电流。二者在 $L$ 内还能连起 $z,b$ 的概率等于这个比值，由[不同图的换源式 (4)](magnetic-current-bridge.md)。所以余图代价可以在同一组四份原磁腿中逐记录读取，无需另抽删后真空。对前缀、蓝分量及 $z$ 求和即得结论。公式也可选择依赖独立蓝色完整分量的检查顺序，前提是换源前后对同一蓝色并图使用同一顺序。

## 精确临界所需的避免概率

按四个外部磁化形状积分时，$z$ 项先乘入相应四个源势 $F_i(z)=\sum_x f_i(x)G(x,z)$。$e_R(z)$ 由四个互相独立的 $f_i(x)G(x,z)$ 端点律及上述四条电流给出。在[四盘的内区 SQ 预算](separated-retarded-bound.md)中，$\prod_i F_i(z)/C_\pi\asymp h_R^2$ 于与各盘均有宏观距离的固定正体积内区 $U_R$。写 $\bar e_R$ 为该区的均匀平均，$|U_R|\asymp R^3$，则

$$
\mathcal D_R\ \ge\ c\,R^3h_R^2\bar e_R. \tag{3}
$$

取原温度、原归一化与同一固定宽度比自由盒即可传到无限态。式 (2) 在全部顶点上求和时与原四点接通率在因子二以内。式 (3) 在内区只需 $\bar e_R\gtrsim (R^3h_R^2)^{-1}$ 即足以证明非高斯子列。这里无需再除以根数的二阶矩。若所有子列均为高斯，则沿原 SQ 尺度 $R^3h_R^2\bar e_R\to0$；这约束的是一次真实前缀避让和后续磁腿存活的联合概率。把其中任何一项单独估成常数都还没有给出联合量。
