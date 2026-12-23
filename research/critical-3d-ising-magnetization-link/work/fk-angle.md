# 固定真实簇图的角度分解

给定零场最近邻 Ising 自旋，以 $1-e^{-2\beta}$ 的概率独立打开同号最近邻键。给定所得普通 FK 图 $\omega$，各簇颜色独立公平。两个重叠非负核在簇上的质量为 $(a_i,b_i)$。设 $A=\sum a_i^2,B=\sum b_i^2,S=\sum a_ib_i$，$r=S/\sqrt{AB}$，$\rho=ES/\sqrt{EA\,EB}$，以及 $g(u)=\arccos(u)/\pi$。以下各期望先在同一固定位置下取。[Edwards–Sokal 联合表示](https://doi.org/10.1103/PhysRevD.38.2009)

## 只改变一个共享簇

在看颜色前选出最大化 $\min(a_i^2/A,b_i^2/B)$ 的簇，记其权重为 $a,b$。这两块的支撑重叠，故 $a,b>0$。设其余簇的实际二值颜色为 $\epsilon_i$，写 $u=\sum' a_i\epsilon_i,v=\sum' b_i\epsilon_i$。固定图和余色，改变这一个簇的颜色 $z$，异号恰在 $z$ 落入 $-u/a$ 与 $-v/b$ 之间的开区间时发生。开区间使磁化恰为零的样本保持原来的严格异号定义。两种颜色分布的条件读数因此是

$$
q_\pm=\tfrac12\sum_{e=\pm1}{\bf1}_{(u+ae)(v+be)<0},\qquad
q_1=\big|\Phi(u/a)-\Phi(v/b)\big|.
$$

$\Phi$ 为一维标准正态分布函数。设 $p_\pm=E q_\pm,p_1=E q_1,p_{\rm all}=E g(r),p_0=g(\rho)$，则

$$
p_0-p_\pm=(p_0-p_{\rm all})+(p_{\rm all}-p_1)+(p_1-p_\pm).
$$

中间项是在所选簇已经高斯化的条件下，再替换其余簇的效果。改变替换顺序可以改变单簇归因。固定成键图时，每步都保留两块的完整二阶矩。全体簇色高斯化仍保留构形间的随机协方差。[旧稿的有限簇高斯替换](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/block-mechanism.md)

在 $D=\{|u|<a,|v|<b\}$ 上，选中簇的二值颜色将同时决定两个块的符号，所以 $q_\pm=0$，$q_1\ge0$。这部分能以同号贡献单列。若 $\phi$ 是标准正态密度，则在 $D$ 上

$$
\phi(1)|u/a-v/b|\ \le q_1\le\ \phi(0)|u/a-v/b|.
$$

两个块即便同由一个簇决定颜色，若余下的相对磁化完全相同，单簇替换仍无角度效应。在 $D^c$ 上效应可反向。例如权重 $(1,1/2),(1/2,1)$ 配在两个不同的公平簇上，两块的异号率为 $1/2$。高斯化第一个簇后是 $\Phi(2)-\Phi(1/2)$。

## 随机协方差的贡献

令 $w=\sqrt{AB}$，$r_w=E(wr)/Ew$。首项可再精确写成

$$
p_0-p_{\rm all}=
\big[g(E r)-E g(r)\big]+\big[g(r_w)-g(E r)\big]+\big[g(\rho)-g(r_w)\big].
$$

$g$ 在 $[0,1]$ 上凹，第一项非负。由 Cauchy–Schwarz 有 $\rho=r_w Ew/\sqrt{EA\,EB}\le r_w$，第三项也非负。中间项读出按两块条件标准差的乘积加权后，簇权重夹角如何改变，其符号取决于 $w$ 与 $r$ 的相关性。

并列读旧三角量 $T(x,y)=|x|+|y|-|x+y|=2\min(|x|,|y|){\bf1}_{xy<0}$。其条件高斯预测恰为
$\sqrt{2/\pi}\,[\sqrt A+\sqrt B-\sqrt{A+B+2S}]$。先平均矩再作同样运算给总体高斯预测。两种预测与二值读数在同一位置统一除以 $(EA\,EB)^{1/4}$。振幅加权会降低微弱磁化变号的计数权重。[旧三角缺口](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/cluster-compensation.md)

## 有限个簇的上界检验

在每张图上按 $a_i^2/A+b_i^2/B$ 排序，先揭开前 $J$ 个二值颜色，记其两块磁化为 $x,y$。余色仍独立公平。对于某个块，令余下的总非负质量为 $L$，平方质量之和为 $V$。若已知前缀为 $-d$，$d>0$，要变成正号必须有尾和 $T>d$。$d\ge L$ 时该概率为零，其余时候的上界为

$$
h(d)=\min\{1/2,\ V/(2d^2),\ \exp[-d^2/(2V)]\}.
$$

三个界分别来自对称性、对 $T^2$ 用 Markov 不等式、以及 $\prod_i\cosh(t a_i)\le \exp(t^2 V/2)$。前缀为零时取 $1/2$（余量为零取零），前缀已为严格正时可取一。由此分别获得两块各方向的上界 $h_X^\pm,h_Y^\pm$。剩余簇的系数非负，乘积测度上递增事件与递减事件负相关，故

$$
P(XY<0\mid \omega,\epsilon_{1:J})
\le \min\{1,h_X^+h_Y^-+h_X^-h_Y^+\}.
$$

对前缀颜色平均，右边成为只依赖原图的 $H_J(\omega)$。因而 $g(\rho)-E H_J$ 是目标缺口的下界。若某个固定 $J$ 的这个量在精确临界无限自由态的一条无界尺度列上有正下界，就可用[已有的两探针判据](criterion.md)导出非高斯子列。试验对 $E H_J$ 仍是抽样估计。另有只保留一个共享簇的上界，固定其颜色为正，用两个块反号方向上界之和并与 $1/2$ 取小。后一个常数来自完整二值簇色的翻转对称和正关联。[计算实现](fk-angle.cpp)

## 给零点留一段平滑过渡的变号量

向两个磁化读数分别加独立标准高斯噪声乘以同一宽度 $\tau>0$。先积分掉噪声，变号成为固定光滑函数
$$
F_\tau(x,y)=\tfrac12\big[1-\operatorname{erf}(x/(\sqrt2\tau))\operatorname{erf}(y/(\sqrt2\tau))\big].
$$
这是一项不同于硬异号率的观测量。若原场高斯，两块加独立噪声后仍高斯，参考值为 $g_\tau=g(ES/\sqrt{(EA+\tau^2)(EB+\tau^2)})$。精确临界原态若有任一固定正相对噪声宽度的持续缺口，就能见证非高斯子列。有限盒的 $\tau_s=0.16/\sqrt{s}$ 仅用来指定实验，在方差为一的场中应换成相对宽度。即使考虑随尺度变化的宽度，只要两块的方差经共同归一后上下一致有界且下界为正，亦可对子列上的相对宽度再抽极限。宽度趋零时高斯极限的坐标轴零测，趋正值时用连续性，趋无穷时独立测量噪声主导，两边异号率都趋 $1/2$。这个论证无需先假定实际标度指数。

### 条件尾部的带常数误差界

给定图，记 $v_i=(a_i,b_i)$，这里的权重单位与 $\tau$ 相同。前 $J$ 个颜色保持二值，其后全换成独立标准高斯颜色。新模型的条件噪声异号率记为 $p_{\tau,J}(\omega)$，原模型的相应条件读数为 $p_{\tau,\pm}(\omega)$。对有穷图，按排序的逆序替换尾簇，使先换成高斯的小簇也参与其余步骤的平滑。令
$$
 Q_i=\tau^2 I+\sum_{k>i} v_kv_k^\mathsf T,\qquad
 e_J(\omega)=\min\left\{1,\ c_4\sum_{i>J}(v_i^\mathsf TQ_i^{-1}v_i)^2\right\}.
$$
则逐图有
$$
 |p_{\tau,\pm}(\omega)-p_{\tau,J}(\omega)|\le e_J(\omega),\qquad
 c_4=\frac{E|H_4(Z)|}{24}=0.1166916792\ldots ,
$$
其中 $Z$ 是一维标准高斯，$H_4(z)=z^4-6z^2+3$。相同结论可固定前 $J$ 簇的任意一组颜色。有限支撑的无限体积块探针也只涉及有穷个簇。

证明时固定尚未替换的其余颜色。已积掉的部分含协方差 $Q_i$ 的二维高斯。沿 $v_i$ 改变一枚标量颜色，可将四阶导数移至高斯密度。白化后得到 $(v_i^\mathsf TQ_i^{-1}v_i)^2$ 乘以标准正态四阶 Hermite 多项式与异号示性函数的期望。由于 $E H_4=0$、示性函数值域为 $[0,1]$，此期望的绝对值至多 $E|H_4|/2$。

对这一维光滑函数 $f$，用在 $-1,1$ 同时匹配函数值和导数的三次 Hermite 插值多项式 $P$。逐点余项由 $\|f^{(4)}\|_\infty(z^2-1)^2/24$ 控制。公平二值颜色与标准高斯的前三阶矩相同，故 $E_\pm f=E_\pm P=E_ZP$。又 $E(Z^2-1)^2=2$，单步误差至多 $\|f^{(4)}\|_\infty/12$。相加得到上界。常数由 $H_4$ 的两个正零点 $u=\sqrt{3-\sqrt6}$、$v=\sqrt{3+\sqrt6}$ 求出，$E|H_4|=4\sqrt6\,[u\phi(u)+v\phi(v)]$。

还可仅用尾簇最大平方权和尾协方差迹，得到
$$
 \widetilde e_J=\min\{1,\ c_4\tau^{-4}\max_{i>J}\|v_i\|^2\sum_{i>J}\|v_i\|^2\}.
$$
空尾两种误差都取零。$Q_i\succeq\tau^2I$ 保证 $e_J\le\widetilde e_J$。无条件地，
$$
g_\tau-Ep_{\tau,J}-Ee_J
 \ \le\ g_\tau-Ep_{\tau,\pm}\ \le\
g_\tau-Ep_{\tau,J}+Ee_J.
$$
这是对真概率的确定不等式。表中的上下端点再对随机簇图和保留的颜色采样，两端各自另有蒙特卡洛误差。一般的光滑观测下保留有限簇颜色、用条件协方差替换尾部的原理来自旧仓。这里给出本观测量可实际计算的常数、已替换尾簇带来的额外平滑及在原模型数据上的余量。[原稿 BC13–BC16](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/block-mechanism.md)

### 只保留前缀向量和一个二阶矩阵

在固定图上记 $D=\mathrm{diag}(A,B)$、$T=\sum_{i>J}v_iv_i^\mathsf T$，$s_J=v_J^\mathsf TD^{-1}v_J$ 为已保留的最后一个分数。若数目不足 $J$ 或尾为空，误差为零。其余情形令

$$
 s_*=\min\{s_J,\lambda_{\max}(D^{-1/2}TD^{-1/2})\},\qquad
 h_*=\tau^{-2}\min\{s_*\max(A,B),\lambda_{\max}(T)\}.
$$

$T\succeq v_iv_i^\mathsf T$ 和排序给出 $v_i^\mathsf TD^{-1}v_i\le s_*$。每步 $h_i=v_i^\mathsf TQ_i^{-1}v_i\le h_*$。第一种上界为 $\sum h_i^2\le h_*\,\mathrm{tr}(T)/\tau^2$。另一种利用秩一更新。在 $D^{-1/2}v_i$、$D^{1/2}Q_i^{-1}v_i$ 之间用 Cauchy–Schwarz，并代入逆矩阵更新式，

$$
 h_i^2\le s_*(1+h_i)\,\mathrm{tr}\!\left[D\big(Q_i^{-1}-(Q_i+v_iv_i^\mathsf T)^{-1}\big)\right].
$$

右边的迹非负。用 $h_*$ 代替 $h_i$ 后，相邻两步的逆矩阵相消，得到完全由前 $J$ 个向量及 $T$ 决定的误差

$$
 e_J^{\rm finite}=\min\!\left\{1,\
 c_4h_*\,\frac{\mathrm{tr}\,T}{\tau^2},\
 c_4s_*(1+h_*)\,\mathrm{tr}\!\left[D\big(\tau^{-2}I-(\tau^2 I+T)^{-1}\big)\right]\right\}
 \ \ge e_J .
$$

$A,B,S$ 也可由前缀与 $T$ 相加恢复。混合模型 $p_{\tau,J}$ 仅需对这 $J$ 个二值颜色和一个二维高斯向量积分。于是
$$
\mathcal L_J = g_\tau-E_\omega\big[p_{\tau,J}(\omega)+e_J^{\rm finite}(\omega)\big]
$$
是同一平滑变号缺口的下界。实际读全图才能找出头部簇，计算 $\mathcal L_J$ 时，尾部的作用已经缩为 $T$ 的三个数。分布无关的是误差比较；$\mathcal L_J$ 的符号仍由真实 FK 几何的分布决定。作为弥散簇的对照，$\beta=0$ 时各簇为单格点。按单块方差归一后，固定核给出 $\max_i\|v_i\|=O(s^{-3/2})$、$\sum_i\|v_i\|^2=2$（两个等方差平移块）。取固定相对噪声宽度，用 $J=0$ 的粗四阶界可知平滑角度偏差是 $O(s^{-3})$。

## 同一簇图上的四阶下界

令 $A=\sum_i a_i^2,B=\sum_i b_i^2,S=\sum_i a_i b_i$。给定 FK 图，两块磁化是相同组独立公平颜色的线性组合。展开四次乘积，单个颜色的四阶矩比同方差高斯少 2，得
$$
 E_\epsilon X^4=3A^2-2\sum_i a_i^4,\qquad
 E_\epsilon X^2Y^2=AB+2S^2-2\sum_i a_i^2 b_i^2.
$$
从总体协方差给出的 Wick 值分别扣除上述矩的图平均，按各自方差归一化，有
$$
 B_X=\frac{2E\sum_i a_i^4-3\operatorname{Var} A}{(EA)^2},\qquad
 B_{XXYY}=\frac{2E\sum_i a_i^2b_i^2-\operatorname{Cov}(A,B)-2\operatorname{Var} S}{EA\,EB}.
$$
给每个块加入与前文相同且相互独立的方差 $\tau^2$ 高斯噪声，四阶累积量的分子不变，混合缺口的分母成为 $(EA+\tau^2)(EB+\tau^2)$。单块式是此前 Binder 程序使用的公式。[原有四阶估计量](../../critical-3d-ising-current-numerics/output/binder.md)

沿用同一组前 $J$ 个簇，只保留两个分子中相应簇的四次质量，方差及协方差项使用全体簇。被略去的每一项非负，这就已给出单侧下界。头部权重与余簇协方差足以重建 $A,B,S$。对所有簇取和得到精确的总体表达。这说明固定有限簇的几何对照也适用于两个四阶量。角度读数额外给出同号或异号发生的频率；它与四阶量对大振幅构形的加权不同。
