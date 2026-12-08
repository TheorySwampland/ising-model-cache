# 指数加权磁化率控制相关质量面的移动

取三维最近邻零场 Ising 无限自由态，三个方向的格键耦合先写成独立的 $J_i$。对实向量 $q$，记
$$
 X_J(q)=\sum_{x\in\mathbb Z^3}G_J(x)e^{q\cdot x},\qquad
 A_i(J)=\sum_{x_i=0}G_J(x).
$$
$X_J(0)=\chi_J$。在同一亚临界区间内增加耦合，使相应级数有限，则
$$
 \frac{1}{X_{J^{(1)}}(q)}-\frac{1}{X_{J^{(2)}}(q)}
 \ \ge\ 2\sum_{i=1}^3 (J_i^{(2)}-J_i^{(1)})|\sinh q_i|.                 \tag{1}
$$
对 $q=0$ 另有 $\partial_{J_i}\chi_J\ge2\chi_J A_i(J)$。这些量都直接使用真实热态的二点核。特别是沿各向同性耦合 $J_i=\beta$，式 (1) 给一条趋向临界时可积的、方向依赖的质量面约束。

## 由一条键的四点插入求和

写 $e=e_i$，$E=\sigma_0\sigma_e$。[两种交叉配对的交换下界](normal-interface-energy-loss.md)给
$$
 \operatorname{Cov}_J(\sigma_x\sigma_y,E)
 \ge \left|G_J(x)G_J(y-e)-G_J(x-e)G_J(y)\right| .
$$
对全体 $x,y$ 乘 $e^{q\cdot(y-x)}$ 后求和。由平移不变性，左端是该方向的磁化率响应 $\partial_{J_i}X_J(q)$。右端先固定行列式的整体符号，再把两个端点各自求和。由于 $G_J(-x)=G_J(x)$，两个乘积分别给 $e^{q_i}X_J(q)^2$ 和 $e^{-q_i}X_J(q)^2$。于是
$$
 \partial_{J_i}X_J(q)\ge 2|\sinh q_i| X_J(q)^2.
$$
在指数矩收敛域内部，可先对两组亚临界耦合之间的有限盒差分作积分。固定有限个观测端点与插入键，略去其它非负响应项，盒耗尽后由 Fatou 得到无限体的积分下界，再逐渐放开保留的项。由此即使只用单调函数测度导数，也有 $dX\ge2|\sinh q_i|X^2 dJ_i$。沿线段以 $X^{-2}$ 除去并积分即得 (1)；也可在各向同性路线上用逐区间下和及连续点逼近。只需沿端点有限的参数段使用这一论证。

在零动量时，改选两个半空间 $x_i\le0<y_i$ 及其对调。把两块分别用正负相反的定号行列式求和。写 $a=(\chi_J+A_i)/2$、$b=(\chi_J-A_i)/2$ 为以原点为端点测得的闭、开半空间二点和，每一块各给 $a^2-b^2=\chi_J A_i$。其余项非负，遂得零动量公式。

## 轴向质量减半所需的逆温增量

在各向同性模型记 $m(\beta)=\sup\{h\ge0:X_\beta(he_1)<\infty\}$、$\xi=1/m$。临界无质量，故随 $\beta\uparrow\beta_c$ 该质量趋零。给定 $0<h<m(\beta)$，设 $b(h)$ 是温度路径上 $X_\gamma(he_1)$ 有限的逆温上端点，则
$$
 b(h)-\beta\ \le\ [2\sinh(h)X_\beta(he_1)]^{-1}.                     \tag{2}
$$
这是把 (1) 用到任意 $\beta<\gamma<b(h)$，再令 $\gamma\uparrow b(h)$ 得到的。故在 $h=m(\beta)/2$，到质量至多剩下一半所需的逆温增加，至多为 $C\xi(\beta)/\chi_\beta$，还可在分母保留实际的 $X_\beta(he_1)$。以下仅使用单调的质量阈值。

例如在近临界区每一真实热长度上均有 $\chi_\beta\ge c\xi(\beta)^{3/2}$，这是锐长度至少为 $c\xi$ 与其内 $\chi_r(\beta)\ge c r^{3/2}$ 的直接推论。[热尺度的半质量半径](near-critical-susceptibility-radius.md) 取 $h_j=2^{-j-1}m(\beta)$，在 $h_j<m\le2h_j$ 的每个逆温区间内取倾斜量 $h_j/2$。区间内 $X_\gamma((h_j/2)e_1)\ge\chi_\gamma\ge c h_j^{-3/2}$，由 (1) 该区间的逆温宽度至多 $C h_j^{1/2}$，对 $j\ge0$ 求和得到
$$
 \beta_c-\beta\ \le C \sqrt{m(\beta)},\qquad
 \xi(\beta)\le C(\beta_c-\beta)^{-2}.
$$
逆温轴按半开质量区间划分，跳过的区间贡献为零，质量平台计入其所在区间。该推导保留了每次长度翻倍时的实际磁化率，若有更强的同温下界，可逐段代入 (2) 后再求和。它比较不同真实逆温的质量和响应；精确临界处不同宽度的场律是否相同仍须由磁源比较确定。

## 固定临界规范下哪些热场会消失

令 $\ell_\beta=\chi_\beta/A_1(\beta)$。这与轴向相关长度 $\xi$ 可比；上节的同温结论给 $\ell_\beta\le C\chi_\beta^{2/3}$。因此零动量公式直接给
$$
 \frac{d\chi_\beta}{d\beta}\ \ge\ 6\frac{\chi_\beta^2}{\ell_\beta}
     \ \ge\ c\chi_\beta^{4/3},\qquad
 \chi_\beta\le C(\beta_c-\beta)^{-3}.
$$
最后一步积分 $-d(\chi^{-1/3})/d\beta\ge c/3$ 至临界点。若半质量半径的定义以其它可比的平面和为基准，上式中的 $6$ 对这里显式定义的比值精确成立，而幂次估计只需定倍可比。

保持原临界体窗归一 $X_R(f)=b_R\sum_x f(x/R)\sigma_x$，$b_R^2R^3\asymp 1/\chi_R^c$。若 $\delta=\beta_c-\beta>0$，离散 Young 不等式遂给
$$
  \operatorname{Var}_\beta X_R(f)
   \le b_R^2\chi_\beta\sum_x |f(x/R)|^2
   \le \frac{C_f}{\delta^3\chi_R^c}.
$$
此处 $C_f$ 可由固定 Schwartz 半范数平方控制。因此只要 $\delta^3\chi_R^c\to\infty$，原临界规范下的整份热场都弱收敛到零，每个正阶混合矩也趋零。后者用正包络的铁磁偶矩 Gaussian 上界及 Hölder 得到。采用仓内[原格每壳的增长](all-scale-marginal-amplitude.md)所得 $\chi_R^c/R^{3/2}\to\infty$，则每个固定 $a>0$ 的 $\delta=a/\sqrt R$ 已使场消失，某些趋零更快的剂量也足够。该推论继承所引每壳增益的复核状态。只用基本下界 $\chi_R^c\gtrsim R^{3/2}$ 时，$\delta\sqrt R\to\infty$ 已足够。上述结果给出的是真实场幅度的上界，补充了[固定体磁源的热损失下界](normal-interface-energy-loss.md)。

此外，定点求和给一个仅用真实二点核的空间形式。写 $B=G_J*G_J$，$p_i(k)=\sum_{x_i=k}G_J(x)$、$T_i(n)=\sum_{x_i\ge n}G_J(x)$。对固定 $x$，将能量插入位置遍历全部第 $i$ 向键，并将绝对值移到和号外，得
$$
 \partial_{J_i}G_J(x)\ge |B(x-e_i)-B(x+e_i)|.
$$
在 $x_i\ge n$ 的原半空间对定号差作望远镜求和，又得 $\partial_{J_i}T_i(n)\ge (p_i*p_i)(n-1)+(p_i*p_i)(n)$。四点插入在求和前保留原模型的归一权。
