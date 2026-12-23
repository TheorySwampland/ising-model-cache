# 由原近邻高斯场制备临界二次倾斜

2026-12-01，作者推导。题面初始检验需要原临界自旋按 \(e^{Y_R^2/2}\) 倾斜后的磁化。用一个三维、自由边界的格点高斯场，可以把这份倾斜制成局域 Gibbs 系统。刚度 \(K>0\) 可固定，每个真实自旋只同本站的一个实坐标耦合。平均坐标是原倾斜的 Hubbard 变量，其余全部坐标渐近独立于原倾斜实验，比较的是完整联合律的总变差。也可将与高斯场耦合的自旋替换为固定邻域内的有向键读数。以下只估计局域化的代价。原临界倾斜的归一常数、尺度及其与 Binder 的换算采用已有结果。[本单元的初始检验](../input/README.md) · [临界倾斜与实轴包络 (7)–(9)](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/zero-spectrum.md#critical-tilt-theorem)

## 真实局域网与参照律

在题面无限体积临界零场自由态 \(\mu\) 中取 \(Y=\sum_i a_i\sigma_i\)、\(\mu Y^2=1,\ d=3-\mu Y^4\)。磁源和它的固定格距邻域收入边长与 \(R\) 同阶的立方 \(\Lambda\)，记 \(N=|\Lambda|\)。在 \(\Lambda\) 的实际内部最近邻边上用普通图 Laplace 算子 \(L\)，取自由边界。设 \(X_i=\sigma_i\)。另一种可选的读数是在每条原边上只抽一枚独立误码的真实箭头，率参数为 \(0<r\le1\)，取固定邻域的三次解码器 \(X_i\)。写 \(\mu^0\) 为原自旋和这些可选箭头的未经倾斜联合律，\(\widehat Y=\sum_i a_iX_i\)。原自旋版本以下取 \(r=1\)，其 \(\widehat Y=Y\)。[实际箭头的条件律与局部三次函数 (1)–(5)](rotor-oriented-bond-field.md)

在每个真实站点放一枚实数 \(H_i\)，取相对于 \(\mu^0\) 及 Lebesgue 测度的密度
\[
 \exp\!\left[-\tfrac K2\sum_{\langle i,j\rangle\subset\Lambda}(H_i-H_j)^2
              -\tfrac1{2N}\sum_i H_i^2+\sum_i a_i X_i H_i\right].          \tag{1}
\]
常数采用未加磁源的归一高斯律，完整配分因子记 \(Z_{\rm loc}\)。令 \(t=N^{-1}\sum_iH_i,\ \eta_i=H_i-t\)。未加源时 \(t\) 是标准正态，与均值为零的高斯横模 \(\eta\) 独立，其协方差为 \(G_\perp=(KL+N^{-1}I)^{-1}\) 在常数正交补的限制，在常数上延为零。比较参照律 \(P_0\) 使用同一个 \(G_\perp\)，将独立的 \((\sigma,\text{箭头}),t,\eta\) 按 \(e^{tY}\) 倾斜。原自旋边际因此就是 \(\nu=Z^{-1}e^{Y^2/2}\mu\)；在 \(P_0\) 下 \(t=Y+\xi\)，\(\xi\) 是独立标准正态，\(\eta\) 独立于其余全部变量。换用 (1) 的未归一似然比为 \(e^U\)，其中
\[
       U=t(\widehat Y-Y)+\sum_i a_i X_i\eta_i .                            \tag{2}
\]

对固定 \(K>0\)，在满足 \(R\sqrt d\to\infty,\ \chi_R\to\infty\) 的尺度上，原自旋版本有
\[
 \left|Z_{\rm loc}/Z-1\right|+\|P_{\rm loc}-P_0\|_{\rm TV}
 \ \le C_{K,\varphi}\left[\chi_R^{-1/3}+(R\sqrt d)^{-1}\right]^{1/2}.      \tag{3}
\]
真实箭头版本只需再要求 \(r^6\chi_R\sqrt d\to\infty\)，在方括号内增加 \((r^6\chi_R\sqrt d)^{-1}\)。题面可直接使用已知硬下盖 \(d\ge c\chi_R/R^3\) 和 \(\chi_R\ge cR^{4/3}\)；这两个乘积条件对固定可靠度在充分大尺度成立。向原目标传递只需所考察的子列。亦可在每个 \(R\) 先穷竭原自旋的物理自由盒，高斯网保持在指定源窗内。[磁腿、归一化及包络](source-geometry.md) · [硬缺口与磁化率输入的用法](rotor-local-four-time.md)

## 横模的均方费用

写 \(\chi=\chi_R,\ F_i=\mu(\sigma_iY),\ \pi_i=a_iF_i\)，有 \(\max\pi_i\le C/N,\ \sum\pi_i=1,\ \sum a_i^2\le C/\chi,\ \max a_i^2\le C/(N\chi)\)。给 \(P_0\) 的 \(t\)，真实自旋律为 \(\mu_t=e^{tY}\mu/\mu e^{tY}\)。任意场逐点协方差比较、零场翻号和 GKS 给
\[
 |\mu_t\sigma_i|\le |t|F_i,\qquad
 0\le\operatorname{Cov}_{\mu_t}(\sigma_i,\sigma_j)\le G_{ij}
            :=\mu(\sigma_i\sigma_j).
\]
下文对混合符号试场只用此逐项界，显式取系数绝对值。[Ding–Song–Sun 的磁场比较](https://arxiv.org/abs/2107.09243)

自由立方余弦本征函数直接给 \(\|G_\perp\|\le C R^2/K,\ (G_\perp)_{ii}\le C/K\)。具体地，对边长 \(m\asymp R\) 的盒，非零模式 \(k\in\{0,\ldots,m-1\}^3\) 的图 Laplace 本征值为 \(4\sum_\alpha\sin^2(\pi k_\alpha/(2m))\gtrsim |k|^2/m^2\)，归一本征函数的平方至多 \(8/N\)。令 \(P_\perp\) 投影至非零模式。在热积分 \(G_\perp=K^{-1}\int_0^\infty e^{-s/(KN)}e^{-sL}P_\perp\,ds\) 中，前 \(\ell^2\) 时间的矩阵范数至多为 \(\ell^2/K\)。其余部分的对角元由上述频率求和至多 \(C/(K\ell)\)，\(1\le\ell\le R\)，由半正定性同样上盖其非对角元的绝对值。

写 \(D(X)=(aX)^{\mathsf T}G_\perp(aX)/2\)，其中 \((aX)_i=a_iX_i\)。上述两段分别对真正的自旋连接矩阵付 \(\ell^2\sum_i a_i^2/K\) 和 \(C\sum_{ij}a_i a_jG_{ij}/(K\ell)=C/(K\ell)\)。均值的平方型至多 \(C R^2 t^2\sum_i\pi_i^2/K\)。取 \(\ell\asymp\chi^{1/3}\le R\)，便有
\[
 E_{\mu_t}D(\sigma)\le C_K(\chi^{-1/3}+t^2/R).                           \tag{4}
\]

箭头版本只需补有限场下的局域误差。上述解码器给 \(X_i-\sigma_i=U_i+b_i\)，其中 \(|b_i|\le C|t|a_i\)，并且对所有确定实系数 \(f_i\)，
\[
 E_{\mu_t,\mathrm{箭头}}\exp\Big(\sum_i f_iU_i\Big)
                     \le \exp\Big(Cr^{-6}\sum_i f_i^2\Big).               \tag{5}
\]
确实，给定自旋，箭头解码的误差在固定有限种颜色上是独立的、条件中心化的有界变量，界为 \(Cr^{-3}\)。条件平均是 \(\sigma_i-w(s_i)[\sigma_i-\tanh(\beta_c s_i)]\)，其中 \(s_i\) 是六邻自旋和。现在的原单站均值是 \(\tanh(\beta_cs_i+ta_i)\)，二者的差乘有界 \(w\) 即给 \(b_i\)。中心化后的热浴余项在给定相反棋盘色后逐站独立。对各颜色分别条件 Hoeffding，再用 Hölder 合并即得 (5)，它也给 \(E UU^{\mathsf T}\le C r^{-6}I\)。由正平方型的三角上盖，(4) 右侧为箭头增付 \(C_K r^{-6}/\chi+C_Kt^2/(R\chi^2)\) 即可。此处的 \(U_i,b_i\) 是给定 \(t\) 的分解，可依赖 \(t\)。

## 完整联合律与局部时钟

从原临界倾斜的实轴包络直接取 \(E_{P_0}\exp(c\sqrt d\,t^2)\le C\) 以及 \(E|t|^{2j}\le C_jd^{-j/2}\)。这是同一正探针及方差一规范下的 Hubbard 分布。故 (4)、(5) 及 \(\eta\) 的独立性给 \(E_{P_0}U^2\le C_{K,\varphi}\) 乘 (3) 右侧方括号中的量，对箭头用增加后的方括号。[正实轴包络 (7) 与规范 (8)](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/zero-spectrum.md#product-envelope)

还须控制似然尾。给定 \(\eta,t\)，对 \(z_i=a_i\eta_i\) 在 \(\mu_t\) 的磁压力上插值，由任意实场的逐项协方差上界，
\[
 \log E_{\mu_t}e^{p z\cdot\sigma}
 \le p \sum_i a_i\eta_i\mu_t\sigma_i+
       \tfrac{p^2}{2}\sum_{ij}a_i a_jG_{ij}|\eta_i\eta_j|
 \le p \sum_i a_i\eta_i\mu_t\sigma_i+\tfrac{p^2}{2}\sum_i\pi_i\eta_i^2 .
\]
第一项作 \(\eta\) 的高斯积分付 \(C_{K,p}t^2/R\)。对第二项，\(\operatorname{diag}(\sqrt\pi)G_\perp\operatorname{diag}(\sqrt\pi)\) 的迹至多 \(C/K\)，范数至多 \(C/(KR)\)。Hölder 及高斯二次型的行列式公式从而给任一固定 \(p\) 的统一指数矩，常数可依赖 \(K,p\)。对 (5) 的 \(U_i\) 作同样计算，矩阵权换为 \(r^{-6}a_i^2\)，其迹至多 \(C_K/(r^6\chi)\)。对 \(b_i\) 先给定自旋，\((ab)^{\mathsf T}G_\perp(ab)\le C_Kt^2/(R\chi^2)\)。最后 \(t(\widehat Y-Y)\) 的指数费用至多为 \(C_p t^2/(r^6\chi)\)。以 Hölder 合并，对 \(p\) 及 \(-p\) 均有
\[
 E_{P_0}e^{pU}\le C_{K,p,\varphi}
 E_{P_0}\exp\!\left[C_{K,p,\varphi}t^2
             \big(R^{-1}+(r^6\chi)^{-1}\big)\right]\le C'_{K,p,\varphi}.
\]
原自旋版本可省去 \((r^6\chi)^{-1}\)。因此 \(E_{P_0}|e^U-1|\le (E U^2)^{1/2}(E e^{2|U|})^{1/2}\)。由 (2) 归一化即得 (3)。比较对所有辅助非零模式同时成立，包括实际源窗自旋、箭头及平均模式的联合律。

在 (1) 上运行单位迁移率站点 Langevin 和原单站条件热浴，若有箭头则也在有限邻域条件律下刷新箭头，得到一套真实局域可逆过程。高斯漂移为 \(-K(LH)_i-H_i/N+a_iX_i\)，每点独立噪声系数 \(\sqrt2\)。在原自旋版本，磁漂移来自同站 \(a_iH_i\) 和原六条近邻键。由 \((3)\) 及 \(t=Y+\xi\) 的已有 Hubbard 规范，有如下子列判据：若实际局域平衡过程中存在固定 \(b,p>0\)，使 \(\Pr(|N^{-1}\sum H_i|\le b)\ge p\) 沿一列 \(R\to\infty\) 成立，则原题有非高斯子列。反向若原 \(d\) 在一列有固定正下界，则在该列取某个固定 \(b\) 就有这项回返质量。这里取平稳时间的单次边际；指定从稀有远态出发的首次命中时间需要单独的动力估计。固定刚度的局域实现和近似误差已确定，尺度一致的正回返质量仍未证明。
