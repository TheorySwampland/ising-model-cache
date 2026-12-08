# 从一份临界构形同时读取全实尺度的源压力

取原临界自由态的一份无限自旋构形。对每个二幂段 $2^j\le r\le2^{j+1}$，只用直径 $O_f(2^j H_j)$ 内的原自旋，其中确定数列 $H_j/\log(j+2)\to\infty$。可从这些原读数同时估计题面归一化 $b_r=b(1/r)$ 及任意固定实光滑紧支源的压力 $P_r(f)=\log E\exp X_{1/r}(f)$。有同一组不使用原态期望的估计量，使几乎必然
$$
 \sup_{2^j\le r\le2^{j+1}}
 \left(\left|\widehat b_r/b_r-1\right|
                +|\widehat P_r(f)-P_r(f)|\right)\longrightarrow0 .          \tag{1}
$$
每个预定的可数测试表可共用概率一事件。因而在一次实验里，以仅比 $\log\log r$ 任意缓慢多出的直径倍率，能恢复全实格距的压力聚点与任意两列宽度的实际响应差。包括正源有理锥时，这些读数识别题面的整份场律。这里要控制的是宽度趋于无穷的整条样本路径。

## 两副本差的精确磁源比较

任意有限铁磁 Ising 图允许任意实外场及固定边界。设实函数 $F$ 在只翻一个自旋 $x$ 时的振幅至多 $2c_x$，$c_x\ge0$，置 $Z=\sum_x c_x\sigma_x$。取同一 Gibbs 律的两份独立复制 $\sigma,\sigma'$。对任意实凸函数 $\Psi$，
$$
 E\Psi(F(\sigma)-F(\sigma'))\le E\Psi(Z(\sigma)-Z(\sigma')).              \tag{2}
$$
确实，先固定 $\sigma_x\sigma'_x$ 及所有两份相同处的自旋。在不同处，两份自旋彼此相反，外场及连到相同处的键在总能量里精确抵消。不同处第一份条件自旋是诱导子图上的零场 Ising 态，键强为 $2J$。在此子图取 Edwards–Sokal 簇给出独立公平的簇符号 $\epsilon_D$。给定其余上述资料及簇图，$F(\sigma)-F(\sigma')$ 对所有簇符号一齐翻转为奇函数，其条件均值为零；改一簇符号的振幅至多 $4c(D)$，$c(D)=\sum_{x\in D}c_x$。按任一次序揭示独立符号，Doob 鞅增量为两等概率的相反数，绝对值最多 $2c(D)$。对凸函数，从最后一步向前用端点凸组合，每次以幅度恰为 $2c(D)$ 的独立公平增量上盖，最终得到 $\sum_D 2c(D)\epsilon_D$ 的条件凸序上盖。这正是同一条件下的 $Z(\sigma)-Z(\sigma')$。固定边界可视作确定外场。上述分簇仅需对有限诱导子图使用。

特别地，$\operatorname{Var}_h F\le \operatorname{Var}_h Z$。另记 $G_0$ 为未加外场的自由图二点矩阵，以 Jensen 作对称化、再沿两个方向插入 $tc$，有
$$
 \log E_h e^{t(F-E_h F)}
 \le \log E_h e^{tZ}+\log E_h e^{-tZ}
 \le t^2 c^\top G_0 c .                                                   \tag{3}
$$
末步由 Ding–Song–Sun 任意混合外场协方差上盖沿插入路径积分两次，$c$ 各坐标非负。由此两侧偏离 $a$ 的概率至多 $2\exp[-a^2/(4c^\top G_0c)]$。在原格先对固定有限支撑于有限自由图证明，再耗尽取所需无限态。取线性 $F=Z$ 时 (2) 与方差界取等。[Ding–Song–Sun，推论 1.3](https://arxiv.org/abs/2107.09243)

## 一段实宽的共同空间平均

置 $R=2^j$，取边长可比 $H_j$ 的整数指标立方，在每个 $z=R k$ 处放置一枚测试窗，共 $N\asymp H_j^3$ 枚。写
$$
 S_{r,z}(f)=\sum_x f((x-z)/r)\sigma_x,\qquad U_{r,z}(f)=b_r S_{r,z}(f),
 \qquad \langle V_z\rangle_z=N^{-1}\sum_zV_z .
$$
$U_{r,z}$ 暂用于证明；采样器实际使用 $S_{r,z}$。在 $R\le r\le2R$，若 $\Phi$ 为实 $D$-Lipschitz 函数，则 (3) 对 $F=\langle\Phi(U_{r,z}(f))\rangle_z$ 的零场方差参数给
$$
 c^\top G_0c\le C_f D^2\frac{\chi_{C_f R(H_j+1)}}{H_j^3\chi_R}
                         \le C_f' D^2/H_j .                               \tag{4}
$$
各站权由 $D b_r N^{-1}\sum_z |f((x-z)/r)|$ 上盖。由于中心间距 $R$，站上只相交有界数目的窗。窗方差归一 $b_r^2\asymp1/(R^3\chi_R)$，再以直径 $C_f R(H_j+1)$ 的盒行和控制每点的其它站，即得第一式。第二式用原格滑动界 $\chi_S/\chi_R\le C(S/R)^2$。[二点行和与跨宽界 (2)](scale-averaged-fourth-response.md) 平移不变性保证被估的均值总是同一条原场的 $E\Phi(U_{r,0}(f))$。

设 $u_j=\sqrt{\log(j+2)/H_j}+1/(j+1)$。在对数宽度段均分为 $j+1$ 段，对各网点用 (4)。以足够大的 $C_fD u_j$ 作阈值，即使对所有这些网点取并集，错误概率仍按 $j$ 可求和。网点间还需支付数据的连续变化。以 $t=\log r$ 微分，有 $|\partial_t^k b_r|\le C_k b_r$（$k=1,2$），因参考窗及其前两尺度导数的未归一方差均为 $O(b_r^{-2})$，微分 $b_r^{-2}$ 后用 Cauchy–Schwarz。于是
$$
 \left\langle\sup_{R\le r\le2R}
 (|U_{r,z}(f)|+|\partial_t U_{r,z}(f)|)\right\rangle_z=O_f(1)
                                                                            \tag{5}
$$
几乎必然对充分大 $j$ 成立。均值用初值和对 $|\partial_t U|+|\partial_t^2 U|$ 的有限长度积分上盖，其一致二矩由同一窗行和取得。左侧作为符号函数，每站的半振幅由 $C_f b_R N^{-1}\sum_z1_{\{|x-z|\le C_f R\}}$ 上盖；上确界仍保留这个坐标振幅。因此超过其均值一的概率为 $O(e^{-c_f H_j})$，可求和。网点间由 (5) 及对应期望界付 $O_f(D/(j+1))$。对每个固定 $f$ 及每个每段预选的一枚 Lipschitz 函数（常数 $D_j$ 可增长），由此得均匀的估计误差 $O_f(D_j u_j)$。任何固定有限数量的此类族可同时用。

## 从原读数校准截断

用 $\psi$ 的原场定义 $A_r=\langle |S_{r,z}(\psi)|\rangle_z$。真实的 $m_r=E|U_{r,0}(\psi)|$ 在正的常数与一之间，由单位方差和 Wick 四矩上盖即可。于是 $\hat a_r=(b_r A_r)^{-1}$ 与 $a_r=1/m_r$ 的差一致为 $O(u_j)$，两者最终都在固定正紧区间，且 $a_r$ 对 $\log r$ 一致 Lipschitz，由 (5) 的期望形式得到。取 $T_j=u_j^{-1/3}$，$M_j=\tfrac14\log(1/u_j)$，仅用 $u_j<1$ 的充分晚宽度。令
$$
 C_r=\left\langle\min\{(S_{r,z}(\psi)/A_r)^2,T_j^2\}\right\rangle_z,
 \qquad \widehat b_r=(A_r\sqrt{C_r})^{-1}.
$$
分母为零时作任意约定，以上估计使这种情形几乎必然最终不发生。截断平方的 Lipschitz 常数为 $2T_j$。先对确定的 $a_rU_{r,z}(\psi)$ 用 (4)–(5)，因 $a_r$ 的有界性及尺度 Lipschitz 性，仍给 $O(T_j u_j)$ 的空间平均误差。用 $\hat a_r$ 替换 $a_r$ 再付 $2T_j|\hat a_r-a_r|\langle|U_{r,z}(\psi)|\rangle_z=O(T_j u_j)$。单位方差正源的次高斯尾使截断后期望与 $a_r^2$ 相差 $O((1+T_j^2)e^{-cT_j^2})$。所以 $\widehat b_r/b_r=\hat a_r/\sqrt{C_r}=1+O(u_j^{2/3})$。

实际压力读数取
$$
 \widehat P_r(f)=\log\left\langle
    \exp\big(\max\{-M_j,\min(M_j,\widehat b_r S_{r,z}(f))\}\big)
                                      \right\rangle_z .
$$
截断指数的 Lipschitz 常数 $e^{M_j}=u_j^{-1/4}$。在确定的 $b_r$ 下先作空间平均再插入估计的归一，(4)–(5) 使两步总均值误差为 $O_f(u_j^{5/12})$。固定实源的 $\pm U_{r,0}(f)$ 有统一的次高斯界，可由 (3) 取绝对权包络；故指数截断的期望误差为 $O_f(e^{-c_f M_j^2})$。最后真实配分函数比至少为一，取对数保持误差，证明 (1)。由 (1) 可直接以经验压力比较任意两条趋晚的原宽列；真正的确定性压力差是否趋零仍需原模型的尺度选择。

## 只取一个中心的许多尺度

还有一类检验在各半径都只用同一指定点作为窗中心。给两枚实际切线 $\mu,\nu$，取 $r_j\downarrow0$ 且 $r_{j+1}\le r_j/2$，令 $s_j=\max_{\omega=\mu,\nu}(E_\omega X(\psi(\cdot/r_j))^2)^{1/2}$。取任一有限组固定光滑紧支窗 $f_1,\ldots,f_k$，以 $D_j$ 表示两律在向量 $(X(f_i(\cdot/r_j))/s_j)_{i=1}^k$ 上的有界 Lipschitz 距离（函数模与 Lipschitz 常数均限一）。若 $\sum_j D_j^2=\infty$，则**光是这些同心读数**就使两律点芽奇异。对任意有限指标段，可把两类错误之和控制在 $2\exp[-c_f\sum_j D_j^2]$。

为证选各层的 $1$-Lipschitz 检验 $\Phi_j$，使均值之差同号且至少为 $D_j/2$。对两律分别在原格做 (3) 并沿实现子列取极限。$F=\sum_jD_j\Phi_j$ 的绝对权包络为相应尺度正窗的带权和；用同一尺度正包络按自身参考窗标准差归一，其任意两宽的协方差至多 $C2^{-|j-i|/2}$。[同一原态的跨尺度二点 (2)](scale-averaged-fourth-response.md) 由 $s_j$ 定义，在两律中 (3) 的指数参数均至多 $C\sum D_j^2$。两均值之差至少为 $\tfrac12\sum D_j^2$，阈值取中点即得错误界（常数可放宽）。散度无穷时取依次外移的有限指标段，使错误可求和；几乎最终正确的事件只依赖该点任意小球内的指定读数。检验允许每一层的单独差都趋零。

在原格二幂尺度上，同一论证也使从 $m$ 起连续 $N$ 层的任意预定统一 Lipschitz 读数平均，以 $2e^{-c_f\epsilon^2 N}$ 的错误概率接近其原态平均至 $\epsilon$。对于每个固定 $\epsilon>0$，对所有 $N\ge L_m$ 及 $m$ 作并集，当 $L_m/\log(m+2)\to\infty$ 时这些误差可求和。一份真实构形因此几乎必然同时恢复任意这样的长区间上的压力形状有界测试平均。

## 局部区分两枚放大的切线

对 $\mu\ne\nu$，比较 $T_\lambda\mu$ 与 $T_\lambda\nu$ 在任一半径 $\ell$ 的球中所见场。此时
$$
  1-d_{\rm TV}((T_\lambda\mu)|_{B_\ell},(T_\lambda\nu)|_{B_\ell})
               \le C_{\mu,\nu} e^{-c_{\mu,\nu}\lambda\ell}
                 \quad(\lambda\ell\ge1).
$$
为消掉伸缩的不同归一，在球内以间距 $O_f(1/\lambda)$ 取中心。把每份场的一枚 $1/\lambda$ 宽的测试读数除以同宽参考窗绝对值的空间均值，再对预定有界 Lipschitz 函数作空间平均。回到伸缩前的单位宽，这从数据计算的统计量比较的是 $X(f)/m_\omega$ 的律，$m_\omega=E_\omega|X(\psi)|\asymp1$。两枚不同切线必在某个 $f$ 及一枚有界 Lipschitz 函数上有固定正差：否则 Cramér–Wold 使两场仅差全局常数倍，而题面参考方差都为一。对参考窗绝对值、$f$ 的绝对值和分母取确定 $m_\omega$ 时的 Lipschitz 统计，都能使用 (3)–(4) 的切线版本，$H\asymp\lambda\ell$。具体地先在原格取中心最近格点再沿子列传递，绝对权的协方差行和仍由滑动上盖控制。以上平均值同时以 $O(e^{-c_{\mu,\nu}H})$ 的错误概率落在各自预定的小邻域；此时以经验分母替换 $m_\omega$ 后的误差由两者差乘 $f$ 的平均绝对值控制。在两均值间阈值判别便得结论。故即便允许局部重叠随倍率下降，若每一对切线都有一列 $\lambda\to\infty$ 使 $-\log(1-d_{\rm TV})=o(\lambda)$（固定观测球），也足以选择唯一全场。
