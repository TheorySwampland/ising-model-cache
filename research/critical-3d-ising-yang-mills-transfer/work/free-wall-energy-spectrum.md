# 一张自由壁的磁谱与两张自由壁的热响应

在三维最近邻、单位耦合、零场无限自由态记 $c=\beta_c$、$q(r)=G_c(0,re_d)$。若所有磁场子列高斯，已有 $q(r)=r^{-3/2+o(1)}$。下述三维结论都只需这个平方边际，容许振幅振荡。四维对照均在该维数自己的精确临界耦合。取站镜 $\Pi=\{x_d=0\}$ 及真自由半空间 $H=\{x_d\ge1\}$，记 $\theta$ 为此镜的反射，$x_r=re_d$。用 $D_r$ 表示第 $r$ 层一枚切向近邻键的全格能量减自由半格能量。这里 $d=3,4$，置 $a=d/2$。

## 一个真实格层内的有号磁方差

记 $\nu_{\rm f}^r,\nu_{\rm b}$ 为第 $r$ 层自由半格和全格自旋的横向 Fourier 谱，质量均为一。$\mu_r$ 是全格 $x_r$ 与镜像层的横向谱，傅里叶系数为 $G_c(2re_d+z)$。$\pi_r$ 是用整张 $\Pi$ 上的自旋作最佳线性预测所得的第 $r$ 层磁化谱，写 $U_r=\pi_r(\mathbb T^{d-1})$。下列正测度和总量恒等式只用原格模型，
$$
 \kappa_r=\nu_{\rm f}^r-\nu_{\rm b}+\mu_r,\qquad
 0\le 2(\mu_r-\pi_r)\le\kappa_r,\qquad
 \kappa_r(\mathbb T^{d-1})=q(2r).                                    \tag{1}
$$
有限对称自由盒中，给定站镜的全部自旋，镜两侧真实自旋条件独立且互为镜像。故 $\mu_r$ 是完整条件磁化的谱，减去线性预测给正测度。另将镜两侧的同一磁窗作同号相加，对所有实系数使用去掉截面实际格键后的逆协方差序，得半格方差至少为全格方差加跨镜协方差、再减两倍的面线性预测方差。两项合用即得 (1)，总量取单站，用 $\sigma_x^2=1$。固定有限格支撑再作自由耗尽，整面线性预测按原面行的平方可和性取极限。若 $\Gamma_r(k)$ 记两真层相距 $r$ 的全格横谱密度，$U_r$ 就是 $\int|\Gamma_r(k)|^2/\Gamma_0(k)\,dk/(2\pi)^{d-1}$，只需未改的全格二点。[真实删域与原格整面投影 (4a)、(4d)](irreducible-magnetic-response.md#自由半空间中超过原全格的一族真实磁涨落)

令 $h_r=q(2r)-G_c(2re_d+e_1)$。对 $\tau(k)=(1-\cos k_1)/2$ 有
$$
 \int\tau\,d\kappa_r=(D_r+h_r)/2,\qquad
 \int\tau\,d\mu_r=h_r/2,\qquad
 0\le h_r\le C r^{-2}q(\lfloor c_0r\rfloor).                        \tag{2}
$$
末式在任一维数使用同一枚坐标镜与两枚面对角镜。以 $\delta_v=\tau_v+\tau_{-v}-2$ 记格二阶差，则 $2\delta_{e_1}=\delta_{e_d+e_1}+\delta_{e_d-e_1}-2\delta_{e_d}-\delta_{e_d}\delta_{e_1}$。沿右式每条在 $2re_d$ 有宏观投影的真实格镜法向，正转移二阶差至多 $C r^{-2}q(c_0r)$。混合项只需在三个相邻站取法向 $e_d$ 的二阶差。[两斜镜的格二阶差 (6)](anisotropic-bond-channel.md#法向磁差及无迹量的全空间上盖)

三维已有 $D_r=r^{-3/2+o(1)}$。四维的实际上下盖，以及正对数三维的量值，为
$$
 \begin{array}{ll}
 c\,r^{-2}L^{-8}(1+\log L)^{-2}\le D_r\le C r^{-2} & (d=4),\\
 c_\alpha r^{-3/2}L^{-7\alpha-4}(1+\log L)^{-2}\le D_r
       \le C_\alpha r^{-3/2}L^\alpha
       & (d=3,\quad q(r)\asymp r^{-3/2}L^\alpha,\quad\alpha>0),
 \end{array}\qquad L=\log(2+r).                                    \tag{3}
$$
上盖可直接条件于站镜。全格同层二点等于对应的平均条件截断二点加镜像二点。任意壁号下，Ding–Song–Sun 的逐对磁协方差比较使前项至多为自由二点。下盖只剪最近界面上一片边长 $\asymp r$ 的法向键。四维有 $\asymp r^3$ 枚，每枚对测键的真热导至少 $c r^{-4}L^{-8}$，片上单磁腿行和至多 $Cr$。逐键温积分保留的剂量至少 $c/[r(1+\log L)^2]$。第三维相应三量是 $r^2,\ c_\alpha r^{-3}L^{-6\alpha-4},\ C_\alpha r^{1/2}L^\alpha$。全删平面由 GKS 支配这次局部减键。四维的带两标温积分使用几何键的真实总单位，带标尾只取决于片的磁行和与两条长腿，证明与三维相同。[真半空间及远键温积分 (10)、(11a)](local-bond-damage.md#只改远处格段方片或厚壳时的原键能温差) · [四维的逐键热导及磁核 (2)–(4)](four-dimensional-detour.md#四维的一枚真实近邻键) · [任意外场的逐对磁比较](https://arxiv.org/abs/2107.09243)

由 (1)–(2)，全格两点的面线性预测精度有严格余量，
$$
    2U_r-q(2r)\ \ge\ (D_r-h_r)/2 .                                 \tag{4}
$$
具体在正测度 $\kappa_r-2(\mu_r-\pi_r)$ 上取 $0\le\tau\le1$ 测试，右侧还可加 $2\int\tau\,d\pi_r$。故三维全高斯时只靠未改全格二点，$2U_r/q(2r)-1$ 便至少为 $r^{-o(1)}$。在 (3) 的正对数支，至少为 $c_\alpha L^{-8\alpha-4}(1+\log L)^{-2}$。任一列严格失付这个下盖就能返回原磁场。

两种纯的协方差切核给出不同的参照值。三维的纯 Riesz 核在横向二维写成 $Q_s(z)=(|z|^2+s^2)^{-p/2}$，$0<p<2$。置 $\nu=1-p/2$，其面线性预测核为
$$
 P_s(z)=\frac{\nu s^{2\nu}}{\pi(|z|^2+s^2)^{1+\nu}},\qquad
 P_s*Q_0=Q_s,\qquad U(s)=\int P_s Q_s=\nu s^{-p}.                  \tag{4a}
$$
卷积可由 $Q_s$ 的 Gaussian 积分取横 Fourier 变换核对。$\widehat Q_s/\widehat Q_0$ 与 $\widehat P_s$ 均为 $2^{1-\nu}(s|k|)^\nu K_\nu(s|k|)/\Gamma(\nu)$。最后一积在极坐标只剩 $\int_{\mathbb R^2}(|z|^2+s^2)^{-2}\,dz=\pi/s^2$。故预测比 $U(s)/Q_{2s}(0)=2^p(1-p/2)$，在 $p=3/2$ 是 $1/\sqrt2$。由 (4)，这样的原格列上 $D_r/q(2r)\le2(\sqrt2-1)+o(1)$。纯单质量 Yukawa 的每个非零横动量只有一个转移能量，$\Gamma_s(k)^2/\Gamma_0(k)=\Gamma_{2s}(k)$，预测比为一。向原格传这两个值时，须在归一后的每个非零紧横频带得到层谱及预测商收敛，并有镜谱总量的收敛。在这两个纯切核中，极限镜谱质量恰为极限 $Q_{2s}(0)$，且在横动量零点没有原子。于是由 $0\le\pi_r\le\mu_r$ 同时去掉近零及高频尾。单知两点幂时使用 (4) 本身。[实际层谱及整面投影的格极限](irreducible-magnetic-response.md#自由半空间中超过原全格的一族真实磁涨落)

一个无需比较近似幂次的检验只需测几枚相邻自旋。令 $T$ 为一格切向平移，$X_{r,m}=2^{-m}(1-T)^m\sigma_{x_r}$。其实际方差差满足
$$
 q(2r)\left(\frac{D_r+h_r}{2q(2r)}\right)^m-\frac{h_r}{2}
 \ \le\ \operatorname{Var}_{H}^{\rm f}X_{r,m}
              -\operatorname{Var}_{\rm full}X_{r,m}
 \ \le\ q(2r),\qquad m\ge1.                                         \tag{5}
$$
精确中项是 $\int\tau^m(d\kappa_r-d\mu_r)$。在正测度 $\kappa_r/q(2r)$ 上用 Jensen，对镜谱使用 $\tau^m\le\tau$。因而对每个固定整数 $m\ge1$，中项最终严格为正，三维平方边际为 $r^{-3/2+o(1)}$，实际四维为 $r^{-2+o(1)}$。这也适用于 (3) 的任意整数 $m=m(r)=o(\log r/\log\log r)$。若某个固定 $m\ge2$ 沿无穷多个三维半径给非正的方差差，便有非高斯子列。例如 $m=2$ 只读全格与自由层对一格、两格两点的亏损，其差须有 $4D_r-D_r(2e_1)>0$，$D_r(2e_1)$ 用两格位移替换一格定义。

同一层的高低频还可分别积分。固定 $0<\gamma<1$，令 $A_r=\{k:|k|\ge r^{-\gamma}\}$，$|k|$ 取基本周期胞中到零的距离。则
$$
  \nu_{\rm f}^r(A_r)-\nu_{\rm b}(A_r)
      =\nu_{\rm b}(A_r^c)-\nu_{\rm f}^r(A_r^c)=r^{-a+o(1)}>0.       \tag{6}
$$
由 (2)，低频区对 $\int\tau\,d\kappa_r$ 至多付 $C r^{-2\gamma}q(2r)$。镜谱在高频区的质量至多 $C r^{2\gamma}h_r$，对所有切轴合计同式即可。两笔都是 $o(D_r)$，而高频超额至多 $\kappa_r(\mathbb T^{d-1})$。因此 $\sum_r r^{3/4}[\nu_{\rm f}^r(A_r)-\nu_{\rm b}(A_r)]$ 在三维平方边际必须发散，在四维精确临界绝对收敛。式 (5) 给相同的求和检验，探针支撑可完全固定。上述结论的尺度幂均对全部大半径成立。

在三维正对数幂支，还可检验移动自由壁一格的实际键能增量 $a_j=D_{j-1}-D_j\ge0$。有
$$
 \sum_{j\ge4} j^{3/2}(\log j)^{3\alpha+1}(1+\log\log j)\,a_j
       =\infty .                                                       \tag{6a}
$$
四维真实模型此和对任意固定的对数及迭代对数幂均有限。按正项分部求和，三维等价于用 $j^{1/2}(\log j)^{3\alpha+1}(1+\log\log j)$ 对 $D_j$ 求和发散。换成 (6) 的真实高频超额仍发散，因为该项在所有大半径至少为 $cD_j$。由 (4)，只量未改全格二点，也必须有 $\sum_{j\ge4}j^{-1}(\log j)^{4\alpha+1}(1+\log\log j)[2U_j/q(2j)-1]=\infty$，因为同权下镜差 $h_j$ 的费用可和。

为证，取 $T_k=2^{3k}C_{\rm b}(2^k)$，$C_{\rm b}$ 是完整临界格的一对轴向邻键热协方差。由原相邻磁环的带权反射估计，将 $R=2^k$ 的易感率每次除固定 $D>1$，至多走 $C_\alpha\log k$ 级。其余内核可吸收至 $p_R\ge c/(\log R)^{2\alpha+1}$ 的一半。所计半径 $n_i$ 满足 $\log_2 n_i=k-(2i/3)\log_2D+O_\alpha(1)$，各自 $n_i^{3/2}h_{r_i}\asymp k^\alpha$。于是该估计及 Cauchy–Schwarz 给 $\sum_iD^{-i}n_i^3 C_{\rm b}(n_i)\ge c k^{-2\alpha-2}$。轴向正谱使 $C_{\rm b}$ 非增，可在有界偏差的左端取二进半径上盖每项。再对 $N\le k\le2N$ 求和，由 $\sum_iD^{-i}<\infty$ 得 $\sum_{k=N-C\log N}^{2N}T_k\ge c N^{-2\alpha-1}$。[原相邻磁环的均值与逐环费用 (3)](thermal-shell-separation.md#相邻的易感率环)

取固定小的二幂倍数 $r=2^{k-C_0}$，使删壁方片内每枚键与测键的 $\ell^1$ 距离加一至多 $2^k$。保留 $T_k$ 的实值在 (3) 所用温积分中，便有 $r^{3/2}D_r\ge c T_k/[k^\alpha(1+\log k)^2]$。热量与磁腿平方的比所需的对数至多 $C_\alpha(1+\log k)$，由逐键全半径下盖保证。每个 $[r/2,r]$ 用 $D_j\ge D_r$，该段的加权 $D_j$ 之和至少为 $c T_k k^{2\alpha+1}/(1+\log k)$。取 $N=2^m$，上述每个 $k$ 区间总计至少 $c/(1+\log N)$，各区间重叠有界，得到 (6a)。四维直接对 (3) 上盖作同一分部求和。

## 两张自由壁的实际配分与相邻厚度之差

在无限法向、横截面为有限自由盒 $\Gamma$ 的原柱中，选两张相距 $n$ 格的平行切面 $A,B$。每张切面移除跨过它的全部法向键。记 $\Psi_{\beta,\Gamma}(n)$ 为 $\log[Z_{AB}Z/(Z_AZ_B)]/|\Gamma|$，四个配分均用同一宿主耗尽。再令 $\Gamma\uparrow\mathbb Z^{d-1}$ 得 $\Psi_\beta(n)$。这是两个真自由壁的对数配分交互，以单位横面积计。存在性也可只在 $A$ 的耦合从零升至 $\beta$ 时积分同一固定键的两种能量差，$B$ 分别全开或全删。横向取自由极限时每个局部能量有界、逐点收敛，横边的固定宽领占比趋零。

写 $P_n(\beta)$ 为 $n$ 层全自由膜的对数配分除以横面积后取横向极限，$p_\infty(\beta)$ 为全格每站压强，所有对数用同一种自旋归一化。对任一 $\beta>0$ 有
$$
 \mathcal F_\beta(n)=\Psi_\beta(n)-\Psi_\beta(n+1)
         =p_\infty(\beta)-[P_{n+1}(\beta)-P_n(\beta)]
         \ \ge\ \mathcal F_\beta(n+1)\ \ge0.                         \tag{7}
$$
事实上有限横截面的对称转移 $T_\Gamma$ 严格正定。记其 Perron 值、单位向量为 $\lambda,\Omega$，$b$ 为自由端向量。一道切面将该步转移换成 $|b\rangle\langle b|$。因此 $|\Gamma|\Psi_{\beta,\Gamma}(n)=\log\langle b,(T_\Gamma/\lambda)^{n-1}b\rangle-2\log\langle b,\Omega\rangle$，是正谱和的对数，随 $n$ 非增且凸。相邻厚度作差就消去端向量的归一项。$|\Gamma|^{-1}\log\lambda\to p_\infty$ 由盒边被删键数与体积之比得到。固定 $n$ 后取横向极限即得 (7)。

在三维剩余平方边际及四维真实临界，有
$$
 \Psi_c(n)=n^{1-d+o(1)},\qquad
 \mathcal F_c(n)=n^{-d+o(1)} .                                      \tag{8}
$$
下盖保留真壁与一整带切向热键。令 $W$ 在距 $A$ 为 $n$ 至 $2n$ 的每一层每站取一枚同向切向键，$\theta$ 现指交换 $A,B$ 的中镜。把删 $A$ 的因子与 $W$ 上的真实负热指数分别放在镜两侧。将后者在全格中心化，再用反射 Cauchy–Schwarz，第一自配对给两切面的 $\Psi$，第二自配对给 $W\cup\theta W$ 的全格对数矩母函数。Jensen 使一张自由壁的均值亏损留在线性项。因此对 $0\le t\le c/2$，
$$
 \Psi_c(n)\ \ge\ 2t\sum_{j=n}^{2n}D_{j+O(1)}
                         -C t^2 V_d(n),\qquad V_d(n)\le n^{1+o(1)}. \tag{9}
$$
这里整数偏移只是站镜深度与被删的半格面之间的固定换算。$V_d(n)$ 可以用两带中每对层的 $\sum_{y\in\mathbb Z^{d-1}}G_c((y,j-k)+O(1))^2$ 之和上盖，端点偏移取有限枚。的确从零到 $t$ 只减小原键，对数矩母函数二阶导是同一正耦合图的带能量方差。Lebowitz、GKS 与磁腿 Cauchy–Schwarz 给上述平方和。横向求和至多 $C_\epsilon(1+|j-k|)^{-1+\epsilon}$，再对带层合计。证明先在有限自由截面的无限柱作反射，按面积取横向极限，带中两条原磁腿可一直由全格两点上盖。选 $t\asymp(\sum D_j)/V_d(n)$，用一个满足上述幂的确定上盖代 $V_d(n)$ 即得 $n^{1-d-o(1)}$。四维可取 $V_4(n)\le Cn\log(2+n)$。

上盖要改变同一柱中全部保留键的温度。写 $b_\beta^+(r)$ 为半宽 $r$ 正边界立方的中心磁化。则
$$
 |\partial_\beta\Psi_\beta(n)|
    \le C\sum_{r\ge c_1 n}b_\beta^+(\lfloor c_2r\rfloor)^2,\qquad
 \Psi_c(n)\le C\sum_{r\ge c_1 n}\int_0^c
                               b_\beta^+(\lfloor c_2r\rfloor)^2\,d\beta .
                                                                         \tag{10}
$$
可先在有限盒对四个真实配分一起积分。对每一枚原键，从 $A,B$ 中选距它较远的切面，距离记 $\rho$。四项可两两比较该切面开或删。每对图在以所查键为心、半宽 $\rho/3$ 的盒内参数完全相同，其中可已去掉较近的切面。此盒取自身自由或全正外壁，用增键比较夹住两种全图键能。正外壁的截断两点由 Ding–Song–Sun 上盖于自由两点，剩下的两个正磁化由完整齐次盒的 $b_\beta^+$ 上盖。若所查键本属较近切面，实际被删的项按零处理，另两项照旧。每个纵深重数有一致上盖，且 $\rho\ge n/2-O(1)$，可对全部法向位置绝对求和。有限横盒缺的横向键作零耦合，使用相同局部比较。先在积分形式取极限，导数形式在几乎处处成立。

这里 $b_c^+(r)\le r^{-a/2+o(1)}$ 及无序侧轴向指数长度 $\xi_\beta\le(c-\beta)^{-1/a-o(1)}$ 均为原模型估计。三维由原正边界上盖及同一 $\chi(\beta)\asymp u_s$ 的 $(c-\beta)u_s\le s^{o(1)},\ \xi_\beta\le s^{1+o(1)},\ u_s=s^{3/2+o(1)}$ 得到，容许任意振荡。四维使用 wired FK 单臂和真实无序长度定理。GHS 将外壁的各个有限正场从零积分到实际边界场，给 $b_\beta^+(r)\le C r^{d-1}\exp(-c'r/\xi_\beta)$。因此对任意固定 $\epsilon>0$，$c-\beta\ge r^{-a+\epsilon}$ 的积分超多项式小，余下宽度至多 $r^{-a+\epsilon}$，可用 $b_c^+(r)$ 上盖。代 (10) 得 $\Psi_c(n)\le n^{1-d+o(1)}$。最后由 (7)，$\mathcal F_c(n)$ 至多 $C\Psi_c(\lfloor n/2\rfloor)/n$，且至少 $[\Psi_c(n)-\Psi_c(\lfloor n^{1+\epsilon}\rfloor)]/n^{1+\epsilon}$。令 $\epsilon\downarrow0$ 即得 (8)。[三维正边界磁化](boundary-marginal.md) · [三维近临界的长度及热窗 (3)–(4)](../../critical-3d-ising-free-tangent/work/near-critical-length-amplitude.md) · [四维 wired FK 单臂，定理 1.4](https://arxiv.org/html/2510.23423v2#S1.Thmtheorem4) · [四维真实长度，定理 1.6](https://arxiv.org/html/2404.05700v2#S1.Thmtheorem6)

## 自由膜配分交互的半值温度

固定 $0<\theta_0<1$。对每个充分大 $n$，$\Psi_{c-\delta}(n)=\theta_0\Psi_c(n)$ 有解，且每个解都有
$$
 \delta=n^{-a+o(1)} .
 \qquad
 \text{另有 }\delta_n=n^{-a+o(1)}
       \ \text{使}\quad
 \partial_\beta\Psi_{c-\delta_n}(n)=n^{\,1-a+o(1)}>0 .             \tag{11}
$$
在全部 $\delta\le n^{-a-\epsilon}$ 中，(10) 第一式与 $b_c^+$ 给变化至多 $n^{1-2a-\epsilon+o(1)}=o(\Psi_c(n))$。在全部 $\delta\ge n^{-a+\epsilon}$ 中，只积分到 $c-\delta$。此段指数长度一致至多 $n^{1-c_\epsilon}$，对 $r\ge c_1 n$ 求和时可用上述整段指数上盖，得 $\Psi_{c-\delta}(n)=O_{\epsilon,M}(n^{-M})$ 对任意固定 $M$。连续性和两端值给所有解的断言，无须知道压强沿温度的导数符号。剩余中段的有号温积分至少为 $n^{1-2a-o(1)}$，其长度至多 $n^{-a+\epsilon}$，而导数处处有 (10) 的绝对上盖。对 $\epsilon\downarrow0$ 作慢对角即可取到所称的正导数。

式 (7) 允许只量厚度相邻的普通自由膜。若三维有 $\sum_n n^{5/2}\mathcal F_c(n)<\infty$，即排除平方边际，四维实际临界时此和收敛。式 (11) 还允许两维都具有通常的临界 Casimir 力幂，仍由实温半值区分。原三维模型是否确有 (5) 的符号反转、(4) 的面预测亏损或 (11) 的温宽偏离，仍待独立估计。
