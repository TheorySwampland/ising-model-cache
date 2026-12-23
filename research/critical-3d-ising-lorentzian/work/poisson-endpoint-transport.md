# 用 Poisson 核移动磁端，保留整个过去半空间的电流记录

对于 Newton 二点切向，可以把将来的一枚磁端移到一张预定平面上，位置按 Poisson 核乘真实二点取样。两次试验在过去半空间的**整份原整数电流边际**上，总变差趋零。这允许同时观察数量增长的边，或按已经看到的电流选择查询。若经典 Coulomb 振幅 $A_c>0$，还可一次移动任意固定数目的平滑磁端；在未来就可以配掉的磁端，精确使用半空间的 Dirichlet 协方差付款。

## 一个真实点磁源

以 $x_3=0$ 为观测切面，$\theta$ 为其时间反射。格上可选离它最近的跨键中面。过去的 $\mathscr F_-$ 记录该面负侧的全部内部键，允许附加与电流独立的公共随机数。取 $a_R/R\to a$，$a_3<0$，$b_R/R\to b$，$b_3>s>0$；本节的下标磁端均指格点。假设沿所用尺度，$G(\lfloor Rx\rfloor)/q(R)\to |x|^{-1}$ 在原点外局部一致。记 $P_t(z)=t/[2\pi(t^2+|z|^2)^{3/2}]$，对格平面 $\Pi_{s,R}$ 的点 $z$，以 $\pi_R(z)$ 表示平面密度 $P_{b_3-s}(\,\cdot-b_\perp)$ 在相应宏观格胞上的质量。定义
$$
 \omega_R(z)=\frac{\pi_R(z)G(a_R,z)}{\sum_{z'}\pi_R(z')G(a_R,z')}.
$$
写 $\mathbb P_R^{ab}$ 为无限自由图上一份两源整数电流的律，$\|\cdot\|_{\rm TV}$ 为总变差。则
$$
 \left\|\,\mathbb P_R^{a_Rb_R}\big|_{\mathscr F_-}
    -\sum_z\omega_R(z)\mathbb P_R^{a_R z}\big|_{\mathscr F_-}\right\|_{\rm TV}
                \longrightarrow0 . \tag{1}
$$
在如上有固定分离余量的端点紧集上收敛一致。证据只涉及单磁端的二点。

在有限对称自由盒中，把跨面的每条电流重数作为切口指标，两半各分到它的权重平方根。给 $|F|\le1$ 的任意负侧记录测试，左半带 $a_R$ 源的向量记为 $v_F$，右半带 $y$ 源的向量为 $w_y$；两侧各除以无源整数电流配分和的平方根。逐坐标 $|v_F|\le v_1$，而
$$
 \|v_1\|^2=G(a_R,\theta a_R),\qquad
       \langle w_y,w_z\rangle=G(\theta y,z).
$$
左、右拼合给 $\langle v_F,w_y\rangle=G(a_R,y)E^{a_R y}F$。先对有限支持的平面混合和柱事件耗尽对称盒，再由单调类在无限图上取全部 $F$。由此未归一质量差的绝对值至多
$$
       \sqrt{G(a_R,\theta a_R)}
         \left\|w_{b_R}-\sum_z\pi_R(z)w_z\right\| . \tag{2}
$$
第二因子的平方除以 $q(R)$ 趋零。其三个内积都为原二点在反射分离处的积分；在 Newton 极限中，
$$
 C(\theta b,y)=\int_{\Pi_s}P_{b_3-s}(z_\perp-b_\perp)\,
                                      C(\theta z,y)\,d^2z,\quad y_3>0 ,
 \qquad C(x,y)=|x-y|^{-1}.
$$
这是三维上半空间的 Poisson 公式，或横向 Fourier 乘子 $e^{-t|k|}$。在相应的 OS 二点内积中，点向量与它的调和延拓向量相同。取 $y=b$ 及再对 $y\in\Pi_s$ 积分，消去三个内积。无限平面尾可统一截断，因为两个反射磁端纵距至少为 $cR$，从而 MMS 及所用二点假设给 $G(\theta y,z)/q(R)\le C_s$。第一因子是 $O(\sqrt{q(R)})$，所以 (2) 为 $o(q(R))$，包括 $F=1$ 的归一化。$G(a_R,b_R)/q(R)$ 有正极限，得到 (1)。源加独立真空的两份记录也满足 (1)，因两种试验的这份真空律相同。[原切口磁向量及外域调和性](wire-tortuosity.md#newton-二点极限给同一端点的几何尺度正频率)

在任意有限串 $b_3>s_1>\cdots>s_k>0$ 上可以反复应用 (1)。先将各层落点限制在大紧集，使用其上一致误差；再由 Poisson 可积尾和远端二点上界撤去截断。中间每一步归一化的二点和，由同一公式等价于前一磁腿。于是可按各层高度差的平面 Cauchy 转移 $P_{s_i-s_{i+1}}$ 相继取点，最后以 $C(a,z_k)$ 偏置。它与一次投到最末平面的边际一致。中间位置是换源试验产生的端点，式 (1) 未将它认作原骨架在该层的首次抵达位置。

## 两个将来磁端与真空份额

以下假设 $Rq(R)\to A_c>0$，用 $q(R)^{-1/2}$ 归一每枚磁端，使极限核为 $C(x,y)=|x-y|^{-1}$。在 $\{x_3>s\}$ 取固定非负非零光滑体源 $g,h$，与平面留出正距。把 $g$ 以 $R^{-3}g(x/R)$ 离散；平面密度以 $R^{-2}$ 离散。记
$$
 {\cal P}_s g(z)=\int_{t>s}g(t,y)P_{t-s}(y-z)\,dt\,d^2y,\quad
 C_s^\partial(g,h)=C({\cal P}_sg\,\delta_s,{\cal P}_sh\,\delta_s),\quad
 D_s(g,h)=C(g,h)-C_s^\partial(g,h).
$$
$C_s^\partial(g,h)=\iint g(x)h(y)|x-\theta_s y|^{-1}\,dx\,dy$；$\theta_s$ 关于 $x_3=s$ 反射。因此 $D_s$ 是半空间 Dirichlet 核在两枚源上的积分，非负。令 $P^R_{g,h}$ 是以实际磁化二点混合端点的一份原有源电流，$P^R_\varnothing$ 为原真空。两端都在将来时，其过去记录有渐近凸分解
$$
 \left\|P^R_{g,h}\big|_{\mathscr F_-}
   -\frac{D_s(g,h)}{C(g,h)}P^R_\varnothing\big|_{\mathscr F_-}
   -\frac{C_s^\partial(g,h)}{C(g,h)}
       P^R_{{\cal P}_s g,{\cal P}_s h}\big|_{\mathscr F_-}
                \right\|_{\rm TV}\longrightarrow0 . \tag{3}
$$
第二个有源试验的两枚端点都真正取在同一格平面，仍按原 Ising 二点偏置。真空份额等于相应 Newton 磁桥不触及所选平面的连续概率；(3) 识别的是给定整个过去所能读取的边际，不标记连接到远端的是哪一段内部路径。

## 任意固定数量的磁端

对未来源 $g_1,\ldots,g_m$ 考虑归一化右切口向量 $w_R(g_1,\ldots,g_m)$，用未来磁源乘积的权求和，同点标记按奇偶抵消。左侧也可有固定组非负平滑源 $a_1,\ldots,a_k$，位于 $\{x_3<0\}$ 的固定内窗，$k,m$ 同奇偶。对过去任意 $|F|\le1$，含 $F$ 的归一左向量仍满足 $|v_F|\le v_1$。$\|v_1\|^2$ 是左侧全部归一磁源与其镜像的真实 $2k$ 点，沿尺度有界。$k=0$ 时为一。

对 $\{1,\ldots,m\}$ 的所有部分配对 $\mathcal M$（含空配对）求和，在切口范数中有
$$
 \left\|w_R(g_1,\ldots,g_m)-
  \sum_{\mathcal M}\left(\prod_{\{i,j\}\in\mathcal M} D_s(g_i,g_j)\right)
      w_R\big(({\cal P}_s g_i)_{i\notin\bigcup\mathcal M}\big)\right\|
                      \longrightarrow0 . \tag{4}
$$
右侧保留的源均在 $\Pi_{s,R}$，未留源时向量是真空。为证 (4)，先截平面源于大紧集。范数平方展开为有限组实际 Euclidean 磁化乘积的反射矩。经典 GFF 极限及同层尖锐磁化的矩传递将每项送到 Newton 场。平面源尾为 $O((1+|z|)^{-3})$，真实平面二点有一致的 Coulomb 上盖，故尾部磁化的二阶矩先取上极限再去截断为零。GHS 给非负尾源的全部固定阶矩相应趋零，允许恢复全部平面。[尖锐切片的矩传递](sharp-time-trace.md) · [经典规范的原磁化极限](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-3/work/classical-field-limit.md)

在极限高斯场中，$\Phi(g_i)=\Phi({\cal P}_sg_i\,\delta_s)+Y_i$。剩余 $Y_i$ 与整个 $\{x_3\le s\}$ 的高斯场独立，因为交叉协方差由 Poisson 公式精确消去；$E Y_iY_j=D_s(g_i,g_j)$。对 $\prod_i\Phi(g_i)$ 给定该半空间后的期望，Wick 定理即给 (4) 的部分配对多项式。差的反射支撑严格在 $\{x_3<s\}$，故差有零 OS 范数。这证明原格的 (4)，用到的连续条件期望只用来计算有限个原格磁矩的极限。

将 (4) 与 $v_F$ 配对，误差对**全部**过去电流测试一致。所有部分配对系数非负；每个保留向量与左侧配对后都是同一原模型的未归一有源电流测度。因此归一后得到这些过去边际的概率混合。$m=2,k=0$ 就是 (3)。在真实两色图上，可对两个独立颜色分别使用这些正核，对只读两份过去记录的任意联合测试保持总变差收敛。要由此判定实际源骨架参与某次穿越，还需要将过去可读的内部连通与外部真实磁端的配对关联起来。[两份原磁腿与独立增广读数的区别](two-current-occupation.md)
