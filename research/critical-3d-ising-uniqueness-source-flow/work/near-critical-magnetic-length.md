# 临界前带外场的两点长度与小窗磁源

取三维最近邻铁磁 Ising，$\beta_c/2\le\beta<\beta_c$，$G(z)=\langle\sigma_0\sigma_z\rangle_{\beta,0}$，$\chi=\sum G$，$\ell=\chi/J_\infty$。写 $C_h(x,y)=\operatorname{Cov}_{\beta,h}(\sigma_x,\sigma_y)$。各站可有不同符号的外场，且可以遍布全格。给定 $M\ge0$，置
$$
 H=\frac{M}{\sqrt{\chi\ell^3}},\qquad
 L_M=\frac{\ell}{1+M^2}.
$$
在 $L_M$ 大于一个固定常数、$|h_x|\le H$ 时，原二点在一整段格距上有相对控制：
$$
 0\le 1-\frac{C_h(x,y)}{G(y-x)}
    \le C M^2\frac{1+|y-x|_\infty}{\ell}
       \quad (1+|y-x|_\infty\le c\ell).                            \tag{1}
$$
特别在 $1+|y-x|_\infty\le c L_M$ 有 $C_h(x,y)\ge G(y-x)/2$。由此每个站点都有
$$
 c_p\frac{\chi\ell^p}{(1+M^2)^{p+2}}
   \le \sum_y (1+|y-x|_\infty)^p C_h(x,y)\le C_p\chi\ell^p
                         \qquad (p\ge0).                             \tag{2}
$$
固定 $M$、$\beta\uparrow\beta_c$ 时，各个局部磁化率与 $\chi$ 可比，按各自协方差行归一的每个正阶矩长度与 $\ell$ 可比。齐次 $|h|\le H$ 的轴向指数关联长度还满足
$$
             c\ell/(1+M^2)\le \xi(\beta,h)\le C\ell.                \tag{3}
$$
比较中的常数不依 $M$。$L_M$ 的下限保证所用内壳具有足够多格点。

## 小距离截断两点的相对误差

逐点协方差满足 $C_{H\mathbf1}\le C_h\le G$。下界采用[两副本分歧集与有符号场的极值 (2)](signed-source-extremum.md)，上界来自 Ding–Song–Sun。在非负常场下，GKS 的耦合与磁场不等式给 $\langle\sigma_x\sigma_y\rangle_{H\mathbf1}\ge G(y-x)$；平均磁化满足 $m(H)\le H\chi$，由零至 $H$ 积分站点磁化导数并使用任意场的协方差上盖。因而
$$
                  G(y-x)-H^2\chi^2\le C_h(x,y)\le G(y-x).          \tag{4}
$$
这些比较可先在有限自由盒做，再取极限。对于全格有界实场，外部场和边界的影响在本温度局部消失：Ding–Song–Sun 给任意两组夹逼边界的单点磁化差以相应零场的边界条件影响上盖；亚临界零场态唯一。也可直接取都在自由盒中定义的局部极限，此时 (4) 对任一聚点成立。[Ding–Song–Sun，定理 1.1 与推论 1.3](https://arxiv.org/html/2107.09243v3#S1)

在 $1\le r\le c\ell$ 有 $q(r)=G(re_1)\asymp\chi_r/r^3$；定倍窗口在 $\ell$ 截住与 $\chi$ 同阶的质量。轴 Stieltjes 谱的滑动红外界给 $\chi_\ell/\chi_r\le C(\ell/r)^2$，常数对温度统一。故由 MMS 有 $G(z)\ge c\chi/[\ell^2(1+|z|_\infty)]$ 于小固定倍的 $\ell$ 内。代入 (4) 得 (1)。在半径为 $c L_M$ 的一个固定相对厚度内壳上求和得 (2) 下界；(2) 的上界来自零场全部正阶矩的热尾估计。[同温轴谱、磁化率与半质量半径](near-critical-susceptibility-radius.md) · [热二点的远尾](near-critical-pointwise-correlation.md)

在齐次外场，记 $q_h(n)=C_{h\mathbf1}(0,n e_1)$。齐次实场保留两类轴向反射正性，故中心化单站自旋的正转移表示给 $q_h(n)=\int_{[0,1]} z^n\,d\nu_h(z)$，从而 $\log q_h(n)$ 为凸序列。具体可在有限横截面圆柱沿轴转移。层间核 $e^{\beta\sum_x s_xs_x'}$ 是正定二阶矩阵的张量积，层内键与齐次场仅从两侧乘同一正对角矩阵，所得转移矩阵正定。归一其最大本征值后，中心化自旋与 Perron 向量的乘积提供正谱测度。先沿轴耗尽再取横截面极限，$[0,1]$ 紧性保留正矩表示。取整数 $b\asymp L_M$ 足够小使 (1) 适用于 $2b$。则 $q_h(b)\le q(b)\le C q(2b)\le 2C q_h(2b)$，其中 $q\asymp\chi_r/r^3$ 及 $\chi_{2b}\ge\chi_b$ 给中间不等式。以 $b,2b$ 的割线向右延伸，得 $q_h(n)\ge c q(2b)e^{-Cn/b}$ 对 $n\ge2b$。又有 $q_h(n)\le q(n)$ 的零场指数上盖，故 (3) 成立。

## 两个热状态方程之间的压力差恰有二阶大小

在[非均匀实场的 Dirichlet 估计 (1)](spatially-varying-equation-of-state.md)中，沿磁场高度积分时，比较 $h^t=\min(h,t)$ 与齐次 $t$。所有线段场仍落在 $[-H,H]$ 内，故逐点协方差下盖 $C_{H\mathbf1}$ 同样适用。于是在有限图得两侧界
$$
 \tfrac14\sum_{x,y}C_{H\mathbf1}(x,y)(h_x-h_y)^2
 \le \sum_x p_x(h_x)-P(h)
 \le \tfrac14\sum_{x,y}G(x,y)(h_x-h_y)^2.                         \tag{5}
$$
有限支撑外场可取无限格极限。取固定非零实光滑紧支 $f$、$h_x=t f(x/R)/\sqrt{\chi\ell^3}$，$M=|t|\|f\|_\infty$，$n=(R/\ell)^3$。用上一稿的 $\Phi_\beta,Y_R$。当 $R\ge C_f\ell$ 且 $L_M$ 足够大，
$$
 \frac{c_f t^2}{(1+M^2)^4}\left(\frac\ell R\right)^2
 \le R^{-3}\sum_x\Phi_\beta(t f(x/R))
       -n^{-1}\log E e^{t\sqrt n Y_R}
 \le C_f t^2\left(\frac\ell R\right)^2 .                          \tag{6}
$$
下界只保留 $|z|_\infty\asymp c L_M$ 的壳。对 $1\le|z|\le c_f R$，
$\sum_x[f((x+z)/R)-f(x/R)]^2\ge c_f R^3 |z/R|^2$。事实上，$\min_{|e|=1}\int (e\cdot\nabla f)^2>0$，否则沿某个方向恒定的紧支函数只能为零。格上方向导数平方和一致逼近这项积分，可由连续二次型的有限个系数作 Riemann 求和。Taylor 误差除以 $|z|/R$ 后一致为 $O_f(|z|/R)$。再用 (2) 的内壳证明取 $p=2$，得到 (6)。式 (6) 保留格上的局部状态方程，以免把普通求积误差计入真实的空间响应。

## 在有外场的同一耦合中保留临界切线

取实宽 $1\le r\le c\ell$ 及任意固定 Schwartz 窗 $f$。设 $b_{\beta,r}$ 是零场、同温、半径 $r$ 的参考窗方差规范。由 $b_{\beta,r}\asymp (r^3\chi_r)^{-1/2}$ 及 $|h_x|\le H$，存在同一自旋耦合使
$$
 E\left|b_{\beta,r}\sum_x f(x/r)(\sigma_x^h-\sigma_x^0)\right|
  \le C_f M\sqrt{\frac{\chi r^3}{\ell^3\chi_r}}
  \le C_f M\sqrt{r/\ell}.                                         \tag{7}
$$
用单调耦合将 $h$ 与零场配置都夹在 $\pm H\mathbf1$ 两份配置之间；每站差的绝对值期望至多为 $2m(H)\le2H\chi$。对窗的绝对值求和即为 (7)，末步用滑动红外。对任意实测试的中心化读数再加额外源时，方差至多由零场二点作用在该测试的绝对值上给出。因此这些中心化读数有公共次高斯矩界。$M^2r/\ell\to0$ 时均值之差趋零，全部固定 Schwartz 混合矩差随之趋零。有界方差半范数及有界均值半范数也给共同的场律紧性。于是同温零场和上述任意全格外场沿每个这样的子列有相同的场极限，且可改用各自真实中心方差归一。

若同时 $r\to\infty$，$\beta\uparrow\beta_c$ 且 $(\beta_c-\beta)\chi_r(\beta_c)\le K(r)$ 处于[原场降温窗 (1)](thermal-current-window.md)，则同温零场沿该列已保留题面的精确临界场、原归一化与所有混合矩。因而 (7) 也给这一批非紧支有符号外场的精确临界输运，继承该降温窗所用有源电流输入的证明状态。原模型在任意两个晚宽之间的完整源压力差仍须另外估计。
