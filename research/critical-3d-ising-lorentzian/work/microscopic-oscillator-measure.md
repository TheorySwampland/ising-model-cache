# 任意固定宏观磁化柱函数的完整微观时间谱

给真实切片磁化的一枚有限带宽柱函数 $U_R=\phi(\mathbf X_f)$，把它的谱按振子强度加权，并以单步转移本征值 $r=e^{-H}$ 作变量。所得测度在原格微观能标上有一个与函数形状无关的谱分布。它精确等于零横动量原磁化的时间振子测度乘以柱函数的平均梯度平方。在正 Coulomb 振幅下，这还将先前的非线性振子余量定位到了正的格点能量，排除它在 $1\ll RH\ll R$ 内积累。[总强度的相邻层张量恒等式](nonlinear-magnetic-oscillator.md)

## 固定层距的可积反射差

记 $n\ge1$ 为固定整数，$\Delta_x=\sigma_{n,x}-\sigma_{0,x}$，$S_x=(\sigma_{n,x}+\sigma_{0,x})/2$。上一份推导中的系数为 $\theta_x=f(x/R)/(R^2\sqrt{h_R})$，$\delta_R=(R^2h_R)^{-1}\to0$，$f$ 实光滑紧支撑。对 $g$ 记系数为 $\psi_x$，对任一切片源以 $\Delta X_R(f)$ 表示两层差。下式允许 $B_R$ 是随 $R$ 变化的复函数，只要它依赖于关于 $n/2$ 反射的各对格点的无序自旋值和反射面上的自旋，且 $|B_R|\le1$。对于柱函数的证明只用有限多个这样的输入。有
$$
 \delta_R^{-1} E[B_R\Delta X_R(f)\Delta X_R(g)]
      =L_n\left(\int f g\,d^2x\right)E B_R+o(1),\quad
 L_n=2\sum_{z\in\mathbb Z^2}[G(0,z)-G(n,z)]. \tag{1}
$$
$L_0=0$。误差对所有这类 $B_R$ 一致。

首先 $E\Delta_x\Delta_y=2[G(0,x-y)-G(n,x-y)]\ge0$。若给定有限反射对称自由盒内全部无序自旋对，则异号站点取差变量 $d=(\sigma-\sigma^\theta)/2$，其符号在异号站点的诱导图上服从耦合 $2\beta_c$ 的零场自由 Ising。确实，一对不跨面的镜像键相加只留下同号均值间或异号差间的铁磁耦合；中面的跨面键只辨同号与异号，固定点上的自旋也不产生差场。因此条件二点非负，且
$$
              |E[B_R\Delta_x\Delta_y]|\le E\Delta_x\Delta_y . \tag{2}
$$
固定有限输入后耗尽对称自由盒即可使用原临界态；对全部无序对函数再用有界柱逼近。(2) 不要求判断折叠图是否有无穷簇。时间法向二阶差和反射给 $G(0,z)-G(n,z)\le C n^2(1+|z|)^{-3}$ 于 $|z|\ge Cn$，因而 (1) 的行和可积。[法向二阶差与原时间层差](rotation-spectral-reserve.md#由有限层差逼近真正的剩余振幅)

将 (1) 中 $y=x+z$ 的和截在 $|z|\le K$，由 (2)、$\sum_x|\theta_x\psi_{x+z}|\le C\delta_R$，所丢的绝对质量除以 $\delta_R$ 至多为 $C\sum_{|z|>K} E\Delta_0\Delta_z$。对每个保留的固定 $z$，有
$$
 \delta_R^{-1}\sum_x\theta_x\psi_{x+z}\,\Delta_x\Delta_{x+z}
           \ \longrightarrow\ \left(\int f g\right)E\Delta_0\Delta_z
              \quad\text{于 }L^1 .
$$
这是原态沿两个横向平移的加权遍历平均。也可把两个 $\Delta$ 展开成四项原自旋乘积。由 Lebowitz 不等式，两枚固定局部偶乘积的水平平移协方差绝对值至多 $C_{n,z}(1+|y|)^{-2}$，所以平均的方差为 $O_{n,z}(R^{-2}\log(2+R))$。乘回 $B_R$ 并先送 $R$、再送 $K$，证明 (1)。

## 插入非线性函数的层差

取两组切片源 $f_i,g_j$ 以及有界的一阶、二阶导数的光滑函数 $\phi,\psi$。令 $U_R=\phi(\mathbf X_f)$、$V_R=\psi(\mathbf X_g)$，并设
$$
\begin{split}
 C_R(n)&=\langle U_R\Omega,T^n V_R\Omega\rangle ,\\
 I_R&=\sum_{ij}\langle f_i,g_j\rangle_{L^2(\mathbb R^2)}
           E[\overline{\partial_i\phi(\mathbf X_f)}
                         \partial_j\psi(\mathbf X_g)] .
\end{split}
$$
在此处可取函数本身有界。原格的时间反射给
$$
 2[C_R(0)-C_R(n)]
      =E[(\overline{U_R(n)}-\overline{U_R(0)})(V_R(n)-V_R(0))].
$$
以两层磁化的算术中点 $\mathbf M_f,\mathbf M_g$ 作 Taylor 展开。有 $\|\Delta X_R(f)\|_p\le C_f\sqrt{p n\delta_R}$，$p\ge2$：两层差是 $n$ 份竖键梯度，加权竖流的平方和为 $n\sum_x\theta_x^2$；原零场的全指数梯度界即给此式。因此乘积只留一次导数时误差为 $O_{n,\phi,\psi}(\delta_R^{3/2}+\delta_R^2)$。系数 $\overline{\partial_i\phi(\mathbf M_f)}\,\partial_j\psi(\mathbf M_g)$ 只读无序对。用 (1) 把两枚增量换成确定协方差，再用同一增量矩界将系数的期望换回同一层，得到
$$
       \delta_R^{-1}\,2[C_R(0)-C_R(n)]=L_n I_R+o_n(1). \tag{3}
$$
在每个固定层距这一步均无高斯假设。[Fröhlich、Simon、Spencer，定理 2.1 的离散梯度指数界](https://math.caltech.edu/SimonPapers/65.pdf)

## 微观谱及两种能标之间的质量

以下取 $U_R=V_R$，$\phi$ 为上篇所述紧支撑有限 Fourier 测度的反变换。沿任一切片场收敛子列写 $I_\phi=\lim I_R$。在 $r=e^{-H}\in[0,1]$ 上放置正测度
$$
 d\mathcal N_R^\phi(r)=\delta_R^{-1}(r^{-1}-r)\,
                   d\langle U_R\Omega,P_r U_R\Omega\rangle .
$$
令 $\nu_c$ 是原临界零横动量的 Stieltjes 振子测度，其变量 $t=r+r^{-1}-2$，$r_*\nu_c$ 记它在 $[0,1]$ 上的推前。则
$$
                 \mathcal N_R^\phi \ \Longrightarrow\ I_\phi r_*\nu_c .
                 \tag{4}
$$
对 $m\ge1$，左边的 $m$ 次矩等于 $\delta_R^{-1}[C_R(m-1)-C_R(m+1)]$。由 (3) 其极限是 $I_\phi(L_{m+1}-L_{m-1})/2=I_\phi F_m$，$F_m=\sum_z[G(m-1,z)-G(m+1,z)]$。这些恰是 $r_*\nu_c$ 的正次矩。零次矩由相邻两层的逆转移张量式给 $\gamma I_\phi$，与同一 $\nu_c$ 的零次矩相同。区间紧，全部矩决定这份有限正测度。若切片律尚未取子列，对每个连续权 $w(r)$ 仍有 $\int w\,d\mathcal N_R^\phi-I_R\int w\,d(r_*\nu_c)\to0$；证明只用 $I_R$ 有界与多项式一致逼近。[原轴测度及其精确层矩 (11)–(13)](rotation-spectral-reserve.md) · [非线性零次矩](nonlinear-magnetic-oscillator.md)

当 $Rq(R)\to A_c>0$，取 $h_R=q(R)$。极限微观谱在 $H=0$ 的原子恰为 $4\pi A_c I_\phi$，在 $H=\infty$ 没有原子。由真实磁化的 GFF 切片极限，先固定 $RH\le B$ 再令 $B\to\infty$ 的振子质量也恰为 $4\pi A_c I_\phi$。所以对任意 $b_R\to\infty,\ \epsilon_R\downarrow0$，
$$
 \mathcal N_R^\phi\{\,b_R\le RH,\ H\le\epsilon_R\,\}\longrightarrow0 .
 \tag{5}
$$
确实，对连续截点先取固定 $B$ 和固定 $\epsilon>0$，右侧区域包含在 $H\le\epsilon$ 中并排除 $RH\le B$。依次用 (4) 与宏观谱收敛，然后令 $\epsilon\downarrow0,\ B\uparrow\infty$。微观正能的固定连续窗口 $[a,b]\subset(0,\infty)$ 则带有真实的极限振子质量 $I_\phi\nu_c\{a\le-\log r(t)\le b\}$。这些窗口耗尽时总和正好为 $(\gamma-4\pi A_c)I_\phi$。例如一枚固定余弦磁化的余量由格点偶态支付。另一方面，原格平方恒等式可使随尺度改变的成对探针从式 (5) 的中间能量返回固定低偶窗。两项各自测量固定柱函数与增长探针族的不同矩阵元；现有等式仍未把该成对返回下盖到一枚固定线性磁探针。[固定宏观谱与其权重](nonlinear-magnetic-oscillator.md#正-coulomb-振幅的偶奇能谱余量) · [实际中间奇态的返回](intermediate-odd-return.md)
