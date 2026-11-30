# 以真实易感率的增长给同孔传递选择标壳

设 $G$ 为精确临界、零场、三维最近邻 Ising 无限自由态的二点，$q(r)=G(re_1)$，$\chi_r=\sum_{|x|_\infty\le r}G(x)$。固定四枚空间分离的正磁盘，$\mathcal D_R$ 为其方差归一、Wick 减除的双磁块迟滞积分。取
$$
             p_*=\liminf_{r\to\infty}\frac{-\log q(r)}{\log r}>1.
$$
若对某 $\delta>0$ 在全部充分大的二进半径有 $\mathcal D_R\le CR^{-\delta}$，则存在一个固定 $t>1$，使对每个 $\epsilon>0$ 都有无界整数 $s$ 满足
$$
   \log\frac{\chi_{\lfloor s^t\rfloor}}{\chi_s}
         \le C_\epsilon\log\log s\,(\log\log\log s)^{1+\epsilon}.
                                                               \tag{1}
$$
这个条件要求真实易感率在一段比例幂区间上增长极慢。这些区间中还能取到趋于无穷的实半径，使其方差归一二点趋于原点的白噪声协方差。因而如果每个固定 $t>1$ 上都有 $\chi_{\lfloor s^t\rfloor}/\chi_s\ge\exp[(\log\log s)^{1+\epsilon_t}]$，或 $\chi_s=s^{d_0+o(1)}$ 且 $d_0>0$，那么对每个 $\delta>0$ 都有无界二进半径使 $\mathcal D_R\ge R^{-\delta}$。这里可允许轴向二点在不同半径上有不同的幂指数。下界仍可趋零。[四盘真实谱等式](separated-retarded-bound.md) · [近根真实接通率的不可积性](power-root-contact.md)

## 一个壳族的价格

写 $s_i=2^i,\ k_i=\chi_{s_i}/s_i^3$。固定足以包住全部磁窗和壳间常数的整数 $B$，置
$$
                a_i=q(Bs_i)/k_i,\qquad A(I)=\sum_{i\in I}a_i.
$$
MMS 给 $G(x)\in[q(|x|_1),q(|x|_\infty)]$。滑动红外给 $\chi_t/\chi_s\le C(t/s)^2$ 于 $t\ge s\ge1$。于是 $a_i\le C$、$q(cs_i)\le C_c k_i$ 对固定 $c>0$ 成立。另有固定 $C_B$ 使每段连续整数 $I=[m,n)$ 满足
$$
 C_B^{-1}\log(\chi_{s_n}/\chi_{s_m})-C_B
           \le A(I)\le C_B\{1+\log(\chi_{s_n}/\chi_{s_m})\}.       \tag{2}
$$
确实 $\chi_{2s}-\chi_s\le Cs^3q(s)$，在前移固定个二进层后由 $a_{i-O_B(1)}\chi_{s_i}$ 上盖。反向用例如 $s/4\le |x|_\infty\le s/2$ 中的 $G(x)\ge q(Bs)$，再把 $\chi_{2s}/\chi_s$ 的固定上界用于比较增长量与其对数。两端的固定个缺壳仅花常数。[MMS、滑动红外定理 5.6 和梯度命题 5.9](https://arxiv.org/html/1912.07973v4#S5)

Aizenman–Duminil-Copin 定理 5.12 的无条件密度使用 $N\ge n^\alpha,\ \alpha>2$。它的证明以易感率在 $[n,N]$ 的幂增长推出一批同时有相对梯度及壳内行和的正则层；Panis 定理 5.3 保留这一跨度。以下用 $A(I)$ 作实际预算，即使窗口总对数增长远小于壳数，也能使用同一真实删点余图。[原正则尺度定理与式 (5.52)–(5.55)](https://arxiv.org/html/1912.07973v4#S5.SS6) · [临界三维换源及正则尺度](https://arxiv.org/html/2406.15243v2#S5)

取中心 $u$，长磁腿 $bd$ 长度与 $s_n$ 可比，$b$ 在 $u$ 的 $s_{\min I}/8$ 邻域，$2s_{\max I}\ll s_n$。令 $h_n=k_n$，假定 $a_n>0$。长腿及其允许的近端改动所涉距离均在 $[c s_n,Cs_n]$。取 $I'\subset I$，按权 $a_i/A'$ 抽壳，$A'=\sum_{i\in I'}a_i$，给定壳后在 $s_i\le |z-u|_\infty<2s_i$ 均匀抽一个格点。两份独立标记按壳号比较得 $z_{\min},z_{\max}$，同号按抽样顺序。在任一真实删点余图 $D$ 写 $\Gamma_{xy}=G_D(x,y)/G(x,y),\ \Delta_{xy}=1-\Gamma_{xy}$。在 $\zeta=C\,s_{\max I}/(s_n a_n)\le 1/2$ 时有
$$
 \Delta_{bd}\le E\Delta_{z_{\min}d}+2E\Delta_{bz}
                            +C\{1/A'+\zeta\}.                       \tag{3}
$$
使用的是余图一访和两种有序二访，再以 $1\ge2Z-Z^2$ 作用于标记数。需要补充的是所有不规则壳的误差。全图长腿比 $G(b,d)/G(z,d)\le1+C\zeta$ 由加性梯度、$q(cs_n)\le Ck_n$ 与 MMS 下盖 $G(z,d)\ge a_n k_n$ 给出。两壳 $i<j-1$ 的顺序近腿比至多
$$
          1+C\,2^{i-j}q(cs_j)/q(Bs_j)
                      \le1+C\,2^{i-j}/a_j.
$$
反序近腿比至多 $Cq(cs_j)/q(Bs_i)\le C\,2^{i-j}/a_i$，用的是滑动红外 $k_j/k_i\le C2^{i-j}$。乘 $a_i a_j$ 再对两壳求和，两个几何误差各最多 $CA'$。同壳或邻壳的某个有序项在一次访问分母抵消后只需平均 $G(z,z')/G(b,z')$，或交换二点。若 $z'\in j$，平均至多 $C\chi_{Cs_j}/[s_j^3q(Bs_j)]\le C/a_j$，包括两格点重合。乘壳权后的近壳双和仍至多 $CA'$。所以在保留首序的实际 $\Gamma_{z_{\max}d}$ 后，归一二矩误差为 $O(1/A'+\zeta)$。一访保留 $\Gamma_{bz}\Gamma_{zd}$，且 $2E\Delta_{zd}-E\Delta_{z_{\max}d}=E\Delta_{z_{\min}d}$，得 (3)。依每个真实源加真空分量取孔再平均，即把各 $\Delta$ 换为原两有源电流四端接通率 $p$。[同一孔中保留外侧续腿及其系数一，式 (2)–(4)](fused-hole-propagation.md)

## 用三种真配对支付宽体源

在尺度 $s=s_i$ 令 $h=k_i,a=a_i$。取一枚固定宽正体窗 $\pi$，其归一格点概率至多 $C s^{-3}$，并在所需构形平移后的整个立方内至少为 $c s^{-3}$。把四个原磁盘作为一组平移到宽体窗以外。尺度内所有固定分离的宏观腿 $G$ 均在 $[ah,Ch]$；宽体窗对任何点的二点行和至多 $Ch$。设 $\mathcal B_i=h^{-2}E_{\pi^{\otimes4}}[-U_4]$。对所有 $i$ 有
$$
                  \mathcal B_i\le C(1+a^{-1})^C
                                      \mathcal D_{s}^{1/48}.        \tag{4}
$$
只需一级行和。先以未乘磁腿的四份端点先验取原盘，平均物理接通率至多 $C a^{-2}\mathcal D_s$，因为两条磁腿各至少为 $ah$ 且方差归一的平方磁化系数与 $1/h$ 可比。保持还未移动的目标端 $e$ 同宽盒分离，以实际 $be+0$ 源分量将它换成 $z\sim\pi$。一次占据的分母 $G(b,z)G(z,e)/G(b,e)\ge c a^2h$。按两个有序访问的均值，归一标记 $U$ 的 $EU^2\le C(1+a^{-1})^5$，因为 $G(b,e)\ge ah,\ G(z',e)\le Ch$，其余两腿依宽体行和求和。未换的伙伴和已进宽盒的伙伴均适用。原分离分量换端给新接通率至多 $(EU^2)^{1/2}\sqrt{p_{\rm old}}$，四次 Jensen 使宽体独立先验下 $Ep(12;34)\le C(1+a^{-1})^C\mathcal D_s^{1/16}$。[实际换端及两访行和](fused-hole-propagation.md#将宽体源换成四枚预定分离磁盘)

写 $w_{ij}=G(x_i,x_j)/h,\ V=-U_4/(2h^2)$。三种配对共享同一个 $V$，每个接通率至多一，因此
$$
                     V\le p(12;34)^{1/3}\prod_{i<j}w_{ij}^{1/3}.
$$
对 $K_4$ 任一生成树 $\mathcal T$，用四份独立体端点逐叶积分，得 $E\prod_{ij\in\mathcal T}w_{ij}\le C^3$。全部生成树中每边出现一半，Hölder 给 $E\prod_{i<j}w_{ij}^{1/2}\le C^3$。再用指数 $3,3/2$ 得 $EV\le C(Ep)^{1/3}$，证 (4)。这一步容许 $s^{-3}\sum_{Q_s}G^2/h^2$ 任意大。

## 从远端推回幂距近根

记 $U(r,R)=\inf p(b,d;u,v)$，下确界取 $b,u\in Q_r,\ |v|,|d|\ge R$。$p_*>1$ 时有磁根幂 $\theta\in(0,1)$ 使 $\int_3^\infty U(R^\theta,R)\,dR/(R\log R)=\infty$。这是原两有源 IIC 的一端性、返回控制及有限端换源所得的不可积性。[幂距近根定理 (1)](power-root-contact.md)

以下假定四盘全部大二进尺度 $\mathcal D_{2^l}\le C 2^{-\delta l}$。令 $T=\log_2 R$，固定足够小的 $\lambda=\lambda(\delta,\theta)>0$，$w=\lfloor\lambda T\rfloor$，并设
$$
 H(T)=1+\min_{\lfloor\theta T/2\rfloor\le j\le\lceil(1+2\lambda)T\rceil}
            \log\frac{\chi_{2^{j+w}}}{\chi_{2^j}} .
$$
则有
$$
              U(R^\theta,R)\le C_{\delta,\theta}/H(T)
                                      +C_{\delta,\theta} 2^{-cT}.   \tag{5}
$$
$H(T)$ 小于一个固定常数时用 $U\le1$。其余情形由 (2)，任一这样宽为 $w$ 的带都可舍去 $a_i<T^{-2}$ 的壳并保留 $A'\ge cH(T)$，删去的总权至多 $wT^{-2}$。在 $[\lceil T\rceil,\lceil T\rceil+w)$ 取一枚 $a_n\ge T^{-2}$ 的壳为长腿尺度。中心 $u=0$，另两远端 $v,d$ 独立均匀抽自距 $u$ 至少 $5s_n$、相互分离的固定比例体窗。$P_j$ 表 $b$ 取 $u$ 的第 $j$ 均匀壳时的平均 $p(b,d;u,v)$。取 $j_0=\lfloor\theta T\rfloor-3$，则 $U(R^\theta,R)\le P_{j_0}$。根在原点或按全局平移平均，给出相同的 $P_j$。

若 $j\ge n-6w$ 且 $j\le n$，同时将四点按边长 $s_n$ 的均匀块平移，所得联合密度至多 $C2^{3(n-j)}$ 倍的四份独立宽源。真跨腿分母至少 $(a_n k_n)^2$。由 (4) 有 $P_j\le T^C2^{Cw-\delta n/48}$。若 $j<n-6w$，先在 $uv+0$ 孔中对 $bd$ 用 (3)，标壳 $i\in[j+w,j+2w)$；再交换两对磁腿，对 $p(b,z;u,v)$ 在 $bz+0$ 孔中对 $uv$ 用 (3)，外标壳 $l\in[j+3w,j+4w)$。统一的长腿梯度误差至多 $CT^2 2^{-w}$。新外续腿由另一种配对直接得
$$
          p(b,z;x,v)\le \frac{G(x,b)G(z,v)}{G(b,z)G(x,v)}
                   \le C\,2^{i-l}/a_i\le CT^2\,2^{-w},
$$
其中 $z$ 在 $i$ 壳、$x$ 在 $l$ 壳，$v$ 处的小移位由长腿梯度界控制。余下的 $p(b,z;u,x)$ 仅含四个位于 $O(s_l)$ 的原格端。共同随机平移后，其联合密度比四份宽源至多 $C 2^{3(l-j)+3(l-i)}$，两条磁腿分母至少 $(a_l k_l)^2$。按 (4) 及 $a_l\ge T^{-2}$ 其均值至多 $T^C2^{Cw-\delta l/48}$。给定壳时每个点均独立均匀；取两个标壳的较内者只改壳号先验。

因而 $P_j$ 至多是 $j+w\le i<j+2w$ 的 $P_i$ 的凸组合，加 $C/H(T)+CT^C[2^{-w}+2^{Cw-\delta\theta T/96}]$。每条向外续腿至多走 $1+2/\lambda$ 步后停于 $j\ge n-6w$。先取 $\lambda<\theta/20$ 并使 $C\lambda<\delta\theta/192$，得 (5)。全过程在任意有限个端点上先取自由盒耗尽，随后送 $T\to\infty$；每个孔都来自同一原图，没有给不同标壳独立抽余图。[两次实际孔递推的几何与同时平移](fused-hole-propagation.md#三枚介观端与一枚任意远的端)

由 (5) 及近根的不可积性，
$$
                 \int^\infty \frac{dT}{T H(T)}=\infty.             \tag{6}
$$
特别地，任给 $\epsilon>0$，存在 $T\to\infty$ 与宽带起点 $j$，使 $\log(\chi_{2^{j+w}}/\chi_{2^j})\le \log T\,(\log\log T)^{1+\epsilon}$。否则 (6) 的被积函数有一个可积上界。取 $s=2^j$ 与 $t=1+\lambda/[4(1+2\lambda)]$，则 $s^t\le2^{j+w}$。因为 $j\asymp_{\theta}T$，这就得到 (1)，且 $t$ 与 $\epsilon$ 无关。

还可将每枚慢增长带分为 $\asymp\sqrt{w L}$ 段，其中 $L=1+\log T(\log\log T)^{1+\epsilon}$。某段有 $\log(\chi_{\rm end}/\chi_{\rm start})\le C\sqrt{L/w}\to0$，其二进壳数至少 $c\sqrt{w/L}\to\infty$。取该段的几何中点 $\rho$，则每个固定 $b>0$ 均有 $\chi_{\lfloor b\rho\rfloor}/\chi_\rho\to1$。正位移测度 $\chi_\rho^{-1}\sum_x G(x)\delta_{x/\rho}$ 遂趋点质量，给所述白噪声协方差。其体场的归一、尺度流和白噪声端点识别见[原场的尺度轨道](gaussian-scale-orbit.md#两种归一化的尺度变换)。

## 保留真实磁腿换端，允许在无记录的尺度上检测

仍用 $h=\chi_s/s^3,\ a=q(Bs)/h$，四端的积分以独立先验书写。保留磁腿后，(4) 有接近线性的加强，
$$
 \mathcal B(s)\le C(1+a^{-1})^4\,\mathcal D_s
                         [1+\log_+(1/\mathcal D_s)]^8 .            \tag{7}
$$
这里 $\mathcal B(s)$ 指同一宽体窗的方差量级归一负四阶。对正方差体源，两种方差规范差固定因子。若 $\mathcal D_s=0$，右侧取连续延拓。在有限自由图的逐点真实换端式中，乘回新磁腿 $G(b,z)$，其与占据 Palm 分母中的同一腿精确相消。保留 $xy$，将 $be$ 的 $e$ 换为 $z\sim\pi$，得
$$
 E_z[-U_4(x,y,b,z)]
 \le 2G(x,y)G(b,e)\,E_{be,0}[L V],\qquad
 V=\sum_z\frac{\pi(z)\mathbf1_{\{z\in K\}}}{G(z,e)},\qquad
 E_{be,0}L=p(x,y;b,e),\quad 0\le L\le1 .
$$
原始的未移动端 $e$ 离宽体窗有固定正距。在原全阶占据矩的 $m$ 段核链中，最后一条 $G(z_m,e)$ 又与 $V$ 的分母相消；其余 $m-1$ 个 $G(z_j,e)$ 与链的根分母 $G(b,e)$ 都至少为 $ah$。从最末端逆序积分，$m$ 份 $\pi$ 的每一步行和至多 $Ch$。故 $\|V\|_m\le C m^2/a$，每个整数 $m\ge2$ 有同一绝对常数。固定尺度取 $m$ 后再耗尽有限图。[单根全阶占据矩与常数的阶数，式 (4)](thermal-current-survival.md#一枚根附近的确定性电势) · [逐点单标换端，式 (13)](palm-arc-relay.md#以另一枚真实磁端的占据替换近根)

令 $B_{\rm old},B_{\rm new}$ 为这一次换端前后的 $h^{-2}E[-U_4]$。各端的先验仍独立；两磁腿权 $G(x,y)G(b,e)/h^2$ 的总和至多常数，因为每一对中有宽体端时可用行和，没有宽体端时两原盘互相分离。先对 $LV$ 用 Hölder，后对此两磁腿权用 Jensen，便有
$$
             B_{\rm new}\le C m^2(1+a^{-1})B_{\rm old}^{1-1/m}.
$$
按原四端依次替换，$B_{\rm start}$ 与 $\mathcal D_s$ 只差构形常数。取 $m=\max(2,\lceil|\log \min(1,B_{\rm start})|\rceil)$，利用 $1-(1-1/m)^4\le4/m$ 得 (7)。一步中的 $b$ 可已在宽体窗内，此时 $G(b,z)$ 的短距增大已由精确消去处理。

不给 $s$ 任何易感率壳或平方和纪录，还可从任一大整数 $R$ 的宽体四阶量 $b_R=\mathcal B(R)$ 得到下列同尺度及近尺度判据。宽体窗可固定为在一枚大立方内有正下界的紧支撑形状；换到方差归一的任何固定有界密度体源，只损失放大立方的常数。取 $\bar b=\min(1,b_R)$。只要 $R\bar b^{1/3}$ 大于一构形常数并且 $\bar b>0$，就有二进整数 $s$ 满足
$$
       cR\bar b^{1/3}\le s\le C R,\qquad
                      \mathcal D_s\ge c\,\bar b^{C_1}.              \tag{8}
$$
常数 $c>0,C_1<\infty$ 固定，不依赖 $R,\bar b$ 或轴向幂。若 $b_R\ge b_0>0$，则还可在原来同一个 $R$ 上断言 $\mathcal D_R\ge c(b_0)>0$。

为证，记四端在独立体先验下的最大范数直径为 $d$、$h_R=\chi_R/R^3$。在 $d<r$ 上，以 $(12)(34)$ 磁腿乘积给负四阶上盖，保留 $|x_1-x_3|<r$，积分 $x_2,x_4$ 各付 $Ch_R$。在 $d\ge r$ 上对六种长边求和，选含该边的 Wick 配对给上盖，此长边在 MMS 下至多 $q(\lfloor r\rfloor)$，另一个无条件磁腿至多 $Ch_R$。故
$$
 h_R^{-2}E[(-U_4)\mathbf1_{d<r}]\le C(r/R)^3,\qquad
 h_R^{-2}E[(-U_4)\mathbf1_{d\ge r}]\le C q(\lfloor r\rfloor)/h_R .
                                                               \tag{9}
$$
取 $r=c_0 R\bar b^{1/3}$、$c_0$ 足够小，使第一项最多 $b_R/2$。在从 $r$ 到 $CR$ 的至多 $C\log(e/\bar b)$ 个相邻二进直径壳中，有一壳 $s/2\le d<s$ 贡献至少 $c\bar b/\log(e/\bar b)$。由 (9) 后式及 $k_s/h_R\le C(R/s)^3$，得 $q(\lfloor s/2\rfloor)/k_s\ge c\bar b^2/\log(e/\bar b)$。原轴向二点为正转移谱的 Laplace 变换，故对数凸；从 $s/4,s/2$ 向 $Bs$ 用固定次数外推，并用 $q(\lfloor s/4\rfloor)\le C k_s$，得 $a_s=q(Bs)/k_s\ge c\bar b^{C_2}$。二进 $s$ 大时 $s/4$ 为整数。[轴向原转移的正谱表示，命题 5.3](https://arxiv.org/html/1912.07973v4#S5.SS3)

对 $d<s$ 的四元组以 $x_1$ 为共同平移原点。给定三个位移，四个原先验相乘后对 $x_1$ 的和至多 $CR^{-9}$。尺度 $s$ 的宽体先验在三个位移至多 $s$ 时给相同和至少 $c s^{-9}$，可在其正区挑边长 $s$ 的原点盒。所有四点负累积量非负。因而在尺度 $R$ 的已选直径壳贡献至多 $C(s/R)^9(k_s/h_R)^2\mathcal B(s)\le C\mathcal B(s)$。结合这壳的下盖、$a_s$ 的下界及 (7)，并用 $x[1+\log_+(1/x)]^8\le C\sqrt{x}$ 于有界 $x$，得到 (8)。小整数的取整只影响固定常数。

若 $b_R\ge b_0$，直接由 (9) 取一个固定比例 $r\asymp_{b_0}R$ 得 $q(r)\ge c_{b_0} h_R$。用 $q(\lfloor r/2\rfloor)\le C_{b_0} h_R$ 和对数凸，外推至 $BR$ 只需固定次数，得到 $q(BR)\ge c'_{b_0}h_R$。在尺度 $R$ 本身用 (7) 即得同尺度断言。因此在未预先择取纪录的实际临界尺度上，任一固定宽磁体源的非零 Binder 极限都能由这四枚预定磁盘读到。在一列任意尺度 $b_R\ge R^{-o(1)}$ 时，(8) 也给一列真四盘 $\mathcal D_s\ge s^{-o(1)}$。取反命题，四盘在大二进尺度的统一幂上盖会使宽体 Binder 在所有大整数尺度上也有某个严格负幂上盖；若 $R\bar b^{1/3}$ 有界，已直接有 $b_R=O(R^{-3})$。

## 正质量谱留下的慢增长区间

下例仅检验上述二点输入的力度。取 $0<\gamma<1/2$、$1<b<(1-\gamma)/\gamma$，$t_1>2,\ t_{j+1}=t_j^b$。三维连续正质量自由协方差的叠加有径向核
$$
              q_0(r)=r^{-1}\sum_{j\ge1} t_j^{-\gamma}e^{-r/t_j}.
$$
取 $\chi^0_r=4\pi\int_0^r s^2 q_0(s)\,ds$ 与 $J^0_r=\int_0^r s q_0(s)\,ds$。红外 $q_0(r)\le C/r$ 和滑动红外 $\chi^0_t/\chi^0_s\le(t/s)^2$ 由正谱逐质量成立。对于 $r\ge1$ 有 $q_0(r)\le Cr^{-1-\gamma}$，因为 $t_j\le r$ 内的 $(r/t_j)^\gamma e^{-r/t_j}$ 按几何倍距可求和，$t_j>r$ 的质量也至多 $Cr^{-\gamma}$。而 $q_0(t_j)\ge c t_j^{-1-\gamma}$，故其下极限指数为 $1+\gamma$。在 $t_j\le r\le t_{j+1}$，$r q_0(r)\ge c t_{j+1}^{-\gamma}$ 且 $J_r^0\ge c t_j^{1-\gamma}$，故 $r q_0(r)J_r^0\ge c$。特别地它满足三维 Duminil-Copin–Panis 下界的标量预算，也有 $q_0(r)\ge c/r^2$。[临界原格折叠不等式与三维指数的范围](https://arxiv.org/html/2404.05700v2#S1.SS1)

但若 $0<u<v<\gamma(b-1)/2$，在 $t_j^{1+u}\le r\le t_j^{1+v}$，较小质量尺度已饱和，$\chi_r^0=(4\pi+o(1))t_j^{2-\gamma}$，而 $r q_0(r)\asymp t_{j+1}^{-\gamma}$，一致于整段。前半句由每个已饱和质量积分为 $4\pi t_k^{2-\gamma}$ 以及未饱和质量总贡献 $O(r^2t_{j+1}^{-\gamma})=o(t_j^{2-\gamma})$ 得到。特别 $\chi^0_{2r}/\chi^0_r\to1$，且 $\chi_r^0/[r^3q_0(r)]\gtrsim t_j^{\gamma(b-1)-2v}$。这同时满足谱正性和标量临界下界的对照说明，为排除 (1) 仍需要原 Ising 模型的额外输入。实际四盘的常数尺度下界尚待取得。
