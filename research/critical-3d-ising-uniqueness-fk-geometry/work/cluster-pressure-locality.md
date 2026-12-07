# 簇着色实外场在不同格距的局部比较

在原临界自由 FK 律下，$C(x)$ 为根在 $x$ 的完整簇，几乎处处有限。定义只用原点簇体量的确定函数
\[
     P_*(h)=\mathbb E_{\rm FK}\frac{\log\cosh(h|C(0)|)}{|C(0)|}.
\]
对有限光滑源 $f(x/R)$ 及实的格点外场参数 $h$，写
\[
 F_{R,\omega}(h;f)=\log\mathbb E_{\rm col}
     \left[e^{h\sum_x f(x/R)\sigma_x}\mid\omega\right],\qquad
 L_R(h;f)=\sum_x P_*(h f(x/R)).
\]
以下是两者在**同一原格外场**的比较。$P_*$ 先对颜色取对数压强、再对零场 FK 取均值，后一步保留原权重。它不等于对几何加实外场重新加权后的热力学压力。

对固定紧支 Lipschitz 源（可带符号），全部 $R\ge2$、$h\in\mathbb R$ 都满足
\[
  0\le L_R(h;f)-\mathbb E_{\rm FK}F_{R,\omega}(h;f)
    \le C_f |h|R^2\left(1+\sum_{j\le R}\pi(j)\right).                       \tag{1}
\]
取一簇 $C$，$m=|C|$、$f_x=f(x/R)$。凸性给
$\log\cosh(h\sum_C f_x)\le m^{-1}\sum_C\log\cosh(hm f_x)$。右边对所有簇求和再取期望正好为 $L_R$。两边的差由 $\log\cosh$ 的一阶 Lipschitz 界至多为
\[
 |h|\sum_{x\in C}|f_x-\overline f_C|
 \le |h|m^{-1}\sum_{x,y\in C}|f_x-f_y|
 \le C_f |h|\sum_{x\in C:\,x/R\in\operatorname{supp} f}
                 \min(1,\operatorname{diam}_\infty C/R).
\]
最后一项因非零点对至少有一端在支撑内，另一端求和除以 $m$。簇直径超过 $2j$ 时其每一点都有到自身半径 $j$ 的臂，故截断直径的均值至多 $C R^{-1}(1+\sum_{j\le R}\pi(j))$。平移不变性证明 (1)。

对于立方体指标 $f=\mathbf1_{[0,1)^3}$，同一式仍成立，右端还可换为它与 $CR^2$ 的较小者。此时一簇在盒内有 $n$ 个顶点，差为 $(n/m)\log\cosh(hm)-\log\cosh(hn)$。只有穿越盒边界的簇作贡献；其单簇差至多 $\min(|h|n,\log2)$，后一项由 $\log\cosh(hn)\ge |h|n-\log2$。盒内点若属于这样的簇，就有到达自身距盒边界距离的臂。按边界距离计数给第一上界，穿越簇数至多为边界边数给第二上界。特别地，$P_*(h)$ 确为固定原格场强下按体积取极限的条件压强均值。逐项微分还有 $P_*'(h)=\mathbb E\tanh(h|C(0)|)$。

## 真实非均匀强源的确定近似

置 $b_R=V(1/R)^{-1/2}$、$K_R=b_R R^2(1+\sum_{j\le R}\pi(j))$、$h=t b_R$。由[有符号源的几何集中 (6)](quenched-window-tail.md)，任意 $z\ge1$，概率至少 $1-C e^{-cz}$ 时
\[
     |F_{R,\omega}(t b_R;f)-L_R(t b_R;f)|\le C_f |t|(K_R+z).                 \tag{2}
\]
每个固定有限源的归一方差包络一致有界。函数 $u\mapsto P_*(hu)$ 的 Lipschitz 常数至多 $|h|$，所以对于 Lipschitz $f$，可将 $L_R$ 换成 $R^3\int P_*(t b_R f(x))dx$，多付 $C_f|t|b_R R^2\le C_f |t|K_R$。正归一窗的确定压强由[无条件尾下界 (7)](quenched-window-tail.md)至少为 $c|t|\min(|t|^{1/5},\sqrt R)$。当 $|t|,R\to\infty$ 且 $K_R=o(\min(|t|^{1/5},\sqrt R))$ 时，整个正窗条件压强除以上述确定的单点积分依概率趋一。两格距各在其真实 $b_R$ 处使用同一个 $P_*$；(2) 也给不对 $K_R$ 作假设的绝对误差。

另一种可检验的充分条件是 $\chi_R$ 指数 $d>1$ 正则变化，且 $\pi(j)\le C\sqrt{\chi_j/j^3}$ 于全部充分大的整数 $j$。此时 $K_R\le C$。取 $1<d'<d$，Potter 比较给 $\chi_j/\chi_R\le C(j/R)^{d'}$；对 $j$ 求和时指数 $(d'-3)/2>-1$。有限小 $j$ 项同样由该增长吸收。这一分支上 (2) 的误差为 $O_{\mathbb P,f}(|t|)$，格距与外场可任意共同趋大。这比只知道各尺度的确定均值更强，因为所有这些均值已有**同一个原点簇体量函数**作为近似。

还有一个直接的振幅结论。若额外实测 $P_*(h)\sim A|h|^p\ell(1/|h|)$ 于 $h\to0$，其中 $1<p<2$、$A>0$、$\ell$ 缓变，则当 $h_R=t_R b_R\to0$ 且 $R^3P_*(h_R)\gg |t_R|(K_R+1)$，
\[
 \frac{F_{R,\omega}(h_R;f)}{R^3P_*(h_R)}
              \longrightarrow \int |f(x)|^p dx\quad\text{依概率}.              \tag{3}
\]
对非零源绝对值用正则变化，紧支上的支配由 $P_*$ 的单调性和源的统一上界给出；再用 (2) 和求积误差。因此在这段移动场强上，一枚均匀原点簇体量振幅同时选择全部带符号测试源的空间响应。零场固定归一源对应 $t=O(1)$，此时 (2) 仍留有与主项可比的误差。
