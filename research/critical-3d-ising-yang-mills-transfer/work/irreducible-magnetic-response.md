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
