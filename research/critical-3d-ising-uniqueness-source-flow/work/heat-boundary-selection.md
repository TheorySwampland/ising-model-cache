# 用一枚随机正钉点和一条格键选择整个二点函数

固定 $D>0$，令 $e=e_1$。在宏观位置 $De$ 附近取一个格点 $Y$，其概率正比于 $\exp(-|Y/R-De|^2/2)$。选择与零场自旋无关，只在该点钉住 $\sigma_Y=+$。先在原态取条件磁化，再对钉点位置平均，所得 $m_R^{\rm pin}(v)=E_Y G(v-Y)$。定义
$$
 j_R(D)=R\log[m_R^{\rm pin}(e)/m_R^{\rm pin}(0)].                       \tag{1}
$$
这是上轮[带场格键读数](bond-magnetization-response.md)的线性响应版本，可以在有限半径用一次硬钉扎的混合态精确实现。两端取平均后再作比。任意选定一个 $D>0$ 后，**原归一化协方差沿全实格距有唯一极限，当且仅当实数 $j_R(D)$ 有极限**。下文给两个晚半径之间的误差和一个原格磁化率积分式。已有单一相关系数或三球方差的刚性准则分别见[混合高斯窗](../../critical-3d-ising-conformal-limit-phase-2-session-6/work/gaussian-window-rigidity.md)与[同心球](../../critical-3d-ising-uniqueness-scale-path/work/ball-variance.md)。

## 格点位移核的精确热方程

记 $t=\log R$，在 $\mathbb R^3$ 上取
$$
 u(t,y)=(2\pi R^2)^{-3/2}\sum_{v\in\mathbb Z^3}G(v)\exp(-|v/R-y|^2/2).
$$
把通常热核的空间变量取 $Ry$、热时取 $R^2/2$，逐项求导给
$$
 u_t=L u,\qquad L=\Delta+y\cdot\nabla .
$$
$t$ 沿原实半径变化。固定球上 $u(t,y)\asymp_D R^{-3}\chi_R$，任意固定阶空间导数的绝对值受同一量级控制。下界用近原点盒内高斯权，导数上界用宽高斯包络和 MMS 壳和。[盒磁化率与高斯平滑](relative-momentum-profile.md)

记 $\bar u(t,r)$ 为 $u(t,r\omega)$ 的球面平均，它满足同一方程。写 $b(t)=-\partial_r\log\bar u(t,D)$。在 (1) 中利用精确格平移，读数就是 $R\log[u(t,(D-1/R)e)/u(t,De)]$。由 Taylor 及全部切线协方差的径向性，
$$
 j_R(D)=b(t)+o_D(1),\qquad R\to\infty.                                 \tag{2}
$$
确实，沿任一协方差切线，$u(t,\cdot)/u(t,0)$ 及其导数局部一致趋于该位移协方差与高斯的卷积到一正倍数。这个卷积径向，也能识别原来可能含接触项的测度。若采用仓内定量角向动量比较，(2) 的误差是 $O_D(R^{-1/3})$。该比较给 $\widehat G(k)=S(|k|^2)+O(1/|k|)$ 于小动量。傅里叶平滑后误差及任意有限阶 $y$ 导数均为 $O_D(R^{-2})$，因为乘子由 $R^{-3}(1+|\xi|)^m e^{-|\xi|^2/2}$ 加权，而 $|k|=|\xi|/R$。中心胞外像指数小，远动量用原红外界。$S(|k|^2)$ 给径向项。再除以 $R^{-3}\chi_R$，用 $\chi_R\gtrsim R^{4/3}$ 即得；下文没有标速率的结论只用 (2)。[角向比较及原归一化](relative-momentum-profile.md)

## 过去的边界数据对今天剖面的影响

下述估计也适用于任意有限维球 $B_D$。设 $U,V>0$ 在同一长为整数 $T$ 的时间段上解 $u_t=Lu$，其球内对数梯度有界。记 $\beta_U=\partial_n\log U,\ \beta_V=\partial_n\log V$，$n$ 为外法向，$d(U,V)=\operatorname{osc}_{\bar B_D}\log(U/V)$。若梯度界统一，则固定 $C$ 和 $0<\theta<1$ 使
$$
 d(U_T,V_T)\le \theta^T d(U_0,V_0)
       +C\sum_{i=0}^{T-1}\theta^i
          \sup_{T-i-1\le s\le T-i,\ \partial B_D}|\beta_U-\beta_V|.         \tag{3}
$$

在单位时段用 $U$ 的实际边界条件 $\partial_n w=\beta_U w$ 推进任意正初值，记传播算子为 $P$。由正解比较，它夹在常系数 Robin 条件 $\beta=\pm M$ 的两个算子之间，$M$ 是对数梯度上盖。这两个时长一的算子在闭球上有严格正的有界热核，故 $P$ 的核有共同的上下界 $C_0,c_0>0$。可对每个正初值先作比较，再得核的上下界；系数及球面光滑。常系数情形的核界亦见[Robin 热核的上、下界](https://arxiv.org/abs/1910.07431)。对两个初值 $F,G$，插值 $G\exp(\lambda\log(F/G))$，$0\le\lambda\le1$。传播后在 $x$ 的对数导数是 $\log(F/G)$ 的一个概率平均。两个起点 $x,x'$ 所用概率密度之比至少为 $(c_0/C_0)^2$。因此 $d(PF,PG)\le[1-(c_0/C_0)^2]d(F,G)$。

再把 $PV_0$ 与 $V_1$ 比较。若单位段内边界系数之差至多 $\epsilon$，取 $h(y)=|y|^2/(2D)$，$\partial_n h=1$。$V\exp[\pm\epsilon(h+Ks)]$ 分别为上、下解，$0\le s\le1$。在内部直接代入，$K$ 只需上盖 $|Lh|+2|\nabla h||\nabla\log V|+2M|\nabla h|^2$，边界符号由 $\epsilon\ge|\beta_U-\beta_V|$ 保证。两端比较给 $d(PV_0,V_1)\le C\epsilon$。逐段迭代即得 (3)。

把 $U,V$ 分别取为终点在 $\log R,\log S$ 的两个 $\bar u$ 历程，且 $\min(R,S)e^{-T}\ge2$。由 (2)–(3)，归一到中心后的球内对数剖面之差至多
$$
 C_D\theta^T+C_D\sup_{0\le z\le T}|j_{Re^{-z}}(D)-j_{Se^{-z}}(D)|
   +o_D(1),\qquad \min(R,S)e^{-T}\to\infty .                             \tag{4}
$$
采用上述角向比较时，尾误差可取 $C_D[\min(R,S)e^{-T}]^{-1/3}$。因而早于所观察窗口的全部二点信息，仅贡献随对数窗口长度指数衰减的一项。

若 $j_R$ 收敛，先取足够大的固定 $T$，再令 $R,S$ 趋大，(4) 使各切线的高斯平滑核在球内成同一比例。这些平滑核在全空间实解析，故处处成比例。高斯卷积在缓增分布上单射，因其傅里叶乘子处处非零，可先对动量紧支测试作局部除法。切线的窗方差一取消比例常数。反向由 (2) 即得。由精确伸缩流，唯一二点核正比于 $|x|^{-a}$，$a=3-\lim\log\chi_R/\log R\in[1,3/2]$。若所有场切线高斯，(1) 也决定完整场律。[场与协方差接口](../input/foundation.md) · [如何用同一固定弱场判断高斯分支](site-saturation.md)

## 在单列半径上辨认两个端点

不要求 $j_R$ 整体收敛。在一条实际切线上，位移协方差由接触项及正的 Yukawa 质量混合给出。对单独质量 $m$ 的平滑核，利用 $(|\xi|^2+m^2)^{-1}=\int_0^\infty e^{-s(|\xi|^2+m^2)}ds$，其在 $D$ 的负对数导数为
$
 J_m(D)=D\,\mathbb E_{m,D}(1+2s)^{-1},\qquad
 dP_{m,D}(s)\ \propto\
 e^{-m^2s}(1+2s)^{-3/2}e^{-D^2/[2(1+2s)]}\,ds .
$
$m=0$ 时此概率亦可归一。随 $m$ 增大，倾斜严格偏向较小的 $s$，故 $J_m(D)$ 从 $j^*_1(D)$ 严格增至 $D$；单独接触项的得分恰为 $D$。对混合核，单键得分是以上各得分按它们在 $D$ 的正贡献所取的加权平均。因此若 $j_{R_k}(D)\to j^*_1(D)$，这一列的每个切线都只有零质量，原窗规范给同一库仑协方差；若 $j_{R_k}(D)\to D$，则只有接触项。由单质量刚性与接触分解，相应整列的完整场分别趋于库仑高斯场与高斯白噪声。任一列的得分极限都落在 $[j^*_1(D),D]$。内点的一个单尺度值不能由此分辨质量混合；前节全尺度收敛的结论用到了真实热历程。[质量表示及单质量刚性](relative-momentum-profile.md) · [接触分解](../input/foundation.md)

## 一枚格键的通量与原磁化率增长

对 $0<a<3$，令 $\varphi_a$ 为 $|x|^{-a}$ 与标准高斯的卷积，规范为 $\varphi_a(0)=1$。另取 $\varphi_3(y)=e^{-|y|^2/2}$，对应接触核。热方程与齐次性给 $L\varphi_a=-a\varphi_a$。设
$$
 j_a^*(D)=-\varphi_a'(D)/\varphi_a(D),\quad w(y)=e^{|y|^2/2},\quad
 M_a(t)=\int_{B_D}w\varphi_a\bar u,\quad
 W_a(t)=\frac{\int_{\partial B_D}w\varphi_a\bar u}{M_a(t)} .
$$
$0<c_{D,a}\le W_a(t)\le C_{D,a}$，且 $M_a\asymp e^{-3t}\chi_{e^t}$。$L=w^{-1}\nabla\cdot(w\nabla)$，故 Green 公式给出原热尺度上的准确恒等式
$$
 \partial_t\log[e^{at}M_a(t)]=W_a(t)[j_a^*(D)-b(t)].                     \tag{5}
$$
在应用定量角向比较时，把右边换成实际单键 $j_{e^t}(D)$ 的积分，任意 $\log S\ge\log R$ 的两端比较只付 $O_{D,a}(R^{-1/3})$。对唯一协方差，单键极限就是 $j_a^*(D)$。参数映射 $a\mapsto j_a^*(D)$ 严格递增：对 $a_2>a_1$，用两枚正 $\varphi$ 互作测试，Green 公式得边界的 $j_{a_2}^*-j_{a_1}^*$ 乘正积分等于 $(a_2-a_1)\int_{B_D}w\varphi_{a_1}\varphi_{a_2}$。

无需协方差已收敛，置 $a_-=3-\limsup\log\chi_R/\log R,\ a_+=3-\liminf\log\chi_R/\log R$。对每个 $a\in[a_-,a_+]$，存在实际 $R_k\to\infty$ 使 $j_{R_k}(D)\to j_a^*(D)$。若尾部严格位于该值的一侧并留固定间隙，(2)、(5) 及 $W_a\ge c$ 会迫使 $\log(e^{at}M_a(t))/t$ 的全部极限严格为同号，违反 $a$ 的选择；连续性补上穿越情形。在通常红外上盖及 $\chi_R\gtrsim R^{4/3}$ 下，取 $a=3$ 还给每个充分长前缀上，有正比例的对数尺度满足 $j_R(D)\le D-c_D$。若采用[严格异常幂](susceptibility-power-bound.md)，取 $a=1$ 同样给正比例满足 $j_R(D)\ge j_1^*(D)+c_D'$。两种比例分别由 (5) 的非零平均、$W_a$ 两侧界及格键一致有界得到。这里各前缀从固定微观半径起算，未将此比例推广到任意晚起点的时段。


更定量地，对任一上述 $a$，取实现 $\log\chi_{e^{T_i}}/T_i\to3-a$ 的原前缀。在 $[0,T_i]$ 的均匀对数时间上，(5) 给 $W_a(b-j_a^*)$ 的正部与负部均值之差趋零。若其中一部的均值沿子列趋零，则两部都趋零，$b(t)\to j_a^*$ 依这批抽样概率成立。每个固定长度过去窗口的 $|b-j_a^*|$ 积分也依概率趋零，由平移平均、忽略前缀两端即可；$|\partial_t b|$ 一致有界，由 $u_t=Lu$ 与前三阶空间导数界得到。因此其在固定窗口的上确界亦依概率趋零。把 (3) 应用于该窗口和齐次热解 $e^{-at}\varphi_a$，再令窗口趋长，任意抽出的典型协方差必须等于固定窗规范下的齐次核 $c_{\psi,a}|x|^{-a}$。若所有实际切线都欠缺这枚二点核，则在每列实现该增长指数的前缀上，存在固定正的比例和振幅，使单键分别出现在 $j_a^*$ 两侧；这是必要的双向尺度漂移，不能由只取绝对值的估计抵消。

## 原格在端点附近的相对漂移

仍取 (1) 的单钉格键，缩记 $j_R=j_R(D)$。对每个晚实半径都令
$$
 H_R=\sum_z G(z)e^{-|z|^2/(2R^2)},\qquad
 h_R=H_R^{-1}\sum_z |z/R|^2G(z)e^{-|z|^2/(2R^2)}
       =\partial_{\log R}\log H_R .
$$
这与[已有热斜率](../../critical-3d-ising-uniqueness-scale-path/work/axial-heat-comparison.md)的高斯宽度相差固定的 $\sqrt{2}$，其约定还在对数导数前乘 $1/2$。该稿使用的原格下界给 $h_R\gtrsim R^{-2/5}$，以下相对漂移估计本身只需 $h_R>0$。

置 $x=z/R$，$Z_R(s)=\sum_z G(z)e^{-|x|^2/2+s x_1}$，$E_{R,s}$ 为归一的对应平均，$m_R(s)=E_{R,s}x_1$。平移原格位移恰有
$$
 \delta_R:=D-\frac1{2R}-j_R
 =R\log\frac{Z_R(D)}{Z_R(D-1/R)}
 =\int_0^1 m_R(D-u/R)\,du .                                           \tag{6}
$$
$Z_R$ 偶且 $\partial_s m_R(s)=\operatorname{Var}_{R,s}x_1>0$。因此 $\delta_R$ 对 $D$ 严格递增，在 $D=1/(2R)$ 为零；$D>1/(2R)$ 时 $j_R$ 严格低于同一原格高斯的白噪声值 $D-1/(2R)$。

足够大的 $R$ 有 $s=D-u/R\in[D/2,D]$。对称化给 $m_R(s)=E_{R,0}[x_1\sinh(s x_1)]/E_{R,0}\cosh(s x_1)$。分母介于 $1$ 与 $C_D$ 之间；分子由 $x_1\sinh(sx_1)\ge s x_1^2$ 和立方对称性下盖为 $D h_R/6$。上盖及微分所需的任意固定 $k\ge2$ 阶矩都有
$$
 E_{R,0}[|x|^k e^{D|x|}]\le C_{D,k}h_R .
$$
内盒 $|z|_\infty\le R$ 用 $|x|^2$ 支付。外盒的 MMS 上盖为 $q(\lfloor cR\rfloor)$，其中 $q(n)=G(ne_1)$，$c>0$ 固定；在一枚半径为足够小固定比例 $R$ 的内壳上，MMS 又给 $G(z)\ge q(\lfloor cR\rfloor)$，故 $R^3q(\lfloor cR\rfloor)\le C H_R h_R$。剩余格高斯矩至多 $C_{D,k}R^3$。同理 $h_R\le C$，可用带单位间距的壳比较，或由同一外壳上盖及 $R^3q(\lfloor cR\rfloor)\le C H_R$ 直接得到。于是
$$
 c_D h_R\le \delta_R\le C_D h_R .
$$
对 $\theta=\log R$ 微分时，$s$ 固定的格观测 $m_R(s)$ 满足
$$
 \partial_\theta m_R(s)=-m_R(s)
       +\operatorname{Cov}_{R,s}(x_1,|x|^2-sx_1).
$$
协方差分别用上述二、三阶矩及 $|m_R(s)|\le C_Dh_R$ 即得 $|\partial_\theta m_R(s)|\le C_Dh_R$，且 $\partial_s m_R(s)\le C_Dh_R$。(6) 的参数微分只再乘 $u/R$。因此对所有 $S\ge R$ 且 $R$ 足够大，原格上精确有
$$
 (S/R)^{-C_D}\le \delta_S/\delta_R\le (S/R)^{C_D},\qquad
 |j_S-j_R|\le \delta_R[(S/R)^{C_D}-1]+\tfrac12(R^{-1}-S^{-1}).          \tag{7}
$$
特别 $D-j_R\asymp_D h_R$，这里才用 $R^{-1}=o(h_R)$。(7) 量化接近白噪声时两个真实半径的漂移，且 $\delta_R\to0$ 的序列等价于实际白噪声切线序列。[热窗白端识别](../../critical-3d-ising-uniqueness-scale-path/work/white-endpoint.md)

若需每个格距上的库仑端误差，沿用[原格 Yukawa 格差](../../critical-3d-ising-uniqueness-scale-path/work/pointwise-difference.md)的有限正质量谱 $\rho(dm)$，其中 $m=\sqrt{y}$。令 $\Pi_R(dm)\propto (1+R^2m^2)^{-1}\rho(dm)$，$\alpha_R=2E_{\Pi_R}(1+R^2m^2)^{-1}$。用前节的 $J_M(D)$ 及其热卷积振幅 $F_M(D)=\int_0^\infty e^{-M^2s}(1+2s)^{-3/2}e^{-D^2/[2(1+2s)]}\,ds$，记 $J_C=j^*_1$。对 $M\ge0$ 有
$$
 F_M(D)\asymp_D(1+M^2)^{-1},\qquad J_M(D)-J_C(D)\asymp_D\min(M,1).
$$
后式的零端渐近由 $F_0-F_M\asymp_D M$ 及 $\partial_D(F_0-F_M)=O_D(M^2)$ 得到，分别用 $s\ge1$ 的 $s^{-3/2}$ 尾与求导后的额外 $s^{-1}$ 衰减；远端用 $M\to\infty$ 的极限。实际未归一的钉点卷积换成连续 Yukawa 混合的高斯卷积以及对 $D$ 的一阶导数，除以 $H_R$ 的误差均为 $O_D(R/\chi_R)$：格差稿的零阶 $|G-K|\lesssim |z|^{-2}$ 与高斯包络求和代价 $O_D(R)$，格点和换为积分时按单位格胞积分 $|\nabla K|\lesssim |z|^{-2}$ 及测试导数同为 $O_D(R)$，原点单胞费用有限。$H_R\asymp\chi_R\gtrsim R^{4/3}$，且格键比的未归一分母在此比较尺度上有常数下界；原格步换导数再付 $O_D(R^{-1})$。故存在 $|\varepsilon_R|\le C_D R^{-1/3}$ 使
$$
 j_R-J_C(D)-\varepsilon_R
 \asymp_D E_{\Pi_R}\min(Rm,1),\qquad
 c_D(2-\alpha_R)\le j_R-J_C(D)-\varepsilon_R
                  \le C_D\sqrt{2-\alpha_R}.
$$
最后一行用 $\min(M,1)^2\asymp M^2/(1+M^2)$ 与 Cauchy–Schwarz。该定量端点估计依赖仓内的原格 Yukawa 展开，无须使用严格异常幂。
