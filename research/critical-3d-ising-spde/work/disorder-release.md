# 完全撤去独立随机场后，两份原热浴对少数共享场坐标的响应

2026-11-30，作者推导。在三维最近邻临界自由态的严格记录 $p_*<3/2$ 上，取原非负方差一探针 $Y=a\cdot\sigma$，$F_i=(Ga)_i$，$w_i=a_i/F_i$，$X_i=\sqrt{w_i}\sigma_i$，$p_i=\sqrt{a_i F_i}$，$K=EXX^{\mathsf T}$。只用 $a_i>0$ 的坐标，$|X|^2=\operatorname{Tr}K$ 为常数，$Kp=p,\ |p|=1,\ \|K\|=1,\ \operatorname{Tr}K^2\le B,\ \max_iw_i\le C/\chi_R$。$Y_b=b\cdot X$。各副本真正使用原单层普通随机场 $h_i=\sqrt{tw_i}\,g_i$，每层 $g$ 的边际都是标准独立高斯。场强 $t>0$ 任意固定。本稿的有限盒论证在每个 $R$ 先取足够大的自由盒，用其同图校准或在极限中使用无限态校准。[真实 iid 场与源的记号](disorder-force.md) · [校准与严格记录](vertical-response.md)

在探针正内区中固定三个两两分离的宏观窗 $U,V,W$，取两枚固定非零非负光滑子探针 $Y_b,Y_c$，分别支撑于 $U,V$，按同一个原磁化尺度归一化。缩小 $W$ 即可保证 $p_i\asymp R^{-3/2}$、$w_i\asymp\chi_R^{-1}$，且 $\operatorname{Cov}_\mu(Y_b,X_i),\operatorname{Cov}_\mu(Y_c,X_i)\asymp R^{-3/2}$ 于整个 $W$。这是严格记录的内区两点腿估计。写 $n_W=|W|\asymp R^3$。任选 $1\le k\le n_W$，从 $W$ 均匀无放回抽 $k$ 个位置成 $S$。两份场只在 $S$ 上逐坐标以相关系数 $\rho\in[-1,1]$ 耦合，其余坐标及不同位置均独立。给定这两份场，分别独立抽取相应的真实单层平衡自旋。随后**完全撤去全部外场**，用互相独立的零场原逐点热浴运行两份自旋。只读远窗中的两枚磁化，记

$$
 J_{k,\rho}(s,v)=E[Y_b^1(s)Y_c^2(v)] .
$$

两个因子各自有零均值。存在只依赖固定场强、探针、严格记录常数的 $c_t,C_t>0$，使一切 $0\le s,v\le c_tR^2$、$1\le k\le n_W$ 与 $0<|\rho|\le1$ 同时满足

$$
 c_t\frac{k}{n_W}|\rho|\ \le\ \operatorname{sgn}(\rho)J_{k,\rho}(s,v)\ \le\ C_t\frac{k}{n_W}|\rho|. \tag{1}
$$

$\rho=0$ 时精确为零。式 (1) 不需假设 Binder 缺口 $d=D_R$ 趋零，正负共享均有读数。它控制的是实际路径的无条件平均，连被抽中的 $S$ 也可以隐去。只共享一个格点时，期望差为 $\asymp R^{-3}$。固定比例的 $W$ 被共享时，两份场在两个测量窗本身始终互相独立，远窗信号仍为常数阶。

## 多份共享制备和真正零场之间的双向熵界

写 $\gamma$ 为白噪声概率，$\mu_g$ 为 $h_i=\sqrt{tw_i}\,g_i$ 的物理单层律，$L_t(g)=\mu\exp(\sqrt t\,g\cdot X-t\operatorname{Tr}K/2)$。先取 $m$ 个副本共享整个场，配置律为 $Q_{m,t}=\int\mu_g^{\otimes m}\,d\gamma$。它与纯零场 $\mu^{\otimes m}$ 满足

$$
 \begin{aligned}
 H(Q_{m,t}\mid\mu^{\otimes m})
 &\le t {m\choose2} E_\gamma|\mu_g X|^2 +mH(\gamma\mid L_t\gamma),\\
 H(\mu^{\otimes m}\mid Q_{m,t})
 &\le m^2 H(L_{mt}\gamma\mid\gamma).
 \end{aligned} \tag{2}
$$

两个上界在固定 $m,t$ 下与尺度无关。为证，保留 $g$。第一种联合律 $Q$ 先抽白噪声再给定它抽 $m$ 个真实副本。第二种联合律 $P$ 先抽独立零场样本 $X^1,\ldots,X^m$，再置 $g=\sqrt t\sum_a X^a+\xi$，$\xi\sim\gamma$ 独立。平方完成给精确对数似然

$$
 \log\frac{dQ}{dP}=t\sum_{a<b} X^a\cdot X^b-m\log L_t(g). \tag{3}
$$

在 $Q$ 下各重叠的均值是 $E_\gamma|\mu_g X|^2\le t B$，因为均值关于 $g$ 的 Jacobian 是 $\sqrt t\operatorname{Cov}_g X$，其 Hilbert–Schmidt 范数平方至多 $tB$，用 Gaussian Poincaré 及奇性。在 $P$ 下各重叠的均值为零。$P$ 的 $g$ 边际 $P_g$ 是 $m$ 份独立的强度 $mt$ 植入观测除以 $\sqrt m$ 后的和，因此熵的数据处理给 $H(P_g\mid\gamma)\le m H(L_{mt}\gamma\mid\gamma)$。熵变分式给 $E_{P_g}\log L_t\le H(P_g\mid\gamma)$。在两联合律下分别取 (3) 的期望，再忘记 $g$ 得 (2)。已有任意固定强度的 $L^{1+\epsilon_t}$ 似然矩及白噪声负似然矩使这些熵一致有界。接上任何相同的实际零场马氏转移并保留起点，整条路径的相对熵仍等于相应初配置的相对熵。[物理似然的正矩和负矩](disorder-projection.md) · [任意固定强度的观测界](strong-observation.md)

## 任意固定强度仍能从远窗接收一阶外场响应

先证在 $W$ 任意占至少四分之一位置的确定 $S_0$ 上都有

$$
 \sum_{i\in S_0}p_i E_\gamma\operatorname{Cov}_{\mu_g}(Y_b,X_i)\ge c_t . \tag{4}
$$

写 $Y_{S_0}=\sum_{i\in S_0}p_iX_i$。零场时由内区腿下界左边至少为 $c$，且 $E Y_{S_0}^4, E Y_b^4\le C$ 统一于所有 $S_0$。给定同一普通场抽两份副本，令 $q_i=\sigma_i^1\sigma_i^2$。给定 $q$ 后，异号域 $D_-=\{q_i=-1\}$ 上的第一份符号是耦合 $2\beta_c$ 的零外场自由自旋，外场恰在该域抵消；它与同号域符号条件独立。因此对非负的两磁源 $Y_b,Y_{S_0}$，有

$$
 \operatorname{Cov}_{\mu_g}(Y_b,Y_{S_0})=2E_{\mu_g^{\otimes2}} H_{b,S_0}(q),\qquad
 H_{b,S_0}(q)=\langle (Y_b|_{D_-})(Y_{S_0}|_{D_-})\rangle_{D_-,2\beta_c}\ge0 .
$$

这个异号域读数与 $g$ 无关。零场时它的二阶矩一致有界，由给定 $q$ 的副本差乘积和原磁化四阶界即可。正均值于是给 $P_{\mu^{\otimes2}}(H_{b,S_0}>c_1)\ge c_2$。双向熵式 (2) 的第二行和二元事件熵不等式保证 $Q_{2,t}(H_{b,S_0}>c_1)\ge\exp[-(C_t+\log2)/c_2]$，从而证 (4)。$c$ 探针同理。在有限自由盒证明时域核精确；固定 $R$ 时仅有有限个候选掩码，耗尽自由盒即可传递所用物理协方差，真实带场律相对零场是有限支撑的指数倾斜。

令 $v_i^b=E_\gamma\operatorname{Cov}_{\mu_g}(Y_b,X_i)\ge0$。由于 (4) 对全部四分之一掩码成立，$W$ 上 $v_i^b<c_t'R^{-3/2}$ 的位置少于四分之一；否则取这样的 $S_0$ 并用 $p_i\le CR^{-3/2}$ 即矛盾。对 $b,c$ 去掉这些位置后，余者至少一半，于是 $\sum_{i\in W}v_i^bv_i^c\ge c_t''$。此下界控制的是两枚不同的远窗磁源在同一批输入位置的响应。

## 自由热浴上的撤场时间与稀疏共享

令 $P_s$ 为单份原零场热浴，$f_s(g)=\mu_g P_sY_b$，$j_v(g)=\mu_g P_vY_c$。它们是奇的递增函数，由吸引性和任意普通场下的 FKG 得到。给定场后的热浴互相独立，所以共享制备的产品平均就是这两个函数的高斯相关。各 $L^2(\gamma)$ 范数在 $s,v\ge0$ 一致有界。更精确地，取严格记录的两点包络指数 $\max(1,p_*)<p'<3/2$ 和任一 $0<\kappa<3-2p'$。对某个 $\eta_t>0$ 有

$$
 \|f_s-f_0\|_{L^2(\gamma)}\le C_{t,\kappa}\min\!\left\{(s/\chi_R)^{\eta_t},\big(\sqrt{1+s}/R\big)^{\kappa\eta_t}\right\},\qquad 0\le s\le R^2 . \tag{5}
$$

单副本的 iid 制备相对 $\mu$ 的密度有一致 $L^{1+\epsilon_t}(\mu)$ 范数。确实，在已植入联合律 $L_t(g)\gamma(dg)\mu_g(d\sigma)$ 下乘 $1/L_t$ 切回普通 iid 场，这个密度的 $1+\epsilon_t$ 次矩是 $E_\gamma L_t^{-\epsilon_t}\le C_t$，再对 $\sigma$ 作条件期望即可。在零场令 $K_s(i,j)=\langle X_i,P_sX_j\rangle_\mu$，$D_b(s)=\langle Y_b,(I-P_s)Y_b\rangle_\mu$。每个固定内窗子探针有 $0\le b_i\le C p_i$，因为其原自旋系数在原探针的正内区受 $Ca_i$ 控制。又有 $K_{ij}/(p_i p_j)=G(i,j)/(F_i F_j)\ge c$，由支撑范围内的严格记录两点下界和 $F_i\le C\sqrt{\chi_R/R^3}$ 得到。保序性和可逆热浴的逐点 Dirichlet 配对给 $K-K_s$ 逐项非负；因此

$$
 D_b(s)=b^{\mathsf T}(K-K_s)b\le C\operatorname{Tr}[K(K-K_s)]\le C_\kappa\big(\sqrt{1+s}/R\big)^\kappa,\qquad 0\le s\le R^2 .
$$

最后一迹的两倍正是独立第二层冻结时原平衡重叠的时间增量方差。另有 $D_b(s)\le s\mathcal E_0(Y_b)\le Cs/\chi_R$。谱演算给 $\|(P_s-I)Y_b\|_2^2\le D_b(s)$；所有固定高阶范数又由零场磁化次高斯性与半群收缩上盖。将两个范数插值，对上述制备密度用 Hölder，再作条件 Jensen，即得 (5)，$j_v$ 同理。[真实热浴的重叠时钟 (1)](release-reversal.md) · [逐点时滞比较](moving-observation.md)

$g_i$ 的一阶 Hermite 系数对 $f_0,j_0$ 分别是 $\sqrt t\,v_i^b,\sqrt t\,v_i^c$，由高斯分部积分。(4) 后的共同位置给其在 $W$ 上的内积至少 $c_t$。一阶投影为收缩，所以 (5) 保证 $f_s,j_v$ 的一阶系数在 $W$ 上的内积仍至少 $c_t/2$，只需 $s,v\le c_t'R^2$。

用标准正交 Hermite 系数 $\widehat f_s(\ell),\widehat j_v(\ell)$，$\ell$ 是多重指标。对抽出的位置表和其余相互独立的外场作平均，精确得到

$$
 J_{k,\rho}(s,v)=\sum_{\varnothing\ne\operatorname{supp}\ell\subset W}
 \frac{(k)_{|\operatorname{supp}\ell|}}{(n_W)_{|\operatorname{supp}\ell|}}
 \rho^{|\ell|}\widehat f_s(\ell)\widehat j_v(\ell). \tag{6}
$$

$(k)_r$ 是下降阶乘，$r>k$ 时比值取零。因全局奇性，次数只取奇数；每一项的支持包含概率至多 $k/n_W$。所以 (6) 除以 $(k/n_W)\rho$ 之后，首项就是上一段的共同一阶内积，其余总绝对值至多 $C_t\rho^2$。这同时给所有 $|\rho|\le1$ 时的上界及小的固定 $|\rho|$ 时的正下界。对任意已定 $S$，递增性使两个高斯函数的配对随 $0\le\rho\le1$ 增加，先对平滑截断用高斯分部积分得到同向偏导数乘积的非负期望，再逼近原函数。故正下界可伸至整个正区间，只损失固定常数；(6) 的奇性支付负区间。这证明 (1)。

也可在完整撤场后运行本单元固定参数的零场格点 Langevin 扩散。每份独立取被动起点 $z_0=Q\sigma+\xi$ 并读 $C_b(z)=\sum_i b_i\sqrt{w_i}\,z_i/s_0$，$s_0>1$ 是提升参数。其初始条件均值就是 $Y_b$，且相对零场自旋及附加高斯的制备密度沿用同一 $L^{1+\epsilon_t}$ 界。原扩散对初始自旋是保序的，$Q$ 和读数的系数非负；条件于原初态再平均，即给递增的外场函数。以下对这个固定提升参数的真实扩散独立传递同一时钟。记 $Tf=E(f(\sigma)\mid z)$、$P_s^z$ 为其平衡半群，$f=Y_b$、$g=C_b$。提升的联合平衡律给 $\|g-Tf\|_2^2\le E[(g-f)^2]=\tau_b=s_0^{-2}\sum_i b_i^2 w_i\le C/\chi_R$。由原提升的条件期望能量比较 $\mathcal E_z(Tv)\le (s_0^2+12\beta_c)\mathcal E_0(v)$，取 $v=P_sf$。谱不等式 $s\mathcal E_0(P_sf)\le C D_b(s)$ 与 $\|f-P_sf\|^2\le D_b(s)$ 给

$$
 \|(I-P_s^z)g\|_2\le 2\|g-T P_sf\|_2+\sqrt{s\mathcal E_z(TP_sf)}\le C_{s_0}\big[\sqrt{\tau_b}+\sqrt{D_b(s)}\big].
$$

同时 $\|(I-P_s^z)g\|_2^2\le s\mathcal E_z(g)=s\tau_b$。严格记录上 $\chi_R\gtrsim R^{3/2}$，$\kappa<1$，故 $\tau_b$ 可由 $(\sqrt{1+s}/R)^\kappa$ 支付。在扩散联合平衡态里用相同的制备密度和高阶矩作插值，便得到 (5) 与 (1) 的 $c_{t,s_0}R^2$ 窗口。不同层的释放噪声保持独立；此处用的是 $C_b$ 这枚具体读数的能量与近似。[原局域扩散的平衡制备与能量比较 (4)](lattice-langevin.md)

## 与高斯后验副本的定量区别

令 $C_t=K(I+tK)^{-1}$。若严格记录上 $d\to0$，已有未植入观测定理给 $\|\mu_g X-\sqrt t\,C_t g\|_{L^2(\gamma;\ell^2)}\to0$。于是对任意 $s_R,v_R=o(R^2)$，(5) 把 $f_{s_R},j_{v_R}$ 分别传到线性预测 $\sqrt t\,b^{\mathsf T}C_tg$、$\sqrt t\,c^{\mathsf T}C_tg$。由于 (6) 的所有非零算子特征值的绝对值至多 $|\rho|k/n_W$，Cauchy–Schwarz 给

$$
 \sup_{1\le k\le n_W,\ 0<|\rho|\le1}
 \left|\frac{J_{k,\rho}(s_R,v_R)}{\rho k/n_W}
             - t\,b^{\mathsf T} C_t{\bf1}_W C_t c\right|\longrightarrow0. \tag{7}
$$

这里 $\mathbf1_W$ 是坐标投影。右侧计算的是纯高斯先验在同一 iid 数据下的克隆预测，左侧是原零场物理生成元产生的远窗读数；误差对单点共享及 $\rho\to0$ 仍为相对尺度 $o(1)$。因 (1)，该高斯系数在假设适用时有固定正下界。若相应尺度上测得归一化差有非零下极限，就排除 $d\to0$。正的鉴别信号 (1) 本身由原模型直接证明，在纯高斯后验中也存在。[真实白噪声下的向量均值 (3)](observation-heat.md)

## 零线性协方差的共享随机场仍有带符号远窗响应

可以把两套普通 iid 场的**所有跨层协方差精确消去**，仍在撤场后的两枚正磁化上取得带符号的读数。记 $Z\sim N(0,1)$，$H_3(Z)=(Z^3-3Z)/\sqrt6$，用一个公平比特

$$
 B(z)=\operatorname{sgn}(z)[2\mathbf1_{\{|z|>\sqrt{2\log2}\}}-1].
$$

$E[ZB(Z)]=0$，$B$ 与全部次数至多二的高斯多项式正交，而 $a_3=E[H_3(Z)B(Z)]=\sqrt{2/\pi}(2\log2)/\sqrt6>0$，两式可对半正态密度直接积分。各 $i\in W$ 的一对坐标改用相对独立标准正态乘积的密度 $1+\epsilon B(g_i)B(g_i')$，$-1\le\epsilon\le1$。其余坐标独立。每层各自仍是 iid 标准高斯，整张跨层场协方差矩阵为零。$\epsilon=1$ 表示两层在每个输入点共享这个比特，$\epsilon=-1$ 表示总取相反值。给定比特后，每层可独立从其相应的截断标准正态集抽场值。

记该实验在真正完全撤场后测到的双窗乘积均值为 $J^B_\epsilon(s,v)$，并令 $u_i=E[g_i f_s(g)]$、$v_i=E[g_i j_v(g)]$。在 (1) 的同一时间范围，一致于 $0<|\epsilon|\le1$，有

$$
 \frac{J^B_\epsilon(s,v)}{\epsilon}
 =\frac{2a_3^2 t^2}{3}\sum_{i\in W}w_i^2 u_i v_i+o(\chi_R^{-2})
 \asymp_t\chi_R^{-2}. \tag{7a}
$$

这个结论对所有严格记录成立。在线性高斯后验及其线性演化中，每个输入坐标的跨层线性协方差都是零，所以同一磁化实验的平均严格为零。式 (7a) 中的幅度随尺度减小，能够与原磁化场高斯化共存。

给出推导。置 $\lambda_i=\sqrt{tw_i}$。对已固定的 $g_{-i}$ 及任何真正的释放年龄，二值物理自旋给出一个单坐标精确式

$$
 f_s(g)=A_i+B_i\tanh(\theta_i+\lambda_i g_i),\qquad
 \theta_i=\operatorname{arctanh}(\mu_{g_{-i},h_i=0}\sigma_i). \tag{7b}
$$

$A_i$ 是 $P_sY_b$ 给定 $\sigma_i=\pm1$ 的两个均值之平均，$B_i$ 是半差。这些量只依赖其它外场，单调给 $B_i\ge0$，且 $|A_i|,B_i\le C h^{-1/2}$，其中 $h=\chi_R/R^3$。后者用源系数的绝对和。扩散时先把初态被动高斯和后续布朗噪声积分；$E[C_b(z_s)\mid\sigma]$ 同样有此一致上界，因为站点线性项以 $e^{-s}$ 衰减，其余漂移的加权 $\tanh$ 至多是同一绝对系数和。两种释放的条件响应都保序。

原局部条件给 $|\theta_i|\le6\beta_c$。$\tanh\theta_i$ 关于白噪声是奇函数，其 Lipschitz 常数的平方至多 $t\sum_j w_jG(i,j)^2\le C_t h$，前一步来自任意实场的二点上界，后一步来自严格记录的平方泡。故 $|\theta_i+\lambda_i g_i|>R^{-1/8}$ 的概率小于 $C_t e^{-c_t R^c}$，一致于 $i\in W$；这里用 $h\le C/R$、$\chi_R\gtrsim R^{3/2}$。在 $[-\tanh(6\beta_c),\tanh(6\beta_c)]$ 上，$\operatorname{arctanh}$ 的 Lipschitz 常数由 $\cosh^2(6\beta_c)$ 支付。因 $B_i$ 至多多项式大，这种例外在下列各项总和中可忽略。

置 $v(z)=\operatorname{sech}^2z$，则 $u_i=\lambda_i E[B_i v(\theta_i+\lambda_i g_i)]$。三次高斯分部积分及 $(\tanh)^{(3)}=(-2+6\tanh^2)v$ 给

$$
 \widehat f_s(3e_i)=-\sqrt{2/3}\,\lambda_i^2 u_i
       +O\big(\lambda_i^2[R^{-1/4} u_i+e^{-c_tR^{c'}}]\big).
$$

五次以上只在这个坐标上的全部 Hermite 系数的平方和，至多是对应一维条件均值五阶导数平方的积分除以 $5!$。$\tanh^{(5)}$ 有界，$E_{g_i}v(\theta_i+\lambda_i g_i)\ge c_{\beta,t}>0$ 对一切 $g_{-i}$ 成立，故该尾的平方根至多 $C_t\lambda_i^4 u_i$。$j_v$ 有同一式。以 $B(g_i)$ 投影 $f_s$ 时，次数零、一、二与全部偶次都消失，单点比特系数因而等于 $-a_3\sqrt{2/3}\,\lambda_i^2u_i$，误差由上面两界控制。$\sum_{i\in W}u_iv_i\ge c_t$、$u_i,v_i\ge0$ 来自 (5) 后的一阶估计，且 $\sum u_i^2,\sum v_i^2\le C_t$。求和两个单点比特系数的乘积，得到 (7a) 的主项，误差 $o(\chi_R^{-2})$。

对只共享一个均匀场坐标的原高斯耦合，也能用两种普通相关系数直接读出同一个三次系数。对任取 $0<\rho_1<\rho_2\le1$，(6) 仅保留单点 Hermite 次数，故

$$
 \frac{J_{1,\rho_2}(s,v)/\rho_2-J_{1,\rho_1}(s,v)/\rho_1}{\rho_2^2-\rho_1^2}
  =\frac{2t^2}{3 n_W}\sum_{i\in W}w_i^2u_i v_i+o((n_W\chi_R^2)^{-1}).
$$

余项也可对 $\rho_1,\rho_2$ 一致处理：各奇次 $m\ge5$ 的幂差商至多 $(m-1)/2$，五阶导数平方界同时支付该权重。

最后要控制多个不同共享位置的贡献，特别在全部比特完全相同的 $\epsilon=1$。把 $f_s$ 对 $W$ 上全部比特作条件平均，记其在独立公平比特上的 Walsh 系数为 $a_S$；$j_v$ 的相应系数为 $b_S$。奇性消去偶数个比特的项，且 $J^B_\epsilon=\sum_{|S|\ {\rm odd}}\epsilon^{|S|}a_Sb_S$。给定除三个不同位置 $i,j,k$ 外的全部比特，三次离散差分（取半差）就是对 $f_s(g)B(g_i)B(g_j)B(g_k)$ 的条件平均。分别在三处对 $g$ 坐标 Taylor 展开至二次，低次项由比特的正交性精确消失。余项一致至多 $C_t h^{-1/2}\lambda_i^3\lambda_j^3\lambda_k^3$。所需的九阶混合导数是带场 Gibbs 期望对九个普通磁场参数的导数，再乘相应 $\lambda$；逐次微分给有界自旋与 $P_sY_b$ 的固定阶联合累积量，绝对值至多 $C\|P_sY_b\|_\infty$。因此任意其它比特如何固定都满足同一余项界。由离散差分的 Parseval 等式，

$$
 \sum_{|S|\ge3}\binom{|S|}{3}a_S^2
 \le C_t h^{-1}\left(\sum_{i\in W}\lambda_i^6\right)^3
 \le C_t\chi_R^{-2}J_R^{-4},\qquad J_R=\chi_R^2/R^3\to\infty . \tag{7c}
$$

$b_S$ 也满足此式。全部多点项除以 $\epsilon$ 后由 Cauchy–Schwarz 上盖为 $O_t(\chi_R^{-2}J_R^{-4})$。这就证明 (7a)，包括端点 $\epsilon=\pm1$。若 $d\to0$ 且 $s,v=o(R^2)$，由 (7) 的一阶系数逼近，另有绝对归一化预测

$$
 \frac{\chi_R^2}{\epsilon}J^B_\epsilon(s,v)
 =\frac{2a_3^2t^3}{3}\, b^{\mathsf T} C_t\,\mathbf1_W
       \operatorname{diag}[(\chi_Rw_i)^2] C_t c+o(1). \tag{7d}
$$

这一步 $\chi_Rw_i$ 在 $W$ 上一致有界，故微观乘积先除以 $\chi_R^{-2}$ 后，只要求整份一阶系数的 $\ell^2$ 误差为 $o(1)$，由 (5) 在 $s,v=o(R^2)$ 保证。它把原硬自旋的首个微小响应与能持续到宏观尺度的额外偏差分开，两者在未归一的普通场实验中有不同量级。

## 同一 iid 场的完整双配置制备律

仍假设 $d\to0$，两层在全部场坐标共享 $g$。在原零场测度 $\mu^{\otimes2}$ 上写 $I=X\cdot X'$ 及

$$
 B_t(X,X')=\frac{\det(I_n+tK)^{3/2}}{\sqrt{\det(I_n+3tK)}}
 \exp\big\{t I-t^2(X+X')^{\mathsf T}K(I_n+3tK)^{-1}(X+X')\big\}. \tag{8}
$$

其中 $I_n$ 表示单位矩阵。对 $0<t<1$，以 (8) 加权所得有限测度与 $Q_{2,t}$ 的总质量差及总变差均趋零。对任何固定 $t>0$，可取慢增的确定 $M_R\to\infty$，在 $|I|\le M_R$ 上限制 (8) 再归一化，同样在全配置及同一零场动力学的整条释放路径上趋近 $Q_{2,t}$。

证法保留 (3) 的两个联合实验。把 $Q$ 密度内的 $L_t(g)^{-2}$ 换成 $L_t^G(g)^{-2}$，其中 $L_t^G=\det(I_n+tK)^{-1/2}\exp(tg^{\mathsf T}C_tg/2)$。对 $g$ 高斯积分恰给 (8)。在白噪声下，$L_t/L_t^G\to1$ 依概率，由完整观测的总变差收敛以及高斯似然的负矩界得到。精确联合律 $Q$ 的 $g$ 边际本来就是白噪声。对替换后的联合律且限制 $|I|\le M$，任何白噪声概率趋零的坏集 $E$ 的质量至多 $e^{tM}E_{P_g}[(L_t^G)^{-2}{\bf1}_E]=o(1)$。这里 $P_g$ 是 (3) 中两份零场输入之和的植入数据，其密度有一致 $L^{1+\epsilon}$ 矩，由两份强度 $2t$ 的独立植入似然取条件期望得到。而 $E_\gamma[(L_t^G)^{-j}]$ 在任何固定 $j>0$ 一致有界，由其行列式中各特征值的一次项相消及 $\operatorname{Tr}K^2\le B$ 可见。在其余白噪声记录上比值一致接近一，故每个固定 $M$ 的受限双配置测度差依 $L^1$ 趋零。[完整植入观测的总变差与正矩](strong-observation.md)

在 $Q_{2,t}$ 内，给定 $g$ 的独立副本给 $E[I^2\mid g]=\operatorname{Tr}H_g^2+2m_g^{\mathsf T}H_gm_g+|m_g|^4$，其中 $H_g=\operatorname{Cov}_{\mu_g}X$、$m_g=\mu_g X$。其平均一致有界，因 $\|H_g\|\le1,\operatorname{Tr}H_g^2\le B$ 且 $|m_g|$ 有一致固定阶矩。先做固定截断、再选 $M_R$ 即得一般强度结论。若 $t<1$，(8) 直接由 $C_t' e^{tI}$ 上盖，$\mu^{\otimes2}e^{t' I}$ 在任意 $t<t'<1$ 一致有界；负尾也由 $I$ 的零场二阶矩控制，故可完全去掉截断。大强度下尚未给出未截断 (8) 的尾界。[原重叠的次临界指数矩](vertical-response.md)

## 用同一个比特直接测原宏观四阶量

仍用上文的 $B$，这次对整枚原磁化方向只共享单个 $B(p\cdot g)$。两层场相对独立白噪声的联合密度为 $1+\epsilon B(p\cdot g)B(p\cdot g')$，所以每层边际依旧 iid；由于 $E[ZB(Z)]=0$，每一对跨层场坐标的协方差仍精确为零。以 $f_s(g)=\mu_g P_sY$ 读两份原热浴，乘积平均严格等于 $\epsilon A_t(s)A_t(v)$，其中 $A_t(s)=E_\gamma[B(p\cdot g)f_s(g)]$。

令 $\phi$ 为标准正态密度，$k_B(y)=\frac12\int_y^\infty(z-y)^2B(z)\phi(z)\,dz$。它非负，且 $\int k_B(y)\,dy=a_3/\sqrt6$。确实，对 $x\mapsto(x-y)_+^2$ 在 $-\sqrt{2\log2},0,\sqrt{2\log2}$ 三点作二次插值。原函数的三阶分布导数是非负测度，故函数减去插值多项式具有 $x(x^2-2\log2)$ 的符号，和 $B(x)$ 同号；平滑逼近处理折点。低次多项式积分为零，即得非负性。对 $x^3/6$ 使用同一三阶积分余项即得总质量。令 $Z_B$ 具有密度 $\sqrt6 k_B/a_3$、$g_\perp$ 为独立的横向标准高斯，$g_B=Z_Bp+g_\perp$。三次分部积分得到一个有限强度的原物理带场测量式

$$
 A_t(s)=\frac{a_3 t^{3/2}}{\sqrt6}\, E\big[\kappa_{\mu_{g_B}}(P_sY,Y,Y,Y)\big]. \tag{9}
$$

积分权是正概率。因为中心状态在给定 $g$ 后才接受指定普通场，$P_s$ 始终是零场自由生成元。固定有限尺度先取 $t\downarrow0$，由实场下的原矩导数，在两份样本上的实际平均满足

$$
 \lim_{t\downarrow0}\frac{E[Y^1(s)Y^2(v)]}{\epsilon t^3}
 =\frac{a_3^2}{6}\,\kappa_\mu(P_sY,Y,Y,Y)\,\kappa_\mu(P_vY,Y,Y,Y). \tag{10}
$$

在 $s=v=0$，右边就是 $a_3^2D_R^2/6$，各物理尺度单独成立。若取任意归一化、支撑分离的三个方向 $p_j$，改为共享一个 $\prod_{j=1}^3\operatorname{sgn}(p_j\cdot g)$，三次一维一阶积分给 $A_t(s)=t^{3/2}(2/\pi)^{3/2}$ 乘以 $\kappa_{\mu_g}(P_sY_b,Y_{p_1},Y_{p_2},Y_{p_3})$ 在正概率下的平均。每个被替换坐标的密度正比于 $\int_y^\infty\operatorname{sgn}(z)\phi(z)dz$，其余输入维度仍为标准高斯。这样在弱场极限能测四个预定分离窗口的原四阶量。若 $d\to0$，固定强度及 $s=o(R^2)$ 时任一上述宏观比特配对都趋零，由 (5) 的真实释放及 (7) 的线性逼近可见。逐点共享的式 (7a) 则给可算的有限格点背景。
