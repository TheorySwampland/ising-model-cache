# 无正则变差假设的原磁压端点与尺度占比

令 $P$ 为零场临界原模型的单位体积磁压差，$H_R=P^{-1}(R^{-3})$，$b_R$ 为入口窗的方差一系数，$K_R=R^3P(b_R)$。用热窗 $g(x)=e^{-|x|^2/2}$ 定义
$$
 V_R=H_R^2\operatorname{Var}\!\sum_xg(x/R)\sigma_x,\qquad
 A(R)=R^{-5}\operatorname{Var}\!\sum_xg(x/R)\sigma_x .
$$
热窗方差与 $b_R^{-2}$ 可比。已知 $V_R\le C$，在任何 $K_R\le M$ 的半径上 $V_R\ge c_M>0$；反之 $V_R\ge c>0$ 给出 $K_R\le M(c)$。这是磁压凸性、GHS 倍率界和立方体平铺界的直接推论。[单位磁压归一化](pressure-normalization.md)

## 原格两磁场之间的压力增长

固定 $M<\infty$。存在 $c_M,C_M>0$，对一切 $R\ge S\gg_M1$，记 $h=H_R,\ u=H_S$，有
$$
 \boxed{\quad
 \frac{P(u)}{P(h)}\ \ge\ c_M V_R^{3/5}
       (u/h)^{6/5}\exp\!\left(C_M\int_S^R
                  \mathbf 1_{\{K_r\le M\}}\frac{dr}{r}\right).\quad}       \tag{1}
$$
所需原尺度输入为轴向正拉普拉斯轮廓 $D(r)$ 与全宽壳比较：
$G(ne_1)=D(n)/n+O(n^{-3})$，正距离连续协方差识别由 $D(sr)/D(r)$ 给出，$D$ 非增，且 $D(r)\asymp\chi_r/r^2\asymp A(r)$。壳比较也给出固定倍率的比具有统一上界。[轴向轮廓](axial-dilation-ratio.md) · [全宽壳比较](../../critical-3d-ising-uniqueness-source-flow/work/separator-scale-rigidity.md)

先注意 $K_{r_i}\le M$ 的序列不能趋于无质量高斯自由场。若入口归一化切场是该自由场，一固定正窗在扩大到 $L$ 后的方差等于 $cL^5$。原零场正窗的对数母函数在单位源下受 $C L^3 K_{r_i}$ 控制：用外包立方体、FKG 拼块及 GHS 的固定倍率界，然后对固定 $L$ 传极限。高斯公式给 $cL^5/2\le CML^3$，矛盾。这只用到所选半径上的压力。[无质量端点与平铺](susceptibility-endpoint.md)

因此在所有充分大的 $K_r\le M$ 半径上都有
$$
               \log D(r/2)-\log D(2r)\ge\delta_M>0 .                   \tag{2}
$$
否则取违反序列的场律极限，归一化轴轮廓在 $[1/2,2]$ 内为常数。其正拉普拉斯表示强迫全部非接触谱在零质量；全宽壳比较及平面删键的滑动正幂下界保证非接触协方差非零且不带接触项。其协方差为纯无质量核，故由本单元采用的无质量自由场刚性，它是上段已经排除的自由场。[端点场的识别](susceptibility-endpoint.md)

由单调性，(2) 左侧在所有半径非负。对 $\log r$ 积分，两边界各只留下长度 $2\log 2$ 的积分，故
$$
 \delta_M\int_S^R\mathbf 1_{\{K_r\le M\}}\frac{dr}{r}
   \le 2\log 2\,\log\frac{D(S/2)}{D(2R)}
   \le C+2\log 2\,\log\frac{A(S)}{A(R)} .
$$
第一式也可对非负 Stieltjes 测度 $-d\log D$ 用 Fubini 直接得到，适用于短区间。现在使用精确恒等式
$$
 \frac{A(S)}{A(R)}=\frac{V_S}{V_R}
          \left[\frac{P(u)/P(h)}{(u/h)^{6/5}}\right]^{5/3}
$$
及 $V_S\le C$，得到 (1)。

例如，若 $K_R\le M_0$ 且 $P(u)/P(h)\le B(u/h)^{6/5}$，则 $[S,R]$ 内 $K_r\le M$ 的**总对数长度**至多 $C(M,M_0,B)$，与两端宽度之比无关。若沿区间 $u/h\to\infty$、$K_R\le M_0$，且 $K_r\le M$ 占至少固定比例 $\theta>0$ 的对数长度，则 $P(u)/P(h)\gtrsim (u/h)^{6/5+\epsilon_M\theta}$，因为 $\log(R/S)=\tfrac13\log[P(u)/P(h)]\ge\tfrac13\log(u/h)$。这允许其余尺度的 $K_r$ 无界。

## 每一个有限压力局部轮廓都越过端点

取任意 $R_j\to\infty$、$\sup_j K_{R_j}<\infty$，写
$$
   \Pi(t)=\lim_j\frac{P(tH_{R_j})}{P(H_{R_j})},\quad t>0,\qquad
   Y=\lim_j H_{R_j}\sum_x\sigma_x\,\delta_{x/R_j}.
$$
总可进一步抽取此种联合极限，磁压轮廓在正紧区间局部一致收敛。其凸性及 $P(th)/P(h)$ 的一次与二次幂界保证 $\Pi$ 严格递增、$\Pi(1)=1$ 且值域为 $(0,\infty)$。令 $W(s)=\operatorname{Var}Y(g(\cdot/s))$，则 $W(1)>0$。对每个 $t>0$ 取 $s=\Pi(t)^{-1/3}$。单位磁压在 $sR_j$ 的归一场为 $tY(\cdot(\,\cdot/s))$ 的场律，意即其对测试函数 $f$ 的读数为 $tY(f(\cdot/s))$。特别
$$
            V(s):=t^2W(s)=\lim_j V_{sR_j}\le C.                         \tag{3}
$$
此等式来自 $H_{sR_j}/H_{R_j}\to t$，后者由单调性与 $\Pi$ 的严格递增性夹出。

写 $F(s)=W(s)/s^5$。二点谱表示给出
$$
   F(s)=c s^{-2}+\int_{[0,\infty)} k(sm)\,d\rho(m),\qquad
   k(z)=c'\int_0^\infty v e^{-v^2/4-zv}\,dv
$$
（$c\ge0,c'>0$）。因此 $F$ 非增，且 $s\downarrow0$ 时它的极限在 $(0,\infty]$。有
$$
   \frac{\Pi(t)}{t^{6/5}}=\left(\frac{F(s)}{V(s)}\right)^{3/5},
   \qquad
   \boxed{\displaystyle\lim_{t\to\infty}\frac{\Pi(t)}{t^{6/5}}=\infty.}       \tag{4}
$$
若 $F(0+)=\infty$，结论由 (3) 得到。若 $F(0+)<\infty$，谱必须没有接触项且总质量有限非零。此时将 $Y$ 在 $s\downarrow0$ 伸缩后重作热窗方差一归一，所有极限的二点核都是纯无质量核，因为正距离的谱积分 $\int e^{-s m |z|}d\rho(m)\to\rho([0,\infty))$，并在原点附近由可积的 $C/|z|$ 控制。故这些极限都是无质量高斯自由场。假如某列 $s_i\downarrow0$ 仍有 $V(s_i)\ge v>0$，逐个在 (3) 的原格实现列上选取足够晚的半径，便得到 $K$ 一致有界的原格序列实现此自由场，与 (2) 前面的排除矛盾。因此此时 $V(s)\to0$，(4) 仍成立。结论逐个适用于有限压力局部轮廓；它不把 $t\to\infty$ 与原格子列极限任意互换。

特别地，只要 $\liminf K_R<\infty$，便有
$$
 \lim_{t\to\infty}\limsup_{h\downarrow0}
             \frac{P(th)}{t^{6/5}P(h)}=\infty.
$$
在任一有界压力实现列上，已排除所有大 $t$ 端点商有有限下极限的局部轮廓，包括纯 $t^{6/5}$ 轮廓。无需预知临界等温线有磁指数。

## 最大窗口方差处的等温线斜率

设 $V_*:=\limsup_{R\to\infty}V_R>0$，取任一达到它的联合极限。相应 $W(1)=V_*$ 且 (3) 给出 $t^2W(\Pi(t)^{-1/3})\le W(1)$ 对所有正 $t$ 成立。此处 $F(s)$ 严格递减；若在一点倍率间取等，谱表示只允许纯无质量核，又与起点有限压力矛盾。当 $t>1$ 时 $s<1$，遂有
$$
                 \Pi(t)>t^{6/5},\qquad
                 \Pi'(1)=\frac{6W(1)}{W'(1)}\ \in (6/5,2).             \tag{5}
$$
第二式由 $t=1$ 是 (3) 的最大点求导。导数取极限可用 GHS：$m=P'$ 递增且凹，$0\le hP''(h)\le P'(h)$；故归一化轮廓的一阶导数在正紧区间一致有界且等度连续。二点 Fourier 公式中 $s^{-3}W(s)$ 的每个非接触项均正比于 $\int |\widehat g(k)|^2s^2/(|k|^2+s^2m^2)\,dk$，导数严格为正；且 $F'(1)<0$ 因谱并非纯无质量，故 $3<W'(1)/W(1)<5$。整个最大点联合聚集紧集上，(5) 的两个导数端点都有一致正间隔，每个固定 $t>1$ 的首个不等式也有一致正间隔。于是 $\liminf K_R<\infty$ 已强迫 $\limsup_{h\downarrow0}hP'(h)/P(h)>6/5$。这里没有断言全体小磁场上存在斜率极限。

## 原轴指数的两侧检验

记 $p_*:=\liminf_n[-\log G(ne_1)]/\log n$，令 $d_M$ 是集合 $\{r:K_r\le M\}$ 的下对数密度，即 $\liminf_{R\to\infty}(\log R)^{-1}\int_1^R\mathbf1_{\{K_r\le M\}}dr/r$。将 (2) 的积分固定在一个足够大的左端，得到
$$
                        p_*\ge1+c_M d_M .
$$
故固定压力门槛只要占有正下对数密度，即可排除下端点；未经过该门槛的尺度允许任意大的压力。此推导没有使用仓内的反泡下界。

在另一侧，令 $Z_R=\chi_R/R^{3/2}$，
$\gamma=\limsup_{R\to\infty}\log(K_R Z_R^{2/3})/\log R$。则
$$
 0\le\gamma\le5/6,\qquad
             \frac23(3/2-p_*)\le\gamma,\qquad
             p_*\le1+\frac5{10+9\gamma}.
$$
特别，$\gamma>0$ 当且仅当 $p_*<3/2$。若同一固定窗的 $K_R\ge R^\alpha$ 在无穷列成立，由 $Z_R\to\infty$ 有 $p_*\le1+5/(10+9\alpha)$。它与正下对数密度条件可同时使用。

事实上 $h=b_R$ 时由 $P(h)\le h m(h)$ 得 $m(h)/h^{1/3}\gtrsim K_R Z_R^{2/3}$，此处 $m=P'$。又 $b_R\gtrsim R^{-5/2}$ 且 $m\le1$，所以 $\gamma\le5/6$，且磁化指数 $a_M=\liminf_{h\downarrow0}\log m(h)/\log h\le1/3-2\gamma/5$（$\gamma=0$ 时用临界均场下界）。对 $p_*>9/7$ 代入仓内已接入的 Aizenman–Fernández 比较 $a_M\ge(7p_*-9)/(9p_*-9)$ 得右侧显式界；$p_*\le9/7$ 时由 $\gamma\le5/6$ 亦满足。最后在实现 $p_*$ 的轴点列上，$\chi_R\gtrsim R^3 G(Re_1)$，且 $K_R\gtrsim1$，给出 $\gamma$ 的下界。[磁化指数比较及适用范围](majority-decay-exponent.md)

用原宽上的 $b_R\asymp R^{-9/4}Z_R^{-1/2}$ 可加强只含 $K_R$ 的指数估计。若 $K_R\ge R^\alpha$ 在无穷列成立，则 $\alpha\le3/4$，因为 $P(b_R)\le b_R$ 且 $Z_R\ge1$ 于所有晚半径。沿该列有
$$
 \frac{m(b_R)}{b_R^{1/3}}\gtrsim R^\alpha Z_R^{2/3}
           \gtrsim b_R^{-4\alpha/9}.
$$
第二步只需 $2/3\ge2\alpha/9$。故 $a_M\le1/3-4\alpha/9$，上段磁化比较给出
$$
                      p_*\le 1+\frac1{2(1+\alpha)} .
$$
在 $p_*\le9/7$ 的范围，由 $\alpha\le3/4$ 同样成立。

这些结论也可以免去格点观测，改用同一模型的临界等温线。令 $q_0=\liminf_{h\downarrow0}\log P(h)/\log h$，无需存在磁压幂律。用严格单调且连续的高斯窗系数 $d_R$ 取代 $b_R$（二者常数倍可比，GHS 给 $P(d_R)\asymp P(b_R)$）。由于 $d_R$ 遍历全部小正场、$\log(1/d_R)\asymp\log R$，以及 $P(d_R)/d_R^{4/3}\asymp K_R Z_R^{2/3}$，由上面的 $\gamma$ 两侧界即得
$$
                   q_0<4/3\quad\Longleftrightarrow\quad p_*<3/2 .
$$
若全尺度 $K_R=R^{o(1)}$，可进一步在绝对指数上确定 $q_0=6/(6-p_*)$：沿任意原列有 $\log P(d_R)=-3\log R+o(\log R)$；壳比较给 $\log(1/d_R)/\log R=3+[\log G(Re_1)]/(2\log R)+o(1)$。取下极限即可。特别在 $p_*=3/2$ 分支，$\gamma=0$、$Z_R\ge1$、$K_R\gtrsim1$ 已保证该亚幂约束；边际全尺度增益和 $p_*$ 定义又给 $G(Re_1)=R^{-3/2+o(1)}$。因而该分支在所有小场满足 $P(h)=h^{4/3+o(1)}$，而振幅 $P(h)/h^{4/3}$ 仍趋于无穷。[原格磁化指数估计的依据](majority-decay-exponent.md) · [Aizenman–Fernández 的磁化不等式](https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf)
