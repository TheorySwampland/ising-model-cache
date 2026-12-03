# 邻键的热谱余量由哪两个远磁源读取

取[两腿截肢后的四个实际频率](kinetic-remainder.md#只用四个正法向频率)及其原温带 $I_R=(\beta_H,\beta_C)$。写 $g_i=\widehat G_\beta(k_R(s_i))$、$g_*=\min_i g_i$、$v=\chi(\beta)$，$q_c(b)\asymp u_R^{-1}$ 为临界逆谱单位，$u_R=\sum_{Q_R}G_c$；$T_\beta=-\kappa_{4,\beta}$。差商 $\mathcal L_h f=\sum_i a_i f(s_i)$ 同时满足 $\sum a_i=\sum a_i s_i=0$，$h$ 小而固定。因此质量和精确最近邻动能在原热微分上消失。在本文所用的分支及同一尺度列有
$$
 \liminf_R q_c(b)^{-1}\int_{I_R}\mathcal L_h e_\beta\,d\beta
       \ge 3/1024 .                                                   \tag{1}
$$
以下给出这份正的**净**收支在真实格上的位置。特别在 $p_*=3/2$ 时，整个温带只需保留一对近邻的高频磁差和两枚各在 $R^{1+o(1)}$ 格距的外磁端。两个外端还可分在两个实际正磁窗内；可以在同一温度的有限自由盒中读取相邻两站同号与异号时同一磁化平方的差。

## 消去同点后的两份实际磁差

取对称、非负、质量一的 $W_r$，由一枚固定光滑紧支格上取样并归一，宽度 $r\ge1$。令
$$
 P_r=\delta_0-W_r,\qquad
 D_{j,r}=\sum_x\big((\delta_{e_j}-\delta_0)*P_r\big)(x)\sigma_x,\qquad
 M_{\beta,r}(a,b)=\sum_{j=1}^3 T_\beta(\sigma_a,\sigma_b,D_{j,r},D_{j,r}) .
$$
每个 $a,b,j$ 的量均非负。事实上 DSS 给固定两枚非负外源时最后两槽的半正定性，$D_{j,r}$ 可以有号。保留的是同一原模型中一份线性磁观测的平方响应。[Ding–Song–Sun，外场相关不等式](https://arxiv.org/abs/2107.09243) · [原二实槽的 DSS 正型](../../critical-3d-ising-lorentzian/work/first-order-magnetic-cluster.md#对四个正磁源的-hölder-不等式)

用当前温度自身的 $g_i$，有
$$
 \left|\mathcal L_h e_\beta+
   \frac12\sum_i \frac{a_i}{g_i^2}\!
       \sum_{a,b}\cos[k_R(s_i)\cdot(b-a)]\,M_{\beta,r}(a,b)\right|
              \le C_h r^{-2}(v/g_*)^2.                              \tag{2}
$$
先对普通差 $D_j=\sigma_{e_j}-\sigma_0$ 证明。记
$$
 B_k(z)=\sum_{a,b}\cos[k\cdot(b-a)]T_\beta(a,b,0,z).
$$
平移及反射使 $B_k(-z)=B_k(z)$，而 $T_\beta(a,b,0,0)=2G_\beta(a)G_\beta(b)$ 给 $B_k(0)=2\widehat G_\beta(k)^2$。普通差平方的 Fourier 读数是 $2\sum_j[B_k(0)-B_k(e_j)]$，原 $\widehat E_\beta(k)=\sum_j B_k(e_j)$。除以两枚实际磁腿以后，同点读数恒为二，在 $\sum a_i=0$ 下逐温度精确消失。

两内部槽改读 $D_{j,r}$ 时，等于把格差核 $2\delta_0-\delta_{e_j}-\delta_{-e_j}$ 与 $P_r*P_r$ 卷积。原格换源上盖 $T_\beta(a,b,x,y)\le2G_\beta(a-x)G_\beta(b-y)$ 给 $\|B_k\|_\infty\le2v^2$。将二阶格差作用到 $2W_r-W_r*W_r$ 上的一范数至多 $C r^{-2}$，由固定光滑形状的二阶差分及卷积收缩得到。这证明 (2)。非负性始终只用于格点外根或绝对值包络，四频的余弦与 $a_i$ 保留原号。

写 $W= u_R |I_R|$。在任意分支，(2) 的整个温带误差，以 $q_c(b)$ 为单位，至多 $C_h W r^{-2}\sup_{I_R}(v/g_*)^2$。端点 $p_*=3/2$ 有
$$
 u_R=R^{3/2+o(1)},\quad W\le C B_R K_R=R^{o(1)},\quad
 \sup_{I_R}\!v/u_R\le R^{o(1)},\quad
 \inf_{I_R}\!g_*/u_R\ge c/K_R=R^{-o(1)},\quad
 \sup_{I_R}\!\xi_\beta/R\le R^{o(1)}.                              \tag{3}
$$
这里 $B_R=\sum_{Q_R}G_c^2$，$K_R=1+H_R(1+P_R)$ 同上游温带定义。前三个温度估计分别取自原带宽、$t=(\beta_c-\beta)u_R\ge T_R\uparrow\infty$ 的易感率上界以及 $\xi_\beta>R/4$ 时正动量磁谱对盒磁质量的下盖。最后一式把 $v/u_R,H_R,P_R\le R^{o(1)}$ 代入同一温度的长度上盖。所以在整段上可以令 $r=R^{o(1)}\to\infty$，仍以 $o(q_c(b))$ 误差取得 (2) 的有号积分，这一步不需要 $d_R$ 下降的速率。[实际热宽、长度和单盒磁谱，式 (5)–(8)](kinetic-remainder.md) · [端点原尺度增长](../../critical-3d-ising-free-tangent/work/joint-record-amputation.md#端点的双向记录)

## 两枚远外端与有限自由边界

以下取 $p_*=3/2$、$Q_s=[-s,s]^3\cap\mathbb Z^3$。可在同一列选择
$$
  1\ll r=R^{o(1)}\ll m=R^{1-o(1)}\ll R\ll S=R^{1+o(1)}
$$
和一组有序胞对 $\mathcal P_R$，每胞是宽度 $\ell\asymp m$ 的真格立方，满足每个胞到 $Q_{2r}$ 及同对另一胞的距离均至少 $c m$，所有胞都在 $Q_{2S}$ 内。胞数 $N_R=R^{o(1)}$。写 $M^{\rm f}$ 表在同一温度的普通自由盒 $Q_{4S}$ 中计算内部四点。若 $\mathcal U_R=\bigcup_{(C,D)\in\mathcal P_R} C\times D$，则
$$
 \liminf_R -\frac1{2q_c(b)}\int_{I_R}\sum_i\frac{a_i}{g_i^2}
    \sum_{(a,b)\in\mathcal U_R}\cos[k_R(s_i)\cdot(b-a)]\,
                       M^{\rm f}_{\beta,r}(a,b)\,d\beta
       \ge 3/1024 .                                                   \tag{4}
$$
各 $g_i$ 仍是物理无限态的外部截肢。这里固定的是自由盒与所保留**外磁范围**的比例；$S/R$ 可以趋于无穷。

给出尺度选择与误差。在 (3) 以外，$\sup_{I_R}B(\beta)=\sup\sum G_\beta^2\le R^{o(1)}$。对 $Q_{R^2}$ 以内用 $G_c(x)\le C_\epsilon(1+|x|)^{-3/2+\epsilon}$，以外用 $\sup_{|x|>R^2}G_c(x)$ 乘 $v$。选 $L_R=R^{o(1)}$ 趋无穷，至少为 $(1+\log R)^2$，上盖 (3) 的所有无量纲上界、$R^{3/2}/u_R$ 及 $\sup B(\beta)$，并上盖 $u_s/s^{3/2}$ 和 $s^{3/2}G_c(\lfloor s\rfloor e_1)$ 于 $\sqrt R\le s\le R^2$。取
$$
       r=\lceil L_R^{300}\rceil,\qquad
       m=\lfloor R/L_R^{20}\rfloor,\qquad S=\lceil R L_R^3\rceil ,
       \qquad\ell=\lfloor m/20\rfloor .
$$
在实际格上平铺这些胞，保留包含 $Q_S$ 中两枚外端、其到原点及彼此距离都大于 $2m$ 的记录所涉及的胞对。此并集的每个端点都在 $Q_{2S}$，所述正间隔都成立。胞数 $N_R\le C L_R^{69}$。

每个 $D_{j,r}$ 的系数一范数至多四，都在 $Q_{C r}$。用两条真实跨腿的乘积上盖，外端 $a$ 或 $b$ 距原点至多 $2m$ 的总费用至多 $C v u_{3m}$。对于 $|a-b|_\infty\le2m$，固定 $a-b$ 后对每对内部槽的两腿用 Cauchy–Schwarz，费用至多 $C m^3 B(\beta)$。给二者乘 $W/\inf_{I_R}g_*^2$ 都为 $o(1)$。若有外端超出 $Q_S$，原轴转移与 MMS 给 $G_\beta(x)\le\exp(-|x|_\infty/\xi_\beta)$，一条远腿的尾和比 $R^{-n}$ 小于任意固定幂，因为 $S/\xi_\beta\ge L_R^2$，可直接按立方壳求和。上述是连同有号探针的统一绝对误差。

再剪真实外盒。对 $x,y\in Q_{2S}$，只将 $Q_{4S}$ 的外跨面键从零连续增加到 $\beta$，热导数由两条跨腿上盖；所有中间两点由完整图的两点上盖。于是 $0\le G_\beta(x,y)-G_{\beta,Q_{4S}}(x,y)\le C S^2\exp[-cS/\xi_\beta]$。对四枚格点，增键的 $0\le\Delta T\le\Delta(GG+GG+GG)$ 将上述误差传给每一项。先对磁差系数取绝对值，在 $O(S^6)$ 个外端对上求和，任何固定幂及 (3) 的各项都能由该指数误差支付。这里没有对带号的 $D_{j,r}$ 使用增键单调性。结合 (1)–(3) 即得 (4)。[CJN 的增键比较及勘误](https://arxiv.org/abs/2611.09151) · [自由盒的四端差恒等式](free-box-transfer.md) · [亚临界转移质量隙](kinetic-remainder.md#两条外腿和第三阶法向滤波)

## 同一磁探针看到的两站条件差

式 (4) 先保住了符号；对它再取绝对上盖，使用 $M^{\rm f}(a,b)\ge0$，得到以下单次实际实验。在 $I_R$ 内有一枚温度 $\beta_R$、一对指定的不同胞 $C,D$ 及一个方向 $j$，使
$$
 T_{\beta_R,Q_{4S}}(S_C,S_D,D_{j,r},D_{j,r})
                 \ge c\,\frac{u_R^2}{B_R K_R^3 N_R^2}
                 =u_R^2 R^{-o(1)}.              \tag{5}
$$
确实每个频率的余弦绝对值至多一，$\inf g_*\ge c u_R/K_R$、$W\le C B_RK_R$，在至多 $3N_R^2$ 组读数中按真实温度积分取一项即可。两枚外源是两个独立指定的非负指标，仍在原模型同一个期望中读取。

可在 (5) 的同一温度、同两个磁窗改用 $D_j=\sigma_{e_j}-\sigma_0$，保住常数份额。对任意胞对，$\|D_j-D_{j,r}\|_{\ell^1}\le C/r$，而 $\|D_j\|_{\ell^1},\|D_{j,r}\|_{\ell^1}\le4$（范数作用于源系数）。跨腿上盖、有限图 GKS 给四点差绝对值至多 $C v^2/r$。上述 $r$ 已使此项相对 (5) 右侧趋零。在实际盒 $B=Q_{4S}$ 写 $b=\sigma_0\sigma_{e_j}$。零场硬自旋恒等式给
$$
 T_{\beta,B}(S_C,S_D,D_j,D_j)
   =2\operatorname{Cov}_{\beta,B}(S_C S_D,b)
           +2G_{\beta,B}(S_C,D_j)G_{\beta,B}(S_D,D_j).              \tag{6}
$$
第二项也可在同一实验支付。先用前节的误差换到无限态；$G_\beta(S_C,D_j)$ 将一枚平移差交给立方指标后，只余两个宽 $\ell$ 的面。它们均距原点至少 $c m$，故差绝对值至多 $C\ell^2 G_c(\lfloor c' m\rfloor e_1)=R^{1/2+o(1)}$，另一胞亦然。两项乘积比 (5) 小一个幂。因而在 (5) 的同一读数上，$\operatorname{Cov}_{\beta,B}(S_C S_D,b)\gtrsim u_R^2/(B_R K_R^3N_R^2)$。

令 $Y=S_C+S_D$，则 GKS 使 $\operatorname{Cov}(Y^2,b)\ge2\operatorname{Cov}(S_C S_D,b)$。给定相邻两站的乘积仍保持整体翻转。以 $g=E_{\beta,B}b$ 记同一自由盒二点，直接在其两个可能取值间作回归，得到
$$
 \operatorname{Var}_{\beta,B}(Y\mid b=+1)-
 \operatorname{Var}_{\beta,B}(Y\mid b=-1)
       =\frac{2\operatorname{Cov}_{\beta,B}(Y^2,b)}{1-g^2}
       \gtrsim \frac{u_R^2}{B_R K_R^3 N_R^2}.                       \tag{7}
$$
这项收支不含有号 Fourier 权、人工辅助层或改变切向端口的配线。阈值的来源仍是同一条实际温带上的原曲率。

## 与四个宏观源的差额

在 (5) 的同一温度及同一盒，把内部磁差改成真实宽源 $V_{j,S}=S\sum_x(W_S(x-e_j)-W_S(x))\sigma_x$。其系数逐点至多 $C S^{-3}$，故
$$
 0\le T_{\beta,B}(S_C,S_D,V_{j,S},V_{j,S})
   \le C d_{\Phi,S}u_S^2 .                                         \tag{8}
$$
右侧是临界无限态一枚固定宽光滑包络的方差归一缺口 $d_{\Phi,S}$；绝对值上盖后的四个槽都在 $Q_{cS}$，然后使用临界增键。若 $L=(u_R^2/(B_R K_R^3N_R^2))^{1/2}$，(5)、(8) 与同一 DSS 半正定型的三角不等式给出
$$
 T_{\beta,B}(S_C,S_D,D_{j,r}-V_{j,S},D_{j,r}-V_{j,S})^{1/2}
      \ge [cL-Cu_S\sqrt{d_{\Phi,S}}]_+ .                            \tag{9}
$$
所以能回到宏观正源的部分确实由同一场的 $d_{\Phi,S}$ 上盖；尚未付清的是实际磁差在两种分辨率间的响应。阈值 $L^2/u_S^2$ 目前可为 $R^{-o(1)}$，已有临界全窗下界也能达到次幂精度，(8)–(9) 没有改进无条件 Binder 指数。原四磁森林估计处理的是四根按原四点抽样后插入的短二点腿；(5) 的两枚内部源按指定近邻差取样，它的费用不由那份抽样自动控制。[原四磁森林及离对角两尖端](../../critical-3d-ising-free-tangent/work/coherent-cell-quartic.md) · [共同记录与全截肢的接口](../../critical-3d-ising-free-tangent/work/joint-record-amputation.md)

## 同号与异号条件保留四频的符号

可以用**同一枚有界的外端位移函数**读完整温带。它精确消去由两端温度的独立磁腿形成的质量和最近邻动能两种形状。在平方边际，还有一项不含泡图或次幂损失的概率结论：热端普通磁腿与整段真实热响应所抽出的两根分离电流，其加窗的外端位移律相差一个正常数的总变差。

写 $H=\beta_H,C=\beta_C$ 表本页已经选定的两个真实温度，下标温度的 $G$ 表无限自由态。以 $w_R(z)=(1+|z|_2^2/R^2)^{-4}$ 作位置窗，$m_t=\sum_z w_R(z)G_t(z)$，$t=H,C$。用一枚固定光滑概率密度 $\rho(\omega)$ 平均四频。其支撑在 $\omega=(p_1,p_2,b')=(1/4,1/4,b)$ 的一个充分小的固定三维邻域内，各组的四枚实际频率为
$$
 k_i(\omega)=(p_1/R,p_2/R,2\arcsin[\sqrt{b'+ih}/(2R)]),\qquad
 g_{t,i}(\omega)=\widehat G_t(k_i(\omega)),\quad
 A_t(\omega)=\sum_i a_i/g_{t,i}(\omega).
$$
同一 $\omega$ 的格动能仍对 $b'+ih$ 仿射。热端质量隙的差商证明逐组给 $A_H\le0$。给定任意固定 $0<\eta<3/1024$，频率邻域可取到使 $\liminf_R\inf_{\omega\in\operatorname{supp}\rho}A_C(\omega)/q_c(b)\ge 3/1024-\eta$。这是正频处原转移 Stieltjes 核的局部一致性，也可用下述逐坐标导数界直接从中心点推得。$g_{t,i}\asymp m_t$ 在两端及该支撑内一致，且 $m_C\asymp u_R$。具体地，$m_t\asymp\chi_R(t)$ 用 MMS 及分壳。$\chi_R(t)\le C(g_{t,i}+1)$ 是上游的正动量下盖，(3) 使加一可吸收。反向先在正八分体对低于 $k_i$ 的小动量立方求平均，再用一枚宽 $1/R$ 的周期化 Gaussian 上盖其指标。取 Fourier 变换后只需 $C\sum_z e^{-c|z|^2/R^2}G_t(z)\le C'\chi_R(t)$。[温窗传递与原磁 Fourier 点值](covariance-spectrum.md) · [同一纤维的四频符号](kinetic-remainder.md#只用四个正法向频率)

定义实偶函数
$$
 P_R(z)=\int \rho(\omega)\sum_i
     \frac{a_i m_Hm_C}{g_{H,i}(\omega)g_{C,i}(\omega)}
                       \cos[k_i(\omega)\cdot z]\,d\omega,
       \qquad F_R(z)=P_R(z)/w_R(z).
$$
有 $\|F_R\|_\infty\le C_{h,\rho}$，与两个温度的磁幅度比无关。在每个正坐标固定其余坐标，原磁谱是 $s=2R^2(1-\cos k_j)$ 的 Stieltjes 函数；其第 $l$ 次纯导数由 $l!s^{-l}$ 乘当前谱值上盖。倒数的各固定阶纯导数也至多为当前倒数的定常数倍。将第三积分坐标改为 $Rk_{i,3}$，变量与 Jacobian 的各固定阶导数在支撑上一致有界。故每个紧支 Fourier 振幅的各坐标八阶纯导数都有统一的一范数界。沿 $|z_j|$ 最大的坐标分部积分八次即得所需衰减。

记 $D$ 为均匀对称的最近邻步律。对任何实数 $a,b_1$，有准确的
$$
       \sum_z P_R(z)\,
       \big(G_H*(a\delta_0+b_1(\delta_0-D))*G_C\big)(z)=0.          \tag{10}
$$
每组频率上的两腿乘积与定义分母完全相消，余下 $1$ 与格动能的差商均为零。这也给用 $w_R$ 接受后的两份独立混温磁腿的 $F_R$ 均值为零，内部步可固定为零或按 $D$ 抽取。预先取热端腿和冷端腿是对整个温区积分后的准确选择：对每个 $i,\omega$，
$$
 \int_H^C\frac{\partial_\beta g_{\beta,i}}{g_{\beta,i}^2}\,d\beta
          =\frac{g_{C,i}-g_{H,i}}{g_{H,i}g_{C,i}} .
$$
因而固定 $P_R$ 给出原四频净收支，无须在不同温度上选择不同空间试验。

更明确地，置 $b_j=\sigma_0\sigma_{e_j}$、$g_{1,\beta}=E_\beta b_j$，令 $\Delta_{\beta,j}(a,b)$ 是 $\sigma_a,\sigma_b$ 的条件协方差在 $b_j=+1$ 与 $-1$ 时的差。两个条件均保整体翻转，因而 $\frac12(1-g_{1,\beta}^2)\Delta_{\beta,j}=\operatorname{Cov}_\beta(\sigma_a\sigma_b,b_j)\ge0$。平移后对原温度微分积分，精确有
$$
 -\frac{1}{2m_Hm_C}\int_H^C\sum_{j,a,b}(1-g_{1,\beta}^2)
          P_R(b-a)\,\Delta_{\beta,j}(a,b)\,d\beta
          =\int\rho(\omega)[A_C(\omega)-A_H(\omega)]\,d\omega .       \tag{11}
$$
右侧除 $q_c(b)$ 后下极限至少 $3/1024-\eta$。左侧在端点分支可限制到 (4) 的同一组远胞对，并改用同一个有限自由盒的 $g_{1,\beta,B},\Delta_{\beta,j,B}$，只损失 $o(q_c(b))$。在被舍去的近区，用两条磁腿上盖正热协方差，按前文 $m,S,L_R$ 的显式选择，在 $d\beta$ 积分后只付 $O(u_R L_R^{-20})=o(m_H)$；远区与自由边界误差均快于任意负幂。这个比较保留 $P_R$ 的正负。每一胞对的余弦差可准确拆成两胞余弦磁源的条件交叉协方差与两胞正弦磁源的条件交叉协方差之和，系数在温度积分中固定。若使用条件方差，则对这两枚真实磁源作标准极化即可。

最后定义两份概率律
$$
 \mu_H(z)=\frac{w_R(z)G_H(z)}{m_H},\qquad
 \mu_{\Delta}(z)=\frac{w_R(z)[G_C(z)-G_H(z)]}{m_C-m_H}.
$$
第二份是实际最近邻热微分的正读数。等价地，按易感率 $dv$ 混合温带上两份**在并图中分离**的有源电流，再用 $w_R$ 对其外端位移 $Z$ 作接受筛选。由逐个频率的准确约分，
$$
 E_{\mu_H} F_R=m_C\int\rho A_C\ge c_0>0,\qquad
 E_{\mu_C} F_R=m_H\int\rho A_H\le0,\qquad
 \mu_C=\frac{m_H}{m_C}\mu_H+
                   \big(1-m_H/m_C\big)\mu_\Delta .                   \tag{12}
$$
第一个正常数界在充分大的 $R$ 成立，取 $c_0$ 小于相应下极限。于是
$$
 (1-m_H/m_C)\big(E_{\mu_H}F_R-E_{\mu_\Delta}F_R\big)\ge c_0.
                                                                        \tag{13}
$$
特别 $m_C-m_H\ge c m_C$ 且 $\|\mu_H-\mu_\Delta\|_{\rm TV}\ge c$。取 $F_R$ 的一个水平集 $E_R$ 可得到同样阶的事件概率差。再将 $\mu_\Delta$ 按真实温度条件化，在其温度边际至少一份固定正概率上，$\mu_H(E_R)-\Pr_\beta(Z\in E_R\mid\text{分离，以 }w_R\text{ 接受})$ 仍有固定正下盖；这是有界概率差的平均，事件在选温度前已固定。对 $\mu_\Delta$ 的同一正权，可用 (11) 的绝对误差界，把它换为实际自由盒、实际远胞对的归一条件协方差差；这两份律的总变差为 $o(1)$。[两分离电流的易感率时钟](../../critical-3d-ising-free-tangent/work/massive-kinetic-clock.md)

事件还能选成普通的固定宏观立方。$\mu_H,\mu_C$ 在 $z/R$ 的尾概率统一为 $O(M^{-5})$ 于 $|z|_\infty>MR$，原因为 $w_R$ 的八阶衰减及 $\chi_{tR}(\beta)\le C t^3\chi_R(\beta)$ 的 MMS 盒覆盖。由 (13)，$\mu_\Delta\le C\mu_C$ 同样成立。按宏观变量 $x=z/R$ 连续延拓 $F_R$，它在固定紧盒内一致 Lipschitz，由紧频带 Fourier 积分及 $w_R(Rx)$ 得到。两律等总质量，可先从 $F_R$ 减去 $F_R(0)$，其在 $|x|<\delta$ 的振幅为 $O(\delta)$，再用紧性舍去 $|x|>M$。在剩余紧环内用固定细网近似该连续测试。于是存在只依原固定常数的有限组、与原点均有正距离的普通立方 $Q_j$ 和 $c_1>0$，使每个充分大尺度都有 $\max_j|\mu_H(RQ_j)-\mu_\Delta(RQ_j)|\ge c_1$。沿子列可固定同一立方及同一符号。刚才的归一热权中，至少一份固定正概率的温度保有该事件同号的 $c_1/2$ 概率差。

(13) 中正常数比较的参照是**窗内热端的一条普通磁腿**。针对 (10) 的两个未筛选配对，(12) 只保证 $-E_{\mu_\Delta}F_R\ge c_0 m_H/(m_C-m_H)$；若 $m_H/m_C$ 沿子列远离零，这也给相对配对的固定偏置。现有估计允许该比趋零。特别，抽取单枚正方差差 (7) 会遗失 (10) 的两个消去条件。保持 (11) 的符号后，任何从热端到冷端只给逆谱增加仿射函数的配对模型都不能支付其正常数净余量；尚需将真实 $\mu_\Delta$ 的偏置与四个**宏观**磁根的接通联系起来。

这项相对配对的例外还需要**热端谱集中**。若沿一列 $E_{\mu_\Delta}F_R\to0$，则 (12) 迫使 $m_H/m_C\to0$ 且 $-m_H\int\rho A_H\to0$。热端逆谱的正 Bernstein 测度支撑在 $t\ge16$，故逐频率组有
$$
 -A_H(\omega)\ge
 \left[\frac1{16}-\frac1{16+b'+3h}\right]
 \big(-[b',b'+h,b'+2h]q_H\big).
$$
最后的正二阶差商至少为 $(b'/(b'+2h))^2[-q_H''(b')/2]$，只需将每个 $s/(s+t)$ 代入。$m_H$ 乘该差商是有限个谱值的组合，在小频率邻域内一致 Lipschitz。取 $\rho$ 在中心严格正，遂得中心纤维中
$$
  \operatorname{Var}_{H}\!\left(
       [\,b+2R^2(\cosh E-1)\,]^{-1}\right)\longrightarrow0,          \tag{14}
$$
其中方差取 $b$ 处的真实磁谱倾斜，即 $-q_H''(b)/(2q_H(b))$，且 $m_Hq_H(b)\asymp1$。写成概率命题，任一进一步子列都能再抽取，使这个有界滤波变量集中于一个确定点，包括零。若热端方差或热冷磁幅比有一项沿子列有正下界，则 (10) 的两个未筛选配对与 $\mu_\Delta$ 都在同一有界测试上有正常数偏置。若两项同时消失，(13) 对热端普通磁腿的几何比较仍然成立。

## 一个端点至少要移动多远

设 $\lambda_{R,0}$ 和 $\lambda_{R,D}$ 是按上述 $w_R$ 接受的一条热端普通磁腿与一条冷端普通磁腿的独立卷积，内部步分别取零和均匀最近邻。容许对这两份已经归一的概率作任意凸组合 $\lambda_R$，系数可以依赖 $R$。在 $p_*=3/2$ 的曲率尺度中，若原量 $K_R=1+H_R(1+P_R)$ 在所取子列上有界，则存在 $a,c>0$，使所有充分大的 $R$ 都有
$$
  \inf_{\substack{X\sim\mu_\Delta,\ Y\sim\lambda_R\\
                    (X,Y)\ \mathrm{任意联合律}}}
        \Pr\big(|X-Y|_2\ge aR\big)\ \ge\ c .                         \tag{15}
$$
在全部上述曲率尺度，将 $Y$ 改按热端的一条普通加窗磁腿 $\mu_H$ 抽取也有同样结论。这里的 $X,Y$ 均为已经按真实空间窗选择的外端位移。

对有界 $K_R$，从 $\beta>\beta_H$ 趋于 $\beta_H$，由 $\xi_\beta>R/4$ 时同一原磁窗的下界 $\chi_R(\beta)\gtrsim u_R/K_R$ 及亚临界点有限盒质量的连续性，得到 $m_H/m_C\ge c_{K_0}>0$。由 (10) 得 $E_{\lambda_R}F_R=0$，(12) 给 $-E_{\mu_\Delta}F_R\ge\gamma>0$。比较 $\mu_H$ 和 $\mu_\Delta$ 时，(13) 直接供应一致的均值差。若在另一列上热端滤波方差有正下界，也可由 (14) 的逆否使用同一个混温检验。[长度门槛以内的磁谱与盒质量](kinetic-remainder.md#在相关长度与观测窗可比时支付平滑的内部相对动量)

宏观变量上的 $x\mapsto F_R(Rx)$ 全空间一致有界且一致 Lipschitz。对 $P_R(Rx)$ 求一次导数，只在紧支频率振幅上多乘一个光滑且一致有界的 $Rk_{i,j}$。再按构造 (10) 时的八次分部积分，函数及该导数均由 $C(1+|x|_2)^{-8}$ 上盖。除以 $(1+|x|_2^2)^{-4}$ 时，其对数梯度有界。若函数绝对值由 $B$、Lipschitz 常数由 $L$ 上盖，任意两份上述端点的联合律都满足
$$
   \big|E F_R(X)-E F_R(Y)\big|
       \le L a+2B\Pr(|X-Y|_2\ge aR).
$$
取 $La\le\gamma/2$ 得 (15)。这给候选的局部改接法一个尺度代价，即使允许新的端点怎么移动依赖两根的整条记录，仍要在一份正常数的已接受样本上改变宏观位移。若改接还改变了长腿样本的概率权，则需另外计入这种重新加权。此处的正常数属于变温两腿比较，将它传到精确临界四枚固定磁源仍需原模型的比较界。

## 位移偏置与同一对分量的删除

在 (13) 的全高斯反设下，固定一枚非零、非负、光滑紧支的宏观源 $f$。将实际热记录平移到第一枚外磁端 $a=0$，第二枚为 $b=Z$。记录律 $\mathbb Q_R$ 取 $w_R(Z)\,d\beta$ 乘热导数中的两种有向跨配对权，即两条原 $G_\beta$ 乘相应两份源电流的**分离事件**，对连接键的位置及方向求和。其总质量是 $D=m_C-m_H\asymp u_R$，用它归一，位移边际恰为 $\mu_\Delta$。令 $K$ 为这同一并图中含两对源的两个完整分量之并。对 $t=a,b$，记 $f_{R,t}(x)=f((x-t)/R)$，$V_\beta(f_R)=\operatorname{Var}_\beta(M_{f_R})$，$L_t$ 为删去 $K$ 后这枚移动源的原方差损失（孔内磁权置零）。对每个这样的固定 $f$，
$$
      E_{\mathbb Q_R}\frac{L_a+L_b}{V_\beta(f_R)}
                        \longrightarrow0.                           \tag{16}
$$

对固定非负宽源 $y,F$ 使用[热四点增量的正预算 (3)](thermal-component-matching.md#用磁方差计算一段真实温度的权重)。按未经归一的上述分离跨配对，求和所有外端 $a,b$、所有实键并积分 $\beta\in I_R$，量 $y(a/R)y(b/R)[V_\beta(F_R)-V_{\beta,\mathbb Z^3\setminus K}(F_R)]$ 的积分为 $o(V_R^2)$，其中 $V_R=R^3u_R$。对任意固定 $A$ 先限 $|Z|_\infty\le AR$，再将第一根均匀平移到 $Q_R$ 的每一个格点，同时平移整份记录及所读探针。选固定 $y\ge1$ 于 $Q_{A+1}$，$F$ 逐点盖住 $f$ 以 $Q_{A+1}$ 内任意中心平移的全部形状。删域二点损失逐项非负，因此每一个 $L_t$ 都由同一个大窗损失上盖。$w_R\le1$，连接键可在任意位置。上述正预算除以 $|Q_R|D V_R\asymp V_R^2$，即得该截断下 $E_{\mathbb Q_R} L_t/V_R=o_A(1)$。不加位移截断时，$L_t/V_R\le C_f$ 且 $\mu_\Delta(|Z|_\infty>AR)\le C A^{-5}$。先送 $R\to\infty$ 再送 $A\to\infty$。同一包络还覆盖各外端附近任一固定宏观范围内的进一步平移。

为换成每份记录本身的方差，注意 $\beta$ 边际**精确**是 $dm_\beta/D$，其中 $m_\beta=\sum w_R G_\beta$。因而 $\mathbb Q_R(m_\beta<\theta m_C)\le\theta$。由 $f$ 的正值内球及 MMS 固定倍率盒覆盖，$V_\beta(f_R)\asymp_f R^3m_\beta$ 于温带一致；上界由固定支撑及相同覆盖得到。在补事件上已证的平均只多付 $C_f/\theta$，在小 $m_\beta$ 事件上每一损失比至多一。送 $\theta\downarrow0$ 即得 (16)。对预定的有限族 $f$ 可以同时取一列 $\epsilon_R\downarrow0$，令 $\mathcal G_R$ 为两个外端所有相对损失均不超过 $\epsilon_R$，则 $\mathbb Q_R(\mathcal G_R)\to1$。

特别，沿 (13) 选定的同一固定宏观立方，限制热记录到 $\mathcal G_R$ 只使位移概率改变 $o(1)$。若需要在热侧留下正常数质量，可按原偏置符号取立方或其补集。对 (15) 的任一容许参照边际 $Y$，即使联合律还依赖全部温度、电流与分量，也有
$$
   \inf_{\rm 联合律}\Pr\{\,|Z-Y|_2\ge aR,\ \mathcal G_R\,\}
                         \ge c-o(1).                                 \tag{17}
$$
用 $\mu_H$ 参照适用于全部上述端点曲率尺度，用两份混温磁腿参照则保留 (15) 的条件。这里的宏观位移与低删除损失来自同一份随机热记录；把该记录上的分量换成另抽的两条低损失磁线并不给出 (17)。
