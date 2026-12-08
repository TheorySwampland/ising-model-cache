# 一份原配置中有臂格点的局部环境分布

在三维临界自由 FK–Ising 的原键和原色上，$I_x=\mathbf1_{\{x\leftrightarrow x+\partial B_m\}}$，$\pi_m=\mathbb E I_0$，$G(z)=\phi(0\leftrightarrow z)$。令 $m=m_R\to\infty$，$\chi_{2m}/\chi_R\to0$。对任意固定键窗 $K$，$\xi_x$ 记平移回原点后该窗的键态。对紧支连续 $h$、任意键窗事件 $F$、$s=\pm1$，有
\[
 \frac{1}{R^3\pi_m}\sum_x h(x/R) I_x \mathbf1_{\{\xi_x\in F,\ \sigma_x=s\}}
       \ \longrightarrow\ \frac{\nu_K(F)}2\int h(u)\,du \quad\text{于均方}.  \tag{1}
\]
这里是对一份原格点样本的空间统计，$\nu$ 是临界 IIC。随机误差在均方根下至多 $C_{h,K}\sqrt{\chi_R/R^3}/\pi_m$。其确定偏差由单臂条件键律和 Riemann 和决定。

先取 $F$ 是指定若干键全开的事件。以 $U$ 包含这些键的端点及根，$H_x=I_x\mathbf1_F(\xi_x)$ 是递增指标。揭开碰到 $x+U$ 的所有完整开簇、内部键及割边，$H_x$ 即可读出。如果所揭簇都未碰到 $y+U$，则 $H_y$ 在剩余自由图中按原规则读取；其条件均值受全格的 $\mathbb E H_y$ 上盖。否则粗略以上界一代替。FK 正关联和并集界给
\[
 0\le\operatorname{Cov}(H_x,H_y)\le
        \sum_{a,b\in U}G(y+b-x-a).                                          \tag{2}
\]
在任意固定形状的宏观紧盒内求和，右侧至多 $C_{K,h}R^3\chi_R$，用磁化率固定倍率比较即可。一般 $F$ 的指标是有限个上述全开指标的实线性组合，故中心和仍有同一阶的方差上界。给定键后符号独立按原簇着色，带 $\sigma_x$ 的空间和二阶矩由同簇项给出，对于任何 $F$ 均有
\[
 \mathbb E\left|\sum_x h(x/R)H_x\sigma_x\right|^2
     \le \sum_{x,y}|h(x/R)h(y/R)|G(y-x)\le C_hR^3\chi_R.
\]
将两式用于 $\mathbf1_{\sigma_x=s}=(1+s\sigma_x)/2$。由[原窗有臂密度间隙 (2)](random-arm-sampling.md)，上述随机误差至多 $C_{h,K}(\chi_{2m}/\chi_R)^{1/4}$。剩下的均值中，$\mathbb EH_x/\pi_m=\phi(\xi_0\in F\mid 0\leftrightarrow\partial B_m)\to\nu_K(F)$，由[全部半径的自由单臂构造](free-one-arm-iic.md)得到 (1)。

再于每站独立以 $p_R$ 抽样，仅记录通过检验的站。若 $p_RR^3\pi_m\to\theta<\infty$，将位置 $x/R$、整份平移环境 $\tau_x\omega$ 及符号 $\sigma_x$ 一起输出，给定原键和原色的条件点过程律依概率趋于强度
\[
                \theta\,du\otimes\nu\otimes(\delta_{-1}+\delta_{+1})/2        \tag{3}
\]
的标记 Poisson 过程。任取对环境只读固定键窗的连续非负紧支测试，条件 Laplace 泛函的对数为 $-p_R\sum_x I_x(1-e^{-f(x/R,\tau_x\omega,\sigma_x)})$ 加上期望绝对值 $O(p_R^2 R^3\pi_m)$ 的误差。固定窗只有有限态，(1) 给主项的确定极限；$p_R\to0$ 使余项消失。整份键环境的积拓扑空间紧，任何连续紧支测试都能在该紧集上一致用有限窗测试逼近，点数的一阶界传递误差，即得 (3)。固定紧盒内两枚取样点同属一簇的概率至多 $C p_R^2R^3\chi_R=o(1)$。故这些真实格点的环境标记依条件极限彼此独立，也与具有联合极限的任何原样本宏观记录独立。

例如若选 $m=\lfloor R^a\rfloor$, $0<a<2/3$，单位的磁化率输入 $\chi_R\ge cR^{4/3}$ 与红外界 $\chi_{2m}\le C m^2$ 使 (1) 的随机方差沿全部二进尺度可求和。Chebyshev 与 Borel–Cantelli 因此给同一份无限键色样本上的几乎处处经验分布收敛；可同时取可数确定测试族，再由总质量控制扩为弱收敛。确定偏差只用其趋零。此时 (3) 的条件点过程也沿二进尺度几乎处处收敛，由同一可数决定族及给定样本的有界窗期望点数得到。有限点数的局部抽样给出了所有尺度共同的 IIC 因子。决定原磁化场的跨尺度信息仍在较密抽样所见的同簇碰撞中。[从无色碰撞恢复原簇测度与条件磁场](screened-cluster-record.md)
