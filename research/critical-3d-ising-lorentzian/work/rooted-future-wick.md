# 给定真实首达前缀后，未来磁源的全部奇矩

对于临界原磁化趋于无质量 GFF 的正 Coulomb 分支，沿真实单色磁腿揭示到首次抵达一张平面。即使接着按整份前缀挑选记录，余图尖端和将来任意固定数目的光滑磁源仍有精确的渐近 Wick 配对。尖端到其中一枚磁源的二点要用**同一余图中的真实值**，其余磁对则可使用未删原格二点。一个有限格、非负且总额可直接计算的差量给出误差。

## 一个源在过去，其余在未来

写 $h=q(R)$、$C_H(u,V)=\langle M(u)M(V)\rangle_H$，$M(g)=\sum_xg_R(x)\sigma_x$，格权取 $R^{-3}g(x/R)$。$u$ 是切面负侧的非负光滑体源，$V$ 及下列 $g_i$ 均是正侧与切面有固定距离的非负光滑体源，$C_H(u,V)\asymp h$。按真实 $u,V$ 磁化权取端点和一份原有源电流。$\alpha$ 记从实际起点到首次抵面点 $z$ 的已查前缀，$D_\alpha$ 为删去已查键的余图。令
$$
 F_\alpha=G_{D_\alpha}(z,V),\qquad
 L_\alpha(g)=G_{D_\alpha}(z,g)/F_\alpha,\qquad
 C_R(g_i,g_j)=h^{-1}C_H(g_i,g_j).
$$
$F_\alpha>0$ 在前缀取样下几乎必然成立。写 $W_R(g_{i_1},\ldots,g_{i_{2j}})$ 为用 $C_R$ 计算的全部 Wick 配对之和，空组取一。对 $2m+1$ 枚未来源置
$$
\begin{split}
 D_{\alpha,m}(\mathbf g)={}&
   \sum_i L_\alpha(g_i)\,W_R((g_j)_{j\ne i})\\
 &-\frac{h^{-m}}{F_\alpha}
          \left\langle\sigma_z\prod_{j=1}^{2m+1}M(g_j)
                    \right\rangle_{D_\alpha} .
\end{split}
$$
在每个有限图上，逐前缀 $D_{\alpha,m}\ge0$。它在原取样下的均值准确为
$$
  E D_{\alpha,m}(\mathbf g)=
       \frac{h}{C_H(u,V)}
       \left[W_R(u,\mathbf g)-
       h^{-(m+1)}\left\langle M(u)\prod_j M(g_j)\right\rangle_H\right].
                                                                  \tag{1}
$$
特别地，右端在上述分支趋零；对任何 $|Y_R(\alpha)|\le1$，$|E[Y_R D_{\alpha,m}]|$ 都由同一趋零量控制。若只假设给定一组源的全图 Wick 差小，(1) 仍按这组源逐格给出误差。

为证明，对任何铁磁图从 $\sigma_z$ 的有源奇边按固定顺序走至首次遇到其余标记。终点可以是第 $i$ 枚；先枚举该前缀，将余图偶磁矩由 GKS 上盖为当前全图偶矩，再放宽前缀对其余标记的避让，得
$$
 \left\langle\sigma_z\prod_j M(g_j)\right\rangle_D
     \le \sum_i G_D(z,g_i)\left\langle\prod_{j\ne i}M(g_j)\right\rangle_D .
                                                               \tag{2}
$$
反复用 (2) 得 Wick 上盖；在余图每个留下的二点可再上盖为 $H$ 的二点。于是 $D_{\alpha,m}\ge0$。

若证明 (2) 时始终把 $z$ 保留为首根，即使有同站的两个其它标记也可先把这一对在左右两式约去，右侧涉及其中一枚的两项全非负。若 $z$ 本身与另一标记同站，单留这一枚的配对项已等于左端。这给 (2) 及上段用于插入重复磁源时的直接形式。

对 (1)，真正多源电流从 $u$ 出发的骨架必在遇到未来剩余的奇数个标记前抵达平面。逐 $\alpha$ 的未归一前缀权 $\rho_H(\alpha)$ 与远端标签无关。以 $F_\alpha$ 加权给原 $u,V$ 取样；若乘上 $G_{D_\alpha}(z,g_i)/F_\alpha$，其总和正是 $C_H(u,g_i)/C_H(u,V)$。同理，$\sigma_z$ 与全部未来标记的余图矩乘 $\rho_H(\alpha)$ 的和给全图相应矩。若某个前缀 $F_\alpha=0$ 而在另一组未来源下有贡献，等式需要共同可达性。本几何中首达点有直边进入完全未查的前半空间，$V$ 位于连通的前方，故每个可行 $\alpha$ 都有 $F_\alpha>0$。有限图取含所有源的凸自由盒，再固定 $R$ 耗尽。[原骨架停止的权分解](first-backbone-meeting.md) · [切平面后的真实续腿](first-plane-magnetic-mass.md)

## 只看余图的磁化律

在 (1) 中令其中一枚未来端为 $V$。在 (2) 的首步，保留 $z$ 配到 $V$ 时的**真实剩余偶矩**，其余项用 Wick 上盖。因此对于任意 $2m$ 枚未来源，
$$
 0\le W_R(\mathbf g)-h^{-m}\left\langle\prod_i M(g_i)\right\rangle_{D_\alpha}
                   \le D_{\alpha,m}(V,\mathbf g).                  \tag{3}
$$
因为 $L_\alpha(V)=1$。给定真实前缀的余图中抽一份自由磁化场，其未来固定测试的偶矩在 $L^1(dP(\alpha))$ 中趋原 GFF 矩；奇矩由零场对称性本来就为零。这一结论也允许按前缀选择有固定正概率的子样本。

例如对 $X=h^{-1/2}M(g)$、固定实 $\lambda$ 和同一余图，未归一的一根磁端的有限源响应满足
$$
 E_\alpha\sup_{|\lambda|\le L}
 \left|\frac{\sqrt h}{F_\alpha}
       \langle\sigma_z e^{\lambda X}\rangle_{D_\alpha}
       -\lambda L_\alpha(g)\,e^{\lambda^2 C_R(g,g)/2}\right|
                         \longrightarrow0\qquad (L<\infty). \tag{4}
$$
逐阶差的绝对值由 $D_{\alpha,m}(g,\ldots,g)$ 乘 $L^{2m+1}/(2m+1)!$ 上盖。$E L_\alpha(g)=C_H(u,g)/C_H(u,V)$ 和 $C_R(g,g)$ 均一致有界，故 Wick 指数级数的尾可一致撤去；对任意固定项用 (1) 即得。式 (4) 也在复 $\lambda$ 的同一紧圆盘上成立。按 (3) 作偶指数级数同样识别余图配分函数。这些结论给了一个直接从原格全图缺口推到实际前缀后各阶磁源的正误差公式。要把它用于首次抵面点的可见性，仍需识别 $L_\alpha$ 在该点附近的质量。[真实条件占据及其 Brownian 平面入口](visible-magnetic-arc.md)
