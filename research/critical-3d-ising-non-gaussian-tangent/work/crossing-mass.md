# 自由态的穿越质量与穿越簇

**结论。** 在原始自由 FK 态，不给外邻层施加 wiring，实际穿越质量的方差不超过自由块自旋方差。完整簇揭示还给出穿越簇数的几何尾及穿越质量的双侧指数界。结果将自由侧归为一个非穿越概率或稀疏探测问题，不给 wired 上界。

## 质量与完整簇计数

记 \(H_x\) 为 \(x\in B_R\) 沿确定性内域的物理开放边首次抵达 \(B_{2R}\) 外邻层。设
\[
W=\sum_{x\in B_R}\mathbf 1_{H_x},\quad
a_C=\#\{x\in C\cap B_R:H_x\},\quad
Q=\sum_C a_C^2,\quad
K=\#\{C:a_C>0\}.
\]
这里 \(C\) 是**原始无限自由 FK 的完整簇**；它可把两条物理穿越分量在外部接起来。用完整簇计数不会更改物理穿越质量 \(W=\sum_C a_C\)，且 \(\mathbb E Q\le V_R\)，因为同簇点对的二点总和等于 \(V_R\)。

先在任一包含内域的有限自由图中证明。揭示 \(C(x)\) 的全部边和所有闭割边，\(H_x\) 已知；若 \(y\notin C(x)\)，余域严格是自由 FK。因此条件 \(\Pr(H_y)\) 不超过未揭示时原图的 \(\Pr(H_y)\)，由域单调性。分成 \(y\) 是否在 \(C(x)\) 两种，得到
\[
\operatorname{Cov}(\mathbf 1_{H_x},\mathbf 1_{H_y})
\le \Pr(H_x,H_y,x\leftrightarrow y)
\quad\Longrightarrow\quad
\operatorname{Var}W\le\mathbb E Q\le V_R .
\tag{1}
\]
传到无限体积只涉及有限内域事件及同簇两点函数。特别地，固定 \(\epsilon>0\) 若 \(\Pr(W\le A\sqrt{V_R})\ge\epsilon\)，Cantelli 给
\[
\frac{\mathbb EW}{\sqrt{V_R}}\le A+\sqrt{(1-\epsilon)/\epsilon}.
\]
而 \(\mathbb EW=|B_R|p_R\)；故这在同一好尺度上即支付自由侧。等价的软检测是 \(\mathbb E e^{-W/\sqrt{V_R}}\) 有正下界：若这个量至少 \(\delta\)，取 \(A\) 使 \(e^{-A}\le\delta/2\)，即有上述低质量概率至少 \(\delta/2\)。反向用 Jensen。若 \(p_R/\ell_R\) 发散，则 \(W/\mathbb EW\) 依概率趋于一；自由侧失败并不是罕见的大质量配置把均值拖高。

设 \(\alpha_R=\Pr(W>0)\)。在有限自由包围域中按固定顺序从 \(B_R\) 揭示完整簇，跳过已删点。越过第一个贡献穿越的完整簇后，余域存在另一个穿越的概率至多原域的 \(\alpha_R\)。归纳给 \(\Pr(K\ge k)\le\alpha_R^k\)。传到无限体积可用临界连续性、没有无限 FK 簇：\(B_R\) 的有限个完整簇最终可在耗尽域中辨认，或先限制所有见证在有限盒再放大。于是
\[
\mathbb E K\le\alpha_R/(1-\alpha_R),\qquad
|B_R|p_R=\mathbb E W\le \sqrt{V_R\mathbb E K}.
\tag{2}
\]
正的非穿越概率本身用 (1) 就够了；(2) 额外给出完整簇计数的尾。它不约束在确定性内域里不同、但在外部接在一起的物理分量数。

## 逐簇删除给双侧指数界

设 \(F(\lambda)=\mathbb E e^{\lambda W}\)。在有限自由图，
\(F'(\lambda)=\sum_{x\in B_R}\mathbb E[\mathbf 1_{H_x}e^{\lambda W}]\)。
揭示 \(C(x)\) 的全部边，若 \(H_x\) 发生，则
\(W=a_{C(x)}+W_{\mathrm{rem}}\)；保持物理内域和目标不变、删去该完整簇。余域为自由 FK，且 \(W_{\mathrm{rem}}\) 被原图的 \(W\) 随机支配。故若 \(\lambda\ge0\)，条件 \(\mathbb E e^{\lambda W_{\mathrm{rem}}}\le F(\lambda)\)；若 \(\lambda\le0\)，不等号相反。对数导数因而满足
\[
(\log F)'(\lambda)\;\begin{cases}\le,&\lambda\ge0,\\ \ge,&\lambda\le0\end{cases}\;
\sum_x\mathbb E[\mathbf1_{H_x}e^{\lambda a_{C(x)}}]
=\mathbb E\sum_C a_C e^{\lambda a_C}.
\]
向任意方向自 \(0\) 积分（负方向另翻转一次），得同一个上界
\[
\log\mathbb E e^{\lambda(W-\mathbb EW)}
\le\mathbb E\sum_C(e^{\lambda a_C}-1-\lambda a_C),\qquad \lambda\in\mathbb R .
\tag{3}
\]
非负质量 \(a_C\) 在负侧用 \(e^{-x}-1+x\le x^2/2\)。正侧用 \(e^x-1-x\le2(\cosh x-1)\)，以及偶数个同簇标记的概率不超过自旋矩，故由 Wick
\(\mathbb E\sum_C a_C^{2m}\le(2m-1)!!\,V_R^m\)。
归一化 \(u=\mathbb EW/\sqrt{V_R}\)，于是
\[
\begin{aligned}
\log\mathbb E e^{-t(W/\sqrt{V_R}-u)}&\le t^2/2,\\
\log\mathbb E e^{t(W/\sqrt{V_R}-u)}&\le 2(e^{t^2/2}-1)
\end{aligned}\qquad(t\ge0).
\tag{4}
\]
有限证明一致用原 \(V_R\)，左侧是有限内域函数，直接取无限体积极限。这不是独立簇近似，也没有用负参数做交替级数比较。举例：\(e^{-tu}\le \mathbb E e^{-tW/\sqrt{V_R}}\le\min(1,e^{-tu+t^2/2})\)，且 \(\Pr(W=0)\le e^{-u^2/2}\)。

## 一般低分量数事件已足够

设 \(K_{\rm eff}=W^2/Q\)（\(W=0\) 时设零）。有 \(K_{\rm eff}\le K\)，也不超过在确定性内域内数出的物理穿越分量数。在原始 Edwards–Sokal 联合律下，
\(Q\le \sum_C|C\cap B_R|^2=\mathbb E[S_R^2\mid\mathrm{FK}]\)；
条件 Jensen 和 Wick 界给 \(\mathbb E e^{Q/(4V_R)}\le\mathbb E e^{S_R^2/(4V_R)}\le\sqrt2\)。若 \(u>0\)，由 (4) 的低尾界，对任何 \(k>0\) 得
\[
\Pr(K_{\rm eff}\le k)
\le \Pr(W\le u\sqrt{V_R}/2)+\Pr(Q\ge u^2 V_R/(4k))
\le e^{-u^2/8}+\sqrt2\,e^{-u^2/(16k)} .
\tag{5}
\]
因此只要在同一批好尺度上 \(K_{\rm eff}\le k\) 有固定正概率，就能控制 \(u\)，不必证明任何分量计数的期望有界。若 \(p_R/\ell_R\) 发散，则即使不按成功根重加权，\(K_{\rm eff}\) 也依概率发散。这项几何输入仍待证明。

## 下一步

自由侧可改攻固定比例环带的非穿越概率，或只攻 \(W/\sqrt{V_R}\) 的一个常数低分位数。仅用相变连续性和无无限簇不能得到统一非穿越概率。若还要把结果转给 ordinary plus，则必须另控制[边界划分的放大](wiring-transfer.md)，或者在 wired 测度直接找低质量事件（其集中输入见旧 [wired-mass](../../critical-3d-ising-conformal-limit-phase-2-session-4/work/wired-mass.md)）。未证两者中的任意一个低分位数。
