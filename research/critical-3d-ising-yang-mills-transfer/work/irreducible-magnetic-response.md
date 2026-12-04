# 原磁场的有限加场响应与逆协方差

在一个宽窗加上磁场后，可以用另一枚独立指定的有号磁源测量真实逆协方差的变化。误差以下用全部原磁变量的能量范数计；测量端可以含有格尺度的频率。由此，在四点缺口趋零的平方边际，分离两胞之间的逆磁核能一直保留到均方单位发散的磁场。局部热浴得分则另有一个精确的接触扣除，适用于任意次数的单胞函数。

## 任意有号输出的原图上盖

先取有限零场铁磁 Ising 图，$G$ 为原协方差，$P=G^{-1}$，$C_h$ 为真实线性外场 $h$ 下的截断协方差。记 $X_f=\sum_x f_x\sigma_x$，$D=-\kappa_4$，$\|u\|_K^2=u^\top K u$。设确定权 $b\ge |f|+|g|+|k|$，$E X_b^2\le1$、$D(b^4)\le d$。对所有实 $t$ 有
$$
 \begin{split}
 \|E_{tf}\sigma-tGf\|_P+\|(C_{tf}-G)g\|_P
       +\|(C_{tf}^{-1}-P)Gg\|_G
       &\le C e^{C(1+t^2)}\sqrt d,\\
 |\langle Gg,(C_{tf}^{-1}-P)Gk\rangle|
       &\le C e^{C(1+t^2)}d,\\
 c e^{-C(1+t^2)}G\ &\preceq\ C_{tf}\ \preceq C e^{C(1+t^2)}G .
                                                                        \tag{1}
 \end{split}
$$
第一行对全部原有号线性磁读数取能量范数，测量端可以有微观频率。第二行让两个势分别对应有正包络的原磁源，读数达到宽窗四点自身的精度。系数 $f,g,k$ 均允许变号。

### 加一枚或两枚真实幽灵自旋

给任一零场有限铁磁图以实参数 $s$ 增键，令 $A$ 是新增耦合的对称非负系数矩阵，对角为零。原矩阵精确满足
$$
 \frac{d}{ds}G_s^{-1}
       =-A+\tfrac12G_s^{-1}(A:D_s)G_s^{-1}\ \succeq\ -A .
$$
对 $A:D_s$ 的判断逐键使用 $D_s(e_i,e_j,y,y)\ge0$，其中 $y$ 是任意有号测试。这是对 Ding–Song–Sun 在有号场方向的协方差比较于零场作二阶微分；新增幽灵及其正键仍是一张零场铁磁图。无须 $A$ 作为矩阵半正定。[原磁矩阵关于实键的导数 (3)](positive-coupling-transport.md#有限图的四阶输运) · [末两槽的半正定性 (2)](../../critical-3d-ising-lorentzian/work/first-order-current-diagonal.md) · [Ding–Song–Sun 的协方差比较](https://arxiv.org/abs/2107.09243)

先加一枚原先独立、均匀的幽灵自旋，向各物理站以 $h_x\ge0$ 加键，直接积分上式。记 $m=E_h\sigma$。给定幽灵正负后物理均值为 $\pm m$，协方差均为 $C_h$。所以增广零场协方差的物理对角块为 $C_h+mm^\top$，交叉块为 $m$，幽灵方差为一。代入增广矩阵的精确逆，得到任意剂量的全矩阵序
$$
 \begin{pmatrix}
 C_h^{-1}-P&h-C_h^{-1}m\\
 h^\top-m^\top C_h^{-1}&m^\top C_h^{-1}m
 \end{pmatrix}\succeq0,\qquad C_h\preceq G\quad (h\ge0).             \tag{2}
$$
翻转全部自旋也容许 $h\le0$。此结论对任意图与任意有号输出成立。

给定有号 $h$，将其正负部分 $h_+,h_-$ 分别正接到两枚原先独立的幽灵。写 $C_+=C_{h_++h_-}$、$C_-=C_h$、$Z(a)=E_0 e^{X_a}$。两幽灵同号与异号的概率分别为 $p=Z(h_++h_-)/[Z(h_++h_-)+Z(h)]$ 和 $1-p$。条件磁化作为两枚符号的奇函数，准确属于这两枚符号的线性张成；两个条件协方差分别是 $C_+,C_-$。因此增广协方差关于两个幽灵的物理 Schur 补就是
$$
 \bar C=p C_++(1-p)C_-\ \preceq\ G.                                  \tag{3}
$$
右端由同一正边逆演化给出，其初末比较的物理对角块仍是 $P$。特别 $D_0=G-\bar C$ 与 $D_+=G-C_+$ 都介于零与 $G$ 的矩阵序之间。混号场保留严格恒等式 $(1-p)(G-C_-)=D_0-pD_+$。

### 用同一个宽窗支付两次截肢

原格展开中，逐站 Wick 偶矩减实际偶矩的每个系数都非负。因此对 $2n$ 枚各被 $b$ 支配的有号磁源，Wick 值与原矩之差的绝对值至多为同一差在 $2n$ 枚正源 $b$ 上的值。后一上盖在 $n\ge2$ 时至多 $\frac{n(n-1)}6(2n-1)!!d$。为验常数，在 Lee–Yang 乘积 $E e^{zX_b}=e^{a z^2}\prod_j(1+w_jz^2)$ 中有 $w_j\ge0$、$a+\sum_j w_j=EX_b^2/2$、$\sum_j w_j^2=D(b^4)/12$。逐因子将 $1+w_jz^2$ 换成 $e^{w_jz^2}$，其系数差至多为 $(w_j^2z^4/2)e^{w_jz^2}$。望远镜并取 $z^{2n}$ 系数即得。[原 Ising 场的各阶 Wick 上盖](bubble-four-point-bound.md#从原临界格点到场子列)

在 $h=tf$ 或 $h=|tf|$ 处，将至多两枚外槽 $X_g,X_k$ 留在 $e^{X_h}$ 的展开前，各分子及分母相较匹配的 Gaussian 都只差 $C e^{C(1+t^2)}d$。两个真实分母至少为一，两个 Gaussian 分母至多 $e^{t^2/2}$。故 $|g^\top(G-C_\pm)k|\le C e^{C(1+t^2)}d$，且 $1/(1-p)\le2e^{t^2/2}$。对任一 $0\preceq D_*\preceq G$ 有 $\|D_*g\|_P^2\le g^\top D_*g$。分别对 $D_0,D_+$ 使用，再用 (3) 的有号差分解，便得 $\|(G-C_{tf})g\|_P\le C e^{C(1+t^2)}\sqrt d$。沿 $t$ 对 $C_{tf}f$ 积分产生 (1) 的均值估计。

同一式 (3) 直接给 $C_h\preceq (1-p)^{-1}G$。为证全有号下盖，取 $Y=X_y$。零场对称及 Cauchy–Schwarz 给 $|E_hY|\le (EY^2)^{1/2}Z(2h)^{1/2}/Z(h)$，且 $Z(2h)\le e^{2t^2}$，使用正包络的偶矩。故 $E[Y^2\cosh X_h]=Z(h)(\operatorname{Var}_hY+(E_hY)^2)\le C e^{C(1+t^2)}E Y^2$。在 $h$ 的真实态中条件于整份自旋的未定整体正负 $\{\sigma,-\sigma\}$，只保留这枚符号的未释方差，即得
$$
 \operatorname{Var}_h Y\ge\frac{E[Y^2/\cosh X_h]}{Z(h)}
     \ge\frac{(E Y^2)^2}{Z(h)\,E[Y^2\cosh X_h]} .
$$
这给 (1) 末行。对 $C_h^{-1}(Gg-C_hg)$ 用该行的逆上盖即得第一行剩余的逆响应。第二行使用精确恒等式
$$
 G(C_h^{-1}-P)G=(G-C_h)+(G-C_h)C_h^{-1}(G-C_h).                     \tag{3a}
$$
第一项的两枚宽磁源已经以 $d$ 支付；第二项两端的全有号能量误差各为 $O(e^{C(1+t^2)}\sqrt d)$，中间的逆由 (1) 末行支付。这一步保留全部尖频的可约传播，并未把独立的每一条磁腿都限成平滑源。

## 两个分离磁势的非局部响应

假设三维原格处于正则平方边际，$q(r)=G(re_1)\asymp r^{-3/2}\ell(r)$，$\ell$ 正且慢变。取有非局部逆跳的原协方差切向，$u_R=\chi_R$、$h_R=u_R/R^3$。对两个分离、非负、非零的光滑紧势取 $v_R=\sqrt{h_R}\,v(\cdot/R)$、$w_R=\sqrt{h_R}\,w(\cdot/R)$。对任一真实、可有号的固定光滑宽窗磁源 $f_R=(R^3u_R)^{-1/2}f(\cdot/R)$，有
$$
 |\langle v_R,(C_{tf_R}^{-1}-P)w_R\rangle|
       \le C_{f,v,w}\,e^{C_{f,v,w}(1+t^2)} d_R.  \tag{4}
$$
确实，原逆核的空间尾和两次差分消去给
$$
 |P w_R(x)|\le C (R^3u_R)^{-1/2}(1+|x|/R)^{-3-\zeta},
 \qquad \|v_R\|_P\le C_v
$$
对某个固定 $\zeta>0$ 成立，$v_R$ 有同一磁源上盖。用一枚固定正平台源的所有 $R$ 格平移，按此可和包络覆盖 $|Pw_R|+|Pv_R|+|f_R|$。二点 Cauchy–Schwarz 和真实正四槽 Hölder 给总包络 $b$ 以 $\|b\|_G\le C$、$D(b^4)\le C d_R$。在 (1) 第二行同次缩放后取 $g=Pv_R$、$k=Pw_R$ 即得 (4)。有限支撑输入先作原自由耗尽；无限磁空间使用系数的 $G$ 范数完备化及其对偶。因 (1) 的矩阵序，两协方差给等价范数，逆响应是同一 Riesz 表示。也可先截两份磁源的可和外壳再由上述统一范数界撤去截断。[原格逆核及紧势的空间尾 (6)–(7)](../../critical-3d-ising-lorentzian/work/gradient-cubic-self-energy.md#全截肢原顶点的三对一区域) · [正源的四槽 Hölder 界 (3)](../../critical-3d-ising-lorentzian/work/first-order-current-diagonal.md)

沿任一 $d_R\to0$ 的这种记录，$|t_R|=o(\sqrt{\log(1/d_R)})$ 仍给 $o(1)$ 误差；亦可取 $|t_R|\le c\sqrt{\log(1/d_R)}$，其中固定 $c>0$ 足够小。若零场有 $\langle v_R,Pw_R\rangle\to\langle v,Lw\rangle<0$，那么上述整个实磁场段上保有同一分离逆响应。特别地，在指定剂量 $t_R$ 若原加场模型已使该读数改变至少 $\epsilon>0$，就有 $d_R\ge c_\epsilon e^{-C_\epsilon t_R^2}$。此检验直接改变真实 Gibbs 线性外场及截断协方差的逆；它不会把一座星的接触经 $P$ 串联形成的信号当成四宏观端的相互作用。在任何正对数幂边际，(4) 本身尚未给出哪个真实剂量能把此逆响应局域化。

## 真实自由胞位于两个方差读数的哪一侧

逆矩阵关于正键的序还直接比较了两张原零场图。将有限原宿主切成几枚两两没有直接原键的格域 $U_i$ 及其补，只去掉各域与补集之间的键。恢复这些实际正键，由上面的逆演化，末态 $P$ 加上已恢复的邻接耦合矩阵，大于等于原先完整分块图的逆。在 $U=\bigcup U_i$ 的主块上该邻接矩阵为零，故
$$
       \bigoplus_i G_{U_i}^{\rm free}\ \succeq\
                           [(P)_{U,U}]^{-1}.                          \tag{4a}
$$
右侧即用全宿主的全部 $U^c$ 微观自旋作最佳**线性**预测后的剩余协方差。单胞只需切掉其外连，测试可以一直延伸至胞内边缘。对有限 $U$ 的原无限态，可先在大盒的受支撑变分中只用 $U$ 内固定测试势，再耗尽；原磁谱能量的完备化给同一解读。

沿有非仿射逆协方差切核 $P_\infty=P_\infty(-\Delta)$ 的原尺度，取互为反射且相隔固定正宏距的两个相同立方 $D,\theta D$。令 $H_0$ 为 $P_\infty$ 在 $D$ 上限制到零延拓势的 Dirichlet 算子，$T(x,y)=J(x-\theta y)$ 为从属逆的跨面跳核。它半正定，且在两胞差集上有严格正的核。取固定非负非零、反射时同形的内部 $f$，$F$ 为原宽窗规范的真实胞磁化，写
$$
 g_-=\langle f,(H_0+T)^{-1}f\rangle,\quad
 g_1=\langle f,H_0^{-1}f\rangle,\quad
 g_+=\langle f,(H_0-T)^{-1}f\rangle .
$$
有同一几何和同一尺度上的严格夹界
$$
  \limsup_R E_{\rm orig}\operatorname{Var}(F\mid\sigma_{D_R^c})
       \ \le\ g_- \ <\ g_1\ <\ g_+\
       \le\ \liminf_R\operatorname{Var}_{D_R}^{\rm free} F .         \tag{4b}
$$
左侧来自真实 Gibbs 条件独立后的反号双胞读数。为证右侧，在 (4a) 用同号的两份 $f$。在右边的受支撑变分中用 $v+\theta v$，$v\in C_c^\infty(D)$，除以二后得到 $2\langle f,v\rangle-\langle v,(H_0-T)v\rangle$。原格上平滑势的逆能量收敛；先固定 $v$ 再取上确界，给出 $g_+$。有界双胞的 Dirichlet 算子有严格正下界，故同号、反号的逆均存在。严格性由 $\langle H_0^{-1}f,T H_0^{-1}f\rangle>0$ 与预解恒等式，或对 $H_0-sT$ 从 $s=0$ 积分得到。[真实两胞的反号上盖、算子和受支撑变分 (2)–(4)](local-magnetic-equation.md#每个胞的最佳线性外部读数都少一份方差)

特别，在这种切向的孤立自由胞中，原方差超过把同一连续跳过程出胞杀死后所得的方差至少 $g_+-g_1$。若先将 Brown 运动在胞缘杀死再从属，正测试的方差也至多 $g_1$：同一 Brown 路与从属时钟下，前者监视所有 Brown 时间，后者只在从属时钟访问的时刻检验是否出胞；也可对正函数比较两种被杀半群后积分。因此这两种 Dirichlet 候选都不能给出物理自由胞的协方差。原真实外部边界从自由胞方差所移走的量在退火平均中至少为 $g_+-g_->0$。这个差只用原最近邻割边与逆协方差的非局部性，没有假设某张自由面的临界指数。

## 自由半空间中超过原全格的一族真实磁涨落

设方差归一的原全格协方差在所取列上有 $C(x,y)=c|x-y|^{-3/2}$ 的 Riesz 切核，且非零横动量带上有相应的层谱收敛。例如可用轴向 $q(R)=R^{-3/2}\ell(R)$、$\ell$ 正且慢变的原格层谱定理。令 $A=\{x_3>0\}$、$\Pi=\{x_3=0\}$，$\theta$ 关于 $\Pi$ 反射。存在一个固定的实有号磁窗 $F$，支撑在距平面正的两段深度内，横向 Schwartz，使其格采样的归一磁化 $F_R$ 满足
$$
 \liminf_R\left[\operatorname{Var}^{\rm free}_{A}F_R
                     -\operatorname{Var}_{\rm full}F_R\right]
          \ \ge\ C(F,\theta F)>0,\qquad C(F,\sigma_\Pi)=0.           \tag{4c}
$$
最后的零表示对平面上所有连续磁测试的协方差均为零。若只要一个固定正的方差差，可以将 $F$ 截成紧支撑；迹的相关此时可任意小。这个读数由隔离自由半格自身的零场线性磁化实现。

事实上只切断 $\Pi$ 与两半格之间的原键。取大平移环面作横截面、法向两端取对称自由边界，两半没有相连的原键。在 (4a) 对 $F+\theta F$ 使用实际最佳线性面预测，得到
$$
 \operatorname{Var}_{A}^{\rm free}F
 \ \ge\ \operatorname{Var}_{\rm full}F+\operatorname{Cov}_{\rm full}(F,\theta F)
          -2\,\|\Pi^{\rm full,lin}_\Pi F\|_2^2 .                     \tag{4d}
$$
该式对真实无限全格和孤立自由半格也成立。固定格尺度和有限支撑的 $F$，先从两个自由半格与平面自身的独立乘积态起步，只在有限的对称面片上恢复两侧接往平面的原键。取包含全部已改键端及磁测试的有限协方差主矩阵，逆演化仍然精确，因为每枚已动键的两端均已列入。其 Schur 补给 (4d)，暂在当前面片的平面自旋上预测。依次恢复全部边，有限站的二点由铁磁比较和临界唯一性趋于原全格二点。任一固定面站或格窗到整个平面的二点行，都在 $\ell^2(\Pi)$ 中强收敛，因为绝对值受全格正行上盖，而 $\sum_{y\in\Pi}G(x-y)^2<\infty$。最优面预测的系数在 $\ell^2$ 中一致有界：对任意只支撑在面上的有号系数 $a$，按二分格分别条件于另一色可得 $\operatorname{Var}X_a\ge c_\beta\|a\|_2^2$，此处所有站度数及键权一致有界。将系数零延拓至整面，取弱极限。对每个有限支撑面系数 $b$ 用 $G_L(a,a)\ge2G_L(a,b)-G_L(b,b)$，再对 $b$ 取上确界，就得到能量的下半连续。这个上确界是实际面谱的二次型：面谱密度在 $L^2$ 中且有正下界，可先以三角多项式测试，再由有限加权谱测度的稠密性识别。结合到 $F$ 的强收敛行，得到最优投影能量的上半连续，从而 (4d) 保持。最后按原正磁包络作 $L^2$ 截尾，可容许横向 Schwartz 测试。

更具体地，记 $\Gamma_R(k,n)$ 为原格两个高度距 $n$ 的层磁化在横 Fourier 纤维的谱。平面每个 $k$ 只有一个自旋轨道，故投影能量在该纤维为磁窗到平面的协方差模方除以 $\Gamma_R(k,0)$。对 $k=\kappa/R$，$\Gamma_R(k,\lfloor tR\rfloor)/(R^2 q(R))$ 在固定的非零紧横动量带收敛到
$$
 \Gamma_\kappa(t)=\int_{|\kappa|}^{\infty} e^{-|t|E}\,\nu_\kappa(dE).
$$
常数可随所选磁单位统一吸收进 $\nu_\kappa$。该正测度在 $E>|\kappa|$ 有正密度且 $\Gamma_\kappa(0)$ 有限。原比值上盖及时间频率尾的可积性在紧带统一，故磁窗与平面线性投影均可按此式积分。[非零横动量的真实层谱及二维磁单位](../../critical-3d-ising-lorentzian/work/magnetic-layer-first-return.md#宏观距离处的密度)

取固定非负非零光滑小脉冲 $\varphi$，在 $0<a_1<a_2$ 深度作两个不交平移 $\varphi_i(t)=\varphi(t-a_i)$，支撑均在 $t>0$。记 $l_i(\kappa)=\int\varphi_i(t)\Gamma_\kappa(t)\,dt$。取非零、实且偶的 $\psi\in C_c^\infty(\mathbb R^2\setminus\{0\})$ 作为横向 Fourier 权，规定
$$
 \widehat F(\kappa,t)=\psi(\kappa)
        [l_2(\kappa)\varphi_1(t)-l_1(\kappa)\varphi_2(t)].
$$
其面磁势逐 $\kappa$ 为零。另一方面它的跨面协方差为
$$
 \int |\psi(\kappa)|^2\int
    |l_2(\kappa)e^{-a_1 E}-l_1(\kappa)e^{-a_2 E}|^2
     |\mathcal L\varphi(E)|^2\,\nu_\kappa(dE)\,\frac{d\kappa}{(2\pi)^2}>0 .
$$
两个不同深度的指数在正长度能带上线性无关。可在格横频区直接取上述带限 Fourier 权的逆变换，等价于对横向 Schwartz 窗格采样；充分大 $R$ 时没有频带重叠。用 (4d) 即得 (4c)。横向紧截的误差在自由与原态 $L^2$ 均可用原态的正磁包络一致支付。取任意预定的 $m+1$ 枚不同深度脉冲，在一个小横动量带上平滑选取 $m$ 个与面势向量垂直的独立组合，同一严格 Gram 下盖给 $m$ 个固定真实模式；下界常数可依 $m$。

若所有原磁场切向高斯，这些自由半格线性读数的任一协方差聚点仍是高斯的。自由图自身的混合 Wick 缺口可用其正包络的四点支付；该负四点又由原全格相同正包络上盖，趋于零。对有限个窗的正负组合使用同一包络即可。在全格高斯切向里，带限 $F$ 与整张平面磁迹的高斯 $\sigma$ 代数独立。因此只依这份连续面磁迹的任意固定可积再加权都保留 $F$ 的原分布，不能产生 (4c) 中实际自由半格所增大的方差。这里排除的是整张连续面磁迹的边界作用；原界面上随格距细化的额外信息仍可改变这些零场宏观磁模式。

## 一个固定面片内、不同深度的方差差

以下取实际切核 $C$ 正比于 $(-\Delta)^{-3/4}$ 的 Green 核，并采用 (4c) 的非零横频带层谱收敛。只知 $q(r)\asymp r^{-3/2}\ell(r)$ 时，若尚未识别出这个精确切核，以下展开与统一本征值结论须另外核实。尺度的量词是先定有限个深度，后取 $R\to\infty$。全部深度可在同一个固定宏观横窗和同一道趋近平面的领内选取。

取固定非零实横窗 $\psi\in C_c^\infty(\mathbb R^2)$，并取实 $\varphi\in C_c^\infty((1,2))$、$\int\varphi=0$、$\varphi\ne0$。在半格放置下列原线性磁窗：
$$
 F_a(x_\parallel,t)=\psi(x_\parallel)\,\Phi_a(t),\qquad
 \Phi_a(t)=a^{-5/4}\varphi(t/a),\qquad a_j=a_*L^{-j},\quad j\ge1.
$$
存在固定 $L>2$、$a_*>0$ 与 $c,C>0$。对每个固定 $m$，记 $\Lambda_m$ 为前 $m$ 个窗的全格切核 Gram，$\Lambda_{m,R}^{\rm free}$ 为相同格采样在孤立零场自由半格的 Gram。则
$$
 cI_m\preceq\Lambda_m\preceq CI_m,\qquad
 \liminf_{R\to\infty}\lambda_{\min}
                 (\Lambda_{m,R}^{\rm free}-\Lambda_m)\ \ge c .        \tag{4e}
$$
常数与 $m$ 无关；对达到给定格上误差所需的 $R$ 没有宣称统一于 $m$。

为证，横频 $\kappa\ne0$ 上有
$$
 \Gamma_\kappa(t)=c_0\int_{\mathbb R}
       e^{i\omega t}(\omega^2+|\kappa|^2)^{-3/4}\,d\omega,\qquad
 \Gamma_\kappa(0)=c_1|\kappa|^{-1/2}.
$$
用 $|\omega|^{-3/2}$ 计算 $\Gamma_\kappa(0)-\Gamma_\kappa(t)$ 的首项，得 $c_2|t|^{1/2}$，$c_2>0$ 与 $\kappa$ 无关。其余在固定非零紧横带为 $O(t^2)$，因为两谱之差乘 $\omega^2$ 后可积。所有 $\kappa$ 上都有 $|\Gamma_\kappa(0)-\Gamma_\kappa(t)|\le C|t|^{1/2}$。将 Laplace 参数引入原谱再积分 $\omega$，所得正核正比于 $\int_0^\infty u^{-3/4}e^{-|\kappa|^2u-t^2/(4u)}du$，故还对所有 $\kappa\ne0$ 统一有 $|\Gamma_\kappa'(t)|\le C |t|^{-1/2}$。

据此 $a\downarrow0$ 时，$C(F_a,F_a)$ 和 $C(F_a,\theta F_a)$ 分别趋于两个严格正常数。除去共同正因子 $\|\psi\|_2^2$ 后它们是
$$
 -c_2\iint\varphi(u)\varphi(v)|u-v|^{1/2}\,du\,dv,\qquad
 -c_2\iint\varphi(u)\varphi(v)(u+v)^{1/2}\,du\,dv .
$$
前者由 $|\omega|^{-3/2}|\widehat\varphi(\omega)|^2$ 的正积分给出，后者由 $|\mathcal L\varphi(E)|^2 E^{-3/2}$ 的正积分给出；常数项由零均值消掉。全横频积分用上述统一 $1/2$ 次上盖及 $|\widehat\psi|^2$ 作主控。若 $a\le b/4$，两层相距 $\asymp b$，用小层的零均值及 $|\Gamma_\kappa'|\le C b^{-1/2}$，其同侧、跨面两个非对角矩都至多 $C(a/b)^{3/4}$。选取 $L$ 足够大，可以让整个几何序列在任一有限段内的非对角行和小于各自正常数对角的一半。

最后，每个未校正窗的面投影能量至多
$$
 C a^{1/2}\int_{\mathbb R^2}|\widehat\psi(\kappa)|^2|\kappa|^{1/2}\,d\kappa .
$$
这是因为 $\left|\int\Phi_a(t)\Gamma_\kappa(t)dt\right|\le C a^{1/4}$，再除以实际的 $\Gamma_\kappa(0)$。整个面投影 Gram 的算子范数至多为其迹，故所有深度合用的费用至多 $C\sum_j a_j^{1/2}$。选小 $a_*$，在 (4d) 中可从跨面 Gram 的统一正下盖中支付两倍这笔费用。对固定 $m$，带限情形的格上面投影收敛已用于 (4c)；紧横窗也可先把其横频截在离零的紧带，误差在全格磁 $L^2$ 范数中趋零，面投影为这一范数中的收缩。具体地，固定磁窗的全格格谱测度趋到上述可积 Riesz 测度，靠近零横频平面的质量因极限无该平面原子而可压小；高频尾由光滑测试和格谱的多项式上盖消去。因此紧横窗的 (4d) 同样给 (4e)。

若要求每个窗在切核中与整张宏观面迹严格正交，可改取横 Fourier 支撑在离零紧带的 $\psi$。在该带按 (4c) 减去一枚固定深度的正法向脉冲，其按 $\kappa$ 选择的系数至多 $C a^{1/4}$。例如取固定脉冲置于 $(3,4)$，到面谱势在该紧带统一为正。各项校正本身在原磁范数中的平方和至多 $C\sum_j a_j^{1/2}$，因而由 Cauchy–Schwarz 及已有的统一 Gram 上盖，全部校正对同侧和跨面 Gram 的算子误差可随 $a_*$ 变小。仍可保留 (4e) 的正常数。这个精确迹零版本在整张水平面上有 Schwartz 尾；前述紧横窗版本只需支付整列可和的迹能量。

若所有原磁切向为高斯，则在上述可数窗的任一共同极限上，自由与原态的场律互相奇异。自由的任意固定组读数也为联合高斯，用 (4c) 后相同的正包络论证即可。对前 $m$ 个读数取
$$
                   T_m=m^{-1} F^\top\Lambda_m^{-1}F .
$$
在原极限里 $m T_m$ 是 $m$ 自由度的 $\chi^2$。在任一自由极限里，其律是 $m$ 枚独立标准正态平方的加权和，所有权至少 $1+c/C$，由 (4e) 及 $\Lambda_m\preceq CI$。故取两阈中间的一刀，两侧错误概率都至多 $C'e^{-c'm}$；Borel–Cantelli 给一件在两律下概率分别为零及一的事件。该事件在紧横窗版本中只读取一枚固定横向面片、深度从正侧积聚于墙的实际**宏观线性磁化**。每次先取有限 $m$ 传入格极限，也可选足够慢的 $m(R)\to\infty$。此结论在任一离墙有固定正距离的领内没有作同样的奇异性断言。

这份差还可按真正的一层微观面报告计价。在含所用固定窗的有限盒上，从全图切开半盒的外接键，给定半盒内沿切口的一层自旋后，两图内部磁窗的条件律相同。故数据处理给“自由面边际相对于重接后的原面边际”的相对熵至少是这些磁窗读数的相对熵。对每个固定 $m$ 先充分大地自由耗尽宿主，再取尺度；将 $T_m$ 的阈值测试代入二元相对熵即有 $\liminf D_{\rm KL}\ge c' m-O(1)$。这里每个宏观层使用同一横窗，面积没有随 $m$ 增长。在没有给出微观面报告的相应统一熵上盖前，它仍可支付这笔随法向分辨率增长的费用。

## 只用双侧振幅的有限格试验

上节精确的高斯面迹与 Riesz 磁核有关。若只问两个真实零场样本能否凭同一横窗内的磁化区分，可以在原格重新确定各深度的单位，无需精确识别切核。现仅设 $q(s)\asymp s^{-3/2}\ell(s)$，$\ell>0$ 慢变。写 $K_s=u_s/s\asymp s^{1/2}\ell(s)$。取非零实 $\psi\in C_c^\infty(\mathbb R^2)$ 并以 $R^{-1}\psi(y/R)$ 在水平格赋权。对整数 $s$ 在 $[s,1.1s]$ 取一份概率权 $p_s$，其最大站权至多 $C/s$，令 $\mu_s(n)=p_s(n)-p_s(n-s)$。实际线性读数为
$$
 Z_s=K_s^{-1/2}\sum_{y\in\mathbb Z^2,n>0}
                R^{-1}\psi(y/R)\,\mu_s(n)\,\sigma_{(y,n)} .
$$
选足够大的固定 $L$ 和足够小的固定 $a_*>0$。取 $s_j=\lfloor a_*R L^{-j}\rfloor$，$1\le j\le m$，且 $s_m\ge s_0$，$s_0$ 为充分大的固定模型常数。记真实全格和自由半格中这些读数的协方差为 $B,D_f$，则存在常数 $c,C>0$，对全部这样的尺度统一有
$$
                  c I_m\preceq B\preceq C I_m,\qquad
                  D_f\ \succeq\ B+c I_m .                            \tag{4f}
$$
这里 $D_f$ 表示本段的自由协方差矩阵。归一时每层都使用自己的 $K_s$，允许 $K_s/s^{1/2}$ 在不同深度间相差无界倍数。

确证 (4f) 时，令 $\Gamma_k(n)=\int e^{in\omega}\widehat G(k,\omega)d\omega/(2\pi)$，$\delta_k(s)=\Gamma_k(0)-\Gamma_k(s)$。原格硬谱锥给任意 $|\xi|\asymp1/b$ 上 $\widehat G(\xi)\asymp u_b$。在 $c_0/R\le |k|\le C_0/R,\ 1\ll s\le c_1R$ 时，直接积分 $1-\cos(s\omega)$ 得 $\delta_k(s)\asymp K_s$；其上盖 $\delta_k(s)\le C K_s$ 对任意非零 $k$ 仍成立。下盖只保留 $1/s\le\omega\le2/s$，上盖在内频使用 $1-\cos(s\omega)\le C s^2\omega^2$，在外频使用常数；以 $\widehat G(k,\omega)\lesssim u_{\max(1,\lfloor 1/|\omega|\rfloor)}$ 分壳，再用 Potter 界求和。相同积分还给小 $|k|$ 时 $\Gamma_k(0)\asymp K_{\lfloor1/|k|\rfloor}$。其余频率处有一致正下盖，来自有限能量及二分格单站条件方差下界。[原磁谱在各方向壳上的上下界](../../critical-3d-ising-lorentzian/work/invariant-thermal-two-pair.md)

原格正转移有 $\Gamma_k(n)=\int e^{-|n|E}\,\nu_k(dE)$。选固定大 $D$，在 $\delta_k(s)$ 的积分中，$E<1/(Ds)$ 的贡献至多 $C\delta_k(Ds)/D$，$E>D/s$ 的贡献至多 $C\delta_k(\lfloor s/D\rfloor)$。由于 $K_s$ 有 $1/2$ 的正则幂包络，两项分别至多 $C_\epsilon D^{-1/2+\epsilon}K_s$。取够小 $a_*$、够大 $s_0$ 以容纳这些整数尺度。故在上述真实横带
$$
                  \nu_k([1/(Ds),D/s])\ \ge c K_s .
$$
$\mu_s$ 的离散 Laplace 变换为 $(1-e^{-sE})\sum_n p_s(n)e^{-nE}$，在该带内有正常数下盖。因此跨面的每个归一对角项至少为 $c$；紧横窗的 Fourier 质量在某个固定非零放缩横带 $(c_0,C_0)$ 内有固定正份额，格采样时仍成立。同侧归一对角上盖由零均值与 $\delta_k(3s)\le C K_s$ 得到，下盖亦可用反射 Cauchy–Schwarz。若 $s\le t/8$，两种跨层取向的时间间距均至少是 $ct$。在小层的两次平移差中使用 $e^{-ctE}(1-e^{-sE})\le C(s/t)(1-e^{-tE})$；归一后任一非对角至多为 $C(s/t)\sqrt{K_t/K_s}\le C_\epsilon(s/t)^{3/4-\epsilon}$，统一于横动量。

面迹投影的单层费用至多 $C K_s/\Gamma_k(0)$，使用 $\left|\sum\mu_s(n)\Gamma_k(n)\right|\le C K_s$。由 Potter 界，在整个横频区
$1/\Gamma_k(0)\le C_\epsilon K_R^{-1}(1+R|k|)^{1/2+\epsilon}$。格采样 $\psi$ 的 Fourier 权因光滑性可支付该多项式，所以积分后每层至多 $C K_s/K_R$。所有 $s_j$ 的合计至多 $C_\epsilon a_*^{1/2-\epsilon}$，可与层数无关地压小。用 (4d) 及两张实际 Gram 的非对角行和上盖，即得 (4f)。只有要求严格迹零的上一节使用了非零紧横频支撑。

令 $d_R$ 取覆盖这些实际磁窗的一枚固定正宽窗的原四点缺口。存在 $c_2,c_3,C'>0$，当 $d_R$ 足够小且
$$
             1\ll m\le c_2\min\{\log R,\sqrt{\log(1/d_R)}\},
$$
仅由一份样本的 $m$ 个 $Z_{s_j}$ 就能区分原全格和原自由半格，使两种错误概率各至多 $C'e^{-c_3m}$。特别是这 $m$ 个磁化的两份真实联合律有
$$
 D_{\rm KL}\big(\mathcal L_{\rm free}(Z_{s_1},\ldots,Z_{s_m})
              \,\|\,\mathcal L_{\rm full}(Z_{s_1},\ldots,Z_{s_m})\big)
                             \ge c m-O(1).                           \tag{4g}
$$
一枚固定紧横窗足够，所付四点取在同一原观测半径。反泡下盖及慢变包络给 $d_R\ge R^{-o(1)}$，故沿 $d_R\to0$ 可取 $m=\lfloor c_2\sqrt{\log(1/d_R)}\rfloor$。

具体以 $T=m^{-1}Z^\top D_f^{-1}Z$ 作读数。其两个**实际**均值分别为一及至多 $\gamma<1$，由 (4f) 给 $B\preceq\gamma D_f$；且 $\|D_f^{-1}\|\le C$。取上述两个均值各自对应的匹配 Gaussian 向量。在 Gaussian 中 $T$ 是 $m$ 枚独立标准正态平方的非负加权和，每个权至多 $1/m$。其中心 $2k$ 次矩的 $1/(2k)$ 次根至多 $C(\sqrt{k/m}+k/m)$，由逐项的 $\chi^2$ 指数矩再作尾积分即可。

回到两种真实图，各个 $Z_{s_j}$ 的系数绝对值至多为原正宽窗系数的 $M=C(R/s_m)\sqrt{K_R/K_{s_m}}\le e^{C' m}$ 倍。将 $(T-ET)^{2k}$ 按 $T^q$ 展开；其中 $q$ 次项的系数绝对和至多 $\binom{2k}{q}(C\sqrt m)^q$，因为 $\sum_{ij}|(D_f^{-1})_{ij}|\le C m^{3/2}$。每个 $2q$ 点矩与该图自身 Wick 值的差，由 (1) 证明中的正包络望远镜、自由图的四点增键比较及其正窗原二点行和上盖，共计至多 $C q^2(2q-1)!!(C M)^{2q}d_R$；$q=0,1$ 时差为零。因此 $k\le c'm$ 时整个中心矩的误差至多 $d_R\exp(C''m^2)$。选 $k=\lfloor c'm\rfloor$，先令 $c'$ 小到支付阈值 $(1-\gamma)/2$，再令 $c_2$ 小到支付真实误差。Markov 给所称双侧指数错率，再将这项二元检验代入相对熵便得 (4g)。这也在原格给出代价：若这组实读数的相对熵被某个与 $R$ 无关的量上盖，则该正则历程上 $d_R$ 不能趋零。目前真实自由面与完整面的边缘信息仍没有这样的统一上盖。

## 局部得分可消去的部分与原图中的胞余量

取有限胞 $K$，对任何 $K$ 内的函数 $U$ 置 $T_K=U-E[U\mid\sigma_{K^c}]$。由原最近邻 Gibbs 性，它支撑在 $K$ 及其一层外邻点。令 $S_x=\sigma_x-E[\sigma_x\mid\sigma_{\ne x}]$、$\nu_x=E S_x\sigma_x=E[\operatorname{Var}(\sigma_x\mid\sigma_{\ne x})]>0$。写 $b_x=E[T_K\sigma_x]$，它只支撑在 $K$。则
$$
       T_K^0=T_K-\sum_{x\in K}(b_x/\nu_x) S_x
$$
仍是原 $K$ 的局部条件创新，并与**所有**格站线性磁化正交。对隔开至少两格的两胞，原 $T_K,T_J$ 内积为零；去掉全磁线性投影后的内积准确等于 $-b_K^\top P b_J$。以 $T_K^0,T_J^0$ 代替则为零。这项有限图恒等式适用于任意次数的 $U$。因此单站或有限胞的局部得分在去除线性磁传播后直接显示的分数逆核，允许被局部接触完全支付。[三次得分的原自能与局部重参数化 (3d)、(8)](../../critical-3d-ising-lorentzian/work/gradient-cubic-self-energy.md)

非仿射逆核另强迫 $N$ 个分离胞有定量方差余项。沿已有的选列，记胞 $i$ 的实际磁化为 $F_i$、$S$ 为所有胞的外域、$Y_i=F_i-\Pi_S F_i$、$M_i=E[F_i\mid\sigma_S]-\Pi_SF_i$。已有 $\operatorname{Gram}(M)\succeq cI_N$ 且 $\operatorname{Gram}(Y)\preceq CI_N$。取任意 $k$ 份 $S$ 支撑的正磁窗 $X_j$，各 $EX_j^2=1$、$d_j=-\kappa_4(X_j)$，令 $Z_j=X_j^3-3X_j$。在原有限图有
$$
 \|\Pi_{\rm spin} Z_j\|_2^2\le3d_j,\qquad
        \sum_i |E[M_i Z_j]|^2\le C d_j.                              \tag{5}
$$
首项直接用 $|D(X_j,X_j,X_j,Y)|^2\le3d_j EY^2$。因为 $Z_j$ 由外域决定，$E[M_iZ_j]=E[Y_iZ_j]$，而 $Y_i$ 均在全格线性磁子空间。Bessel 上盖由 $\operatorname{Gram}(Y)\preceq CI_N$ 得到，常数可与胞数无关。[多胞的原非线性剩余及协方差算子 (1)、(5a)](local-magnetic-equation.md#每个胞的最佳线性外部读数都少一份方差)

在已投影全部 $S$ 线性自旋后，置 $L=\operatorname{Gram}((I-\Pi_S)Z_j)$，$B_{ij}=E[M_i Z_j]$。新增这些实际三次报告所解释的总方差精确为 $\operatorname{tr}(B L^\dagger B^\top)$。若 $L$ 在其像上的最小本征值为 $\lambda>0$，(5) 将其上盖为 $C\lambda^{-1}\sum_j d_j$。因此解释 $c'N$ 份剩余且 $d_j\le\epsilon$ 的报告，须有 $k\ge c''\lambda N/\epsilon$；当 $\lambda$ 很小时，可对给定谱阈值的子空间单独使用同式。这强化了只数秩的 $k\ge cN$。对非共线的不同三窗乘积及其 Wick 扣除，可由有限多个正窗的和极化。

对每个固定 $m\ge1$ 还有 $\|\Pi_{\rm spin}H_{2m+1}(X_j)\|_2\le C_m\sqrt{d_j}(1+|\log d_j|)^{4m+2}$，其中 $H_n$ 为概率论 Hermite 多项式。对任一单位有号磁化 $Y$，(1) 的均值项与上述标量分母比较使 $E[Y e^{tX_j}]-tE[YX_j]e^{t^2/2}$ 在实段 $[-1/4,1/4]$ 一致至多 $C\sqrt{d_j}$，在单位复盘又有一致常数上盖。其原点 Taylor 多项式取次数 $k=\lceil3\log(2/d_j)\rceil$，在该实段误差至多 $C4^{-k}$。Markov 多项式不等式对原点 $n$ 次导数给 $(Ck^2)^n$ 的上盖，$n\le k$。取各阶并组成 Hermite 多项式即证；三次直接用 (5) 可去掉全部对数。实际上 $H_n/\sqrt{n!}$ 的系数绝对和至多 $2^n\sqrt{n!}$，故当 $d_j\to0$，所有奇数 $3\le n\le c\log(2/d_j)/\log\log(4/d_j)$ 的正规化投影也一致趋零，$c>0$ 为足够小的固定常数。这个定量容许随四点缺口增长的次数；具有任意精细编码的外域报告仍可携带额外信息。

## 整个真实单点热浴均值空间

在原三维最近邻格置 $m_x=E[\sigma_x\mid\sigma_{\ne x}]=\tanh(\beta_c\sum_{z\sim x}\sigma_z)$，$S_x=\sigma_x-m_x$。允许有号系数且只要求 $E Y^2\le1$，令 $Y=\sum_x(a_x\sigma_x+b_x m_x)$。在全格上有
$$
 \|b\|_{\ell^2}\le C_\beta\|Y\|_2,\qquad
 c_\beta I\preceq C_S-\nu^2P\preceq C_\beta I,\qquad
 C_S(x,y)=E S_x S_y,\quad \nu=E S_x\sigma_x.                        \tag{6}
$$
$C_S$ 只在格距至多一处有支撑。为证，给定偶子格自旋，奇子格条件独立且每站方差至少 $\operatorname{sech}^2(6\beta_c)$。对于每个偶心 $x$ 选其六个奇邻站中的五个。这五个中心化自旋的乘积是条件正交基的一项；它只出现在该心 $m_x$ 的展开中，系数为
$$
 c_5=\frac{\tanh^5(2\beta_c)}
    {2(1+\tanh^2(2\beta_c))(1+3\tanh^2(2\beta_c))}>0.
$$
因为任意另一中心与 $x$ 共用至多两邻站，而六邻条件函数的原 Walsh 展开最高次为五，改成条件中心化变量时该项系数原样保留。于是条件方差至少 $c\sum_{x\text{ 偶}}b_x^2$。互换奇偶证明第一式。$E[S_x\sigma_y]=\nu\delta_{xy}$；对线性磁系数取最优预测，再用 $C_S$ 的有限作用范围即可得到第二式。该证明先对有限支撑系数实施，然后取闭包。[原六邻条件函数的五次系数](../../critical-3d-ising-lorentzian/work/gradient-cubic-self-energy.md#全部单点三次条件式)

设 $E X_f^2\le1$ 且有同 (1) 的正包络。对任意实 $z$ 有
$$
 |E[Y e^{zX_f}]-zE[YX_f]e^{z^2 E X_f^2/2}|
 \le C_\beta e^{C_\beta(1+|z|^2)}
            (\sqrt d+\|f\|_{\ell^2})\,\|Y\|_2 .                  \tag{7}
$$
事实上 $Y=\sum(a_x+b_x)\sigma_x-\sum b_xS_x$，第一项的 $L^2$ 范数由 (6) 上盖，故可用 (1) 的均值估计及前述标量分母比较。写 $X^{(x)}=X_f-f_x\sigma_x$。给定中心外自旋，
$$
 E[S_x e^{zX_f}]=E[(1-m_x^2)e^{zX^{(x)}}]\sinh(z f_x),
        \qquad E[S_x X_f]=\nu f_x .
$$
各 $|f_x|\le1$ 由正包络归一化；$X^{(x)}$ 的正负两部分分别有有界磁方差，故用高斯偶矩上盖并对 $b_x f_x$ 作 Cauchy–Schwarz 即得 (7)。若热浴测试均在 $f$ 的支撑外，这项格点费用等于零；标准正体窗的 $\|f\|_{\ell^2}=O(u_R^{-1/2})$。因此去磁化后的真热浴均值谱有 (6) 的微观正背景，而它在一枚宏观窗施加有限实磁场后的额外响应受 (7) 约束。要由这份谱反推零场分数项，仍须控制其去局部背景后的动量变化。
