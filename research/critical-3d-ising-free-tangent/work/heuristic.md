# 日落规则的量纲计数

本页是启发式推导，用来确定[路线](../output/route.md)的待证引理应当长什么样。除标明「精确」的恒等式外，都没有证明。

## 记号

取三维最近邻、零场、精确临界的无限自由态，$G(x)=\langle\sigma_0\sigma_x\rangle$。

* $\chi_\ell=\sum_{|x|_\infty\le\ell}G(x)$，$h_\ell\asymp\chi_\ell/\ell^3$ 为边长 $\ell$ 的块平均自旋的方差。
* $d_\ell$ 为同一块平均的负四阶累积量除以 $h_\ell^2$，即 Binder 缺口。
* $J_\ell=\chi_\ell^2/\ell^3$，树图界给 $d_\ell\le CJ_\ell$。
* $\Gamma=-G^{-1}$ 为逆传播子，按 Fourier 乘子 $-1/\widehat G(k)$ 定义。

$J_\ell$ 是尺度 $\ell$ 上的**裸**无量纲耦合，$d_\ell$ 是**重整化后**的无量纲耦合。

## 精确的格点运动方程

记 $s_y=\sum_{z\sim y}\sigma_z$。把 $\tanh(\beta_c s_y)$ 按六个邻居展成多重线性式，线性系数记作 $a_1$，其余奇次项之和记作 $N_y$：

$$
\tanh(\beta_c s_y)=a_1s_y+N_y .
$$

令 $P=(1-6a_1)-a_1\Delta$，$\Delta$ 为格点 Laplace 算子。由单点条件期望，对 $|x-y|_1\ge3$ 有精确恒等式

$$
\langle\sigma_xN_y\rangle=(PG)(x-y),\qquad
\langle N_xN_y\rangle=(P^2G)(x-y). \tag{1}
$$

第二式用到不相邻两点在给定其余自旋时条件独立。按 $\beta_c\approx0.22165$ 直接计算，$a_1=\tfrac16\mathbb E[s\tanh(\beta_cs)]\approx0.1809$，其中 $s$ 为六枚独立公平符号之和。旧稿有同类恒等式 $(I-\alpha A)G=\kappa\delta_0+R$，系数的规范不同。[旧稿的局部质量恒等式](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-3/work/native-local-mass.md)

推论：$\Theta_y=N_y-(1-6a_1)\sigma_y$ 满足 $\langle\Theta_x\Theta_y\rangle=a_1^2\Delta^2G$。当 $G\approx Ar^{-p}$ 时

$$
\Delta^2G\approx p(p-1)(p+1)(p+2)\,A\,r^{-p-4}. \tag{2}
$$

所以 $p-1$ 正比于一枚显式局域奇算符的二点函数。难处也在这里：二点指数藏在相对 $r^{-2}$、$r^{-4}$ 阶的修正里，直接估计融合关联做不到这个精度。

## 时间方向的谱展宽

沿第三轴取转移矩阵，记平面内动量为 $k$ 的混合表示 $S_k(\tau)=\sum_be^{-ik\cdot b}G(\tau,b)$。正转移矩阵给 $S_k(\tau)=\int e^{-E|\tau|}\mu_k(dE)$，$\mu_k\ge0$，所以（精确）

$$
S_k(\tau)S_k(\tau+2s)-S_k(\tau+s)^2\ \ge0, \tag{3}
$$

等号对全部 $\tau,s$ 成立当且仅当 $\mu_k$ 是单个原子。对切向协方差 $\widehat C(k)=\int\nu(d\lambda)/(|k|^2+\lambda)$，在 $\tau,s\asymp\ell$、$|k|\asymp1/\ell$ 处 (3) 左端除以 $S_k(\tau+s)^2$ 是常数级，除非 $\nu$ 是单个原子。**(3) 的相对亏损是一个只用二点函数就能读出的「非自由度」。**

在无体接触、传播部分非零且固定横向动量的正时间谱中，可比较下列三种说法。多个动量的波包还会混合横向动量色散；若另有体接触，正时间读数可能遗漏它。见[完整逆谱的三点差分](three-momentum.md)。

* $\nu$ 不是单原子；
* 逆协方差 $P(-\Delta)$ 有非零跳跃核，即 $\Gamma(x)$ 在远处有非零跳跃贡献；
* 阻尼后的单 $\sigma$ 态 $T^\tau\sigma_k\Omega$ 不是 $T$ 的近似本征向量。

## 三级日落不等式

把「二点函数偏离自由传播」记作左端，三种估计的区别在于右端用了几枚重整化顶点。

| 级别 | 形式 | 状态 |
| --- | --- | --- |
| 裸 | $1-\kappa\chi_\ell/\ell^2\lesssim C\,J_\ell^2$ | 给出 $p\le3/2$。对应 Glimm–Jaffe 的 $-\Gamma\lesssim G^3$ 与 Duminil-Copin–Panis |
| 半重整 | $1-\kappa\chi_\ell/\ell^2\lesssim C\,J_\ell\,\mathbb E[H_\ell]$ | 即仓内稿读出的 $D_R\,\mathbb E[H_R]\ge c$ |
| 全重整 | $1-\kappa_{\rm eff}\chi_\ell/\ell^2\lesssim C\,d_\ell^{\,2}$ | **本路线的待证引理**，尾部形式见路线 |

计数如下。自能的非局域部分是三条传播子连接两枚顶点的日落图：$\Sigma_{\rm nl}(r)\approx6\lambda(r)^2G(r)^3$。

* 两枚都取裸顶点，$\lambda_{\rm bare}\,\ell^3G(\ell)^2=J_\ell$，得 $\widehat\Sigma_{\rm nl}\sim J_\ell^2/\chi_\ell$。
* 两枚都取重整化顶点，$\lambda_R(\ell)=d_\ell/(\ell^3G(\ell)^2)$，得 $\widehat\Sigma_{\rm nl}\sim d_\ell^2/\chi_\ell$。
* $\widehat G(k)^{-1}=\kappa_{\rm eff}k^2+\widehat\Sigma_{\rm nl}$ 且 $\widehat G(1/\ell)\sim\chi_\ell$，两边乘 $\chi_\ell$ 即得表中各式。

局部形式是 $p_{\rm loc}(\ell)-1\approx c\,d_\ell^{\,2}$，即标准的 $\eta\propto g^2$。ε 展开中 $\eta=\epsilon^2/54$ 而 $g_*\propto\epsilon$，与此一致。

关于文献：Glimm–Jaffe 1975 的摘要确认了 $x\ne0$ 处逆传播子与自能的定号性。$-\Gamma\lesssim G^3$ 及其推论 $\eta\le2-d/2$ 是 Lacia 凭记忆写的，使用前须对照原文。

## 各个世界的核对

| 世界 | 左端 | $J_\ell$ | $d_\ell$ | 裸 | 半重整 | 全重整 |
| --- | --- | --- | --- | --- | --- | --- |
| 真实三维 Ising（数值指数） | $\to1$ | $\ell^{0.93}$ | 常数 | 成立 | 成立，富余 $\ell^{0.55}$ | 成立，两端同阶 |
| 四维最近邻 Ising（把 $\ell^3$ 换成 $\ell^4$ 的类比） | $\to0$ | 常数 | $1/\log\ell$ | 成立 | 成立 | 成立 |
| 弱耦合 φ⁴ 在交叉尺度以下 | $\approx(g\ell)^2$ | $\ell$ | $g\ell$ | 成立 | 成立 | 成立，可数值检验 |
| 最近邻的边际高斯假想（$p=3/2$，$d\to0$） | $\to1$ | 次幂增长 | $\to0$ | 成立 | 只要求 $J\gtrsim(\log\ell)^{c}$ | **不成立** |
| 长程 Ising 在 $\sigma=3/2$ | 不适用 | 常数 | $\to0$ | — | — | 裸作用量里已有非局域动能项 |
| 大 $N$ Gross–Neveu–Yukawa 的 $\sigma$ | $\to1$ | — | $\to0$ | — | — | 不成立，反常维数由费米子提供 |

后两行说明全重整不等式必须同时用到最近邻和单分量。第四行就是要排除的敌人。

半重整一行里的 $\mathbb E[H_\ell]$ 是相邻两根与远端不接通的概率。多尺度独立性的启发式给 $\mathbb E[H_R]\approx\exp(-c\sum_{r\le R}d_r)$：$d$ 为常数时是幂律，$d\sim1/\log$ 时是对数幂。这解释了为什么仓里沿厚壳与反射链的改进都停在对数级。

## 为什么固定分辨率的回归看不到它

在 $p>1$ 的近高斯假想里，微观壳对内部磁化的非线性预测增益来自细尺度的三次复合量。分辨率 $r$ 上的增益约为 $d_r^2(R/r)^{3-p}$，它在 $r_*\ll R$ 处达到常数。先令 $R\to\infty$ 再令分辨率趋零时这部分消失，沿对角线取极限时不消失。

所以「微观条件均值可由粗粒磁化恢复」在这类假想世界里是**真的不成立**，软性的 Markov 论证推不出矛盾。能推出矛盾的只有定量关系：跨壳的 Schur 余量是红外主导的日落图，量级为 $d_R^2$。

## 阶梯假想

还有一类非正则的假想：$rG(r)$ 在长平台上为常数，在平台之间按单一质量指数衰减，随后以更小的振幅复活。平台占对数尺度的 $3/4$、衰减段占 $1/4$ 时，$d$ 可以始终很小，而平均指数恰为 $3/2$。它的切向在平台上是无质量自由场，在衰减段是有质量自由场，都是局域的。

* 循环长度有界时，过渡尺度上的切向含两个原子，被「高斯切向是自由场」排除。
* 循环长度无界时不被它排除，需要「小 $d$ 也推不出质量」的另一半。

质量与展宽在自能里是同一个对象 $\widehat\Sigma(0)-\widehat\Sigma(k)$，所以路线把两者并进同一条引理的尾部形式。
