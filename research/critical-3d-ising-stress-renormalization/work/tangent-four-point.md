# 两源通量在磁场极限中的带符号检验

固定原模型的一条磁场矩收敛子列。用[按分裂半径定标的三次得分](susceptibility-shear.md)，主拉普拉斯系数为 $q_b=\lambda b^2/\chi_b$，接触均值为 $\bar w_*$。该构造需要检验两端将要重合的四点响应。可以先把整个检验放在**同一条子列的四点分布**上，再让两个内部端点靠近。所得公式包含在二阶几何误差与首项同量级时必须保留的项。

设协方差位移测度为 $K$，$Q=[-1,1]^3$，$M(s)=K(sQ)$，$M(1)=1$。以下只需各用到的 $sQ$ 有零边界质量且 $M(s)>0$；特别适用于正 Yukawa 混合。记 $U_f=K*f$。令 $C_{fg}(z,z')$ 为两个外部光滑磁窗已经积分后的极限四阶累积量，前两个位置仍作为分布变量。

在固定紧集上 $C_{fg}$ 有有界密度。不必假定磁场本身有点值。事实上以 $u_R^2=\chi_R/R^3$ 除格点的 $\kappa_4(\sigma_x,\sigma_{x'},X_R(f),X_R(g))$ 后有一致的绝对界：对非负测试，随机电流交换将四点负累积量的绝对值控制在两条跨向外部磁腿的二点乘积的两倍以内；对有符号测试取绝对值包络。每条腿按盒磁化率求和为 $O(u_R)$。在 $(x/R,x'/R)$ 的 $R^{-6}$ 格点体积元下，$R^{-6}/u_R^2=A_R^{-2}$ 正是两个未积分磁腿的原归一化。磁矩的分布收敛遂把一致界传给 $C_{fg}$，也保留其端点交换对称性。包含对角的同一估计成立。

## 固定点分裂比的精确极限

令 $s>0$ 固定、$b=\lfloor sR\rfloor$，$j_s(r)=s^{-3}j(r/s)$，$j$ 是前稿的光滑紧支径向单位积分核。$\partial_\nu j_s(z'-z)$ 中的导数对**正位移** $r=z'-z$ 求。把 $R q_b\sum_x h_\nu(x/R)(\Delta\sigma)_x d_{b,x,\nu}/\bar w_*$ 中的格点拉普拉斯移到系数，连通部分在 $R\to\infty$ 后恰为
$$
 D_s^c(h;f,g)=\frac{\lambda s^2}{\bar w_*M(s)}
 \sum_\nu\int C_{fg}(z,z')\,
 \Delta_z\!\left[h_\nu(z)\partial_\nu j_s(z'-z)\right] dz\,dz'.       \tag{1}
$$
这里 $\Delta_z$ 固定 $z'$。格点奇核乘 $R^4$ 后一致趋于 $\partial_\nu j_s$，再移两个格点差分给出 $R^{-2}$ 并收敛到式中导数。两个内腿的系数为 $R q_b A_R^2 R^{-6}=q_b\chi_R/R^2\to\lambda s^2/M(s)$。每个固定 $s$ 的光滑双变量核可以用乘积测试一致逼近。其它短程和双拉普拉斯通量由前稿的小量界消失。此处使用的是原闭合通量的完整散度。

在相同通量中，中心化二次项的两个跨对给
$$
 D_s^{\rm pair}=
 -\frac{\lambda s^2}{\bar w_*M(s)}\sum_\nu\int h_\nu\big[
  (\Delta U_f)(j_s*\partial_\nu U_g)
 +(\Delta U_g)(j_s*\partial_\nu U_f)\big].                              \tag{2}
$$
负号来自把正位移导数移到光滑磁窗上。此项只用二点函数。若 $K=c_0\delta_0+\int G_m\rho(dm)$，则 $\tau=\lim_{s\downarrow0}s^2/M(s)$ 总存在，见[磁化率定标](susceptibility-shear.md)。令
$$
 W_K=\sum_\nu\big[\langle\Phi(\partial_\nu(h_\nu f))\Phi(g)\rangle+
                    \langle\Phi(f)\Phi(\partial_\nu(h_\nu g))\rangle\big].
$$
因此，对任意预选 $s_j\downarrow0$，原候选沿足够缓慢的同子列半径满足两源散度恒等式，当且仅当
$$
 D_{s_j}^c\longrightarrow W_K+
 \frac{\lambda\tau}{\bar w_*}\sum_\nu\int h_\nu
 [ (\Delta U_f)\partial_\nu U_g+(\Delta U_g)\partial_\nu U_f] .          \tag{3}
$$
此断言检验散度；获得应力分布还需各张量分量的插入控制。固定阶段的 Riemann 核、两点量及各阶磁矩在有限支撑测试球上可用有限网一致逼近（先取足够多有界导数，低阶范数取网）。将 $R$ 阈值取大，使相继阶段在逐渐增加的测试球上的格点误差小于 $1/j$，且 $b\ge R^{9/10}$。于是物理支撑趋零，短程误差消失，即使 (1) 本身发散，格点到 (1) 的加性误差仍趋零。这个比较不要求对某个事先固定的 $R$ 幂次有收敛速率。

## 中点展开与二阶角分量

设 $u=(z+z')/2$，写 $h_\pm=h_\nu(u\pm r/2)$。由端点交换对称性，(1) 的核精确等于
$$
 \tfrac12(\Delta h_- -\Delta h_+)\partial_\nu j_s(r)
 -(\partial_i h_-+\partial_i h_+)\partial_i\partial_\nu j_s(r)
 +\tfrac12(h_--h_+)\partial_\nu\Delta j_s(r).
$$
故对 $r=st$，设
$$
 L_{i\nu}(t)=2\partial_i\partial_\nu j(t)
             +\tfrac12t_i\partial_\nu\Delta j(t).
$$
以两端的对称 Taylor 展开和上述 $L^\infty$ 密度界，有
$$
 D_s^c=-\frac{\lambda}{\bar w_* M(s)}\int du\,dt\;
 (\partial_i h_\nu)(u)L_{i\nu}(t)
 C_{fg}(u-st/2,u+st/2)+O_{h,f,g}(s^2/M(s)).                       \tag{4}
$$
误差的三项在 $r$ 积分中的绝对核分别由 $|r||\nabla j_s|, |r|^2|\nabla^2 j_s|, |r|^3|\nabla^3 j_s|$ 控制，各有统一 $L^1$ 界。实质用到 $s^2/M(s)\to0$ 的是下一步；当此比值有非零极限时应回到 (1)。

若 $s^2/M(s)\to0$ 且 $h$ 无散度，(2) 消失，(4) 的误差亦消失。$L$ 对称，令 $H_{i\nu}=(\partial_i h_\nu+\partial_\nu h_i)/2$，$L^0=L-I\operatorname{tr}(L)/3$。在 (4) 中可用 $H:L^0$ 代替缩并，并从 $C_{fg}(u-st/2,u+st/2)$ 减掉 $t$ 在立方群整条轨道上的平均，因 $L^0$ 在该轨道上求和为零。这给出有确定符号和系数的二阶球谐检验，分母恰为 $M(s)$。例如两个分离磁窗仅第一窗被平移时，若这个带符号角积分是 $o(M(s))$，则该候选遗漏全部非零接触。实际磁场的反射界只给一阶方向差，不能推出此处所需极限。对有限总质量且无原点接触的谱，(1) 与 (2) 同时保留，不能先丢去二阶项。

同一推导可用任意固定磁阶下的中心化双槽响应
$\operatorname{Cov}(\Phi(z)\Phi(z'),\prod_a\Phi(f_a))$ 取代 $C_{fg}$，此记号表示磁矩分布减去槽内二点乘外部矩。[双跨腿估计](two-cross-contact.md)逐项给平滑外源后的 $L^\infty_{\rm loc}(z,z')$ 界。用这个完整响应时，(1) 已包含所有外腿分配，无须另加 (2)；(4) 的误差按磁阶和测试球控制。因此同一缓慢收缩族可在所有固定磁阶检验，而两源 (3) 仍是首个非平凡门槛。

另一个局部族通过[按质量分辨的格点滤波](spectral-contact.md)使二点配对和格点接触单独等于 $W_K$。它对连通四点的待证条件是散度为零。两种构造给出不同的带符号核；其中一个核的估计不能直接移作另一个候选的 Ward 证明。
