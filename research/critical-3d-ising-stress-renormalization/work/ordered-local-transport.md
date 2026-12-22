# 两个重叠局部位移的有序响应

对原三维临界 Ising 自由态，在一个有反射缓冲的半空间内施加两个空间支撑可以重叠的微小位移。按两种次序推前原律得到同一个磁源上的有序二阶 Ward 响应。两种次序之差给出矢量场的 Lie 括号。对有明确非零响应的实例，原律中两密度的普通乘积不能同时代替两个有序插入，差额在带磁源的 OS 范数中仍为正。

平行单元已经给出单个任意速度场的一阶反射向量、允许源穿过边界的闭盒拼接、互相分离的多个速度及只移动空壳的局部改线障碍。这里沿用其一侧推前的 OS 辨认，新增内容是支撑重叠时的同一磁腿项、两个次序、真实条件密度补偿以及非零范数差额。[已有闭通量与反射估计](https://github.com/TheorySwampland/ising-model-cache/blob/51699a138d09e91f6fd84085df6762a297e4b123/research/critical-3d-ising-stress-reconstruction/work/reflected-region-flux.md)

## 原律推前与尺度

令 $a=1/R$，$A_R^2=R^3\chi_R$，$X(f)=A_R^{-1}\sum_x f(ax)\sigma_x$，$F=\prod_i X(f_i)$。各 $f_i$、两个实 $C_c^\infty$ 向量场 $h,k$ 均在同一坐标反射平面的正半侧，与面有固定正物理距离；正侧测试彼此可以重叠。$P$ 为原 Ising 态，$[\cdot]$ 表示其 OS 向量。若有限支撑随机变换 $K$ 只改正侧自旋、只读正侧自旋且推前似然 $\rho_K=d(PK)/dP$ 也位于正侧，则精确有
$$
                    [\rho_K F]=[KF].                                  \tag{1}
$$
此处 $KF(\sigma)$ 为给定输入配置后的输出平均。对任意负侧柱函数，变换固定其输出，按推前定义即证。有限区域原 Gibbs 条件概率严格为正，最近邻 Markov 性使本文用到的密度只依赖移动区及其输入、边界邻域。在对称有限自由盒中可先证明所有恒等式，固定格距后取自由盒耗尽。

令 $s=a^{1/3}$ 为流的**物理时间**，也是每一步空间位移的量级。其格点步幅可为 $O(s/a)$，物理步幅趋零。选择 $s\gg\sqrt a$ 是为了使格点舍入在二阶单位 $s^2$ 下可忽略。以下定量误差保留 $s$，便于看出该选择的作用。

## 不可压缩位移的精确置换及其群换位子

先取 $\operatorname{div}h=\operatorname{div}k=0$。记 $\phi_h^s$ 为 $h$ 的时间 $s$ 流。在包住变形的有限盒中，等大格胞 $Q_x$ 的交叠矩阵 $a^{-3}|\phi_h^s(Q_x)\cap Q_y|$ 双随机。取任一正支撑完全匹配 $\pi_h$，外部恒等。格胞直径与流的一致 Lipschitz 界给出
$$
 \sup_x|a\pi_h(x)-\phi_h^s(ax)|\le C a,\qquad
 \sup_x|a\pi_h^{-1}(x)-\phi_h^{-s}(ax)|\le C a .
$$
$\pi_k$ 同理。这是[闭截面匹配法](https://github.com/TheorySwampland/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/closed-collar-rewire-ward.md)在中间尺度的应用；无需随机平均匹配，无需不同矩阵的匹配相容。

规定搬移自旋使 $X(f;\pi_*\sigma)=X(f\circ\pi;\sigma)$，其中格点复合即 $f(a\pi(x))$。任何固定长度的置换及逆置换组合都在物理位置上一致逼近对应光滑流的组合至 $O(a)$，由逐步 Lipschitz 误差传播得到。故它在任一固定磁源积的反向作用，与按光滑流搬移全部源之积在 $L^2(P)$ 中相差 $O(a)$：每条源上的测试误差有固定紧支、sup 为 $O(a)$，用原铁磁偶矩配对上界和光滑正包络即可。这一步也允许完全重合的磁窗。

对置换的原律密度记为 $\rho_h,\rho_k,\rho_{kh}$，最后一个对应先做 $h$ 后做 $k$，即置换 $\pi_k\pi_h$。设
$$
 M_{hk}=\frac{\rho_{kh}-\rho_h-\rho_k+1}{s^2},\qquad
 \mathcal D_h F=\sum_i X(h\cdot\nabla f_i)\prod_{j\ne i}X(f_j).
$$
按 (1)，有序混合差的向量精确对应两个置换反向作用的混合差。光滑拉回算符是 $U_h^s f=f\circ\phi_h^s$，顺序为 $U_h^s U_k^s$。对固定磁测试用三阶 Taylor 余项，原矩界再次将测试误差传到磁多项式。于是
$$
         \big\|[M_{hk}F]-[\mathcal D_h\mathcal D_k F]\big\|_\theta
                    \le C\big(s+a/s^2\big).                           \tag{2}
$$
$\mathcal D_h\mathcal D_k F$ 包括对每个单一磁腿施加 $h\cdot\nabla(k\cdot\nabla f_i)$，以及在两个不同磁腿上分别施加两个方向的导数。只有不同磁腿的项在交换 $h,k$ 后逐项配对抵消。写 $[h,k]=(h\cdot\nabla)k-(k\cdot\nabla)h$，由 (2) 得到
$$
 \big\|[(M_{hk}-M_{kh})F]-[\mathcal D_{[h,k]}F]\big\|_\theta
                    \le C\big(s+a/s^2\big).                           \tag{3}
$$
$[M_{hk}F]$ 的范数、两种次序之间的 Gram 矩阵在任一原磁矩子列上相应收敛。这是带源插入的结论；没有在任意 OS 等价类之间定义乘法。

还可直接用真正的群换位子 $\Gamma=\pi_k^{-1}\pi_h^{-1}\pi_k\pi_h$。光滑换位子的位移为 $s^2[h,k]+O(s^3)$。故
$$
 \big\|[((\rho_\Gamma-1)/s^2)F]-[\mathcal D_{[h,k]}F]\big\|_\theta
                    \le C\big(s+a/s^2\big).                           \tag{4}
$$
$\Gamma$ 自身的最大物理位移是 $O(s^2+a)$，其移动点位于两个支持各自 $O(s+a)$ 邻域的交中：离开其中一个邻域，整个四步行程都不遇该变换，其余两步准确互逆。似然由原最近邻键在此处的变化给出，至多再扩一个相应的邻域。两个支持有固定正距离时，小格距下 $\Gamma$ 恰是恒等。交内的微观密度可以很大；(4) 给的是原磁源负载下的实际反射范数。取 $s=a^{1/3}$ 时 (2)–(4) 的误差为 $O(a^{1/3})$。

## 涉及体积变化的二阶接触

现在去掉不可压缩条件。在每一步使用真正归一化的随机复制通道。对输出点 $x$，在 $Q_x$ 内独立取均匀点 $u$，若 $\phi_h^{-s}(u)\in Q_y$ 则置 $\tau_x=\sigma_y$。不同输出的随机选择在给定原配置后独立；原自旋仍服从真实 Ising 律。通道的有限支撑及输入邻域随流的位移扩大 $O(s+a)$，故均位于正侧。先后两步各用新的独立选择。似然无需严格正，正的原 Gibbs 条件概率已给出绝对连续性。

记密度测试的光滑反向作用为
$$
 U_h^s f(z)= f(\phi_h^s(z))\det D\phi_h^s(z),\qquad
 D_h f=\nabla\cdot(h f).
$$
在给定配置下 $X(f;\tau)$ 的条件均值是 $X(\widetilde f)$，其在 $ay$ 的系数严格等于
$$
 \widetilde f(ay)=a^{-3}\int_{\phi_h^s(Q_y)} f^{\rm cell}(u)\,du
                 = U_h^s f(ay)+O(a).
$$
其中 $f^{\rm cell}$ 在各格胞上取格心值。用 $\|f^{\rm cell}-f\|_\infty\le Ca$、流的 Jacobian 界和一次格胞平均即得；在本节的时间选择下这一阶数已足够。即使输入测试仅是对一个光滑测试的一致 $O(a)$ 近似，真实平均映射的每列和也至多 $\sup|\det D\phi_h^s|$，所以该误差两步后仍是 $O(a)$。

给定原配置，每个中心化随机增量 $X(f;\tau)-X(\widetilde f;\sigma)$ 是有界、独立、中心化的输出之和。任意固定 $p$ 下其条件 $L^p$ 范数至多 $C_p R^{3/2}/A_R=C_p\chi_R^{-1/2}$。对任意固定个紧支有界测试的乘积，单个中心化增量的条件项消失，两条及以上增量的条件误差至多 $C\chi_R^{-1}$ 乘有限个其余条件均值绝对值的乘积。原律下这些均值的固定矩有界；一次复制后的律也有该界，因为可先条件化、再对上述中心化和均值取矩。由条件 Jensen 和 Hölder，两个通道先后作用时，来自每一步的上述乘积误差在原 $L^2(P)$ 中都为 $O(\chi_R^{-1})$。此论证保持同一原测度并计入复制可能形成的同点碰撞。

按照前节定义使用两个通道的真正先后推前密度 $M_{hk}$。以 $\mathcal L_h F=\sum_i X(D_h f_i)\prod_{j\ne i}X(f_j)$ 代替 $\mathcal D_h$，由 (1) 和光滑密度拉回的 Taylor 公式得
$$
 \big\|[M_{hk}F]-[\mathcal L_h\mathcal L_k F]\big\|_\theta
          \le C\left(s+\frac{a+\chi_R^{-1}}{s^2}\right).               \tag{5}
$$
单腿项为 $D_hD_k f_i$。直接展开 $[D_h,D_k]=D_{[h,k]}$，故 (3) 对所有紧支光滑速度也成立，使用 (5) 的误差及 $\mathcal L$。原临界 $\chi_R\gtrsim R^{4/3}$ 使 $s=a^{1/3}$ 时仍有 $O(a^{1/3})$。这里没有把随机复制视作有精确逆元的群；使用的是两种有序推前之差。一般复制的密度定位在整个变形范围内，(4) 更强的交换子几何定位专用于精确置换。

## 原律的碰撞补偿与严格缺口

写 $j_h=(\rho_h-1)/s$。由原生变换的条件律可直接看出有序插入偏离普通乘积的项。在单步 $k$ 的联合实验中先取 $\sigma\sim P$，再取 $\tau\sim K_k(\sigma,\cdot)$，令
$$
 B_k u(\tau)=\mathbb E[u(\sigma)\mid\tau] .
$$
则沿实际先后推前有 $\rho_{kh}=\rho_k B_k\rho_h$，其中 $\rho_k=0$ 的集合上乘积取零。故严格有
$$
 M_{hk}=j_hj_k+C_{hk},\qquad
 C_{hk}=s^{-2}\rho_k\big(B_k\rho_h-\rho_h\big).                     \tag{6}
$$
对置换，$B_k\rho_h$ 即 $\rho_h$ 在逆置换配置上取值。对复制通道，(6) 给出需要用实际反向条件概率做的投影。两个次序中 $j_hj_k$ 完全相同，而由 (3)、(5)，$[(C_{hk}-C_{kh})F]$ 收敛到真实的括号磁向量。公式不要求把每个补偿的普通似然方差有界化。

可以选择严格非零的实例。在含正侧小内磁窗 $f\ge0$ 的开球内取 $h=e_1$ 和 $k=z_1 e_2$，向量势乘上等于一的截断后取旋度，使二者光滑、紧支、无散度且远离反射面。例如可分别取势的第三分量 $z_2$ 和 $-z_1^2/2$。此球上 $[h,k]=e_2$。取负侧非负小窗，使其与 $f$ 的相对位移在第二坐标有固定严格符号。对有非零正径向 Yukawa 部分的实际子列，径向核严格递减，故 $X(\partial_2 f)$ 与该负侧窗的极限配对非零。负侧窗的反射向量范数一致有界，故 $\liminf\|[X(\partial_2 f)]\|_\theta>0$。由 (6)，在这些尺度上
$$
 \liminf\max\{\|[C_{hk}X(f)]\|_\theta,\|[C_{kh}X(f)]\|_\theta\}>0.
$$
因此即使只问缓冲磁源的 OS 空间，也不能在两种次序中同时删去真实的密度补偿。空间分离下没有同腿项的先前论证，至此得到一个呈现碰撞位置和符号的对照。

## 重合插入的真空系数

对完全重合的确定性位移还有一个不同于单应力原方差的界。取上面的不可压缩 $h$ 在一个有缓冲的内球上等于 $e_1$，外部恒等，并把 $s$ 取为 $a\lfloor a^{-2/3}\rfloor\asymp a^{1/3}$。所有前述误差仍成立。在内球的格胞中，此时流确切平移整数个格点，匹配别无选择。比较外部的恒等与内球内这一非零刚体平移，闭截面立方体刚性依旧迫使 $cR^2$ 条旧边在推前图中缺失。在原图及推前图合并的有界度图中选出其中固定份额的互不相连双点。给定其余自旋，两个模型在这些双点的条件律各自分解；一个有 $\beta_c$ 边，一个没有，条件对数优势比相差 $4\beta_c$ 且单点场一致有界，故每对 Hellinger 亲和度至多 $1-c_{\beta_c}$。相乘并对补集用 Cauchy–Schwarz 得 $\mathbb E_P\sqrt{\rho_h}\le e^{-cR^2}$。这沿用[确定性改线的面积界](https://github.com/TheorySwampland/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/closed-collar-rewire-ward.md)，无需对变换后的键长作格点单位的一致控制。

由 $1=\mathbb E\rho_h\le(\mathbb E\sqrt{\rho_h})^{2/3}(\mathbb E\rho_h^2)^{1/3}$，真实裸乘积在真空上满足
$$
 \|[j_h^2]\|_\theta\ \ge\ |\langle[1],[j_h^2]\rangle_\theta|
 =\mathbb E_P j_h^2\ \ge\ s^{-2}(e^{cR^2}-1).
$$
与此同在一个 OS 空间，$[M_{hh}]=0$ 严格成立，因为每个概率通道对常数的反向作用都是恒等。故 (6) 中补偿的真空系数恰好是 $-\mathbb E_P j_h^2$。这给出了重合处必须减去的一个明确通道。对不同速度也有 $\mathbb E C_{hk}=\mathbb E C_{kh}=-\mathbb E j_hj_k$，所以完整减去公共真空系数后，前节带磁源的非零括号缺口原样存在。没有由未减真空的范数发散推断对称的已减真空乘积也发散。

这些估计支付的是**有序局部变换的闭 Ward 作用**。它们给出可由原模型直接计算的二次接触。将该作用实现为同一局部应力的任意张量测试及其碰撞扩张、或单独控制未补偿的 $j_hj_k$，仍需新的估计。
