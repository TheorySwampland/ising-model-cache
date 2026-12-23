# 正四面体上单一配对的原生接触

在[同一个自由立方盒的四枚球源](tetrahedron-leg.md)中，分别按实际二点权重抽 $A,B$ 和 $C,D$ 各一对端点，每色独立抽相应的原单电流。记 $p_o$ 为两个带源**奇边**分量有公共顶点的概率，$p$ 为四个标记在两电流的完整正占据并图中连通的概率。若 $D_4=-\kappa(M_A,M_B,M_C,M_D)$，则对每个有限盒及每个 $\beta>0$

$$
\frac23\,p\le p_o\le p=\frac{D_4}{2C_2^2}.
\tag{1}
$$

原三配对定理逐个固定四个端点，给三条真实奇分量相遇的**未归一化**通道之和以 $D_4$ 至 $3D_4/2$ 的界。将其按四个球源的乘积相加。立方体中保正四面体的坐标置换与偶数个符号翻转传递地置换三种配对，故三条通道相等，且每条为 $C_2^2p_o$。物理完整并图等式是两色交换公式。这一步依赖同一个物理域及源权重的对称性，一般的四个固定端点单独指定一条配对可以丢掉全部直接接触。[原三配对注入与推论 2](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-2/msg/native-pairing.md)

因此在任意固定内部宽度比上，$p_o$ 的正上极限足以回答原问题。[磁腿下界](tetrahedron-leg.md)支付 $b_R^4C_2^2$，自由子图的逐点 $-U_4$ 由全格支配，四个形状全程固定而且横向分离；最后用原场紧性与矩收敛。实时间上还可用[三重交换子判据](nested-response.md)识别同一非高斯子列。数值中可直接测 $(C_2/V)^2p_o$，其值夹在 $D_4/(3V^2)$ 与 $D_4/(2V^2)$ 之间。[全格传递](embedded-cylinder-transfer.md)

## 精确临界的原生概率下界

在上述任意固定比例自由盒及原 SQ 尺度上，存在依赖形状的 $c>0$ 使

$$
p_o\ \ge\ c\,\frac{R h_R}{1+\log_+(R^3h_R^2)}
\ \ge\ c'R^{-1/2}.
\tag{2}
$$

先把红色 $A,B$ 源截到球心的固定小子球，蓝色两源保持原形状。两枚红端点仍有常数份额的原两点权重。让红色 $A$ 子球的半径比[式 (2) 中的 $\kappa$](tetrahedron-leg.md)小，从 $A$ 到 $B$ 的实际奇路径必逐层穿过以 $RA$ 为心、半径 $2\kappa R$ 到 $3\kappa R$ 的立方壳。可将壳心取最近格点并略缩小区间。每个整数半径确定性选一枚访问点 $v_j$，$N\asymp R$，不同层的无穷范数距离至少 $|j-k|$。

令蓝色 $K$ 为独立的、原配对加一份无源电流的源分量。原有限图的访问公式在蓝端点取平均后给

$$
\mathbb P(v\in K)=F_C(v)F_D(v)/C_2\ge c h_R,\qquad
\mathbb P(v,w\in K)\le C h_R G_{D_R}(v,w)
$$

于整壳内。第二式因子来自 $[F_C(v)F_D(w)+F_D(v)F_C(w)]/C_2$；重复访问也被覆盖。固定红记录，令 $Z=N^{-1}\sum_j1_{v_j\in K}$。用全格二点上界、轴向单调性及壳距，$\mathbb E Z^2\le C(h_R/R)[1+\sum_{j\le C R}G(je_1)]$，而 $\mathbb E Z\ge c h_R$。此和由红外 $C/(1+j)$ 和 SQ 包络 $C h_R(R/(1+j))^{3/2}$ 之小者给 $C[1+\log_+(R^3h_R^2)]$。Cauchy–Schwarz 下界 $\mathbb P(Z>0)$。原有限图固定端点单侧比较 $p_{\rm phys}\ge \tfrac12\mathbb P(S_{\rm red}\cap K\ne\varnothing)$ 仅在此证明中给蓝色增广。恢复红色原形状时，以 $-U_4\ge0$ 及子形状的磁腿份额保留下界。现在四源恢复了正四面体对称，(1) 将这一下界交给**原来指定的单条配对的两条未增广分量**。最后 $R^{3/2}h_R\gtrsim1$，且 $x/(1+\log_+(x^2))$ 在该范围有正下确界。[原有限图比较](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/fixed-endpoint-path-defect.md) · [原壳容量估计 (59)、(60)](../../critical-3d-ising-non-gaussian-tangent/work/ope-current.md)

## 固定亚临界温度下，同一条件概率指数消失

固定 $0<\beta<\beta_c$，则 $p_o\le C_\beta e^{-c_\beta R}$，完整并图的 $p$ 也满足该上界。确实，红色两端在 $x\ge(r-\eta)R$，蓝色两端在 $x\le-(r-\eta)R$。奇分量实际相遇至少要有一色先到 $x=0$。在本对称自由图中，红源 $a,b$ 的未归一化平面命中质量至多 $2G_{D_R}(a,\theta b)$，$\theta$ 是 $x=0$ 的反射；此界甚至适用于加了一份真空的红源分量。[反射平面命中界 (10)–(14)](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/native-component-finite-volume-localization.md)

分子用全格二点从上控制，分母 $G_{D_R}(a,b)$ 由全格 $G(a,b)$ 减六面像误差从下控制。所有端点到外面均有固定正比例裕量。任一面的反射把其法向绝对位移至少增加 $cR$ 且不改其他坐标；内部 $x=0$ 的反射亦如此。固定亚临界的逆关联长度是坐标符号对称的严格凸范数，严格增大一个绝对坐标会严格增大该范数（把较小点写成两个反射点间的严格凸组合，轴上则直接用齐次性）。紧方向集给每个像距离相对于原腿的统一线性超额。因此六个误差各至多 $C e^{-cR}G(a,b)$，内部反射比也至多 $C e^{-cR}$。按原磁化端点取平均、对两色求并集，再用 (1)，即得所述结论。[Campanino–Ioffe–Velenik，定理 A、B](https://arxiv.org/pdf/math/0111274)

条件磁腿在精确临界保住权重，直接接触已有 (2) 的代数基线。仍需在这同一个图和同一组平滑支撑上把 $p_o$ 的下界推到常数。
