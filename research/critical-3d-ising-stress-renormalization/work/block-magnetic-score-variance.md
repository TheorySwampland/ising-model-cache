# 固定读取半径的标量磁得分与增长块的方差下界

在[实际临界态](../input/foundation.md)取 $D_x=x+[-l,l]^3\cap\mathbb Z^3$，$M_x=\sum_{z\in D_x}\sigma_z$，$\eta$ 为外邻边界。$l\ge1$ 取整数。记 $\chi_l=\sum_{|z|_\infty\le l}G(z)$、$v_l=l^3\chi_l$。考虑平移协变的实自旋函数 $F_x$，只读 $D_x$ 和一层外邻边界，且对每个边界满足
$$
              \mathbb E_\eta F_x=0,\qquad \mathbb E_\eta(F_x M_x)=1 .  \tag{1}
$$
这规定了一个标量接触的总量。最近邻 Gibbs 条件律在包含这些块的足够大周期格上相同，所以同一 $F_x$ 可直接放到环面使用。每个固定有限边界符号型在无限态有正概率，实际原边界几乎处处的 (1) 已足够。设
$$
    m(F)=\mathbb E F_0^2,\qquad
    \Gamma(F)=\sum_y c_F(y),\qquad c_F(y)=\mathbb E F_0F_y .
$$
若 $|y|_\infty>2l+2$，$F_y$ 只读 $D_0$ 外的自旋，故 $c_F(y)=0$。$\Gamma(F)$ 是大盒中 $\sum_x F_x$ 的单位体积方差极限。

在全部满足 (1) 的有限程候选和全部有限半径上，$\inf\Gamma(F)=0$，且每个有限半径上都有统一的严格下界 $\Gamma(F)\ge e^{-C(l+1)^2}$。在无 Coulomb 切线的分支，对条件普通范数最小的块得分还能确定匹配量级
$$
      F_x^{(l)}=\frac{M_x-\mathbb E_\eta M_x}{\operatorname{Var}_\eta M_x},
      \qquad \Gamma(F^{(l)})\asymp\frac1{\chi_l}.                       \tag{2}
$$
该分支使用原格对所有大半径的滑动磁化率上界，下面写出其适用范围。在仍待构造应力的全切线集无纯白且无 Coulomb 端点的情形，$\Gamma(F^{(l)})$ 随 $l$ 趋零，但只要物理半径 $l/R\to0$，同一候选在原标量摘腿单位的普通方差仍至少按 $(R/l)^\zeta$ 发散。

## 原条件方差给出的上界

对给定 $\eta$，(1) 和 Schwarz 给 $\mathbb E_\eta F_x^2\ge1/\operatorname{Var}_\eta M_x$，等号恰由 (2) 的 $F^{(l)}$ 取得。[真实边界条件方差的逆矩](conditional-block-moment.md)给 $m(F^{(l)})\le C/v_l$，而 $\operatorname{Var}M_x\le C v_l$ 及 Jensen 给反向同阶。在 (2) 的选择中，单磁交叉核
$$
 a_F(y)=\mathbb E[F_0\sigma_y]
 =\mathbb E\left[\operatorname{Cov}_\eta(M_0,\sigma_y)/
                                   \operatorname{Var}_\eta M_0\right]
       \quad(y\in D_0)
$$
由给定边界后的 FKG 非负，支于 $D_0$，总质量为一。对一般 (1) 的 $F$，后两项仍成立，核可带符号。故 $F^{(l)}$ 的一磁读数确实在 $l=o(R)$ 时逼近同一位置的单位接触。由有限程及 $|c_F(y)|\le m(F)$，总有 $0\le\Gamma(F)\le C l^3m(F)$。对 (2) 得 $\Gamma(F^{(l)})\le C/\chi_l$；临界 $\chi_l\to\infty$，故下确界为零。

## 任何固定程的原得分都付出正的体积代价

取偶边长 $L=16(l+1)$ 的周期立方格，写 $N=L^3$、$S=\sum_x F_x$，使用完全相同的 (1)，包括原函数中出现的边界依赖系数。由条件中心化，环面态上 $\mathbb E_{\rm per}S=0$ 及 $\operatorname{Cov}_{\rm per}(S,\sum_x\sigma_x)=N$。后者的第二个变量绝对值至多 $N$，故 $\operatorname{Var}_{\rm per} S\ge1$。

对同一环面的两份独立 Gibbs 配置按坐标字典序逐点替换，将第一份改成第二份。每一步的混合配置 $\omega$ 由一个前缀和它的补组成；同时取两份配置的互补拼法 $\omega'$。映射到 $(\omega,\omega')$ 是双射，两个总能量只在截面边上相差，每个前缀至多截断 $C L^2$ 条边（含周期接缝）。因此对任意非负 $H$，$\mathbb E H(\omega)\le e^{C L^2}\mathbb E_{\rm per}H$。记 $\nabla_z S$ 为本站两种符号下 $S$ 之差的一半，它不读本站自旋。沿上述路径作 Schwarz 并用平移不变，得
$$
   1\le\operatorname{Var}_{\rm per} S
     \le 2 N^2 e^{C L^2}\,\mathbb E_{\rm per}|\nabla_0 S|^2 .
$$
$\nabla_0 S$ 是零点周围半径 $2l+2$ 内的同一个局部函数。在无限态或环面态条件于包围它的格盒外部，任意两种边界给出的盒内权密度比介于 $e^{-C(l+1)^2}$ 与 $e^{C(l+1)^2}$；这是因为只改变穿过盒面的相互作用边及相应配分函数。因此其局部二阶矩转回无限态至多再损失一个面积指数因子。

在无限格的边长 $n$ 盒内对 $S_n=\sum_x F_x$ 取距边一个固定倍数 $l+1$ 的内部，并在内部选择间距 $5(l+1)$ 的一张稀疏子格。每个局部项至多读取一只选点；冻结其余自旋后，选点彼此条件独立，单点方差统一为正。$S_n$ 的条件方差至少为常数乘各选点 $|\nabla_z S_n|^2$ 之和。它在这些内点的导数恰是上段的局部函数。取期望、除以盒体积、令 $n\to\infty$，得到 $\Gamma(F)\ge c(l+1)^{-3}N^{-2}e^{-C(l+1)^2}\ge e^{-C'(l+1)^2}$。此处没有限制 $F$ 的多项式次数、系数或其普通矩大小。

## 与真实磁谱比较的幂下界

记 $D=v_l m(F)$。对一般的可移植得分，(1) 与无条件 Schwarz 给 $D\ge c$。对动量 $|p|\le t/l$，用原磁二点非负及 $\mathrm{Var}M_0\le C v_l$ 有
$$
 |\widehat a_F(p)-1|
 \le \|F_0\|_2\left\|\sum_{y\in D_0}(e^{ip\cdot y}-1)\sigma_y\right\|_2
 \le C t\sqrt D .
$$
实协方差 $c_F(y)=c_F(-y)$ 结合有限程界则给
$$
 |\widehat c_F(p)-\Gamma(F)|\le C t^2 l^3m(F).
$$
取 $0<t\le c_0/\sqrt{1+D}$。在半径 $t/l$ 的小动量球内有正测集使原磁谱密度 $\widehat G(p)\le C\chi_{\lceil C l/t\rceil}$。确实以半径为 $\lfloor c_1 l/t\rfloor$ 的锐立方磁窗测二点，取足够小的 $c_1$，其 Fourier 变换在所述动量球上模至少为常数乘该格盒体积。用盒磁化方差上界并除以动量球体积，即得所需平均上界；整数边角调常数。两场的联合谱矩阵正半定，故几乎处处有 $\widehat c_F(p)\widehat G(p)\ge|\widehat a_F(p)|^2$。这是实际平移不变协方差的 Schwarz，与场的高斯性无关。由此有
$$
          \Gamma(F)\ge \frac{c}{\chi_{\lceil C l/t\rceil}}
                                    -C t^2\frac{D}{\chi_l}.             \tag{3}
$$
特别对 $F^{(l)}$，$D\asymp1$，右侧可使用每个充分小的固定 $t$。

若完整实际切线集没有 Coulomb 端点，[原磁尺度流的严格上增速](two-scale-stencil-current.md)给某 $0<\eta<2$，对全部 $S\ge l\ge l_0$ 有 $\chi_S/\chi_l\le C(S/l)^{2-\eta}$。在 (3) 取 $t=c_2(1+D)^{-1/\eta}$，固定足够小的 $c_2$ 同时保证 $|\widehat a_F|\ge1/2$ 并使二次误差小于首项的一半。于是
$$
       \Gamma(F)\,\chi_l\ge c(1+D)^{-(2-\eta)/\eta}.                  \tag{4}
$$
这为所有可移植得分给出局部二阶矩与积分方差的定量约束。对 $F^{(l)}$ 即与第一节上界合成 (2)。只在单一尺度段有已证的严格上增速时，(3) 仍可按其实际半径取用；(4) 的统一范围需要所写尺度假设。

## 收缩物理支撑时的普通范数

对非零实 $h\in C_c^\infty$，记 $h_x=h(x/R)$，$S_{R,l}(h)=(A_R/R^3)\sum_x h_x F_x^{(l)}$。一磁配对为 $R^{-3}\sum_x h_x\sum_y a_F(y)f((x+y)/R)$，故 $l/R\to0$ 时趋于 $\int h f$。方差有精确恒等式
$$
 \frac{R^6}{A_R^2}\mathrm{Var}\,S_{R,l}(h)
       = \Gamma(F^{(l)})\sum_x h_x^2
          -\frac12\sum_s c_F(s)\sum_x(h_{x+s}-h_x)^2 .
$$
当 $l=o(R)$，第二项绝对值至多 $C_hR^3(l/R)^2/\chi_l$，由协方差绝对和与梯度测试直接得到。在 (2) 的分支，
$$
 \mathrm{Var}\, S_{R,l}(h)=
     \frac{A_R^2}{R^3}\,\Gamma(F^{(l)})
             \big(\int h^2+o(1)\big)
             \asymp_h \frac{\chi_R}{\chi_l}.                            \tag{5}
$$
最后只用窗与盒磁化率可比；常数项前面保留精确的入口窗归一。如果完整实际切线集还没有纯白端点，则有 $\chi_R/\chi_l\ge c(R/l)^\zeta$ 于 $R\ge l\ge l_0$。具体地在盒质量单位中，二倍盒与单位盒之间的开环在每条这样的切线上有正二点质量（非零正则 Yukawa 层严格正）。盒边界不带质量，真实切线紧性使开环质量的下界一致，故所有充分大整数 $l$ 上 $\chi_{2l}/\chi_l\ge1+\delta$，二幂迭代即可。因此 (5) 对任意趋零物理读取半径仍给发散的普通方差。这里控制的是有一磁定标的原局部标量块得分；以同一对称张量实现全部磁阶的平移仍需独立的混合估计。
