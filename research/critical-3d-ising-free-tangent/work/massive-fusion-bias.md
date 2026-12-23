# 亚临界磁腿合并的径向偏置与偶极份额

沿用[实际易感率时钟](massive-kinetic-clock.md)的无限自由态及 $v=\chi_\beta,\ P(a)=G_\beta(a)/v,\ l^2=\mathbb E_P|a|^2$。固定单位格步 $e$，两根在 $0,e$，两外端为 $a,b$，$Z=b-a$。用 $S$ 标记两根在两份有源电流的并图中分离，$p=\Pr(S\mid e)=v'(\beta)/(6v^2)$。各朝向的 $p$ 相同。下面给出分离条件下的二次矩与每个 Fourier 模式的有号分解。角度项有固定符号和统一上盖。端点交换不对称承担的全部长期时钟费用可积。

## 幸存端点中有一半保留原磁腿的单点律

写 $K_{ab}=-\kappa_4(\sigma_0,\sigma_e,\sigma_a,\sigma_b)$。对固定 $e$，两外端与 $S$ 同时发生的未归一质量是
$$
 F(a,b)=P(a)P(b-e)-K_{ab}/(2v^2).
$$
这是有源电流换源公式，对重合标签同样成立。固定两根时 $K$ 是半正定核。事实上，在任一有限自由图，零外场最大化二点截断关联 $\langle\sigma_0;\sigma_e\rangle$，沿任意实的有限支撑外场取二阶导数，再取自由耗尽即可。自旋平方为一给出 $K_{aa}=2v^2P(a)P(a-e)$。[换源公式](https://arxiv.org/html/1912.07973v4#S3) · [Ding–Song–Sun 的任意外场比较及推论 1.3](https://arxiv.org/html/2107.09243v3#S1)

令 $m=e/2,\ f_a=a-m$，定义
$$
 \rho(a)=\tfrac12[P(a)+P(a-e)],\qquad
 w_a=\frac{P(a)-P(a-e)}{P(a)+P(a-e)} .
$$
亚临界正温时 $\rho(a)>0$。取实 Hilbert 空间中的 $\psi_a$ 使 $\langle\psi_a,\psi_b\rangle=K_{ab}/(2v^2\rho(a)\rho(b))$。向量 $u_a=(w_a,\psi_a)$ 满足 $\|u_a\|=1$，且端点交换对称的存活质量恰为
$$
 F_{\rm s}(a,b)=\tfrac12[F(a,b)+F(b,a)]
              =\rho(a)\rho(b)[1-\langle u_a,u_b\rangle].             \tag{1}
$$
记 $\bar u=\mathbb E_\rho u_a,\ h_a=u_a-\bar u$。对 (1) 求和得 $p=1-\|\bar u\|^2=\mathbb E_\rho\|h_a\|^2$。因此
$$
 \omega(a)=\rho(a)\|h_a\|^2/p
$$
是概率测度，关于 $m$ 反演对称，与 $\rho$ 相同。该对称性只用 Gram 核在同时反演两变量下不变。把 $1-\langle u_a,u_b\rangle$ 展开为 $(\|h_a\|^2+\|h_b\|^2)/2-\langle h_a,h_b\rangle$，得
$$
       \sum_b F_{\rm s}(a,b)/p=\tfrac12[\rho(a)+\omega(a)].         \tag{2}
$$
故在 $S$ 下随机挑一枚外端，其位置律中有一半精确保留两根平均的原磁腿。另半是观测 $\omega$，逐点非负，可由 (2) 用实际电流端点边际恢复。

## 二次矩的非负偶极费用

定义 $J=\mathbb E_\rho[f_a\otimes h_a]$，及 $C=\mathbb E_\rho f_af_a^{\mathsf T}=(l^2/3)I+ee^{\mathsf T}/4$。在 (1) 上积分 $|f_a-f_b|^2$，只用 $\mathbb E_\rho f=\mathbb E_\rho h=0$，得到
$$
 \mathbb E[|Z|^2\mid S,e]=
     \mathbb E_\rho|f|^2+\mathbb E_\omega|f|^2+2\|J\|_{\rm HS}^2/p. \tag{3}
$$
其中 $\mathbb E_\rho|f|^2=l^2+1/4$。更一般地，对于实的均值零测试 $t(a)$，在交换对称、以 $p$ 归一的端点律上有 $\mathbb E[t(a)t(b)]=-\|\mathbb E_\rho[t(a)h_a]\|^2/p$。该式给出了裸 $\rho$ 中心化后的交叉项符号。

定义
$$
 \eta_e=p^{-1}\|C^{-1/2}J\|_{\rm HS}^2\in[0,1].
$$
归一化的三坐标在 $L^2(\rho)$ 中正交，由 Hilbert 值 Bessel 不等式得此上界。$\eta_e$ 是向量值涨落 $h_a$ 被三个线性坐标解释的平方范数占比。立方对称使 $\eta_e$ 与朝向无关。把 (3) 代入实际动能微分，
$$
 \frac{d\log(l^2/v)}{d\log v}
   =D_v+\frac23\eta_e+r_v,\qquad
 D_v=\frac{\mathbb E_\omega |f|^2-\mathbb E_\rho |f|^2}{l^2},
 \qquad \frac1{2l^2}\le r_v\le\frac1{l^2}.                         \tag{4}
$$
余项上盖来自 $C$ 在 $e$ 方向的 $1/4$，及两处中心平移。由 $v\le C_0 l^2$，从任意 $v_0>1$ 开始该余项对 $d\log v$ 可积。径向项 $D_v$ 是归一化平方半径与 $\|h_a\|^2/p$ 的协方差。全高斯反设的既有 $1/9$ 门槛要求 $D_v+(2/3)\eta_e$ 的长期对数平均下极限至少为 $1/9$。例如若径向项的平均上极限非正，则偶极必须一直承担至少 $1/6$ 的平均平方涨落份额；在 $p_*=3/2$ 端点该必要份额为 $1/2$。式 (4) 尚未把二者的加权和压到门槛以下。[门槛所用原格二点界](massive-kinetic-clock.md)

## 归一结构因子逐个动量随温度递减

用 $k\in[-\pi,\pi]^3$，记 $c_e=\cos(k\cdot e/2)$、$W_e(k)=\mathbb E_\omega e^{ik\cdot f_a}\in[-1,1]$ 及 $H_e(k)=\mathbb E_\rho[e^{ik\cdot f_a}h_a]$。$\mathbb E_\rho e^{ik\cdot f_a}=c_e\widehat P(k)$。将 (1) 中心化后积分 $\cos(k\cdot(b-a))$ 给
$$
 \mathbb E[\cos(k\cdot Z)\mid S,e]
          = c_e\widehat P(k)W_e(k)-\|H_e(k)\|^2/p.                 \tag{5}
$$
两个实中心对称特征函数给第一项，第二项在复化 Hilbert 空间取范数。写 $\overline{A_e}$ 为朝向等权平均。亚临界 $\widehat P(k)>0$。事实上给定奇子格，偶格上自旋条件独立，每点条件方差至少 $\operatorname{sech}^2(6\beta_c)$；再互换奇偶取平均，原协方差型下盖常数乘格上 $\ell^2$ 范数平方。故连续的 $\widehat G_\beta(k)$ 在整个 Brillouin 区有正下盖。将 (5) 代入 $\partial_v(v\widehat P)=\overline{\mathbb E[\cos(k\cdot Z)\mid S,e]}$ 得
$$
 -\partial_{\log v}\log\widehat P_v(k)
   =1-\overline{c_e}
      +\overline{c_e(1-W_e(k))}
      +\frac{\overline{\|H_e(k)\|^2}}{p\,\widehat P_v(k)}.          \tag{6}
$$
等式右侧三项各自非负。特别地，对 $1\le v_1<v_2$，
$$
 \widehat P_{v_2}(k)\le (v_1/v_2)^{1-\overline{c_e}}\widehat P_{v_1}(k).
$$
取 $v_1=1$ 时使用零耦合极限。单变量 $w$ 坐标还给 $H_w=-i\sin(k\cdot e/2)\widehat P_v(k)$，故 (6) 蕴含纯两点比较
$$
 \frac{\chi_\beta}{\widehat G_\beta(k)}
     \ge 1+\frac{\lambda(k)}2\int_0^\beta\chi_s\,ds,\qquad
 \lambda(k)=4\sum_{j=1}^3\sin^2(k_j/2).                           \tag{7}
$$
这里 $\partial_{\log v}(1/\widehat P_v)\ge\overline{\sin^2(k\cdot e/2)}/p$ 并用 $d\log v/p=6v\,d\beta$。这些单调量在任意亚临界温度成立。就非高斯门槛而言，目前所需的是宏观低频衰减的上界。

## 交换不对称的全部费用可积

$K_{ab}=K_{ba}$ 给 $\sum_{a,b}(b-a)F(a,b)=e$，即 $\mathbb E[Z\mid S,e]=e/p$。即使 $p$ 很小，交换强制的传输也可整体分离。设
$$
 A(a,b)=[P(a)P(b-e)-P(b)P(a-e)]_+ .
$$
$F-A=\min(P(a)P(b-e),P(b)P(a-e))-K_{ab}/(2v^2)$ 是非负对称质量。若临界 $p_*>1$，则
$$
 \int_{v_0}^{\infty}\frac1p\sum_{a,b}
       A(a,b)\left(1+\frac{|b-a|^2}{l^2}\right)d\log v<\infty .     \tag{8}
$$
因此这一块对恒等式中的常数项、全部径向与角度合起来的二次矩项，均只花有限的对数时钟。特别地，固定朝向时发散的条件均值 $e/p$ 本身不能承担全高斯所需的长期偏置。

证明时选 $1<s<\min(p_*,2)$ 并记 $\Pi=\{a\cdot e=0\}$、$B_\Pi=\sum_\Pi g(a)$、$q_\beta(R)=g(Re)$。MMS 两侧轴向比较给 $q_\beta(|a|_1)\le g(a)\le q_\beta(|a|_\infty)$。平面二幂环带 $R\le|a|_\infty<2R$ 的质量至多 $CR^2q_\beta(R)$，而三维环带 $R/2\le|z|_1\le R$ 中至少 $cR^3$ 个点各有 $g(z)\ge q_\beta(R)$。因此平面 $L$ 以外的和至多 $Cv/L$，且 $\sum_\Pi|a|^2g(a)\le C\sum_z(1+|z|)g(z)\le Cv(1+l)$。平面 $L$ 以内使用临界上盖 $g(a)\le C_s(1+|a|)^{-s}$，令 $L=v^{1/(3-s)}$，得 $B_\Pi\le C_s v^{(2-s)/(3-s)}$。[MMS 比较的原模型用法](https://arxiv.org/html/2404.05700v2#S1.SS2)

沿垂直于 $\Pi$ 的每一条格线，$g$ 是关于原坐标偶对称且在正半轴递减的。望远镜求和给 $\sum_a|P(a-e)-P(a)|=2B_\Pi/v$。乘以 $|a|^2$ 的同一和至多 $C(1+l)$，其法向权由 $\sum_a(1+|a\cdot e|)P(a)$ 控制，横向权由上述平面二次矩控制。最后用
$$
 A(a,b)\le P(a)|P(b-e)-P(b)|+P(b)|P(a)-P(a-e)|
$$
与 $|b-a|^2\le2(|b|^2+|a|^2)$，(8) 的左侧至多常数乘 $\int[B_\Pi+v/l+v/l^2]\,d\beta$。临界上包络及 $\Pr_P(|a|\le 2l)\ge3/4$ 给 $v\le C_s(1+l)^{3-s}$，故 $v/l\le C_s v^{(2-s)/(3-s)}$ 于临界左邻域。三维热微分不等式及红外界给 $v\le C(\beta_c-\beta)^{-2}$，而 $(2-s)/(3-s)<1/2$。这证明 (8)。[易感率上盖的原模型推导](perforated-wall-flow.md)

## 把剩余涨落化成两种固定边界的两点核

在原无限体积正温态，直接将两根 $(\sigma_0,\sigma_e)$ 固定为 $++$ 或 $+-$。以 $C_{++},C_{+-}$ 表示这两个态各自的**截断两点核**，包括已钉自旋的零协方差，写 $T=C_{+-}-C_{++}$。令 $t=g(e)$、$b_0=(1-t)/(1+t)>0$。则对任何实的有限支撑磁测试 $q$，
$$
        \operatorname{Var}_{+-}\left(\sum_a q_a\sigma_a\right)
          \ \ge\ \operatorname{Var}_{++}\left(\sum_a q_a\sigma_a\right).       \tag{9}
$$
去掉两根后，这两个态就是同一穿孔格子、只在根的邻点施加不同的确定局域场。下述表述把 (4) 的两个待估量都写成这对局域缺陷的普通两点函数差。

令 $c=(u_0+u_e)/2,\ d=(u_0-u_e)/2$。重复根的恒等式 $K_{a0}=2t g(a),\ K_{ae}=2t g(a-e)$ 给 $\langle u_a,c\rangle=1-b_0,\ \langle u_a,d\rangle=w_a$。向量 $c,d$ 正交，平方范数分别为 $1-b_0,b_0$，故
$$
 u_a=c+(w_a/b_0)d+r_a,\qquad r_a\perp c,d,\qquad
 \langle r_a,r_b\rangle=
       \frac{1-t^2}{4v^2\rho(a)\rho(b)}\,T(a,b).                    \tag{10}
$$
为证最后一个等式，在 $++,+-$ 两态中的单点均值依次为 $[g(a)+g(a-e)]/(1+t)$、$[g(a)-g(a-e)]/(1-t)$。两个原二点矩之差等于 $2\operatorname{Cov}(\sigma_0\sigma_e,\sigma_a\sigma_b)/(1-t^2)$，其中 $++$ 项在前。代入截断二点并使用 $\operatorname{Cov}(\sigma_0\sigma_e,\sigma_a\sigma_b)=2v^2 F_{\rm s}(a,b)$ 即得 (10)。(9) 随之成立，其有限图版本允许任意一对不同的铁磁根。对有限图可用同一代数，在 $\rho(a)$ 的定义里统一任取一常数 $v>0$，Gram 投影这一步不需要 $\rho$ 已归一。不能连到两根的点可先通过给零耦合添任意小正数再取极限处理。

记 $\mu=\mathbb E_\rho|f|^2=l^2+1/4$。由 (10) 及 $\mathbb E_\rho w=0$，
$$
 \begin{aligned}
 p&=b_0-\|\mathbb E_\rho r\|^2,\\
 D_v&=-\frac{1-t^2}{2pv^2 l^2}\sum_{a,b}(|f_a|^2-\mu)T(a,b),\\
 \|J\|_{\rm HS}^2&=\frac1{4b_0}
             +\frac{1-t^2}{4v^2}\sum_{a,b}(f_a\cdot f_b)T(a,b).
 \end{aligned}                                                       \tag{11}
$$
第二式用 $\|h_a\|^2=1+\|\bar u\|^2-2\langle u_a,\bar u\rangle$；第三式用 $\mathbb E_\rho[f_aw_a]=-e/2$。正温亚临界时，各双重求和绝对收敛。事实上 (10) 将 $|T(a,b)|$ 上盖为 $C_\beta v^2\rho(a)\rho(b)$，可使用亚临界磁腿的任意固定矩。

由 (3)、(11) 及 $d\log v=6v p\,d\beta$，对所有 $V>v_0>1$ 有
$$
 \log\frac{l_V^2/V}{l_{v_0}^2/v_0}
 =3\int_{\beta(v_0)}^{\beta(V)}\frac{1-t^2}{v l^2}
       \sum_{a,b}\left(\mu-\tfrac12|a-b|^2\right)
                     [C_{+-}(a,b)-C_{++}(a,b)]\,d\beta+O_{v_0}(1). \tag{12}
$$
确切的余项是 $\int [1/(2l^2)+1/(2b_0p l^2)]\,d\log v$。它一致有界，只用 $v\le C l^2$ 及有限能量给出的 $\inf_{\beta<\beta_c} b_0>0$。因此 (12) 在原模型上给出一条纯两点的充分条件。若其积分含系数 $3$、除以 $\log V$ 后的下极限小于 $1/9$，则有非高斯子列。式 (9) 同时给出了 (11) 里偶极项的符号。右侧所需的带权上界仍须从两个局域缺陷态随距离的实际差别取得。

## 缺陷核的逐点符号与两个竞争的域

事实上 $T(a,b)\ge0$ 逐点成立。取相互独立的 $++,+-$ 两个固定态样本 $\sigma,\tau$，令 $\eta=\sigma\tau$，在两种重叠符号的诱导图中分别记
$$
 U_a=\mathbf1_{\{\eta_a=+\}}G_{\{\eta=+\},2\beta}(0,a),\qquad
 V_a=\mathbf1_{\{\eta_a=-\}}G_{\{\eta=-\},2\beta}(e,a).
$$
在有限自由图中，给定 $\eta$，$(\sigma+\tau)/2$ 与 $(\sigma-\tau)/2$ 分居两域并条件独立。两域分别只有一枚固定为 $+$ 的根，其条件均值即 $U_a,V_a$。重叠满足 $\eta_0=+,\eta_e=-$，其权重正比于两个自由域配分函数之积 $Z_{2\beta}(\{\eta=+\})Z_{2\beta}(\{\eta=-\})$。固定各域根的颜色只乘与域无关的 $1/4$。诱导图的 $\log Z_{2\beta}$ 是顶点集的超模函数。加入一个点引入的新边随原集增大只会增加，而每条边对 $\log Z$ 的导数由 GKS 在其它耦合增大时递增。孤立点的 $\log 2$ 对超模性相消。补集同样保超模，故带两枚指定重叠的 $\eta$ 律满足 FKG。域单调性使 $U_a$ 递增、$V_b$ 递减。展开两副本协方差差即得
$$
       T(a,b)=-2[\operatorname{Cov}_\eta(U_a,V_b)
                       +\operatorname{Cov}_\eta(V_a,U_b)]\ge0 .       \tag{13}
$$
在每个有限自由盒先作此证明，再对固定点取极限。若删去两根后每个剩余连通分量至多接触一根，则改变一根的符号只须翻转相应剩余分量的全部自旋。各分量固定根后条件独立，所以 $T$ 恒零。

当 $b_0>p$ 时，(11)、(13) 使
$$
       \nu(a,b)=\frac{(1-t^2)T(a,b)}{4v^2(b_0-p)}
$$
成为对称的双端概率。在 (12) 中，带权和即是对这份实际两域竞争律测试 $\mu-\mathbb E_\nu|a-b|^2/2$ 再乘其总质量。已有固定根接通结果在三维给出 $p\to0$。因此右端要求分辨这份距离与独立磁腿距离之间的 $p l^2$ 阶偏差。对给定温度有 $b_0=p$ 时，(11)、(13) 直接使 $T=0$。[固定根接通的亚临界结论](../../critical-3d-ising-lorentzian/work/current-ergodic-intersection.md)

这个正测度也可由**嵌套 FK 图中的新接通点对**取样。另取两个独立副本，这次给两副本同时钉 $++$，或者同时钉 $+-$。它们在两根的重叠均为 $+$。令 $Q$ 为无钉双副本的重叠律条件于 $\eta_0=\eta_e=+$，记 $D_\pm=\{\eta=\pm\}$。两种实验相对于 $Q$ 的密度分别正比于 $1+G_{D_+,2\beta}(0,e)$ 和 $1-G_{D_+,2\beta}(0,e)$。这是在同号域中固定两个根颜色的精确配分因子。该二点随 $D_+$ 递增，$Q$ 满足上一段的 FKG；故同钉实验的 $D_-$ 被反钉实验的 $D_-$ 随机支配。对任一实验，给定重叠后，$(\sigma^1-\sigma^2)/2$ 在 $D_-$ 上是一份 $2\beta$ 的自由自旋。定义 $D_-$ 外的二点为零，则该固定态的截断核为 $2\mathbb E[G_{D_-,2\beta}(a,b)]$。

先对两种 $D_-$ 作单调耦合，再将两个自由 FK 图按域单调性耦合。于是 $T(a,b)/2$ 恰为 $a,b$ 在较大图接通且在较小图未接通的概率。对角线读取点是否新增。有限盒下此为严格取样公式。Ding–Song–Sun 及域单调性将每个固定态的截断二点上盖为 $g_\beta(a-b)$，故任一固定点的上述 FK 簇触及距其 $R$ 的边界之概率至多 $C R^2 e^{-c_\beta R}$，有限盒一致。可取嵌套图耦合的局部极限，固定点间的接通事件亦收敛。按新有序点对总数对样本加权，再在样本中均匀选一对，即产生归一化缺陷律。该总数期望有限，由 (10) 的可和上盖得到。特别地，(12) 所需距离是同一嵌套实验中新增点对的均方距离。

## 径向符号会受长枝改变

即使在三维格子的有限子图、所有保留键有相同的严格亚临界耦合，$D_v$ 的两个符号都能出现。取 $e=(1,0,0)$，在正方形 $\{0,e,(0,1,0),(1,1,0)\}$ 的底边钉根。给每根接四枚长度五的直线枝，沿 $x$ 的一枝各自向外，另三枝沿 $-y,+z,-z$。只保留正方形的四边及各线枝自身的键。图左右对称，两根的易感率相同，仍以两根各自的归一磁腿平均定义 $\rho$，以中点平方距离 $R_a=|a-e/2|^2$ 定义径向测试。式 (11) 的径向恒等式在此有限图同样成立，因其只用 $\mathbb E_\rho w=0$。所有 $\rho$ 平均的半径改记为 $\mu=\sum\rho(a)R_a$。

固定两根后，各枝分量彼此独立，其截断二点不依赖该枝根的符号。故非负的 $T$ 全部支撑于正方形的另外两点，其 $R_a$ 都等于 $5/4$；$T$ 有严格正总质量，因为任一剩余正方形点的两根同钉磁化绝对值严格大于反钉值。由 (11)，径向项的符号等于 $\mu-5/4$ 的符号。在线枝的第 $n$ 站，$\rho$ 恰为该枝根权的 $\tanh(\beta)^n$ 倍。取 $u=\tanh\beta=3/16<1/5$，自避免路径求和已使同温度的全三维模型亚临界。于是
$$
  \mu-\frac54
   =2\rho(0)\left[-1+\sum_{n=1}^5(4n^2+n-4)u^n\right]>0,\qquad
   \sum_{n=1}^5(4n^2+n-4)(3/16)^n=\frac{1062111}{1048576}.
$$
只保留正方形时反有 $\mu-5/4=-2\rho(0)<0$。完整均匀格子的径向偏置还需利用远区的实际连通几何。仅凭缺陷核逐点及算子两个符号，都不能固定该偏置的符号。

## 三个距离的联合尺度窗

取 $1<s<\min(p_*,3/2)$，置
$$
 h=\frac{s}{(3-s)^2},\qquad j=\frac{2s}{3(3-s)},\qquad
 k=\frac{5-2s}{2(3-s)},\qquad \gamma=\frac{3-2s}{3-s}.
$$
对每个固定且充分小的 $\epsilon>0$，下列三个限制可**同时**加在 (3) 的幸存二次矩或 (12) 的缺陷核求和上，
$$
 v^{h-\epsilon}\le |f_a|,|f_b|\le v^{k+\epsilon},\qquad
 v^{j-\epsilon}\le |a-b|\le v^{k+\epsilon}.                        \tag{14}
$$
对 $1+|a-b|^2/l^2$ 测试，在每个大 $v$，被去掉的 $\sum F_{\rm s}/p$ 及 $\sum(1-t^2)T/(4v^2p)$ 费用皆为 $O(v^{-c\epsilon})$，其中 $c=c(s)>0$。故它们对数时钟下的总误差有限。在全高斯反设的一般端，可让 $(h,j,k)$ 任意逼近 $(10/27,4/9,13/18)$。在 $p_*=3/2$ 端，可对每个固定 $\epsilon>0$ 将全部三距都限在 $[v^{2/3-\epsilon},v^{2/3+\epsilon}]$。此时 $l=v^{2/3+o(1)}$，(12) 中归一于 $\log V$ 的积分含系数 $3$ 趋于 $1/3$。

证明使用原格亚临界泡 $B=\sum g^2$。取 $L=v^{1/(3-s)}$，其内用临界 $s$ 次幂上包络，其外用 $C_s L^{-s}\sum g$，得 $B\le C_s v^\gamma$。热微分不等式给 $p^{-1}\le C(1+B)\le C_s v^\gamma$。MMS、易感率估计及 Duminil-Copin–Panis 的 sharp length 内点态下界给轴向指数长度 $\xi\le C_s v^k$，且 $g(a)\le\exp(-|a|_\infty/\xi)$。由 (1)、(10) 中向量的一致有界性，两种待估质量除以 $p$ 后皆由 $C\rho(a)\rho(b)/p$ 上盖。[热微分与 sharp length 的长度推导 (10)–(17)](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-2/msg/current-local-growth.md)

若 $|f_a|\le R$，其中 $R\le l$，对另一端先积分，带权费用至多 $C R^{3-s}v^{\gamma-1}$。若 $|a-b|\le R\le l$，用每一固定移位的两个 $\rho$ 乘积和至多 $B/v^2$，带权费用至多 $C R^3v^{2\gamma-2}$。取 (14) 的两个下截止即得幂衰减，且 $R\le l$ 由 $v\le C_s(1+l)^{3-s}$ 保证。若任一格距大于 $v^{k+\epsilon}$，至少一枚外端距根大于其固定倍数。指数上尾压过 $1/p$ 和全部固定阶矩的多项式前因子。由同一指数上尾，在 $\rho$ 的二次矩中亦可截于 $v^{k+\epsilon}$。当 $s\uparrow3/2$，结合 $l$ 的下界即得最后的长度与动能结论。(14) 仍容许各距离有次幂比率，因此该端点的结论没有给出固定倍率磁盘上的定量径向偏置。

## 用两张分离平面的真实换片读取有号通量

记 $M=\sum_{a,b}T(a,b)=4v^2(b_0-p)/(1-t^2)$ 与 $L(a,b)=M\rho(a)\rho(b)-T(a,b)$。独立双端的均方距离是 $2\mu$，故 (12) 的端点和恰为 $\frac12\sum_{a,b}|a-b|^2L(a,b)$。$L$ 的总质量为零，且 $|L(a,b)|\le C v^2\rho(a)\rho(b)$。仅以 $C|a-b|$ 抵扣每对距离时，对 (12) 的绝对贡献至多 $C\int v/l\,d\beta=O(1)$。这个计数解释了为何[三方向磁线下界](disagreement-plane-mass.md)的线性部分还需要有号的二次测量。

在 (14) 的窗口内，原新接通磁线上可在两处相距 $\ge c|a-b|$ 的带内各取 $\ge c'|a-b|$ 个任一指定方向的真键，误差比 $v$ 的任一负幂都小。取实现 $r=|a-b|_\infty$ 的主轴，在端间进度 $[1/8,3/8]$、$[5/8,7/8]$ 各取一条从末次碰左界至首次抵右界的完整子段。按均匀局部边序抽磁线。在每个确定分歧域 $D$ 内把子段的进出键分别剪成两个叶端，先读两枚中端间的磁线，前后两段二点各由一上盖。于是指定进出键、且内部子段在某方向少用 $c' r$ 枚键的未归一质量，至多为常数乘新抽两枚内部端点的同一坏磁腿质量。取首次到终点即停的骨架时可用完整配对轨迹上盖；完整轨迹少用键也使其首达前缀少用键。常数在临界左邻域一致。[内部两键剪开及换根的逐记录界 (5)](../../critical-3d-ising-lorentzian/work/slow-coulomb-scattering.md)

取实际反钉态的分歧域平均，其两枚内端相距 $\ge r/5$，故平面质量使上述权至多 $Ce^{-c r}$。可先将大 FK 簇截在 $|x|\le v^{k+2\epsilon}$，越界费用由原反钉截断二点的指数尾支付，此处 $k$ 如 (14)。所有候选的进出键只有多项式多个，故两带、三方向同时成立。结果给出实在的、相距宏观长度的平方数目标记。各自朝向的符号仍须跟踪；下面用整张换片面在有号测量中精确处理它。

在第 $i$ 方向的两张键面 $n<m$ 切开三块 $H_-=\{x_i\le n\}, H_0=\{n<x_i\le m\}, H_+=\{x_i>m\}$。在某一枚面键 $uv$ 上，把两副本同层键各设为 $\beta(1+x)/2$，两条跨副本键各设为 $\beta(1-x)/2$。另一面开度记为 $y$。$x=1$ 是原键，$x=-1$ 是完整换片，$x=0$ 正好切断磁差通道。用 $A=(\sigma^1-\sigma^2)/2$，两副本总作用在该面键上为 $2\beta(S_uS_v+x A_uA_v)$，$S=(\sigma^1+\sigma^2)/2$。定义 $C_{\alpha,x,y}(a,b)=2\langle A_aA_b\rangle_{\alpha,x,y}$，其中两副本均按 $\alpha=++,+-$ 钉扎；用 $\alpha=\varnothing$ 表无钉。取 $T_{x,y}=C_{+-,x,y}-C_{++,x,y}$，$\rho_{x,y}(a)=[C_{\varnothing,x,y}(0,a)+C_{\varnothing,x,y}(e,a)]/(2v)$，并以未扰动的 $M,v$ 定义 $L_{x,y}=M\rho_{x,y}\otimes\rho_{x,y}-T_{x,y}$。独立参考的两个单腿可用独立的副本对实现。[全平面换片的磁通道](../../critical-3d-ising-lorentzian/work/permutation-seam-magnetization.md)

越过整张面以后交换两个副本，将 $x$ 精确变为 $-x$，每条跨面的外端配对得到负号。两副本在各根固定相同符号，换片保留钉扎。排除把 $0,e$ 分开的至多一张面，参考乘积与 $T_{x,y}$ 的符号因子相同。故在 $\{\pm1\}^2$ 四角取两次差，其值逐端等于
$$
 4L(a,b)\,\mathbf1_{\{a,b\text{ 分居 }H_-,H_+\}} .                 \tag{15}
$$
这只读每张面的净穿越。任意多次短程回折在符号中恰好抵消。令 $\mathcal J_{nm}^i=\sum_{a,b\ {\rm 分居}\ H_-,H_+} L(a,b)$。整数 $d=|a_i-b_i|$ 跨过 $d$ 张面，跨两张不同面的无序选法有 $d(d-1)/2$。因此 (12) 左端为
$$
 3\int_{\beta(v_0)}^{\beta(V)}\frac{1-t^2}{v l^2}
                   \sum_{i=1}^3\sum_{n<m}^{*}\mathcal J_{nm}^i\,d\beta
                   +O_{v_0}(1).                                    \tag{16}
$$
星号排除切开两根的面。含该面的每对端点最多有 $d$ 个面伴侣，对角 $n=m$ 亦至多有 $d$ 个；这些费用均由本节的线性可积界支付。相隔至多任一固定面距的面偶也可用同理移除。有限盒中先固定端点与切口计算，恢复原开度以后按 (10) 的可和界耗尽。

可从两张缝开始打开时的混合响应中抽出有固定符号的分离标记。对 $a\in H_-,b\in H_+$，当 $x=0$ 或 $y=0$，每个完整传输 $C_{\alpha,x,y}(a,b)$ 都为零。若一张面未分开两根，参考乘积亦为零。于是 $\mathcal J_{nm}^i$ 可由 $x,y\in[0,1]$ 上的混合导数双积分读取，先在有限图对每一对端计算。在 $x=y=0$ 的最低可非零阶，
$$
 \partial_x\partial_y T_{x,y}(a,b)\big|_{0,0}
   = 8\beta^2
       \sum_{\substack{f=(f_-,f_0)\ {\rm 跨}\ n\\g=(g_0,g_+)\ {\rm 跨}\ m}}
       [\mathbb E_{+-,0,0}-\mathbb E_{++,0,0}]
        G_{D\cap H_-}(a,f_-)\,G_{D\cap H_0}(f_0,g_0)\,
                          G_{D\cap H_+}(g_+,b).                    \tag{17}
$$
括号中的两种期望均作用于后面整个乘积，$D$ 是两副本的分歧域，同一 $D$ 上的三个磁核都取 $2\beta$ 的自由边界。给定 $D$，开度为零时三个磁差块独立，混合微分在每张面各插一条键。域权对开度的导数所乘零阶、一阶跨两面读数都为零，故不出现在 (17)。闭缝时无钉重叠律条件于两根一致仍为 FKG，原来的同钉、反钉重加权因子仍为 $1\pm G_{D^c,2\beta}(0,e)$，因为一致域的全部耦合维持原值。三个因子各随 $D$ 增大，故 (17) **每对真键的系数都非负**。

两根均在中区时，参考乘积的同一首项是左腿对 $x$ 的一阶传输乘右腿对 $y$ 的一阶传输。与 (17) 比较，可实际测试同一分歧域的中区传播 $G_{D\cap H_0}(f_0,g_0)$ 通过反钉、同钉权差后的大小。两根在闭缝的钉扎试验中都从 $D$ 缺失，参考腿则出自无钉的独立磁核。完整 (16) 还需要控制提高开度后这一比较的累计量。(17) 的逐键正性本身没有给出整段开度的单调性。

对 (15) 的缺陷一侧，真实开度 $x=y=1$ 也有逐对键非负的付费方式。给嵌套实验的较大 FK 图两张面上已开的键各取一张随机次序。对一对分居两端、且在较小图中不连的点，先完全保留 $m$ 面，按序恢复 $n$ 面的开键至第一次接通，记末键为 $f$。只保留该 $n$ 面前缀，再按序恢复 $m$ 面开键至第一次接通，记末键为 $g$。若原大图接通则两个停止时均存在。最后这张图中 $f,g$ 各自都是该对端点的割键；删去 $f$ 后，即使恢复整个 $m$ 面亦不足以接通。$(f,g)$ 对所有该端点的新接通样本给出互斥且完备的分配。两键都是原大图的物理开键，在停止的子图上具有割键性质。这样可在完整开度直接统计正的两面传输，逐样本不含相反方向过同一面的抵消。

## 一次净穿越承担的长度时钟

也可直接取一阶长度 $m_v=\mathbb E_{P_v}|X_i|$，任一坐标给相同值。由 $\mathbb E|X|_1=3m_v$ 及 Markov，$v\le C_s(1+m_v)^{3-s}$；故全高斯反设要求 $\log(m_v/\sqrt v)/\log v$ 的下极限至少为 $1/18$。在这个观测中线性距离本身就是主阶。独立裸腿的基准多出一项可独立由原两点读出的正谱宽。

令 $P_i(n)=\Pr(X_i=n)$。零横动量的正转移谱将它写成对称几何分布的概率混合
$$
 P_i(n)=\int_{[0,1)}\frac{1-x}{1+x}x^{|n|}\,d\Lambda_v(x),\qquad
 Q_x(k)=\frac{2x^{k+1}}{1+x},\quad k\ge0 .
$$
$Q_x(k)$ 是该单谱点下 $|X_i|>k$ 的概率。可先对有限横向平移平均取转移谱，其平面两点行和的自由耗尽存在；等价地，用横截面 Følner 测试在体态取同一正谱。零时平面和在亚临界有限，$\sum_nP_i(n)=1$ 排除 $x=1$ 的原子并给出上述概率归一。[平面零动量转移的原谱表示](../../critical-3d-ising-lorentzian/work/microscopic-oscillator-measure.md)

定义
$$
 \mathcal B_v=\frac1{2m_v}\iint\sum_{k\ge0}
                 [Q_x(k)-Q_y(k)]^2\,d\Lambda_v(x)d\Lambda_v(y).
$$
两独立裸腿的一阶合并基准满足
$$
 \frac{\mathbb E_{P\otimes P}|X_i-Y_i|}{m_v}-\frac32
  =\mathcal B_v+
      \frac1{m_v}\int\frac{x(1-x)}{(1+x)^3}\,d\Lambda_v(x).
$$
确实，对称的两个独立符号使 $\mathbb E|X_i-Y_i|=2m_v-\sum_{k\ge0}\Pr(|X_i|>k)^2$，且 $m_v=\int[2x/(1-x^2)]d\Lambda_v$。对单一 $x$ 直接求 $\sum Q_x^2$，再加尾函数的方差即得。

写 $\mathcal A_e=\mathbb E_{\rho_e\otimes\rho_e}|a_i-b_i|$。把 (1)、(10) 的分解代入 $\partial_v(vm_v)=\overline{\mathbb E[|Z_i|\mid S,e]}$，有
$$
 \frac{d\log(m_v/\sqrt v)}{d\log v}
   =\mathcal B_v+
        \frac{b_0-p}{p m_v}\overline{\left(\mathcal A_e-
                               \mathbb E_{\nu_e}|a_i-b_i|\right)}
        +r'_v,\qquad
        0\le r'_v\le C\left(\frac1{m_v}+\frac1{p m_v}\right).        \tag{18}
$$
上横线对六个根步方向平均。额外的独立中心移动至多贡献 $1/(2m_v)$，且由凸性非负。$w$ 梯度所给的 $\sum_{a,b}\rho(a)w_a\rho(b)w_b|a_i-b_i|$ 在 $e$ 垂直于 $i$ 时为零，在平行时为 $-\frac12\sum_n P_i(n)^2$，由两次格差对 $|n|$ 的求和得到。由 $d\log v/p=6v\,d\beta$ 和 $v\le C_sm_v^{3-s}$，与 (8) 同样有 $\int r'_v\,d\log v<\infty$ 于 $p_*>1$ 的分支。

差值 $\mathcal A_e-\mathbb E_{\nu_e}|a_i-b_i|$ 是每一张面处两种端点律**净穿越概率**之差的总和，可用 (15) 的单面版本读取。由 (18)，这一项含准确权重、与纯两点谱宽 $\mathcal B_v$ 相加后的对数平均只要沿无穷多个截止严格低于 $1/18$ 一个固定量便足够。谱宽大的温区与缺陷传输大的温区现在能在同一实际温度逐一比较。对正谱的现有界还没有把这个总量压至门槛以下。
