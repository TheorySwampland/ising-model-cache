# 自由 FK 原点簇的体积尾与协方差选择

在原三维最近邻临界自由态，令 $S=|C(0)|$ 是整枚原点簇的体积，$T(n)=\mathbb E(S\wedge n)$，$\chi_r=\sum_{x\in[-r,r]^3}G(x)$，$v_r=(r^3\chi_r)^{1/2}$。所有量均在同一零场无限体积律中取值。以下端点结论使用仓库的[极小费用子列定理 (2)](https://github.com/TheorySwampland/ising-model-cache/blob/c4475a0aeee8e19940a400c72da555cc38dade2f/research/critical-3d-ising-lorentzian/work/gaussian-scale-orbit.md)。有

\[
 \limsup_n n^{1/3}\mathbb P(S\ge n)=\infty,\qquad
 \limsup_j 2^{3j/4}\mathbb P(0\leftrightarrow\partial[-2^j,2^j]^3)=\infty .       \tag{1}
\]

若有一列趋于无穷的 $n$ 使 $T(n)/n^{2/3}$ 有界，则原磁化场至少有两个不同的协方差子列极限。等价的触发条件是原点簇的颜色压强 $P_*(h)=\mathbb E[\log\cosh(hS)/S]$ 在一列趋零正场强上满足 $P_*(h)=O(h^{4/3})$。无须假设临界指数存在。此条件是否在原模型发生仍开放。

## 从一个盒到完整簇体积

令 $Y=|C(0)\cap[-r,r]^3|$，则 $\mathbb EY=\chi_r$。[四点同簇与 Lebowitz 配对上界](one-arm.md)给
\[
  \mathbb E Y^3\le3\chi_r(2r+1)^3\chi_{2r}\le C\chi_r v_r^2 .
\]
末步用 MMS 的固定倍数比较。取足够大的常数 $A$，超过 $A v_r$ 的 $Y$ 对均值贡献至多 $\mathbb EY^3/(A v_r)^2\le\chi_r/2$。由 $S\ge Y$ 及截断次线性，
\[
                  T(v_r)\ge A^{-1}T(A v_r)\ge c\chi_r .                       \tag{2}
\]
$\log\cosh x\asymp\min(x^2,|x|)$ 给 $P_*(h)\asymp h^2T(1/|h|)$，特别是 $P_*(1/v_r)\ge c/r^3$。因而
\[
  \frac{T(v_r)}{v_r^{2/3}}\ge c\left(\frac{\chi_r}{r^{3/2}}\right)^{2/3}.     \tag{3}
\]

记 $q(j)=G(je_1),\ J_r=\sum_{j\le r}(1+j)q(j),\ E_r=\chi_rJ_r/r^2$。若 $\chi_r/r^{3/2}$ 在全部大整数上有界，则 $q(j)\le C\chi_j/j^3\le C'j^{-3/2}$，从而 $J_r/\sqrt r$ 和 $E_r$ 都有界。然而上述极小费用定理在有限 $\liminf E_r$ 的实现列上给 $J_r/\sqrt r\to\infty$。故 $\limsup_r\chi_r/r^{3/2}=\infty$。由 (3) 得 $\limsup T(n)/n^{2/3}=\limsup_{h\downarrow0}P_*(h)/h^{4/3}=\infty$。若 $\mathbb P(S\ge n)\le Cn^{-1/3}$ 对所有大 $n$ 成立，求和即给 $T(n)=O(n^{2/3})$，证明 (1) 第一式。对第二式，用[单臂不等式 (1b)](one-arm.md)给的 $\sqrt{\chi_{2r}}-\sqrt{\chi_r}\le C r^{3/2}\pi(r)$。若全部二进单臂振幅有界，望远镜求和给 $\sqrt{\chi_{2^j}}\le C 2^{3j/4}$，由单调性即与刚证的无界性冲突。

对一般上增长指数 $\rho=\limsup\log\chi_r/\log r$，(2) 还给 $\limsup_n\log\mathbb P(S\ge n)/\log n\ge-(3-\rho)/(3+\rho)$。若最终 $\mathbb P(S\ge n)\le n^{-\alpha}$ 且 $(3-\rho)/(3+\rho)<\alpha<1$，则 $T(v_r)\le C v_r^{1-\alpha}$ 蕴含 $\chi_r\le C r^{3(1-\alpha)/(1+\alpha)}$，矛盾。

## 哪种测量迫使两条不同的协方差

给定任意充分大 $n$，取 $v_r\le n<v_{2r}$ 的二进 $r$。固定倍数比较给 $n\asymp v_r$，故 $T(n)/n^{2/3}\ge c(\chi_r/r^{3/2})^{2/3}$。若左端在一列有界，则在相应半径列上 $\chi_r/r^{3/2}$ 有界。[原点簇增长比分离 (3)](fk-growth-separation.md) 给欧氏球质量比 $L(r)=[M(2r)+M(3r)]/M(r)$ 满足 $\liminf L\le5<2^{3/2}+3^{3/2}\le\limsup L$，因此得到所称协方差分歧。反过来，协方差唯一时整个 $T(n)/n^{2/3}$ 和 $P_*(h)/h^{4/3}$ 都必须趋无穷。用单个 $n$ 的尾概率估计代替前者，需要另控较小体积的累计贡献。

还有一个直接使用未截顶概率的充分条件。记 $H(n)=\mathbb E[S\,\mathbf1_{S\le n}]$、$p_n=\mathbb P(S>n)$。临界磁化率发散及 $S$ 几乎处处有限给 $H(n)\uparrow\infty$。按 $S\le n$ 与否分解 $\mathbb EY$，用上面的三阶界得到
\[
                  \chi_r\le H(n)+C(\chi_r v_r^2)^{1/3}p_n^{2/3}.
\]
选首个 $\chi_r\ge2H(n)$ 的二进 $r$，则 $\chi_r\asymp H(n)$，上式给 $p_n\ge c\chi_r/v_r$。于是
\[
                      p_n\sqrt{H(n)}\ge c\,\chi_r/r^{3/2}.                    \tag{4}
\]
故 $p_n\sqrt{H(n)}$ 只要在某列体积门槛有界，同样迫使两条不同协方差。若二点唯一，它沿全部 $n$ 发散。这里半径由同一原点簇的截断均值选择。
