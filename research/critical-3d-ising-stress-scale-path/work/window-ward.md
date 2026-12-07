# 同一终端构形中的窗口应力与原磁场

取[两层复制调节](joint-window.md)的基线 $\lambda=0$，保留原单副本、宏观磁归一化 $A_R$ 及实际磁矩收敛子列。第一段时长 $u=\gamma R$，第二段 $w=R^{1+\alpha}$，$0<\alpha<1/3$。在距固定宏观中心 $z_0$ 最近的格点 $x_0$ 周围取 $m=\lfloor\log R\rfloor$，对同一份终端自旋 $\eta$ 读
$$
 Y_m(h)=m^{-5/2}\sum_xh((x-x_0)/m)\eta_x,\qquad
 X_R(f)=A_R^{-1}\sum_x f(x/R)\eta_x .
$$
在窗口坐标中可以构造对所有固定数目内、外磁源有极限的一次应力插入。它在内磁场上有单位平移接触，在纯外磁场上给零响应。以下磁场均保持原读数，正则化只用于构造应力。

## 平衡窗口的全部磁矩

第二段的均匀对称有限程跳核生成元记为 $K$，半群为 $P_t$。其平衡 voter 两点函数满足 $H(r)\sim c_0/|r|$。先在时间 $-T$ 赋予格点独立公平符号，再运行到时间零；在任意有限点集上的律随 $T\to\infty$ 收敛到公平平衡律。这可由向后合流祖先的极限分划及独立着色直接得到。令 $h_m(x)=h((x-x_0)/m)$。沿倒向热测试 $m^{-5/2}P_t h_m$ 作 voter 鞅分解，单跳模至多 $2m^{-5/2}\|h\|_\infty$。可预二次变差有确定上界
$$
 C m^{-5}\int_0^\infty\|P_t h_m\|_2^2\,dt
 \le C m^{-5}\sum_{x,y}\frac{|h_m(x)h_m(y)|}{1+|x-y|}
 \le C_{\operatorname{supp}h}\|h\|_\infty^2 .                         \tag{1}
$$
这里用到对称性、$\int_0^\infty P_{2t}\,dt$ 的格点 Green 上界，以及半径 $O(m)$ 的球内 $\sum(1+|x|)^{-1}=O(m^2)$。初始项由 Khintchine 不等式和 $\ell^2$ 收缩在 $L^p$ 中至多 $C_pm^{-5/2}\|h_m\|_2$。有界跳鞅的矩界与 (1) 给出平衡律中 $\|Y_m(h)\|_p\le C_{p,\operatorname{supp}h}\|h\|_\infty$，对每个固定有限 $p$ 及所有 $m\ge1$ 一致。可先对有限时长用紧支截断逼近倒向热测试，再以 Green 上界去掉截断；在固定 $m$ 下让 $T\to\infty$ 便得上述平衡界。

由[平衡 voter 的场极限定理](https://doi.org/10.1214/aop/1015345603)，平衡窗口的有限维磁分布趋于中心 Gaussian 场 $\Psi$。两点尾与 Riemann 和给出协方差 $C(z)=c_0/|z|$，对角附近用同一 Green 上界处理。(1) 使联合弱收敛提升为全部固定阶混合矩收敛，可直接采用未截断的磁变量。

## 两个尺度的联合矩

在任意固定的窗口坐标紧集上，[$\lambda=0$ 两层耦合](joint-window.md)使实际窗口与理想平衡块的失配概率至多 $C m^6 e_R$，理想块与重染后的整个初态 $\sigma'$ 独立。这里
$$
 e_R=(B/\sqrt w)^3+B^{-1}+w^{-1/2}
        +e^{-c\log^2 R}+e^{-cR^2/w},\qquad B=C_0\sqrt R\log R .
$$
由于 $\alpha>0$，这是负幂乘对数的上界。每个窗口磁读数有确定界 $C_h m^{1/2}$，所以在失配事件上乘任意固定数量的窗口磁腿仍趋零。外磁读数保留整条随机变量。它们的各固定阶矩一致，故在失配事件上可用 Hölder 保留一个正次幂的失配概率。

宏观终态磁场与原初态 $X_0(f)$ 的 $L^p$ 差由两层稿的式 (2) 以 $R$ 的负幂控制，用到 $w=o(\chi_R)$ 及 $\chi_R\gtrsim R^{4/3}$。初态与重染初态的 $L^1$ 差为 $O_f(m^3\chi_R/A_R)=O_f(m^3R^{-1/2})$。两者均有原临界磁律的固定阶矩包络；将此 $L^1$ 界与一致 $L^{2p}$ 界插值，得到对每个固定 $p$ 仍有负幂衰减。逐腿替换，再利用理想两部分独立，得到
$$
 \mathbb E\left[\prod_iY_m(h_i)\prod_a X_R(f_a)\right]\longrightarrow
 \mathbb E\prod_i\Psi(h_i)\ \mathbb E\prod_a\Phi(f_a).                 \tag{2}
$$
此处允许各种磁测试任意重叠，包括宏观磁窗覆盖 $z_0$。误差传递使用各宏观读数的一致矩界以及窗口读数的对数幂确定界。

## 从实际窗口构造一次应力

取径向、光滑、紧支的单位积分核 $\rho$，$\rho_\epsilon(z)=\epsilon^{-3}\rho(z/\epsilon)$，并令
$$
 U_{i,m,\epsilon}(z)=Y_m\big(\partial_i\rho_\epsilon(z-\cdot)\big),
 \qquad [UV]_0=UV-\mathbb E_{\rm end}[UV],\qquad \kappa=4\pi c_0 .
$$
在实际终端构形上定义局部张量
$$
 T^{m,\epsilon}_{ij}(z)=\kappa^{-1}
 \left([U_{i,m,\epsilon}(z)U_{j,m,\epsilon}(z)]_0
       -\tfrac12\delta_{ij}\sum_l[U_{l,m,\epsilon}(z)^2]_0\right).
                                                                        \tag{3}
$$
它用真实均值减除了恒等算符混合。选择 (3) 的 canonical 张量代表，归一化来自 $-\Delta C=\kappa\delta_0$。在窗口测试 $G$ 上对 $z$ 积分；给定 $z$ 的读数只用离 $x_0+mz$ 为 $O(m\epsilon+1)$ 的格点。

固定 $\epsilon>0$，式 (2) 给出 (3) 中的每一项与内外磁积的极限，即 Coulomb 场中相同的中心化梯度乘积，乘独立的外磁矩。在 $z$ 的固定紧集上，平滑测试及其支撑有一致界；(1) 与两层耦合给一致矩包络，故也可对 $z$ 积分。接着使 $\epsilon\downarrow0$。令 $u_a=C*h_a$，$M_{\widehat a\widehat d}$ 为 $\Psi$ 删去第 $a,d$ 条腿后的磁矩，空积取一。Wick 配对直接给出一次插入的极限密度
$$
 \mathbb E\!\left[T_{ij}(z)\prod_a\Psi(h_a)\right]
 =\kappa^{-1}\sum_{a<d}
 \big[\partial_i u_a\,\partial_j u_d+\partial_j u_a\,\partial_i u_d
             -\delta_{ij}\nabla u_a\cdot\nabla u_d\big](z)
                    M_{\widehat a\widehat d}.                          \tag{4}
$$
在固定 $\epsilon$ 时把 $u_a$ 换为 $\rho_\epsilon*u_a$ 即得正则化公式。对紧支光滑 $h_a$，$u_a$ 光滑，故 (4) 在测试紧集上一致成立。没有要求 $\Psi$ 自身或磁腿回避插入点。

可选同一列 $\epsilon_R\downarrow0$ 随 $R$ 缓慢下降，并令 $m\epsilon_R\to\infty$，使真实插入极限等于 (4) 乘 $\mathbb E\prod_a\Phi(f_a)$。一种选法是先固定 $\epsilon=1/k$，将耦合误差及平衡窗口磁矩到 Gaussian 磁矩的误差统一控制于 $1/k$，再进入下一档。对固定阶数、固定支撑和有界 $C^1$ 范数的源，此收敛在固定 $k$ 上一致：测试类在一致范数下预紧，(1) 和宏观磁矩界使磁矩泛函对该范数一致连续，卷积导数的平移族也紧。对 (4) 的正则化极限可使用同样的测试类，因 $\nabla C$ 局部可积，平移卷积或对 $h_a$ 作差均给出一致收敛。逐档穷尽紧支、范数及磁阶即可。该选取只须把宏观因子留作同截止原初态的磁矩，因而可在每条已有磁矩子列采用同一候选。所得是一次插入的混合 Schwinger 分布；两个应力的方差或反射范数需另作构造。

## 窗口 Ward 恒等式及其宏观读数

对 (4) 求 $\partial_i$，两组 Hessian 交叉项消去。因 $\Delta u_a=-\kappa h_a$，得到
$$
 \partial_i\mathbb E\!\left[T_{ij}(z)\prod_a\Psi(h_a)\prod_l\Phi(f_l)\right]
  =-\mathbb E\prod_l\Phi(f_l)\sum_{a<d}
   (h_a\partial_j u_d+h_d\partial_j u_a)(z)M_{\widehat a\widehat d}.
                                                                        \tag{5}
$$
这正是内磁坐标的完整分布接触
$-\sum_a\delta(z-y_a)\,\partial_{y_a^j}\langle\prod_d\Psi(y_d)\rangle$
涂抹后乘外磁矩。测试无须分离，任何固定磁阶使用 (3) 的同一归一化。

若只有宏观磁腿，(4) 中的和为空，响应严格趋零。在原磁二点具有非零相对平移接触的子列上，取两个分离的宏观磁窗及只平移其一的位移场，宏观接触可以是非零常数；用这里的单窗极限插入读取它，得到零，差额就是整个该接触。这里的 Ward 单位是 $m$ 尺度，窗口在原宏观坐标中的半径为 $O(m/R)\to0$。要回到原 Ising 局部应力，仍须估计随 $R$ 增长的窗口族按宏观归一化组合后的响应。

在 $\chi_R=o(R^2)$ 的分支，可在同一真实时间族内同时检验窗口 Ward 式和[整个应变区的求和](window-sum.md)。例如取
$$
 w=\big[\chi_R\max\{R^{7/6},(\chi_R/R)^2\}\big]^{1/2}.
$$
此时 $R^{7/6}\ll w$、$(\chi_R/R)^2\ll w\ll\chi_R$。在零源所有速率全格均匀，整块耦合中的出球项严格省去，其余 $e_R$ 仍按负幂衰减。故实际内磁腿的任意固定矩与平衡窗口一样一致有界，可在整块失配事件上先用其确定性对数幂上界。宏观鞅比较 (2) 在这族时间只需 $o(1)$：用已经取得的较高阶内磁矩界作 Hölder，逐腿替换时无需另乘对数幂。对在同一初态上条件独立的多个终端磁副本取平均，同一鞅矩界由凸性直接保留，重染论证照旧。因此窗口接触可用原初态磁腿、单副本终端磁腿或终端副本平均磁腿作外部测试。整个区域求和的误差依相应选择见所引稿。
