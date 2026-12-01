# 两层普通磁脉冲与反足梯度的可见秩

在时间周长 $2n$、自由横截面 $\Gamma$ 的原铁磁 Ising 膜 $C$，记 $X=F^+$ 为第一个切口 $s\to t$ 的全部梯度。另一枚反足切口的相反梯度 $Y=-F^-$ 是 $X$ 的镜像。$\Theta$ 取这道时间反射，包括当切口次序倒转时相应的梯度变号。令
$$
 J=\log\frac{E_C e^{\beta X\cdot Y}}
                 {E_{\rm ind}e^{\beta X\cdot Y}} .
$$
分母的 $X,Y$ 来自两次独立的完整 $C$ 实验，单边分布与分子相同。已由共用 Gaussian Fourier 相位的正秩一时键分解得到 $J\ge\log P_\Gamma(2n)$，$P_\Gamma(k)=\operatorname{Tr}e^{-kH_\Gamma}$。对应的同协方差 Gaussian 实验满足 $0\le J_{\rm G}\le C_\beta|\Gamma|q(n)/n^2$ 于正则 $q=r^{-p}\ell$、$p>1$。[原零场两相同边际的母函数下界](gradient-film-weak-precision.md#原零场同一覆盖边际的反足梯度母函数下界)

## 两枚逐站强度有界的实磁脉冲

存在两个预先可由原有限图选择的确定空间场表 $u,v$，每个站的取值分别在固定三元集和二元集中，使
$$
 \begin{split}
 L&=\sum_{x\in\Gamma}[(v_x-u_x)s_x+(v_x+u_x)t_x],\\
 \log E_C e^{L+\Theta L}-2\log E_C e^L
       &\ \ge J\ \ge\log P_\Gamma(2n).                               \tag{1}
 \end{split}
$$
因此只需正时侧两枚普通线性磁源及其镜像。具体的空间权可依赖 $n,\Gamma$；每个位置的强度上界只依赖 $\beta$。若 $\mathcal F(a,b)=\log E_C e^{aL+b\Theta L}$，(1) 左边正是
$$
          \int_0^1\!\int_0^1 \partial_a\partial_b\mathcal F(a,b)
                        \,da\,db
        = \int_0^1\!\int_0^1
            \operatorname{Cov}_{C,aL+b\Theta L}(L,\Theta L)\,da\,db .
                                                                    \tag{2}
$$
至少一组强度的实际两磁 Hessian 不小于 $\log P_\Gamma(2n)$。对这组确定的 $L$，它的 Gaussian 对照 Hessian 在全部强度等于零场交叉协方差 $\operatorname{Cov}_C(L,\Theta L)$；(1) 单独尚未上盖这项。

为构造场表，令 $c=e^{2\beta}$，选三值对称 $u_x\in\{0,\pm a_\beta\}$，要求
$$
 \cosh(2a_\beta)=\frac{c^3+c^2+c+1}{2}-1,\qquad
       \Pr(|u_x|=a_\beta)=\frac{c-1}{\cosh(2a_\beta)-1} .
$$
右侧为 $[0,1]$ 的概率。由 $\cosh(4a)-1=2(\cosh(2a)-1)(\cosh(2a)+1)$ 得 $E e^{u_x k}=e^{\beta k^2/2}$ 于 $k=0,\pm2,\pm4$。另令 $v_x=\pm b_\beta$ 等概率，$\cosh(2b_\beta)=c$，给 $k=0,\pm2$ 的相同矩。所有站点独立。设 $f=t-s$，以 Ising 自旋的平方为一，有
$$
      e^{-\beta f^2/2}=e^{-2\beta}E_v e^{v(s+t)},\qquad
      e^{\beta f g}=E_u[e^{u f-\beta f^2/2}e^{u g-\beta g^2/2}].
$$
对全部横点相乘，令 $A_{u,v}=e^L$，$\overline A_u=E_v A_{u,v}$。于是原核在两侧恰为 $e^{-4\beta|\Gamma|}E_u[\overline A_u\,\Theta\overline A_u]$，分母则换成均值平方。对固定 $u$，反射半范数 $\|A\|_\Theta^2=E_C[A\Theta A]$ 满足三角不等式。如果每一个普通场表的比值 $\|A_{u,v}\|_\Theta^2/(E_C A_{u,v})^2$ 至多 $B$，则 $\|\overline A_u\|_\Theta\le\sqrt B E_C\overline A_u$，对 $u$ 平均给 $e^J\le B$。取有限表中的最大值即得 (1)。场表在反射两侧相同。$v(s+t)$ 是这里由正实数展开产生的同号磁分量，因而未将 (1) 的全部来源认作时间梯度。

## 任意有限秩线性梯度耦合在完整端点的上盖

$P$ 为横向 Euclidean 空间的任意秩 $k$ 正交投影。可随 $n,\Gamma$ 变化。将 $J$ 中的 $X,Y$ 同换为 $PX,PY$，所得 $J_P$ 满足
$$
                           0\le J_P\le C_\beta k .                   \tag{3}
$$
这是实际原膜的上界，允许每个方向集中于微观点或在全截面任意振荡。高斯 Riesz 反设下，欲保留 (1) 中热迹的固定份额，线性梯度方向数至少为 $c_\beta M^2\log M$。这个命题只限制捕获整个超面积份额所需的秩。

用到任意选出的 $k$ 个正交真实时间梯度方向的指数平方估计。将给定膜的全部时间键梯度组成向量 $F$，任取列正交阵 $U$、$U^\mathsf T U=I_k$。有
$$
                   E\exp[\beta\|U^\mathsf T F\|^2/2]\le C_\beta^k .
                                                                    \tag{4}
$$
单站时间核精确插入的范数与 Schatten Hölder 给
$$
 \log E e^{b\cdot F}\le\sum_i \eta(b_i),\qquad
      \eta(h)=\operatorname{arsinh}\frac{\sinh^2 h}{\sinh(2\beta)} .
$$
该有限热膜估计已由二阶实转移矩阵直接证明。[单时键精确范数与全梯度协方差](gradient-film-weak-precision.md#用相同覆盖边际检查完整的负耦合终点)

置 $\phi(h)=h^2/(2\beta)-\eta(h)$。对所有实数有
$$
             \phi(h)\ge c_\beta\operatorname{dist}
                                    (h,\{0,-2\beta,2\beta\})^2.       \tag{5}
$$
函数 $x\mapsto\log\sinh(e^x)$ 严格凸，其二阶导数在 $t=e^x$ 处等于 $t\coth t-t^2/\sinh^2t>0$。将 $2\beta$ 及 $h^2/(2\beta)$ 取几何平均，$h\ne0$ 时给 $\sinh^2h\le\sinh(2\beta)\sinh(h^2/(2\beta))$，等号恰为 $|h|=2\beta$。在非零等号点由严格正二阶导数及平滑严格单调的反双曲正弦得到二次正间隙。在零处其二次系数为 $1/(2\beta)-1/\sinh(2\beta)>0$，在无穷 $\eta(h)=O(1+|h|)$。再用紧性得 (5)。

对标准 $k$ 维 Gaussian 作 Hubbard 积分，并换变量 $y=\sqrt\beta z$，(4) 左边至多 $(2\pi\beta)^{-k/2}\int\exp[-\sum_i\phi((Uy)_i)]\,dy$。写 $U$ 的非零行是 $\sqrt{c_i}w_i^\mathsf T$，$\|w_i\|=1$，$\sum_i c_i w_iw_i^\mathsf T=I_k$。令 $f_i(s)=\exp[-\phi(\sqrt{c_i}s)/c_i]$。由 (5) 它被三个一维 Gaussian 平移之和上盖，故 $\int f_i\le C_\beta$，一致于 $c_i$。秩一几何 Brascamp–Lieb 给
$$
   \int_{\mathbb R^k}\prod_i f_i(w_i\cdot y)^{c_i}\,dy
            \le\prod_i\left(\int_{\mathbb R} f_i\right)^{c_i}
            \le C_\beta^k .
$$
也可直接将各 $f_i$ 作一维热流。对左侧积分求导并分部，所得为以现有被积函数作权的 $\sum c_i a_i^2-\|\sum c_i w_i a_i\|^2$ 积分，其中 $a_i$ 是各一维对数梯度。紧架恒等式使其非负。热时趋无穷，按平方根热时缩放变量，由上述 Gaussian 尾及 $\sum c_i w_i w_i^\mathsf T=I$ 得极限是各质量的加权乘积。故 (4) 对任何有限原图成立。

为得 (3)，$X\cdot P Y$ 等于反向和通道平方减另一通道平方的一半，两通道用 $1/\sqrt2$ 归一。只留下正项即能用 (4) 上盖分子：这确是全时间梯度空间上的 $k$ 个正交方向。独立分母由零场及 Jensen 至少为一，反射正性及正定核展开给 $J_P\ge0$。

对一枚通常磁化归一、支在固定宏观盘的平滑时间差脉冲，系数量级为 $1/(n^2\sqrt{q(n)})$，故 $\ell^2$ 范数平方 $O(1/[n^2q(n)])\to0$。任意固定个这类两邻层反号脉冲各自在原膜均方趋零，由全时间梯度协方差界即可。在 (1) 的普通实磁脉冲和题面预定的宏观探针之间，仍须保住空间抹平、分别调幅或适当真实时间传递后的固定响应。

## 同一纯梯度磁脉冲在原膜与 Gaussian 中的差

在上述 $1<p<3/2$、固定宽比的真实 $2n$ 周膜里，可选一张确定的符号表 $u_x\in\{-b_\beta,b_\beta\}$，只取 $L_u=u\cdot X$ 及其反射，使
$$
 \begin{split}
  \log E_C e^{L_u+\Theta L_u}-2\log E_C e^{L_u}
                      &\ge\log P_\Gamma(2n)-o_M(1),\\
  \operatorname{Cov}_C(L_u,\Theta L_u)&=o_M(1).
 \end{split}                                                        \tag{6}
$$
现在两枚实际场严格反号：它们在 $0,1$ 两张格层的系数是 $-u,+u$，反射侧使用同一份表和反序。没有同号磁分量。对于任何与原膜两点完全匹配的中心 Gaussian，(6) 第一行仅等于第二行，于全部强度的 Hessian 也等于这一常数。在 $\mathcal F(a,b)$ 的某一点，真实混合磁 Hessian 和匹配的值之差至少为 $\log P_\Gamma(2n)-o_M(1)$，经 (2) 可直接对这两组真实磁场调幅。因而高斯 Riesz 热迹反设给有限数目的实际线性磁源一个 $cM^2\log M$ 的必要非线性响应。

先取单边正权
$$
                         A_0(X)=e^{\beta\|X\|^2/2}.
$$
由于每个原时键是 $e^\beta e^{-\beta F_x^2/2}$，它逐站恰把一整道真实时间键删去，保留该处所有自旋和横键。在前述正秩一分解取相位 $k=0$，此门为 $|v_0\rangle\langle v_0|$，共同比例随原转移归一。故
$$
 \frac{E_C[A_0(X)A_0(Y)]}{(E_C A_0(X))^2}
   =P_\Gamma(2n)
      \frac{\langle v_0,T^{n-1}v_0\rangle^2}
           {\langle v_0,T^{2n-1}v_0\rangle^2}
   \ge P_\Gamma(2n).                                                 \tag{7}
$$
两处删除后形成两份完全独立的长度 $n$ 自由条。这也可直接从单缝与双缝的正配分比推出。(7) 仍然是原膜的一份正矩比。

在每个横点独立、等概率取 $u_x=\pm b_\beta$。因 $\cosh(2b_\beta)=e^{2\beta}$，$A_0(X)=E_u e^{u\cdot X}$ 恰对 Ising 梯度的全部取值成立。记 $D=\operatorname{Cov}_C(X,Y)\succeq0$，$\operatorname{Tr}D\le C|\Gamma|q(n)/n^2$。在 (7) 分子展开两份独立符号表 $u,u'$，并按实际非负权 $e^{u\cdot X+u'\cdot Y}$ 归一。此时自旋边际就是上述两份自由条。给定自旋，各 $u_x$ 独立，条件均值为 $b_\beta\tanh(b_\beta X_x)=c_\beta X_x$，条件方差至多 $b_\beta^2$。$X$ 是位于两份不同自由条的真实端自旋之差，所以其协方差为两枚自由条端面原磁腿之和。由自由边界 GKS 和正则变化，其横向行和至多 $CL^2q(L)$，$L\asymp Mn$。因此在该分子联合律中，
$$
    E(u^\mathsf T D u),\ E({u'}^\mathsf T D u')
       \le C[1+L^2q(L)]\operatorname{Tr}D
       \le C[1+L^2q(L)]|\Gamma|q(n)/n^2=o_M(1).                      \tag{8}
$$
这里的最后一步只需 $n^2q(n)^2\to0$，由 $p>1$。令 $\delta_{M,n}\downarrow0$ 慢于两项的上界，保留 $\mathcal U=\{u:u^\mathsf T D u\le\delta_{M,n}\}$。Markov 界保证 (7) 分子中 $u,u'$ 同在 $\mathcal U$ 的份额趋于一。将 (1) 的反射三角不等式用于 $E_u[\mathbf1_{\mathcal U}e^{u\cdot X}]$，其单边平均至多 $E_C A_0(X)$；故 $\mathcal U$ 中至少一个确定 $u$ 的反射比达到 $(1-o_M(1))P_\Gamma(2n)$。这证明 (6)。

这些脉冲的每站强度固定，空间表依赖原膜。对任一这样的符号表，原单边场的对数配分改变量确为面积阶。沿 $0\le s\le1$ 以 $sL_u$ 倾斜，选输入横层的一种棋盘颜色，条件于其余自旋。选中站各自条件独立，有限能给每站条件方差的严格下界，只依原 $\beta$。所以 $d^2\log E_C e^{sL_u}/ds^2=\operatorname{Var}_{sL_u}(L_u)\ge c_\beta|\Gamma|$；零场一阶导数为零。结合 (27) 的推导中对线性场母函数的上盖，即得 $c_\beta|\Gamma|\le\log E_C e^{L_u}\le C_\beta|\Gamma|$。因而 (6) 在这项完整单边配分已精确扣除后保留反足增益，不能据此直接将带指数权的响应替换为原场上统一有界的实时间相位或预先固定的宏观光滑磁脉冲。

还有一个对直接取零强度 Taylor 系数的限制。记 $d=|\Gamma|$。对独立的真实 $X,Y$，先固定 $X$，在 $0\le s\le1$ 加场 $s\beta X\cdot Y$。在 $Y$ 的一个输入格层选那种包含较多 $\sum X_x^2$ 的棋盘颜色并条件于其余自旋，所得一维方向条件方差之和至少 $c_\beta\sum_x X_x^2$，因为场幅至多 $2\beta$。积分两次，再对 $X$ 应用 Jensen 及逐键有限能，得到
$$
                    E_{\rm ind} e^{\beta X\cdot Y}\ge e^{c_\beta d}.
$$
对反射正的原指数核，将分子的各 Taylor 项减去分母对应项，每个多重指标所得为非负。$|X\cdot Y|\le4d$，故对充分小且固定的 $\epsilon_\beta>0$，$j\le\epsilon_\beta d$ 的全部未重整项之和除以独立分母至多 $e^{-c'_\beta d}$。这说明直接截取 $J$ 原指数核的低阶幂不能保住它的相对增益。此处没有关于对数生成函数低阶连通 Taylor 系数的反向结论。

## 翻号奇的局部磁差也可保留

令 $H=\operatorname{Cov}_C(X,X)$、$D=\operatorname{Cov}_C(X,Y)$。在原自由截面及长度 $j$ 的开时间条上，记 $G_j$ 为首层、末层两端面的普通零场磁腿阵；$G_j\succeq0$ 来自端反射。取 $u_x=\pm b_\beta$ 的两层脉冲，另在同一侧的一枚实际格点 $i$ 使用
$$
 B_{u,i}(X)=X_i\cosh(u\cdot X)-(Hu)_i\sinh(u\cdot X),\qquad
 R_{u,i}=\frac{E_C[B_{u,i}(X) B_{u,i}(Y)]}{(E_C e^{u\cdot X})^2}.
$$
该探针在全局自旋翻号下为奇。它只另读一枚线性近邻磁差；中心项 $Hu$ 由同一原膜的零场磁二点预定。以前述两点匹配的 Gaussian 试验、包括它自身的单边分母定义 $R_{u,i}^{\rm G}$。在每个固定宽比下，存在确定的表 $u$ 和位置 $i$，使
$$
     u^\mathsf T D u=o_M(1),\qquad
     \frac{R_{u,i}-R_{u,i}^{\rm G}}{(G_{2n})_{ii}}
                         \ge (c_\beta-o_M(1)) P_\Gamma(2n)-o_M(1).
                                                                    \tag{9}
$$
分母是在原零场温度直接测得的普通自由条端对端两点，严格为正。该归一不等于题面四磁化的方差归一；位置与微观符号表容许随尺度变动。

设 $c=b_\beta\tanh(2b_\beta)/2$。以均匀 Rademacher 表平均，$E_uB_u(X)=A_0(X)V X$，其中 $V=I-cH$。这是因为以 $e^{u\cdot X}$ 给定 $X$ 后每个 $u_i$ 的均值恰为 $cX_i$。由单边 $H\preceq 2I/\sinh(2\beta)$ 和 $\cosh(2b_\beta)=e^{2\beta}$，有
$$
               V\succeq \left(1-\frac{2b_\beta}{\sinh(2b_\beta)}\right)I
                   \succ0 .
$$
在 (7) 的双切口原条律中，$E XY^\mathsf T=2G_n$；各自旋来自同一条首末面的两种组合相加，跨独立条的项为零。因此向量反射范数之和满足
$$
 \sum_i\|E_u B_{u,i}\|_\Theta^2
       = E_C[A_0(X)A_0(Y)]\;2\operatorname{Tr}(VG_n V)
       \ge c_\beta E_C[A_0(X)A_0(Y)]\operatorname{Tr}G_n .
$$
令 $p_j=\langle v_0,T^{j-1}v_0\rangle$，
$a_j=\sum_i\langle Z_i v_0,T^{j-1} Z_i v_0\rangle$。于是 $\operatorname{Tr}G_j=a_j/p_j$，且 $a_n\ge a_{2n}$、$p_n\ge p_{2n}$。由 (7) 得
$$
  \frac{E_C[A_0(X)A_0(Y)]}{(E_C A_0(X))^2}
       \frac{\operatorname{Tr}G_n}{\operatorname{Tr}G_{2n}}
     =P_\Gamma(2n)\frac{p_n}{p_{2n}}\frac{a_n}{a_{2n}}
     \ge P_\Gamma(2n).                                                \tag{10}
$$

对带符号的 $B$ 需要比 (8) 更精确地删除坏表。在该式两切口、两表之联合律中，任一表满足
$E e^{v\cdot u}\le e^{s^2\|v\|^2/2}$，$s^2=C_\beta(1+L^2q(L))$。确实给定条自旋后各站独立且有界，条件中心项由 $cX_i$ 支付；两独立自由条的零场片源分别用绝对磁权的 Wick 偶矩上盖及其二维行和。将 $u^\mathsf T D u$ 用标准 Gaussian 向量线性化，取 $\lambda=[4s^2\operatorname{Tr}D]^{-1}$ 即得 $E e^{\lambda u^\mathsf T D u}\le C$，因为 $\det(I-2\lambda s^2D)^{-1/2}\le C$。零迹情形无需删除。令 $\delta=40s^2\operatorname{Tr}D\log(2+n)=o_M(1)$，每张坏表 $u^\mathsf T D u>\delta$ 的概率至多 $Cn^{-10}$。

在反射平方的两层展开各 $B_u$ 为两种场号的平均，形如 $(X\mp Hu)e^{\pm u\cdot X}$。正场权已包含在上述联合律中，改变符号不改好表条件。余下两向量的内积绝对值至多 $C_\beta|\Gamma|$，因为 $\|X\|,\|Y\|\le2\sqrt{|\Gamma|}$ 且 $H$ 算子范数有界。因此两侧 $u$ 都限制于好表只损失 $C|\Gamma|n^{-10}E_C[A_0(X)A_0(Y)]$。在 $j=n,2n$ 有 $\operatorname{Tr}G_j\ge c_M/(|\Gamma|q(n))$。为此在周期 $j+1$ 使用自由面对面迹的压强上盖，结合固定宽比真实磁隙给的压强正下界及反足磁腿上盖即可。因此所损费相对 $E_C[A_0(X)A_0(Y)]\operatorname{Tr}G_n$ 趋零。[原自由面迹的压强界，式 (8)](film-seam-purity.md#一个局部自由面对面必要条件) · [固定宽比的原压强正下界](film-dirichlet-seam.md#为什么压强不能直接改用这枚核)

在所有横点的反射 Hilbert 直和中对好表用三角不等式，分母取 $E_Ce^{u\cdot X}$，其表平均不超过 $E_C A_0$。由 (10) 能选同一表使
$$
        \sum_i R_{u,i}\ge(c_\beta-o_M(1))P_\Gamma(2n)
                                             \operatorname{Tr}G_{2n}.
$$
Gaussian 更换可对这一表精确计算。写 $\delta_u=u^\mathsf T D u$，在 $\pm u$ 两种强度的联合倾斜中，减掉本边的 $\pm Hu$ 后仅留另一边的 $\pm Du$，协方差仍为 $D$。求和得
$$
      \sum_i R_{u,i}^{\rm G}
         =\operatorname{Tr}D\cosh(\delta_u)
             +\|Du\|^2\sinh(\delta_u)
         \le C\operatorname{Tr}D=o_M(\operatorname{Tr}G_{2n}).
$$
末步由上述自由面迹下界、$\operatorname{Tr}D\le C|\Gamma|q(n)/n^2$ 和 $n^2q(n)^2\to0$。以 $(G_{2n})_{ii}$ 为正权从两个迹的差选择一个位置，便得 (9)。
