# 稀疏钉点的硬场熵、首零点与固定振幅

设 $A$ 是原格中 $N$ 个不同的站，$S_A=\sum_{x\in A}\sigma_x$，所用零场态为临界或真实亚临界无限自由态。令
$$
 P_A(t)=\Big\langle\prod_{x\in A}(1+t\sigma_x)\Big\rangle,
 \quad C_2=\sum_{i<j}G(x_i,x_j),\quad H_A=\log[2^N\Pr(\sigma_x=+1\ \forall x\in A)].
$$
$P_A(1)=e^{H_A}$。以下用这个实际联合概率给出同一钉点几何对全部候选 $1\le p\le3/2$ 的振幅反演，还确定不同稀疏度下原温度的首零点与硬钉响应。

## 一种几何读出全部候选振幅

取整数 $\ell\to\infty$，$k=\lfloor(7/4)\log_2\ell\rfloor$、$N=2^k$、$D_k=\{\sum_{j=0}^{k-1}\epsilon_j16^j:\epsilon_j\in\{0,1\}\}$、$A=\{\ell d e_1:d\in D_k\}$。在临界温度或实际易感率 $\chi=\ell^{16}$ 的一个暖温度读取 $H_\ell=H_A$。对任意 $1\le p\le3/2$、$0<K<\infty$，有
$$
 \frac{\ell^p H_\ell}{N}\longrightarrow K
 \quad\Longleftrightarrow\quad G_c(0,re_1)\sim (K/c_p)r^{-p}.        \tag{1}
$$
其中 $c_p$ 可独立于 Ising 模型计算。令 $U_j,V_j$ 独立均匀分布于 $D_j$，并取 $D_0=\{0\}$，则
$$
 c_p=\frac12+\sum_{j\ge1}2^{j-1}\mathbb E(16^j+U_j-V_j)^{-p}.
$$
在 (1) 成立时，硬钉事件相对 $2^{-N}$ 的对数修正本身按 $\ell^{7/4-p}$ 增长。因此 $H_\ell$ 的绝对读数误差为 $o(N\ell^{-p})$ 就保留同一振幅。利用原有轴向正则变化的角向反演，欧氏各方向的振幅也为 $K/c_p$。左侧正有限极限目前尚待在原模型证明。[轴向正则变化与角向极限](../../critical-3d-ising-lorentzian/work/endpoint-axial-window.md)

为证，先给各种几何共用的恒等式。由多变量 Lee–Yang，偶多项式 $P_A(t)$ 的零点都是纯虚数。确实令 $t=\tanh h$，$\langle e^{h S_A}\rangle=(\cosh h)^N P_A(t)$。对 $\Re t>0$、$t\ne1$ 可选 $h=\tfrac12\log[(1+t)/(1-t)]$、$\Re h>0$；$P_A(1)>0$。偶性排除另一侧。因此可写 $P_A(t)=\prod_j(1+t^2/\tau_j^2)$，取正高度并计重数。记 $C_4=\sum_{i<j<k<l}\langle\sigma_i\sigma_j\sigma_k\sigma_l\rangle$、$Q_A=\sum_j\tau_j^{-4}$，则
$$
 \sum_j\tau_j^{-2}=C_2,\qquad Q_A=C_2^2-2C_4
       =\frac{-\kappa_4(S_A)-8\operatorname{Var}(S_A)+6N}{12},
 \qquad 0\le t^2 C_2-\log P_A(t)\le\tfrac12 t^4 Q_A.                 \tag{2}
$$
前两式逐项比较系数；第三式亦可从 $\log\langle e^{hS_A}\rangle=N\log\cosh h+\log P_A(\tanh h)$ 展开。最后只需 $0\le u-\log(1+u)\le u^2/2$。在 $C_2^2-2C_4$ 的配对展开中，四个互异的标签贡献 $2\sum_{i<j<k<l}(-U_4(i,j,k,l))$；余项由重合的两条边组成，总量至多 $C\sum_i(\sum_{j\ne i}G(x_i,x_j))^2$。[李–杨定理 8.1(a)](https://arxiv.org/pdf/0809.3087#page=22) · [任意指定配对的原流上盖 (3.11)](https://arxiv.org/html/1912.07973v4#S3)

对上述十六进制阵列，仅用原红外 $q_\beta(r)\le C/(1+r)$ 就有
$$
             Q_A\le C N\ell^{-2},\qquad H_\ell=C_2+O(\ell^{-1/4}).    \tag{3}
$$
固定一站，按相异的最高数字 $j$ 分层，其他站到它的距离在 $[c\ell16^j,C\ell16^j]$，该层至多 $2^j$ 站，其中可取 $c=14/15$。故非对角行和为 $O(\ell^{-1})$。四个互异站按它们最高的相异数字 $j$ 分类；固定其中一站，其他三站的配置数至多 $C8^j$。选直径两端为一个配对，其余两站间距至少 $\ell$。原整数电流上盖 $-U_4\le2G_{ab}G_{cd}$ 支付 $C\ell^{-2}16^{-j}$，几何级数收敛。代 (2) 得 (3)。

写 $q(n)=G_c(0,ne_1)$。在暖温，全部 $C_2$ 从暖值换至临界值的损失为 $O(N^2\ell^{-4})=o(1)$，因为易感率钟的全格温差上盖为 $C\chi^{-1/4}$。不论采用哪种温度，互不重叠的最近二元块及自旋 FKG 给 $H_\ell\ge(N/2)\log(1+q_\beta(\ell))$。由 (1) 左侧可先推出 $q(\ell)\le C\ell^{-p}$；正向已有此上盖。临界 $C_2/N$ 在最高相异位 $0\le j<k$ 的贡献分别为 $2^{j-1}\mathbb E q((16^j+U_j-V_j)\ell)$，其中 $j=0$ 恰为 $q(\ell)/2$。在乘 $\ell^p$ 后，截去或补回 $j\ge k$ 的总误差均为 $o(1)$。正向由支配收敛得常数 $c_p$。反向记 $e_\ell=\ell^p q(\ell)-K/c_p$，已知有界。代入 (3) 与该级数得到
$$
 \tfrac12e_\ell+\sum_{j\ge1}2^{j-1}\mathbb E[m_j^{-p}e_{m_j\ell}]=o(1),
 \qquad m_j=16^j+U_j-V_j.
$$
余项权之和至多 $\sum_{j\ge1}2^{j-1}/(c16^j)<1/2$（$p\ge1$）。取 $\limsup|e_\ell|$ 给出零，完成 (1)。[亚临界全格温差 (2)](thermal-secant.md)

## 硬钉的根磁化与规则阵列

在有限集 $A$ 上给每站相同的实场 $h$，记根磁化 $m_o(h)$、$t=\tanh h$、$T=\sum_{x\in A}G(o,x)>0$ 和 $D=-\kappa(\sigma_o,S_A,S_A,S_A)$。则
$$
 \frac{T}{1+t^2(D-2T)/(6T)}\le \frac{m_o(h)}t\le T,
 \qquad D-2T\ge0 \quad(0<t\le1).                                   \tag{4}
$$
$t=1$ 代表全体硬钉正。根磁化是 $t$ 的奇有理函数，由根处另设独立场的多变量 Lee–Yang 论证，其在 $\Re t>0$ 有非负实部；逆映射取法如上，$t=1$ 处连续。故 $m_o(\operatorname{arctanh}t)/t$ 对 $t^2$ 仍有正 Stieltjes 表示。其截距为 $T$，斜率为 $-(D-2T)/6$，因为 $\operatorname{arctanh}t=t+t^3/3+O(t^5)$。谱 Jensen 即得 (4)。三枚场端同位时的四点亏损恰为 $2G(o,x)$；此处三端同位的全部局部饱和已精确扣除。[根磁化的正实部与 Stieltjes 证明](axial-field.md#同温的顺序配对与正谱)

取公差 $\ell$ 的 $N\ge2$ 个轴向站，落在距原点约 $R=N\ell$ 的 $[R,2R]e_1$ 内。按场站的下标 $i\le j\le k$ 排序，指定配对 $-U_4(o,x_i,x_j,x_k)\le2G(o,x_j)q_\beta((k-i)\ell)$。除去 $i=j=k$ 后，固定 $j$、$a=k-i\ge1$ 至多 $a+1$ 对。因而
$$
 (D-2T)/T\le C\sum_{a=1}^{N-1}(a+1)q_\beta(a\ell).
                                                                         \tag{5}
$$
红外给右端 $O(N^2/R)$；只要 $N=o(\sqrt R)$，就有 $m_o(h)\sim tT$，相对误差对全部实剂量直至硬正一致。这是一条不需空间指数的原模型强场加和律。

最小真虚场高度 $y_1$ 还满足
$$
 0\le\pi/2-y_1\le Q_A^{1/4},\qquad
 Q_A\le C N^4/R^2 .                                                    \tag{6}
$$
有 $\tau_j$ 时 $y_1=\arctan\min_j\tau_j$；没有时 $y_1=\pi/2$。这是因为 $(\cosh h)^N P_A(\tanh h)$ 在一周期内只有这些映回的零点及可能剩余的 $\cosh h$ 零点。所有真零点到最近的 $i(\pi/2+\pi\mathbb Z)$ 都有同一上盖。为证 $Q_A$，非对角行和由红外给 $O(\ell^{-1}\log(2N))$。互异四点 $i<j<k<l$ 用配对 $(i,k),(j,l)$，固定 $k-i=m$ 后，
$$
 \sum_{j=i+1}^{k-1}\sum_{l=k+1}^N(l-j)^{-1}
        \le C m[1+\log(N/m)].
$$
这可按 $l-j\le m$（每距至多 $l-j$ 对）与更大距离（每距至多 $m$ 对）分别求和。乘 $m^{-1}$ 后对 $m,i$ 求和为 $O(N^2)$。连同重合项得 $Q_A\le C\ell^{-2}N^2$。更一般地，若有任一 $1<b<3/2$ 的 $q(r)\le C_b r^{-b}$，内双和的 $b$ 次幂版本至多 $C_b m^{2-b}$，先求 $l-k$ 至无穷再求 $k-j$ 即得。于是
$$
 Q_A\le C_b\ell^{-2b}N^{4-2b}=C_b N^4/R^{2b},\qquad
 (D-2T)/T\le C_b N^2/R^b.                                            \tag{7}
$$
因此若 $N=R^{d+o(1)}$、$d<3/4$，观察到 $\pi/2-y_1$ 在一列有固定正下界，或者观察到 $m_o(+\infty)/(2m_o(\operatorname{arctanh}(1/2)))$ 在一列低于 $1-\delta$，均有 $p_*\le2d$（当 $2d\ge1$）。两个真实场的比较无需令剂量趋零。

## 原空间边际的钉点维数

若 $p_*=3/2$，$N=R^{d+o(1)}$、$0<d\le1$，取临界或 $\chi=R^8$ 的暖温。则 $T=R^{d-3/2+o(1)}$。对 $d<3/4$，(7) 给
$$
 y_1\to\pi/2,\quad m_o(h)/(tT)\to1\quad\text{对 }0<t\le1\text{ 一致},
 \qquad H_A=C_2+o(1).                                                \tag{8}
$$
例如 $3/5<d<3/4$ 时，最近二元关系给 $C_2\ge(N-1)q_\beta(\ell)\ge R^{(5/2)d-3/2-o(1)}$，硬正事件概率相对 $2^{-N}$ 的比值按指数增长，而 (8) 的对数余项趋零。

对 $d>3/4$ 有
$$
 y_1=R^{3/4-d+o(1)},\qquad m_o(+\infty)=R^{-3/4+o(1)}.              \tag{9}
$$
(7) 给 $y_1\ge R^{3/4-d-o(1)}$；选 $t=R^{3/4-d}$ 入 (4)–(5) 即得硬钉下盖。另一侧由球外全正边界上盖 $b_c(\lfloor R/2\rfloor)=R^{-3/4+o(1)}$。更具体地，原 $h$ 变量的根 Stieltjes 谱支撑于零点高度平方 $u\ge y_1^2$，故 $m_o(h)\ge h T/(1+h^2/y_1^2)$。取 $h=y_1$、用钉正单调性得 $y_1\le2 b_c(\lfloor R/2\rfloor)/T$，完成 (9)。在 $d=3/4$ 这些比较只给首零点的对数幂为零。[端点两点、正边界上盖与有限线场零点](line-nonlinearity.md)

临界维数几何上还能得到独立于 $p_*$ 的真实非加和性。规则取 $N=\ell^3$、$R=\ell^4$。$P_A$ 至多有 $N/2$ 对零点，由 (2) 与 $\log(1+u)$ 的凹性，
$$
 C_2-H_A\ge C_2-\tfrac N2\log(1+2C_2/N)
      \ge c C_2^2/N\ge c' N q_\beta(\ell)^2.                        \tag{10}
$$
红外使 $C_2/N\le C\ell^{-1}\log(2N)=o(1)$，故第二步有统一常数。仓内全尺度结论给某个固定 $\sigma>0$ 使 $\ell^{3/2}q(\ell)/(\log\log\ell)^\sigma\to\infty$，其依赖包括滑动下指数、加权四点与有限强度清除。于是 $(C_2-H_A)/(\log\log\ell)^{2\sigma}\to\infty$，在临界与上述暖温均然。即使未确定 $y_1$ 在阈值的绝对大小，硬钉熵偏离二点和的方向和增长量已可验证。[全尺度轴向下盖 (1)](../../critical-3d-ising-uniqueness-source-flow/work/all-scale-marginal-amplitude.md)

平面阵列也有 (8)–(9) 的同一转折。将 $A$ 改为距根 $\asymp R$ 的平面正方形内 $K\times K$ 个公差 $\ell$ 的点，$N=K^2,\ R\asymp K\ell$，此时 $0<d\le2$。当 $1\le b<3/2$ 且 $G(x)\le C_b(1+|x|)^{-b}$，二维格壳直接给每站的非对角行和至多 $C_b\ell^{-b}K^{2-b}$。所以 $C_2\le C_bN^2 R^{-b}$，$Q_A\le C_2^2$；对根的三个互异或部分重合标签，选不同的两场点作其中一对，留下另一场点与根配对。计有限个排列可得 $D-2T\le C T C_2$。代入同一根谱、零点与正边界论证即给成组平面钉点的结论，包含 $d>1$ 的密集情形。对这两种阵列，在任意固定 $s\ge0$ 的 $h=R^{-s}$，进一步有 $m_o(h)=R^{-\max(3/4,\,3/2-d+s)+o(1)}$：弱侧由 (4) 与 $m_o\le tT$ 夹住，强侧用 $t=R^{3/4-d}$ 的响应和场单调性。全部端点公式均是有条件的，尚未证明原模型偏离该端点。
