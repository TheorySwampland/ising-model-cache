# 从宽程加键的磁化率读出原四点振幅

设 $p_*=3/2$，$r=\lceil\xi_{\exp}\rceil$，$D=-m^{(3)}_\beta(0)$，$g=D/(r^3\chi^2)$。取 $k=\lceil r(1+\log r)\rceil$，令 $J$ 为 $0<|x|_\infty\le k$ 上的均匀概率。每个无序对 $i,j$ 增加无量纲耦合 $uJ(i-j)/\chi$，记新单层的零场磁化率为 $X_u$，$\epsilon=D/(k^3\chi^2)$。定义
$$
 j(y)=\tfrac18 {\bf1}_{[-1,1]^3}(y),\qquad
 c(u)=\tfrac12\sum_{m\ge1}u^m j^{*m}(0),\qquad c_*=c(1).
$$
卷积在 $\mathbb R^3$ 上取。$0<c_*<\infty$。在原模型趋于临界的全部温度上，$1/\chi$ 两侧均有
$$
 \frac{\chi}{X_{1-x\epsilon}}=(x+c_*+o(1))\epsilon
 \qquad(x>-c_*\text{ 固定}).                                          \tag{1}
$$
特别地，原四点振幅满足 $g=(1+o(1))(k/r)^3\chi/(c_*X_1)$。除了确定 $k$ 所需的原两点长度，右侧只用一次指定强度的加键和两个零场磁化率，具有确定的绝对归一化。该结论容许 $g$ 趋零或保持正下界。对 $0<u<1$ 固定，更有 $\chi/X_u=1-u+\epsilon c(u)+o(\epsilon)$。

同一模型在尺度 $R=k/\sqrt\epsilon$ 上给出质量已定的三维高斯自由场。对实 Schwartz 测试，以
$$
 \Phi_u(f)=(R^3\chi/\epsilon)^{-1/2}\sum_a f(a/R)\sigma_a
$$
取 $u=1-x\epsilon$，则全部混合矩收敛，极限协方差的 Fourier 乘子为
$$
                   (x+c_*+|\xi|^2/6)^{-1}.                           \tag{2}
$$
因而 $u=1$ 时仍有正质量。尺度 $R$ 及 $\Phi_u$ 的归一化中也可用 $\chi/(c_* X_1)$ 代替 $\epsilon$。以下始终在同一原温度添加指定键。[原四腿热导数与逐点二点比较](spread-response.md)

## 定剂量的首项

以下 $G_u,H_u,T_u$ 分别为加键后的二点、负四点和正六点 Ursell 核，后两者的逐根全和记为 $D_u,D_{6,u}$。无下标的量指原温度的初值。由原六点指数直径尾，近区的 Lee–Yang 插值和 $g\le C$，
$$
 D_6\le C (Kr)^{3/2}D^{3/2}+ C e^{-cK}r^6\chi^3
      \le C \chi D r^3 .
$$
末式取 $K=C_0(1+\log_+(1/g))$。同一 $K$ 给四点直径尾 $Ce^{-cK}r^3\chi^2$。因 $g=r^{-o(1)}$，将 $H(0,b,i,j)/D$ 当作概率时，四点直径除以 $k$ 依概率趋零，$i=j$ 的质量 $2\chi^2/D$ 也趋零。$P=G/\chi$ 满足 $E_P|a|^2\le Cr^2$。[六点近区插值](intrinsic-response.md) · [指数直径尾](finite-volume-zero.md)

记 $B_v=(I-vP*J)^{-1}$，$\bar G_v=B_v*G$，$\bar H_v=B_v^{\otimes4}H$。下文对平移不变的多点核以 $\|\cdot\|_1$ 表示固定一根、在其余标号取绝对和。各个完全对称核可任选固定标号。允许 $v$ 在任何固定紧区间 $[0,u_0]\subset[0,1)$ 内变化，$C_{u_0}$ 吸收下述有界传播因子。四腿热比较给 $G_v\le\bar G_v$、$H_v\le\bar H_v$，并给 $D_v\le D/(1-v)^4$。二点行和误差满足 $\|\bar G_v-G_v\|_1\le C_{u_0}\chi\epsilon$，由原单层差分界用 $\|J\|_\infty\le Ck^{-3}$ 即得。

为把四腿上界精确到首项，先对六点的场导数作一次加键微分。以 $w=v/\chi$ 为无量纲新增总强度，有
$$
 \partial_w D_{6,v}\le 6 X_v D_{6,v}+10D_v^2,\qquad
 D_{6,v}\le C_{u_0}(D_6+D^2/\chi).
$$
确实，单条键场导数的线性项是八点 Ursell 核，由零场铁磁 Ising 的逐点交替符号可舍。乘积项的标号在两端分为 $1+5$ 或 $3+3$，逐根求和并对有向键乘 $1/2$，分别给系数 $6,10$。积分用 $X_v\le \chi/(1-v)$。这些微分可先在大自由盒进行，逐根取上确界时用全格各初量及行和上盖；耗尽后由可和支配取到全格积分式。[零场 Ursell 符号与单调性](thermal-deletion.md)

四腿精确微分比线性传播多两项损失。一项把某条腿上的 $\bar G_v$ 换成 $G_v$，逐根费用至多 $4\|\bar G_v-G_v\|_1D_v$。另一项是 $\tfrac12\sum_{i,j}J(i-j)T_v(\cdot,i,j)$，逐根费用至多 $\|J\|_\infty D_{6,v}/2$。四条腿的比较传播在固定 $u_0$ 前只有有界行和，$w$ 的积分长度至多 $1/\chi$。于是
$$
 0\le \|\bar H_v-H_v\|_1
     \le C_{u_0}D\left[\epsilon+ (r/k)^3\right]=o(D).              \tag{3}
$$
全格的二点微分为 $\partial_w G_v=G_v*J*G_v-S_v$，其中
$S_v(b)=\frac12\sum_{i,j}J(i-j)H_v(0,b,i,j)\ge0$。
以 $\bar H_v$ 定义 $\bar S_v$，由 (3) 再乘一次 $\|J\|_\infty$ 得 $\|\bar S_v-S_v\|_1=o(D/k^3)$。传播后两条外腿求和、内两腿作 $J$ 收缩，得到
$$
 (1-v)^2\sum_b\bar S_v(b)
 =\tfrac12\sum_{n\ge0}(n+1)v^n
    \sum_{b,i,j}H(0,b,i,j)\,(J*(P*J)^{*n})(i-j).                   \tag{4}
$$
每个内和乘 $k^3/D$ 后趋于 $j^{*(n+1)}(0)$。对 $n=0$ 直接用四点质量的直径集中并扣去 $i=j$。对 $n\ge1$，$k^3J^{*(n+1)}(\lfloor ky\rfloor)$ 在紧集上一致趋于连续卷积密度（两盒之交给 $n=1$，其余逐次作 Riemann 和），有限个 $P$ 步除以 $k$ 趋零。每项均有 $k^3\|J\|_\infty\le C$ 的上盖。

写 $F(v)=\chi/X_v$。有 $F'(v)=-1+\sum_b S_v(b)/X_v^2$，$X_v=(1+O_{u_0}(\epsilon))\chi/(1-v)$。积分 (4) 即得 $F(u_0)-(1-u_0)=\epsilon[c(u_0)+o(1)]$。以后还用该式在频率 $q=\xi\sqrt\epsilon/k$ 的版本。此时令 $V_v(q)=\widehat G_v(q)/\chi$，在固定 $u_0$ 前有
$$
 \frac1{V_{u_0}(q)}-\left(\frac1{\widehat P(q)}-u_0\widehat J(q)\right)
     =\epsilon[c(u_0)+o(1)].                                       \tag{5}
$$
为核对，Fourier 微分给左边对 $u_0$ 的导数 $\widehat S_{u_0}(q)/(\chi^2 V_{u_0}(q)^2)$。行和误差及卷积乘子使 $V_v(q)=(1+o(1))/(1-v)$。在 $v\le u_0$，$\sum_b(1-\cos(q\cdot b))\bar S_v(b)=o(D/k^3)$。事实上在四条腿展开 $B_v$，截去总步数大于 $M$ 的费用除以 $D/k^3$ 至多 $C\sum_{n>M}(n+1)^3u_0^n$，这里以 $\|J\|_\infty$ 上盖收缩。保留项中，原四点直径为 $o_{\mathbb P}(k)$，有限步磁位移为 $o_{\mathbb P}(k)$，新增键位移不超过 $k$（最大范数）。故根到 $b$ 的位移除以 $k$ 紧，而 $kq\to0$。结合 (3) 即得 (5)。

## 极点附近的误差可积

格盒的 Fourier 缺口与 $\|J\|_2^2\le Ck^{-3}$ 给 $\|J^{*m}\|_\infty\le Ck^{-3}m^{-3/2}$。例如在零频附近用均匀子盒给出的二次缺口积分，在其外留两次卷积作 $L^2$ 积分、其余因子几何衰减。连续盒同样给 $j^{*m}(0)\le C m^{-3/2}$。对任意 $v<1$，用 (4) 的四腿上界和前述格盒估计，得到
$$
 |\widehat S_v(q)|\le\|S_v\|_1
 \le C\chi^2\epsilon(1-v)^{-2}\sum_{n\ge0}(n+1)^{-1/2}v^n
 \le C\chi^2\epsilon(1-v)^{-5/2}.                                  \tag{6}
$$

固定 $x>0,\xi\in\mathbb R^3$，从 $u_0=1-\delta_0$ 延续 (5) 至 $v=1-x\epsilon$。记 $d_v=1/\widehat P(q)-v\widehat J(q)$ 及 $b_v=(1/V_v(q)-d_v)/\epsilon$。在 $\delta=1-v\ge x\epsilon$ 处有 $0\le d_v\le\delta+C_\xi\epsilon$。只要 $|b_v|\le c_*+2$，则 $1/V_v(q)\le \delta+(C_\xi+c_*+2)\epsilon$，由 (6) 和 Fourier 微分式，
$$
                       |b'_v|\le C_{x,\xi}\delta^{-1/2}.             \tag{7}
$$
固定温度 $v<1$ 时 $G_v$ 可和，$V_v$ 连续有界；从 (5) 的正初值出发，倒数有界亦排除 $V_v$ 首次到达零。初值 $b_{u_0}=c(u_0)+o(1)$。取 $\delta_0$ 足够小使 $2C_{x,\xi}\sqrt{\delta_0}<1$，连续延拓便在整个区间保持上述上盖。令温度趋临界再令 $\delta_0\downarrow0$，得 $b_{1-x\epsilon}\to c_*$。由 $E_P|a|^2\le Cr^2$、盒坐标方差 $(1+o(1))k^2/3$，此处 $d_{1-x\epsilon}/\epsilon\to x+|\xi|^2/6$。这证明 (1)、(2) 在 $x>0$ 处的磁化率与二点乘子极限。

对 $q=0$，GKS 与 $S_v\ge0$ 给 $-1\le F'(v)\le0$。所以 $F(1-x\epsilon)-x\epsilon\le F(1)\le F(1-x\epsilon)$，其中有限自由盒及其耗尽确保 $X_1=\lim_{v\uparrow1}X_v$。先取趋临界极限再取 $x\downarrow0$ 得 (1) 的端点结论，尤其 $X_1$ 在充分近临界的每个温度均有限。对任意频率，由逐点二点增键单调性，$|\widehat G_1(q)-\widehat G_{1-x\epsilon}(q)|\le X_1-X_{1-x\epsilon}$。右侧乘 $\epsilon/\chi$ 后极限为 $1/c_*-1/(x+c_*)$，随 $x\downarrow0$ 消失。这给出 (2) 在 $x=0$ 的乘子极限。

## 从二点到场的混合矩

归一化二点乘子绝对值至多 $\epsilon X_1/\chi=O(1)$。对格上采样的 Schwartz 测试作 Fourier 变换，用 Poisson 求和和支配收敛得到 (2) 的二次型。对非负测试及固定 $x>0$，用四腿上界和逐根求和，有
$$
 0\le-\kappa_4(\Phi_{1-x\epsilon}(f))
 \le C_f\frac{D\epsilon^2}{R^3\chi^2(x\epsilon)^4}
 =C_f x^{-4}\sqrt\epsilon .
$$
Lee–Yang 乘积随即给所有更高偶阶累积量趋零。对 $x=0$，在两剂量间用单调 FK 耦合，大簇按内部小簇的测试权比例挑选代表色，则磁化差的均方恰等于方差之差。该差在温度趋临界后、$x\downarrow0$ 时趋零。两侧非负测试的各阶矩由 GHS 与方差上界一致控制，故端点也有相应的全部高斯矩。把若干非负测试相加后极化，再以光滑快速衰减的非负上盖分解有符号测试，即得全部实 Schwartz 混合矩。[着色耦合与矩传递](spread-response.md)

## 再增键越过原逆磁化率

取 $b=1-\epsilon$ 作为新起点，$P_b=G_b/X_b$。在 $-c_*<x<0$ 固定时，从 $b$ 增至 $1-x\epsilon$ 等于以新磁化率计量的剂量 $a=(1-x)\epsilon X_b/\chi\to(1-x)/(1+c_*)<1$。关键在于任意偶概率卷积 $L$ 下，均有
$$
 \frac1{X_b^2}\sum_{t,i,j}H_b(0,t,i,j)(J*L)(i-j)\le C\sqrt\epsilon .
$$
确切地，用 $B_b^{\otimes4}H$ 上盖，(4) 在每项中只多一个 $L$。它保留返回核 $\|J^{*(n+1)}\|_\infty$ 的上盖，故 (6) 同一求和给分子 $C\chi^2\epsilon(1-b)^{-5/2}$；分母由 (1) 控制。现在从 $b$ 应用[逐点二点上盖与行和亏损 (1)](spread-response.md)，其中逐项的 $L=(P_b*J)^{*n}$。$a$ 与 1 相隔固定正数，故真实二点与 $X_b P_b*(I-a P_b*J)^{-1}$ 的行绝对和差至多 $C_x X_b\sqrt\epsilon$。结合 $b$ 处已证的 (1)、(2) 及 $\widehat J(\xi/R)\to1$，归一化后得到 $1/(x+c_*+|\xi|^2/6)$ 的同一极限。四阶总量由两次四腿比较上盖为 $(1-a)^{-4}(1-b)^{-4}D$，归一化后仍为 $O_x(\sqrt\epsilon)$。这证明 (1)、(2) 在超过原逆磁化率的剂量上仍成立。由增键单调性，固定 $x>-c_*$ 后再取 $x\downarrow-c_*$，有
$$
           \frac{\epsilon X_{1+c_*\epsilon}}{\chi}\longrightarrow\infty .
$$
这是趋临界列上的发散量级；该确切剂量处各个温度的磁化率可取扩充实数值。

由 (1) 从 $u=1$ 重新作二点卷积上盖，增键的磁化率发散阈值满足 $u_c\ge1+(c_*+o(1))\epsilon$。这些结果将原四点量标定为增键后的磁化率与长波质量。原最近邻模型在入口场 $h_0$ 上出现首次转折，仍需要控制原振幅 $gz^2$ 的正下界。
