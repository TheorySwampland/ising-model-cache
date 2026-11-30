# 全部高斯观测幅度的独立门槛

2026-11-30，作者推导。设 $n$ 为[原体探针](../input/problem.md)支撑内的格点数，$w_i=a_i/(G_ca)_i$。在严格记录上令 $t_*=n^{1/4}/\sqrt{\sum_i w_i^2}\asymp\chi_R/n^{1/4}$。对任意 $t=o(t_*)$，具有真实自旋协方差的高斯输入所产生的**整个绝对值阵列**，与各坐标独立且保有相同折叠高斯边际的阵列，在总变差中趋近。只用原物理自旋的幅度也与之趋近。达到 $t\asymp t_*$ 时，不交近邻键上的两个平方读数就能检出高斯幅度之间的相依性。强度远大于 $t_*$ 时，两种幅度阵列的总变差趋于一。

## 移动平均与随机方差

先作一个不要求平移不变的有限维估计。设 $g$ 为中心高斯向量，相关矩阵为 $G$，$G_{ii}=1$；$N_i$ 为独立于它的标准高斯。观察 $|N_i+\sqrt{s_i}g_i|$，其中 $s_i\ge0$。相同一维边际的独立对照是各自独立的 $|N(0,1+s_i)|$。定义

$$
 r_i=\frac{s_i}{1+s_i},\qquad
 \Delta=\sum_{i,j}r_i^2r_j^2G_{ij}^4 .
$$

两种全阵列律满足绝对常数界

$$
 d_{\rm TV}\!\left(\mathcal L\big((|N_i+\sqrt{s_i}g_i|)_i\big),
                 \bigotimes_i |N(0,1+s_i)|\right)
                     \le C\min(1,\sqrt{\Delta}).                         \tag{1}
$$

右侧包括对角，仅用于上界。各坐标的独立公平符号都可补回，取绝对值又能恢复原数据，故可以在补符号的阵列上比较。在给定 $g$ 后，补号的第 $i$ 个坐标为 $f_\mu=\frac12(N(\mu,1)+N(-\mu,1))$，$\mu=\sqrt{s_i}g_i$，各坐标独立。相同条件方差的中心高斯 $q_\mu=N(0,1+\mu^2)$ 满足

$$
                         H(f_\mu\mid q_\mu)\le C\mu^8 .                  \tag{2}
$$

对 $|\mu|\le1$，相对熵恰为 $\tfrac12\log(1+\mu^2)-\mu^2+E_{f_\mu}\log\cosh(\mu z)$。用 $\log\cosh x=x^2/2-x^4/12+x^6/45+O(x^8)$ 及前六次高斯混合矩，其二、四、六阶系数全部消失。余项对实 $x$ 受到 $C|x|^8$ 控制。对 $|\mu|\ge1$，直接用混合的凸性给 $\tfrac12\log(1+\mu^2)\le C\mu^8$。于是将各坐标改为 $q_\mu$ 的全部总变差代价至多 $C(\sum_i s_i^4)^{1/2}$，由独立相对熵相加、平均与 Pinsker 得出。当 $\Delta$ 充分小时，因 $r_i^4\le\Delta$ 有 $s_i\le2r_i$，故这项代价至多 $C\sqrt\Delta$。

## 一份潜在高斯场的截断

将各坐标除以 $\sqrt{1+s_i}$。现在只需比较独立标准高斯与一个随机方差的混合；后者给定 $g$ 的条件方差为 $1+d_i$，$d_i=r_i(g_i^2-1)$。令

$$
 B(g)=G^{1/2}\operatorname{diag}\big(r_i^2(g_i^2-1)\big)G^{1/2}.
$$

有 $E\sum d_i^4=C\sum r_i^4\le C\Delta$，并且

$$
 E\|B(g)\|_{\rm HS}^2
  =\sum_{i,j}r_i^2r_j^2G_{ij}^2
                 E[(g_i^2-1)(g_j^2-1)]=2\Delta .                       \tag{3}
$$

只保留事件 $A=\{\sum d_i^4\le1/16,\ \|B(g)\|_{\rm HS}\le1/4\}$。由 (3)，丢失的概率至多 $C\Delta$。记 $P_A$ 为此条件下的随机方差混合，$\gamma$ 为独立标准高斯。对两份独立潜在场 $g,g'$，补号后高斯密度乘积的积分可逐坐标计算，

$$
 1+\chi^2(P_A\mid\gamma)
   =P(A)^{-2}E\!\left[
         \mathbf1_A\mathbf1_{A'}\prod_i(1-d_i d'_i)^{-1/2}\right].      \tag{4}
$$

在两个截断事件上，$\max_i |d_id'_i|\le1/4$ 且 $\sum_i d_i^2{d'_i}^2\le1/16$。故乘积至多
$\exp(\sum_i d_id'_i/2)(1+C\sum_i d_i^2{d'_i}^2)$。给定第一份 $g\in A$，第二份写为 $g'=G^{1/2}\xi$，则 $\sum d_i d'_i=\xi^{\mathsf T}B(g)\xi-\operatorname{tr}B(g)$。可放弃第二份的截断，因为上述上界非负。一半此中心二次型的指数矩为

$$
 M(g)=\exp\!\left\{\tfrac12\sum_j[-\lambda_j-\log(1-\lambda_j)]\right\}
             \le 1+C\|B(g)\|_{\rm HS}^2,\qquad \lambda_j\in{\rm spec}\,B(g).
$$

相应归一化指数倾斜下，第二份 $g'$ 为中心高斯，协方差为 $G^{1/2}(I-B(g))^{-1}G^{1/2}\preceq2G$。所以每个 $E_{\rm tilt}({d'_i}^2)\le C r_i^2$。给定第一份场的乘积积分因此至多 $1+C\|B(g)\|_{\rm HS}^2+C\sum_i d_i^2r_i^2$。再平均，$E\sum_i d_i^2r_i^2=2\sum_i r_i^4\le2\Delta$，(4) 给 $\chi^2(P_A\mid\gamma)\le C\Delta$。去除截断的总变差代价为 $P(A^c)$，加上 (2) 即得 (1)。即使原来未截断的二阶似然矩发散，(3)–(4) 所用的单份潜在场截断仍有效。

## 三维强度

取 $s_i=tw_i$。严格记录上 $w_i\le C/\chi_R$，且原探针一个有 $cn$ 格点的正平台有 $w_i\ge c/\chi_R$。经典三维红外界给 $G_c(x)\le C/(1+|x|)$，故 $\sum_xG_c(x)^4<\infty$。因此

$$
             \Delta\le C n(t/\chi_R)^4,\qquad
             d_{\rm TV}\le C\min\{1,(t/t_*)^2\}.                       \tag{5}
$$

给定任意一份原物理自旋，$|N_i+\sqrt{s_i}\sigma_i|$ 的条件分布只依赖 $s_i$，各坐标独立。由 (2) 的确定 $\mu=\sqrt{s_i}$ 版本，其产品律与独立折叠高斯阵列的总变差也至多 $C(\sum s_i^4)^{1/2}$。于是对 $t=o(t_*)$，全部真实幅度与匹配协方差的全部高斯幅度之间也无固定总变差。此结论只使用原二点及奇偶结构，无需假设原 Binder 趋零。[校准权与平台界](vertical-response.md) · [三维二点红外界](https://arxiv.org/abs/2404.05700)

## 近邻键可测的相依性

为分辨高斯阵列本身的空间依赖，从正平台内选 $m\asymp n$ 条不共端点的最近邻键，记为 $\mathcal E$。各格点读数以其相同的边际标准差 $\sqrt{1+s_i}$ 归一后记 $Z_i$。取只依赖幅度的统计量

$$
 T_R=\frac1{\sqrt m}\sum_{ij\in\mathcal E}(Z_i^2-1)(Z_j^2-1).
$$

在独立折叠高斯阵列及原物理幅度的产品律下，$ET_R=0$、$\operatorname{Var}T_R\le C$。在匹配高斯阵列下，记 $\rho=\min(1,t/\chi_R)$，$R_{ij}=\sqrt{r_i r_j}G_c(i,j)$ 对 $i\ne j$，则

$$
 E_{\rm G}T_R=\frac2{\sqrt m}\sum_{ij\in\mathcal E} R_{ij}^2
       \asymp\sqrt n\,\rho^2,\qquad
                   \operatorname{Var}_{\rm G}T_R\le C(1+\rho^4 R).      \tag{6}
$$

均值下界用的是固定最近邻二点严格为正。为证方差，对每条键把平方乘积分成四次 Wick 多项式、$4R_{ij}:Z_iZ_j:$ 及常数 $2R_{ij}^2$。对不同键 $e,f$，四次项的协方差需要四个跨键配对，至多 $C\rho^4(1+{\rm dist}(e,f))^{-4}$。二次项需两个跨键配对且已有两个键内因子，至多 $C\rho^4(1+{\rm dist}(e,f))^{-2}$。单键自身的方差有绝对上界。在三维平台求和即得 (6)。

当 $t/t_*$ 介于两个严格正常数之间，两种阵列的期望差有一致正下界，且两边的二阶矩一致有界。由 $|E_P T-E_Q T|^2\le2d_{\rm TV}(P,Q)(E_P T^2+E_Q T^2)$，总变差因此有固定正下界。若 $t/t_*\to\infty$，在均值的一半处判定，由 (6) 两边误判概率都趋零，因为相对方差至多 $C[(n\rho^4)^{-1}+R/n]$。这一测量对独立折叠高斯边际同样有效，检出的是匹配高斯输入造成的近邻相依性。与只测单点四次矩的幅度试验合并，$t_*$ 是这些完整幅度阵列在严格记录上的检测门槛。它仍是增长强度，无法直接给三维原 Binder 一个固定下界。
