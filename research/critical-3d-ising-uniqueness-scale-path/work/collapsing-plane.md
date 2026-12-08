# 趋于同一平面的磁层与显微面的预测误差

沿[有界平面磁化率子列](inner-plane-mass.md)，记 $q(k)=G(ke_1)$、$M_k=\sum_{j\le k}(1+j)q(j)$，抽取到 $M_{\lfloor sR\rfloor}/\sqrt R\to\zeta+\lambda s$、$R^{3/2}q(\lfloor sR\rfloor)\to\lambda/s$（$s>0$）。$\lambda,\zeta>0$。保留[单尺度折叠壳稿](../../critical-3d-ising-lorentzian/work/marginal-shell-scale.md)中原四点与壳清除输入的研究地位。令 $b_R$ 为题设规范，
$$
 D=\lim_R b_R^2 R^{9/2}=
  [\lambda\iint\psi(x)\psi(y)|x-y|^{-1}dxdy]^{-1},
 \qquad \Gamma=2\pi D\zeta .
$$
$D$ 的极限由外环带 Coulomb 渐近及所引稿的内球质量上盖给出。对平面紧支光滑源 $g$，记 $T_j(g)=b_RR\sum_{u\in\mathbb Z^2}g(u/R)\sigma_{(u,j)}$。$Z(g)$ 表示该子列的体 GFF 在水平面上的均方迹，其位移协方差为 $D\lambda/|x|$。

**任意合拢速度的两层。** 对任意 $k_R=o(R)$、$k_R\ge0$ 整数，
$$
 E[T_0(g)T_0(h)]-E[T_0(g)T_{k_R}(h)]
   =2\pi D\frac{M_{k_R}}{\sqrt R}\int gh+o(1).                        \tag{1}
$$
同层的极限为 $E[Z(g)Z(h)]+\Gamma\int gh$。在一组 $j_{i,R}=o(R)$ 的层上，只要各 $M_{|j_{i,R}-j_{l,R}|}/\sqrt R$ 有极限 $z_{il}$，就可把每一层的联合极限写成共同的体场迹 $Z$ 加上平面白噪声 $N_i$。这些噪声独立于整份体 GFF，且 $E[N_i(g)N_l(h)]=2\pi D(\zeta-z_{il})\int gh$。尤其每个 $0<z<\zeta$ 都可以由一列趋于无穷且 $o(R)$ 的层距读到。取 $M_k$ 首次超过 $z\sqrt R$ 的格步即可，单步增量有界（红外上盖）。

**厚度选择与整面读回。** 令 $w=w_R\to\infty$、$w/R\to0$，$A_R^+(g)=w^{-1}\sum_{j=1}^w T_j(g)$，$A_R^-$ 为其镜像。使此平均层只留下 $Z$ 的充要条件为
$$
                            M_w/\sqrt R\longrightarrow\zeta.           \tag{2}
$$
总能找到这种 $w$。给定中央层全部原自旋的条件均值 $\widehat Z_R(g)=E[A_R^+(g)\mid\sigma_\Pi]$，在 (2) 下有 $\|A_R^+(g)-\widehat Z_R(g)\|_2\to0$。所以同一真实层上 $\widehat Z_R$ 与 $T_0-\widehat Z_R$ 的有限维极限分别为 GFF 迹及独立的强度 $\Gamma$ 白噪声。中央层本身的所有格点都准许使用时，**最优线性估计**却有以下严格正的误差极限（$g\ne0$）：
$$
 \lim_R \inf_{B\in\overline{\rm span}\{\sigma_{(u,0)}:u\in\mathbb Z^2\}}
       E|A_R^+(g)-B|^2
 =\int_{\mathbb R^2} |\widehat g(p)|^2
           \frac{\Gamma c(p)}{\Gamma+c(p)}\frac{dp}{(2\pi)^2},
 \qquad c(p)=2\pi D\lambda/|p|.                                        \tag{3}
$$
系数和支撑都可随 $R$ 改变。将 (3) 左侧的目标换成 $\widehat Z_R(g)$，极限相同。

## 在所有内环带合计原格误差

在每个三维环带 $s\le|x|\le2s$，用 $q(\lfloor |x|\rfloor)$ 代替 $G(x)$ 的逐点误差至多 $\epsilon_s\chi_s/s^3$，$\epsilon_s\to0$，$\chi_s$ 为立方磁化率。事实上以 $\chi_s/s^3$ 归一后的所有场子列都有穿孔紧集上一致收敛的径向聚点（题设方差与 $s^3\chi_s$ 可比），反证取子列即可。相同估计还允许半径在一个格步有界倍数内扰动。高度为 $k$ 的格平面在每个这样的环带内至多有 $Cs^2$ 个点。对 $s\le CR$ 的二幂合计，用 MMS 得
$$
 \sum_{s\ {\rm dyadic}\le CR}\frac{\chi_s}{s}
 \le C\sum_{j\le CR}(1+j)^2q(j)
                 \sum_{s\ {\rm dyadic}\ge\max(1,j)}s^{-1}
 \le C' M_{\lceil CR\rceil}=O(\sqrt R).
$$
先舍去固定小 $s$，可见全部径向替换与向格胞内填充的总误差为 $o(\sqrt R)$，一致于 $k$。无需相对逐点 Yukawa 展开。

对 $W(v)=\int g(u)h(u+v)\,du$，水平位移 $v$ 的离散重数除以 $R^2$ 等于 $W(v/R)+O(R^{-1})$，全支撑上的位移总质量为 $O(\sqrt R)$。在内盘 $|v|\le\delta R$ 以 $W(0)$ 代替权重，归一后误差 $O(\delta)$。格圆边界同样可在宽度有界的小带中取舍，固定 $\delta>0$ 时由外环带界支付。填充后极坐标精确给
$$
 \int_{|v|\le\delta R}q(\lfloor\sqrt{|v|^2+k^2}\rfloor)\,dv
       =2\pi\int_k^{\sqrt{\delta^2 R^2+k^2}} t q(\lfloor t\rfloor)\,dt .
$$
相应原始函数与 $M_{\lfloor t\rfloor}$ 相差 $O(1+\log(2+t))$，由 $q(j)\le C/(1+j)$。固定 $\delta$，当 $k=o(R)$，积分上端除以 $R$ 趋于 $\delta$，这一端的质量除以 $\sqrt R$ 趋于 $\zeta+\lambda\delta$。外盘部分直接用穿孔收敛，趋于 Coulomb 迹在该盘以外的配对。最后送 $\delta\downarrow0$ 给 (1) 与对角项。体源与任一这样活动的层的混合协方差照样趋于体 GFF 与其迹的配对，微小球中误差由三维 $\chi_{\epsilon R}/\chi_R\le C\epsilon$ 支付。

这些二点公式决定全联合律。所引单尺度稿末节的改进树图证明对各平面的垂直相对距离不取下界。在绝对系数包络中，体源每点至多 $Cb_R$，各层为 $Cb_RR$ 乘各自系数。只要各层权重的绝对值之和有固定上界，全部源的 $\ell^1$ 范数仍为 $O(R^{3/4})$，它与 $G$ 的卷积在宿主盒内仍为 $O(R^{-3/4})$、盒外为 $O(R^{1/4}/|x|)$（盒外取足够大的固定倍数）。距离 $\le l$ 的端点对在近对角四点缺口的费用仍至多 $C((l+1)/R)^2$。故远对改进树图与近对截断照给四阶缺口趋零，适用于任意固定有限组测量，也适用于 $A_R^\pm$ 的连续增长层数。原 Lee–Yang/Wick 界传递联合高斯和固定混合矩。

## 垂直中间尺度的质量谱

对 $w\to\infty$、$w=o(R)$ 再取子列。$\chi_w/(w\sqrt R)$ 有界，由 $w^2q(w)$ 与内环带之和的 MMS 上盖或直接 $\chi_w\le Cw M_w$ 可见。因此
$$
 w^2 q(\lfloor wt\rfloor)/\sqrt R\longrightarrow G_*(t)
$$
在任一 $t>0$ 紧区间局部一致，$G_*$ 为原内尺度某条场切线非接触协方差的非负倍数，允许为零。这由同一环带紧性及归一化因子再抽取得到。写 $F(t)=\lim M_{\lfloor wt\rfloor}/\sqrt R$。先使一个正 $t$ 处收敛，对任一 $0<a<b$ 作黎曼和即有 $F(b)-F(a)=\int_a^b tG_*(t)\,dt$，并给正紧集上的一致收敛。每个 $t>0$ 均有 $0\le F(t)\le\zeta$，由 $tw<\delta R$ 后送 $\delta\downarrow0$。原切线的正质量表示给 $F'(t)=\int e^{-mt}\eta(dm)$，常数吸入 $\eta$，故 $F$ 实解析且非减。$F$ 有界使 $\eta(\{0\})=0$、$\int m^{-1}\eta(dm)=F(\infty)-F(0+)<\infty$。[原切线的质量谱表示](../../critical-3d-ising-uniqueness-source-flow/work/relative-momentum-profile.md)

因此在合拢层 $j_R(t)=\lfloor wt\rfloor$ 的有限维联合律中，独立于 $Z$ 的平面白噪声，其垂直时间协方差系数除以 $2\pi D$ 后为
$$
  \zeta-F(\infty)+\int_{(0,\infty)}e^{-m|t-u|}\frac{\eta(dm)}{m}
                           +F(0+)\,1_{\{t=u\}} .                      \tag{4}
$$
一列垂直宽度能看到非恒定的有限质量谱，恰当且仅当该列的某条子列在一枚固定倍率环带载有正比例平面质量（例如 $\limsup (M_{2w}-M_w)/\sqrt R>0$）。若发生，选出的实际内场切线有非零的非接触核 $G_*$，在整个平面上的积分 $2\pi\int_0^\infty tG_*(t)\,dt$ 有限。这里的 $G_*$ 已包含从该场规范换算的常数，关于此积分的论断仅涉及非接触部分。

在厚层 $A_R^+$ 的自协方差中，除共同迹外的极限为
$$
     2\pi D\int_0^1 2(1-t)[\zeta-F(t)]\,dt\ \int gh .
$$
这是把高差除以 $w$ 后的三角分布；对 $t\ge\epsilon$ 一致收敛、对更小高差总权 $O(\epsilon)$，包括完全重合的层。因 $F$ 解析非减并在上方受 $\zeta$ 约束，$F(1)=\zeta$ 等价于该积分为零。此论证可施于每一条子列，故证 (2)。使 $\delta\downarrow0$ 充分慢，令 $w=\lfloor\delta R\rfloor$，由外极限 $M_{\delta R}/\sqrt R\to\zeta+\lambda\delta$ 的对角选择得到符合 (2) 的层宽。此时 $F(t)\equiv\zeta$，两侧厚层的混合协方差只留下同一 $Z$。由[原格中央面给定后的精确反射 Markov 性](mirror-collision-spectrum.md)，有
$$
 E|A_R^+(g)-\widehat Z_R(g)|^2
       =\tfrac12 E|A_R^+(g)-A_R^-(g)|^2\to0 .
$$

## 即便逐个格点调节系数仍有线性误差

给 (2) 所选的厚度。沿平面作平移，考虑中央层单点 $S_u=\sigma_{(u,0)}$ 与正厚层单柱 $V_u=w^{-1}\sum_{j=1}^w\sigma_{(u,j)}$。使用规范 $b_R R$ 测试两者。其横动量协方差矩阵的连续极限为
$$
  s(p)=\begin{pmatrix} c(p)+\Gamma & c(p)\\ c(p)& c(p)\end{pmatrix}.
$$
以下解释为何允许任意随格距改变的线性预测。对 $(S,V)$ 的每个固定实线性组合 $L$，其两个水平轴的单步转移正且自伴，因此对每个坐标分别有正 Poisson 核表示。以第一坐标为例，谱定理联合分解该方向的正转移和与它交换的第二方向平移。给定第二动量，第一动量的密度是 $(1-a^2)/(1+a^2-2a\cos p_1)$、$0\le a<1$ 的正混合；$a=1$ 只能给 $p_1=0$ 直线上的质量。这里 $p_1$ 为原微观动量。组合 $L_0$ 支撑于横向时间零层，任意 $w<\infty$ 时适用同一表示。交换两坐标同样成立。因而在远离坐标轴的开象限有 Lebesgue 密度，取各 $|p_i|$ 单独非增的版本。具体可先将第二动量限制在区间，第一动量上的区间平均非增；交换坐标再作矩形平均与 Lebesgue 微分，即得双单调的密度版本。各轴上的潜在奇异质量不用作下界。[格点面及格键反射给出的正转移](axial-step.md)

将横动量改用宏观变量 $p=R p_{\rm lat}$，使 $L$ 的谱密度乘 $b_R^2R^4$，以 $dp/(2\pi)^2$ 作测度。上述层协方差的极限给其谱测度在有界开集上模糊收敛：空间位移的卷积测试先取紧支光滑，再按 Schwartz 权截尾；水平半径 $aR$ 的绝对质量至多 $C(1+a)^C M_{CR}$，由 MMS 和磁化率倍增给出，足以通过截尾并作 Fourier 变换。对各点都连续的极限密度，双单调性进一步把点值夹在两个相邻小矩形的平均值之间，因此在 $p_1p_2\ne0$ 的开象限逐点收敛。分别对 $S,V,S+V$ 用此论证，原互谱为实数（水平反射），得到协方差密度矩阵逐点趋于 $s(p)$。

对任意原线性预测器，谱平方误差在每个 $p$ 至少为原 Schur 补 $s_{VV,R}-|s_{SV,R}|^2/s_{SS,R}$ 乘 $|\widehat g_R(p)|^2$，其中 $\widehat g_R(p)=R^{-2}\sum_u g(u/R)e^{-ip\cdot u/R}$。有限预测器由配方可见，再取闭包。固定象限上 $\widehat g_R\to\widehat g$；非负性与 Fatou 给 (3) 的下界。反向在极限用 Fourier 乘子 $c/(c+\Gamma)$ 作用于 $g$，在噪声层谱范数 $L^2((c+\Gamma)dp)$ 中以 Schwartz 测试逼近，再以紧支光滑函数作空间截尾。每个固定测试的原协方差都已收敛，故获得匹配上界。整个真实面保留了 (3) 所测得的非线性预测增益。原模型是否实际有这样的平面费用子列仍待判定。
