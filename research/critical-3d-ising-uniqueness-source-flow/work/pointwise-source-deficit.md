# 从体窗缺口到每一组指定格端点

设 $U=-\kappa_4/2$ 是原格真实接通权，$d_R=-\kappa_4(X_R(\psi))$，$h_R=\chi_R/R^3$。给定有限 $M>0$，存在只依 $M,\psi$ 与模型的 $c,C>0$。在所有充分大的实半径，任意四枚指定格点（可重复）满足
$$
 \begin{aligned}
 \operatorname{diam}_\infty\{x_i\}\le MR
   &\quad\Longrightarrow\quad U(\mathbf x)/h_R^2
                    \ge c\exp[-C d_R^{-1/3}],\\
 \operatorname{diam}_\infty\{x_i\}\le cR d_R^{1/3}
   &\quad\Longrightarrow\quad U(\mathbf x)/h_R^2\ge c\,d_R^3 .
 \end{aligned}                                                       \tag{1}
$$
第二个直径至少有 $c'R^{4/9}$ 格步。两式都是在原端点上的下界，无需抽取方向或格点。在第一式加上六个距离都在 $[\rho R,MR]$、$\rho>0$ 时，以任意指定配对产生的两条原有源电流真正接通的条件概率也至少为 $c_\rho e^{-C d_R^{-1/3}}$，因为该配对的二点乘积至多 $C_\rho h_R^2$。

在既有[逐点磁端传递](https://github.com/TheorySwampland/research-atlas-cache/blob/22d6c41a909d9524f55c0ec7b61c9564d4e5f09f/problem/0013-three-dimensional-ising-limit/attempt/20261207-gap-audit/work/pointwise-magnetic-transfer.md)里，固定宏观比例的逐点下界指数为 $-C(1+d_R^{-1/3})\log(4/d_R)$。以下沿用相邻[局部时钟换端](../../critical-3d-ising-lorentzian/work/one-clock-four-leg-relay.md)的研究输入，用轴向转移谱去掉额外对数，并取得第二行的代数估计。

## 四个磁端都放在起始小盒外

给 $1\le r\le c_1R$，取边长与 $r$ 可比的立方内的均匀概率 $A$，将它放在四端的同一侧，使其到每端的 $\ell^\infty$ 距离在 $[c_0r,D_0r/3]$，每个 $\ell^1$ 距离至多 $D_0r$。当四端直径不超过固定 $M_0r$ 时总可作此放置；$c_0,D_0$ 此后固定。记 $L=\sup_{\operatorname{supp} A}GA$ 和 $q(n)=G(ne_1)$。由原二点的空间单调性，各枚点源 $g_i=\delta_{x_i}$ 满足
$$
 m_i:=\inf_A Gg_i\ge q(\lceil D_0r\rceil),\qquad
 \sup_A Gg_i\le q(\lfloor c_0r\rfloor),\qquad
 L\le C\,\chi_R/r^3 .
$$
最后一式用平移行和估计。用与 $A$ 同样大小的整格平移盒覆盖原参考窗，其概率源由这些盒上均匀概率的正组合上盖，系数总和有界。四槽 Hölder、平移不变性及 $R^3 b_R\asymp h_R^{-1/2}$ 给 $U(A^4)\ge c\,d_R h_R^2$，与 $r/R$ 无关。[覆盖及源强的换算](four-end-shape-probability.md)

设 $K=\max_i(\sup_A Gg_i)/m_i$。从局部时钟换端式 (5)–(7) 依次传出全部四条腿，每步损失至多一个下盖因子 $c_m(1+K)^{-m}m_i/L$，$m=1,2,3,4$。这是[三槽推导](four-end-shape-probability.md)中的同一归纳：若尚有 $m-1$ 枚外端，其清钟导数相对零时刻的大小至多 $C_m(1+K)^m$，积分长 $c_m(1+K)^{-m}$ 的时间段即可。得
$$
 U(\mathbf x)\ge c\,d_R h_R^2 (1+K)^{-10}
                   \prod_{i=1}^4(m_i/L).                              \tag{2}
$$
先在包含全部窗的有限自由图应用换端式，固定 $R,r$ 耗尽外盒，有限个点的磁腿及四点均趋向这里的临界值。

对第一行取 $r=c_1 R$ 并适当增大 $M_0,D_0$。记 $v=\min(1,q(\lceil D_0r\rceil)/h_R)$；由于点到起始盒有固定宏观距离，行和与 MMS 给 $\sup_A Gg_i\le C h_R$。于是 $m_i/L\ge cv$、$K\le C/v$，得到 $U/h_R^2\ge c d_R v^{14}$。[轴谱磁腿估计 (2)](four-end-shape-probability.md)给 $v\ge c u_R\exp[-C/\sqrt{u_R}]$ 和 $d_R\le C u_R^{3/2}$。在 $0<d_R\le2$ 上把幂前因子吸收到指数常数，即得 (1) 第一行。

## 一批对所有端点共同可用的壳

取 $M_0=1$ 并固定刚才的放置常数。按[形状稿的二幂壳估计 (7)–(8)](four-end-shape-probability.md)记 $x_j=c_12^{-j}$、$r_j=x_jR$、$v_j=x_j^3q(\lceil D_0 r_j\rceil)/h_R$。可增大 $D_0$ 以覆盖参考窗差集。保留的壳都满足
$$
 x_j\ge c_2d_R^{1/3},\quad
 q(\lfloor c_0r_j\rfloor)\le K_0 q(\lceil D_0r_j\rceil),\quad
 \sum_{\rm 保留}x_j v_j^{2/3}\ge c_3d_R^{1/3}.
$$
这些壳只用原二点及参考窗选择。因 $\sum_j x_j\le2c_1$，其中至少有一层 $v_j\ge c_4\sqrt{d_R}$。对任何直径至多 $c_2R d_R^{1/3}$ 的四端，固定这一共同尺度 $r_j$，再平移起始盒。上节在此时给 $K\le K_0$、每条 $m_i/L\ge c v_j$。式 (2) 给 $U(\mathbf x)/h_R^2\ge c d_R v_j^4\ge c' d_R^3$。由 $d_R\gtrsim R^{-5/3}$ 得直径范围的下界。

由此，小尺度端点可直接给大窗缺口的反向约束。例如在直径 $o(R^{4/9})$ 的任意指定端点上，$d_R\le C[U(\mathbf x)/h_R^2]^{1/3}$。在固定宏观间距上，若一组端点的归一接通权 $\epsilon_R=U(\mathbf x)/h_R^2$ 很小，则 $d_R\le C[\log(1/\epsilon_R)]^{-3}$。后一式将真实逐点样本的稀缺程度传回完整源的非高斯误差。两式都没有选定 $d_R$ 的实际渐近行为。


## 二点平台上的无对数损失及更高阶原位响应

在 $q(\lceil D_0c_1R\rceil)\ge\eta h_R$ 的实际宽度上，第一种放盒构造在 (2) 已经给
$$
 U(\mathbf x)/h_R^2\ge c\,\eta^{14} d_R .
$$
当 $\eta>0$ 固定时它线性保留同宽缺口，包括 $d_R\to0$。对固定的宏观距离范围，这消去了[全部访问矩下界](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0013-three-dimensional-ising-limit/attempt/20261207-gap-audit/work/magnetic-port-moment.md)中的 $\log^{-6}(C/(\eta d_R))$ 损失；那一估计对变化的 $\eta$ 给较小的三次幂。沿每条有非零非接触协方差的收敛子列，(2) 的热位移下界保证上述固定平台存在。

还能把这个逐点估计直接用于同一批实宽度的所有偶阶。设 $A,B,C,D$ 是指定的四个格自旋，所有距离至多 $MR$、$A,B$ 间距离至少 $\rho R$，$\rho>0$。对 $k\ge1$，原根展开给
$$
 \frac{(-1)^k\kappa_{2k+2}(A,B,C^k,D^k)}{h_R^{k+1}}
 \ge k!\,\frac{(2U(A,B,C,D)/h_R^2)^k}{(G(A,B)/h_R)^{k-1}}
 \ge k!\,c_{\rho,M}^{\,k}\,(\eta^{14}d_R)^k .
$$
$C^k,D^k$ 各表示 $k$ 枚标号槽；最后一步用 $G(A,B)\le C_\rho h_R$。若无统一平台，仍可将括号内换为 $c\exp[-C d_R^{-1/3}]$。该推论保留四个指定位置及实际场归一；其余槽重复在两枚指定端。[原根的逐阶 Jensen 比较，式 (2a)](https://github.com/TheorySwampland/research-atlas-cache/blob/37f5e4153ad350dd6ea080f2bd85add724be4963/problem/0013-three-dimensional-ising-limit/attempt/20261207-gap-audit/work/even-magnetic-port.md)
