# 局部热响应的动量分布与接触项

在三维最近邻、零场、精确临界的无限自由态，固定一个非零非负 $w\in C_c^\infty(\mathbb R^3)$。令 $a_x=w(x/R)$、$A=\sum_x a_x\sigma_x$、$V=E A^2$、$d_R=-\kappa_4(A)/V^2$，并记 $\chi_R=\sum_{\|x\|_\infty\le R}G(x)$。以下结论不以场极限存在或高斯为前提。

存在由原模型磁化及热响应确定的概率 $\mu_R$。任一固定宏观动量窗在一条子列上保有正质量，足以推出该子列的 Binder 缺口有正下界。原最近邻热斜率给出它的二阶动量矩。斜率中有可单独下界的自旋接触项，后者说明只控制这个无截断的矩会遇到什么困难。

## 几何与概率

将 $a$ 的支撑连同至少两层空白嵌入边长 $L\asymp_w R$ 的格点立方体，写 $N=L^3$。只在对这 $N$ 个位置作离散 Fourier 变换时识别两侧。全部自旋和关联仍取自无限体积自由态。置

$$
 g_x=E[A\sigma_x],\qquad b_x=a_xg_x,\qquad T=\sum_x b_x^2,
 \qquad K_{xy}=-\kappa_4(A,A,\sigma_x,\sigma_y).
$$

Lebowitz 不等式给 $K_{xy}\ge0$。对任意有号实磁源 $h$，Ding–Song–Sun 对任意实场的二点比较给 $\operatorname{Var}_{th}(A)\le \operatorname{Var}_0(A)$，因为 $a_x\ge0$。在 $t=0$ 求二阶导，得 $\sum h_x K_{xy}h_y\ge0$。有限支撑测试允许先在有限自由盒中证明后耗尽。实对称性也给出对复向量的半正定性。另一方面，$\sigma_x^2=1$ 与零场翻转对称性给出

$$
 K_{xy}=2g_xg_y-\operatorname{Cov}(A^2,\sigma_x\sigma_y),\qquad K_{xx}=2g_x^2 . \tag{1}
$$

这一步在普通单自旋 Ising 模型上成立。[Ding–Song–Sun，推论 1.3](https://arxiv.org/html/2107.09243v3#S1) · [仓内对四点正性的推导](../../critical-3d-ising-lorentzian/work/first-order-magnetic-cluster.md)

对 $k\in(2\pi/L)(\mathbb Z/L\mathbb Z)^3$ 定义

$$
 \mu_R(k)=\frac{1}{2NT}\sum_{x,y} a_xa_y K_{xy}e^{ik\cdot(x-y)} . \tag{2}
$$

由矩阵半正定、Fourier 正交及逐项非负，分别得到

$$
 \mu_R(k)\ge0,\qquad \sum_k\mu_R(k)=1,\qquad
 \mu_R(k)\le\mu_R(0)=\frac{d_R V^2}{2NT}\le\frac{d_R}{2}. \tag{3}
$$

最后一步用 $V=\sum b_x$ 和 Cauchy–Schwarz。也有方向相反的 $\mu_R(0)\ge c_w d_R$。实际 $V\asymp_w R^3\chi_R$、$T\asymp_w R^3\chi_R^2$。在支撑附近 $g_x\le C\chi_{CR}$，在 $w$ 有固定正下界的小球的同心半球内 $g_x\ge c\chi_{cR}$。固定倍数间 $\chi_{CR}\le C'\chi_{cR}$ 可由 Messager–Miracle-Solé 轴向比较直接逐壳得到，外壳各项由轴值 $G(\lfloor cR\rfloor e_1)$ 上盖，内盒中 $\|x\|_1\le cR$ 的各项由该轴值下盖。改变固定倍数及舍入只影响常数。[原格二点比较，Duminil-Copin–Panis 第 1 节](https://arxiv.org/html/2404.05700v2#S1)

特别地，对每个固定 $B>0$，在主频区取 $|k|\le B/L$，其频点数有仅依赖 $B$ 的上界。由于该窗包含零点，它的 $\mu_R$ 质量与 $d_R$ 常数倍可比。大尺度反常色散若能把这份概率的固定正量留在某个宏观频窗，便能从 (3) 得出非高斯子列；此处尚无这样的动力学下界。

## 最近邻响应与频率计数

仅给原图的有限组键加作用 $t\sum_{\langle xy\rangle}a_xa_y\sigma_x\sigma_y$，各无向键计一次。写 $\mathcal X_R(t)=E_t[A^2]/R^3$，这个局部倾斜在无限体积中可直接微分。若 $\lambda(k)=\sum_{j=1}^3(1-\cos k_j)$，由 (1)–(2) 有精确式

$$
 2T\sum_k\lambda(k)\mu_R(k)
   =\sum_{\langle xy\rangle}(b_x-b_y)^2+
      \left.\frac{d}{dt}E_t[A^2]\right|_{0}. \tag{4}
$$

确实，对 (2) 乘 $\cos k_j$ 并求和只保留第 $j$ 向的相邻对。再用 $2T-2\sum_x b_xb_{x+e_j}=\sum_x(b_x-b_{x+e_j})^2$ 和局部 Gibbs 微分即得 (4)。空白层保证周期计数与无限原格有限支撑的求和相同。

令 $m=\sum_k\lambda(k)\mu_R(k)$。至少一半质量落在 $\{\lambda\le2m\}$；若 $m=0$，全部质量在零点。在主频区 $\lambda\ge c|k|^2$，这个频窗最多有 $C(1+L^2m)^{3/2}$ 个点。因此由 (3)

$$
 d_R\ge c(1+L^2 m)^{-3/2} .
$$

$g=G*a$ 的一阶差分可移到 $a$ 上。由 $|\nabla a|\le C/R$ 及其固定尺度支撑，在 $a$ 和近邻的支撑上有 $|\nabla g|\le C\chi_R/R$。故 $\sum(b_x-b_y)^2\le C_w T/R^2$。令 $s_R=-\partial_t\mathcal X_R(t)^{-1}|_0=R^3(\partial_t E_t[A^2]|_0)/V^2\ge0$，使用 (4)、$V^2\asymp R^3 T$，便得到

$$
                       d_R\ge c_w(1+R^2s_R)^{-3/2}. \tag{5}
$$

因此全高斯反设要求 $R^2s_R\to\infty$。维数三在这里给出频点体积的指数 $3/2$；计数本身同时适用于其他维。

## 接触项与有界动量权

原格接触本身已给 $s_R\ge c_w/\chi_R$。在 $w$ 的正值小球内部取相邻对 $x,y$。展开 $\operatorname{Cov}(A^2,\sigma_x\sigma_y)$，所有有序乘积项都由第二 Griffiths 不等式非负。保留第一槽等于 $x$ 或 $y$ 的两个不交子和，得

$$
 \operatorname{Cov}(A^2,\sigma_x\sigma_y)
 \ge a_x[g_y-G(e_1)g_x]+a_y[g_x-G(e_1)g_y]
 \ge c_w[1-G(e_1)](g_x+g_y).
$$

两个方括号分别是非负关联的和。$1-G(e_1)>0$ 来自有限温度单点有限能。将 $\asymp R^3$ 枚内键按 $a_xa_y$ 加权相加，便有 $\partial_t E_t[A^2]|_0\ge c_w R^3\chi_R$，这给出所称下界。因而在任何 $\chi_R=o(R^2)$ 的分支，$R^2s_R$ 的发散已由接触支付。用 (5) 的未截断热斜率证明正常数，在该分支不能奏效。

保留有界动量权则有另一个确切判据。给定任一固定 $u>0$，令 $p(x-y)$ 是上述 Fourier 盒上乘子 $e^{-u L^2\lambda(k)}$ 的热核。由 $\sum_k e^{-uL^2\lambda(k)}\le C_u$ 和 (3)，

$$
 \begin{aligned}
 c_w d_R &\le \sum_k e^{-uL^2\lambda(k)}\mu_R(k)\le C_u d_R,\\
 \sum_k e^{-uL^2\lambda(k)}\mu_R(k)
 &=\frac{1}{T}\sum_{x,y}p(x-y)b_xb_y
 -\frac{1}{2T}\sum_{x,y}p(x-y)a_xa_y\operatorname{Cov}(A^2,\sigma_x\sigma_y). \tag{6}
 \end{aligned}
$$

第二行直接由 (1)–(2) Fourier 反演。热核在每点至多 $C_u/N$；固定格距以内的所有对在第一项中用 Cauchy–Schwarz 总计 $O_u(1/N)$，在第二项中由 $0\le\operatorname{Cov}(A^2,\sigma_x\sigma_y)\le2g_xg_y$ 有相同上界。故 (6) 确实消除了 (4) 中的微观接触费用。要得正常数仍须从最近邻结构证明在某批尺度上第二项比第一项少一份固定正量。这个差额与原 Binder 同阶，不能把有界动量投影本身用作其正下界。
