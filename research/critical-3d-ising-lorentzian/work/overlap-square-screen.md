# 从原重叠场恢复两域的局部平方，并约束候选高斯协方差

在原无限临界自由态的严格记录尺度，取 $\max\{1,p_*\}<p'<3/2$，令 $\lambda_R=b_R R^3$。把两份原自旋写成逐小立方常值的独立场 $X_i(x)=\lambda_R\sigma^i_{\lfloor Rx\rfloor}$，$U=(X_1+X_2)/\sqrt2$、$V=(X_1-X_2)/\sqrt2$。记 $q_z=\sigma_z^1\sigma_z^2$，$Y_R(f)=\int f X_1X_2$，其中 $f$ 为固定紧支撑光滑实函数。用小立方积分或格点取值给 $f$ 加权的差在 $L^2$ 为 $O(R^{-1})$，由下述平方核上界即得。

## 磁化协方差的平方可在一条记录子列上积分

$C_R(x,y)=E[X_i(x)X_i(y)]$。在任意固定紧区上，[严格记录包络](intact-thermal-bound.md)给 $|C_R(x,y)|\le C(|x-y|+R^{-1})^{-p'}$。在距离 $r=|x-y|$ 外，每个参数移动至多 $\epsilon$，若 $r>4(\epsilon+R^{-1})$，由[原格加性梯度估计](sharp-time-trace.md)逐步求和，变化至多 $C(\epsilon+R^{-1})r^{-p'-1}$。所以沿任一磁场收敛子列，$C_R$ 在紧区的两点积空间强 $L^2$ 收敛到唯一的协方差核 $C$。确实，远离对角插值后等度连续，近对角平方积分的上极限是 $O(\delta^{3-2p'})$；弱协方差由原场的矩收敛识别。

用非负光滑单位质量核 $\rho_\epsilon$ 平滑每份原场，记 $X_{i,\epsilon}=\rho_\epsilon*X_i$，核支撑半径取 $\epsilon$。独立两副本给

$$
 E\left|Y_R(f)-\int f X_{1,\epsilon}X_{2,\epsilon}\right|^2
           \le C_f(\epsilon+R^{-1})^{3-2p'}. \tag{1}
$$

在左侧展开后，二次核是 $C_R^2+C_{11}^2-C_{10}^2-C_{01}^2$，下标记录对相应参数的卷积。设 $\eta=\epsilon+R^{-1}$。$r\le 8\eta$ 部分对各卷积先用 Jensen，再平移积分，每一项都付 $C\eta^{3-2p'}$。外部用一次梯度乘另一个核，上界 $C\eta\int_{8\eta}^{O(1)}r^{1-2p'}dr\le C'\eta^{3-2p'}$。这里 $p'>1$。因此沿原场收敛子列，先令 $R\to\infty$、再令 $\epsilon\downarrow0$，重叠探针与原场联合趋于两独立极限场的 $L^2$ 平滑乘积。固定平滑尺度时可用有限黎曼和及磁化矩界识别积分。这个结论只要求严格记录。[已有全尺度正则变化假设下的副本乘积](../../critical-3d-ising-conformal-limit-phase-2-session-6/work/replica-product-identification.md)

## 同一真实重叠条件下，平滑局部平方的剩余波动

对 $W=U,V$ 写 $S_{W,\epsilon}(f)=\int f(x)(W_\epsilon(x)^2-E W_\epsilon(x)^2)\,dx$。逐点相减的恒等式与[无限域的确切条件独立性](infinite-overlap-domain.md)给

$$
 \begin{aligned}
 &E\operatorname{Var}(S_{U,\epsilon}\mid q)+E\operatorname{Var}(S_{V,\epsilon}\mid q)
  +E\big|E[S_{U,\epsilon}-S_{V,\epsilon}\mid q]-2Y_R(f)\big|^2\\
 &\hspace{18mm}=4E\left|\int fX_{1,\epsilon}X_{2,\epsilon}-Y_R(f)\right|^2 .
 \end{aligned} \tag{2}
$$

所以在严格记录上，两域各自平滑平方的条件方差均有 (1) 的上界，无需原场高斯。此处的方差是同一域固定后重新抽符号所得。各自条件均值的无条件波动仍可很大。

若该子列的单份原场为高斯，极限的 $U,V$ 是同协方差 $C$ 的独立高斯场。此时 $S_{V,\epsilon}$ 在先取场极限再去平滑后趋于 Wick 平方 $:V^2:(f)$，因为 $C$ 局部平方可积。由 (2)，在此二重极限中也可用 $q$ 可测的 $E[S_{V,\epsilon}(f)\mid q]$ 替代它。对有限组 $f$ 同时成立。对每个非负测试 $g,h$，原格上 $E[V(g)V(h)\mid q]\ge0$。取任意依赖有限个上述条件均值的有界非负 Lipschitz 权，乘入此式再取平均。Cauchy–Schwarz、磁化四矩与 (2) 允许替换为平滑平方，继而取上述两限。有界函数逼近及单调类给

$$
            E[V(g)V(h)\mid \sigma(:V^2:(f): f\in C_c^\infty)]\ge0. \tag{3}
$$

## 对原二点核施加正局部势

选固定有界区 $D$ 和其中的有界非负势 $w$。Wick 平方可由光滑逼近延拓到这类测试，二阶误差由 $2C(x,y)^2$ 的可积性控制。令 $C_D$ 是 $L^2(D)$ 上以 $C$ 为核的正 Hilbert–Schmidt 算子，$A=\sqrt w C_D\sqrt w$，$u_g=\sqrt w C_Dg$。在 (3) 中取权 $\exp[-:V^2:(w)/2]$ 的有界截断并去掉截断，得到对任意非负 $g,h$ 的条件

$$
   C_w(g,h):=\langle g,C_Dh\rangle
          -\langle u_g,(I+A)^{-1}u_h\rangle\ \ge0. \tag{4}
$$

确实，以 $A$ 的特征值 $a_j$ 对角化二次高斯泛函，其指数的期望是 $\prod_j e^{a_j/2}/\sqrt{1+a_j}$，因 $\sum_j a_j^2<\infty$ 而有限。权的每一有限正次幂同样可积，故可带磁场多项式取极限。有限秩时高斯配方给 (4) 左端为加权二点除以权的期望；投影的 Wick 平方在二阶收敛，指数高阶矩一致有界，得到相同的无限秩公式。

特别地，在 $D$ 上取常势 $t>0$，$R_t=C_D(I+tC_D)^{-1}$ 必保持正函数。对 $C_D$ 正谱支撑上属逆算子二次型域的非负 $g,h$，若二者支撑不交，则 $\langle C_D^{-1/2}g,C_D^{-1/2}h\rangle=-\lim_{t\to\infty} t^2\langle g,R_t h\rangle\le0$，由谱演算及 $\langle g,h\rangle=0$ 得出。因此只需在一条原记录子列的协方差上验证一次严格负的 (4)，即可排除该子列高斯。给定试解 $z$，还可把 $\langle g,C_Dh\rangle-\langle u_g,z\rangle+\|u_g\|\,\|u_h-(I+A)z\|$ 当作 (4) 左端的严格上界，因为 $\|(I+A)^{-1}\|\le1$。目前未在三维原模型找到违反 (4) 的势。普通拉普拉斯算子的格林核就能通过正势检验，假设标度极限为这一类核时，还需四点的几何输入。
