# 四枚固定强度磁盘的真实双交换子

在原三维临界零场无限自由态的四个独立副本上，沿用四阶 Hadamard 矩阵的四个不同列，$Q_i(t)=\frac12\sum_\ell H_{\ell i}X_i^{(\ell)}(t)$。对实时间形状 $f_i$ 定义
$$
 U_i(\lambda_i)=\int_{\mathbb R}f_i(t)\sin(\lambda_i Q_i(t))\,dt,\qquad
 {\cal A}_R(\boldsymbol\lambda)
    =\omega\big([U_1(\lambda_1),U_2(\lambda_2)]
                     [U_3(\lambda_3),U_4(\lambda_4)]\big).           \tag{1}
$$
每枚探针自伴，范数至多 $\|f_i\|_1$，可给每个固定探针除以这个常数。不同列的二点及交换子均值在原态精确为零，故 (1) 已是连通真空读数。在匹配任意原二点的 Gaussian 模型中，不同列的场独立且彼此对易，(1) 恒为零。[四列的自旋对称与同号热读数](finite-strength-four-disk.md)

有四枚横向互不相交的固定磁盘、四个固定实 Schwartz 时间形状，使沿无界 SQ 尺度有如下实际读数。预定正比例 $c_i>0$，令 $\lambda_i=c_i\lambda$。对 Lebesgue 几乎每个固定 $\lambda>0$，各有无界子列使
$$
 \begin{array}{ll}
 |{\cal A}_R(\boldsymbol\lambda)|\ge \exp[-R^{120/649+\epsilon}]
      &\text{对每个预定 }\epsilon>0\text{ 可选择实验},\\
 |{\cal A}_R(\boldsymbol\lambda)|\ge \exp[-R^{o(1)}]
      &\text{若轴向对数幂指数存在，或其下极限为 }1\text{ 或 }3/2,\\
 |{\cal A}_R(\boldsymbol\lambda)|\ge \exp[-C_\lambda(\log R)^C]
      &\text{若 }q(R)=R^{-p}\ell(R),\quad 1\le p<3/2,\quad
                                  \ell\text{ 正慢变}.
 \end{array}                                                       \tag{2}
$$
第一项的小幅幂余量吸收依赖固定强度的常数。空间和时间形状可先于这组满测度 $\lambda$ 固定。定量实验的四个**空间**支撑分离，固定后的时间脉冲有尾。下面另给一项对每个非高斯 SQ 切向的固定紧时间判据，可要求两条臂处处类空分开。原模型的正常数下界尚待证明。

## 零强度处的四阶系数

以 $A_i=\int f_i(t)X_i(t)\,dt$ 记单份线性磁包，$[A,B]_0=[A,B]-\omega([A,B])1$。不同副本严格对易；矩阵任意两列的乘积和为零，四列逐行乘积全为一。因此
$$
 \partial_{\lambda_1}\partial_{\lambda_2}\partial_{\lambda_3}
       \partial_{\lambda_4}{\cal A}_R(0)
      =\tfrac14\omega([A_1,A_2]_0[A_3,A_4]_0).                    \tag{3}
$$
共同强度曲线的四次 Taylor 系数是 (3) 乘 $\prod_i c_i$，较低次全部为零。四盘同号热下界通过已建立的真实线性真空双交换子传入 (3)。以下只用同一四列，从这笔非零系数传到非零强度。[线性真空双交换子及原热输入](subpower-vacuum-commutator.md) · [正则分支的磁包与实际平移](inverse-logarithmic-vacuum-commutator.md)

## 临时实时间形状的复强度界

在一枚 SQ 尺度取 $D=R\sum_{\ell=1}^4 H^{(\ell)}$。零时各个 $Y=Q_i(0)$ 是乘法算符。原切片的偶矩上盖在平移后仍给 $P(|Y|>u)\le C e^{-c u^2}$；有限支撑格系数的绝对和给 $\|Y\|\le C R^{3/4}$。固定 $1<\alpha<4/3$。设临时实核满足
$$
 \operatorname{supp}f_i\subset[-w,w],\qquad
 \|f_i\|_1\le M,\qquad
 |\widehat f_i(E)|\le M\exp[-c(|E|/B)^{1/\alpha}],
                  \quad M,B\ge2,\quad B=R^{o(1)}.                 \tag{4}
$$
对任意预定复多圆盘 $|z_i|\le d$，有
$$
 \log\big(2+\sup|{\cal A}_R(\boldsymbol z)|\big)
       \le C_{d,\alpha}\{1+\log M+[(1+w)B]^{1/(2-\alpha)}\}.       \tag{5}
$$
固定 $R$ 的有界单盘使其本身整。取零层向量 $\xi\in L^4$、$|\tau|\le w$，令 $\xi'=e^{-i\tau D}\widehat f(D)\xi$。为估 $\mathbf1_{\{|Y|>L\}}\xi'$，置 $K=\min(c_0 L^2/(1+w),c_1R)$，$K\ge1$ 时令 $n=\lfloor R/K\rfloor$、$S=e^{-nD/R}$。这是四份原零层 Markov 收缩的乘积。以 $x=e^{-nE/R}$ 为变量，在固定区间 $[e^{-3},1]$ 稍大的共同复邻域内，
$$
     e^{-i\tau E}\widehat f(E)=\int f(s)x^{\,i(\tau-s)R/n}\,ds
$$
取实轴上的对数分支，其模至多 $M e^{C(1+w)K}$。在 $[e^{-3},1]$ 作 $J=\lceil c_2 L^2\rceil$ 阶 Chebyshev 逼近，误差 $CM e^{C(1+w)K-cJ}$；普通幂系数绝对和至多 $M e^{CJ+C(1+w)K}$。再乘一个 $C_0J$ 阶二项尾多项式 $\sum_{k\ge N p}{N\choose k}x^k(1-x)^{N-k}$，其中 $e^{-3}<p<e^{-2}$，$N=\lceil C_0J\rceil$。在 $x\le e^{-3}$ 此门指数小，在 $x\ge e^{-2}$ 它与一的差指数小，$C_0$ 取到足以支付多项式向 $x=0$ 的增长。在两者之间原 $\widehat f(E)$ 已有 $M e^{-c(K/B)^{1/\alpha}}$ 尾。于是标量多项式的全谱一致误差至多 $CM[e^{-cJ}+e^{-c(K/B)^{1/\alpha}}]$，绝对系数和至多 $M e^{C'J}$。先取 $c_2$ 小，再取 $c_0$ 更小以使 $(1+w)K\ll J$。

将多项式作用于 $\xi$ 时，各次 $S^j$ 的 $L^4$ 算子范数至多一。由 $\|\mathbf1_{\{|Y|>L\}}v\|_2\le C e^{-cL^2}\|v\|_4$，选取的 $c_2$ 使普通幂系数的增长可吸收。标量逼近误差按 $L^2$ 算子范数支付。$K<1$ 时用 $\|\xi'\|_2\le M\|\xi\|_2$。调节常数，合为
$$
 \|\mathbf1_{\{|Y|>L\}}\xi'\|_2
 \le CM\|\xi\|_4\big[
 e^{-c L^2}+ e^{-c(L^2/[(1+w)B])^{1/\alpha}}
                           +e^{-c(R/B)^{1/\alpha}}\big].            \tag{6}
$$
实际 $\xi=\sin(z_j Q_j(0))\Omega$ 在 $|z_j|\le d$ 的零层 $L^4$ 范数由次高斯尾控制。以 (6) 作层积分估 $\|e^{d|Y|}\xi'\|_2$。前两项用 $\sup_{L\ge0}(C_d L-c[L^2/((1+w)B)]^{1/\alpha})\le C_{d,\alpha}[(1+w)B]^{1/(2-\alpha)}$，其余可积尾和多项式因子可吸收。末项只积到 $C R^{3/4}$，因 $\alpha<4/3$、$B=R^{o(1)}$，乘 $e^{C_d R^{3/4}}$ 后仍趋零。故一份双插入 $\int f_i(\tau)e^{i\tau D}\sin(z_iY)e^{-i\tau D}\widehat f_j(D)\sin(z_j Q_j)\Omega\,d\tau$ 的范数至多 $CM^2\exp(C_{d,\alpha}[(1+w)B]^{1/(2-\alpha)})$。左侧伴随用 $\bar z$ 也有此界。四种相乘次序都是两份双插入的内积，得到 (5)。零层 Markov 转移和正谱可先在有限自由截面读取，随后在固定尺度耗尽。[原尖层磁矩](sharp-time-trace.md) · [平滑实时间插入](smooth-pulse-transfer.md)

## 先在真实格移上固定四个空间盘

给出 (3) 所用的临时实核及其共同空间位置。记 $g=120/649$。由[近根实际接通下界](local-mass-backbone-charge.md)与[指定四端的真实换标](prescribed-magnetic-worldline.md)，任取小 $\eta>0$，无界 SQ 上指定近四盘的接通率满足 $\rho_R\ge R^{-g-\eta}$。在[无条件线性证明 (2)](subpower-vacuum-commutator.md#远磁盘所付的同一磁腿)，把时间移动、截窗与远盘半径分别选为整数近似的 $T=R^{g+2\eta}$、$w=R^{g+3\eta}$、$W=R^{g+4\eta}$，规定 $g+4\eta<1/2$。在这一证明的 $n$ 阶热差分中，任意固定 $n$ 的非零移动项相对于原项至多 $C_n[1+\log(1/\rho_R)]^2/(T\rho_R)=o(1)$。共同远腿有原热证明中的 $R^{-C}$ 下界。第一槽的截尾至多 $C_{j,m,n}w^m(T/w)^n$；可先指定有限组幂次精度，再选足够大的固定 $n$。所有近盘时间支撑为 $O(w)$，远盘距离 $W\gg w$ 且 $W<R^{1/2}$；同一真实旁观者换序的精度足以保留 $R^{-C}$。这样从有限个候选近盘对中选一份并固定子列，得 $v_R=i[A,B]_0\Omega$ 的真偶谱。令 $m_R=\langle v_R,e^{-RH}v_R\rangle$、$M_R^0=\max(1,\|v_R\|^2)$，则 $m_R\ge R^{-C}$、$M_R^0\le R^C$。在对数指数及端点分支，原证明已给 $w,M_R^0,m_R^{-1}\le R^{o(1)}$；在正慢变分支三者均至多 $(\log R)^C$。[线性真空双交换子的三个尺度预算](subpower-vacuum-commutator.md) · [真实偶能带的截尾](inverse-logarithmic-vacuum-commutator.md#真偶能带及四枚互不重合的磁盘)

原热频带和紧时间窗中的截断均可取阶 $\alpha\in(1,4/3)$ 的 Gevrey 函数。第一槽未截的核是 $n!T^n/[2\pi\prod_{k=0}^n(s+kT+it)]$，$s>0$ 固定；亦可由正能指数热权直接估第 $j$ 阶导数至多 $C_n C^{j+1}j!$。其余槽的逆 Fourier 来自一个 $O(K_*)$ 紧能带和其上的 $e^{CK_*}$ 有界乘子。乘以紧时间窗、作实虚分解、作有界平移后，逐槽有 $\|f^{(j)}\|_1\le M(CB)^j(j!)^\alpha$，$B\le C(1+K_*)$；取最优分部积分阶得 (4)。其中 $K_*=C\log R$ 在无条件情形够用，正慢变时可用 $C\log\log R$。$M$ 的增长阶依次至多 $R^C,R^{o(1)},(\log R)^C$。更小的 Gevrey 阶在原换序中只加强原格角频尾。这里 $\alpha$、$\eta$ 与各常数均先于尺度固定。

下一个空间选择避免在 $\sin$ 内对不同位置求线性组合。以 $P_1$ 为原格单轴平移角，$D_0=RH$。取固定小 $c_*>0$ 使两生成元 $Q_\pm=(D_0\pm c_*RP_1)/2\ge0$。定义 $H_R(z_+,z_-)=\langle v_R,e^{i z_+Q_++i z_-Q_-}v_R\rangle$。取固定有界实矩形 $J$，使对应的 $(t,b)=((z_++z_-)/2,c_*(z_+-z_-)/2)$ 保证原两盘与平移后两盘的横向间隔有正余量。对两个上半平面分别由 $i$ 出发，以 Poisson 不等式作用于 $\log|H_R|$，利用 $H_R(i,i)=m_R$，有
$$
 \int_J\log\frac{2M_R^0}{|H_R(x,y)|}\,dx\,dy
             \le C_J\log\frac{2M_R^0}{m_R}.                         \tag{7}
$$
固定较小的内矩形，Chebyshev 不等式给出面积有正下界的好集，其上 $|H_R|\ge d_R$，$d_R$ 的倒数依次至多 $R^C,R^{o(1)},(\log R)^C$。如需可将已用于制备向量的终能截尾精度再提高到 $o(d_R)$，先提高能带 $K_*$ 常数和所需精度的固定 $n$，原证明中 $m_R$ 和 $M_R^0$ 的幂不变。对 $D_0\le K_*$ 的系数，每阶 $\partial_b^j$ 至多 $M_R^0(CK_*)^j$。用任一 $b$ 邻近的 $l$ 个格移在等距节点上作 Lagrange 插值，复函数的余项模至多 $C_l M_R^0(CK_*/R)^l$。取固定大 $l$ 使此为 $o(d_R)$。故每个好点附近 $l$ 个真实相邻格移中至少一个仍保住 $c_l d_R$，时间 $t$ 不动。给格点配长度 $1/R$ 的格胞；按时间逐层计数，每个好格胞只须补上至多 $2l+1$ 个邻胞以覆盖原好集。由余量可在原有界盒内得到一份面积有统一正下界的集合，其上 $H_R$ 在真实格移 $\lfloor bR\rfloor$ 有同阶下界。对这些有限面积集合的指标取反向 Fatou，得到一组固定 $(t,b)$，沿无界子列用 $\lfloor bR\rfloor$ 仍成立。远移使用的格层定义成原盘的这一个真实平移；它逼近同一个固定宏观磁盘。因而 (3) 现有四个确定空间盘，只让时间核和尺度变化。记相应单份线性读数模为 $a_R$；以上给出 $a_R^{-1}$ 各分支的同阶上盖。

## 固定强度与时间形状

先沿预定射线记 $F_R(z)={\cal A}_R(c_1z,\ldots,c_4z)$、$G_R(z)=F_R(z)/z^4$，则 $|G_R(0)|=(\prod_i c_i)a_R/4$。置
$$
 L_R=2+\log M+\log(2+a_R^{-1})+[(1+w)B]^{1/(2-\alpha)} .
$$
(5) 和较大圆盘上的最大模原理给 $\log(2+\sup |G_R|)\le C L_R$。对正实轴内任意紧区间 $I$，选取一个内部含 $I$、左端大于零的稍长闭区间，从以零为中心的较大圆盘挖去它。由零出发的调和测度在 $I$ 上相对于长度有固定正下盖，可由平坦边界的 Poisson 核正性及紧性得到。对 $\log|G_R|$ 应用次调和不等式，把补集的上界用 (5) 支付。实轴上 $|F_R|\le4\prod_i\|f_i\|_1$，故有
$$
  \int_I \log\frac{2+4\prod_i\|f_i\|_1}{|F_R(\lambda)|}\,d\lambda
                            \le C_I L_R .                            \tag{8}
$$
四个独立正强度也有此式的实盒版本。改取 $G_R(\boldsymbol z)={\cal A}_R(\boldsymbol z)/\prod_i z_i$；每个强度为零时该字消失，除后在坐标超平面上仍解析且 $|G_R(0)|=a_R/4$。依次应用四个裂盘的调和测度；$C L_R-\log|G_R|$ 非负，故可从所得乘积测度积分只留下指定实盒。实盒上的四因子有固定上下界。将 (8) 除以 $L_R$ 再用 Fatou，在任一给定子列上，几乎每个固定正实强度（或四强度）都有进一步无界子列，使临时 (1) 至少 $e^{-C_{\boldsymbol\lambda}L_R}$。

固定好空间盘后，真正的 (1) 对四个时间核分别线性。取稀子列 $R_j$，准许把 $L_{R_j}$ 增到 $\max(L_{R_j},j)$，使其各分支仍满足下文的幂上盖。在每一槽作级数
$$
       f_i=\sum_{j\ge1}2^{-j} e^{-2L_{R_j}}\xi_{i,j} f_{i,j},
                       \qquad \xi_{i,j}\sim{\rm Unif}[-1,1]
$$
且所有系数独立。由 (4) 的 Fourier 一范数矩和时间支撑，任一固定 Schwartz 半范数至多 $C_{k,m}M(1+w)^{m+1}B^{k+1}$。故四个级数在 Schwartz 空间收敛。尺度 $R_j$ 的相应复读数关于四个 $\xi_{i,j}$ 多仿射，其最高次系数是 $F_{R_j}(\boldsymbol\lambda)(2^{-j}e^{-2L_{R_j}})^4$；脉冲积分在 $\sin$ 外面，故此处确可逐槽取系数。条件于其余全部随机数后，最高系数模为 $b>0$ 的四元多仿射多项式满足 $P(|P|\le ub)\le C u^{1/4}$。可先旋到该系数的实方向，再逐变量用实一次多项式区间估计，归纳时对末变量斜率按 $u^{3/4}b$ 分开。取 $u=(j+1)^{-12}$ 并用 Borel–Cantelli。再对强度作 Fubini，可对任一预定射线与整个四维正象限同时选同一组确定的实时间形状，使在相应满测度强度上的无界子列，最终幅度仍至少 $e^{-C_{\boldsymbol\lambda}L_{R_j}}$。对所有强度只需可数紧盒覆盖。[真实测量逐槽线性的小球估计](fixed-pulse-subpower.md)

无条件情形 $L_R\le C_\eta[R^{g+3\eta}\log R]^{1/(2-\alpha)}+C_\eta\log R$，先令 $\alpha>1$ 足够接近一，再令 $\eta$ 足够小，使 $(g+3\eta)/(2-\alpha)<g+\epsilon$。其余分支依次有 $L_R\le R^{o(1)}$ 和 $L_R\le C(\log R)^C$。这证明 (2)，并使相同三个下界也对四维 Lebesgue 几乎每个独立正强度向量成立。各分支均可先把固定时间形状按其一范数归一；只改变与尺度无关的前因子。

## 非高斯切向上的紧时间判据

在任一具有 SQ 尖时迹且场律收敛的子列，[线性真空判据](vacuum-double-commutator-detection.md)在场律非高斯时给四枚实紧光滑波包，空间盘互不相交、两臂之间处处严格类空，且 (3) 的极限非零。保留这些窗口的正余量，可在任意所需有限组时间半范数中，用同一预定阶 $1<\alpha<4/3$ 的实紧 Gevrey 核逼近各时间核，例如先在时间内部作小幅紧缩，再卷以紧 Gevrey 近似恒等；平滑壳估计保证原非零四阶系数仍在。此时 (4) 的 $B,w,M$ 都为固定常数。于是 (5) 对每个紧复多圆盘一致，给 (1) 的整函数正规族。

每个固定实强度的原格有序字都收敛到切向上相应的真空字。理由是 SQ 各个有限欧氏层的尖时磁化联合矩有共同次高斯预算且收敛，从而其联合律收敛；多个副本取独立乘积。实时间重建可把 $\exp(itD)$ 在 $x=e^{-D}\ge\varepsilon$ 上用一致有界的多项式逼近，余部的谱质量随后撤去。整数热矩识别每个先前得到的有界插入向量的谱，极限 $e^{-D_\Phi}$ 在 $x=0$ 无本征投影，逐项可迭代。最后用紧时间积分的支配收敛。该理由只用尖时矩决定性及实际极限能量的自伴性。[切向混合矩的识别](sharp-time-trace.md#固定阶混合矩) · [有界磁字的逐次实时间重建](bounded-magnetic-echo.md#gaussian-切向与固定的非零强度)

正规族的所有极限在实强度域相同，由各变量的一维唯一性便是同一整函数 $\mathcal A_\Phi$。Cauchy 系数公式与原格的 (3) 给 $(\mathcal A_\Phi/\prod_i z_i)(0)\ne0$。因此存在 $\lambda_*>0$，四个强度在 $0<\lambda_i<\lambda_*$ 内均可各自任意指定，同一组紧波包的原格实际 (1) 都趋于非零。在任一正比例射线上，域外的例外强度也至多离散。反过来，任一 Gaussian 切向的不同列在所有实时间彼此对易，故同一 (1) 恒为零。这里两臂之间的严格类空间隔继承自线性判据；两枚同臂磁盘的整个时窗可与其光锥相交。要在预定严格类时臂内保住此读数，或无条件使 (2) 达到正常数，仍需新的原格下界。
