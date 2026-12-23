# 小四点缺口迫使磁簇的宏观质量远离原单色带源分量

在原两份有源电流 $n_1^{AB},n_2^{CD}$ 的有限自由图中，记 $S_1$ 为 $n_1$ **全部正重数键**中含 $A,B$ 标记的分量，$S_2$ 类同。$\mathcal C$ 是原两色并图中四端相通，$p=P(\mathcal C)$。另抽独立无源电流 $n_0$，记 $T_2$ 为 $n_2+n_0$ 的完整带源分量。有
$$
 p\ \le\ P(S_1\cap T_2\ne\varnothing)\ \le\ 2p-p^2 . \tag{1}
$$
这包含单色源分量通过自身正偶重键吸附的所有顶点。磁化端点可先固定，也可按原二点权各自独立选取。第一侧是 Aizenman–Duminil-Copin 的原比较。第二侧把原仓的奇边估计扩至单色全部正边。另有有序骨架下界。[原比较 (A.4)](https://arxiv.org/html/1912.07973v4#A1.SS1) · [奇边比较，式 (10)–(12)](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/fixed-endpoint-path-defect.md) · [有序骨架](first-backbone-meeting.md)

## 给定完整单色源分量

给定 $S=S_1$ 及其内部第一色记录。其外出键的第一色重数全零，$D=H-S$ 中第一色仍是独立的无源电流。令 $\rho$ 为给定 $S$ 后的 $P(\mathcal C)$，$h(S)=P(S\cap T_2\ne\varnothing\mid S)$。两者的余图关系如下。用 $C_H(C,D_{\rm src})$ 表蓝磁腿的二点以区别于删后图 $D$，令 $\gamma$ 为删后蓝磁腿二点与原图蓝磁腿二点之比。若 $\gamma=0$，两种试验都必命中 $S$。其余情形下，在 $D$ 按自身蓝磁腿权抽源加真空的完整分量 $T$，记其期望为 $E_D$。以 $Z_J$ 表无源电流配分和，令
$$
 \theta=\frac{Z_{H-T}/Z_H}{Z_{D-T}/Z_D}.
$$
按 $T$ 的内部电流记录分解并保留原磁源权，得到两条精确等式
$$
                 1-\rho=\gamma E_D\theta,\qquad
                 1-h(S)=\gamma E_D\theta^2 . \tag{2}
$$
第一项的外部余图因子是 $Z_{D-T}Z_{H-T}/(Z_DZ_H)$，因为第一色只在 $D$ 可动，第二色可在整个 $H$ 活动。第二项的两份全图电流给 $(Z_{H-T}/Z_H)^2$。除以 $D$ 上完整蓝磁腿记录自身的 $(Z_{D-T}/Z_D)^2$ 即得 (2)，包括删掉的蓝端点按零处理的情形。由两次删点的奇偶分解，$0\le\theta\le1$。又 $\gamma\le1$，故 $1-\rho\ge1-h(S)\ge(1-\rho)^2$。平均并用 Jensen 即得 (1)。[两洞之比的逐总图证明](magnetic-hole-interaction.md)

## 以方差归一看单色分量的体积

取原 SQ 尺度的四个预定非负磁源，设 $U$ 是同四个源分离的固定内窗，$U^+$ 为稍大的内窗。原自由盒的宽度比固定且足够大。令
$$
 \mu_K=a_R\sum_{z\in K}\delta_{z/R},\quad a_R=b_R^2R^3,\qquad
 L_R=\frac{\sum_{|z|_\infty\le cR}G(z)^2}{R^3h_R^2}
$$
其中 $c$ 覆盖内窗点差，$a_RR^3h_R\asymp1$。每个这样的原 SQ 半径都有
$$
 E\mu_{S_i}(U^+)\le C\sqrt{pL_R},\qquad i=1,2. \tag{3}
$$
为证第一式，在 $S_1$ 与独立的 $T_2$ 上计 $Y=|S_1\cap T_2\cap RU^+|$。第二色源加真空对每个内点的一访概率至少 $ch_R$，所以 $EY\ge ch_R E|S_1\cap RU^+|$。给第一色另加一份独立真空可逐样本上盖 $S_1$ 中的两访。两条独立磁腿各自的两访概率至多 $Ch_R G(z-z')$。于是 $EY^2\le C R^3h_R^2\sum_{|z|\le cR}G(z)^2$，且 $P(Y>0)\le2p$ 由 (1) 得到。代入 Cauchy–Schwarz 并恢复 $a_R$ 即得 (3)。两色可交换。[自由盒的内源预算](interior-point-correlation.md) · [完整磁腿的两访](tetrahedron-contact.md)

令 $K_i$ 为物理并图中的完整第 $i$ 个源分量。对窗 $U$ 中任意 $1\le s\le c_0 R$，$c_0$ 取到使窗留有余量，(3) 给
$$
 E\big[\mu_{K_i}(\{z/R\in U:\operatorname{dist}_\infty(z,S_i)\le s\})\big]
              \le Cs^2\sqrt{pL_R}. \tag{4}
$$
确实，若 $z$ 距 $S_i$ 不超过 $s$，由最近顶点沿这个单色连通分量去远处磁端，离开 $z+Q_{2s}$ 前至少经过 $s$ 个不同顶点。故每枚这样的 $z$ 可按 $1/s$ 向 $z+Q_{2s}$ 内的单色顶点计费，每个单色顶点最多被 $C s^3$ 个 $z$ 计入。所有受费处位于 $RU^+$。证明也适用于把 $K_i$ 换成同一单色电流另加一份真空所得的完整分量。

反方向，在 $AB$ 源加真空律下原一访公式给 $E\mu_K(U)\ge c_U$，两访给 $E\mu_K(U)^2\le C_U$，此处只用一次易感率行和。在物理并图中只保留两源分量分离的记录，这个第一簇的边际由源加真空律乘 $\gamma_{CD}(K)=C_{H-K}(C,D_{\rm src})/C_H(C,D_{\rm src})$ 给出，且 $E(1-\gamma_{CD})=p$。因此
$$
 E[{\bf1}_{K_1\ne K_2}\mu_{K_i}(U)]\ge c_U-C_U\sqrt p .
$$
结合 (4)，若 $pL_R\to0$，可取 $s_R\to\infty$ 且 $s_R^2\sqrt{pL_R}\to0$。在同一张物理并图中，以至少固定正概率，第 $i$ 条仍分离的磁腿在离自己全部单色带源分量超过 $s_R$ 格处有固定正的归一化质量。这里对每种颜色分别断言，用上述均方上盖与 Paley–Zygmund 即可。严格记录上 $L_R=O(1)$，故只需同一真实四端接通率 $p\to0$。[物理分量的删域边际](two-current-occupation.md)

另在原物理图上抽一份独立无源电流。一旦其某一分量同时碰到 $S_1,S_2$，就有 $S_1\cap T_2\ne\varnothing$。由 (1)，这种事件至多有 $2p$ 的概率。结合两洞估计，在 $p\to0$ 的严格记录上，第三电流仍以固定正概率有一枚奇边分量对两个实际分离的 $K_i$ 都提供通路，其中至少一侧只能经原两色的接续抵达。若要从这里给原磁化四点以常数下界，尚须估计这种经中性分量接续的权重。[单份无源奇图的双通路](magnetic-hole-interaction.md)
