# 一枚跨窗 FK 簇的质量与删簇方差损失

取原临界无限自由态，沿用单位方差的非负镜像窗 $X=\sum a_x\sigma_x$、$Y=\sum b_x\sigma_x$，$c=EXY>0$，$d=3-EY^4$，$D=3c-EXY^3$。对普通 FK 图中的一枚簇 $C$ 置 $a_C=\sum_C a_x$、$b_C=\sum_C b_x$。用
\[
   \mathbb E_\times H(C)=c^{-1} E_{\rm FK}\sum_C a_C b_C H(C)
\]
取一枚跨窗簇。等价地可按 $a_xb_yG(x-y)/c$ 抽一对原端点，再在已知两端连通的普通 FK 图中探出其簇。令
\[
   \Delta(C)=1-\langle Y_{C^c}^2\rangle^{\rm free}_{C^c},\qquad
   d_C=-\kappa_{4,C^c}^{\rm free}(Y_{C^c}),\qquad V(C)=\Delta(C)-b_C^2/3 .
\]
在真实格点余域删掉 $C$ 的站与邻边，留自由边界；余窗使用原有系数。由二点单调性 $0\le\Delta\le1$，由 Lebowitz $d_C\ge0$。在此抽样下 $b_C>0$，删去仅簇内对角项已给 $\Delta\ge\sum_{x\in C}b_x^2>0$。

在每个 $c\ge\delta>0$ 的宽度，对 $0<d\le1$ 有
\[
 \mathbb E_\times \Psi\!\left(\frac{b_C}{\sqrt{\Delta(C)}}\right)
 \ \ge\ \frac{\mathbb E_\times\Delta(C)}4\log(1/d)-C_\delta,\qquad
 \Psi(k)=\int_0^\infty e^{-v^2/2}
                 \left(\frac{\sinh(kv)}{kv}-1\right)\frac{dv}{v}.        \tag{1}
\]
$\Psi(k)\asymp k^2 e^{k^2/2}/(1+k)^5$，约定双曲函数比在零点为一。左端只考察一枚按原二点取权的真实簇。若跨窗的无符号总质量在所选宽列依概率紧，则 $\mathbb E_\times\Delta$ 有统一正下界（下文证明）。因此在该列，(1) 左端一致有界就足以产生固定噪声镜像的正常数非线性增益。此前的[普通跨窗质量尾判据](sparse-bridge.md)要求对所有被击中簇的总质量控制平方指数矩。

## 原簇之外的自由磁场

设 $M(t)=E e^{tY}$，$M_{C^c}(t)=\langle e^{tY_{C^c}}\rangle^{\rm free}_{C^c}$。给定一枚簇的顶点集为 $C$ 时，连出 $C$ 的边全闭，其余站的 FK 边及颜色按自由余图抽样。偏权 $a_C b_C$ 只依赖这枚簇。先在有限自由盒对簇的独立公平颜色求和，得
\[
 \mathbb E_\times\!\left[
      \frac{\sinh(t b_C)}{t b_C}\frac{M_{C^c}(t)}{M(t)}\right]
              =\frac{E[Xe^{tY}]}{ctM(t)} .                             \tag{2}
\]
原窗有限支撑，临界三维自由 FK 没有无穷簇；固定原宽先耗尽自由宿主即得无限图式。[临界磁化连续性](https://doi.org/10.1007/s00220-014-2093-y)

原混合 Lee–Yang 表示把 (2) 右侧写成 $\int (1+\ell t^2)^{-1}d\mu(\ell)$，其中 $\mu$ 是概率、$\int\ell\,d\mu=D/(6c)$。原单窗 Lee–Yang 积给 $\log M(t)\ge t^2/2-dt^4/24$；自由余域磁窗的 Wick 上界给 $\log M_{C^c}(t)\le(1-\Delta)t^2/2$。所以对每个 $t\ge0$，
\[
 \mathbb E_\times[e^{-t^2\Delta/2}\operatorname{sinhc}(t b_C)]
       \ge \frac{e^{-dt^4/24}}{1+Dt^2/(6c)}
       \ge 1-\frac{dt^4}{24}-\frac{Dt^2}{6c},
 \qquad \operatorname{sinhc}(z)=\sinh(z)/z .                           \tag{3}
\]
[混合磁响应与原 Lee–Yang 根](mirror-regression.md) · [单窗四阶压强下盖](../../critical-3d-ising-uniqueness-fk-geometry/work/wired-window-pressure.md)

从 (3) 减去 $\mathbb E_\times e^{-t^2\Delta/2}$，在 $(0,T)$ 对 $dt/t$ 积分。左端每个簇的非负积分作 $v=t\sqrt\Delta$ 换元后至多为 $\Psi(b_C/\sqrt\Delta)$。右端用 $1-e^{-t^2\Delta/2}\ge \Delta(1-e^{-t^2/2})$。于是 $T\ge1$ 时得到下界
\[
       \mathbb E_\times\Delta\,(\log T-C)-dT^4/96-DT^2/(12c).
\]
取 $T=d^{-1/4}$，并用镜像的四源 Hölder $D\le d$，得 (1)。为见 $\Psi$ 的规模，在 $k\le1$ 用 $\operatorname{sinhc}(x)-1\le Cx^2e^{|x|}$ 及二阶下盖。$k\ge2$ 时，$v\ge k/2$ 的主项由 $e^{k^2/2}e^{-(v-k)^2/2}/(k v^2)$ 上盖，取 $k\le v\le k+1$ 给同阶下盖。$v<1/k$ 用二阶界，$1/k\le v\le k/2$ 用 $kv-v^2/2\le3k^2/8$，余量远小于 $e^{k^2/2}/k^3$。

在 (2) 展开到四次，另得两个可直接用自由余域测的恒等式：
\[
 \begin{aligned}
 \mathbb E_\times V&=D/(3c),\\
 \operatorname{Var}_\times V+d/3
 &=\tfrac{2}{45}\mathbb E_\times b_C^4+\tfrac13\mathbb E_\times d_C
       +8\int\ell^2d\mu-\frac{D^2}{9c^2}.                             \tag{4}
 \end{aligned}
\]
确实 $\log(M_{C^c}/M)=-t^2\Delta/2+(d-d_C)t^4/24+O(t^6)$，而 $\operatorname{sinhc}(t b_C)e^{-t^2\Delta/2}$ 的四次项为 $V^2/8-b_C^4/180$。末两项之和至少 $D^2/(9c^2)$。重复站也在原磁窗的矩展开中。即使簇平均的 $V$ 已接近零，正常数的 $\mathbb E_\times b_C^4$ 仍迫使正负删簇误差发生波动。

## 少量探针怎样区分两种原图行为

写 $B=\sum b_x$，固定 $\alpha>0$，在负窗投放平均数 $\alpha B$ 的 Poisson 探针，站点强度为 $\alpha b_x$。记 $\theta_\alpha=E S_P^2$ 为被击中簇在正窗内的带号质量方差，$J_P$ 为同一质量的无符号和，$J_U$ 为所有触及负窗的簇在正窗中的无符号和。由原探针的独立性，
\[
   \theta_\alpha=c\,\mathbb E_\times
        \left[a_C\frac{1-e^{-\alpha b_C}}{b_C}\right]
       \le\alpha c\,\mathbb E_\times a_C=\alpha c\,\mathbb E_\times b_C .
\]
最后一式用镜像。因此 $\mathbb E_\times\Delta\ge\theta_\alpha^2/(3\alpha^2c^2)$，且 $\mathbb E_\times b_C^4\ge(\theta_\alpha/(\alpha c))^4$。这使 (1)、(4) 的右端可直接用平均 $\alpha B$ 枚探针所捕获的方差来下盖。在端点这项预算为 $R^{3/4+o(1)}$，图和击中的簇色同时可读。

反之，对任一 $c\ge\delta$ 的宽列，若 $\theta_\alpha\to0$，对每个固定 $\alpha'>0$ 都有
\[
 S_{P_{\alpha' B}}\to0\ \mathrm{in}\ L^2,\quad
 J_{P_{\alpha' B}}-\alpha'c\to0\ \mathrm{in}\ L^2,\quad
 J_U\to\infty\ \mathrm{in\ probability}.                              \tag{5}
\]
记 $Q_a=\sum a_C^2,Q_b=\sum b_C^2$、$K=\sum a_Cb_C$。这些原图量的各固定阶矩一致有界，因为 $Q_a=E[X^2\mid\omega]$、$Q_b=E[Y^2\mid\omega]$、$K^2\le Q_aQ_b$，并可用原磁窗 Wick 上盖。因此 $\mathbb E_\times a_C^k,\mathbb E_\times b_C^k$ 在 $c\ge\delta$ 上逐阶有界。在 $b_C\le L$ 时，$(1-e^{-\alpha b_C})/b_C$ 有固定正下界，余部由高阶矩控制。由 $\theta_\alpha\to0$ 得 $\mathbb E_\times a_C\to0$，反射及插值得 $\mathbb E_\times b_C^k\to0$ 对每个固定 $k>0$ 都成立。因此 $\theta_{\alpha'}\to0$。

条件配对和 Lebowitz 给
\[
  2\operatorname{Var}K
  \le 2E\sum a_C^2b_C^2-\operatorname{Cov}(Q_a,Q_b)
  \le 2c\,\mathbb E_\times b_C^2 .
\]
最后一步用 FK 正关联与反射 Cauchy–Schwarz。于是 $K-c\to0$ 于均方。无符号击中质量给定图的均值 $\sum a_C(1-e^{-\alpha'b_C})$ 与 $\alpha'K$ 的非负差，在一阶均值中至多 $(\alpha')^2 c\,\mathbb E_\times b_C/2\to0$；该差以 $\alpha'K$ 为上界，插值给均方结论。其条件方差平均不超过 $\theta_{\alpha'}$，证明 (5) 的前两式。对任何固定 $e>0$，$\sum_{b_C\ge e} a_C b_C$ 的期望至多 $c\,\mathbb E_\times b_C^2/e^2\to0$。余下簇合计给 $K-o_P(1)\ge\delta-o_P(1)$，它们在正窗的无符号质量至少为该量除以 $e$。再令 $e\downarrow0$ 得末式。由 $J_U^2\le N_\times Q_a$，跨窗簇数也依概率发散。这些未着色的质量结论保留了普通原图律；即使没有任何场极限，(5) 仍成立。特别地，$J_U$ 或 $N_\times$ 的紧性都能保证所选宽上 $\liminf\theta_\alpha>0$。

## 用另一张普通 FK 图夹住删除损失

给定 $C$，独立抽另一张零场 FK 图及一对 $Y$ 端点，端点对按 $b_y b_zG(y-z)$ 加权（总权为一），再条件于 $y,z$ 连通。令 $h(C)$ 是其中每条连接 $y$ 到 $z$ 的实开路均触及 $C$ 的概率，$H(C)$ 是 $y,z$ 所在簇与 $C$ 相遇的概率。则
\[
                    h(C)\le\Delta(C)\le H(C).                         \tag{6}
\]
左侧因为删簇自由律的连接率至多是完整原律中两端沿 $C^c$ 实开路连接的概率，直接用域单调性。右侧可在完整普通图中探出全部触及确定集 $C$ 的簇，令其顶点并为 $A$。其外仍为自由 FK，故未触碰 $C$ 的同簇端点对总权恰为 $E\langle Y_{A^c}^2\rangle^{\rm free}_{A^c}$，由 $C\subseteq A$ 及域单调性至多为 $\langle Y_{C^c}^2\rangle^{\rm free}_{C^c}$。两边减自一即得。

$\Psi$ 递增，因而 (1) 的充分条件还可用普通图的 $\mathbb E_\times\Psi(b_C/\sqrt{h(C)})$ 一致有界来实施。两张图共享的是被检查的真实站点集合。仅有 $H(C)$ 的下界无法承担必经概率的作用。原端点上，这枚按簇大小取权的临界指数矩与跨窗簇数的联合控制仍待证明。

## 高斯宽上的三维径向分布

Camia–Jiang–Newman 的 Ursell 单调性还给 $d_C\le d$，对每个确定的 $C$ 同时成立。逐条减去与 $C$ 相接的耦合，余域窗的每枚带非负权的负截断四点都下降；对已删站舍去的项亦非负，重合标号包含在定理中。因此在 (2) 反向用余域的 Lee–Yang 四阶下盖及全图的高斯上盖，得
\[
        \mathbb E_\times[e^{-t^2\Delta/2}\operatorname{sinhc}(tb_C)]
                  \le e^{d t^4/24}\qquad(t\in\mathbb R).
\]
[Ursell 单调性定理](https://arxiv.org/abs/2207.12247) · [修正证明，定理 1](https://arxiv.org/html/2611.09151v1#Thmtheorem1)

设 $d\to0$、$c\ge\delta$，抽 $(b_C,\Delta(C))\Rightarrow(b,L)$ 的任一簇根分布聚点。对每个固定 $t$，$e^{|t| b_C}$ 的这些原根期望一致可积。确实，给定原图及其余簇的颜色，以至少 $1/2$ 概率有 $|Y|\ge\max_C b_C$（给最大簇选号），故该最大值有一致高斯尾；簇根偏权至多引入 $K/c$，它有共同的二阶矩上盖。(3) 与刚得的反向估计于是使该径向变换的极限恰为一。取独立于 $(b,L)$ 且彼此独立的单位球面均匀向量 $U\in S^2$ 与标准三维高斯 $Z$。有
\[
             b U+\sqrt{1-L}\,Z\ \stackrel{\mathrm{law}}{=}\ N(0,I_3).
                                                                         \tag{7}
\]
任一方向球面投影均匀于 $[-1,1]$，其指数矩恰给 $\operatorname{sinhc}$；各方向的投影指数矩因而是标准高斯的。该三维向量是对簇质量与删簇方差的概率表述，不涉及磁场的内在分量数。对平均为零、协方差 $s^{-1}I_3$ 的测试频率再作一次高斯平均，用非负积分交换，可等价地读出
\[
        E\left[\left(\frac{s}{s+L}\right)^{3/2}
                       \exp\left(\frac{b^2}{2(s+L)}\right)\right]=1,
                          \qquad s>0.                                  \tag{8}
\]
若趋于确定的 $L=v>0$，高斯卷积的特征函数处处非零，(7) 迫使 $b/\sqrt v$ 服从三维标准高斯向量长度的 Maxwell 分布。$v=0$ 时 $b=0$ 几乎处处。$L$ 随机时 (8) 保留它同簇质量的相关性。

## 删簇方差由多少真实补边产生

以下比较用同一原端点对 $(x,y)$，按 $a_x b_y G(x-y)/c$ 选取。抽一份源为 $\{x,y\}$ 的零场原整数电流 $n$。再取一份独立的普通零源电流，记两者支撑并图中含 $x,y$ 的分量顶点集为 $A$。有
\[
                          E\Delta(A)=D/(2c).                            \tag{9}
\]
可先在任意有限自由宿主上证明。在磁场 $tY$ 下，$\operatorname{Cov}_{tY}(X,Y)/c$ 恰为 $E[M_{A^c}(t)^2/M(t)^2]$。这是[双副本分解，修正引理 1 的 (8)、(9)](https://arxiv.org/html/2611.09151v1)在实源的公式；乘开分母后为有限配分函数的恒等式，可由虚源邻域作解析延拓。为核实引理中的正权就是这里的电流分量律，固定其顶点集 $A$ 及内区总线数 $k$。有源及空源的分线数目占 $2^{\sum_e k_e}$ 的比例恰为 $2^{1-|A|}$：相连多重图上任意允许的源奇偶向量占相同比例，沿生成树逐点决定模二约束。内权于是为 $2^{1-|A|}\prod_e (2J_e)^{k_e}/k_e!$，需对相连的 $k$ 求和；外区为原自由余图的两份空源配分函数。将电流配分换回自旋配分补上 $2^{2|A|}$，得到引理中 $2^{1+|A|}$ 的因子。在 $t=0$ 左右分别展开到二次便得 (9)，左端是 $1-D t^2/(2c)+O(t^4)$，右端是 $1-E\Delta(A)t^2+O(t^4)$。

令 $p_1=1-e^{-\beta_c}$，在同一 $n$ 的支撑上补入独立密度 $p_1$ 的 Bernoulli 实边，所得开边集的 $xy$ 分量记为 $C$。其律恰为前文的普通 FK 跨窗簇根。给定源端点的电流补边公式把这张图识别为已知 $xy$ 连通的普通 FK 图。[有源电流补边与原 FK 的配准](../../critical-3d-ising-yang-mills-transfer/work/wired-crossing-mass.md) 另一方面，真空电流给定每边奇偶后各边线数独立；每条偶边为正的概率是 $p_0=1-1/\cosh\beta_c$，奇边一定为正。故其支撑可耦合为包含独立密度 $p_0$ 的实边。两密度均严格低于三维最近邻独立键渗流阈值：FK 自由条件开率至少为 $\tanh\beta$，从临界点以下逼近得 $\tanh\beta_c\le p_c^{\rm bond}$，而 $0<p_0<p_1<\tanh\beta_c$。

对给定的 $n$ 和整张 $p_1$ 补边图，允许事后挑选其中至多 $j$ 根补边 $F$，只保留 $n$ 与 $F$，其根分量记 $C_F$。则在每个原宽有
\[
 E\,\max_{|F|\le j}\Delta(C_F)
       \le (p_1/p_0)^j\,D/(2c),\qquad
 E\Delta(C)=D/(3c)+\mathbb E_\times b_C^2/3.                          \tag{10}
\]
对第一式，在同一 $n$、$p_1$ 开边图上再将补边逐根独立以比例 $p_0/p_1$ 保留。给定上界布局，一组使 $\Delta$ 最大的 $F$ 全部被保留的概率至少 $(p_0/p_1)^j$。$\Delta$ 对顶点集合单调，保留过程的期望由 $E\Delta(A)$ 上盖。第二式为 (4) 的首行。补边标记总数有限时最大值可按顺序定出；无限图亦可先在有限盒选取，再穷尽。原宽固定时 $C$ 在所述 FK 补全中几乎必然有限。对双电流，用有限自由宿主版 (9) 直接给 (10) 的宿主一致上界，再对含源支撑的固定盒内可选的有限补边与有限路径近似，最后放宽盒即可；也可用两空源电流在临界无无穷簇及固定偶源的绝对连续局部改流构造无限宿主 (9)。

具体地，假如 $d\to0$、$c\ge\delta$，且 $\theta_\alpha$ 有正常数下界（特别在 $J_U$ 紧时）。则 $E\Delta(C)\ge\kappa>0$。取 $j=\lfloor(1-\epsilon)\log(1/D)/\log(p_1/p_0)\rfloor$，(10) 给 $\max_{|F|\le j}\Delta(C_F)\to0$ 于概率，$0<\epsilon<1$。由于 $\Delta(C)\le1$，至少在固定正比例的原抽样中，整份 FK 补全使余窗方差降低 $\kappa/2$ 以上，而所有至多 $j$ 根补边的选择同时只能降低 $o_P(1)$。反向，只要在所选宽上以固定正概率能挑出固定数目补边使 $\Delta(C_F)\ge\kappa'$，(10) 就给 $D$ 正下界；按 (6) 用第二张普通 FK 图的必经概率也可给出这种下盖。这里选边允许使用全部原电流支撑及全部补边信息。两项概率密度都亚临界只约束补边自身，电流中已有的分量可以将许多段补边串联。能否从原带源电流中抽出这样的有界边数集合，仍需实际的穿越几何估计。

## 固定几何后需要几枚自旋颜色

对全部原宽和固定 $\alpha>0$，还有与 $c$ 下界无关的估计
\[
       \theta_\alpha\ge
           k_\alpha\frac{D}{1+\log^+(1/D)},\qquad
       E_{\rm FK}\max_C\min(a_C,b_C)^2\ge k D^2 .                     \tag{11}
\]
$D=0$ 时第一式右侧按零。写 $d\nu=c\,d\mathbb P_\times$。用实际 FK 着色的四矩恒等式 $D+3\operatorname{Cov}(K,Q_b)=2\int b_C^2d\nu$，配合 FK 正关联与反射，得 $\int a_C^2d\nu\ge D/2$。[真实图的四端配对 (1)](bridge-cluster.md) 由原磁窗的次高斯尾，两个最大簇窗质量都有统一高斯尾；$K$ 有逐阶矩上盖。因此对 $L\ge1$，
\[
 \int_{\max(a_C,b_C)>L} a_C^2d\nu\le C e^{-k_0 L^2}
\]
的常数不依赖 $c$。取 $L^2=C'(1+\log^+(1/D))$ 使该余项至多 $D/4$。在余下根上，用 $(1-e^{-\alpha b_C})/b_C\ge k_\alpha/(1+L)$ 和 $a_C\ge a_C^2/L$，对 $\theta_\alpha$ 的精确式积分即得第一式。再记 $W=\max_C\min(a_C,b_C)$。逐图 $\sum a_Cb_C^3\le W(\sqrt{Q_a}+\sqrt{Q_b})Q_b$，故 $D/2\le C(E W^2)^{1/2}$，得第二式。

在任何实际非高斯体场子列，固定正窗第四缺口有正下界；[逐点固定端的转移 (1)](../../critical-3d-ising-uniqueness-source-flow/work/pointwise-source-deficit.md)在 $X,Y,Y,Y$ 的四份原窗积分后给同一列 $\liminf D>0$。该积分保留原站权，因 $h_R=\chi_R/R^3$ 且四个窗的系数总和的乘积 $\asymp h_R^{-2}$。故 (11) 保证，若额外看到完整无色 FK 图，独立按原负窗权撒下 $\alpha B$ 枚期望探针即能读到正常数总解释方差；同类独立探针 $n=o(B)$ 的无条件消失界见[低预算式 (5)](sparse-bridge.md)。若允许在看图后选位置，选取一枚使 $\min(a_C,b_C)=W$ 的簇，在它的负窗部分读一枚自旋，就得到 $a_C\epsilon_C$ 作为 $X$ 的条件均值，其解释方差至少为 $E W^2$（$W=0$ 时报告常数）。只读磁化、不给簇图时相应预算由[普通单自旋查询界](sampled-mirror.md)决定。两窗质量均有正常数的真实簇仍可伴随重新着色补偿；由该簇的几何本身推出 $D$ 正下界，需要前述额外检验。
