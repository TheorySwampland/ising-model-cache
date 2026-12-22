# 一阶四点分布所需的原格发散量

在三维最近邻、零场、精确临界的无限自由态写 $G(x)=\langle\sigma_0\sigma_x\rangle$、$q(n)=G(ne_1)$、$D_4=-\kappa_4$。固定一个非零非负光滑体测试 $\psi$，使用经典规范 $\Phi_R(\psi)=R^{-5/2}\sum_x\psi(x/R)\sigma_x$。若存在 $c_0>0$ 使 $q(2n)\ge c_0q(n)$ 对一切充分大的 $n$ 成立，定义
$$
  L_j=2^jq(2^j),\quad Q_j=1+\sum_{k=0}^{j}L_k,\quad
  B_j=-\kappa_4\big(\Phi_{2^j}(\psi),\Phi_{2^j}(\psi),
                      \Phi_{2^j}(\psi),\Phi_{2^j}(\psi)\big).
$$
则有 $B_j\ge c_\psi L_j^3/Q_j$。特别是，若 $\lim_{n\to\infty}nq(n)=A_c>0$，原格上 $\sum_{j\le N} B_j\ge c_\psi\log(2+N)$。以下证明在 $\psi>0$ 的内部四个预定分离小体窗上已经给出同一下界。它只需单条最近邻路径和一枚独立磁腿的两访。

## 固定四个实际磁端

令 $H$ 为有限自由盒。固定互异格点 $a,b,c,d$，以 $p_H$ 记原 $ab,cd$ 两份独立带源整数电流在并图中四端接通的概率。由开关引理
$$
        D_{4,H}(a,b,c,d)=2G_H(a,b)G_H(c,d)p_H.
$$
令 $S$ 为第一份电流的全部正边中含 $a$ 的分量，令 $K$ 为独立的 $cd$ 源加一份独立真空的完整源分量。有
$$
        \Pr(S\cap K\ne\varnothing)\le2p_H-p_H^2.\tag{1}
$$
把 $S$ 及其内部红记录固定后，红电流在 $D=H-S$ 中是无源自由电流，通往 $S$ 的红键全部为空。记 $\rho$ 为此时原两电流四端接通的概率，$h$ 为独立增广探针碰到 $S$ 的概率。若 $c,d$ 均在 $D$ 内并在 $D$ 连通，置 $\gamma=G_D(c,d)/G_H(c,d)\le1$。对 $D$ 上的 $cd$ 源加真空分量 $T$，写 $Z_J$ 为 $J$ 的零源整数电流配分和，置 $\theta=(Z_{H-T}/Z_H)/(Z_{D-T}/Z_D)$。逐一给 $T$ 的内部双电流着色记录计权，边界零边的权为一。相比都在 $D$ 中抽取的两色，原两电流分离时只有蓝色可在 $H-T$ 内活动，独立探针避开 $S$ 时则两色都在 $H-T$ 内活动。因此
$$
       1-\rho=\gamma E_D\theta,\qquad 1-h=\gamma E_D\theta^2.
$$
$G_D(c,d)=0$ 或 $c,d$ 有端点被删时，两种试验都必碰 $S$。Cauchy–Schwarz 给 $(1-\rho)^2\le1-h$，平均并用 $E\rho=p_H$ 即得 (1)。因此 $S$ 中任何按红记录选择的单条路径也享有同一独立探针命中率上盖。[完整单色分量的逐记录展开](single-current-distance.md#给定完整单色源分量)

在 $\{\psi>0\}$ 的一个球内选四个相距固定正距离的闭小立方体，令 $a,b,c,d$ 位于其各自的 $R$ 倍格窗中。固定 $\delta>0$ 足够小，从 $a$ 的任一 $ab$ 正边路径必先横穿 $a+Q_{\lfloor\delta R\rfloor}$。取其在每个整数 $\ell^\infty$ 半径 $0\le i\le\lfloor\delta R\rfloor$ 上首次到达的格点 $v_i$。它们与 $c,d$ 的距离在 $[c_1R,C_1R]$ 内，且 $|v_i-v_k|_\infty\ge|i-k|$。按预设次序选择路径即可。给定红记录，令 $X$ 为 $\mathbf1_{\{v_i\in K\}}$ 的算术平均。有限图上
$$
\begin{split}
  \Pr(v\in K)&=\frac{G_H(c,v)G_H(v,d)}{G_H(c,d)},\\
  \Pr(v,w\in K)&\le
   \frac{G_H(v,w)[G_H(c,v)G_H(w,d)+G_H(c,w)G_H(v,d)]}{G_H(c,d)}.
\end{split}\tag{2}
$$
第二行同时保留两种访问次序，对 $v=w$ 也给上界。[Aizenman 与 Duminil-Copin，命题 A.3 及有限图证明](https://arxiv.org/html/1912.07973v4#A1.SS2)

对每个固定 $R$ 先耗尽 $H$。参与 (2) 的全部单腿端点都在预定有限区域，只须用该区内最小和最大二点值，无需无穷红路径的收敛。MMS 的轴向包络和 $q$ 的固定倍率比较使每条连接 $c$ 或 $d$ 与该内壳的全格磁腿以及 $G(c,d)$ 都在 $[c_2q(R),C_2q(R)]$ 内。另有 $G_H(v_i,v_k)\le G(v_i-v_k)\le q(|i-k|)$。充分大外盒中对每份红记录因而有
$$
       EX\ge c q(R),\qquad EX^2\le \frac{Cq(R)}{R}
                                \Big[1+\sum_{i\le C R}q(i)\Big].
$$
用 $(EX)^2\le EX^2\Pr(X>0)$ 及 (1)，再将有限图的四点与两点取到自由极限，得到逐格端点下界
$$
 D_4(a,b,c,d)\ge c\,
       \frac{R\,q(R)^3}{1+\sum_{i\le C R}q(i)}.                    \tag{3}
$$
四个宏观格窗内常数统一，所需外盒大小可依 $R$ 而定。更一般的原格路径估计亦可直接用于这些位置。[原对称磁源的逐层取点估计](tetrahedron-contact.md#精确临界的原生概率下界) · [有限图固定端点的路径容量，式 (13)–(17)](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/fixed-endpoint-path-defect.md)

## 倍增尺度上的经典规范

在所选四窗上 $\psi$ 有正常数下界，四端点数组的数目至少为 $c R^{12}$。其余数组的 $D_4$ 非负。乘 $R^{-10}$ 的经典四点规范，代入 (3) 得
$$
 B_j\ge c_\psi\,\frac{(2^j q(2^j))^3}{1+\sum_{i\le C2^j}q(i)}
      \ge c'_\psi\,\frac{L_j^3}{Q_j}.
$$
末步按二幂分壳并用轴向单调性；最外的固定数目壳最多各付 $C L_j$。当 $L_j\to A_c>0$，右端至少为 $c_\psi/(1+j)$。这一发散准则也可用于正振幅以外的候选。若由另外的论证得到 $\sum_j B_j<\infty$，则必有 $\sum_j L_j^3/Q_j<\infty$。例如 $L_j\asymp [\log(2+j)]^{-\alpha}$、$0\le\alpha\le1/2$ 同样会使原格经典缺口和发散。这里 $R=2^j$，所以这些慢因子对应于格距的双重对数。

## 免去固定倍率的二点下界

即使 $q(2n)/q(n)$ 没有正下界，式 (2) 的分母 $G_H(c,d)$ 仍可在恢复 $D_{4,H}$ 时精确消去。四个固定小窗和选定的壳给常数 $0<c<C$。在耗尽后的各个可能红点 $v_i$ 上用
$$
 G(c,v_i),G(v_i,d),G(a,b)\ge q(\lceil CR\rceil),\qquad
 G(c,v_i),G(v_i,d)\le q(\lfloor cR\rfloor).
$$
用 (2) 作同一二阶矩计算，得到
$$
 D_4(a,b,c,d)\ \ge\
  \frac{c'R\,q(\lceil CR\rceil)^5}
       {q(\lfloor cR\rfloor)^2[1+\sum_{i\le C R}q(i)]}.
$$
增加一个固定整数 $k$ 以吸收上下两个几何倍率后，原宽体磁源满足
$$
       B_j\ \ge\ c_\psi\frac{L_{j+k}^5}
                                     {L_{j-k}^2Q_{j+k}}\qquad(j>k). \tag{4}
$$
因此 $\sum_jB_j<\infty$ 会无条件推出 $\sum_jL_j^3/Q_j<\infty$。事实上将 $i=j+k$，对有限前缀用 Hölder，
$$
 \sum_{i>2k}^{N}\frac{L_i^3}{Q_i}
 \le\left(\sum_{i>2k}^{N}\frac{L_i^5}{L_{i-2k}^2Q_i}\right)^{3/5}
      \left(\sum_{i>2k}^{N}\frac{L_{i-2k}^3}{Q_i}\right)^{2/5}.
$$
第一因子一致有界；第二因子在乘幂前至多是左侧加有限头，因为 $Q_i\ge Q_{i-2k}$。这就控制整个左侧。

还有一个逐半径的后果。在 $\sum_jB_j<\infty$ 的条件下，
$$
 \sum_{j\ge1}\frac{1}{j}
       \left(\frac{\chi_{2^j}}{4^j}\right)^2<\infty,\qquad
 \lim_{r\to\infty}\sqrt{\log\log(3+r)}\,\frac{\chi_r}{r^2}=0,\qquad
 \lim_{r\to\infty}\sqrt{\log\log(3+r)}\,r q(r)=0.                \tag{5}
$$
先令 $d_j=Q_j^{2/3}-Q_{j-1}^{2/3}$。因 $(1-x^{2/3})/(1-x)$ 在 $[0,1]$ 上介于 $2/3$ 和一之间，$d_j^3\asymp L_j^3/Q_j$。离散 Hardy 不等式以指数三作用到非负 $d_j$，给
$\sum_{j\ge1}Q_j^2/j^3\le C[\sum_jd_j^3+Q_0^2]<\infty$。也可将 $A_j=\sum_{i\le j}d_i$ 的立方展开按最大指标 $i$ 收费，得到 $\sum_j(A_j/j)^3\le C\sum_i d_i(A_i/i)^2$，随后 Hölder。

记 $H_j=4^{-j}\chi_{2^j}$。三维原格的滑动红外界给 $H_J\le C H_i$ 于 $i\le J$，常数固定于 $\beta_c$。MMS 和几何壳和给 $L_J\le C H_J$ 以及 $H_i\le C[4^{-i}+\sum_{m\le i}4^{m-i}L_m]$，首式也可只在半径 $2^J/3$ 的内球求和。于是 $JH_J\le C\sum_{i\le J}H_i\le C Q_J$，已得的 Hardy 级数直接证明 (5) 的第一式。再次用滑动红外，
$$
 H_J^2\sum_{i=\lceil\sqrt J\rceil}^{J}1/i
 \le C\sum_{i=\lceil\sqrt J\rceil}^{J}H_i^2/i \longrightarrow0.
$$
对任一 $2^J\le r\le2^{J+1}$ 有 $\chi_r/r^2\le4H_{J+1}$ 及 $r q(r)\le2L_J$，给出 (5)。用于临界点时，先从冷侧将滑动红外界传给有限半径的自由二点和。这些结论将经典四阶缺口的可和性转成两点的定量限制，其前提 $\sum_j B_j<\infty$ 在此文中保留。[Aizenman 与 Duminil-Copin，定理 5.6 和式 (5.24)](https://arxiv.org/html/1912.07973v4#S5.Thmtheorem6)
