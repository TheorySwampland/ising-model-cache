# 原边磁臂的二阶谱与完整热时窗

2026-12-01，作者推导。带符号磁臂沿真实近邻边独立受噪时，非均匀自由磁源也能读出纯二阶起步。计算所用的每个内积都由原自旋二、四点给定。只要热预算分散到足够多的方向，同一组实际布朗驱动还以相对均方根精度预测一整段热预算上的总臂，即使这段用掉寿命的固定正比例。在精确三维临界的偶周期立方，所需的有效秩确实发散。在原自由体窗，有一个不受近邻热迹消失影响的 Binder 检验，可以用有界三维电阻的原边噪声在任意寿命比例精确测出。[实际有符号臂与确定热时](rotor-signed-ghost-diffusion.md) · [四点单位 Gram 与真实初始磁腿](rotor-ghost-thermal.md) · [原近邻热导的正向与静态尺度](rotor-thermal-tree-spectrum.md)

## 非均匀自由磁源的纯二阶读数

在有限零场铁磁图中 $Y=a\cdot q$、$E Y^2=1$，$F_i=E(q_iY)>0$，$\pi_i=a_iF_i$，$d=3-EY^4$。令 $C_{ij}=\operatorname{Cov}(Y^2,q_iq_j)$、$\theta_{ij}=C_{ij}/(2F_iF_j)$、$\delta_{ij}=1-\theta_{ij}=\langle v_i,v_j\rangle$，$v_i$ 是已知单位 Gram 向量，$\delta_{ij}\in[0,1]$。初始 $x_i=\pi_i$。沿原无向边 $e=ij$ 选一个方向，钟 $c_e$ 确定且非负，独立标准布朗 $B_e$ 的两端系数为 $\sqrt{c_e}(\sqrt{u_j/u_i},-\sqrt{u_i/u_j})$。记 $S=\sum x_i$、$H=\sum x_iv_i$、$u_i=S-\langle H,v_i\rangle$。写 $m=d/2$、$q_0=1-m>0$、$u_i^0=u_i(0)$、$\rho_0=2\sum_e c_e\theta_e$。在真实确定时窗 $t\rho_0<q_0$ 上，$S_t^2-\|H_t\|^2=q_0-t\rho_0$。

对任何非均匀源，取实际线性读数 $L_t=\sum_i u_i^0 x_i(t)=S_t-\langle H_0,H_t\rangle$。逐路径都有
$$
       2(L_t-q_0)=\|H_t-H_0\|^2-(S_t-1)^2-t\rho_0 .                    \tag{1}
$$
还可以把整段自由源动力准确化到零初始向量。引入双线性型 $[ (s,h),(r,k)]=sr-\langle h,k\rangle$，$p_i=(1,v_i)$，$z_0=(1,H_0)$。在 $[z_0,\cdot]=0$ 的子空间以 $-[\cdot,\cdot]$ 为内积，取 $n_i=\sqrt{q_0}p_i/u_i^0-z_0/\sqrt{q_0}$。由 $[p_i,p_i]=0$ 有
$$
 \langle n_i,n_j\rangle=1-\frac{q_0\theta_{ij}}{u_i^0u_j^0},\qquad
 \|n_i\|=1,\qquad \sum_i p_i^* n_i=0,
       \quad p_i^*=\pi_i u_i^0/q_0,\quad \sum_i p_i^*=1.                \tag{2}
$$
置 $y_i=u_i^0x_i/q_0$、$S'=\sum y_i=L_t/q_0$、$Z=\sum y_i n_i$。其新势 $S'-\langle Z,n_i\rangle=u_i/u_i^0$，其方程仍是原边方程，确定钟换成 $b_e=c_e u_i^0u_j^0/q_0^2$，初态 $S'_0=1,Z_0=0$。下文用 $U_i=S'-\langle Z,n_i\rangle$、$d_e=n_i-n_j$、$D=\sum_e b_e d_e\otimes d_e$、$\rho=\operatorname{tr}D=\rho_0/q_0$。有 $S'^2-\|Z\|^2=1-t\rho$。每条原边的 Gram 对角是 $b_e\|d_e\|^2=2c_e\theta_e/q_0$，即使 (2) 的异点内积可有负号也成立。

给定同一组实际驱动，$G_t=\sum_e\sqrt{b_e}\,d_e B_e(t)$。固定图上，二阶起步为
$$
      S'_t-1=\tfrac12(\|G_t\|^2-t\rho)+o_P(t),\qquad
 t^{-1}(S'_t-1)\Rightarrow\tfrac12\sum_j\lambda_j(D)(g_j^2-1) .          \tag{3}
$$
$g_j$ 独立标准正态。非均匀原来未经加权的 $S$ 还带一阶项；(1) 的实测 $L_t$ 消去了这项。周期平源时 $u_i^0=q_0$，实际 $S'=S$，而本节 $D$ 是原 $v_i$ 差分算子除以 $q_0$。

## 从初始二阶到固定比例的寿命

允许图、正源、真实边钟及 $T$ 一起改变。固定 $\eta>0$，若 $T\rho\le1-\eta$、$T\|D\|_{\rm op}\to0$，且 $\operatorname{tr}D^2>0$，则
$$
 \sup_{0\le s\le T}
 \frac{|S'_s-1-(\|G_s\|^2-s\rho)/2|}
      {T\sqrt{\operatorname{tr}D^2}}\ \longrightarrow 0
                         \quad\hbox{依概率}.                               \tag{4}
$$
尤其在固定 $T\rho\in(0,1)$ 时，只需 $r_{\rm op}=\rho/\|D\|_{\rm op}\to\infty$。这保留了中心二次起伏自身的尺度。证明写真实标量鞅
$$
       dS'=\sum_e\sqrt{b_e}\,
             \frac{\langle Z,d_e\rangle}{\sqrt{U_i U_j}}\,dB_e .           \tag{5}
$$
先停在 $S'\notin(1/2,2)$。此前 $\|Z\|\le2$ 且 $U_i\ge(1-t\rho)/(S'+\|Z\|)\ge\eta/4$，所有常数以下仅依赖 $\eta$。令 $R_s$ 为 $Z-G$ 的噪声差在该停时之前积分的鞅。因 $|U_i-U_j|=|\langle Z,d_e\rangle|$，其迹括号速率至多 $C\langle Z,DZ\rangle$。在停前用 $Z=G+R$ 及 $E\langle G_s,DG_s\rangle=s\operatorname{tr}D^2$。Itô 等距、极大不等式和 Grönwall 给
$$
 E\sup_{s\le T}\|R_s\|^2+E\sup_{s\le T}|S'_{s\wedge\tau}-1|^2
             \le C T^2\operatorname{tr}D^2 e^{CT\|D\|_{\rm op}} .         \tag{6}
$$
停时发生的概率趋零，因为 $T^2\operatorname{tr}D^2\le(T\rho)(T\|D\|_{\rm op})$。在 (5) 中把分子 $Z$ 改成 $G$，归一平方误差为 $O(T\|D\|_{\rm op})$。分母也可改为一。确实在停前 $E[|U_i-1|^2\mathbf1_{s<\tau}]\le C[T\|D\|_{\rm op}+T^2\operatorname{tr}D^2]$，用 $E|\langle G_s,n_i\rangle|^2\le T\|D\|_{\rm op}$ 及 (6) 即得，一致于 $i$。$U_i$ 在停前有界，故相应四阶误差也趋零。Cauchy 与高斯四矩给 $\sum_e b_e E[\langle G_s,d_e\rangle^2 |(U_iU_j)^{-1/2}-1|^2\mathbf1_{s<\tau}]=o(s\operatorname{tr}D^2)$。真噪声积分于是等于 $\int_0^s\langle G,dG\rangle$ 加 (4) 的误差。

若另有 $\lambda_{\max}/\sqrt{\operatorname{tr}D^2}\to0$，则 $(S'_{uT}-1)/(T\sqrt{\operatorname{tr}D^2/2})$ 于 $0\le u\le1$ 趋于 $W(u^2)$。归一二次布朗鞅自身的括号均值为 $u^2$，其波动由 $\sum\lambda_j^4/(\sum\lambda_j^2)^2\to0$ 控制，单调性给紧区间上一致集中。若有保留下来的标准化特征值，则这些方向按 (4) 保留独立的 $B_j(u)^2-u$。有效秩发散本身只保证总臂集中与 (4)，标准化的高斯极限还要这个较强的无单模条件。

还可让 $T\rho=1-\eta_R$ 逼近终点。记 $r_2=\rho^2/\operatorname{tr}D^2$。在上述停前下界保留 $U_i\ge(1-s\rho)/4$，用 $\int_0^T(1-s\rho)^{-2}ds=T/\eta_R$，(6) 的右端可界为 $C(\eta_R r_2)^{-1}\exp[C/(\eta_R r_{\rm op})]$。因此 $\eta_R r_{\rm op}\to\infty$ 足够得到总臂的一致集中。若再有 $\eta_R^3 r_{\rm op}\to\infty$，则 (4) 的相对二阶精度也保留。具体地，换分子时先用 $\langle R,DR\rangle\le\|D\|_{\rm op}\|R\|^2$，再对分母费用 $(1-s\rho)^{-2}$ 积分。除以 $T^2\operatorname{tr}D^2$ 后费用为 $O(1/(\eta_R^2 r_{\rm op}))$。换分母用 $|(U_iU_j)^{-1/2}-1|\le C(|U_i-1|+|U_j-1|)/(1-s\rho)$。停前这些误差有界，其二阶矩上盖为 $C[1/r_{\rm op}+1/(\eta_R r_2)]$。与前述高斯四矩作 Cauchy 及时间积分，归一费用至多 $C/\sqrt{\eta_R^3r_{\rm op}}$。这项定量结论在确定热势降至零以前使用。

## 周期平源中的原四点结构因子

取 $N=R^3$ 的偶周期立方、全体平源、每枚原边 $c_e=1/N$。本节记 $D_0=q_0D$，即原 $v$ 的差分算子。令 $\chi=\sum_xG(0,x)$、$F_i^2=\chi/N$、$\widehat q_k=N^{-1/2}\sum_x e^{-ikx}q_x$、$\omega_k=4\sum_{j=1}^3\sin^2(k_j/2)$。原平移 Gram 的 Fourier 质量 $\nu_k=N^{-1}\sum_x\delta_{0x}e^{-ikx}$ 构成概率，$\nu_0=m=d/2$，且 $0\le\nu_k\le m$，后一项来自实空间 $\delta_{0x}\ge0$。于是
$$
 \lambda_k(D_0)=\omega_k\nu_k,
 \qquad \nu_k=-\frac{\operatorname{Cov}(Y^2,|\widehat q_k|^2)}{2\chi}
          \quad (k\ne0),\qquad
 \operatorname{tr}D_0=6\theta_{0,e_1}=\frac{\partial_\beta\chi}{\chi^2}. \tag{7}
$$
这里有向 Fourier 位置按实空间重数计，共轭对组成两个实方向。因 $E[Y^2|\widehat q_k|^2]\ge0$，原周期红外界给 $\lambda_{\max}(D_0)\le\sup_{k\ne0}\omega_k\widehat G(k)/(2\chi)\le C_\beta/\chi$。[Fröhlich、Simon 与 Spencer 的周期红外界](https://math.caltech.edu/SimonPapers/65.pdf)

在三维精确 $\beta_c$，这些周期立方确实有 $r_{\rm op}\to\infty$。令 $\mathcal B_R=\sum_{x\in\mathbb T_R}G(0,x)^2$。临界唯一性与无限易感率发散给 $\chi_R^{\rm tor}\to\infty$。固定 $K$，只要 $x$ 在原点的 $K$ 球外，给球外全体自旋后的原点磁化绝对值至多 $m^+_{B_K}(0)$，故 $\mathcal B_R/\chi\le |B_K|/\chi+m^+_{B_K}(0)\to0$，依次令 $R,K$ 增长。有限环面的原 Ising 微分不等式给 $\beta\partial_\beta\chi\ge 6\chi^2(1-12\mathcal B_R/\chi-\mathcal B_R/\chi^2)/(1+36\mathcal B_R)$。结合 (7) 得
$$
                 r_{\rm op}\ge c\,\frac{\chi}{1+\mathcal B_R}
                   \longrightarrow\infty .                               \tag{8}
$$
因此 (4) 在原临界周期模型成立至寿命的任意固定比例，即使 $q_0$ 随体积变化也可在归一坐标使用。在标准化起伏的 Wiener 结论中仍保留 (6) 后的附加条件。[原有限环面微分不等式 (1.36)](https://arxiv.org/html/2405.17353v2#S1.E36) · [三维临界磁化的连续性](https://arxiv.org/abs/1311.1937)

还可只输入同一盒的 $\chi$。对 $k\ne0$，$\widehat G(k)\le\min(\chi,C/\omega_k)$。三维单位环面的非零波数计数满足 $|\{k:0<\omega_k\le y\}|\le CN y^{3/2}$。平方求和、在 $y=1/\chi$ 分开，Parseval 给 $\mathcal B_R\le\chi^2/N+C\sqrt\chi$。故 (8) 的下界至少为 $c\min(\sqrt\chi,N/\chi)$。其中 $\chi/N\to0$ 同样由临界唯一性分开近点与远点得到。

原角形状另有一个可查的空间尺度。在 $\nu_0=m$ 接近零时，至多 $K$ 个非零 Fourier 点的总势质量至多 $Km$。同时半径至少 $b$ 的微观波数总质量至多 $C\operatorname{tr}D_0/b^2$。更具体地，先取固定 $0<\varepsilon<1/4$；将 $|k|\le c\varepsilon^{1/3}/(R m^{1/3})$ 及 $|k|\ge C\sqrt{\operatorname{tr}D_0/\varepsilon}$ 两区移走，前者的质量至多 $m+C\varepsilon$，后者至多 $\varepsilon$。这是从 (7) 的格频计数及 Markov 界直接得到的。当这两个窗口都向微观零频移动时，余下势谱必须位于中间的许多格波数。零模很小而最近邻谱迹也很小时，不能用预先固定个数的宏观模式解释这份势谱。

对自由穷竭后的原非均匀磁源，零和站电荷 $l$ 则有直接的两点上盖
$$
 0\le l^\mathsf{T}(\langle n_i,n_j\rangle)l
    =-\frac{q_0}{2}\operatorname{Cov}\!\left(Y^2,
                      \left[\sum_i\frac{l_iq_i}{u_i^0 F_i}\right]^2\right)
    \le\frac{q_0}{2}\sum_{ij}\frac{l_iG_{ij}l_j}{u_i^0 F_i u_j^0 F_j}.  \tag{9}
$$
在固定平滑正磁源的一个宏观正平台开钟，$q_0$ 有正下界、$c_e\le C/R^3$ 时，这给 $\|D\|_{\rm op}\le C_\varphi/\chi_R$。在平台 $F_i\asymp\sqrt{h}$、$h=\chi_R/R^3$，平移光滑源得 $|\nabla F_i|\le C\sqrt h/R$。$1-u_i^0=-\kappa_4(Y,Y,Y,q_i)/(2F_i)$ 的相邻差为 $O(1/R)$：平移三条光滑磁腿，逐项取绝对核及固定正源包络，Lebowitz 的交叉二点上界使分子的差至多 $C\sqrt h/R$。令 $l$ 为边测试乘 $\sqrt{b_e}$ 的散度。在 (9) 把 $l_i/(u_i^0F_i)$ 写成乘同一局部系数的边流散度，加一个该系数空间差产生的站项。前者用原无限态的 $\nabla G\nabla^*$ 红外上界，后者用体窗上的 $\|G\|_{\rm op}\le C\chi_R$ 和 $\chi_R\le CR^2$。两项对单位边测试均至多 $C/(R^3h)$。此处平移与红外界用于穷竭后的原态，有限穿孔图无需这些性质即可直接用 (9)。

## 同一临界模型中可选择的极限起伏

从 (8) 还能挑出一份在全寿命固定比例内严格具有 Wiener 极限的真实原边匹配。设 $r_2=\rho^2/\operatorname{tr}D^2\ge r_{\rm op}$。以有限个诱导匹配色分原边，取承载至少固定比例热迹的一色。该色的 $r_2$ 至少是原 $r_2$ 的固定倍数，因为删去正项只会减小平方迹。按本色的 $b_e\|d_e\|^2$ 比例独立选取 $m_R$ 条边，用 $e_j^*=d_e/\|d_e\|$ 记其单位方向。各方向的平均二阶张量就是本色的 $D/\rho$。于是采样 Gram $K=(\langle e_i^*,e_j^*\rangle)$ 满足
$$
       E\|K-I\|_{\rm HS}^2\le C m_R(m_R-1)/r_2 .                        \tag{10}
$$
一枚边被重复时此平方误差至少为二。在周期平源，每条原边原热份额相同，可先挑一份具有固定正密度的确定诱导匹配，再均匀抽边。取 $m_R=\lfloor[\chi/(1+\mathcal B_R)]^{1/4}\rfloor$，它趋于无穷，且以趋一概率得到互不重复、$\|K-I\|_{\rm op}=o(1)$ 的实现。也可固定满足此条件的一份确定匹配。将各选中边的热份额 $b_e\|d_e\|^2$ 定为 $1/m_R$，其它边关钟。在相同的原自旋模型、任意固定 $0<\gamma<1$，取 $T\rho=\gamma$。由 (4) 和 (10)，
$$
       \frac{\sqrt{2m_R}}{\gamma}\,(S'_{uT}-1)
                      \Rightarrow W(u^2),\qquad 0\le u\le1.              \tag{11}
$$
在同一批位置，若只将一枚份额改为 $a/\sqrt{m_R}$，$a>0$ 固定，则 (11) 的右边变成 $W(u^2)+(a/\sqrt2)(B(u)^2-u)$，两枚布朗独立。确实给定近正交 Gram，带权特征值同对应的对角权逐个相对 $1+o(1)$，另一个噪声分量由其余 $m_R-1$ 项的二次鞅极限产生。两种方案都满足 $T\|D\|_{\rm op}\to0$。这也表明仅看主动调钟后的总臂是否留下非高斯起伏不足以判定原磁化的 Binder。

单开一条原边可以精确分辨近邻热导造成的有限时间修正。令 $b=b_e$、$k=1-\langle n_i,n_j\rangle>0$，$\rho=2bk$。其余各站的 $y$ 固定，初始 $U_i=U_j=1$，每一份实际路径有 $dU_i=k\,dy_j$、$dU_j=k\,dy_i$，所以 $U_iU_j=1-bk^2t$。两个对数的确定布朗钟为 $\tau(t)=-\log(1-bk^2t)$，在同一布朗运动下两势分别为 $\exp(\pm B_{\tau(t)}-\tau(t)/2)$。因而
$$
 S'_t-1=\frac{2}{k}\,[e^{-\tau(t)/2}\cosh B_{\tau(t)}-1],\qquad
 \frac{2\operatorname{Var}S'_T}{(T\rho)^2}-1
                 =\frac{\gamma k/2}{1-\gamma k/2},
                        \quad T\rho=\gamma\in(0,1).                       \tag{11a}
$$
该等式适用于任何初始非均匀自由磁源，使用的是 (1) 的实际加权总臂。在有原近邻温导上盖的严格记录正平台，若原 $d\to0$，则 $k=q_0\theta_e/(u_i^0u_j^0)\le C d[1+\log(1/d)]^2$（用固定源包络时右端取题面相应缺口）。故任一真实原边在固定寿命比例的上述方差超额必须趋零，任有一枚保持固定正超额便排除该高斯化分支。与此同时 $S'_{uT}-1$ 自身在 $k\to0$ 时仍趋于 $(\gamma/2)(B_u^2-u)$，由确定钟的展开与布朗缩放得到。这是一条可实现单模的完整基准。[自由原近邻热导的严格记录上盖](fusion-descent.md)

## 以真实边噪声测量空间势谱

设开放的物理边图连通，$B$ 是带 $\sqrt{b_e}$ 的站乘边有向关联矩阵；本节的 $B$ 是确定矩阵。令 $V$ 的各列为 $n_i$，原布朗增量的 Gram 是 $\Gamma=B^\mathsf{T}V^\mathsf{T}VB$。对任意预定实边流 $f,g$，可从同一份真实噪声读出
$$
 \lim_{t\downarrow0}\frac{E[(S'_t-1)
  ((f\cdot B_{\rm noise}(t))(g\cdot B_{\rm noise}(t))-t f\cdot g)]}{t^2}
                   = f^\mathsf{T}\Gamma g .                              \tag{12}
$$
这里 $B_{\rm noise}(t)=(B_e(t))_e$。固定有限图时可把 $S'$ 停在 $(1/2,2)$ 以便直接在 $L^2$ 使用 (3)；任一有限阶的短时离开概率为 $O(t^k)$，因为停前系数有界。未停的有限图上，在 $t\rho\le1-\eta$ 区间各扩散系数至多按 $C_{\eta,\mathrm{图}}S'$ 线性增长，故用更高阶矩也能去停。最后用高斯四阶配对即得 (12)。

实际上，下面的加权读数使 (12) **在每个真实时长上逐图精确**。令
$$
 J_f(t)=\sum_e f_e\int_0^t\sqrt{U_i U_j}\,dB_e,
 \qquad K_{fg}(t)=J_f(t)J_g(t)-[J_f,J_g]_t .
$$
则任意 $0<t\rho<1$ 均有
$$
                 E[(S'_t-1)K_{fg}(t)]=t^2 f^\mathsf{T}\Gamma g .         \tag{12a}
$$
为证，用当前坐标 $z=(S',Z)$、$p'_i=(1,n_i)$。定义确定线性算子 $\mathcal A_f z=\sum_e f_e\sqrt{b_e}([z,p'_j]p'_i-[z,p'_i]p'_j)$。沿真实噪声的交叉变差严格满足 $d[z,J_f]_s=\mathcal A_f z_s\,ds$。于是 $E[z_sJ_f(s)]=s\mathcal A_fz_0$。再对 $\int J_f dJ_g$ 分部积分，得 $E[z_t\int_0^t J_f\,dJ_g]=(t^2/2)\mathcal A_g\mathcal A_fz_0$。$\mathcal A_fz_0=(0,VBf)$，$\mathcal A_g(0,v)$ 的时间分量是 $\langle VBg,v\rangle$。最后相加两个次序即得 (12a)。一般 $k$ 次有序 Itô 积分同法给出 $t^k\mathcal A_{f_k}\cdots\mathcal A_{f_1}z_0/k!$。权重每一刻只读当前臂，整个推导保留同步反馈。

这条恒等式还给总臂方差的非渐近两侧值。对任何谱和 $t\rho\le1-\eta$，
$$
             c_\eta t^2\operatorname{tr}D^2
                 \le\operatorname{Var}S'_t\le C_\eta t^2\operatorname{tr}D^2 .
                                                                            \tag{12b}
$$
所需矩界可与图、边钟同时一致。每个扩散向量 $s_e$ 满足 $[z,s_e]=0$、$-[s_e,s_e]=b_e\|d_e\|^2$。将 $(1,0)$ 投到这个切空间，其平方长度是 $\|Z\|^2/(1-s\rho)$。Cauchy 因而给 $d[S']_s/ds\le\rho S'^2/(1-s\rho)$。用 Itô、极大不等式与局部化得所有 $E\sup_{s\le t}|S'_s|^p\le C_{p,\eta}$。令 $J_e=J_{\mathbf e_e}$，在 (12a) 以 $\Gamma_{ef}$ 加总右边得 $t^2\operatorname{tr}D^2$。左边的测试 $K_\Gamma=J^\mathsf T\Gamma J-\sum_e\Gamma_{ee}[J_e]$ 满足 $E K_\Gamma^2\le C_\eta t^2\|\Gamma\|_{\rm HS}^2$。事实上其微分为 $2\sum_e(\Gamma J)_e\sqrt{U_iU_j}dB_e$；每行的四矩由 BDG 与 $U_i\le2S'$ 上盖为 $C_\eta s^2(\sum_f\Gamma_{ef}^2)^2$。Cauchy 给 (12b) 的下界。上界将 (6) 的停前估计升至四阶：$E\langle G_s,DG_s\rangle^2\le3s^2(\operatorname{tr}D^2)^2$，对停前余鞅用 BDG 及积分 Grönwall 得 $E\sup_{s\le t}|S'_{s\wedge\tau}-1|^4\le C_\eta(t^2\operatorname{tr}D^2)^2$。这里 $t\|D\|_{\rm op}\le1$。坏停止后的平方损失由上述不停止的四阶矩乘 $P(\tau\le t)^{1/2}$ 上盖，得到所需上界。

若用随时间独立指定的 $b_e(s)$，写 $B_s$ 为对应的加权关联矩阵，$D(s)=VB_sB_s^\mathsf{T}V^\mathsf{T}$，$C(t)=\int_0^tD(s)ds$。不同边允许在互不相交的时段开放。对确定的平方可积时空测试，仍令 $J_f=\sum_e\int f_e(s)\sqrt{U_iU_j}\,dB_e(s)$。准确恒等式成为
$$
 E[(S'_t-1)K_{fg}(t)]=\left\langle\int_0^t VB_s f(s)ds,
                                             \int_0^t VB_s g(s)ds\right\rangle .          \tag{12c}
$$
两种有序交叉积分在时间分量上正好合成整个时间矩形。特别在不变边钟下，同一固定流分前后半段运行，两个报告的互括号逐路径为零，故只测终点与两段实际噪声便有
$$
 E[(S'_t-1)J_f(t/2)(J_f(t)-J_f(t/2))]=\tfrac14t^2 f^\mathsf{T}\Gamma f.                \tag{12d}
$$
对切换时钟，$\operatorname{tr}C(T)\le1-\eta$ 时 (12b) 的两侧均以 $\operatorname{tr}C(T)^2$ 为尺度。下界在 (12c) 上使用时空 Gram 核，即线性映射 $f\mapsto\int_0^T VB_s f(s)ds$ 的 Gram 算子。其非零谱同 $C(T)$。在其有限维本征方向和上作 (12b) 的 BDG 估计即可：时刻 $s$ 的每行核只积 $r<s$，平方和上盖于完整时空 Hilbert–Schmidt 范数。上界的四阶论证中 $\|\int\langle G_s,D(s)G_s\rangle ds\|_2\le\sqrt3\int\operatorname{tr}(C(s)D(s))ds=(\sqrt3/2)\operatorname{tr}C(T)^2$，而 Grönwall 所付的 $\int\|D(s)\|_{\rm op}ds$ 至多一。

在 $\|C(T)\|_{\rm op}\to0$ 时，(4) 的路径结论亦成立，参照项改为 $(\|G_s\|^2-\operatorname{tr}C(s))/2$，归一为 $\sqrt{\operatorname{tr}C(T)^2}$。这里不须每一瞬时热钟都分散。对于停后的余鞅 $R$，Itô 等距和换序给 $E\int_0^T\langle R_s,D(s)R_s\rangle ds=E\int_0^T\operatorname{tr}[(C(T)-C(r))d[R]_r]\le\|C(T)\|_{\rm op} E\operatorname{tr}[R]_T$。它支付替换 (5) 分子所需的额外小量。分母估计用 $\sup_{s,i}E|\langle G_s,n_i\rangle|^2\le\|C(T)\|_{\rm op}$ 及刚给的热迹积分，余同 (6)。若再有 $\|C(T)\|_{\rm op}/\sqrt{\operatorname{tr}C(T)^2}\to0$，归一高斯过程的内时钟为 $\operatorname{tr}C(s)^2/\operatorname{tr}C(T)^2$。各固定时间线性组合仍是第二高斯混沌，其核的算子范数受有限个 $\|C(T)\|_{\rm op}$ 上盖，二次配对给上述时钟。增量四矩受方差平方的固定倍数控制，按连续方差钟重参给紧性。所以相同终端热图也容许不同的途中频率响应。

取 $f_i=B^\dagger(\mathbf e_i-p^*)$，$B^\dagger$ 为 Moore–Penrose 逆。由 (2)，$VB f_i=n_i$，故 (12a) 以固定真实时长给出任意两站的 $\langle n_i,n_j\rangle$。在三维边长 $R$ 的立方体中，若每枚 $b_e$ 在两个固定正常数之间，则 $\sup_i\|f_i\|_2^2\le C$。这是离散 Neumann 问题的最小流能量。单位边的 Neumann 本征函数平方至多 $8/N$，非恒定本征值为 $4\sum_j\sin^2(\pi k_j/(2R))$；其倒数除以 $N$ 求和在三维一致有界。给定目标 $p^*$，对从 $i$ 到各点的最小流作凸合即可。非单位边由能量比较。这使一份任意远端的电流测量只需有界空间流能量；真实加权读数满足 $EJ_{f_i}(t)^2\le C_\eta t\|f_i\|^2$。若将全体原边钟同时除以 $N$，可按固定时间单位等比例恢复同一读数。这里上盖的是电流读数本身，不代表乘上完整总臂并除以 $t^2$ 后的估计量方差也与体积无关。

完整势谱也能经由真正的高斯报告得到。令 $K=\operatorname{diag}(\sqrt{p^*})(I-\sqrt{p^*}\sqrt{p^*}^{\mathsf T})$，则 $\mathbf1^\mathsf TK=0$、$KK^\mathsf{T}=\operatorname{diag}(p^*)-p^*(p^*)^\mathsf{T}$。选 $a>0$ 使 $T_*=aB^\dagger K$ 的算子范数至多一。观测 $T_*^\mathsf{T}B_{\rm noise}(t)/\sqrt t+(I-T_*^\mathsf{T}T_*)^{1/2}g$，$g$ 是独立标准站点高斯。给此报告后，(3) 的条件预测除以 $a^2$ 仍为中心二次高斯量，其特征值为下列算子的特征值除以二，因 $VB T_*=aVK$：
$$
               \Sigma_* =\sum_i p_i^* n_i\otimes n_i,
                    \qquad \operatorname{tr}\Sigma_*=1 .                  \tag{13}
$$
这是将热梯度的空间差分逆回势的读数，保留原边的独立真实驱动。整个向量报告所需的衰减 $a$ 可依赖体积。上述逐站流估计另给固定一对站的三维有界费用。

该报告有不随近邻热迹缩小的原 Binder 判据。记 $h_i=\langle H_0,v_i\rangle\in[0,\sqrt m]$，$\sum\pi_i h_i=m$。由 (2) 和 $\delta_{ij}\ge0$，对每对 $i,j$，
$$
 b=[-\langle n_i,n_j\rangle]_+\quad\Longrightarrow\quad
 d\ge 2\left[\frac{b}{2+b}\right]^2,
           \qquad \operatorname{tr}\Sigma_*^2\le\frac{4m}{(1-m)^2}.       \tag{14}
$$
第一式用 $q_0/(u_i^0u_j^0)\le(1+\sqrt m)/(1-\sqrt m)$。第二式中，两个独立 $p^*$ 站的配对均值为零。其平方均值至多绝对值均值，后者是负部均值的两倍。乘 $p_i^*p_j^*$ 后，负部至多 $\pi_i\pi_j(h_i+h_j)/q_0^2$。因此自由源若高斯化，(13) 的有效秩必发散，即使未校正的真实热谱有极小总振幅。更一般，若任选一份两端边际各至多 $K\pi$ 的联合读数，则其平均负部至多 $2Km/(1-\sqrt m)^2$，所用站对不必独立。

可以直接在两个独立真实制备上无自乘估计这份平方迹。先共同抽 $I,J\sim p^*$ 独立，之后在两制备各自用 (12a) 的 $t^{-2}(S'_t-1)K_{f_I f_J}(t)$，取两份的乘积。其均值恰为 $\operatorname{tr}\Sigma_*^2$。这些远对只借用已有原边的电流报告，未在两站间增加物理键。

对原自由磁源，更灵敏的单流检验可以直接在两个宏观体窗之间进行。任取确定的 $|f_i|\le1$、$\sum p_i^* f_i=0$，令 $l_i=p_i^* f_i$，取真实电流 $g=B^\dagger l$。用一次补偿平方即得
$$
 k_f=t^{-2}E[(S'_t-1)(J_g^2-[J_g])]=\left\|\sum_i p_i^*f_i n_i\right\|^2,
                     \qquad d\ge\frac{2k_f}{1+k_f}.                      \tag{14a}
$$
由 (2) 及 $p_i^*=\pi_i u_i^0/q_0$，$q_0 k_f=\|\sum\pi_i f_i v_i\|^2-(\sum\pi_i f_i)^2\le\sum\pi_i\pi_j\delta_{ij}=m$。复系数可用两份实正交测试相加。若在三维体盒上 $p_i^*\le C/N$、各 $b_e$ 具有单位量级，则 $\|g\|^2\le C R^2\|l\|^2\le C/R$，由真实 Neumann 谱隙得到。可预选 $c_e=q_0^2/(u_i^0u_j^0)$ 实现各 $b_e=1$。因此在一个预先选定的有界宏观反号磁瓣上，若有限真实热时的 $k_f$ 有正下极限，直接推出原自由源的 Binder 正子列。对固定任意不对称磁源，应用前按真实 $p^*$ 去均值并缩放到单位幅度即可。

在连通原边图上，构造 (14a) 的报告时可以只用二点磁腿与仪器实际使用的势比。确实各 $s_i=u_i^0/q_0$ 的相邻比可从初始边噪声系数取得，共同因子由 $\sum_i\pi_i s_i=1$ 唯一决定。于是 $p_i^*=\pi_i s_i$、$b_e=c_es_i s_j$、$S'_t=\sum_i s_i x_i(t)$ 都能读取。任意后续时刻，$U_i/U_j=(u_i/u_j)s_j/s_i$ 仍由真实边系数给出，而 $\sum_i p_i^* U_i=S'_t$ 由 (2) 恰定出当时的共同因子。这使 (12a) 中的补偿噪声和 (14a) 中的空间流均能在没有预先输入零模质量 $d/2$ 时计算。约束来自原边噪声的真实协同反馈。

周期平源有更锋利的形状界。仅由非零原边模的相对系数，令 $p'_k=(\lambda_k(D_0)/\omega_k)/\sum_{j\ne0}\lambda_j(D_0)/\omega_j$。它们等于 $\nu_k/(1-m)$，也是 (13) 的特征值。对任何预定相对位置 $x$，
$$
 b(x)=\left[-\sum_{k\ne0}p'_k\cos(kx)\right]_+,
       \qquad d\ge\frac{2b(x)}{1+b(x)} .                                \tag{15}
$$
因为原 $\delta_{0x}=m+(1-m)\sum p'_k\cos(kx)$ 非负。同理 $d\ge2\max p'_k/(1+\max p'_k)$。若可用完整归一谱，则 $b=\max b(x)$ 的界已是只利用这份谱及 Gram 逐项非负时的最优常数：任给固定的非负 $p'_k$、共轭对称且无零模，把零模质量取为 $b/(1+b)$ 就得到单位对角、逐项非负的正定核。这一最优性仅针对 Gram 信息，并未声称这样的核都由原最近邻 Ising 实现。

## 已存周期热统计

复用数值 $\beta=0.221654626$ 的四条独立 FK 热链和完整位移轨道，对每盒形成真实 Gram 行 $\delta_{0x}=1-\mathrm{ratio}(x)/2$。Fourier 变换除以体积得到 $\nu$，再按 (7) 乘以最近邻格 Laplace 符号。表中括号是按四条独立链整链删一、在每次重算全部输入比值后的标准误。最后一列使用事先固定的 $x=(R/2,R/2,R/2)$，便于避免从噪声谱中挑最负的位移。

| 周期边长 | $\operatorname{tr}D_0$ | 原边 $r_2$ | $\lambda_{\max}/\sqrt{\operatorname{tr}D_0^2}$ | 二次极限偏度 | 势谱 $1/\operatorname{tr}\Sigma_*^2$ | 对跖形状的 $d$ 下界估计 |
|---:|---:|---:|---:|---:|---:|---:|
| 16 | 0.716(21) | 3349(20) | 0.0976(27) | 0.0740(12) | 154.8(5.2) | 0.1684(80) |
| 24 | 0.653(29) | 10796(81) | 0.0885(25) | 0.0508(16) | 172.6(6.5) | 0.1639(120) |
| 32 | 0.533(23) | 24951(240) | 0.08346(35) | 0.03971(71) | 179.1(1.4) | 0.1564(80) |

偏度按 $2\sqrt2\sum\lambda^3/(\sum\lambda^2)^{3/2}$ 计算。三盒原边谱最大值及每份删一结果都在六重的 $(0,0,1)$ 波数轨道。将平方迹替成不同热链 Fourier 行的六组交叉内积，三盒原边 $r_2$ 分别为 3356、10825、25079；势谱相应为 154.7、171.8、179.6。这是检查平方统计噪声的异链替换，各输入中用到的磁化率归一仍为有限样本估计。独立比较链前后半段所得原边 $r_2$ 分别为 3358/3336、10841/10711、24835/24949。这些同批数据还给直接静态 Binder 约 1.43、1.39、1.44。形状判据只从零模以外的相对谱取值。三种周期尺寸与数值温度尚不足以把 (15) 的正下限外推至无限自由态的精确临界缩放。[FK 完整轨道原始批](../output/ghost-thermal-probe.spectrum-block.csv.gz) · [位移轨道与原读数定义](ghost-thermal-probe.md)

## 非均匀自由盒的单流证书

在同一数值逆温度下，另取已有自由切片的全体平源输入，体内 $F_i,u_i^0$ 随位置变化。预先选 $f_i=\operatorname{sgn}(2z_i+1-L_z)$，$z_i=0,\ldots,L_z-1$，奇层的中面取零。自由盒的正反对称保证 $\sum p_i^*f_i=0$。按原切片的区间误差，用 256 位 Arb 重新计算 (2)、(13)、(14a)，并由 $\sum_{e,e'}b_e b_{e'}\langle d_e,d_{e'}\rangle^2$ 计算所有原近邻等钟 $c_e=1/N$ 的平方迹。下表的 Binder 证书均向下截断；谱秩和直接 Binder 列为近似值。

| 自由盒 | 原边 $r_2$ | 势谱有效秩 | 两半单流的严格 Binder 下界 | 直接 Binder |
|---|---:|---:|---:|---:|
| $3\times3\times3$ | 24.795 | 17.302 | 0.12060 | 0.56818 |
| $4\times4\times4$ | 59.664 | 29.939 | 0.13402 | 0.48073 |
| $4\times4\times6$ | 89.796 | 35.567 | 0.15867 | 0.42677 |
| $4\times4\times8$ | 120.008 | 38.064 | 0.17018 | 0.36804 |

这些下界采用有限盒原自旋转移矩的误差包络，不含抽样误差。长条的两条横边保持四，四个有限盒均未决定三维无限自由极限。[自由切片的原始转移数据](../output/ghost-thermal-probe.slice-input.csv.gz) · [切片的区间误差与几何约定](ghost-thermal-probe.md)
