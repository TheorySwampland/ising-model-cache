# 删去一个跨簇后，第二次磁化响应还剩多少

目标是精确 $\beta_c$、零场、三维最近邻无限自由态，按一个固定测试函数的方差归一化，找一条非高斯场子列。以下恒等式先在有限自由图 $D$ 上建立。实验取相距 $3s$、半宽 $s$ 的两个固定平滑探针。两者的非负权重各自归一为一。

## 两项补偿

令 $X=\sum_x f_x\sigma_x,\ Y=\sum_y g_y\sigma_y$。对普通 $q=2$ FK 图的每个簇 $i$，以 $a_i,b_i$ 记它在两探针的权重，$c_i=a_i b_i$。定义

$$
A=\sum_i a_i^2,\quad B=\sum_i b_i^2,\quad S=\sum_i c_i,\quad
Q=\sum_i c_i^2,\quad D_2=\sum_{i\ne j}c_i c_j,\quad M=\max_i c_i .
$$

$D_2$ 计有序对。$A,B$ 是给定图后两块磁化的条件方差。给簇独立着正负色，便有 $V_X=EA,\ V_Y=EB,\ h=\langle XY\rangle_D=ES$，以及 $E[X^2Y^2\mid\omega]=AB+2D_2$。当 $h>0$，令

$$
\rho=\frac{h}{\sqrt{V_XV_Y}},\qquad
\theta=\frac{E D_2}{h^2},\qquad
\Gamma=\frac{\operatorname{Cov}(A,B)}{h^2}.
$$

完整混合四阶缺口和只留最大 $c_i$ 的下界满足

$$
\mathcal B=\frac{-\kappa(X,X,Y,Y)}{V_XV_Y}
 =\rho^2(2-\Gamma-2\theta),\qquad
\mathcal B_{\max}=\mathcal B-\frac{2E(Q-M^2)}{V_XV_Y}.
\tag{1}
$$

取任一最大项 $i_*$。因为 $\sum_{j\ne i_*}c_j^2\le M\sum_{j\ne i_*}c_j\le D_2/2$，得到

$$
\mathcal B\ \ge\ \mathcal B_{\max}\ \ge\ \rho^2(2-\Gamma-3\theta).
\tag{2}
$$

最后一项无须估计最大簇的质量。$\Gamma\ge0$ 来自 FK 正关联及 $A,B$ 在开边下的单调性。Lebowitz 不等式给 $\Gamma+2\theta\le2$，临界问题需要与等号隔开一个固定量。在两个独立的跨块源对中，按各自两点函数抽端点再抽两条有源电流，四端同属叠加电流一个分量的概率正是 $1-\theta-\Gamma/2$。这是由 switching lemma 得到的同一四点数值。两种图的单个样本可以有不同的连接关系。[电流公式及其相交上界](https://arxiv.org/html/1912.07973v4#S3) · [OPE 单元已有的着色展开与正补偿项](../../critical-3d-ising-ope-scale/work/weighted-cluster-budget.md)

## 标记跨簇与删簇

带端点的连接抽样使 $(\omega,x,y)$ 的密度正比于 $f_xg_y\mathbf1_{\{x\leftrightarrow y\}}\,d\phi_D(\omega)$。记包含两端的簇为 $C$。其期望满足 $E^\star H=E\sum_i c_i H(\omega,i)/h$。这项操作会以 $S$ 加权整张图。簇 $C$ 可以与按 $c_i$ 排第一的簇不同。

给定端点及该簇的完整顶点集，通往外部的边全闭。FK 空间马尔可夫性给剩余图 $D\setminus C$ 上的通常自由 FK 律。原测试权在被删点置零，其余权重原样保留。另一个不同簇横跨两块的总权重于是给出

$$
E^\star\langle XY\rangle_{D\setminus C}
=\frac{E\sum_i c_i\sum_{j\ne i}c_j}{h}
=\frac{E D_2}{h},\qquad
\theta=\frac{E^\star\langle XY\rangle_{D\setminus C}}{h}\in[0,1].
\tag{3}
$$

上界由删点的 GKS 单调性给出。单独知道 $\theta$ 很小仍留下 $\Gamma$。例如只考虑抽象的独立符号展开，令 $X=aZ+U,\ Y=bZ+V$，其中 $a,b>0$，$Z,U,V$ 为独立标准正态。取三个绝对值作随机质量，唯一共享的是 $|Z|$，其符号共同作用于两块。这里 $D_2=0$，但 $\operatorname{Cov}(A,B)=2a^2 b^2$，且 $\Gamma=2$，恰好完全抵消。这个着色例子指出原 FK 律还必须提供哪条信息。

## 去掉端点与阻断传播

令 $X^C,Y^C$ 表示同一探针删掉 $C$ 中的系数。在完整的、重新抽样的图上定义 $h_{\mathrm{keep}}(C)=\langle X^C Y^C\rangle_D$。分母始终为原盒响应 $h$。以

$$
e=\frac{E^\star[h-h_{\mathrm{keep}}(C)]}{h},\qquad
t=\frac{E^\star[h_{\mathrm{keep}}(C)-\langle XY\rangle_{D\setminus C}]}{h}
$$

度量端点消失和其余端点之间的传播损失，则 $e,t\ge0$ 且 $e+t+\theta=1$。$e$ 等于第二对独立的按连接加权的端点中至少一端落进第一标记簇的概率。具体实现取两张独立普通图，对于第一图簇 $C$、第二图簇 $H$，记 $a_{CH}=\sum_{C\cap H} f,\ b_{CH}=\sum_{C\cap H} g$。有

$$
e=\frac{E\sum_{C,H} c_C
 (a_{CH}b_H+a_H b_{CH}-a_{CH}b_{CH})}{E[SS']}.
\tag{4}
$$

这里 $S'$ 来自第二张图，故 $E[SS']=h^2$。$t$ 包含探针附近及中间区域的传播损失。要进一步定位到两块之间的某一层，须只删除那一层的簇顶点、在新图上计算响应。

**端点损失有一个随尺度消失的上界。** 设探针权重各为 $O(s^{-3})$、支撑直径 $O(s)$、彼此相距 $O(s)$，并在各自一个边长正比于 $s$ 的内立方有 $f_x,g_y\gtrsim s^{-3}$。记 $H_s=\chi_s/s^3$，$\chi_s=\sum_{|x|_\infty\le s}G_\infty(x)$。对下节的自由盒有 $V_X,V_Y\asymp H_s$，且 $\sup_{x\in\operatorname{supp}f}\langle\sigma_xY\rangle_D\le C H_s$，交换 $X,Y$ 亦然。后一界只需 GKS、探针权重上界和 $\chi_{Ks}\le C_K\chi_s$。因而 $h-h_{\mathrm{keep}}(C)\le CH_s(a_C+b_C)$。另一方面

$$
E^\star a_C
=\frac{E\sum_i a_i^2 b_i}{h}
\le\frac{E[A\sqrt B]}{h}
\le\frac{\sqrt{3V_X}}{\rho}.
$$

最后一步用 $(E[X^2\mid\omega])^2\le E[X^4\mid\omega]$ 及铁磁四阶界 $EX^4\le3V_X^2$。同理 $E^\star b_C\le\sqrt{3V_Y}/\rho$。于是

$$
e\le C\frac{\sqrt{H_s}}{\rho^2},\qquad H_s\le C/s .
\tag{5}
$$

在 $\rho$ 有正下界的尺度上，端点损失趋零。进一步，在四阶量的原方差归一化下，(5) 的 $\rho^{-2}$ 正好消掉。在所有充分大尺度均有

$$
W_s=\rho^2(2t-\Gamma),\qquad
0\le \mathcal B-W_s=2\rho^2e\le C\sqrt{H_s}\le C's^{-1/2},
\qquad
\mathcal B_{\max}\ge W_s-\rho^2\theta .
\tag{5a}
$$

因此对固定测试对，$\limsup W_s>0$ 与 $\limsup\mathcal B>0$ 等价，无须先给 $\rho$ 指定任何下界。$W_s$ 中的传播损失只计仍然保留的端点。这个等价也适用于无限自由态。三维临界没有无限 FK 簇，可以直接对带端点的标记簇条件化。[临界自发磁化的连续性](https://arxiv.org/abs/1311.1937)

**还可让第二对端点与簇的最短格距趋于无穷。** 对格距 $r\ge0$，令 $N_r(C)=\{x:\operatorname{dist}_\infty(x,C)\le r\}$，把两探针在 $N_r(C)$ 中的权重清零，得 $X_r^C,Y_r^C$。定义 $t_r$ 为 $E^\star[\langle X_r^C Y_r^C\rangle_D-\langle X_r^C Y_r^C\rangle_{D\setminus C}]/h$。此处改变的是可用端点，传播时仍只删原簇 $C$。有 $t_0=t$。对任意平移 $u$，令 $a_{i,u}=\sum_{x\in i} f_{x+u}$、$A_u=\sum_i a_{i,u}^2$。逐图有 $\sum_i c_i a_{i,u}\le\sqrt{ABA_u}$。Hölder 不等式用 $EA^2\le3V_X^2,\ EA_u^2\le3V_{X_u}^2,\ EB=V_Y$，得到 $E^\star a_{C,u}\le\sqrt{3V_{X_u}}/\rho\le C\sqrt{H_s}/\rho$。最后一步由 GKS 和全格平移不变性给出，对平移一致。把 $\|u\|_\infty\le r$ 的位移求和，覆盖 $N_r(C)$ 中的源权重。和 (5) 相同的两点势上界给出，独立新端点至少一端落入这个邻域的概率 $e_r\le C(2r+1)^3\sqrt{H_s}/\rho^2$。逐对端点的图删除损失非负，且不超过它们的全图响应，故 $0\le1-\theta-t_r\le e_r$。从而

$$
0\le\mathcal B-\rho^2(2t_r-\Gamma)
\le C(2r+1)^3\sqrt{H_s}.
\tag{5b}
$$

例如在整串尺度取 $r=\lfloor s^{1/7}\rfloor$，误差 $O(s^{-1/14})$。两端都与标记簇相隔发散个格距的响应损失，扣除原来的方差协同涨落以后，保留同一个四阶极限。这项证明允许的排除邻域在宏观单位中仍然趋零。

## 冻结第二张图的开路

抽两个独立的、按各自跨块两点函数加权的 FK 连接。第一张图给出标记簇 $C$，第二张图给出已连通端点 $x',y'$ 及其开边。约定两个端点都在 $N_r(C)$ 外。令 $p_r$ 是上述端点条件成立、且删掉 $C$ 的顶点后第二图中所有 $x'$ 到 $y'$ 的开路都被切断的概率。令 $j_r$ 是同样端点条件成立、且第二个连接簇与 $C$ 至少有一个公共顶点的概率。两者都对原始带标记的图对计概率。则

$$
p_r\le t_r\le j_r,\qquad
\mathcal B\ge \rho^2(2p_r-\Gamma).
\tag{5c}
$$

下界的原因是固定 $C$ 时，自由 FK 的随机单调耦合可把 $D\setminus C$ 上的开边包含于 $D$ 上开边删顶点后的限制。若较大的原图已被切断，较小的图也无法连接。原图上连通、却在这次耦合中失去连接的概率正好为两个两点函数之差。上界则在 $D$ 的原图中摸清所有碰到 $C$ 的簇，余图是一个子域中的自由 FK。若 $x',y'$ 的连接簇避开 $C$，这个连接须在余图中完成，其无条件概率至多为自由 $G_{D\setminus C}(x',y')$。把两条逐对端点的不等式按非负探针和标记律积分即得 (5c)。同一推理也适用于格距取 $\ell^1$ 的邻域。

$p_r$ 度量一个簇是否真是第二对端点的顶点割集。若 $\rho^2(2p_r-\Gamma)$ 沿子列严格为正，就有一个由原图上实际通路被切断给出的充分证据。$t_r-p_r$ 还计入删簇后自由 FK 对剩余边重新赋权的作用。这部分可以有正贡献。只见两簇相交最多给损失的上界。此处作用于独立 FK 图的顶点割集条件与同一自旋样本中正负畴壁的链数仍是不同的事件。

对冻结开边的事件，同样有 $0\le p_0-p_r\le e_r$。所以 $2\rho^2(p_0-p_r)\le C(2r+1)^3\sqrt{H_s}$。若这一割集下界能在某个子列成立，再要求两端距簇大于 $\lfloor s^{1/7}\rfloor$ 也能保留其渐近余量。$t_0-p_0$ 本身的尺度行为仍待控制。

直接估计这一充分量时可以始终抽普通、独立的 $\omega_1,\omega_2$。在第一图按 $c_C/S_1$ 选簇，当 $S_1=0$ 记贡献为零。令 $K_r$ 是第二图上两端符合距离要求、被擦除真正切断的磁化连接权重之和。则 $E[S_1K_r]=h^2p_r$。利用两图独立，$\operatorname{Cov}(A,B)=E[(A_1-A_2)(B_1-B_2)]/2$，故

$$
\mathcal B\ \ge\
\frac{E[\,2 S_1 K_r-\tfrac12(A_1-A_2)(B_1-B_2)\,]}{V_XV_Y}.
\tag{5d}
$$

这里允许第二图的一对端点之间有任意多条绕路。只要其中仍有一条，$K_r$ 中对应的权重就是零。四点菱形图能把 (5c) 的两个比较都做成严格不等式，在 $e^{2\beta}=2$ 去掉一条支路的中点时，依次得到 $p_0=4/9,\ t_0=40/81,\ j_0=7/9$（固定删点、另一对端点为菱形两极）。[有理数枚举](crossing-check.py) · [FK 比较与空间马尔可夫性](https://arxiv.org/abs/math/0205237)

## 自由盒给出的无限态下界

在精确 $\beta_c$ 上，把自由盒外的零耦合逐个补为格子耦合。Camia–Jiang–Newman 的定理给每个四元组 $-u_4$ 随各铁磁耦合非减，含重复点。用非负 $f_x f_{x'}g_y g_{y'}$ 加权并耗尽全格，得到 $-\kappa_\infty\ge-\kappa_D\ge0$。[耦合单调性定理](https://arxiv.org/abs/2207.12247) · [作者对证明的勘误](https://arxiv.org/abs/2611.09151)

这里需比较两个方差。对每块，在其正权内区选半径 $r=\lfloor\epsilon s\rfloor$ 的立方 $I$，使同心半径 $Mr$ 的自由立方仍在 $D$ 内。先固定充分大的 $M$，再取足够小且固定的 $\epsilon>0$，故也涵盖实验的两个固定盒比。全格指标块的方差 $\asymp r^3\chi_r$，下界可由内半块起点及尺度 $r/2$ 的位移求和，加滑动红外界得到。自由外立方每对内点的两点损失至多六个像点贡献，每项 $\le C\chi_r/(Mr^3)$。此处用 MMS 的点态上界 $G(z)\le C\chi_{|z|_\infty}/|z|_\infty^3$ 和滑动红外界。因此内块自由方差至少为其全格值的一半。原探针上界由有限个这样的指标块平移覆盖，用 $L^2$ 三角不等式。下界用正权内区、两点非负性和 GKS。得到 $V_D(X)\ge c_f V_\infty(X)$，$Y$ 同理，且 $V_D(X),V_\infty(X)\asymp H_s$。各常数只依赖固定的几何和核。[自由边界的反射比较式 (58)](https://arxiv.org/html/2011.02814#S3) · [MMS 与滑动红外界](https://arxiv.org/html/1912.07973v4#S5) · [洛伦兹单元的方差比较](../../critical-3d-ising-lorentzian/work/free-cylinder-variance.md)

写 $[z]_+=\max(z,0)$。若在自由盒对 $\mathcal B_D$ 有下界 $b_D$，上两段给

$$
\mathcal B_\infty\ge c_f c_g[b_D]_+ .
\tag{6}
$$

因此任一固定几何沿无界尺度有正的有限盒下界就够了，无须追踪一个簇的无限体积极限。若只有有限多几何的平均下界，可再抽子列固定一个。本批九个位置及三个方向在全格全是同一对探针的格平移或立方对称像，故其无限态四阶量在每个尺度就完全相等。(6) 中取有限个方差比较常数的最小值，有限盒下界的平均可直接传给同一个固定探针对。平滑核离散取整的逐点误差为 $O(s^{-4})$，经同一方差归一化其 $L^2$ 误差为 $O(s^{-1})$。这是用两点非负性以支撑指标块支配误差得到的。取一个固定探针的方差归一化整个场，紧性与矩收敛把混合缺口带入场子列。[场与矩收敛接口](../../critical-3d-ising-conformal-limit-phase-2-session-3/work/field-interface.md)

## 在哪串尺度上控制补偿

在精确临界全格上可先用两点函数选定无限多个 $\rho\ge c>0$ 的尺度。取固定二次幂 $K$ 使所有跨块位移的 $\ell^1$ 范数 $\le Ks$。由临界有限集通量准则 $\beta_c\sum_{u\in\Lambda_r,\,v\notin\Lambda_r,\,u\sim v}G_{\Lambda_r}(0,u)\ge c$，每个半径的全格外层质量至少一个常数，求和得 $\chi_r\ge cr$。必有无限多个二进尺度 $s$ 满足 $\chi_{2Ks}\ge\sqrt2\,\chi_{Ks}$，否则迭代会给 $\chi_r=O(\sqrt r)$。这些尺度的环带中有一点 $z$ 满足 $G(z)\ge c_K H_s$。MMS 给 $G(x-y)\ge G(z)$，因为 $|x-y|_1\le Ks<|z|_\infty$。从而 $h_\infty\ge c_K H_s$。若使用一个充分大且固定的自由盒比，六像点总费用为 $O(H_s/m)$，同串尺度亦有 $\rho_D\ge c'>0$。方差比较 (6) 则对前述较小固定盒比也有效。这里没有算出保证跨块两点下界所需盒比，不能指定为 14 或 20。[临界通量准则](https://arxiv.org/html/2404.05700#S1.SS1) · [MMS 比较式 (5.3)](https://arxiv.org/html/1912.07973v4#S5.SS1)

在这样的尺度集合中，还需找 $\Gamma+2\theta\le2-\delta$ 的无界子列。若要最大跨簇下界也为正，较易测的充分条件是 $\Gamma+3\theta\le2-\delta$。两点与四点的条件必须在同一串尺度上成立。代入 (3)–(5)，物理上余下的比较是 $2t-\Gamma$ 是否留有正的余量。只要 $\rho\ge c$，$2e$ 的贡献渐近消失。

## 人工留下一个微观通道

把两块之间一个平面上的键全切断，单留一条 $uv$。左右半盒分别为 $D_l,D_r$。零场自旋翻转对称性和 $e^{\beta_c\sigma_u\sigma_v}=\cosh\beta_c(1+\tanh\beta_c\,\sigma_u\sigma_v)$ 给

$$
h_{\rm bridge}=\tanh\beta_c\,\langle X\sigma_u\rangle_{D_l}\langle\sigma_vY\rangle_{D_r},
\qquad \operatorname{Cov}_{\rm bridge}(X^2,Y^2)=0 .
$$

故单桥的负四阶累积量恰为 $2h_{\rm bridge}^2$。两条腿各至多 $CH_s$，按原全格方差归一化后，此下界至多 $CH_s^2\to0$。更一般地，平面保留 $k$ 条键，Simon–Lieb 割集不等式在每条键的两端分解两点函数，两条腿用 GKS 和上述平滑界，得 $h_{\rm cut}\le C k H_s^2$。GKS 给 $\operatorname{Cov}_{\rm cut}(X^2,Y^2)\ge0$，故按原归一化的负四阶量至多 $C(kH_s)^2$。因此人为强制所有连接挤过 $o(s)$ 条键，传回原模型的这个证据必会消失。它说明为何要保留原模型自行生成的跨簇和传播强度。[Lieb 的割集不等式](https://collaborate.princeton.edu/en/publications/a-refinement-of-simons-correlation-inequality/)
