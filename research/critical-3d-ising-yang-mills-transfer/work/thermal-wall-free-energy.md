# 暖自由壁的双片压强与横向磁传输

三维最近邻单位 Ising，$c=\beta_c$。这一页在 $q(t)=G_c(te_1)\asymp t^{-3/2}[\log(2+t)]^\alpha$、$\alpha>0$ 的分支工作，亦允许两侧振幅间的振荡。记 $u_t=\sum_{Q_t}G_c$、$h_t=u_t/t^3$，$Q_t$ 为半宽 $t$ 的格立方。自然温线取 $\beta=c-\delta$、$H=12\delta\mu$、$\mu=m_\beta(H)>0$、$s=K\mu$，$K$ 为充分大的固定常数。以二幂 $r$ 配 $\sqrt{h_r}\asymp\mu$，$D_r$ 为 $[r,r^2]$ 中各二幂 $j$ 上固定原体窗 $d_{Cj}$ 的上确界。下文用反设 $d_t\to0$，给出此时在同一无序温度和同一匀体场必须见到的量。

## 两块相隔宏距的真壁片

用半空间 $\mathbb H=\mathbb Z^2\times\mathbb Z_{\ge0}$ 及全自由半盒 $\Omega=[-8b,8b]^2\times[0,8b]$。在底面取 $A=[3b,5b]\times[-b,b]\times\{0\}$ 与其关于 $x_1=2b$ 的镜像 $A'=[-b,b]^2\times\{0\}$。令 $S_A=\sum_A\sigma$。在无限自由半空间的均匀 $(\beta,H)$ 态测
$$
 I_b=\log\frac{\langle e^{sS_A+sS_{A'}}\rangle}
                  {\langle e^{sS_A}\rangle\langle e^{sS_{A'}}\rangle}
     \ge0 .
$$
两片的各自磁功已经逐项除去。在有限 $\Omega$ 的同温同匀场态，令 $C_{xy}=\operatorname{Cov}(\sigma_x,\sigma_y)$，$m_x^0=m_{\Omega,\beta,H}(x)$，$e_x=m_{\Omega,\beta,H+s\mathbf1_A}(x)-m_x^0$。跟踪横向长跳与总磁增量
$$
 \eta_b(d)=\delta\sup_{y\in\Omega}
     \sum_{x\in\Omega:\,|x_1-y_1|\ge d}C_{xy},\qquad
 E_b=1+\frac{\sum_\Omega e_x}{s b^3}.
$$

取 $b\asymp a r D_r^{-2/3}$（$a>0$ 先固定得足够小），或任意先固定 $T\ge1$ 再取 $Tr\le b\le2Tr$ 的二幂。存在只依原窗及两点双侧常数的 $C_1,C_2$，$K$ 固定后对所有充分小的 $\delta$ 有
$$
 1\le C_1\left[
       \frac{\sqrt{h_b I_b}}{s}
       +E_b\,\eta_b\!\left(
         \max\!\left\{1,\left\lfloor\frac{b}{C_2\log(2+E_b)}\right\rfloor\right\}
                           \right)\right].                           \tag{1}
$$
这里 $E_b\le C[\log(2+b)]^{4\alpha+2}$。故两片的真实交互为 $\gtrsim s^2/h_b$，或某一有限盒站在水平跨度至少 $c b/\log\log(3+b)$ 的站上已有 $\gtrsim1/(\delta E_b)$ 的普通有场截断磁行和。第一阈值在 $b\asymp a rD_r^{-2/3}$ 为 $\asymp_a D_r^{-1}$，在先固定 $T$ 的温列为 $\asymp T^{3/2}$。

**证明。** 以 $A_0$ 表 $\Omega$ 的近邻邻接矩阵，令 $\mathcal K=\delta C A_0$。GHS 给 $\|\mathcal K\|_{1},\|\mathcal K\|_\infty\le6\delta\mu/H=1/2$。置 $V=[-b/8,b/8]^2\times[b/2,b]$。临界横错位两窗的磁下盖及同盒的补温比较，分别给 $m_{\Omega,c,s\mathbf1_A}(v)\ge c_*s$ 和 $m_{\Omega,c,s\mathbf1_A}\le m^0+(I-\mathcal K)^{-1}e$。第一常数可独立于 $K$，先定 $K$ 再定 $a$。因 $m^0\le\mu$，在 $V$ 内逐站保住 $(I-\mathcal K)^{-1}e(v)\ge c_*s/2$。[同一半盒的原场磁化及温差比较 (2)、(5)](weak-surface-bulk-response.md)

取 $W=\Omega\cap\{x_1\le b\}$，$\theta$ 为上述切向镜。用无限半空间的均匀态中心化 $F=b^{-3}\sum_W(\sigma_x-\langle\sigma_x\rangle)$。Jensen 与该状态的反射正性给每个 $t>0$
$$
 t\langle F\rangle_{H+s\mathbf1_A}
 \le \frac{I_b}{2}+
             \frac12\log\langle e^{t(F+\theta F)}\rangle_H
 \le \frac{I_b}{2}+Ct^2 h_b.                                       \tag{2}
$$
第一步在镜两侧对 $e^{sS_A}$ 和 $e^{tF}$ 作反射 Cauchy–Schwarz。末项先在均匀态中心化再加非负实场，GHS 将二阶导数上盖为均匀态方差，撤场、零场增域再以全格临界两点求和，得到 $Ch_b$。优化 $t$。片上开场后有限盒磁化随增域上升；增域前后均匀态基线之差至多 $\mu$。故 $\sum_W e_x\le C b^3(\mu+\sqrt{h_b I_b})$。这些比较均可先在关于 $\theta$ 对称的有限横向柱上做后耗尽。

从 $\Omega\setminus W$ 到 $V$ 至少要横移 $b/2$。对从此处传至 $V$ 的 $n\le N$ 项 $\mathcal K^n$，必有一步横移至少 $b/(2N)$。该长步的列和至多 $6\eta_b(\lfloor b/(2N)\rfloor-1)$，其中的 $1$ 是 $A_0$ 自身的一格。其余 $n-1$ 步的列和至多 $2^{1-n}$。无须指定长步发生在何处，$n2^{1-n}$ 可求和；$n>N$ 的尾至多 $2^{-N}$。据此把 $W$、$\Omega\setminus W$ 的读数送入 $V$，得到
$$
 c s b^3\le C b^3(\mu+\sqrt{h_b I_b})
     +C s b^3 E_b[2^{-N}+\eta_b(\lfloor b/(2N)\rfloor-1)] .
$$
增大固定 $K$ 吸收第一项中的 $\mu$，取 $N=\lceil C'\log(2+E_b)\rceil$ 吸收几何尾。(1) 中的整数调整由增大 $C_2$ 支付。最后 GHS 撤匀场及增域给 $e_x\le p^c_{x_3}$，即真临界全正壁的零体场剖面。在当前两点分支，$p^c_j\le C(1+j)^{-3/4}[\log(2+j)]^{9\alpha/2+2}$。对全盒求和并用 $s\gtrsim b^{-3/4}(\log b)^{\alpha/2}$，即得所称 $E_b$ 上盖。[临界有线一臂及表面积分](weak-surface-bulk-response.md#近宏观深层与正壁剂量)

(1) 的第二项也可换成 $C E_b b^{-2}\delta\sup_y\sum_x(1+|x_1-y_1|)^2 C_{xy}$。确实将每个长度 $n$ 路径的横向净位移平方上盖为 $n$ 乘各步位移平方和，余步仍有 $2^{1-n}$ 的列和。由此得到同一态、同一方向的二阶矩版本，无须先给长跳选截断半径。

若 (1) 由第一项承担，交互可在两片上都保留正场时读取。写 $C^w_0(n)$ 为无限自由半空间均匀 $(\beta,H)$ 的同面轴向截断两点。令 $X(t,t')$ 为在 $H+t\mathbf1_A+t'\mathbf1_{A'}$ 中从 $A$ 到 $A'$ 的截断两点总和，则 $I_b=\int_0^s\int_0^s X(t,t')\,dt\,dt'$。GHS、切向中心化反射及同层正转移给 $0\le X(t,t')\le X(0,0)\le C b^4 C^w_0(2b)$。取
$$
 \lambda_*=\frac{\epsilon s}{\max\{1,b^4 h_b C^w_0(2b)\}},
 \qquad
          X(\lambda_*,\lambda_*)\ge \frac{c'}{h_b}.                  \tag{3}
$$
两条宽 $\lambda_*$ 的近轴条带合计至多 $2s\lambda_*X(0,0)$，取 $\epsilon$ 小可由第一分支的压强下盖吸收。余下方形用 $s^2 X(\lambda_*,\lambda_*)$ 上盖。两片的距离始终至少 $2b$。

## 墙根到近临界锐长度的逐壳上盖

令 $H_\partial(n)=G_{\mathbb H,c}(0,ne_1)$、$\chi_1(\beta,0)=\sum_{x\in\mathbb H}G_{\mathbb H,\beta}(0,x)$，$L$ 是暖零场的 Simon–Lieb 锐长度（阈值 $1/2$）。存在固定 $\epsilon>0$，使
$$
 \begin{split}
 \sum_{x\in\mathbb H\cap(Q_{2R}\setminus Q_R)}G_{\mathbb H,c}(0,x)
        &\le C R^3\sqrt{H_\partial(\lfloor\epsilon R\rfloor)
                                     q(\lfloor\epsilon R\rfloor)},\\
 \chi_1(\beta,0)
        &\le C\left[1+
          \sum_{\substack{R\le C(L+1)\\R\ {\rm 二幂}}}
                R^3\sqrt{H_\partial(\lfloor\epsilon R\rfloor)
                                      q(\lfloor\epsilon R\rfloor)}\right].
                                                                         \tag{4}
 \end{split}
$$
在 $|x_\parallel|_\infty\ge\epsilon R$ 的壳点，沿该切向坐标作中垂反射，零场增域及同层轴向核非增，直接给根号内的两点上盖。余下的壳点深度至少 $R$。用固定数目、边长 $\asymp\eta R$ 的内盒 $U$ 覆盖该窄柱，其中 $\eta$ 先取充分小再定 $\epsilon\ll\eta$。对每一 $U$ 另指定同深的侧点 $y$，横向离 $U$ 约 $4\eta R$、离根的垂轴至少 $\eta R$。对每个 $z\in U$ 有
$$
 c_\eta h_R\le G_{\mathbb H,c}(z,y)\le C_\eta h_R .
$$
上盖由原两点给出。下盖在以 $z$ 为心半宽 $\asymp R$ 的真正内立方，由六面反射得 $q(C\eta R)-6q(c'R)\ge c_\eta h_R$；两点双侧常数适用于所有这些格站。原两访不等式及 $\sup_{z\in U}\sum_{w\in U}G_{\mathbb H,c}(z,w)\le C u_R$ 遂给
$$
 G_{\mathbb H,c}(0,y)\ge
 \frac{[\sum_{z\in U}G(0,z)G(z,y)]^2}
      {2\sum_{z,w\in U}G(0,z)G(z,w)G(w,y)}
       \ge \frac{c_\eta}{R^3}\sum_{z\in U}G_{\mathbb H,c}(0,z).
$$
侧点已能使用切向反射。求和得第一行，故轴附近所付的也是该壳的切向尺度。对 $Q_{L+1}$ 以外的暖磁质量，从每一体端朝固定面根切真实锐长见证，外部质量至多 $\chi_1/2$。所余盒中升到临界并按壳求和，即证第二行。[两访及有限内盒估计](../../critical-3d-ising-lorentzian/work/interior-point-correlation.md) · [暖见证首次切割 (11)](weak-surface-bulk-response.md#临界匀体场中同一面站的上盖)

若 $F_j(s)$ 是暖零体场中仅给整张面 $s$ 后第 $j$ 层磁化，则 GHS 逐层积分给 $\sum_{j\ge0} F_j(s)\le s\chi_1(\beta,0)$。例如当真实同面两点有 $H_\partial(n)\le C n^{-5/2}[\log(2+n)]^\gamma$ 时，(4) 的上盖为 $C (1+L)[\log(2+L)]^{(\alpha+\gamma)/2}$。旧的逐切向圆环方法在 $(\alpha+\gamma)/2>-1$ 时多花一个整对数。更一般地，令 $A_R=R u_R H_\partial(\lfloor\epsilon R\rfloor)$，则 (4) 右端至多 $C[1+\sum_{R\le C(L+1)}R\sqrt{A_R}]$，求和只取二幂。反设已要求这项至少为 $c rD_r^{-2/3}$，因为原同温剖面的下盖是 $c s rD_r^{-2/3}$。$L$ 和 $A_R$ 都是真量；已知的幂次估计还容许右端支付这个下盖。[同温剖面的下盖 (8)](weak-surface-bulk-response.md#整个弱面场窗口的上盖)

## 近单位出口时的半空间余量

最后这个上盖不要求临界两点的对数包络。对任意暖零场有限见证 $0\in S\subset\mathbb Z^3$，定义
$$
 v=\sum_{x\in S}G_{S,\beta}(0,x),\qquad
 k=\beta\!\sum_{u\in S,\ w\notin S:\,u\sim w}G_{S,\beta}(0,u).
$$
凡 $k<1$ 均有
$$
                    \chi_1(\beta,0)\le\frac{C v}{\sqrt{1-k}}.       \tag{5}
$$
常数与见证的形状、半径及温度无关。与 (4) 相比，可以直接选择出口相当接近一的见证。若全高斯，则每个这样的原温见证都要满足 $v/\sqrt{1-k}\gtrsim rD_r^{-2/3}$。

对全图 $D$ 上任意源 $z$、终点 $x$ 及含 $z$ 的子域 $S'$，采用有内部项的切割
$$
 G_D(z,x)\le {\bf1}_{x\in S'}G_{S'}(z,x)+
   \beta \sum_{u\in S',\ w\in D\setminus S':\,u\sim w}
                    G_{S'}(z,u)G_D(w,x).
$$
可将 $D$ 的 $zx$ 电流与 $S'$ 的真空相乘。若在两流并图的 $S'$ 内 $z$ 已连 $x$，在内图换源给第一项。否则沿源路取一条首次离开 $S'$ 的边 $uw$。标记并拿走一个该边的全图单位，付 $\beta$；$S'$ 中仍有 $z$ 到 $u$ 的路，换源后得上式右端的一项。放松首出选择只增加非负和。这也处理了 $x\in S'$ 而源路曾经离开的情形。

在起点深度 $j$ 平移、随机施一个格立方对称于 $S$，再与 $\mathbb H$ 交得 $S'$。其保留的所有出边均为原见证出边，GKS 逐项给原图内腿的上盖。令 $f_j=\sum_{x\in\mathbb H}G_{\mathbb H,\beta}((0,0,j),x)$。旋转平均后
$$
      f_j\le v+k\,{\mathbb E}[\mathbf1_{j+Y\ge0}f_{j+Y}],
$$
其中每次迭代用同一个对称整数跳分布，$Y$ 是按真实出边磁权抽取、再随机旋转后的 $w$ 的法向坐标。因 $w\ne0$，$P(Y\ne0)\ge1/3$。若 $k=0$ 直接有 $f_0\le v$。否则从 $j=0$ 迭代，置 $S_n^Y=\sum_{i=1}^nY_i$，尾项由 $k^n\chi(\beta,0)$ 消去。含平步的 Sparre Andersen 生成公式给
$$
 \begin{split}
 \frac{f_0}{v}
 &\le\sum_{n\ge0}k^nP(S_i^Y\ge0,\ 1\le i\le n)\\
 &=\frac1{\sqrt{1-k}}
       \exp\!\left(\frac12\sum_{n\ge1}\frac{k^n}{n}P(S_n^Y=0)\right)
 \le \frac{C}{\sqrt{1-k}} .
 \end{split}
$$
末步中 $P(S_n^Y=0)\le C/\sqrt n$ 一致成立。给定所有步长绝对值，非零步的符号独立公平。其正号位置集合若恰使末点为零，便构成反链，Sperner 界给 $C/\sqrt{1+m}$，$m$ 为非零步数。再以参数至少 $1/3$ 的二项分布对 $m$ 平均即可。[格点生存生成式及平步的修正](https://arxiv.org/abs/2005.02293)

(1)–(5) 给出了原有场的横向传输和原零场的壁行和约束。双片压强及横向远尾若能在同一无序温列上同时低于 (1) 的阈值，即排除所取全高斯分支；当前的临界体两点及单面位移尚容许其中一项达到阈值。

## 只用有限盒热核时的两个发散振幅

温线上的真实尺度 $R_\delta$ 由 $u_{R_\delta}\asymp\delta^{-1}$ 配定。令
$$
 \Xi_{\Omega,A}=\frac{1}{|A|}\sum_{a\in A,x\in\Omega} C_{ax}
$$
为有限盒匀场中尚未开片场时，一枚均匀壁根的体磁易感率。选二幂 $b\asymp r D_r^{-1/6}$，其 $\Omega,A,A'$ 均如 (1)。全高斯要求在每个充分小的 $\delta$ 都有
$$
 \boxed{\displaystyle
       \max\left\{I_b,\frac{\Xi_{\Omega,A}}{R_\delta}\right\}
                        \ge c D_r^{-1/4}.}                            \tag{6}
$$
首项的面剂量是 $K\mu\to0$。第二项若承担此下盖，暖自由半空间壁站在匀体场中也要有
$$
 \frac{m_{\mathbb H,\beta,H}(0)}{H R_\delta}\ge c D_r^{-1/4},
 \qquad
 \max_{\substack{b^{2/3-\epsilon}\le t\le C b\\t\ {\rm 二幂}}}
       t u_t H_\partial(\lfloor\epsilon_0t\rfloor)
                      \ge c' D_r^{-3/2},                             \tag{7}
$$
其中 $\epsilon>0$ 任意固定，$\epsilon_0$ 是 (4) 的固定壳常数。因而两者在同一温列只要均为 $o(D_r^{-1/4})$（取 (6) 的两量），便闭合该分支。

先说明尺度比较。GHS 与匀温补偿给 $\mu\le m_c(H)\le2\mu$。以原全格 $u_{r_\chi}\asymp m_c(H)/H$ 配出的 $r_\chi$ 遂与 $R_\delta$ 相差固定倍率。临界真实场标给 $d_{r_\chi}\gtrsim(Hm_c(H)r_\chi^3)^{-1}\asymp h_{R_\delta}/h_r$。在该温线上 $R_\delta=\delta^{-2/3+o(1)}=r^{1+o(1)}$，所用对数因子可比。由于 $d_{r_\chi}\to0$，先有 $r_\chi/r\to\infty$；再以上述固定窗倍径比较取得 $d_{r_\chi}\le C D_r$。因此
$$
 \frac{R_\delta}{r}\gtrsim D_r^{-2/3},\qquad
 \delta u_b\asymp (b/R_\delta)^{3/2}
       \quad(r\le b\le C rD_r^{-2/3}).                              \tag{8}
$$
[真场标间距与归一四点 (2)–(3)](magnetic-mark-plane-crossing.md) · [实际温线与配窗比较](weak-surface-bulk-response.md#在同一只自由盒内补偿温差)

在 $\Omega$，GHS 撤场及零场增域给 $\|\mathcal K\|_1\le C\delta u_b$。到 $V$ 只取 $e$ 本身与至少一步传输的余量即可；$V\subset W$ 使 (2) 可直接用在第一项。GHS 沿 $A$ 施场给 $\sum e_x\le s|A|\Xi_{\Omega,A}$。故 (1) 证明中的同一逐点下盖还给出
$$
    1\le C\left[\frac{\sqrt{h_b I_b}}s+
                       \frac{\delta u_b}{b}\,\Xi_{\Omega,A}\right],  \tag{9}
$$
凡 $r\le b\le a rD_r^{-2/3}$ 的二幂皆可用。余量就是 $\mathcal K(I-\mathcal K)^{-1}e$，后一个算子的列和至多 $2$。大常数 $K$ 吸收有限盒和半空间的匀场基线差，使 (9) 中第二项无需加入任何硬壁剖面上盖。

若 (9) 由首项承担，$I_b\gtrsim (b/r)^{3/2}$；若由后项承担，$\Xi_{\Omega,A}/R_\delta\gtrsim (R_\delta/b)^{1/2}$。代入 $b\asymp rD_r^{-1/6}$ 和 (8)，二者均给 $D_r^{-1/4}$。有限盒 GHS 的匀场割线及 GKS 增域给 $H\Xi_{\Omega,A}\le |A|^{-1}\sum_{a\in A}m^0_a\le m_{\mathbb H,\beta,H}(0)$，即 (7) 的首式。另一方面，对 $\Xi$ 先撤原匀场再增域，每个 $a$ 只需取到半宽 $C b$ 的临界半盒。按 (4) 的第一式求和即得 $\Xi_{\Omega,A}\le C[1+\sum_{t\le Cb}t\sqrt{A_t}]$，$A_t=t u_t H_\partial(\lfloor\epsilon_0t\rfloor)$。第二分支其实要求 $\Xi_{\Omega,A}/b\gtrsim(R_\delta/b)^{3/2}\gtrsim D_r^{-3/4}$。由 $H_\partial(\lfloor\epsilon_0t\rfloor)\le C q(\lfloor\epsilon_0t\rfloor)$，所有 $t<b^{2/3-\epsilon}$ 的费用合计 $o(b)$；其余用二幂和 $\sum t\le Cb$ 即得 (7)。

若沿温列已有较弱的真实表面割线上盖 $m_{\mathbb H,\beta,H}(0)\le M H R_\delta$，$M$ 固定，可在 (9) 取更大的 $b\asymp a_M rD_r^{-2/3}$，$a_M>0$ 先取足够小。此时第二项至多 $CM\sqrt{b/R_\delta}$，可吸收，遂有 $I_b\ge c_M D_r^{-1}$，且 (3) 可在同一 $b$ 使用。仅以高斯性来上盖这一正压强尚无依据。以同一有场态的两点匹配一个高斯对照，对照的双片交互恰为 $s^2\operatorname{Cov}(S_A,S_{A'})$，GHS 给原 $I_b$ 同一上界。要据 (6) 闭合，还需原有限正场压强或原单壁截断磁行和的独立估计。
