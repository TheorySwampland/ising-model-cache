# 临界磁化在长细管上的容量界

沿用[薄管的条件预测](thin-tube-prediction.md)。先固定 $0<\epsilon<1$，管内读出所有普通自旋，横截面为 $[-\epsilon R,\epsilon R]^2$，轴向无限长。令
$$
 V_R(x,\epsilon)=E\!\left(E[\sigma_{\lfloor Rx\rceil}\mid
       \sigma_{T_{\lfloor\epsilon R\rfloor}}]^2\right),
 \qquad T_w=\{j:\max(|j_2|,|j_3|)\le w\}.
$$
对轴外任一紧集 $E$ 及充分小的 $\epsilon$，有
$$
         \limsup_{R\to\infty}\sup_{x\in E}
             V_R(x,\epsilon)/q_R\le C_E/\log(1/\epsilon).               \tag{1}
$$
此处先送格半径趋于无穷。联合趋零但没有速率的 $w_R/R$ 用上一稿的结论。此界允许读数使用全部非线性信息。

在沿某列原半径出现单一质量切核 $K(x)=A e^{-m|x|}/|x|$ 时，固定 $\epsilon$ 的极限为一个外域 Dirichlet 问题的准确解。特别在库仑切向，按 $q_R$ 归一后 $A=1$，取 $x=e_2$，有
$$
 \lim_{\epsilon\downarrow0}\log(1/\epsilon)
      \lim_{R\to\infty\ {\rm 沿该列}} V_R(e_2,\epsilon)/q_R=\pi/2 .       \tag{2}
$$
此时一个线性磁化读数就能达到对数主项。若原二点具有库仑固定振幅 $A_0$，把 (2) 的分母换成 $1/R$，极限即 $\pi A_0/2$。

## 对混合质量统一的上盖

记 $C_\epsilon=\mathbb R\times[-\epsilon,\epsilon]^2$。在每个半径取任一中心化、$L^2$ 范数至多一的管内函数。外域的响应极限 $u$ 由四个围住管的半空间控制。用[半空间反射及按质量拼接 (3)–(6)](thin-tube-prediction.md)，只将反射面平移到管的四个侧面，得到 $u=\int u_m\,\nu(dm)$。每个 $u_m$ 在 $\mathbb R^3\setminus C_\epsilon$ 上满足 $(m^2-\Delta)u_m=0$。写 $e_m$ 为外域的 $\int(|\nabla u_m|^2+m^2|u_m|^2)$，则 $\int e_m\,d\nu\le2$。对应的 $\nu$ 采用 $G_m=e^{-m|x|}/(4\pi |x|)$ 规范。

可将 $u_m$ 延拓成全空间的 $v_m$，满足 $\int(|\nabla v_m|^2+m^2|v_m|^2)\le C e_m$，常数独立于 $\epsilon,m$。具体地，在每个垂直于轴的截面，以固定方环 $[-2,2]^2\setminus[-1,1]^2$ 的 Lipschitz 延拓缩放到半径 $\epsilon$，保持外部原值。可取同时有界于 $L^2,W^{1,2}$ 的线性延拓，先减去环平均、填入后再加回，二维 Poincaré 将横向梯度费用控制于环上梯度自身。二维 $L^2$ 控制同样支付质量项及轴向弱导数，因为该算子与轴向差分交换。零质量时延拓位于 $\dot H^1$ 的 $L^6$ 代表：外部由半空间 Sobolev 界，内部的同一横向反射延拓可取在 $L^6$ 也有界。因而 $T_m=(m^2-\Delta)v_m$ 是支撑于闭管的有限能量分布。

令 $r$ 为到轴的距离，固定 $r_0<\operatorname{dist}(E,\ell)/4$。令 $\psi$ 在 $r\le2\epsilon$ 为一，在 $r\ge r_0$ 为零，中间取对数线性。函数 $w(y)=\psi(r)G_m(x-y)$ 在闭管邻域内等于点源 Green 势。于是 $u_m(x)=\langle T_m,w\rangle$。具体可先将点源用光滑概率核平滑，比较平滑势与乘上 $\psi$ 的平滑势。两者的差在闭管邻域消失，可在能量范数中由外域紧支测试逼近。全空间能量解的唯一性给平均后的恒等式，再由离开点源处的导数控制令平滑半径趋零。对偶能量界给
$$
 |u_m(x)|^2\le C e_m \int (|\nabla w|^2+m^2 |w|^2)
        \le C_E e_m (1+m)^2 e^{-c_E m}/\log(1/\epsilon).
$$
在固定横截面上，Green 势及其梯度沿整条轴分别受 $C_E e^{-c_E m}(1+|y_1|)^{-1}$ 及其 $C_E(1+m)$ 倍控制。径向有 $\int_{\mathbb R^2}|\nabla\psi|^2=2\pi/\log(r_0/(2\epsilon))$、$\int\psi^2=O_{r_0}(\log^{-2}(1/\epsilon))$。最后对质量用 Cauchy–Schwarz；$\int (1+m)^2e^{-c_E m}d\nu$ 在所有切向统一有界，因为 $\int e^{-tm}d\nu=4\pi t K(te_1)$ 于固定 $t>0$ 有统一上盖。这证明 (1)。

## 单质量时的等式

以下把切核写作 $K(y)=A e^{-m|y|}/|y|$，定义实能量
$$
     \mathcal E(v)=\frac1{4\pi A}\int (|\nabla v|^2+m^2v^2).
$$
零质量时取齐次空间的 $L^6$ 代表。对 $x$ 在闭管以外，有
$$
 \lim_R V_R(x,\epsilon)/q_R =
 \inf\{\mathcal E(v):v=K(x-\cdot)\ {\rm 在}\ C_\epsilon^\circ
                      \ {\rm 几乎处处}\}.                              \tag{3}
$$
证明上界时，格上整体 Cauchy–Schwarz 给 $|\int uf|^2\le\iint f(y)K(y-z)f(z)\,dy\,dz$，先对所有体测试取共同子列。按 Riesz 对偶，$u$ 在全空间有 $\mathcal E(u)\le1$；外域的表示与此分布在开集上相同。由反射不等式它在管外满足 $(m^2-\Delta)u=0$。记 $\mathcal H_C$ 为具有这项外域性质的全空间能量函数闭子空间。管内光滑紧支源的势 $K*f$ 在 $\mathcal H_C$ 中稠密。事实上对 $u\in\mathcal H_C$，电荷 $(m^2-\Delta)u/(4\pi A)$ 属于对偶能量空间并支撑在闭管。将电荷作趋于恒等的收缩使其支撑进入开管，用三维球形截断将其轴向支撑截短，再以紧支光滑核磨光，得到能量收敛。齐次情形中半径 $L$ 的光滑截断在 $\dot H^1$ 上一致有界，由 $\|\nabla\chi_L\|_3\le C$ 与 Sobolev 即得；对偶和紧支测试稠密性给所需截断收敛。

在此子空间上，点评价 $u\mapsto u(x)$ 的平方范数恰为右边的最小能量。确实其代表是任一合格 $v$ 到 $\mathcal H_C$ 的投影：在稠密测试 $u=K*f$ 上，能量内积为 $\int vf=u(x)$，投影余量恰是在开管消失的函数。取格上最优后验为单位读数就得到 (3) 的上界。反向，对每个管内光滑 $f$，其实际线性磁窗与目标的归一协方差趋于 $(K*f)(x)$，该窗方差趋于对应能量。逐个取限再在这些窗上取上确界即得等号。仅使用二点切核及原 Markov 分隔，无需假定高阶矩高斯。

## 对数系数

对单质量切向，写 $F(s)=K(x-se_1)$。在 (3) 用 $v(y)=\psi(r) K(x-y)$；有
$$
 \limsup_{\epsilon\downarrow0}\log(1/\epsilon)\inf\mathcal E(v)
                      \le (2A)^{-1}\int_{\mathbb R} F(s)^2\,ds .
$$
只有横向截断梯度贡献主项：以 $dr/r$ 积分时，$\int_\mathbb R K(x-(s,r\omega))^2 ds$ 等于 $\int F^2+O_E(r)$，对角方向 $\omega$ 一致（常数在此可依 $m$）。另外两项由 $\int\psi^2=O(\log^{-2})$ 与 Cauchy–Schwarz 给 $o(1/\log)$。

为证下界，任取实 $h\in C_c^\infty(\mathbb R)$，在小管内放电荷 $h(s)\epsilon^{-2}\eta(y_\perp/\epsilon)\,ds\,d^2y_\perp$，$\eta$ 为支撑在横截面中的固定非负光滑概率密度。其与目标的协方差趋于 $\int h F$，自身能量为
$$
       2A\log(1/\epsilon)\int h(s)^2ds+O_{h,\eta,m}(1).
$$
沿轴间距 $|s-t|\le\epsilon$ 的费用有界，由换元及三维 $1/|y|$ 的局部可积性；在 $\epsilon<|s-t|\le1$，用 $1/|s-t|$ 代替横向平均核的误差积分有界，因几何误差至多 $C\epsilon^2/|s-t|^3$，质量指数产生有界误差。轴向自相关在零处等于 $\int h^2$，一步差为 $O_h(|s-t|)$。其余间距贡献有界。取线性预测并以 $h$ 在 $L^2$ 中逼近 $F$，得到相同下界。于是一般系数是 $(2A)^{-1}\int F^2$，库仑规范与单位深度给 $\pi/2$。这些系数描述先取连续切向、再收细管的次序；固定格宽轴线的最优线性常数另见[完整轴线的 Fourier 估计](observed-spin-line.md)。

## 齐次非库仑切向的线性下界

假设沿一列 $R$，原二点按 $q_R$ 归一的切向是 $K(y)=A|y|^{-p}$，$1<p\le3/2$。仍让 $x$ 在轴外；置 $F(s)=K(x-se_1)$，$\eta$ 为支于开单位横截面的光滑概率密度。那么
$$
 \liminf_{\epsilon\downarrow0}\epsilon^{1-p}
    \liminf_{R\to\infty\ {\rm 沿该列}} V_R(x,\epsilon)/q_R
 \ \ge\ \frac{\int_{\mathbb R} F^2}{A\,c_{p,\eta}},\qquad
 c_{p,\eta}=
 \frac{\sqrt{\pi}\,\Gamma((p-1)/2)}{\Gamma(p/2)}
 \iint \eta(a)\eta(b)|a-b|^{1-p}\,da\,db .                             \tag{4}
$$
候选固定幂若成立，则可取全列，且本规范下 $A=1$。沿用前一节横向密度为 $\epsilon^{-2}\eta(y_\perp/\epsilon)$ 的磁窗。先取原格极限：目标协方差和窗口方差分别收敛到切核对应的积分，由离点一致收敛、对角邻域的统一可积性得到。再缩横截面，协方差趋于 $\int hF$。对自身方差以 $s-t=\epsilon u$ 换元，乘以 $\epsilon^{p-1}$，即得到
$$
 A\iiint \eta(a)\eta(b)(u^2+|a-b|^2)^{-p/2}
             \left[\int h(s)h(s-\epsilon u)\,ds\right]du\,da\,db .
$$
方括号绝对值不超过 $\|h\|_2^2$。其余因子可积：轴向无穷远用 $p>1$，近重合处用 $p<3$。支配收敛及一维积分给出 $A c_{p,\eta}\int h^2$。用该磁窗线性预测并取 $h\to F$ 的 $L^2$ 逼近，得到 (4)。对这类含连续质量谱的切向，(4) 与 (1) 之间仍有幂次与对数的间隙。
