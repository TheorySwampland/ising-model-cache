# 非高斯切线的单窗 Lee–Yang 零点有无穷多对

固定原自由态与归一化窗 $\psi$。对非负紧支源 $f$，记 $M_a(z;f)=\mathbb E e^{zX_a(f)}$。把正虚轴零点按重数排列为 $i y_{a,n}(f)$，令 $\lambda_{a,n}=y_{a,n}^{-2}$。对一条已经律收敛的子列，极限也使用相同记号。此时允许一部分方差留在高斯因子中。以下结论不要求预先估计首零点附近的间距、重数或其极限。

对每个整数 $j\ge1$ 定义单窗观测量
$$
 E_j(f)=(-1)^j[z^{4j}] M(z;f)M(iz;f)
       =e_j\big(\lambda_1(f)^2,\lambda_2(f)^2,\ldots\big).
 \tag{1}
$$
下标 $a$ 表示原格距。Lee–Yang 偶乘积中的高斯因子在 (1) 相消。已有[标量因子分解及系数](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/gaussian-detection-repair.md)给出有限格距 $\sum\lambda_n=V_a(f)/2$、$E_1(f)=B_a(f)/12$。沿切线，取收敛的各排名倒数平方，$\lambda_n\le V_a/(2n)$ 使二次及更高幂的尾一致可去；一阶失掉的质量恰补成高斯因子。这也直接证明了 (1) 的切线版本。

**结论。** 对任一非高斯场切线，$M(z;\psi)$ 有无穷多对有限虚零点。更确切地，给定 $d>0$、$j\ge1$，存在 $c_{d,j}>0$ 与 $a_{d,j}>0$，使
$$
 B_a(\psi)\ge d,\quad a<a_{d,j}
 \quad\Longrightarrow\quad E_{j,a}(\psi)\ge c_{d,j},
 \qquad y_{a,j}(\psi)\le C_{d,j}.
 \tag{2}
$$
反之对非高斯窗口的首次若干对零点未选择共同位置；(2) 强迫每个固定排名在该分支留在有限磁场尺度。

## 增加同向磁源权重时每个正零点向原点移动

逐零点的源单调性是原仓[源权重比较式 (3)](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/source-weight-zero-comparison.md)已证结果。下列局部论证也覆盖重根。先在有限自由图上取两个非负源 $w,v$，令
$$
 F(z,s)=\mathbb E\exp(i z\sum_x(w_x+s v_x)\sigma_x).
$$
对每个实 $s>0$，其关于 $z$ 的所有零点为实数。围绕任一正根作 Weierstrass 预备，局部得到关于实 $s$ 实解析、所有根皆实的首一多项式。[Rellich 单参数实根解析参数化定理](https://arxiv.org/abs/2308.01299)给出通过该点的实解析根支 $\gamma(s)$，也处理重根。若 $\gamma'(s)>0$，向 $s+i\tau$ 微扰，解析恒等式仍给 $F(\gamma(s+i\tau),s+i\tau)=0$。然而在所有活跃顶点
$$
 \Im\{\gamma(s+i\tau)[w_x+(s+i\tau)v_x]\}
 =\tau[\gamma'(s)(w_x+s v_x)+\gamma(s)v_x]+O(\tau^2)>0 .
$$
这与多变量 Lee–Yang 在同一开半平面的非消失性相矛盾。未激活顶点的场固定为零，可从开半平面逼近并用 Hurwitz，限制后的函数不是恒零。因而每一正根支局部非增，按大小和重数排序后也非增。沿紧 $s$ 区间可拼接；$F(0,s)=1$ 防止根穿过零，增加 $s$ 时一个给定正根不可能逃向正无穷。$s=0$ 的端点由局部一致收敛接入。若 $w=0$，相关 $E_j(w)$ 直接等于零。因此
$$
 0\le w\le h\quad\Longrightarrow\quad E_j(w)\le E_j(h),\qquad E_j(c w)=c^{4j}E_j(w)\quad(c\ge0).
 \tag{3}
$$
有限源有限自由穷尽通过 (1) 有限阶系数公式传给原自由态；切线也经矩收敛继承 (3)。这一步比较的是固定耦合下的源方向变化。

## 有限秩在切线上无法局部存在

由 (1) 及其对数展开，$E_j(f)$ 为关于 $f$ 的 $4j$ 次齐次多项式，且只用到阶次 $4,8,\ldots,4j$ 的连接累积量：
$$
 \log[M(z;f)M(iz;f)]
   =2\sum_{k\ge1}\frac{\kappa_{4k}(f)}{(4k)!}z^{4k}
$$
作为零点附近的级数。若某个 $E_j(\psi)=0$，由 (3) 和齐次性，它在支于窗平台内任一开球 $U$ 的非负光滑源上恒零。对这类源的非负线性组合取系数，得到其极化后的整个 $4j$ 点分布在 $U^{4j}$ 为零；实测试可拆为非负测试之差。

每个阶次大于二的累积量都是普通局部可积密度。这可从[独立 Gibbs 高斯接触分拆与剩余场的规则矩密度](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/gibbs-contact-splitting.md)直接读出：独立高斯无高阶累积量，而剩余场的所有矩具有普通密度。它们在有序分离点组上[联合实解析](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/higher-point-analyticity.md)。构成极化 $E_j$ 的每个乘积使用互不相交的标号子集，故同样是普通密度且在分离点组上实解析。三维有序分离点组空间连通。密度在 $U^{4j}$ 的分离点组上恒零，故处处为零；部分对角线无额外质量。因此 $E_j(f)=0$ 对所有紧支光滑 $f$ 成立。

用原切线的多项式聚类检验这个结论。取 $j$ 个彼此远离的 $\psi$ 平移；逐个将下一份平移送向无穷，通过对每个固定阶矩的多项式聚类，使它们之和的矩直到 $4j$ 阶任意接近 $j$ 份独立同分布窗的和。后者的 $M(z)M(iz)$ 是单窗相应乘积的 $j$ 次方，故
$$
 E_j(\text{独立和})\ge E_1(\psi)^j
$$
（在每份各取一个正零点倒数四次方求和）。所以 $E_j(\psi)=0$ 将强迫 $E_1(\psi)=0$，由已证单窗高斯判据，整场为高斯。其逆否给出非高斯切线上所有 $E_j(\psi)>0$。特别地，无法用高斯乘以有限次多项式作为非高斯窗切线的磁化矩母函数。

## 传回所有小的实际格距

若 (2) 的系数下界失败，则可在 $B_a(\psi)\ge d$ 下选格距趋零、$E_j(\psi)\to0$ 的子列；再取场切线，矩收敛即与上一节矛盾。对给定 $j\ge2$，任何一个 $e_j$ 项至少有一个因子来自排名 $n\ge j$。于是
$$
 e_j(\lambda^2)
 \le \frac{(\sum_n\lambda_n^2)^{j-1}}{(j-1)!}
       \sum_{n\ge j}\lambda_n^2
 \le \frac{(\sum_n\lambda_n^2)^{j-1}}{(j-1)!}\,
       \lambda_j\sum_n\lambda_n .
$$
在方差一的窗中 $\sum\lambda_n\le1/2$，故 (2) 的 $E_j$ 下界给出 $\lambda_j$ 下界。$j=1$ 同理由 $\sum\lambda_n^2\le\lambda_1\sum\lambda_n$ 成立。对任何固定 $d$，这界在其所在真实格距集上统一，未给出 $d,j$ 上的最优常数。

例如设 $p_r=\sum_n\lambda_n^r$。对 $B_a(\psi)\ge d$ 的小格距，$\lambda_2\ge c_d>0$，故
$$
 p_3\le \lambda_1p_2
 \le p_2^{3/2}\sqrt{1-\lambda_2^2/p_2}
 \le (1-\epsilon_d)p_2^{3/2}.
$$
由对数系数，$p_2=B_a(\psi)/12$、$\kappa_6=240p_3$。这是第六阶对固定正 Binder 缺口的统一严格限制。即使假设原窗四阶非高斯性已经证明，仍需决定多对有限零点的位置与产生的局部几何读数。

## GKS 与反射给出的有限格距版本

对固定 $j$，亦可在实际格距上量化 $E_j$ 的局部到全源传播。令 $q=4j$。则对任一固定紧支非负 $f$，存在 $C_{f,j},\eta_{f,j}>0$ 使
$$
 E_{j,a}(f)\le C_{f,j}[E_{j,a}(\psi)+a]^{\eta_{f,j}} . \tag{4}
$$
下述推导使用本单元[原格点局部矩比较的坐标间距插值](local-window-comparison.md)。这里需另行说明非正的极化系数和碰撞条带。

记 $T_q$ 为 $E_j$ 的对称极化核。在格点标号处，它是关于互不相交的标号块之连接累积量乘积的有限线性组合，每块阶次至少四。指定任意两个标号 $i,l$，有
$$
 |T_q|\le C_j\sum_{\pi:\ (i,l)\notin\pi}\prod_{uv\in\pi}G_{uv}, \tag{5}
$$
其中 $\pi$ 遍历完美配对。若两标号分属不同累积量块，则对各块的矩分拆公式逐项用 Wick 上界，所有完成的配对都避开 $(i,l)$。若两标号同属一个阶数 $k\ge4$ 的累积量块，在该累积量的矩分拆公式内，把同时含 $i,l$ 的矩 $S_A$ 改为 $G_{il}S_{A\setminus\{i,l\}}$；忽略只含二者之一的子矩，即把它改为零；不含二者的矩保留。这正是令 $(\sigma_i,\sigma_l)$ 的一份双变量副本独立于其余标号时的联合矩，得到的混合累积量等于零。原各项与该零式之差中，含有单个标号的两个子矩本来就只能产生避开的配对。其余误差由 GKS 及原格点 switching 给出的
$$
 0\le S_A-G_{il}S_{A\setminus\{i,l\}}
 \le\sum_{v\in A\setminus\{i,l\}}G_{iv} S_{A\setminus\{i,v\}}
$$
控制（偶数阶矩；奇数阶为零）。再用 Wick 上界得到 (5)，包括标号位置重合。式 (5) 的每一项在 $i,l$ 的某一个物理坐标相距至多 $h$ 的条带上的归一化质量至多 $C(h+a)$：与 $i,l$ 各自配对的两个求和给 $\chi_{C/a}^2$，受限的两个格点位置对共有 $O(a^{-6}(h+a))$ 个；其余每对的归一化和 $O(1)$。使用 $b(a)^2\asymp(a^{-3}\chi_{1/a})^{-1}$。

在不受条带影响的 $q$ 个格块上，三个坐标方向的总计 $3(q-1)$ 个相邻投影间距均至少 $h$。以物理边长 $\ell\asymp_{q,f} h$ 的等大格块覆盖源支撑，其中 $\ell/h$ 取足够小固定值。对格块源上积分的 $T_q$ 比较所有目标间距与同时缩小到各自 $[s g,2s g]$ 的起始组态，使所有块起初可以整体格点平移入 $\psi$ 的平台。极化用 $q!^{-1}\sum_{J\subset\{1,\dots,q\}}(-1)^{q-|J|} E_j(\sum_{i\in J}1_{A_i})$，各项按 (3) 至多 $q^q E_j(\psi)$。这支付起点代价。固定其余间距于格点后，改变一个间距是整体平移切面上方的所有格块，$T_q$ 中各矩分拆的因子若跨面则有界全纯插值，若不跨面则不变。前者由格点与键面反射给出的矩阵 Hausdorff 表示，反射后块变量的固定矩由 Wick 与 Hölder 一致控制。缩放间距变量至 $z=g_{\rm variable}/g_{\rm target}$，全纯半平面边界在 $s/4$ 左侧。由 Cauchy 的 $O(a/h)$ 网格误差及固定实内段的两常数估计，每次延拓在目标 $z=1$ 的代价至多 $C(u+a/h)^\gamma$，其中 $u$ 为该步的起始幅度，$\gamma>0$ 固定。逐次处理各间距，最后求和 $O(h^{-3q})$ 个目标格块组，即得
$$
 E_{j,a}(f)\le C_{f,j}\big[h+a+h^{-3q}(E_{j,a}(\psi)+a/h)^\theta\big],\qquad \theta=\gamma^{3(q-1)}.
$$
此式对格块常值源直接成立。对固定光滑源 $f$，先以格块常值近似，误差 $O_f(h+a)$；极化核的全变差在固定物理盒上一致有界，由 (5) 的 Wick 配对求和即得。选择 $h=(E_{j,a}(\psi)+a)^{\theta/(3q+2+\theta)}$ 即证 (4)。

(4) 也可直接在不同格距给出 (2) 的正下界。先给定 $d,j$；对 $j$ 个相距足够远的窗，可使其矩直到 $4j$ 阶接近独立乘积，一致于充分细格距。具体地把各窗投影截断至固定大区间，截断多项式由共同指数矩支付尾部；对两个不重叠子组的截断矩乘积用关联变量的 Lipschitz 协方差界，每项至多常数乘一对相隔窗的协方差。平移窗口的点对尾由原滑动红外界控制。逐个窗口分解，令充分大的固定间距使 $E_j$ 的误差小于 $(d/12)^j/2$。若平移并未严格落在相应格点上，用 $O_j(a)$ 源位移误差，或在各网格作就近的整格步平移。将所得固定有界支撑测试 $f$ 代回 (4) 得到 $E_j(\psi)+a$ 的严格正下界。这里对多个截断变量的关联协方差估计也可由两组逐坐标单调 Lipschitz 的协方差界获得；更经济的做法是仅将独立和多数次比较用于上一节的切线聚类证明，(4) 保留作单独的原格距比较。

## 有限阶磁响应矩阵

给定任一固定非零非负紧支光滑源 $f$，其正集也含一个开球，以上切线反证同样适用。于是只要 $B_a(\psi)\ge d>0$，对每个确定的 $k$，原格距的矩阵
$$
 H_{uv}^{(k)}(f)=p_{u+v+2}(f),\quad u,v=0,\ldots,k-1,\qquad
 p_n(f)=\sum_l\lambda_l(f)^n
$$
均满足 $\lambda_{\min}(H^{(k)}(f))\ge c_{d,k,f}>0$ 于所有充分小的实际格距。因为在任一相应的切线上正零点有无穷多个不同位置（一个有限零点的重数只能有限）；对任何非零 $k-1$ 次以内多项式 $P$，$\sum_l\lambda_l^2 |P(\lambda_l)|^2>0$。所有 $p_{n\ge2}$ 是有限阶窗累积量，沿切线连续。对单位多项式系数以及场切线联合取紧，便得一致的最小特征值。该结论保证相应有限阶 Stieltjes 矩反演在此分支上不退秩，但没有选定这些矩阵在不同起点的共同数值。

## 从一个非高斯尺度向更大尺度输运零点计数

写 $b_R=b(1/R)$，$Z_R(z)=\mathbb E\exp(z b_R\sum_x\psi(x/R)\sigma_x)$，并用 $y_{R,k}$ 表示 $Z_R$ 的第 $k$ 个正虚零点高度。令 $B_R=B_{1/R}(\psi)$。存在仅依赖原窗的常数，使得对所有充分大的实尺度 $R$ 及 $0<d\le B_R$，若 $S/R\ge C/d^2$，则
$$
 \#\left\{k:y_{S,k}\le {C\over\sqrt d}\,{b_R\over b_S}\right\}
    \ge c d^2\,{S\over R}.
 \tag{6}
$$
零点按重数计。按未归一化的物理磁场，左侧统计的是大窗在 $0<\Im h\le Cb_R/\sqrt d$ 内的零点。这里不需假设 $B_S$ 的大小，$R,S$ 可在同一原模型里远隔任意尺度。式 (6) 控制随尺度增长的一段谱；前面 (2) 固定排名而给出晚尺度的有限归一化位置，两者的量词不同。

**一个由两个正实磁场计算的零点计数。** 对任意正源投影的矩母函数定义
$$
 A(s)=s\,\partial_s\log M(\sqrt{s}),\qquad
 K=2A(1)-A(2)=\sum_l\frac{2\lambda_l^2}{(1+\lambda_l)(1+2\lambda_l)}.
$$
等式由 Lee–Yang 乘积逐项求导，高斯因子相消。零源方差一的原窗有 $\lambda_l\le1/2$，故 $K_R\ge (2/3)\sum\lambda_l^2=B_R/18$。对一般方差，单项至多一；所有 $\lambda_l<\epsilon$ 的贡献之和至多 $2\epsilon\sum\lambda_l\le\epsilon\operatorname{Var}X$。

**同时比较多个正源。** 取若干同一 $R$-窗的格点平移 $X_1,\ldots,X_m$，均保留因子 $b_R$，置 $U=\sum_{i<j}\operatorname{Cov}_0(X_i,X_j)$。正实磁场下 GKS 给出非负混合协方差，GHS 三点不等式给出 $0\le\operatorname{Cov}_{h}(X_i,X_j)\le\operatorname{Cov}_0(X_i,X_j)$ 对所有非负格点磁场成立。将背景 $t X_i$ 沿直线增至 $t\sum_j X_j$，积分磁化导数得到
$$
 0\le \partial_t\log M_{\sum_iX_i}(t)-\sum_i\partial_t\log M_{X_i}(t)\le2t U\quad(t\ge0).
$$
在每个有限自由盒中成立，固定紧支格点源按自由穷尽取极限。因 $A(t^2)=\tfrac12t\,\partial_t\log M(t)$，上式给出 $K_{\sum_iX_i}\ge m d/18-2U$。同时 $\operatorname{Var}(\sum_iX_i)=m+2U$。

**选点。** 令 $L=S/R$，取 $n^3=m$ 个格点中心，按立方网格放在大窗一个尺寸与 $S$ 成比例的内部平台内，网格步距可以取为 $\lfloor c_0 S/n\rfloor$ 个格步。从各中心平移的小窗支撑彼此不交且在原平台内。若 $\|\psi\|_\infty>1$，最后用固定倍数 $\|\psi\|_\infty\psi(\cdot/S)$ 支配这些平移小窗之和，吸收进 (6) 的常数。由 [MMS 与滑动尺度红外界](finite-box-comparison.md)，相隔 $DR$ 的两个平移小窗协方差至多 $C/D$，统一于 $D$ 大于固定常数及充分大实 $R$。因此
$$
 U\le C\frac nL \sum_{i\in[1,n]^3}\sum_{j\ne i}\frac1{|i-j|_\infty}
 \le C\frac{n^6}{L}= C\frac{m^2}{L}.
$$
固定小的 $c_1>0$，取 $n=\lfloor(c_1d L)^{1/3}\rfloor$。在 (6) 的条件下常数可保证 $c_1dL/8\le m\le c_1 dL$，网格间距足以包含各紧支小窗，并使 $2U\le md/36$。从而 $K_{\sum_iX_i}\ge md/36$，且总方差至多 $2m$。取 $\epsilon=d/200$，小于 $\epsilon$ 的特征值在 $K$ 中贡献至多 $md/100$，其余每项至多一。故至少 $c m d$ 个 $\lambda_l\ge d/200$，对应稀疏总源的零点 $y_l\le\sqrt{200/d}$。大窗逐点支配稀疏源，由 (3) 证明中的逐零点单调性把这些零点数全部传入 $b_R$ 归一化的大窗。固定格距原无限自由态的相应计数不等式可从自由有限盒取极限：局部一致的特征函数收敛保留任何固定开外扩圆盘内的计数，或逐个比较有序倒数平方的极限。换回大窗的 $b_S$ 得 (6)。
