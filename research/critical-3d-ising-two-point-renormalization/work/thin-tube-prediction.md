# 无限长细管对临界磁场的预测

在三维最近邻临界零场无限自由态取 $q_R=G(\lfloor R\rfloor e_1)$。给定整数 $w_R\ge0$、$w_R/R\to0$，观察
$$
 T_R=\{j\in\mathbb Z^3:\max(|j_2|,|j_3|)\le w_R\},\qquad
 \mathcal T_R=\sigma(\sigma_j:j\in T_R).
$$
读数保留管内所有自旋的原始联合律。对任何与轴 $\ell=\mathbb R e_1$ 相距为正的紧集 $E$，有
$$
 \sup_{x\in R E\cap\mathbb Z^3}
       \frac{\operatorname{Var}(E[\sigma_x\mid\mathcal T_R])}{q_R}
                           \longrightarrow0 .                           \tag{1}
$$
特别地，即使细管宽度只比半径少一个任意缓慢发散的因子，最大判决成功率仍是 $1/2+o(\sqrt{q_R})$。同一目标到完整的坐标格面距离为 $R$ 时，该面的预测方差恰为 $G(2R e_i)\asymp q_R$。[整面与有限点的预测](plane-spin-budget.md)

记 $X_R(f)=(R^3\sqrt{q_R})^{-1}\sum f(j/R)\sigma_j$。对固定紧支光滑磁窗 $f_1,\ldots,f_k$ 及任一固定 Lipschitz 函数 $\Phi$，有
$$
 \operatorname{Var}\big(E[\Phi(X_R(f_1),\ldots,X_R(f_k))\mid\mathcal T_R]\big)
                             \longrightarrow0 .                         \tag{2}
$$
这给每个宏观磁场子列同一先验与条件弱极限，精确意义为每个有界 Lipschitz 测试的条件期望在均方回到原均值。此前整轴的一步影响求和给 $O(Rq_R)$ 的宏观上盖；(1)–(2) 包括库仑分支、一般质量谱及整个增长管径。[整轴的逐点揭示估计](observed-spin-line.md)

## 四个半空间的反射界

列明输入。$\chi_R\asymp R^3q_R$，原核按 $q_R$ 归一后在每个离零紧环等度连续，所有子列有进一步的局部一致极限 $K$。在真尺度中取定性旋转及协方差的正质量表示，
$$
 K(x)=\int_{[0,\infty)} \frac{e^{-m|x|}}{4\pi |x|}\,\nu(dm)
                         \quad(x\ne0).
$$
这里只在每条切向上用此表示，允许各自的 $\nu$ 不同，$\nu$ 的质量也可以无限大。原格滑动界给 $K(x)\le C|x|^{-2+\eta}$ 于小距离、$K(x)\le C/|x|$ 于大距离；故 $\nu([0,M])$ 至多多项式增长，体协方差无对角接触原子。所用的定性旋转来自 Qiu 的预印本，面积与格梯度估计及质量表示的来源见以下引文。[原格尺度比较](../../critical-3d-ising-uniqueness-source-flow/work/separator-scale-rigidity.md) · [角向输入与格梯度](ball-inversion.md) · [正质量表示与面反射范数](../../critical-3d-ising-lorentzian/work/mass-resolved-boundary.md)

让 $Y_R\in L^2(\mathcal T_R)$ 为任意中心化实变量，$\|Y_R\|_2\le1$。在 $\mathbb R^3\setminus\ell$ 定义格胞读数 $u_R(v)=E[Y_R\sigma_{\lfloor Rv\rceil}]/\sqrt{q_R}$。考虑半空间 $H=\{s v_j>0\}$，其中 $j=2,3$、$s=\pm1$。对支撑紧含于 $H$ 的测试，取相应的格面 $s x_j=w_R$；整条管在它的闭负侧。给定该面自旋后，正侧条件均值等于给定整个闭负侧的条件均值，两侧互为反射。这是原最近邻 Gibbs 态的分隔性质，对局部读数先取对称自由盒耗尽，由 Ding–Song–Sun 的条件边界影响比较控制远边界；再以有限柱函数在闭负侧的 $L^2$ 稠密性传给一般读数，详见下引的平面证明。故对在正侧的任一线性磁量 $Z$，
$$
                |E[Y_R Z]|^2\le E[Z\,\theta_R Z],                      \tag{3}
$$
$\theta_R$ 为该面反射。应用于一枚自旋及两枚自旋的差，右端只含正深度的镜像二点。用离点格梯度，$u_R$ 在 $H$ 的每个紧集有界，且相邻两位置的模连续性由 $C(|v-v'|+R^{-1})^{1/2}$ 控制（取覆盖紧集的有限小球）。因而可沿共同子列在轴外局部一致地得到连续 $u$。将 (3) 用于 $Z=X_R(f)$、$f\in C_c^\infty(H)$，得
$$
     |\textstyle\int u f|^2\le \iint \overline{f(x)}K(x-\theta y)f(y)\,dx\,dy .       \tag{4}
$$
允许复化；按实 Hilbert 空间先证，再将表示复化即可。这里 $\theta$ 是 $H$ 的边界反射。即使 $Y_R$ 是随尺度重新选择的最优非线性统计量，四个半空间仍给同一个 $u$。[原平面 Markov 性及无限体传递](../../critical-3d-ising-lorentzian/work/stopped-plane-prediction.md)

## 在重合区域按质量识别响应

在一个 $H$ 内写 $x=(z,t)$、$t>0$，横向频率为 $k\in\mathbb R^2$，$\omega=(|k|^2+m^2)^{1/2}$。对镜像核取横向 Fourier 变换，(4) 的右端成为
$$
 \int \left|\int_0^\infty e^{-t\omega}\widehat f(k,t)\,dt\right|^2
        d\gamma,\qquad d\gamma=\frac{d^2 k}{(2\pi)^2}\frac{\nu(dm)}{2\omega}.
$$
Hilbert 空间中的 Riesz 表示给一枚 $a_H\in L^2(d\gamma)$、$\|a_H\|\le1$，使
$$
 u(z,t)=\int u_{H,m}(z,t)\,\nu(dm),\qquad
 u_{H,m}(z,t)=\int e^{ik\cdot z-t\omega}
          \frac{a_H(m,k)}{2\omega}\frac{d^2k}{(2\pi)^2}.                \tag{5}
$$
可取实对称代表。在紧含 $H$ 的球上，(5) 可任意次微分。对 $0<c<t$，各固定阶导数在质量变量中以 $e^{cm}$ 加权仍绝对可积，直接由 Cauchy–Schwarz、指数核和 $\nu$ 的多项式增长。对 $\nu$-几乎所有 $m$，$(\Delta-m^2)u_{H,m}=0$。由横向 Plancherel 并积分 $t$，
$$
 \int\nu(dm)\int_H (|\nabla u_{H,m}|^2+m^2|u_{H,m}|^2)\,dx
                =\tfrac12\|a_H\|^2\le\tfrac12.                         \tag{6}
$$
质量零时也没有任意的常函数项：可先用有界的离零动量截断，再在半空间边界偶反射，用三维齐次 Sobolev 不等式；各质量分量属于 $L^6(H)$，其范数由齐次能量控制。

两个半空间相交时，在交内对同一函数 $u$ 作用 $\Delta^n$。由 (5) 得到对任一内点 $x$ 和所有 $n\ge0$，
$$
 \int m^{2n}\,[u_{H,m}(x)-u_{H',m}(x)]\,\nu(dm)=0 .
$$
括号定义的差测度有指数矩。将它偶延拓到整条质量轴，奇矩自动为零；Fourier 变换在零的邻域解析且所有 Taylor 系数为零，故差测度为零。在每个交叠区域取可数稠密点，然后用各质量分量在内点的连续性，即得共同满测集，在其上全部 $u_{H,m}$ 能拼成 $\mathbb R^3\setminus\ell$ 上的单一函数 $u_m$。这一步处理了从不同方向观察时的谱系数可能不同的问题。

## 轴上的奇点可去

对上述每个 $m$，(6) 给整条轴外的有限 Dirichlet 积分，且 $u_m\in L^6$。任何有限轴段的三维 Newton 容量为零。具体地，在横向半径 $\epsilon^2$ 以内取一、$\epsilon$ 以外取零，中间按半径对数线性插值；限于固定轴向紧区间，该截断的梯度平方积分为 $O(1/|\log\epsilon|)$。对局部测试先避开细管再取极限，$u_m$ 的分布梯度仍是原来的 $L^2$ 梯度（含截断梯度的误差由 $L^2_{\rm loc}$ 和上述能量界控制）。同样在弱方程中用此截断，得到全空间 $(\Delta-m^2)u_m=0$。Fourier 变换表明 $m>0$ 时只有零解；$m=0$ 时只可能为多项式，而 $L^6$ 排除非零多项式。因此 $u_m=0$，再由 (5) 得 $u=0$。

若 (1) 失败，可在某列上取违例的 $x_R$，令 $Y_R$ 为该点的条件均值除以其标准差。紧性与 (3) 使相应 $u_R(x_R/R)$ 趋于零，与违例下界矛盾。对宏观窗，轴外由局部一致收敛得到同一结论；与轴相距小于 $\epsilon$ 部分的方差至多 $C_f\epsilon^2+o(1)$，因为支撑体积分数为 $O(\epsilon^2)$，每行原协方差总和至多 $C_f\chi_R$。遂有 $\|E[X_R(f)\mid\mathcal T_R]\|_2\to0$。

对一般 $\Phi$，依次揭示管内自旋。固定已有历史，下一自旋钉为正、负后，对两 Gibbs 条件律用单调耦合。$\Phi$ 条件均值之差的绝对值，至多为正窗口 $X_R(g)$ 条件均值之差乘 Lipschitz 常数，其中固定非负光滑 $g$ 上盖 $\sum_i |f_i|$。这对每个已有历史都成立。对两个 Doob 鞅逐步比较增量平方，用同一下一自旋的条件方差作权，得到
$$
 \operatorname{Var}E[\Phi\mid\mathcal T_R]
       \le \operatorname{Lip}(\Phi)^2\,\operatorname{Var}E[X_R(g)\mid\mathcal T_R].
$$
先对有限名单作比较，再用 $L^2$ 鞅收敛揭示全部站点，即得 (2)。它同时给出：沿任何有极限的子列，一切有紧极限的细管报告均与整个宏观磁场独立。这里使用的是同一份构形的典型答案；强制所有自旋取正的响应可以达到另一量级。[远线段硬钉正的原格下界 (4a)](line-nonlinearity.md)
