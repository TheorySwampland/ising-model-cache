# 在同一张稀疏格线网上恢复完整磁源压力

在题面的临界自由态中写 $Y_R(f)=b_R\sum_x f(x/R)\sigma_x$，$b_R=b(1/R)$。采用原二点严格幂 $G(x)\le C(1+|x|)^{-1-\eta}$ 及 $\chi_R\le CR^{2-\eta}$，缩小指数以取 $0<\eta<1/2$。这些幂界的两条仓内推导各有待独立复核的四点输入。[严格幂及其依赖](susceptibility-power-bound.md) · [另一条绝对幂推导](strict-record-power.md)

在横向格 $\mathbb Z^2$ 上取与自旋独立的 iid 均匀标记 $U_u\in[0,1]$。给定固定 $\tau>0$，在所有足够大的实半径取
$$
 p_R=R^3 b_R^2/\tau,\qquad I_u(R)=\mathbf1_{\{U_u\le p_R\}},\qquad
 L_R(f)=\frac{b_R}{p_R}\sum_{u\in\mathbb Z^2,z\in\mathbb Z}
             I_u(R) f(u/R,z/R)\sigma_{(u,z)} .                       \tag{1}
$$
每次保留或删除整条真实格线。由 $b_R^2\asymp1/(R^3\chi_R)$，$p_R\to0$，横截面 $R^2$ 上的平均保留数 $H_R=p_RR^2\gtrsim R^\eta$。同一份标记用于所有观察宽度。记 $\ell=\sum_{n\in\mathbb Z}G(ne_3)$，严格幂保证 $1\le\ell<\infty$。

几乎每一张标记图 $U$ 固定后，对任意实 Schwartz 源 $f,g$，只对原自旋取期望 $E_\sigma$，有
$$
 \log E_\sigma e^{Y_R(g)+L_R(f)-Y_R(f)}
  =\log E_\sigma e^{Y_R(g)}
        +\tfrac12\tau\ell\int_{\mathbb R^3} f(x)^2\,dx+o(1),
                    \qquad R\longrightarrow\infty .                  \tag{2}
$$
对全部实半径成立，且保留原耦合。沿原场任一律收敛列 $Y_R\Rightarrow Y$，联合场 $(Y_R,L_R-Y_R)$ 在强 $\mathcal S'\times\mathcal S'$ 中趋于 $(Y,\sqrt{\tau\ell}\,W)$，其中 $W$ 是与 $Y$ 独立的标准白噪声。所有固定混合矩同时收敛。取 $g=f$，在两个任意晚半径相减时，(2) 的同一确定二次项抵消。故在这一张冻结网、原来的 $b_R$ 和已知保留率下，只需选择稀疏磁源的压力即可选择原场律。极限的所有三阶以上连通源都被保留。[共同归一、矩接口和可分离的测试锥](../input/foundation.md) · [弱源压力的可数识律族](separated-source-pressure.md)

## 线磁化的样本二矩

记 $S_u(f)=\sum_z f(u/R,z/R)\sigma_{(u,z)}$。先取紧支光滑测试，令 $K_{uv}$ 是两条线上以正系数包住测试后的磁化协方差。点态严格幂及沿线求和给
$$
 K_{uu}\le C R,\qquad
 K_{uv}\le C R(1+|u-v|)^{-\eta},\qquad
 \sum_{u,v}K_{uv}^2\le C R^{6-2\eta}.                               \tag{3}
$$
最后一步在二维横截面按壳求和。GKS 与 Lebowitz 四点不等式夹住两对格自旋的协方差，由此
$\left|\operatorname{Cov}_\sigma(S_u(f)^2,S_v(f)^2)\right|\le2K_{uv}^2$，有号测试也可先逐项取绝对权。直接令 $z'=z+n$ 并求和，得到
$$
 \left\|R^{-3}\sum_u S_u(f)^2-\ell\int f^2\right\|_{L^2_\sigma}
      \le C_f R^{-\eta}.                                               \tag{4}
$$
其中均值误差至多 $C_f\sum_n G(ne_3)\min(1,|n|/R)+O_f(R^{-1})$，来自测试平移及 Riemann 和。若 $\sigma'$ 是独立原自旋，则 $R^{-3}\sum_u S_u(f;\sigma) S_u(f;\sigma')$ 均值为零，二矩至多 $CR^{-2\eta}$，由 (3) 及两份独立性直接得出。每条线还满足 $E_\sigma|S_u(f)|^3\le CR^{3/2}$，由原磁矩的 Wick 上盖及 (3) 得到。

## 共用标记的两个自旋副本

写 $p=p_R,\ N_R=L_R-Y_R$。给定自旋，$N_R(f)=(b_R/p)\sum_u(I_u-p)S_u(f)$ 是独立有界币的和。每个中心币在频率 $s$ 的特征函数与 $\exp[-p(1-p)s^2/2]$ 之差至多 $Cp|s|^3$，由二阶 Taylor 余项或同方差正态比较得到。积逐项相减，因各因子模至多一，总误差在自旋期望下至多
$$
 C p (b_R/p)^3 R^2 R^{3/2}\le C H_R^{-1/2}.
$$
匹配的条件方差为 $\tau(1-p)R^{-3}\sum S_u(f)^2$，用 (4) 可换成 $v_R=\tau(1-p)\ell\int f^2$。乘以任意模至多一的自旋权仍保有同一误差。让两个独立原自旋副本共用同一 $U$ 并将线系数换成 $S_u(f;\sigma)-S_u(f;\sigma')$，三矩估计仍成立，(4) 后的跨副本式使条件方差在 $L^1$ 内距 $2v_R$ 至多 $CR^{-\eta}$。因此对
$F_R(U)=E_\sigma e^{iY_R(g)+iN_R(f)}$ 先展开模平方，再分别代入单副本、双副本估计，有
$$
 E_U\left|F_R(U)- E_\sigma e^{iY_R(g)}e^{-v_R/2}\right|^2
       \le C_f(H_R^{-1/2}+R^{-\eta}).                                \tag{5}
$$
此步只比较实频特征函数。

## 一张图上的全实半径与指数矩

给出冻结图时的方差控制，也用于任意两个观测半径间的插值。取正包络
$D(x)=\langle x_\perp\rangle^{-8}\langle x_3\rangle^{-8}$，$\langle x\rangle=(1+|x|^2)^{1/2}$。在 (3) 中以 $D$ 定义 $K$，记 $a_u=\langle u/R\rangle^{-8}$。有 $K_{uu}\le CR a_u^2$，$K_{uv}\le CR a_u a_v(1+|u-v|)^{-\eta}$，且 $\sum_{uv}K_{uv}^2\le CR^{6-2\eta}$。最后一式对 $|u-v|\le R$ 用二维壳，再对 $|u-v|>R$ 取统一的平方幂上盖，均用 $\sum a_u^2=O(R^2)$。还需
$\sum_v K_{uv}\le CR\chi_R a_u$。事实上任一平移的 $R$ 立方内的 $G$ 行和至多 $C\chi_R$，由 MMS 轴向包络及内接球下盖得到。将 $D$ 按这样的立方覆盖，逐盒上确界可和，再沿第一条线求和即得。

对 $Q_U=E_\sigma L_R(D)^2=(b_R/p)^2\sum_{uv}I_u I_v K_{uv}$，有 $E_U Q_U\le C$。将对角单列，再按 $I-p$ 的一次项与异指标二次项展开，独立性给
$$
 \operatorname{Var}_U Q_U\le C(b_R/p)^4
 \left[p\sum_uK_{uu}^2+
       p^3\sum_u(\sum_v K_{uv})^2+p^2\sum_{uv}K_{uv}^2\right]
 \le C(H_R^{-1}+R^{-2\eta}).                                         \tag{6}
$$
这里 $p\chi_R\asymp1$。有界盒截断后再取极限可处理无限包络。

在 $R\in[M,2M]$，$M=2^n$，取对数间距 $\delta\asymp M^{-a}$ 的网格，固定 $0<a<\eta/2$。网点数 $O(\delta^{-1})$。(5)、(6)、Chebyshev 与 Borel–Cantelli 给几乎处处在这些点上误差一致趋零，且 $Q_U$ 一致有界。先同时取紧支光滑测试的一族可数稠密有理线性组合。

在相邻网点 $r,r'$ 之间，$\partial_{\log R}\log b_R$ 有界（参考窗的尺度导数及协方差 Cauchy–Schwarz），故 $p_R/p_r$、$(b_R/p_R)/(b_r/p_r)$ 均为 $1+O(\delta)$。若某条线的状态相对 $r$ 改变，其均匀标记必在 $[p_r(1-C\delta),p_r(1+C\delta)]$ 中。令 $J_u$ 表示这条确定带的指标，并以 $r$ 为尺度取上述 $D$。MMS 正二点使给定图上
$$
 \sup_{r\le R\le r'}\|L_R(f)-L_r(f)\|_{L^2_\sigma}
 \le C_f\delta\|L_r(D)\|_2+
 C_f\left[(b_r/p_r)^2\sum_{uv}J_uJ_vK_{uv}\right]^{1/2}.            \tag{7}
$$
测试及其伸缩导数用同一 $D$ 包住；$f=D$ 也满足这项比较。带二次型的异指标项均值 $O(\delta^2)$，由 $\sum K_{uv}\le C r^3\chi_r$。对角项均值 $O(\delta)$，方差 $O(\delta/H_r)$。对固定误差阈值，所有间隔并合后，Markov 及 Chebyshev 给异指标、对角的超限率分别至多 $C\delta$、$C/H_{\min}$，$H_{\min}=\inf_{[M,2M]}H_r\gtrsim M^\eta$。对 $n$ 可和，再依次取阈值趋零，故 (7) 右端在全段一致趋零。原场 $Y_R(f)$ 在相邻网点间的 $L^2_\sigma$ 变化为 $O_f(\delta)$。至此 (5) 的特征泛函差在几乎每一份固定图上沿全实 $R$ 趋零，且 $\sup_{R\gg1}Q_U(R)<\infty$。

该方差界以同一 Schwartz 半范数 $\sup|f|/D$ 控制 $L_R(f)$，原场亦有同一控制。核空间上的二矩紧性与稠密测试延拓即给联合强 $\mathcal S'$ 的子列断言。冻结后，任一有号联合线性测试的系数绝对值均由 $C_{f,g}(b_R+(b_R/p_R)I_u)D(x/R)$ 支配。此正源的方差在大半径一致有界，原格 Wick 上盖遂给所有固定指数矩的一致可积性，亦给混合矩传递。沿任一原场切线升到 Laplace 泛函，紧性将等式的 $o(1)$ 升为全实半径，得到 (2)。这里正实磁场的指数矩是在冻结标记后由原 Ising 律支付。

## 用两组互不相交的格线消去自响应

在同一张标记图上给第 $h$ 组取 $(h-1)p_R\le U_u<hp_R$，$1\le h\le m$，用 (1) 的同一系数，得到 $L_R^h$。固定 $m$ 后在充分大的半径有 $mp_R<1$。各组的自旋取自同一配置，其微观支撑两两不交。逐横向站的 $m$ 个指示构成多项选择，故给定自旋后，总噪声 $\sum_h(L_R^h-Y_R)(f_h)$ 的准确方差为
$$
 \tau R^{-3}\sum_u\left[\sum_h S_u(f_h)^2
                     -p_R\left(\sum_h S_u(f_h)\right)^2\right].
$$
用 (4) 于各项，(5) 中的确定方差相应换为
$\tau\ell[\sum_h\int f_h^2-p_R\int(\sum_h f_h)^2]$。三矩误差由 $C_m p_R(b_R/p_R)^3\sum_{h,u}|S_u(f_h)|^3$ 支付。双副本计算相同，冻结时对每组两端各用 (7) 的标记带。故沿任何原场切线，有限组 $L_R^h$ 同时趋于 $Y+\sqrt{\tau\ell}W_h$，白噪声 $W_1,\ldots,W_m$ 相互独立并与 $Y$ 独立。可数交集使同一标记图适用于所有固定的 $m$。

特别写 $K_R(f)=\log E_\sigma e^{Y_R(f)}$。对几乎每一张固定图，单用两组线上的正源压力便有
$$
 K_R(f)=2\log E_\sigma \exp[(L_R^1(f)+L_R^2(f))/2]
       -\tfrac12\sum_{h=1}^2\log E_\sigma \exp[L_R^h(f)]+o(1).       \tag{8}
$$
平均两组时白噪声方差减半，故未知的 $\ell$ 在 (8) 中消去。对识律锥逐源比较其右侧在任意两个晚时刻的差即为全律唯一性的等价判据。另在 $m\ge2$ 个互异组各插入一次指定测试，所得混合累积量与 $Y_R$ 对应的同阶混合累积量相差 $o(1)$，二阶也成立。这些全尺度误差已由原自旋和固定标记图支付。稀疏源本身在任意两个晚尺度间的共同长程响应仍须选择。

## 所有半径始终使用同一批物理格线

还有一种直接近似保留了原场的逐样本耦合。此处只用通常红外上盖 $G(x)\le C/(1+|x|)$ 和原临界全尺度下盖 $\chi_R\ge cR^{4/3}$，可独立于开头两条严格幂研究路线使用。[通常红外上盖 (1.6)](https://arxiv.org/html/2404.05700v2) · [原易感率下盖的推导](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/susceptibility-growth-refinement.md)

令 $0<\gamma<4/3,\ q_u=\langle u\rangle^{-\gamma}$，一次性保留 $J_u=\mathbf1_{\{U_u\le q_u\}}$ 的格线，整个研究中无需再随 $R$ 开关。写
$$
 Z_R(f)=b_R\sum_u (J_u/q_u) S_u(f),\qquad E_R(f)=Z_R(f)-Y_R(f).
$$
横向半径 $R$ 内平均只有 $O(R^{2-\gamma})$ 条保留线，其密度几乎处处趋零，由二幂半径上的 Markov 界、Borel–Cantelli 及单调性即得。独立中心币直接消去 $E_R$ 二矩中的所有异线项。对固定 Schwartz 测试及伸缩导数用 $D$ 包住，通常红外在一条加权 $R$ 长线上给
$E_\sigma S_u(f)^2\le C_f R\log(2+R)\langle u/R\rangle^{-16}$。
沿线差小于 $R$ 时求和 $\sum_{k\le R}(1+k)^{-1}$；差大于 $R$ 时用 $C/R$ 及两份纵向可和权。又 $q_u^{-1}\le C R^\gamma\langle u/R\rangle^\gamma$。故
$$
 E_U E_\sigma|E_R(f)|^2
 \le C_f b_R^2 R^{3+\gamma}\log(2+R)
 \le C_f R^{-(4/3-\gamma)}\log(2+R).                               \tag{9}
$$
同一界适用于 $\partial_{\log R}E_R(f)$，因为权 $J_u/q_u$ 与尺度无关，且 $\partial_{\log R}\log b_R$ 有界。Schwartz 衰减及 $q_u^{-1}$ 的多项式上盖允许逐项微分。对每份自旋和标记，在 $R\in[M,2M]$ 的对数区间用一维 $H^1$ 上确界估计，再取两个期望，即将 (9) 的左侧加强为 $E_U E_\sigma\sup_{M\le R\le2M}|E_R(f)|^2$，右侧在 $M$ 处取值。令 $M=2^n$。任取 $0<\alpha<(4/3-\gamma)/2$，乘 $M^{2\alpha}$ 后对 $n$ 可和。因此对几乎每份固定网 $U$，
$$
 E_\sigma\sup_{R\ge2}R^{2\alpha}|Z_R(f)-Y_R(f)|^2<\infty.          \tag{10}
$$
这在任一预定可数测试族及包络 $D$ 上同时成立，也给几乎每份自旋配置的全实半径近似。只保留较弱的 Simon 临界下盖 $\chi_R\gtrsim R$ 时，同样结论适用于 $0<\gamma<1,\ 2\alpha<1-\gamma$。

若 $\mathcal G_U$ 由这批固定线上的全部原自旋生成，最佳条件预测 $E_\sigma[Y_R(f)\mid\mathcal G_U]$ 的 $L^2_\sigma$ 误差至多为 $C_{U,f,\alpha}R^{-\alpha}$。固定网上的正包络 $Z_R(D)$ 方差由 (10) 有界，原自旋 Wick 上盖控制所需指数矩。有号源亦可用同一包络。因此由 $|e^s-e^t|\le |s-t|(e^s+e^t)$ 及 Cauchy–Schwarz，
$$
 |\log E_\sigma e^{Z_R(f)}-K_R(f)|\le C_{U,f,\alpha}R^{-\alpha}.    \tag{11}
$$
取有限源和同样成立。给定的可数识律族上，两半径 $r,R$ 的压力差只剩同一物理子集自身的压力差和 $O_{U,f,\alpha}(r^{-\alpha}+R^{-\alpha})$。各固定混合矩也可由 (10) 和统一高矩逐槽替换。附近与远处的保留概率不同，权 $q_u^{-1}$ 在这里必须保留。

这项读取还有一个可从原响应确定的临界稀疏指数。写 $p_-=\liminf_{R\to\infty}\log\chi_R/\log R$。对任一固定 $0<\gamma<p_-$，(9) 用 $\chi_R\ge R^{p_- -\epsilon}$ 于全尾成立，于是 (10)–(11) 适用于所有 $2\alpha<p_- -\gamma$。反之，若 $p_-<\gamma<2$，选 $R_n\ge2^n$ 使 $R_n^\gamma/\chi_{R_n}$ 以正幂发散。在参考窗 $\psi$ 的平台中取一枚横坐标离原点为 $cR_n$ 量级、边长亦为 $cR_n$ 的立方。其底面所留线数之期望与 $R_n^{2-\gamma}$ 可比。独立选择的 Chernoff 下尾界对 $n$ 可和，故几乎每张固网上，所有充分大的 $n$ 均实际保留至少 $c'R_n^{2-\gamma}$ 条。原方差中的每个格点对贡献非负。只取这些线在立方内的同站对角项，就有
$$
 \operatorname{Var}_\sigma Z_{R_n}(\psi)
 \ge c b_{R_n}^2 R_n^{2\gamma}R_n R_n^{2-\gamma}
 \ge c'\,R_n^\gamma/\chi_{R_n}\longrightarrow\infty .                \tag{12}
$$
Wick 上盖和 Paley–Zygmund 给 $|Z_{R_n}(\psi)|$ 超过自身标准差一半的概率有固定正下界，其场律不紧。由自旋翻转及 $\cosh s\ge1+s^2/2$，任一固定非零实磁强的压力也在该列发散。因而对上述逆概率权，每个低于 $p_-$ 的稀疏指数都保留全尺度原场，而高于 $p_-$ 且低于横向维数二时，参考窗已检出失效。临界等号涉及各尺度上实际的比值 $\chi_R/R^{p_-}$，其行为尚未确定。若要在同一份 $U$ 上测此阈值，取可数的有理 $\gamma$ 便足够。

若采用严格二点幂，可准确计算这一固定网在临界稀疏度的误差。对任一固定 $0<\gamma<2$ 和固定实光滑紧支测试 $f$，几乎每张网在全实半径上满足
$$
 \frac{E_\sigma|Z_R(f)-Y_R(f)|^2}{b_R^2 R^{3+\gamma}}
   \longrightarrow \ell\int_{\mathbb R^3}|x_\perp|^\gamma f(x)^2\,dx. \tag{13}
$$
确实，令 $T_u=J_u/q_u-1,\ K_{uv}^f=E_\sigma S_u(f)S_v(f)$。左侧为 $A_R=R^{-3-\gamma}\sum_{uv}T_uT_vK_{uv}^f$，均值只保留对角，权为 $q_u^{-1}-1$。按 (4) 的均值推导逐纵向位移求和，再作横向格和，$R^{-\gamma}(q_u^{-1}-1)$ 在有界宏观横截面上一致趋近 $|u/R|^\gamma$，即得 (13) 右侧。由 $ET_u=0,\ ET_u^2\le q_u^{-1},\ ET_u^4\le Cq_u^{-3}$ 和独立性，去均值后的方差至多为
$$
 C R^{-6-2\gamma}
 \left[\sum_u q_u^{-3}(K_{uu}^f)^2+
       \sum_{u\ne v}q_u^{-1}q_v^{-1}(K_{uv}^f)^2\right]
 \le C_f(R^{\gamma-2}+R^{-2\eta}).
$$
此处 (3) 适用于所有 $f$ 的正包络。对 $\partial_{\log R}(A_R-E_U A_R)$ 有相同二矩界，因为 $T_u$ 固定，伸缩导数只把一枚 $f$ 改为 $-x\cdot\nabla f$ 或微分幂次前因子。在每个对数单位区间用一次 $H^1$ 上确界估计再对区间编号求和，两项均可和，给出全实宽的几乎必然收敛。对 Schwartz 源及包络 $D$ 也成立，按 $q_u^{-1}\le CR^\gamma\langle u/R\rangle^\gamma$ 将多出的横向权吸收进 (3) 的衰减即可。

因此在 $\gamma=p_-$ 处，固定窗的 $L^2_\sigma$ 读取误差趋零，当且仅当 $\chi_R/R^{p_-}\to\infty$。特别取 $\gamma=4/3$，上述易感率原稿已证明 $\chi_R/R^{4/3}\to\infty$，故这个显式端点也能沿全部实半径由同一批稀疏格线恢复实际源与压力。压力使用 $D$ 的同一界及 (11) 的指数矩论证。此处没有断言端点有固定的误差幂次。
