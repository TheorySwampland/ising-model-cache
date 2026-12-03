# 用原转移质量隙截断两腿截肢后的热余项

在三维最近邻、零外场的无限自由态，考虑全高斯反设下固定倍率条件失效的分支，特别是 $p_*=3/2$。下文沿[原谱连续倍率选择 (6)](covariance-spectrum.md)在 $\theta=3/4$ 给的同一列整数半径。存在一枚原格有号线性滤波，它严格消去质量和最近邻动能。只要实际轴向指数长度 $\xi_\beta\le R/4$，从零耦合积至该温度的净余项就非正。接近临界时，同一余项至少为 $3/512$ 个临界逆磁谱单位。两端的符号都用正法向频率得到。

## 两条外腿和第三阶法向滤波

固定横向动量 $k_\parallel=(1/4,1/4)/R$，必要时取同一纤维的 $o(1/R)$ 扰动，置 $b=7/8$、$k_R(s)=(k_\parallel,2\arcsin(\sqrt{s}/(2R)))$，写 $q_\beta(s)=1/\widehat G_\beta(k_R(s))$。在 $b$ 附近定义

$$
 A(q)=-q''(b)/2,\qquad B(q)=q'''(b)/6,\qquad
                   \mathcal L q=B(q)-A(q)/16.                         \tag{1}
$$

转移谱在 $s=b$ 的真实倾斜给概率变量 $X=[b+2R^2(\cosh E-1)]^{-1}$，满足 $q_\beta(b)/q_\beta(b+y)=E(1+yX)^{-1}$。记 $\mu=EX$、$v=\operatorname{Var}X$。在 $b$ 对实际函数求导，以及对 $X^{1/2}$ 和 $X^{1/2}(X-\mu)$ 用 Cauchy–Schwarz，给出

$$
          A(q)/q(b)=v,\qquad B(q)/q(b)=E[X(X-\mu)^2]\ge v^2/\mu .   \tag{2}
$$

当 $\mu=0$ 时两导数皆零。所选临界原尺度的 $\mu\to3/4$、$\liminf v\ge3/32$，而且任意固定 $T<\infty$ 的整个真实冷侧温窗 $(\beta_c-\beta)u_R\le T$ 给相同的归一转移谱，$u_R=\sum_{Q_R}G_c$。因此

$$
 \liminf_R\inf_{0\le(\beta_c-\beta)u_R\le T}
                   \frac{\mathcal Lq_\beta}{q_c(b)}\ge\frac{3}{512}.
                                                                    \tag{3}
$$

取温窗内任意序列即可证一致性，因为同一列上 $q_\beta(b)/q_c(b)\to1$。没有要求尺度轨道齐次，亦未把高斯切向用于同一格星内的自旋乘积。[谱的温窗、均值与方差](covariance-spectrum.md) · [三次原格条件方程的融合接触](../../critical-3d-ising-free-tangent/work/fused-curvature.md)

对固定亚临界温度，转移能量在相应磁态的支撑满足 $E\ge1/\xi_\beta$。给一个格点证明：横向部分 Fourier 变换的时间 $n$ 二点绝对值至多 $\sum_z G_\beta(z,n)$。轴向 $G_\beta(ne_3)$ 的正谱给 $G_\beta(ne_3)\le e^{-n/\xi_\beta}$，MMS 给 $G_\beta(z,n)\le e^{-\max(n,|z|_\infty)/\xi_\beta}$，故上述横向和至多 $C_\beta(1+n)^2 e^{-n/\xi_\beta}$。另一方面该磁态的自身转移矩为正能谱的 $e^{-nE}$ 积分。这排除所有 $E<1/\xi_\beta$ 的质量。在 $\xi_\beta\le R/4$ 时，$X\le[b+R^2/\xi_\beta^2]^{-1}\le(b+16)^{-1}<1/16$。由 (2) 直接得到

$$
         B(q_\beta)\le(b+16)^{-1}A(q_\beta),\qquad
                         \mathcal Lq_\beta\le0 .                     \tag{4}
$$

这个符号容许 $q_\beta(b)/q_c(b)$ 任意大。[原格转移谱及 MMS 的规范](../../critical-3d-ising-free-tangent/work/near-critical-length-amplitude.md)

## 同一真实温度带的有号积分

设 $U_\beta=-\kappa_{4,\beta}$，用一个外端钉于原点写

$$
 E_\beta(z)=\sum_{y,j} U_\beta(0,z,y,y+e_j),\qquad
 e_\beta(s)=\frac{\widehat E_\beta(k_R(s))}{\widehat G_\beta(k_R(s))^2}.
$$

实际最近邻温度导数为 $\partial_\beta q_\beta(s)=\lambda(k_R(s))-6+e_\beta(s)$。其中 $\lambda(k_R(s))=2\sum_{j=1,2}(1-\cos k_j)+s/R^2$，故 (1) 精确消掉整项。对紧亚临界温区，$0\le U_\beta(0,z,y,y+e_j)\le G(0,y)G(z,y+e_j)+G(0,y+e_j)G(z,y)$，指数衰减保证与三阶法向求导交换。$\mathcal Lq_0=0$，所以 (4) 给的是原 $e_\beta$ 在全部较热历史的有号净预算。[原温度微分 (2)](../../critical-3d-ising-free-tangent/work/ym-propagator.md)

取 $\beta_H(R)=\sup\{\beta<\beta_c:\xi_\beta\le R/4\}$。指数长度随温度向临界单调，亚临界 $q_\beta$ 连续；(3)–(4) 保证大 $R$ 时该分界低于所选冷窗。由左连续极限可在 $\beta_H$ 使用 (4) 的末一不等式，无需指数长度在分界点等于 $R/4$。依 (3) 作慢对角选择 $T_R\uparrow\infty$，使 $\beta_C=\beta_c-T_R/u_R$ 满足同一下极限。于是

$$
 \liminf_R\frac{1}{q_c(b)}\int_{\beta_H}^{\beta_C}\mathcal L e_\beta\,d\beta
                  \ge\frac{3}{512},\qquad
              \xi_\beta>R/4\quad(\beta_H<\beta<\beta_C).             \tag{5}
$$

这里两条外腿已按每一实际温度的 $\widehat G_\beta$ 分别截去。$\beta_H$ 趋临界，因任何固定亚临界温度的指数长度有限。在此之前的净积分可以为负，(5) 并未上盖其绝对变差。

这段温度还有由临界两点直接给出的上端。沿用 $H_R=u_R/R^{3/2}$、$P_R=R^{-1/2}\sum_{j\le R}(j+2)G_c(je_1)$、$J_R=H_R^2$、$B_R=\sum_{Q_R}G_c^2$，令 $K_R=1+H_R(1+P_R)$。设 $t=(\beta_c-\beta)u_R$、$V=\chi(\beta)/u_R$。[真实长度及热幅度 (3)–(4)](../../critical-3d-ising-free-tangent/work/near-critical-length-amplitude.md)给

$$
 \xi_\beta/R\le C[(VH_R)^{2/3}+\sqrt{VH_R(P_R+VH_R)}],\qquad
 V\le C[B_R/t+(J_R/t)^2].
$$

一旦 $\xi_\beta>R/4$，第一式迫使 $VH_R(1+P_R)\ge c$。第二式于是给 $t\le C(B_RK_R+J_R\sqrt{K_R})\le C' B_RK_R$，因为 $J_R\lesssim B_R$。因此 (5) 的全部区间都落在

$$
              T_R\le (\beta_c-\beta)u_R\le C B_R K_R .               \tag{6}
$$

若 $G_c(ne_1)=n^{-3/2}\ell(n)$ 正则变化，则 $P_R\asymp H_R\asymp\ell(R)$，(6) 上端为 $C B_R(1+\ell(R)^2)$。在一般边际 $p_*=3/2$ 也可沿同一曲率序列直接使用实测 $B_RK_R$。由 $q_c(b)\asymp1/u_R$，(5) 还给带内真实温度的 $\mathcal L e_\beta\ge c/(B_RK_R)$。相比先前的任意高阶差分与两端 Taylor 估计，(4) 在物理长度不足四分之一时已取得有号上盖，且无需先指明 $V$ 或正则变化。[旧高阶热差分 (10)–(12)](../../critical-3d-ising-free-tangent/work/ym-propagator.md) · [正则边际的二阶差分热上端 $B_R^{5/2}$](../../critical-3d-ising-free-tangent/work/near-critical-length-amplitude.md)

## 只用四个正法向频率

令 $s_i=b+ih$，$0\le i\le3$，$h>0$ 是足够小的固定常数。用相应节点的差商 $A_h(q)=-[s_0,s_1,s_2]q$、$B_h(q)=[s_0,s_1,s_2,s_3]q$，置 $\mathcal L_h=B_h-A_h/16$。它同样消去原质量及最近邻项。为说明热侧的符号，固定横向动量，沿法向转移的 $g=1/q$ 是 Stieltjes 函数，其常数项允许 $e^{-E}=0$。其余谱的极点参数 $t=2R^2(\cosh E-1)$ 皆不小于 $T_0=R^2/\xi_\beta^2$。于是其倒数为完全 Bernstein 函数

$$
 q(s)=A_0+B_0s+\int \frac{s}{s+t}\,\nu(dt),\quad A_0,B_0\ge0,
                  \qquad\operatorname{supp}\nu\subset[T_0,\infty).
$$

支撑声明也可先对原转移 Stieltjes 测度取有限离散近似：$g$ 在 $(-T_0,0)$ 实解析且严格为正，倒数的各负极点在相邻的 $g$ 极点之间交错，分解后 $\nu$ 为正。此结论由在 $s=b$ 归一的紧化谱弱极限传递，向无穷逃逸的部分至多成为仿射项。将 $s/(s+t)$ 逐个代入即得 $A_h=\int t\,d\nu/\prod_{i=0}^2(s_i+t)$，$B_h$ 的分母多一个 $s_3+t$。因此在 $\xi_\beta\le R/4$ 上同样有 $\mathcal L_h q_\beta\le0$。冷侧用 $0\le X\le1/b$ 及正参数的导数界，$\mathcal L_h q/q(b)=\mathcal L q/q(b)+O_b(h)$，误差与尺度和温度无关。选择固定 $h$，(5) 用 $\mathcal L_h$ 和 $3/1024$ 仍成立，相应慢对角的 $T_R$ 可与 (5) 共用。整个推导只读到四枚实际 $e_\beta(s_i)$。

还可识别测量的真实有源图项。在同一亚临界温度独立取 $X_1,X_2\sim G_\beta/\chi(\beta)$、均匀有向最近邻步 $e$，再抽端点为 $(-X_1,0)$、$(e,e+X_2)$ 的两根相互独立有源电流。令 $Z=X_1+e+X_2$，$C$ 表两根在并图中接通，$H_i=\widehat G_\beta(k_R(s_i))/\chi(\beta)$。写 $\mathcal L_h f=\sum_i a_i f(s_i)$。精确有

$$
 \mathcal L_h e_\beta=6\sum_i a_i\,
     \frac{\operatorname{Cov}_\beta(\cos(k_R(s_i)\cdot Z),\mathbf1_C)}{H_i^2} . \tag{7}
$$

这是有源换色后使用 $E\cos(k\cdot Z)=\varphi(k)H_i^2$，$\varphi(k)=1-\lambda(k)/6$。含 $\Pr(C)\varphi(k)$ 的整项精确消失。这一层消去对每个实际温度成立。目标上界只须控制 (7) 有号积分的正侧，旧单点分数的两枚格距接触不再自行贡献固定正数。[原有源换色与外端偏置](../../critical-3d-ising-free-tangent/work/ym-propagator.md) · [局部三次分数在全截肢后的接触](../../critical-3d-ising-lorentzian/work/gradient-cubic-self-energy.md)

## 在相关长度与观测窗可比时支付平滑的内部相对动量

令 $J$ 为正权最近邻步核，取归一为三枚正向单位步各有权一，或等价地将其对称化。取宽度 $r=\lfloor\epsilon R\rfloor$ 的非负格上平滑概率核 $W_r$，支撑在 $Q_r$ 且 $\|W_r\|_\infty\le C r^{-3}$。在 $E_\beta$ 的两枚内部槽用 $J_r=J*W_r$ 代替 $J$，所得 $E_{\beta,r}$ 仍是实际原测度的四阶累积量和，$e_{\beta,r}(s)=\widehat E_{\beta,r}(k_R(s))/\widehat G_\beta(k_R(s))^2$。这是在原键插入中乘平滑的内部相对动量滤波 $\widehat W_r$，可与 $J-J_r$ 精确相加还原原插入。设所有原磁切向高斯。对固定 $A<\infty,\epsilon>0$，有

$$
  \lim_{R\to\infty}\sup_{\beta:\,\xi_\beta\le AR}
               u_R^{-2}\sum_z E_{\beta,r}(z)=0,
 \qquad
  \lim_{R\to\infty}\sup_{\beta:\,R/4\le\xi_\beta\le AR}
               K_R^{-2}|\mathcal L_h e_{\beta,r}|=0 .                \tag{8}
$$

先截取 $z,y,w\in Q_{LR}$，其中内部权为 $J_r(w-y)$，$L>10(1+\epsilon)$ 固定。原铁磁有号四点的温度单调性给 $0\le U_\beta\le U_c$。将外根的平移在 $Q_R$ 均匀平均，以一枚在 $Q_{(L+2)R}$ 为一或更大的固定光滑磁窗上盖所有四槽，得到这部分的和至多为

$$
 C r^{-3}R^{-3}[-\kappa_{4,c}(M_R(f_L))]
                 \le C_{L,\epsilon}d_{L,R}u_R^2 ,
$$

其中 $d_{L,R}$ 是该窗方差归一的负四点。它对每个固定 $L$ 趋零，使用的是四枚已经平均的磁槽。对较远部分用两种跨键二点乘积的 Lebowitz 上盖。由 $|y-w|_\infty\le r+1$，只要有一个端点出 $Q_{LR}$，每种乘积中就有至少一条二点腿长度大于 $LR/4$。对总质量固定的 $J_r$ 做平移，不带限制的两腿总和为 $O(\chi(\beta)^2)$，远腿多得 $C\exp[-cL/A]$。这是原两点轴向正转移的指数移位、MMS 和逐壳求和，亦由[带指数长度的尾积分 (1)](../../critical-3d-ising-free-tangent/work/near-critical-length-amplitude.md)的证明直接得到。$\xi_\beta\le AR$ 时 $\chi(\beta)\le C_Au_R$。先令 $R\to\infty$ 再令 $L\to\infty$ 即得第一式。[铁磁有号 Ursell 单调性及勘误](https://arxiv.org/abs/2611.09151)

当 $\xi_\beta\ge R/4$，取小的固定 $c_0>0$ 使 $c_0R$ 在 Duminil-Copin–Panis 的真实锐长度内。其三维点态下界的分母由 $C[u_R+R^{3/2}P_R]$ 上盖，近临界常数统一，MMS 给 $\chi_R(\beta)\ge cR^{3/2}/(H_R+P_R)$。正动量磁谱与盒磁质量的比较 $\chi_R(\beta)\le C[\widehat G_\beta(k_R(s_i))+1]$ 对四个固定频率同时成立，其证明对整个亚临界温度使用原磁谱单调性及高斯积分。在 $p_*=3/2$ 时 $H_R+P_R\le R^{o(1)}$，加一可吸收，故 $\widehat G_\beta(k_R(s_i))\ge c u_R/K_R$；同样论证适用于下界发散的其他尺度。现在由第一式与 $E_{\beta,r}\ge0$ 得第二式。[真实锐长度下的点态下界，定理 1.3](https://arxiv.org/html/2404.05700v2#S1.SS1) · [正动量和单盒磁质量的比较](../../critical-3d-ising-free-tangent/work/near-critical-length-amplitude.md)

式 (8) 可通过慢对角让 $\epsilon\downarrow0$、$A\uparrow\infty$。若 $K_R$ 有界，它支付真实的两腿截肢被积函数中这段内部平滑插入；在原温度时钟上还须考虑 (6) 的区间长度。

## 在相同易感率速度下支付整段平滑桥

取真实易感率 $v=\chi(\beta)$ 为时钟，以下 $v$ 专指此量。将对称化 $J$ 及 $J*W_r$ 各除以三，分别写成原格一步律 $D_0$ 和平滑步律 $D_r$，取 $W_r$ 关于原点对称。对 $D=D_0,D_r$，两根磁端仍独立按 $G_\beta/v$ 抽取，只将 (7) 构造的连接步改按 $D$ 抽取。记 $S=C^{\rm c}$，$\Phi_D(k)=E_D[\cos(k\cdot Z)\mid S]$。利用真实的两根分离热微分，得

$$
       \partial_v q_\beta(s)
                  =-\Phi_{D_0}(k_R(s))/\widehat G_\beta(k_R(s))^2.    \tag{9}
$$

若在同一个 $\beta$ 以正对作用 $D_r$ 增加一个无穷小耦合，并把其导数也除以自己的易感率导数，则 (9) 的 $\Phi_{D_0}$ 被 $\Phi_{D_r}$ 取代。两种导数都在同一原最近邻态测量。这是对连接步的比较，并保持易感率速度一致。[原步的有源换时 (1)–(3)](../../critical-3d-ising-free-tangent/work/massive-kinetic-clock.md)

固定 $A<\infty$、$c>0$。设 $I_R$ 为任何满足 $\xi_\beta\le AR$ 且 $\min_i\widehat G_\beta(k_R(s_i))\ge c u_R$ 的易感率时段，允许取其中任意可测子集。则有

$$
 \lim_{\epsilon\downarrow0}\limsup_{R\to\infty}
 u_R\int_{I_R}\left|\mathcal L_h\!left[
      \frac{\Phi_{D_r}(k_R(\cdot))}{\widehat G_\beta(k_R(\cdot))^2}
                     \right]\right|\,dv=0.                            \tag{10}
$$

证明中 $c u_R\le v\le C_Au_R$，由此整个 $I_R$ 的 $dv$ 长度为 $O_A(u_R)$。实际换源给 $6v^2\Pr_{D_r}(C)=\sum_z E_{\beta,r}(z)$，(8) 使相遇概率在全段一致趋零，因而 $\Phi_{D_r}(k)$ 与无筛选的 $\widehat D_r(k)(\widehat G_\beta(k)/v)^2$ 在四个频率上一致相差 $o(1)$。两外腿后者的分母在 $I_R$ 下有 $c^2u_R^2$ 下盖，交给 $u_R\,dv$ 后，所有筛选误差贡献 $o(1)$。无筛选项除以两外腿恰为 $\widehat D_r(k)/v^2$。由于 $\widehat D_0$ 关于 $s$ 仿射，且 $\sup_i|\widehat W_r(k_R(s_i))-1|\le C\epsilon^2$（对称步的二次矩），$|\mathcal L_h\widehat D_r|\le C_h\epsilon^2$。积分 $u_R\int_{I_R}v^{-2}\,dv\le 1/c$ 即得 (10)。

特别在 $K_R$ 有界的边际尺度，(8) 的原磁谱下盖保证整个 $R/4\le\xi_\beta\le AR$ 段均可放入 (10)。在此段向 (5) 作贡献时，可将 (9) 的分子替换成 $\Phi_{D_0}-\Phi_{D_r}$，连同子区间内所有抵消在内只付 $o(q_c(b))$，令 $\epsilon\to0$ 即可。这项整段估计没有历史泡图 $B_R$ 的乘数，也不需给原 Binder 衰减速度；可同时作足够慢的 $\epsilon\downarrow0,A\uparrow\infty$ 对角。在一般边际尺度，$I_R$ 外另需支付两外腿在原 $u_R$ 单位中过小的时段。

宏观易感率以同一速度改变时，平滑步的两根几乎总分离，最近邻步则可能以很低的概率分离。剩余输入是这两种**条件外端分布**之差在去掉质量及动能后的有号积分，以及 $\xi_\beta/R$ 超出已控窗口的部分。把 (7) 的原相邻两端直接当作平滑磁源会略去此差。若能把以上余项的正侧压到 (5) 或其四频版本的门槛以下，即排除所选全高斯分支。
