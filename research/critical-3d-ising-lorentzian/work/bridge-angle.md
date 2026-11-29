# 两种磁化配对之间的权重

在同一满耦合自由圆柱取两个固定光滑非负切片形状 $A,B$，内部有正区域，支撑横向相隔至少 $dR$，$d>0$。令 $n/R\to t>0$。记 $\mathcal A_R=C_{AB}(n)/\sqrt{C_{AA}(n)C_{BB}(n)}$。它控制能否将较易相遇的交叉桥用于原场。

## 中心切口上的单桥分布

先取 $n=2k+1$，中间有 $2k$ 个无源层。在[原切口转移](magnetic-slab-response.md)中写 $u_X=(L_o/\alpha_0)^k v_X$。这些向量逐项非负。$\pi_A=u_A^2/\|u_A\|^2$ 与 $\pi_B=u_B^2/\|u_B\|^2$ 分别是两种自桥的中心奇切口分布。交叉桥的同一分布为 $u_Au_B/C_{AB}(n)$，乘积逐坐标取。故

$$
\mathcal A_R=\sum_S\sqrt{\pi_A(S)\pi_B(S)},\qquad
p_{\rm dir}=\mathcal A_R^2\,p_{\rm cross}.
\tag{1}
$$

第一式为 Hellinger 亲和度，第二式是原段内换色恒等式。物理两源在完整并支撑中相连的概率也满足同一比例。偶数 $n$ 同样用 $C_{AB}(n)$ 定义 $\mathcal A_R$；在归一化物理希尔伯特空间，它总是两个 $e^{-nH/2}X\Omega$ 向量夹角的余弦。中切口分布的重叠本身只给物理接通率上界 $p_{\rm dir}\le\mathcal A_R^2$。

## 固定亚临界温度下，直接桥相遇也会消失

任意固定 $0<\beta<\beta_c$，对于边长与 $R$ 成固定正比的自由矩形截面及上述两内块，

$$
\mathcal A_R^2\le C e^{-cR},\qquad
\mathbb P_{\rm dir}\{\text{两物理源分量在完整并支撑中相连}\}
\le C e^{-cR}.
\tag{2}
$$

常数可依 $\beta,d,t$ 及形状。源归一化在比值中抵消，先用未归一化的切片和。交叉腿的每项横距至少 $dR$，不超过 $CR$。亚临界 Ornstein–Zernike 定理给 $G_\beta(v,n)\le (C/R)e^{-m_\beta n-c_1R}$：逆关联长度齐次且在纵轴横向严格凸，故在 $dR\le |v|\le CR$ 的紧方向集上相对于 $m_\beta n$ 有正的线性超额。自由圆柱由全格从上支配，求和给 $C_{AB}(n)\le C R^3 e^{-m_\beta n-c_1R}$。[Campanino–Ioffe–Velenik，定理 A、B](https://arxiv.org/pdf/math/0111274)

在 $A$ 的正区域内取 $cR^2$ 个离各横面至少 $aR$ 的点。每个点在距离 $c'\sqrt R$ 内有至少 $c''R$ 个仍在正区域的搭档；这些竖直腿的全格二点至少 $cR^{-1}e^{-m_\beta n}$。四个横面像点的横距都在宏观量级，每项误差至多 $(C/R)e^{-m_\beta n-c_2R}$。所以 $C_{AA}(n)\ge cR^2e^{-m_\beta n}$；$B$ 也有同一下界。代入比值，固定多项式因子可吸收入指数。最后用完整随机电流交换和 (1) 即得 (2)。[矩形柱镜像比较](pair-threshold-temperature.md)

## 精确临界的两种配对可以同时保住

在原 SQ 尺度上先选足够大的固定外盒半宽比 $M$，两块及时间间距放在 $|z|_1\le n_R$ 的二点下界裕量内，横向保持正分离。则

$$
\mathcal A_R\ge c_{A,B,t}>0 .
\tag{3}
$$

确实，原无限态的跨腿在两块的内支撑上都至少 $h_R$，而四个横面镜像误差之和至多 $C h_R/M$。在各支撑中各取固定正质量即得 $C_{AB}(n)\ge c\, b_R^2R^6h_R\ge c'>0$。两个自相关由平面方差统一控制。这里的 $(3)$ 要求可选的大宽度比与源位置裕量；任意窄截面已知的是各自桥的两点下界。在 $(3)$ 的几何中，只要交叉配对的段内接通概率有正上极限，原归一化的四阶缺口就有正上极限。这个转移在固定亚临界侧会同时丢失二点强度及 (2) 的配对权重。[原二点输入](ordered-packet-supply.md) · [热力学传递](embedded-cylinder-transfer.md)
