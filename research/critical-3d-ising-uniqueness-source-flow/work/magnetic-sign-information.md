# 用一枚磁源符号的辨别率比较两个实际宽度的压力

在原三维最近邻临界自由态中，取 $Q=[0,1)^3$，$m=\lfloor R\rfloor$，$M=m^3$，$d_R=M b(1/R)$，将 $M$ 个格点分别对应到 $Q$ 的等体积胞。对实 $h\in L^2(Q)$ 用胞平均 $\bar h_i$ 加磁源，令
$$
 X_R^Q(h)=b(1/R)\sum_i\bar h_i\sigma_i,\qquad
 p_R(h)=\log E e^{X_R^Q(h)},\qquad
 F_R(h)=\|\nabla p_R(h)\|_{L^2(Q)}^2 .
$$
对固定光滑紧支窗，这与题目用 $i/R$ 取值的场之差在均方中趋零。选 $1\le n\le M$，$\lambda_R=n/d_R^2$。以等概率选一个符号 $S=\pm1$，在真实磁源 $S h$ 下抽取 $n$ 个不同的均匀位置 $I$，看见位置及自旋。以自然对数定义
$$
                 J_{R,n}(h)=\frac{2}{\lambda_R}\,
                           \mathsf I(S;I,\sigma_I).
$$
位置本身与 $S$ 独立。写 $\chi_R=\sum_{|z|_\infty\le R}G(z)$，$B_R=\sum_{|z|_\infty\le R}G(z)^2$。对于任何 $H<\infty$ 和所有充分大的**实宽**，有
$$
   \sup_{h\ge0,\,\|h\|_2\le H}
       |J_{R,n}(h)- F_R(h)|
             \ \le\ C_H\big(\lambda_R+B_R/\chi_R\big).                 \tag{1}
$$
其中 $B_R/\chi_R\to0$ 对原模型无条件成立。源甚至可随格距在胞上变化。$n$ 可以选一，也可在任意 $n=o(d_R^2)$ 的预算下测量。若该宽度的相关检出阈值 $n_c=\sqrt{M/B_R}$ 远小于 $d_R^2$，也允许 $n/n_c\to\infty$。

对两实宽 $R,T$ 分别取预算，令 $\epsilon$ 为 $J_{R,n_R},J_{T,n_T}$ 在非负 $2H$ 球上的差的上确界，再加两宽的 $\lambda+B/\chi$。则存在与两宽无关的常数 $C_H,c_H>0$ 使
$$
             \sup_{\|f\|_2\le H}|p_R(f)-p_T(f)|
                         \le C_H \epsilon^{c_H}\quad(0<\epsilon\le1). \tag{2}
$$
左边允许有正有负的源。取任意一种 $\lambda_R\to0$ 的预算规则。对**同一个固定观察立方**中可数稠密非负源的 $J_{R,n_R}(h)$，各自沿全实宽有极限，当且仅当题目的全实格距磁化场律唯一。这个定性版本只要求每个源分别收敛。(1)–(2) 还给出同时观测一族源时两宽压力差的定量精度。

## 钉住其它读数后的单自旋信息

先在有限自由宿主，把 $S$ 作为与第 $i$ 个物理点以 $b(1/R)\bar h_i$ 相接的辅助自旋。因 $h\ge0$ 而为铁磁图。两号下真实原格配分相等，故其边缘恰是指定的等概率混合。记 $g_i=E[\sigma_i\mid S=+]=E[S\sigma_i]\ge0$。固定 $I$，令 $P_\pm^I$ 为其条件实验，$\bar P^I$ 为等权混合，$A_I=\sum_{i\in I}g_i^2$，$T_I=\sum_{i\in I}g_i s_i$。有限图的[任意钉扎二元信息界 (2)](sparse-pairwise-reconstruction.md)应用于这张带辅助自旋的图，按观测次序作互信息链式分解，给
$$
          \mathsf I_I:=\mathsf I(S;\sigma_I\mid I)
                 \le\sum_{i\in I}\iota(g_i),\quad
 \iota(g)=\tfrac12[(1+g)\log(1+g)+(1-g)\log(1-g)] .
$$
此式逐张位置图成立。辅助自旋的边允许很不均匀；Ding–Song–Sun 所需条件只是铁磁。宿主扩大后对固定 $R$ 传到无限自由态。[Ding–Song–Sun，推论 1.3](https://arxiv.org/abs/2107.09243)

在 $\bar P^I$ 上以 $e^{sT_I}/(2\cosh T_I)$ 预测 $S=s$。其比真实后验多出的平均对数损失为
$$
 \mathcal E_I=\mathsf I_I-E[ST_I]+E_{\bar P^I}\log\cosh T_I\ge0 .
$$
准确有 $E[ST_I]=A_I$。混合下的偶数二点等于正场 $h$ 下的二点，由任意背景协方差上界，有 $E_{\bar P^I}s_i s_j\le G(i-j)+g_i g_j$。独立公平符号比较可有发散的总熵，这里只将磁源符号的后验用于损失。利用 $\log\cosh t\le t^2/2$、$0\le\iota(g)-g^2/2\le Cg^4$，得到
$$
 |\mathsf I_I-A_I/2|+\mathcal E_I\le C\left\{\sum_{i\in I}g_i^4+
        \sum_{i\ne j\in I}g_i g_j[G(i-j)+g_i g_j]\right\}.            \tag{3}
$$
对两号使用同一位置图。实际上代理律 $\widetilde P_\pm^I=(1\pm\tanh T_I)\bar P^I$ 都已归一，因为整体翻号反转 $T_I$。将联合分布按 $S$ 或按自旋分解并利用翻号，有
$$
                  D(P_+^I\Vert\widetilde P_+^I)
                = D(P_-^I\Vert\widetilde P_-^I)=\mathcal E_I .
$$
因此仅保留 $T_I$ 并在给定 $T_I$ 后以 $\bar P^I$ 重抽的两号误差，也由 (3) 控制。

原模型的零场胞协方差积分核为 $d_R^2G(i-j)$，记其算子为 $K_R$。MMS、固定倍径比较和 $M b(1/R)^2\chi_R\asymp1$ 给 $\|K_R\|_{\rm op}\le C_Q$。沿外场插值，Ding–Song–Sun 给 $d_R g_i\le (K_R h)(u)$ 于第 $i$ 胞。于是 $\sum_i g_i^2\le C H^2 M/d_R^2$。在单点卷积上作 Cauchy–Schwarz 又得
$$
                \max_i g_i \le b(1/R)\sqrt{M B_R}\,H
                              \le C H\sqrt{B_R/\chi_R}.
$$
$B_R/\chi_R\to0$，因为 $\chi_R\to\infty$ 且 $G(z)\to0$。在 (3) 取选点期望，同一站支付 $\theta=n/M$，不同两站至多支付 $\theta^2$。原格二点矩阵行和至多 $C\chi_R$，故交叉求和中含 $G$ 的项至多 $C\theta^2\chi_R\sum_i g_i^2\le C_H\lambda_R^2$，含四个 $g$ 的不同站项也至多 $C_H\lambda_R^2$。单站四次项至多 $C_H\lambda_R B_R/\chi_R$。另一方面，$E_I A_I=\lambda_R F_R(h)$，因 $\nabla p_R(h)$ 在每胞恰为 $d_R g_i$。这证明 (1)。

## 由梯度长度恢复带号压力

先设两个宽度的 $F_R-F_T$ 在非负 $2H$ 球上绝对值至多 $e$。对实 $f=f_+-f_-$、$\|f\|_2\le H$，考虑
$$
         z\longmapsto (F_R-F_T)(f_+ + z f_-).
$$
在复坐标把梯度长度的平方延拓为双线性内积。此函数在 $[-1,1]$ 的一个共同复邻域解析且绝对值统一有界。确实，对各宽度及固定 $L$ 有 $\sup_{\|h\|_2\le L} E e^{X_R^Q(h)}\le e^{C L^2}$，用逐点 Wick 上盖于 $|h|$ 和 $K_R$ 的算子界即可。实轴上的配分至少为一；在有界实源附近，$|Ee^{X(u)}(e^{iX(v)}-1)|\le C_L\|v\|_2$，由 Cauchy–Schwarz 及二矩界得出。故在固定窄条中分母远离零，且 $\|E[e^{X(u+iv)}X(\cdot)]\|_{(L^2)^*}\le C_L$。这些界一并控制所需解析延拓。

在 $0\le z\le1$ 源非负，故函数至多 $e$。由调和测度的双常数不等式，在 $z=-1$ 至多 $C_H e^{\alpha_H}$，其中 $\alpha_H>0$ 与 $f,R,T$ 无关。可在略包含 $[-1,1]$ 的固定窄矩形中挖去 $[1/4,3/4]$，用该内边界从 $-1$ 看到的正调和测度作 $\alpha_H$，对对数模应用最大值原理。于是已得到整个实 $H$ 球的梯度平方差上盖，记其为 $E$。

置 $U=p_R+p_T$，从任意 $f_0$ 沿 $\dot f_t=-\nabla U(f_t)$。两个压力均凸、非负，在零处取零。实 Hessian 在任意背景场上的算子范数以 $C_Q$ 上盖，因为截断二点逐项介于零和 $K_R$ 之间，允许对任意带号测试取绝对值。故此流全时存在。凸性给 $\frac12\partial_t\|f_t\|_2^2=-\langle f_t,\nabla U(f_t)\rangle\le-U(f_t)$，且 $U(f_t)$ 递减。因而 $\|f_t\|\le H$、$U(f_t)\le H^2/(2t)$。另一方面，
$$
       \partial_t(p_R-p_T)(f_t)=-(F_R-F_T)(f_t).
$$
故 $|(p_R-p_T)(f_0)|\le tE+H^2/(2t)$。优化 $t$，结合 (1) 证得 (2)。

定性识别可直接用于切线，不需正源整个球上的一致收敛。对固定平滑非负 $h$，沿任一原场收敛列，$\nabla p_R(h)$ 在 $Q$ 强收敛至倾斜切线的均值密度。具体地，把 $h$ 取为紧支于开立方内，平移格点等价于平移整个源；两平移源沿直线插值的单点响应差，由 DSS 至多 $b(1/R)\chi_{CR}$ 乘以源权的 $L^\infty$ 差。因此 $d_Rg_i$ 有统一上界及 $C_h(|u-v|+R^{-1})$ 的连续模。对任意平滑测试 $f$ 的积分由 $E[X_R^Q(f)e^{X_R^Q(h)}]/Ee^{X_R^Q(h)}$ 识别，各宽度的共同指数矩给极限。故 $F_R(h)$ 沿该列趋于切线压力的梯度平方。Lipschitz 梯度和 $L^2$ 解析性对切线仍成立，由前段统一界及有限阶磁矩传递即可。

若所列 $J$ 对非负稠密源有极限，每两条切线的 $F$ 就在正锥上一致，再按上面的解析延拓与梯度流得到整个立方的 $p$ 相同。指数矩确定局部场。精确伸缩流把任意两条切线的倍率 $L>1$ 伸缩像仍送至切线集，于是两原场在 $LQ$ 上按各自伸缩分母归一后也同律。$Q\subset LQ$ 内取一枚共同的非零正方差测试即校准两个分母。这样的局部测试存在，由平移不变、非零场及正二点可知。因此两场在每个 $LQ$ 上同律；平移不变性让这些比较覆盖任意有限测试组。反方向由唯一性、上段的梯度收敛与 (1) 得到。这里仍需证明原格符号信息本身是否跨所有晚宽收敛。

## 多份真实构形的最优总预算

固定一枚紧支于 $Q$ 内的非负光滑 $h$。当 $n\to\infty$、$\lambda_R\to0$、$k_R\lambda_R\to t\in(0,\infty)$，对同一未知 $S$ 取 $k_R$ 份相互独立的真实构形，全部读取**同一**均匀冻结的 $n$ 个位置。沿 $X_{1/R}\Rightarrow X$，置 $A=\|\nabla p_X(h)\|_2^2$。这整个二元实验在 Le Cam 距离下，依位置概率趋于仅观测
$$
                         Y\mid S=\pm1\sim N(\pm tA,tA).
$$
$A=0$ 表示相同的退化观测。最优总变差趋于 $2\Phi(\sqrt{tA})-1$，每个方向的相对熵趋于 $2tA$。整个观测只用合计 $\sim t d_R^2$ 个符号；每份构形内的短对平方质量可以发散。

对固定光滑 $h$ 有 $\max_i g_i\le C_h/d_R$，从而 (3) 的期望误差改为 $C_h(\lambda_R^2+\lambda_R/d_R^2)$。$A_I/\lambda_R\to A$ 依取点概率，因 $d_R g_i$ 一致有界、有限总体抽样均值方差为 $O_h(1/n)$，且 $F_R(h)\to A$。令 $V_I=A_I+\sum_{i\ne j\in I}g_i g_j G(i-j)$，同样有 $V_I/\lambda_R\to A$。在任一号的真实态下，$E_\pm T_I=\pm A_I$，方差夹于 $\sum_i g_i^2(1-g_i^2)$ 与 $V_I$（由 FKG 及 DSS）。其中心化矩母函数至多 $e^{u^2 V_I/2}$，因沿任一额外实剂量 $uT_I$ 的带场方差仍受 $V_I$ 上盖。于是 $k_R$ 份独立 $T_I$ 的和在两号下有上述正态位移极限；$A>0$ 时由次高斯尾验证三角阵 Lindeberg 条件，$A=0$ 时直接用二矩。

两号的代理律与真律在 $k_R$ 份构形上的相对熵误差由 (3) 至多为 $k_R\mathcal E_I=o_P(1)$。代理实验的对数似然比准确为 $2\sum T_I$，故该和充分。以负号代理律为基准，似然依律趋于 $e^{2Y}$，其负号高斯极限均值为一，与各有限实验的似然均值相等。遂有一阶一致可积性；将实数读数按弱收敛耦合，再在两方向按基准条件律重抽，即给有限二元实验的 Le Cam 收敛。

为传递相对熵，在一份真构形中记 $\ell=\log(dP_+^I/dP_-^I)$、$\eta=E[S\mid s_I]=\tanh(\ell/2)$。每步揭示时，两号的条件 Bernoulli 参数差至多 $C_h/d_R$，且参数远离零与一，来自[混合钉值下的原查询界](spin-query-budget.md)。故单步对数比的中心化鞅增量振幅为 $C_h/d_R$，单步漂移的绝对值为 $C_h/d_R^2$。两号下均有 $E|\ell|^4=O_h(\lambda_R^2)$ 于 $\lambda_R\le1$，逐步用有界增量估计即可。翻号对称性给两向熵相等，且等于 $E_{\bar P^I}[\eta\ell]=4 E_{\bar P^I}\iota(\eta)+O_h(\lambda_R^2)=4\mathsf I_I+O_h(\lambda_R^2)$，其中标量误差由 $C|\ell|^4$ 支配。合用 (3) 再乘 $k_R$，得到双向相对熵极限。特别地，仅比较这一固定总预算下的最优两号辨别率，对同一立方的可数非负磁源已有前述完整尺度识别力。
