# 用两个正距离的原二点控制真正四点缺口

设一条实际三维临界 Ising 磁矩切线的完整协方差为 $\gamma\delta_0+K(x)\,dx$，$K(r)=\int e^{-mr}\rho(dm)/(4\pi r)$，$\int(1+m^2)^{-1}\rho(dm)<\infty$。允许零质量、连续谱、无穷总谱质量及白噪声接触。设 $S(t)=4\pi tK(t)$。本文的定量结论直接检验同一原场的 $F_4=-\kappa_4$，无需高阶旋转或 Gaussian 假设。

对 $S(t)>0$，定义
$$
 V(t)=S^{(4)}(t)-S''(t)^2/S(t)
 =\min_{M\ge0}\int(m^2-M^2)^2 e^{-tm}\rho(dm) .
$$
最小值在 $M^2=S''(t)/S(t)$ 达到。若 $S=0$，原切线为纯接触 Gaussian，以下取 $F_4=0$。对四个互异点 $X=(x_i)$，记 $d_{ij}=|x_i-x_j|$，
$$
 B(X)=\prod_{i<j}d_{ij}^{-\beta},\qquad H(X)=\sum_{i<j}d_{ij}^{-1}.
$$
存在只与三维格子九个镜面有关的常数 $a,C>0$、$1/3<\beta<1/2$，使对任意 $0<r<L$ 及 $r\le\min d_{ij}\le\max d_{ij}\le L$ 有
$$
\boxed{\ F_4(X)\le
 C S(r)^2\big[L^{-1}+(rL^5)^{\beta-1/3}\big]\,[B(X)+H(X)]
 + C L^2r^{-2}S(ar)^{3/2}\sqrt{V(ar)}.\ }                             \tag{1}
$$
右端的谱数据来自同一协方差在两个正距离的读数及有限阶导数。各自固定的 $r,L$ 所表示的是有限构形范围。

## 暴露一个定量反射间隙

由[单质量四点比较][single]的切换估计，$F_4$ 是正的 Radon 测度，对三种配对分别受 $2K_{ij}K_{kl}$ 的完整测度上界控制。在每个碰撞面选取把两碰撞标签分别配给另外两根的上界，该面上没有质量。互异点处用[原磁矩分离点解析性][analytic]取连续密度，以下均用这个代表。

给定四个互异点，预先剔除离重心最远的一个标号。在其余三个点的三对方向中，可选一个坐标或对角镜面法向 $n$，使三个投影间距都至少 $a_0\min d_{ij}$。确实，把差向量逐个单位化，三方向实线性相关。所有这样的三元组在三个单位球面的乘积中构成紧集。九方向上的 $\max_n\min_j|n\cdot u_j|$ 处处严格正：若三个线性型的乘积在九法向全为零，按轴、轴和及轴差检验三次多项式系数，只可能是 $c n_1n_2n_3$。$c=0$ 与三因子皆非零矛盾，$c\ne0$ 与三向量线性相关矛盾。紧致性给出同一 $a_0>0$。第四点最多遮住三点的一个极端；取离它较远的端点，即可保留至少 $a_0\min d_{ij}/2$ 的严格投影间隙。用中点平面严格分离该根 $i$ 与其余三根，各测试离平面均有统一比例的间距。

由于 $i$ 未被剔除，[同一几何估计][single]给常数 $\zeta>0$，令 $v_j=(x_i-x_j)/d_{ij}^2$ 时有 $|\sum_{j\ne i}v_j|^2\le(3-\zeta)\sum|v_j|^2$。若趋于 Cauchy 等号，单位归一后各 $v_j$ 趋于同一非零向量；反演回原点差后，另三点在新缩放中聚在一起，迫使 $i$ 成为唯一离重心最远的标号。取 $1/3<\beta<\min(1/2,1/(3-\zeta))$，则 $\Delta_iB<0$ 且 $\Delta_i H=0$。

## 在这一个根测量原四点 PDE 的缺口

用四个非负、单位积分的光滑小 bump 测试各根，半径小于相应间隙的固定小比例。选一个统一的 $a\in(0,1)$，使反射根与原根、另外三根构成的六个同侧与反射点中每一对不同测试支撑的距离皆至少 $ar$。三根的六点情形：同侧不同根间距由 $r$ 控制，跨反射面间距由严格投影间隙控制。从而六点 Wick 上界只用 $K(ar)=S(ar)/(4\pi ar)$，所有白噪声接触在这些测试中消失。

记 $P=-\Delta+M^2$，$f$ 为单根 bump。其 OS 范数由二点精确给出
$$
 \|[\Phi(Pf)]\|_{\mathrm{OS}}^2
 =\int(m^2-M^2)^2\langle\Theta f,Y_m*f\rangle\rho(dm)
 \le(4\pi ar)^{-1}\int(m^2-M^2)^2e^{-arm}\rho(dm).
$$
两次把 $P$ 移到 $Y_m$ 产生的接触分布支撑在原点，与该测试分离。取另外三个同侧磁腿 $X_1,X_2,X_3$，令 $Q=X_1X_2X_3-\sum_{j=1}^{3}X_j\mathbb E[X_kX_\ell]$，其中 $k,\ell$ 是另两标号。六点配对上界和各二点界给 $\|Q\|_{\mathrm{OS}}\le C[S(ar)/r]^{3/2}$。把单根测试反射到同侧后运用 OS Cauchy–Schwarz，所得正是 $(P_i\kappa_4)$ 的四 bump 测试。再将 bump 半径趋零，原密度在分离处实解析，得到对每个构形的选定根
$$
 |(\Delta_i-M^2)F_4(X)|\le E,\qquad
 E=C r^{-2}S(ar)^{3/2}\sqrt{V(ar)},\quad M^2=S''(ar)/S(ar).           \tag{2}
$$
在整个比较区域使用同一个 $M$。零质量原子不造成远距离积分条件。

## 带有误差的最大值比较

在平移商的紧集 $r\le\min d_{ij},\ \max d_{ij}\le L$ 上，取
$$
 b=C S(r)^2[L^{-1}+(rL^5)^{\beta-1/3}],\quad
 J(X)=(6L^2-\textstyle\sum_{i<j}d_{ij}^2)/18.
$$
$J\ge0$ 且对每个 $i$ 都有 $\Delta_iJ=-1$。若直径为 $L$，以一条直径边和互补边作配对，给 $F_4\le C S(r)^2 H/L$。若最短边为 $r$，三种配对上界取几何平均给 $F_4\le C S(r)^2 B^{1/(3\beta)}$，而 $B\ge(rL^5)^{-\beta}$；故 $F_4\le bB$。两段边界均有 $F_4\le b(B+H)+EJ$。若差在内部有正最大值，对选定根用 (2)，$\Delta_i F_4\ge M^2F_4-E$，另有 $\Delta_i B<0$。差的 $\Delta_i$ 严格正，与最大值矛盾。单独移动根后作共同平移保持重心约束。由 $J\le L^2/3$ 得 (1)。

## 任意固定磁阶的单质量稳定性

假设 $\rho([0,\infty))\le c_*<\infty$。置
$$
 \varepsilon=\inf_{M\ge0}\int(m^2-M^2)^2\rho(dm),\quad
 b_0=5+(\beta-1/3)^{-1},\quad
 \theta=[2(3+2b_0)]^{-1}>0 .
$$
若 $0<\varepsilon<1$，取 $\delta=\varepsilon^\theta$、$L=\delta^{-1}$、$r=\delta^{b_0}$。式 (1) 中两个边界系数均为 $O_{c_*}(\delta)$，体误差为 $O_{c_*}(\delta^{-2-2b_0}\sqrt\varepsilon)=O_{c_*}(\delta)$。因此每个固定互异构形紧集的四点密度都满足 $F_4=O_{K,c_*}(\varepsilon^\theta)$；只需先处理 $\delta$ 小至使该紧集落入比较区域的情形，其余用切换上界调整常数。$\varepsilon=0$ 的结论也由直接令 $\delta\downarrow0$ 得到。

对四个可重叠的固定紧支持光滑磁窗，$B+H$ 在紧集可积，因 $\prod d_{ij}^{-\beta}\le\sum d_{ij}^{-6\beta}/6$ 且 $6\beta<3$。剩余的 $d_{ij}<r$ 区域对每一近碰撞配对，用把 $i,j$ 分配给不同磁根的上界，先在另外两个变量积分局部可积的 Coulomb 核，再在 $|x_i-x_j|<r$ 积分，得 $O_{f,c_*}(r^3)$。因此
$$
 \big|\kappa_4(\Phi(f_1),\ldots,\Phi(f_4))\big|
       \le C_{f,c_*}\varepsilon^\theta.                               \tag{3}
$$
对归一化固定测试球可共用常数。[高阶 Ising Wick 缺口不等式][higher]对同一非负总包络的高阶 Wick 缺口给四阶缺口乘固定幂的二阶矩；各阶缺口为非负测度，或可用非负极化恢复混合测试。若完整协方差在该支撑上的测试范数也统一有界（实际归一化紧族满足），则 (3) 的同一幂率控制每个固定磁阶偏离其自身二点 Wick 配对的误差，包括白噪声接触。这里控制固定探针；放大并令局部分裂尺度同时收缩时须另付该核的增长。

## 真实单层通量的全 Ward 误差预算

设 $\gamma=0$、$M_Q(1)=1$，其中 $M_Q(s)=\int_{sQ}K(z)dz$，$Q=[-1,1]^3$。仍取 $c=\rho([0,\infty))\le c_*$、$\varepsilon\le1$、$M^2=c^{-1}\int m^2\rho(dm)$。此处 $M_Q$ 是协方差的盒质量，$M$ 是拟合的物理质量。记 $I_Q=\int_Q(4\pi|z|)^{-1}dz$，取原标定 $\lambda=-\bar w_* I_Q$。对任意 $s\in(0,1]$ 先取这一切线的格点极限 $b=\lfloor sR\rfloor$。对于任意固定磁阶、测试紧集、光滑磁窗和位移 $h$，[原双槽散度与其精确端点对称式][native]给如下估计。

1. 经固定测试导数后，精确对称核三项分别含 $(\Delta h(z)-\Delta h(z'))\partial j_s$、$(\partial h(z)+\partial h(z'))\partial^2j_s$、$(h(z)-h(z'))\partial^3 j_s$。因核支撑 $|z-z'|\le Cs$，它们的总绝对值至多 $C_hs^{-5}$。再乘 $s^2/M_Q(s)$。伸缩 Yukawa 核直接给 $M_Q(s)\ge s^2M_Q(1)=s^2$。原 $n+2$ 磁矩与其 Wick 配对之差在固定紧集的总变差为 $O(\varepsilon^\theta)$：偶阶 Ising 矩受 Wick 配对逐项和支配，取等于一的非负包络并用 (3) 与高阶缺口不等式。减掉槽内二点乘原 $n$ 阶矩时，后者的 Wick 缺口也有同界且二点的局部总量统一有界。因此在**真正原场**的中心化两槽响应中，换成全 Wick 读数的误差不超过 $C\varepsilon^\theta s^{-5}$。没有把二阶几何项丢弃。

2. 两个给定外腿 $f,g$，记 $U=K*f,V_g=K*g$。令 $E_f=\int(m^2-M^2)(Y_m*f)\rho(dm)$。在固定紧集上，卷积空间导数可放到光滑 $f$ 上，故其任意所需固定阶半范数在所有 $m\ge0$ 上有界。于是 $\|E_f\|\le C_{f,c_*}\sqrt\varepsilon$，且 $\Delta U=-cf+M^2 U+E_f$。$M^2$ 本身一致有界：选一个非负测试 $f_0\ge1$ 于 $Q$，则 $U_{f_0}(0)\ge1$，而 $\Delta U_{f_0}(0),cf_0(0),E_{f_0}(0)$ 均一致有界。又 $cI_Q\ge M_Q(1)=1$，$\int m\rho(dm)\le cM$，故 $M_Q(s)/s^2=cI_Q+O(s)$。在[原跨槽配对式][native]中把 $j_s*\nabla V_g$ 换为 $\nabla V_g$ 只损 $O(s^2)$，这里用 $j$ 偶对称、$\Delta U$ 的直接导数界。于是未经迹修正的配对读数等于
$$
 W_K(h;f,g)+\frac{M^2}{c}\int h\cdot\nabla(UV_g)\,dx
        +O_{h,f,g,c_*}(s+\sqrt\varepsilon).
$$
$W_K=-\int h\cdot(f\nabla V_g+g\nabla U)$。对无散度 $h$，中间项直接为零。对任意紧支 $h$，使用[原分裂通量稿中的质量标量][sus]。其每锚系数为 $-M^2\delta_{i\nu}/(2c\chi_R)$，乘实际均值中心化的磁双槽 $\sigma_x\sigma_{x+v}$，位移取归一化紧支偶核 $j_b(v)$。Wick 两腿读数是 $-M^2\delta_{i\nu}[U(j_s*V_g)+V_g(j_s*U)]/(2c)$，到 $-M^2\delta_{i\nu}UV_g/c$ 的误差为 $O(s^2)$。其分布散度正好消去上式的质量梯度。此标量双槽核在连续坐标只放大 $O(s^{-3})$，真实与 Wick 之差仍被第一步的预算吸收。$M,c$ 只从该磁切线的二点读取，对所有外腿和 $h$ 采用同一候选。

3. 对任意固定偶数外腿，将第二步对每两腿配给其余 Wick 磁矩求和。真正目标 $W$ 与以磁 Wick 矩计算的目标的差是固定光滑测试（包括 $\partial_\nu(h_\nu f_j)$）上的高阶缺口，为 $O(\varepsilon^\theta)$。允许所有外窗重叠。奇数外腿由自旋反演恒为零。综上，固定 $s$ 后的真实原格完整一次散度对任意上述测试满足
$$
 |D_s^{\mathrm{corr}}-W_{\mathrm{actual}}|
 \le C_{h,(f_i),c_*,n}\big[s+\sqrt\varepsilon+\varepsilon^\theta s^{-5}\big].
                                                                         \tag{4}
$$
特别地，$0<\varepsilon\le1$ 时取 $s=\varepsilon^{\theta/6}$ 得 $O(\varepsilon^{\theta/6})$。格点误差是在该切线的固定分裂比极限中趋零，可以按实际有限阶段再作缓慢对角。对一列满足共同上界且 $\varepsilon\to0$ 的真实切线，(4) 给物理支撑随之收缩的准确回传。对给定 $\varepsilon>0$ 的固定非 Gaussian 切线，(4) 给有限精度；它不把该切线上 $s\downarrow0$ 的 Ward 差额宣告为零。应力自身的两次插入范数另需控制。

## 有限个正距离读数与任意质量秩

对任意 $N\ge1$、$t>0$，取测量矩阵
$$
 H_N=[S((i+j+1)t)]_{0\le i,j\le N}.
$$
它是变量 $v=e^{-tm}$、正测度 $e^{-tm}\rho(dm)$ 的多项式 Gram 矩阵。$\lambda_{\min}(H_N)=0$ 当且仅当正则谱支撑至多 $N$ 个有限质量，纯接触也包括在内。只需 $2N+1$ 个正距离。

在[实际切线紧族][compact]中，这些读数随切线连续。固定正距离远离接触，可由二点分布对薄环的平滑平均逼近点值：$\int(1+m^2)^{-1}\rho(dm)$ 在紧族中一致有界，因为可用一个固定非负、在原点为正的径向测试控制；$|S'(r)|=\int me^{-mr}\rho(dm)$ 在固定正距离紧集有统一界。由此谱质量逃向无穷时也不会误作有限壳。任取固定的四磁测试及 $\epsilon>0$，令 $\mathcal D_\epsilon$ 是其四点缺口绝对值至少 $\epsilon$ 的实际切线。若非空，这是紧集。由[有限谱刚性][finite]，其上有 $a_{\epsilon,N,t}=\min_{\mathcal D_\epsilon}\lambda_{\min}(H_N)>0$。这给所有实际切线一个无高质量矩假设的稳定判定：当上述有限读数趋于秩亏时，该固定四点缺口一致趋零。本段没有给出 $a_{\epsilon,N,t}$ 的数值。

这个下界还意味着真的多质量填充。对任意 $v_1,\ldots,v_N\in[0,1]$，取首一多项式 $q(v)=\prod(v-v_j)$，其系数 Euclidean 范数至少一。在这些节点的 $\eta$ 邻域中的 $|q|\le\eta$，其它地方 $|q|\le1$。因此在 $\mathcal D_\epsilon$ 上
$$
 \int_{\min_j|e^{-tm}-v_j|\ge\eta}e^{-tm}\rho(dm)
 \ \ge\ a_{\epsilon,N,t}-\eta^2S(t).
$$
这项结论对未假定 Gaussian 的真实切线成立。

## 含固定零质量原子的无限谱

固定一个紧质量区间 $I=[u,v]$（$0\le u<v$）、$c_0>0,c_1>0,\gamma\ge0$。令 $\xi$ 遍历 $I$ 上的概率测度，候选二点取为 $\gamma\delta_0+c_0Y_0+c_1\int Y_m\xi(dm)$，最后除以它在原磁化率单位立方体中的质量作统一归一化。该归一化随 $\xi$ 连续且严格正。存在概率测度弱拓扑的**剩余集**，使有该二点的每一条实际切线都是 Gaussian，尽管 $\int_1^\infty K(r)dr=\infty$。这个剩余集还可要求 $\xi$ 无原子且在 $I$ 上满支撑。

证明取磁矩确定用的可数稠密四磁探针。对每个探针与每个 $k$，有实际切线带上述二点且四点缺口绝对值 $\ge1/k$ 的 $\xi$ 构成闭集：在紧致的实际切线族取子极限，并用混合矩收敛。该集合没有有限原子测度，因这给含零质量的有限谱；而有限原子测度在 $\mathcal P(I)$ 稠密。因此它是无处稠密集。作可数并的补集，所有固定四磁探针通过连续性均满足 Wick，再用原 Ising 高阶缺口界。满支撑条件由每一有理开区间取正质量的可数开稠密条件给出。无原子条件也是稠密 $G_\delta$：有尺寸 $\ge1/n$ 的原子的测度构成闭集（从原子位置取收敛子列），且无原子测度可由把每个点质量散至任意小区间来弱逼近。Baire 定理允许同时满足这两项。

对这些实际实现的谱，按质量分辨的[原格局部候选][stress]已给同一磁子列上一切固定磁阶的完整一次平移 Ward，包括重叠源。在无原点接触时，[未经补偿的分裂通量][split]则有非单质量两窗环流失败。这里的剩余性属于所指定的**候选协方差空间**。尚未证明原模型实现其中任一给定成员，也未证明该集在实际协方差像中相对稠密。结论不覆盖任意预先指定的连续谱。

[single]: single-mass.md
[finite]: finite-spectrum.md
[analytic]: https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/higher-point-analyticity.md
[higher]: https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/euclidean-tangent-field.md
[compact]: https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/compactness-route.md
[stress]: https://github.com/TheorySwampland/ising-model-cache/blob/32bab4ef6321559f516090e46407660310561a39/research/critical-3d-ising-stress-renormalization/work/spectral-contact.md
[split]: spectral-window.md

[native]: https://github.com/TheorySwampland/ising-model-cache/blob/32bab4ef6321559f516090e46407660310561a39/research/critical-3d-ising-stress-renormalization/work/tangent-four-point.md
[sus]: https://github.com/TheorySwampland/ising-model-cache/blob/32bab4ef6321559f516090e46407660310561a39/research/critical-3d-ising-stress-renormalization/work/susceptibility-shear.md
