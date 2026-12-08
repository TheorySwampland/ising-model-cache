# 从同半径的轴向二点函数控制 Binder 缺口

本文先只用反射电流、滑动红外和轴向核等已列输入。采用源流单元更强的平面删键结果后，原模型排除了文中的 $n^{3/2}G_n\to0$ 和 $\chi_n/n^{3/2}\to0$ 两种低谷。[较强平面删键输入与端点排除](susceptibility-endpoint.md)

固定入口的三维最近邻临界零场自由态。用 $\psi\ge0$ 的方差一归一化 $X_n=b_n\sum_x\psi(x/n)\sigma_x$，写 $B_n=3-E X_n^4$，$\chi_n=\sum_{|x|_\infty\le n}G(x)$，$G_n=G(ne_1)$。对同一整数半径定义
$$
 Z_n=\chi_n/n^{3/2},\qquad A_n=n^3G_n/\chi_n,\qquad
 \gamma_n=Z_n A_n=n^{3/2}G_n .
$$
常数可依赖固定窗和相互作用。一致地有
$$
 B_n\ \le C\min\left\{Z_n^2,\ 
       [1+\log^+(1/A_n)]^{-3}\right\}.                         \tag{1}
$$
特别地，
$$
 B_n\ge\delta>0\quad\Longrightarrow\quad
  n^{3/2}G_n\ge c\sqrt{\delta}\exp(-C\delta^{-1/3}).            \tag{2}
$$
这是同一尺度原格概率的有限尺度估计。如果沿某列 $\gamma_n\to0$，该列的**每一个**归一化场切线都是高斯场。其协方差可以随子列而异。前篇已证明，这种轴向低谷一旦出现，整个尺度族确有不同协方差切线。

## 两种四点上界

树图不等式给出
$$
 B_n\le C b_n^4\sum_u\left[\sum_x\psi(x/n)G(x-u)\right]^4 .
$$
在固定倍的支撑格盒内，括号至多 $C\chi_n$。在其外，令 $r=|u|_\infty$；轴向比较、单位的壳层界和滑动红外界 $\chi_{Cr}\le C(r/n)^2\chi_n$ 给出 $G(u-x)\le C\chi_n/(n^2r)$。故括号至多 $Cn\chi_n/r$。求和得 $B_n\le C b_n^4 n^3\chi_n^4\le C Z_n^2$。这里用普通、任意维适用的树图不等式。见 [Aizenman–Duminil-Copin，式 (1.20)](https://arxiv.org/abs/1912.07973)。

另一估计只用 Lebowitz 与 Griffiths 不等式。记四个格点的三个 Wick 配对乘积为 $P_1,P_2,P_3$，四阶截断函数为 $U_4$。四点矩大于等于其中任一个 $P_i$，故
$$
 0\le -U_4\le\sum P_i-\max P_i
          \le 2\sum_{i<j}\sqrt{P_iP_j}.
$$
每个根号是一条四边环上四个 $\sqrt{G}$ 的乘积，格点相同时仍成立。令 $q(z)=\sqrt{G(z)}\,\mathbf1_{\{|z|_\infty\le C_\psi n\}}$。固定第一个顶点，松开其余顶点的支撑限制，环的和为 $(q*q*q*q)(0)=\|q*q\|_2^2\le\|q\|_{4/3}^4$。因此
$$
 B_n\le {C\over n^3\chi_n^2}
     \left(\sum_{|z|_\infty\le C_\psi n}G(z)^{2/3}\right)^3 .
 \tag{3}
$$
这在任一半径上都保留了原二点函数在窗内的实际分布。

## 轴向谱对环图的估计

设 $L=1+\log^+(1/A_n)$，$k=\lfloor n/L\rfloor$。只需处理 $L\ge 3$。临界粗下界 $G_n\ge c n^{-2}$ 和 $\chi_n\le Cn^2$ 给出 $L\le C\log(2+n)$，因而 $k\asymp n/L$。记 $g_j=n^3G_j/\chi_n$。壳层比较 $k^3G_k\le C\chi_{Ck}\le C\chi_n$ 给出 $g_k\le C L^3$。轴向转移谱为正使 $G_j$ 对数凸。在 $k\le j\le n$ 用端点 $k,n$ 作插值，得
$$
 g_j\le (C L^3)^{1-\theta}A_n^\theta
       \le C L^3 e^{-cLj/n},\qquad \theta=(j-k)/(n-k).
$$
对 $j\ge n$ 用轴向单调性得 $g_j\le A_n$。各向比较 $G(z)\le G_{|z|_\infty}$ 可由同一正转移算子直接得到：沿最大坐标取轴，横向平移是与转移算子可交换的酉算子，分半转移后应用 Cauchy–Schwarz。

对内盒 $|z|_\infty\le k$，Hölder 给出 $\sum G(z)^{2/3}\le C k\chi_n^{2/3}$。在 $k<|z|_\infty\le n$ 按壳计数，上式插值的贡献至多
$$
 C(\chi_n/n^3)^{2/3} L^2 \sum_{j\ge1}j^2 e^{-cLj/n}
 \le C n\chi_n^{2/3}/L .
$$
余下到 $C_\psi n$ 的壳层，由 $A_n^{2/3}\le C/L$ 得到同一上界。代回 (3) 得 $B_n\le C/L^3$，与树图界合起来即 (1)。由 $B_n\ge\delta$ 分别下界 $Z_n,A_n$ 即得 (2)。当 $B_n\to0$ 时，固定正窗的零场 Binder 刚性及混合矩紧性将消失的四阶缺口提升到每个切线的全场高斯性。

## 相邻斜率的两个端点

记 $h_n=nG_n$，$a_n=-n(h_{n+1}-h_n)/h_n$。另有归一化无关的逐尺度界
$$
 B_n\le C(1+[a_n]_+)^{-3}.
 \tag{4}
$$
事实上 $s_n=1-G_{n+1}/G_n=(a_n+1)/(n+1)$ 非增，故 $G_n/G_{\lfloor n/2\rfloor}\le(1-s_n)^{n-\lfloor n/2\rfloor}$。半径 $n/2$ 的壳层上界给出 $A_n\le C e^{-c[a_n]_+}$。(1) 立即给出 (4)。若 $a_n\to+\infty$，则 $A_n\to0$；沿该列任一场切线的正距离核在单位距离处为零。其拉普拉斯谱为正，故全部正距离协方差消失。于是此列的唯一极限为由 $\psi$ 校准的白噪声。取整误差在固定比例的轴向收敛中消失。

若 $a_n\to0$，则已有轴向矩公式 $J_{n,1}=a_n J_{n,0}$ 和 $J_{n,0}\asymp A_n\le C$ 给出每个切线的 $\int m e^{-m}\rho(dm)=0$。正距离谱仅可支撑于零质量，有限谱高斯刚性适用。因此该列的每个切线都是一个无质量高斯自由场与独立白噪声之和，两部分的系数非负，由参考方差约束。若另有 $A_n$ 的正距离幅度被固定（具体为 $J_{n,0}$ 收敛），两部分的系数都唯一。若某个这样的切线含有两种成分，则让它作任意正伸缩并取轨道闭包，原模型切线集中同时出现纯白噪声和纯无质量高斯自由场。在全实尺度 $a_n\to0$ 的情形，前篇的无接触项论证给出纯无质量高斯自由场。

[轴向谱矩与协方差选择](axial-mass-determinant.md) · [正窗的归一化 Binder 比较](common-magnetic-reference.md) · [有限谱的高斯刚性](../../critical-3d-ising-stress-reconstruction/work/finite-spectrum-rigidity.md)
