# 把平移磁腿压到面、棱与顶点所需的方差

使用[收缩支撑原格磁槽的紧性与混合矩辨认](shrinking-magnetic-support.md)。在一条实际磁子列上写 $C=c_0 I+K$，$K(r)=\int e^{-mr}\rho(dm)/(4\pi r)$。令 $E$ 为边长一的平面方片、长一的直线段或单点，维数分别为 $k=2,1,0$。记 $d=3-k$，$E_\epsilon$ 为欧氏距离小于 $\epsilon$ 的管。对每个固定的宏观磁多项式 $P$，记
$$
 S_{R,P}(\epsilon)=
 \sup\{ |\mathbb E[Y_RP(X_R)]|^2:\ Y_R=\sum_{x/R\in E_\epsilon}
                    l_x\sigma_x,\quad \mathbb E Y_R^2\le1\}.
$$
允许任意有号格权。定义
$$
 B_k(\epsilon)=c_0\epsilon^{-d}
       +\epsilon^{-d}\int_0^\epsilon r^2K(r)\,dr
       +\mathbf1_{k>0}\int_\epsilon^1 r^{k-1}K(r)\,dr.                 \tag{1}
$$
令 $V_P(x)$ 为上一稿由所有原磁混合矩辨认的平滑单腿核。若它在 $E$ 的相对内部某处非零，则有
$$
 \frac{c_{E,P}}{B_k(\epsilon)}\ \le\
 \liminf_R S_{R,P}(\epsilon)\ \le\ \limsup_R S_{R,P}(\epsilon)
                \ \le\ \frac{C_{E,P}}{B_k(\epsilon)} .                 \tag{2}
$$
上界对每个 $P$ 均成立，结论先取原格磁子列、再缩固定物理宽度 $\epsilon\downarrow0$。在每一非纯白切线上，可在距 $E$ 正距离处选取一只正磁窗 $f$，使 $P=X(\partial_e f)$ 满足非零条件；这是相对刚体平移真正测到的单磁传播腿。做法是把窗置于 $E$ 一侧，使窗中各点到所选中心的 $e$ 向差同号，再利用 $K'(r)<0$。因此 $B_k$ 也给维持这一次非零混合读数的最小普通方差量级。

## 一只带原协方差荷的管状测试

在 $E$ 的切平面中取固定稍大的同维方片，取非负光滑函数 $b_\epsilon$，在扩大方片上方两倍半径的法向管内等于 $\epsilon^{-d}$，在稍大固定切向范围及三倍法向半径外为零；点的情形只需一个径向光滑窗。适当扩大固定常数，使 $E_\epsilon$ 含于平台的内部。其总质量有上下常数界。用 $C$ 的真实正核，有
$$
 \inf_{E_\epsilon} (Cb_\epsilon)\ge c B_k(\epsilon),\qquad
                      (b_\epsilon,b_\epsilon)_C\le C B_k(\epsilon).    \tag{3}
$$
第一式在切向各方向保留固定边缘余量。在半径至 $c\epsilon$ 的球中，积分得到 (1) 的第二项，少掉固定径比只损失一个常数，由 $K$ 单减。半径 $C\epsilon<r<c'$ 的同心球壳与平台相交的立体角至少为 $c(\epsilon/r)^d$（$k\ge1$），积分给最后一项；端部的固定倍率区间可由相邻小半径上的积分支付。$c_0 b_\epsilon$ 给首项。上界同样按距离作球壳积分，$r<C\epsilon$ 用完整立体角，较大 $r$ 的立体角至多为 $C(\epsilon/r)^d$ 对源管中的任一点成立；对 $k=0$ 只需第一段。将所得势上盖乘源的有限总质量即得自能界。此处只对管内的源点作上界，远端没有假设幂律。

取 $b'_\epsilon$ 为局限在 $V_P$ 有固定严格符号的一小段或一小片上、法向半径小于 $\epsilon/2$ 的同类光滑正源，总质量为一。它有 (3) 的自能上界，且 $|\int b'_\epsilon V_P|\ge c_P$，点的情形用连续性。每个固定 $\epsilon$ 直接采样这只光滑窗，按真实原格方差归一。混合矩收敛给 (2) 的下界。

## 任意符号权重的上界

用磁势的能量空间 $\mathcal D$，其 Fourier 权为 $p(|\xi|^2)=1/\widehat C(\xi)$。其局部梯度、质量及非负跳核形式见[厚层的逆协方差 (2)](thick-layer-translation-information.md)。截断 $T(t)=\max(0,\min(1,t))$ 不增这项能量。由 (3)，
$$
 U_\epsilon=T\!\left(\frac{C b_\epsilon}{c B_k(\epsilon)}\right),
 \qquad U_\epsilon=1\text{ 于 }\overline E_\epsilon\text{ 的邻域},
 \qquad \|U_\epsilon\|_{\mathcal D}^2\le C/B_k(\epsilon) .
$$
可把 (3) 中的下盖常数再减半以保证平台邻域。即使 $C b_\epsilon$ 本身不在全空间 $L^2$，原齐次势空间中的收缩也成立，见所引能量稿。

乘任意固定紧支光滑函数 $V$ 在 $\mathcal D$ 中有界。具体地 $p$ 单增且为完全 Bernstein 函数，故 $p(|\xi+\eta|^2)\le C[p(|\xi|^2)+p(|\eta|^2)]$，以及 $p(s)\le C(1+s)$。在 $|\xi|\le1$，$\widehat u$ 的 $L^1$ 由 $\int_{|\xi|\le1}\widehat C<\infty$ 和能量控制；与 $\widehat V$ 卷积后用 Schwartz 衰减。在高频 $\|\widehat u\|_2$ 与 $\|\sqrt p\,\widehat u\|_2$ 均由能量控制，带权卷积的 Young 界只用 $\|(1+|\xi|)\widehat V\|_1$。于是 $\|VU_\epsilon\|_{\mathcal D}\le C_V/\sqrt{B_k(\epsilon)}$。取 $V$ 为 $V_P$ 乘以固定截断，在整个单位邻域内保持原值。

对任一支于 $\overline E_\epsilon$ 的 $q\in H_C$，有
$$
 |\mathbb E[X(q)P(X)]|=|\langle q,VU_\epsilon\rangle|
             \le \|q\|_C\|VU_\epsilon\|_{\mathcal D}.
$$
右侧为能量对偶。等号可先把 $q$ 用紧支平滑核卷积，利用 $U_\epsilon=1$ 的开邻域，最后在 $H_C$ 范数收敛。任一列原格近最优权在固定 $\epsilon$ 上有上一稿给出的系数子列，其 $q$ 满足上述支撑与 $\|q\|_C\le1$，在 $P$ 上的读数收敛到左边。因此 (2) 的上界同样约束可能随每一格距重选的强烈振荡读数。

## 薄管损失的几个尺度

若 $c_0>0$，局部可积性和单减性给 $B_k(\epsilon)\asymp\epsilon^{-(3-k)}$（可对球壳积分用支配收敛，正则项为小阶）。若无白且 $K(r)=A r^{-p}$，$1\le p<3$，则
$$
 B_k(\epsilon)\asymp
 \begin{cases}
 1,&p<k,\\
 \log(1/\epsilon),&p=k,\\
 \epsilon^{k-p},&p>k .
 \end{cases}
$$
特别地 Coulomb 切线上，长一的棱保留一个固定平移读数所需的方差按 $\log(1/\epsilon)$ 增长。对 $1<p<2$ 则按 $\epsilon^{1-p}$ 增长，而正面积面片只需有界方差。对任意非纯白谱，正则核在小半径至少为 $c/r$，所以所有棱至少有对数代价，任意顶点至少有 $1/\epsilon$ 代价。该估计适用于界面预测或校正中单条原自旋线性腿；多腿同时强烈收缩的局部应力需要其真实高阶磁关联。
