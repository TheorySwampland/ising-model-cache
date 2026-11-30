# 若原场高斯，极稀疏且标有位置的重叠符号必须恢复整个宏观重叠探针

在精确临界无限自由态中取 $q_x=\sigma_x^1\sigma_x^2$。选非负非零光滑紧支撑 $f$，以 $\pi_R(z)=\int_{z/R+[0,1/R)^3} f/\int f$ 为抽点概率。记 $h=h_R$，$Y=\sum_z\pi_R(z)q_z/h$。从 $\pi_R$ 独立有放回抽取 $n$ 枚位置，记录位置及各自的同一份 $q$ 符号，记记录为 $\mathcal L_n$。位置选择独立于自旋。

假设 $p_*<3/2$，沿相应严格记录的一条无界子列，原磁化场为高斯。对**每个固定** $\theta>0$，

$$
  E\operatorname{Var}(Y\mid\mathcal L_{\lfloor\theta/h^2\rfloor})\longrightarrow0. \tag{1}
$$

因而甚至存在 $n_R h_R^2\to0$ 的采样数，使这项均方误差趋零。这个结论要求非线性地使用格点位置：对任意已知位置，最佳线性预测能解释的方差至多 $C n_R h_R^2$；若隐去位置，连任意非线性预测所能解释的方差也趋零。$Y$ 本身在这些尺度的方差有正下界。这里的必要条件比给定完整重叠图预测磁化响应更强。

## 任一递增磁化响应的有限尺度界

取 $q$ 的任一平方可积递增函数 $m(q)$，$V_m=\operatorname{Var}m>0$。写 $d=-2\operatorname{Cov}(m(q),m(-q))\ge0$，$A_j=E\operatorname{Cov}(m,Y\mid\mathcal L_j)$。原重叠律翻转对称，任意固定符号条件下满足 FKG 格条件，故 $A_j\ge0$。揭示下一个位置不改变条件律，揭示其符号时两个条件均值同向变动；全协方差公式给 $A_{j+1}\le A_j$。对任意整数 $n\ge1$，

$$
      \frac{h^2}{4}\sum_{j=0}^{n-1} A_j^2\le\sqrt{2V_m d},
      \qquad d\ \ge\ \frac{(nh^2)^2 A_{n-1}^4}{32V_m}. \tag{2}
$$

先固定位置次序。依次用独立均匀数 $U_j$ 按上方阈值产生下一个符号，其条件正概率 $p_j$ 随已有符号增加。先前记过的位置直接取已有值。$F=E[m\mid\mathcal L_n]$ 是这些均匀数的递增函数，$E[-m(-q)\mid\mathcal L_n]=-F(1-U)$。条件 FKG 与全协方差给 $\operatorname{Cov}(F,-F(1-U))\le d/2$。这一步只需固定有限个位置；无限重叠律及其域内响应可由[临界条件自由核](infinite-overlap-domain.md)取得。

把各 $U_j$ 编为独立公平二进位。设 $W_1$ 为 $F$ 所有一阶 Walsh 系数的平方和。对每个比特独立保留相关系数 $0\le t\le1$ 的重抽，$F$ 与镜像递增函数的噪声协方差随 $t$ 增大：逐个坐标增加保留概率，变化为该坐标两个同向增量的乘积的非负平均。镜像翻转全部比特，所以一阶项为 $tW_1$，其余项总绝对值至多 $t^2V_m$。可先对有限位取条件期望，再以 $L^2$ 收敛。选择 $t=W_1/(2V_m)$，即得 $W_1\le\sqrt{2V_m d}$。

尤其可只取每个均匀数的最高位 $b_j\in\{-1,1\}$。令 $\Delta_j$ 表示给定既有前缀，将新符号从负换正导致 $m$ 的条件均值增加量。在 $0<p_j<1$ 时，最高位系数为 $a_j=E[\min(p_j,1-p_j)\Delta_j]$；确定性坐标作零。它至少为 $E[\operatorname{Cov}(m,q_{z_j}\mid\text{前缀})]/2$，因为后者的协方差为 $2p_j(1-p_j)\Delta_j$。再平均独立的位置，得到 $E_{\rm pos} a_j\ge h A_{j-1}/2$。由 $\sum a_j^2\le W_1$ 和 Jensen 得 (2)。这一步将处于不同符号历史上的平均响应配在一起，保留了全局翻转的对称性。

特别地，可取两张分离时间切片的域二点 $m=m^+_{gh}$。此时 $d$ 恰为原四个探针 $g,g,h,h$ 的 Wick 缺口，[一阶重叠协方差](disagreement-slice-deficit.md)给 $A_0\ge c$。若抽 $\theta/h^2$ 枚带位置的符号后，条件协方差仍保有固定份额，(2) 已直接给原模型尺度无关的四点下界。

## 从单个响应推进到均方恢复

取固定 $\epsilon>0$，令 $m_\epsilon(q)=E[\int f U_\epsilon^2\mid q]$，$U$ 是两原副本的正交和，$V$ 是相应的差。域内 GKS 给 $m_\epsilon$ 递增。给定 $q$ 时两域独立，$d_\epsilon=-2\operatorname{Cov}(\int f U_\epsilon^2,\int f V_\epsilon^2)$。在原高斯假设下，固定 $\epsilon$ 时 $d_\epsilon\to0$：抹平后的 $U,V$ 收敛到独立高斯场，固定阶矩可传递。$V_{m_\epsilon}$ 在固定 $\epsilon$ 时一致有界，故由 (2)，$n=\lfloor\theta/h^2\rfloor$ 时 $A_n^\epsilon\to0$。若某尺度该响应为常数，$A_n^\epsilon=0$ 直接成立。

另一方面，[实际重叠的平滑乘积估计](overlap-square-screen.md)给

$$
 \big\|Y-c_R[m_\epsilon(q)-m_\epsilon(-q)]\big\|_2
    \le C_f(\epsilon+R^{-1})^{(3-2p')/2},
 \qquad c_R=(2\lambda_R^2h\int f)^{-1}\asymp1 .
$$

全局翻转使 $E\operatorname{Cov}(m_\epsilon(-q),Y\mid\mathcal L_n)=-A_n^\epsilon$。由于 $\|Y\|_2$ 有一致上界，条件 Cauchy–Schwarz 得 $E\operatorname{Var}(Y\mid\mathcal L_n)\le 2c_R A_n^\epsilon+C'_f(\epsilon+R^{-1})^{(3-2p')/2}$。先取场极限、再去平滑即证 (1)。对 $\theta\downarrow0$ 作对角选择得所述更稀疏的序列。

## 所需信息在位置和符号的联合非线性关系中

对每个固定采样点 $x$，严格记录的平方包络给 $|\operatorname{Cov}(Y,q_x)|\le Ch$。任意一组不同点上的重叠协方差矩阵有一致谱下界 $cI$。确实，给定第二份原自旋及第一份在奇子格的所有自旋，第一份在偶子格条件独立，每点方差至少为 $\operatorname{sech}^2(6\beta_c)$；交换奇偶子格再取平均即可。于是任意已知位置样本上，最佳线性回归所获方差至多 $Cnh^2$，重复点可丢去。

若只给符号不报位置，给定 $q$ 时各符号独立，均值为 $hY$。其联合律相对独立公平符号的条件相对熵至多 $nh^2Y^2$，由单坐标的相对熵不超过其卡方散度得到。因此符号与 $Y$ 的互信息至多 $Cnh^2$。当此量趋零，Pinsker 不等式先对有界截断给可解释方差趋零，再用 $Y$ 一致的四阶矩撤截断。该矩界由两独立原副本的偶矩 Wick 上界及严格记录的平方核圈积分得到。对全部信息均保留时，目前仍缺非线性均方恢复的不可能性估计。稀疏采样可以恢复某些临界 Ising 观测量已有研究，此处的计数阈值和反推方向来自原四点缺口。[Galicza–Pete](https://arxiv.org/abs/2406.09232)
