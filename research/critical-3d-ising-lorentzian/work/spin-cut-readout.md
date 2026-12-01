# 严格过去的磁消息能由原切面自旋直接读出

在 $q(R)=R^{-p}\ell(R)$、$1<p<3/2$ 的 Riesz Gaussian 切向反设下，大小 $M$ 的同一菱形中有 $e^{cM^2\log M}$ 个严格过去的真实磁旋转程序。最后一枚磁旋转可早于 $t=-1$。在 $t=0$ 逐点测量原自旋的对角构型，作一次经典判别就能以 $0.99$ 以上的概率读回任一码字；在码字输入等概时可取得 $c'M^2\log M$ 的可访问信息。制备完成后，每个原态在 $D_R=RH\le C M^2\log M$ 的概率大于 $0.999$。对每个固定 $M$，接收可使用半径 $A(M)R$ 的一枚原盘，常数 $A(M)$ 与 $R$ 无关。这里没有给该半径与 $MR$ 的统一比值。有限振幅的多消息读回，与[固定倍 $MR$ 原盘的 Fisher 响应](spin-disk-fisher.md)互补。

普通的过去实磁旋转在切面上同时改变构型的幅度和相位。[跨层近光锥试验](null-mass-memory.md)使用未来检测器来读它。这里将整个正能侧的单粒子位移校准到实际时间反射的实方向，借助欧氏正源识别该位移的 coherent 向量。原自旋的测量基由模型给定，解码不需场上的另一次量子操作。

## 阈值下的实频率形状

写 $b=(3-p)/2$、$\delta=1-b$、$r=|k|$、$E=r+z$、$z>0$。取实偶非零的 $\widehat a\in C_c^\infty(\{r_0<|k|<r_1\})$，其中 $0<r_0<r_1$ 固定。取实非负非零 $g_0\in C_c^\infty((-2,-1))$，$g=g_0^{(J)}$，例如 $J=50$。令
$$
 h(\tau)=(2\pi)^{-1}\int g(s)e^{-i\tau s}\,ds,\qquad
 j(\tau)=2\mathbf1_{\{\tau<0\}}h(\tau),\qquad
 H(s)=\int j(\tau)e^{i\tau s}\,d\tau .
$$
有 $h(-\tau)=\overline{h(\tau)}$，故 $\Re H=g$；在 $s$ 不在 $g$ 的支撑时，$\Im H(s)=-\pi^{-1}\int g(v)/(s-v)\,dv$。后一式也可在半线积分中先添 $e^{\epsilon\tau}$ 得到。特别地，对 $s\ge0$，$H(s)$ 纯虚且不为零：做 $J$ 次分部积分，所得除固定符号与常数外为 $\int g_0(v)/(s-v)^{J+1}\,dv>0$。在两端远离该支撑时，$H$ 及其固定阶导数有 $C_j(1+|s|)^{-J-1}$ 上盖。在 $\tau=0$ 还有 $|h(\tau)|\le C|\tau|^J$，因 $g$ 的前 $J$ 个矩均为零。

先用理想半无限过去控制。尺度 $L$ 和中心 $x$ 的磁形状在空间 Fourier 上取
$$
 L^{\delta/2-1}e^{-ikx}\widehat a(k)
       \big[j(t/L)e^{-itr}+\overline{j(t/L)}e^{itr}\big] .
$$
方括号为实数，且关于 $k$ 为偶；所以各个时刻都只需真实磁源。所得原 Riesz 单粒子向量为
$$
 u_{L,x}(E,k)=L^{\delta/2}e^{-ikx}\widehat a(k)
                 [H(Lz)+\overline{H(-L(2r+z))}].                   \tag{1}
$$
对 $2Lr_0>2$，两个 $H$ 的自变量均在 $g$ 的支撑外。设 $K v(E,k)=\overline{v(E,-k)}$ 是欧氏时间反射给的实结构，则理想 coherent 位移 $\alpha_{L,x}=i u_{L,x}$ **精确满足** $K\alpha_{L,x}=\alpha_{L,x}$。此处 $i$ 来自真实磁旋转 $e^{i\phi(u)}$。

取稀疏横向格 $d\mathbb Z^2$ 在半径 $M/8$ 的中心，几何尺度 $B^\ell$ 满足 $M^{1/4}\le L\le M^{3/4}$。标号数 $N\asymp M^2\log M$。$\alpha_i$ 的 Gram 有统一 Riesz 上下界，$\sqrt E\alpha_i$ 的 Gram 有统一上界。为见此，令 $s=Lz$，在单标号方差中反共振项退去，极限为正常数乘
$$
                \int|\widehat a(k)|^2(2r)^{-b}d^2k\,
                          \int_0^\infty s^{-b}|H(s)|^2 ds>0 .
$$
对 $L\le L'$，不同标号的普通及带能量内积均由 $C(1+|x-x'|)^{-4}(L/L')^{\delta/2}$ 上盖。证明与[几何质量层的 Gram 估计](null-mass-memory.md#对数个质量层的正交计量)相同：较大尺度的因子至少给 $(1+L'z)^{-J-1}$，反共振项关于 $k$ 的至多四阶导数可用 $r\ge r_0$ 及 $H^{(j)}(s)=O(|s|^{-J-1-j})$ 支付；最后的加强幂直接微分支撑外的 Cauchy 核并用 $J$ 次分部积分即可。带权 $E=r+z$ 只多一阶频率。空间频带光滑紧支撑，故可分部积分四次。取 $B,d$ 为足够大的固定常数，非对角和小于正对角的一半。每个 $k$ 的尺度族也有可积的一致 Bessel 上盖。

## 有限菱形中的真控制

将理想磁源光滑截在 $-M/8\le t\le-1$，可在 $[-M/9,-2]$ 保持原值。丢弃近零部分在单磁 Hilbert 范数中至多 $C L^{\delta/2}(2/L)^{J+1}$，来自 $h$ 的零点；远时尾至多 $C_A L^{\delta/2}(M/(9L))^{-A}$，来自 $h$ 的 Schwartz 尾。单个锐层的空间振幅仍由 $a$ 的 Fourier 模控制。把时变空间形状写成
$$
 2(\Re j(t/L))\cos(t\sqrt{-\Delta})a
       +2(\Im j(t/L))\frac{\sin(t\sqrt{-\Delta})}{\sqrt{-\Delta}}a_1,
             \qquad a_1=\sqrt{-\Delta}\,a .
$$
两枚初始形状均为实 Schwartz 函数。在半径 $M^{1/4}$ 光滑截取 $a,a_1$ 后，截尾的 $L^1$ 和 $L^2$ 误差均快于 $M$ 的任意负幂。锐时 Hilbert 范数平方为常数乘 $\int |\widehat v(k)|^2 |k|^{1-2b}d^2k$，受 $C(\|v\|_1^2+\|v\|_2^2)$ 上盖。两个波动算子的乘子上界分别为 $1$ 与 $|t|$。故截取总误差亦快于任意预定负幂。二维真实波动方程的有限传播使最终形状位于中心的 $M^{1/4}+|t|$ 邻域，全部真实门都在所述大小 $M$ 的菱形中。

最后对紧时间积分作有限 Riemann 采样。对每个 $M$ 可选精度使每个模板再误差小于 $M^{-8}$。这是 Hilbert 值连续函数的积分；锐时连续性来自 $2b>1$ 与光滑空间形状。在上述选定 $J,L$ 的范围内，所有截断总误差亦为 $O(M^{-8})$，例如 $L^{\delta/2-J-1}\le M^{-(J+1-\delta/2)/4}$，远端取 $A$ 足够大。于是任一码字 $\varepsilon\in\{\pm1\}^N$ 的实际有限模板合成位移同理想 $\alpha_\varepsilon=\sum_i\varepsilon_i\alpha_i$ 的范数差为 $O(NM^{-8})=o(1)$。对有限 $M$ 和每个采样时刻，只在指定空间盘上做 $e^{itD_R}e^{i\lambda X_{h_t,R}}e^{-itD_R}$，所有码元按时间先后合并。实际归一场态在 Gaussian 极限中除总体相位外是相应的 coherent 向量。两个 coherent 纯态的迹距受位移范数差控制。

## 原切面的正向量

令 $e(v)=e^{-\|v\|^2/2}\operatorname{Exp}(v)$ 为归一的 Fock coherent 向量。对每个 $Kv=v$ 和任意给定精度，存在**非负真实切面构型函数** $G_R(\sigma_\Pi)\ge0$，归一后同 $e(v)$ 的谱和 Gram 识别可精确到这份误差。具体取任意有限实线性欧氏磁源 $Y=\sum_j X_{h_j}(t_j)$，$t_j>0$，其一粒子切面向量 $v_Y=\sum_j e^{-t_j E}\widehat h_j(k)$。这批 $v_Y$ 在 $K$ 的实不动空间稠密：若正交于它们，对任意空间测试及所有正有理时间作 Laplace 变换即得零，再由各 $k$ 纤维的 Laplace 唯一性推出原向量为零。空间测试可用实紧光滑函数，必要时将 $K$ 共轭的两半合并。

取不可调整测量基的原构型上真正的正函数
$$
 G_R(\sigma_\Pi)=E\!\left[\min(e^{Y_R},K_0)\,\middle|\,\sigma_\Pi\right]
$$
并按 $L^2(\mu_\Pi)$ 归一，$K_0<\infty$ 是依所要精度选定的截断。由真实最近邻格子的切面条件独立，两个此类函数的内积恰是两侧相应欧氏有界插入的期望。限于 Gaussian 反设，固定 $Y,K_0$ 的 Gram 趋于相应的 Gaussian OS Gram；与先前的有界实时间磁程序的混合 Gram 也收敛。可先把有限个欧氏磁变量的有界函数在 $L^2$ 逼近为分离有界函数的有限和，再用[正转移识别的共同核心](local-lorentz-phase-space.md#真幺正制备读出和能量)。在极限 Gaussian 测度中 $e^Y$ 有有限二矩，故可取充分大的固定 $K_0$。Gaussian OS 内积给未截 $e^Y$ 的切面向量为 $e^{\operatorname{Var}(Y)/2}\operatorname{Exp}(v_Y)$，可由两侧 Gaussian 指数的期望直接核对。先选 $v_Y$ 近于 $v$，再选 $K_0$，即得所述正近似。近似可以单独依每个码字而定。它们用于制定零时刻的经典判别区，实际发送的仍是严格过去的幺正程序。

在 $\{\pm1\}^N$ 取最小 Hamming 距离 $N/4$、小固定正码率的二元线性码 $\mathcal C$；还可取任意两位无偏独立。由 Riesz 下盖，不同理想 coherent 向量有
$$
             |\langle e(\alpha_\varepsilon),e(\alpha_{\varepsilon'})
                        \rangle|\le e^{-c_1N}\qquad(\varepsilon\ne\varepsilon').
$$
取 $|\mathcal C|\le e^{c_1 N/4}$。固定 $M$，分别取上面的非负近似，使每个理想正向量的误差小于 $e^{-2c_1N}$。继而取足够大的真实 $R$，得归一正函数 $G_{\varepsilon,R}$，其两两 Hellinger 亲合度 $\int G_{\varepsilon,R}G_{\varepsilon',R}\,d\mu_\Pi$ 在整个有限码本中均至多 $2e^{-c_1N}$。另一方面，每个**实际磁幺正**产生的归一场态到该码字正函数，在允许总体相位后的 $L^2$ 距离至多 $O(NM^{-8})+o_R(1)+O(e^{-c_1N})$，由它们与同一理想态的混合 Gram 得出。

以零时刻原构型 $\sigma$ 输入经典译码，输出使 $G_{\varepsilon,R}(\sigma)$ 最大的码字，平局固定规则裁决。若构型服从密度 $G_{\varepsilon,R}^2$，判错概率至多
$$
 \sum_{\varepsilon'\ne\varepsilon}
     \int_{\{G_{\varepsilon',R}\ge G_{\varepsilon,R}\}}
                          G_{\varepsilon,R}^2\,d\mu_\Pi
 \ \le\ \sum_{\varepsilon'\ne\varepsilon}
                      \int G_{\varepsilon,R}G_{\varepsilon',R}\,d\mu_\Pi=o(1).
$$
实际波函数与正函数的向量距离上界了两种原自旋测量律的总变差，故同一纯经典判别可读真实发送的全部码字。可将该接收器局限到宏观半径 $A(M)$。对固定码本的全部正近似，设欧氏磁源的横向支撑包括于宏观半径 $a(M)$ 的盘。$y\mapsto\min(e^y,K_0)$ 的 Lipschitz 常数为 $K_0$，各个归一化的非零范数沿真实子列收敛。因此[对有限盘的真实条件协方差界](local-magnetic-shear.md#只看有限盘造成的条件协方差)将每个正近似在 $D=\{|x|_\infty\le AR\}$ 的投影损失平方上盖为 $C(M)q(\lfloor2(A-a(M))R\rfloor)/q(R)$，其中 $C(M)<\infty$ 对该码本所有成员通用，$A>a(M)+1$。先在固定 $M$ 取 $A(M)$ 足够大，使其极限小于 $e^{-4c_1N}$。用非负、归一的 $P_DG_{\varepsilon,R}$ 作新的判别函数，全部内积余量和译码保证保留。理想态平均总能量由带权 Gram 上盖为 $C N$，模板和码字的范数逼近则把固定高概率的硬能窗传至格上。任意所定小错误率都可通过增大能窗常数实现。[原能窗的有界连续截止](local-lorentz-phase-space.md#真幺正制备读出和能量)

同一批码字若只读预定宏观时间零层上的磁化测试和它们的有界函数，Gaussian 单粒子纤维每个 $k$ 秩至多一。尺度 Bessel 估计和每个模板 $O(M^{-8})$ 的误差给投影后的平均粒子数至多 $CM^2$。因至多占用 $N$ 个模式，单宏观层的 Holevo 信息至多 $CM^2[1+\log\log M]$，相对完整码字信息的比例趋零。[整磁层的熵估计](null-mass-memory.md#少数磁层所漏的质量方向) 这项后果把缺失的有限幅度信息定位在原构型本身。要据此排除 Gaussian 分支，仍要用真实临界自旋定量约束这种宏观磁读数以外的条件信息，或在已识别的宏观观测中找回超过该上界的信息。
