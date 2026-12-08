# 单格轴位移的正谱与严格曲率

令 $d_n=\sum_y[G(y+ne_1)-G(y)]^2$ 为原临界三维最近邻 Ising 模型中两张独立 FK 图的位移读数，$q(n)=G(ne_1)$。记
$$
            g_n=\frac{d_{n+1}-d_n}{2n+1},\qquad n=0,1,\ldots .
$$
有一个有限正测度 $\mu$ 支撑在 $[0,1]$，使 $g_n=\int z^n\mu(dz)$，包括 $n=0$。因此 $(-1)^j\Delta^j g_n\ge0$ 于每个格距、每一阶都成立，$\Delta f_n=f_{n+1}-f_n$。相邻格步的真实增量还满足
$$
       g_n\asymp n q(n)^2,\qquad
       d_{n+1}-d_n\asymp n^2q(n)^2,\qquad
       n(d_{n+1}-d_n)\longrightarrow\infty .                            \tag{1}
$$
第一项正谱结论只用正格转移矩阵及红外上盖；量级与严格发散另用仓内[固定倍率增量](marginal-displacement.md)及其中列明的全尺度输入。

## 原轴转移谱的平方

按[原轴单调性的时间切片](axial-displacement-drift.md)，对几乎每个横动量 $p$，纵向协方差 $c_p(j)$ 属于 $\ell^2(\mathbb Z)$ 且为偶。正自伴转移压缩 $0\le T\le1$ 还给全部 Hausdorff 差分。确实同层向量的 $(j,h)$ 阶测试为 $\langle f,T^j(1-T)^h f\rangle\ge0$。以横向三角多项式平方作测试，得 $(-1)^h\Delta^h c_p(j)\ge0$ 几乎处处；对 $j,h$ 取可数交。因此 $c_p(j)=\int_{[0,1)} z^{|j|}\nu_p(dz)$，其中 $z=1$ 的原子由 $\ell^2$ 排除。每个 $\nu_p$ 有限，矩的唯一性也给对 $p$ 的弱可测性。

对 $0<z<1$ 写 $u_z(j)=z^{|j|}$，$\omega(k)=2(1-\cos k)$。纵向 Fourier 变换
$$
       \widehat u_z(k)=\frac{(1-z^2)/z}{\omega(k)+(1-z)^2/z}
$$
是单质量格 resolvent 的正倍数。两个不同质量的乘积在每个横动量上也是等质量平方的正混合，这是恒等式 $[(x+A)(x+B)]^{-1}=\int_0^1[x+(1-s)A+sB]^{-2}ds$。对两个相同 $z$，自相关及其单步降低量准确为
$$
 C_z(n)=\sum_j u_z(j)u_z(j+n)
       =z^n\left(n+\frac{1+z^2}{1-z^2}\right),\quad
 C_z(n)-C_z(n+1)=(1-z)z^n\left(n+\frac1{1+z}\right).
$$
后一式除以 $2n+1$，即 $z^n$ 与 $z^n/(2n+1)$ 的非负组合。第二列本身为矩列，因为 $1/(2n+1)=\int_0^1 t^{2n}dt$。$z=0$ 的纵向谱项为 $u_0=\mathbf1_{\{j=0\}}$；与 $u_s$ 配对给 $(1-s)s^n/(2n+1)$，两项均为 $u_0$ 时给零点原子。

对几乎处处的 $p$，自相关在每个位移有限，可以先按源谱对计算再作差（自相关非负且可由 Tonelli 换序）。上面的每个源谱对差已逐项非负。对横动量积分，用[轴向 Plancherel](axial-displacement-drift.md)，便得到 $g_n$ 的正矩表示；总质量为 $g_0=d_1<\infty$。即使临界泡图发散，这里最后积分的也是相邻差。原格推导未假设整个三维核是径向质量混合。

## 每个谱窗中的权重

令 $H(n)=d_{2n}-d_n\asymp n^3q(n)^2$。$g_j$ 非增给 $H(n)\le3n^2g_n$，前一段 $[\lfloor n/2\rfloor,n]$ 的增量至少为 $(n^2-\lfloor n/2\rfloor^2)g_n$。该段可用固定的三倍增量上盖，倍率比较即得 (1)。最后的严格发散用 $n^{3/2}q(n)\to\infty$。

置 $\mu_n(dz)=z^n\mu(dz)/g_n$。存在与 $n$ 无关的 $0<l<L<\infty$、$c>0$，使
$$
              \mu_n\{l/n\le1-z\le L/n\}\ge c .                       \tag{2}
$$
确实由滑动上盖 $q(Kn)\le Cq(n)/K$ 及 (1)，$g_{Kn}/g_n\le C'/K$。先选定大整数 $K$，再选小 $l$ 使 $z\ge1-l/n$ 上 $z^{(K-1)n}\ge1/2$，得 $\mu_n\{1-z<l/n\}\le2C'/K$。另一端由 $g_{\lfloor n/2\rfloor}/g_n\le C$ 得 $\mu_n\{1-z>L/n\}\le C e^{-L/2}$。放大 $L$ 得 (2)。同一证明给任意固定 $j$ 的上矩 $\int(1-z)^j d\mu_n\le C_j n^{-j}$：把 $z^n$ 拆出 $z^{\lfloor n/2\rfloor}$ 并最大化剩余因子。

取固定整数 $r\ge0$。利用 (2) 于 $n,Kn,\ldots,K^r n$，其中固定 $K>2L/l$。由于 $g_{K^i n}/g_n\ge c_{K,i}>0$（固定倍率双向比较），$z^n\ge z^{K^i n}$，各尺度带在同一个 $\mu_n$ 下仍有一致正质量。带彼此分离，间隙至少 $c_r/n$。于是对任何固定 $j,r$ 均有全尺度双边估计
$$
 \begin{split}
   (-1)^j\Delta^j g_n&\asymp_j n^{-j}g_n,\\
   \det[g_{n+i+k}]_{i,k=0}^r&\asymp_r n^{-r(r+1)}g_n^{r+1},\\
   \Delta^2\log g_n&\asymp n^{-2}.
 \end{split}                                                           \tag{3}
$$
首式由 (2) 及上矩。行列式除以 $g_n^{r+1}$ 等于 $r+1$ 个独立 $\mu_n$ 变量的 Vandermonde 平方期望再除以 $(r+1)!$，选取各在一个带内给下盖。上盖用 $|z_i-z_j|\le(1-z_i)+(1-z_j)$ 及独立变量的上矩。取 $r=1$ 并用 $g_{n+1}/g_n\to1$（由一阶上矩）得末式。因此在自然尺度 $n(1-z)$ 上，任何预先固定数目的谱点都不能在全部大尺度上逼近原矩列的相应阶数；(3) 的常数允许依赖阶数。

## 型与幅的单格后果

若上稿的原比值 $H_3(n)/H(n)=[d_{3n}-d_n]/H(n)$ 有极限，令 $\kappa$ 为[单比值反演](marginal-displacement.md)所选指数。则
$$
   \frac{n(d_{n+1}-d_n)}{H(n)}\longrightarrow
   \begin{cases}
     \kappa/(2^\kappa-1),&\kappa>0,\\[2pt]
     1/\log2,&\kappa=0 .
   \end{cases}                                                         \tag{4}
$$
对固定 $t>1$，用 $g_n$ 单调性把它夹在 $[n,\lfloor tn\rfloor]$、$[\lfloor n/t\rfloor,n]$ 上 $d$ 关于格距平方的两段差商之间，用上稿已证的全倍率位移增量极限再令 $t\downarrow1$。此处能在一个格步读出以往需固定倍率才能读出的绝对系数。

举例，若真正端点 $G(x)\sim |x|^{-3/2}\ell(|x|)$（正慢变），则 $d_{n+1}-d_n\sim 8\pi\ell(n)^2/n$，$g_n\sim 4\pi\ell(n)^2/n^2$。一般严格纯幂 $G(x)\sim A|x|^{-p},\ \kappa=3-2p>0$ 则给 $g_n\sim (\kappa I_p A^2/2)n^{\kappa-2}$。完全单调允许对 $g$ 连续作单调密度夹逼：若 $g_n\in RV_{-s}$、$s>0$，每个固定 $j$ 均有 $(-1)^j\Delta^j g_n\sim s(s+1)\cdots(s+j-1)g_n/n^j$。归纳一步将 $(-1)^{j+1}\Delta^{j+1}g_n$ 夹在已知第 $j$ 阶的前后区间差商之间。特别 $\Delta^2\log g_n\sim s/n^2$，由 $g_{n+1}/g_n=1-s/n+o(1/n)$ 与 $\Delta^2g_n/g_n\sim s(s+1)/n^2$ 展开其 Hankel 式得到。边际的曲率系数恰为 $2$；(3) 目前给出的上下常数尚未选定它或与它保持正间距。

## 真实小动量切片与长程模型的分离

写 $\widehat G(k,p)$ 为纵动量 $k$、横动量 $p\in\mathbb T^2$ 的谱密度。上面的格 resolvent 混合给出如下横截面平方积分在 $0<k<\pi$ 上的非增版本：
$$
        S(k)=\int_{\mathbb T^2}\widehat G(k,p)^2\,\frac{dp}{(2\pi)^2}.
$$
具体地，对几乎每个 $p$，各 $\widehat u_z(k)$ 非负且关于 $k$ 非增。它们的正混合给 $\widehat G(\cdot,p)$ 的一个版本，因为 $\widehat u_z$ 在整圈积分为 $2\pi$ 且 Fourier 系数即 $u_z$。在非零 $k$ 上用该版本定义 $S$。则原最近邻模型满足逐频率双侧界
$$
   S(k)\asymp |k|^{-4}q(1/|k|)^2,\qquad |k|S(k)\longrightarrow\infty
          \quad (k\longrightarrow0).                                   \tag{5}
$$

令 $X_t$ 为生成元一维格 Laplacian 的连续时间简单对称游走，$P(t)=E d_{|X_t|}$。轴向 Plancherel 给
$$
 P(t)=2\int_{-\pi}^{\pi}(1-e^{-t\omega(k)})S(k)\frac{dk}{2\pi},
 \qquad \Phi_R=P(4R^2)-P(R^2)\asymp H(\lfloor R\rfloor).
$$
说明后一个比较。记 $b_t(j)=P(X_t=j)$，热核关于 $j\ge0$ 非增（可用一维步进核的偶单峰卷积近似热半群）。离散热方程给 $\partial_t P(|X_t|>j)=2[b_t(j)-b_t(j+1)]\ge0$。对 $R\le j\le2R$，两个时刻 $R^2,4R^2$ 的尾概率之差由中心极限定理一致离零。将 $P(t)$ 写成 $\sum_{j\ge0}(d_{j+1}-d_j)P(|X_t|>j)$ 即得下盖。上盖按 $j\asymp r$ 二幂分壳。当 $r\le R$，尾差至多 $P(|X_{R^2}|\le2r)\le C(r+1)/R$（原点热核由 Fourier 积分 $\le C/R$）。仓内轴向比例下 $H(r)/H(R)\le C(r/R)^{-1+2\eta}$，壳和收敛，$j=0$ 项为 $O(1/R)$。当 $r\ge R$，尾差至多 $C(R/r)^2$，由二阶矩即可。此时 $H(r)/H(R)\le Cr/R$，壳和仍收敛。

记 $T_R=R^2P'(R^2)$。这是正频积分，$P'$ 非增给 $\Phi_R\le3 T_R$ 与 $T_R\le (4/3)\Phi_{R/2}$，故 $T_R\asymp H(R)$。在 $T_R$ 的频积分中，$|k|\le1/(MR)$ 的贡献至多 $C M^{-2}T_{MR}\le C M^{-1}T_R$；因为该域 $e^{-(MR)^2\omega(k)}$ 一致离零。$|k|\ge M/R$ 的贡献至多 $C e^{-cM^2}T_{R/2}$，由 $\omega(k)\asymp k^2$。固定足够大的 $M$，中间频带上 $R^2\omega(k)e^{-R^2\omega(k)}$ 夹在仅依 $M$ 的正常数间。于是 $\int_{1/(MR)}^{M/R}S(k)dk\asymp_M H(R)$。分别把该频带移到 $1/R$ 的两侧，用 $S$ 单调、带宽与 $R^{-1}$ 同阶和 $H$ 固定倍率比较，得 $S(1/R)\asymp R H(R)$，即 (5)。

作一个可以严格区分的长程检验。三维反射正长程 Ising 对耦合若有色散下界 $\widehat J(0)-\widehat J(k,p)\ge c|(k,p)|^{3/2}$ 于零附近，且在零以外正，则临界红外上盖给 $\widehat G_{\rm LR}(k,p)\le C|(k,p)|^{-3/2}$（临界的常数零模在 $d$ 中消去）。因此 $S_{\rm LR}(k)\le C/|k|$，由横向径向积分立即得到，对应 $T_R\le C$。若同时有保证正轴转移的格面和半格面反射正性，上述游走尾差的下盖及 $\Phi_R\le3 T_R$ 给 $d_{2n}^{\rm LR}-d_n^{\rm LR}\le C$。再用本稿的精确 $g_n$ 非增和前一半区间，结论为
$$
     \sup_{n\ge1} n(d_{n+1}^{\rm LR}-d_n^{\rm LR})<\infty ,
      \qquad n(d_{n+1}-d_n)\longrightarrow\infty
      \quad\text{于最近邻模型}.                                         \tag{6}
$$
控制奇数 $n$ 时，前一半区间的增量可用相邻两个二倍壳覆盖。例如取 $m=\lfloor n/2\rfloor$ 并用 $d_{4m}^{\rm LR}-d_m^{\rm LR}\le2C$。一个具体的长程耦合是 $J(x)=\int_0^1 s^{7/2}\exp(-s\|x\|_1)ds$（$x\ne0$）：其尾可比 $|x|^{-9/2}$，小频色散下盖可由 $|x|\asymp1/|k|$ 上投影与 $k$ 夹角受限的格点求和。对每个 $s$，跨反射面的核分解为纵向正的秩一核与横向正定卷积核，故上述两类反射均适用。这里区分的长程类有明确色散下界；改变长程尾的慢变因子可能改变此检验。[Aizenman–Fernández，红外界 (2.3)–(2.6) 与反射正的长程耦合](https://webspace.science.uu.nl/~ferna107/papers/_88_AizFer_LMP_longrange.pdf#page=4)

## 单一正谱尾的绝对振幅

记 $M(t)=\mu([1-t,1])$。对 $1\le p<3/2$ 设 $s=2p-1$、$\kappa=3-2p=2-s$，并记 $I_p=\int_{\mathbb R^3}(|y+e_1|^{-p}-|y|^{-p})^2dy$。对于任意 $A>0$，
$$
 G(x)\sim A|x|^{-p}
 \quad\Longleftrightarrow\quad
 M(t)\sim \frac{\kappa I_p A^2}{2\Gamma(2p)}\,t^{2p-1}
                         \qquad(t\downarrow0).                         \tag{7}
$$
左边对欧氏方向一致。正向由[原位移正指数渐近](displacement-inversion.md)给 $d_n\sim I_pA^2 n^\kappa$。因 $g_n$ 非增，关于格距平方取前后区间差商，如 (4)，得 $g_n\sim (\kappa I_p A^2/2)n^{-s}$。对 $x=-\log z$ 的推前测度，$g_n$ 是其 Laplace 变换在 $n$ 的值；$z=0$ 的原子可略去。非整数参数由相邻两个整数夹逼，且 $-\log(1-t)\sim t$，故 Karamata 的 Laplace–Stieltjes 双向定理给出 $M(t)\sim c t^s$ 当且仅当 $g_n\sim c\Gamma(1+s)n^{-s}$。反向从这一尾假设出发，正项求和给 $d_n=\sum_{j<n}(2j+1)g_j\sim 2c\Gamma(2p)n^\kappa/\kappa$。再用[原位移反演](displacement-inversion.md)，即得 $A^2=2c\Gamma(2p)/(\kappa I_p)$。此方向未预设二点函数具有正则变化。

对一般谱尾还有 $M(t)\asymp g_{\lfloor1/t\rfloor}\asymp t^{-1}q(1/t)^2$。上盖由 $z\ge1-t$ 时 $z^{\lfloor1/t\rfloor}\ge c$；下盖在 (2) 取 $n=\lceil L/t\rceil$（可先令 $L\ge1$），此带在 $[1-t,1]$ 内，故 $M(t)\ge c g_n$，再用 (1) 的固定倍率比较。因此
$$
 \liminf_{t\downarrow0}\frac{\log M(t)}{\log t}=2p_*-1,
 \qquad M(t)/t^2\longrightarrow\infty .                              \tag{8}
$$
特别地，$p_*<3/2$ 当且仅当存在 $\epsilon>0$，使 $M(t)\ge t^{2-\epsilon}$ 对任意小的某些 $t$ 成立。若这一不等式在全部充分小 $t$ 成立，它还给全部大半径上的 $q(R)\gtrsim R^{-3/2+\epsilon/2}$。边际分支只需谱尾相对 $t^2$ 的增益慢于任一固定幂，(8) 的发散本身仍容许该分支。
