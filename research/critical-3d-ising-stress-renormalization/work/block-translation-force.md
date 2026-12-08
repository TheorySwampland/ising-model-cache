# 任意介观半径上有普通方差界的原格平移力

在最近邻临界零场自由态上，给定任意整数 $b=b_R\to\infty$、$t=R/b\to\infty$，可用同一列原格局部向量 $L_{x,i}$ 对任意固定光滑紧支 $h,f_1,\dots,f_n$ 达到
$$
 \begin{split}
 J_R(h)&=R\sum_{x,i}h_i(x/R)L_{x,i},\qquad \mathbb E J_R(h)=0,\qquad
                   \|J_R(h)\|_2\le C_h t^{5/2},\\
 \mathbb E[J_R(h)\prod_{j=1}^n X_R(f_j)]
 &=\sum_{j=1}^n\mathbb E\!\left[
       X_R(\operatorname{div}(h f_j))\prod_{a\ne j}X_R(f_a)\right]
                     +O_{h,f,n}(t^{-2}+R^{-2}).                       \tag{1}
 \end{split}
$$
每只 $L$ 读取距 $x$ 至多 $Cb$ 的原自旋，依赖模型与读取半径，平移及立方群协变。尺度的选择无需任何磁切线资料。误差在原格磁矩上计算，可有重复或重叠窗。沿实际磁子列用[基础稿](../input/foundation.md)的分布收敛取极限即得全磁阶平移接触。以下采用[三次得分](cubic-score.md)向量的符号；题面张量与散度配对的分部积分符号可随之选定。

## 对每个边界精确定标，再放宽可读磁阶

在 $D_{x,l}=x+[-l,l]^3$ 取 $l=\lfloor b/16\rfloor$，$v_l=l^3\sum_{|y|_\infty\le l}G(y)$。取 $\phi_\alpha(u)=u^\alpha$，$|\alpha|\le4$。归一化块磁向量为
$$
 Z_\alpha={1\over\sqrt{v_l}}\sum_{y\in D_{x,l}}\phi_\alpha((y-x)/l)\sigma_y.
$$
这里的 $\alpha=0$ 对应常数窗。令 $m=m_k(Z)$ 收集 $Z$ 中次数至多 $k$ 的不重复单项式。给定全部块外自旋 $\eta$，记 $B_\eta=\mathbb E_\eta[mm^t]$，设
$$
 S_{\eta,k}=m^t B_\eta^{-1}\mathbb E_\eta[\partial_{Z_0}m].
$$
对每个固定 $k$ 和充分大 $l$，[逆矩界 (1)](conditional-block-moment.md)保证此式有定义。它是满足
$$
 \mathbb E_\eta[S Q(Z)]=\mathbb E_\eta[\partial_{Z_0}Q(Z)]
                      \quad(\deg Q\le k)                                \tag{2}
$$
的唯一最小条件二范数解，因正交投影到这些单项式的张成即可。因此它随块平移和立方对称变换保持标量，常数槽给条件均值零。最近邻 Gibbs 性使上式仅需块内自旋和一层外边界，不依赖任意远处的条件数据。

需要随 $l$ 令 $k$ 增大而保持普通二范数一致。取[条件密度稿](conditional-magnetic-density.md)的 $Y=Z+\delta J$，$\delta=C/\sqrt{v_l}$。条件密度记 $p_\eta$。置 $T=-\partial_{0}\log p_\eta(Y)$，在零密度处赋零，并令 $\bar T=\mathbb E[T|Z,\eta]$。由该稿 (1)，
$$
 \sup_l\|\mathbb E_\eta T^2\|_{L^q(\eta)}\le C_q,\qquad
 \mathbb E_\eta[T m_k(Y)]=\mathbb E_\eta[\partial_0m_k(Y)] .
$$
第二式只在光滑化变量上分部积分。原变量的条件误差 $e=\mathbb E_\eta[\partial_0m_k(Z)-\bar T m_k(Z)]$ 在每个外部 $L^q$ 的范数至多 $C_{k,q}\delta$。确实 $m_k(Y)-m_k(Z)$ 和各一阶导数之差的条件二阶矩平方根在外 $L^{2q}$ 至多 $C_{k,q}\delta$，由多项式展开、噪声独立以及原磁矩界得到。对含 $T$ 的乘积作条件 Schwarz，再在边界上作 Hölder 即得此估计。将 $m^tB_\eta^{-1}e$ 加回 $\bar T$ 恰好消除误差，所费条件二范数平方为 $e^tB_\eta^{-1}e$。所以由最小性、逆矩界及三角不等式，
$$
 \left\|\sqrt{\mathbb E_\eta S_{\eta,k}^2}\right\|_{L^{2q}(\eta)}
                  \le C_q+C_{k,q}\delta .                              \tag{3}
$$
可逐段选择只依赖 $l$ 的整数 $k_l\uparrow\infty$，使每一固定整数 $q$ 的左边统一有界。例如在第 $k$ 段以前使 $l$ 超过该阶逆矩的起始门槛并使 $C_{k,q}\delta\le1$ 同时对 $q\le k$ 成立。最后定义原块得分 $F_{x,l}=S_{\eta,k_l}/\sqrt{v_l}$。

## 一只在校准块外取值的平滑磁腿

选非负光滑径向概率窗 $j$，支于 $1/2<|v|<1$。把 $j(v/b)$ 的采样归一成格点概率 $J_b(v)$。用上一稿的中心差分约定
$$
 k_{b,i}(v)=\tfrac12[J_b(v+e_i)-J_b(v-e_i)],\qquad
 d_{x,i}=\sum_v k_{b,i}(v)\sigma_{x+v},\qquad L_{x,i}=F_{x,l}d_{x,i}.
$$
对充分大 $b$，平滑腿完全在 $D_{x,l}$ 外。$\|d_{x,i}\|_q\le C_q\sqrt{V_b}$，其中 $V_b=b^{-5}\sum_{|z|_\infty\le Cb}G(z)$，来自紧支、$|k|\le C b^{-4}$、正磁包络的 Wick 界。$v_l$ 与 $b^3\sum_{|z|_\infty\le Cb}G(z)$ 同阶，由[输入](../input/foundation.md)的固定倍率比较。入口窗方差 $A_R^2$ 同样与 $R^3\sum_{|z|_\infty\le R}G(z)$ 同阶。因而
$$
 V_b/v_l\le C b^{-8},\qquad
 (R^4/A_R)\sqrt{V_b}\le C t^{5/2},\qquad \sqrt{v_l}/A_R\le C.
$$

将锚点逐坐标按模 $\lceil 5b\rceil$ 分色，每色扩大的支撑区域两两分离。给定该色全部校准块之并的外部时，读到的所有 $d_{x,i}$、各块的一层外边界都已固定，各 $F_{x,l}$ 条件独立、条件中心。对于一个锚点，$\mathbb E[F_{x,l}^2 d_{x,i}^2]\le C V_b/v_l$，由 (3) 的 $q=2$ 和 $d$ 的四矩得出。固定颜色的和因此只有同锚协方差。对各色的和作 Cauchy–Schwarz，颜色数 $O(b^3)$，锚点总数 $O_h(R^3)$，得到 $\|J_R(h)\|_2^2\le C_h R^5 b^3 V_b/v_l\le C_h t^5$。这是原普通概率范数的上界。

## 块内空间 Taylor 与磁窗相交的接触

写 $X_j=X_R(f_j)$。在块内将 $f_j(y/R)$ 替换成在 $x/R$ 的四阶 Taylor 多项式，块外原样，所得变量记为 $X'_j$。固定外边界时 $X'_j$ 是 $Z$ 的仿射函数，$\partial_{Z_0}X'_j=(\sqrt{v_l}/A_R)f_j(x/R)$。对任一固定有限 $q$，绝对权磁配对给
$$
 \|X'_j-X_j\|_q\le C_{q,f}\,t^{-5}\sqrt{v_l}/A_R,\qquad
                      \|X_j\|_q+\|X'_j\|_q\le C_{q,f}.
$$
达到 $k_l\ge n$ 后，以 (2) 作用于原块外固定的多项式系数，得
$$
 \mathbb E[F_{x,l}d_{x,i}\prod_j X'_j]
 =A_R^{-1}\sum_j f_j(x/R)\mathbb E[d_{x,i}\prod_{a\ne j}X'_a].
$$
两边换回原 $X_j$，左边用 $\|F_{x,l}\|_2\le C/\sqrt{v_l}$ 和磁因子乘积的普通二范数，右边直接用上述磁矩界。乘 $R$ 并求锚点和，误差至多 $C(R^4/A_R)\sqrt{V_b}\,t^{-5}\le C t^{-5/2}$。余下的 $R A_R^{-1}\sum_x (h_i f_j)(x/R)d_{x,i}$，将格点差分移到 $\smash{h_i f_j}$ 得正的中心导数再作 $J_b$ 平均。该窗与 $\partial_i(h_i f_j)$ 的一致误差为 $O(t^{-2}+R^{-2})$，支撑仍在固定紧集，原磁配对界便给 (1)。紧支联合测试的版本由多重 Fourier 展开得到，固定磁阶的上述常数只用有限阶测试半范数。此构造对每个物理位置的原磁窗皆作同一块内展开，接触重合处无需增加分支。

同一原块得分也给标量乘法得分。把平滑腿改为 $d_x^0=\sum_v J_b(v)\sigma_{x+v}$，并取 $I_R(g)=\sum_x g(x/R)F_{x,l}d_x^0$。磁腿固定阶范数至多 $C_q b\sqrt{V_b}$；原方差论证给 $\|I_R(g)\|_2\le C_g t^{3/2}$。同一条件微分将右侧各磁窗换成 $X_R(g f_j)$，误差 $O(t^{-2})$，来自偶概率窗的二阶平滑与块内 Taylor。故在需要时也可用局部标量项调整半密度与标量磁场形变之间的迹系数。

## 对原应力问题的范围

给定任意 $M_R\to\infty$，例如取目标比值 $\min(R^{1/4},M_R^{2/5})$ 再将 $b$ 四舍五入，即可使支撑物理半径趋零、保留全部固定阶接触并且 $\|J_R(h)\|_2\le C_h M_R$。原[局部膨胀的两磁实验](local-deformation-singularity.md)对这样的固定 $h$ 又使二范数必趋无穷；其下界证明只用与两磁乘积的配对，因此也适用于这里的力。上述上界允许为同一普通范数预先指定任意慢的发散预算。它控制读取半径和普通噪声之间的关系。

题面还要求在对称应变测试上构造分布。这里直接读取 $h$ 的值。当 $h$ 在某内窗附近为常向量时，块得分仍在该内窗附近取值；将这样的刚体平移接触移至支撑 $\operatorname{sym}\nabla h$ 的区域，并取得同一局部张量的混合分布界，仍是一般切线上的缺口。
