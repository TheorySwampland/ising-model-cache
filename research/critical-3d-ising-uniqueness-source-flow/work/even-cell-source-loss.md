# 宏观磁源下固定格键的偶响应消失

记 $Y=X_{1/R}(f)$、$m_a=\langle\sigma_a\rangle_Y$，外场为题面方差归一下非零的固定正高斯窗或此类窗的有限正和。设 $b-a$ 为固定非零格位移，$a/R$ 留在任意紧集。采用[双有源 IIC 的一端结论](../../critical-3d-ising-lorentzian/work/current-ergodic-intersection.md)：两根各有一份独立的原格单有源 IIC，两根在其并图中几乎必然由一条有限路径接通。该仓内研究稿的一端证明使用 $rG(re_1)\to0$；可直接采用此假设，或由相邻单元尚待独立复核的[伸缩红外界](../../critical-3d-ising-lorentzian/work/stretched-infrared-bound.md)支付。仅知道两条有限长源的接通概率在远端极限为一时，还须保证接通能在固定盒内见证，本文用的是后一结论。

在上述输入下，所有晚实半径一致满足
$$
 0\le\frac{\langle\sigma_a\sigma_b\rangle_Y-G(a-b)}{m_am_b}=o(1),
 \qquad
 \frac{G(a-b)-\operatorname{Cov}_Y(\sigma_a,\sigma_b)}{m_am_b}\longrightarrow1.       \tag{1}
$$
第一式作用于完整的实际有限磁强。第二式将普通有场连通协方差的损失选成两个端点磁化的乘积。即使各自的磁化或场律依子列变化，比值仍选中一。早先的 GHS 估计给第一个比值位于 $[0,1]$，固定胞估计给其分子 $O_f(\chi_R/R^3)$。[已知局部偶响应](../../critical-3d-ising-conformal-limit-phase-2-session-6/work/local-even-response.md) · [固定胞磁响应](cell-response-direction.md)

## 一条磁腿与一团奇数条磁腿

写 $w_x=b_R f(x/R)$。先在有限自由图上用零场正展开，固定一列偶数 $k$ 枚带标签的端点 $\boldsymbol x$，以 $T$ 为其模二和。令 $Z_B$ 为源 $B$ 的电流总权。$\operatorname{Cov}_0(\sigma_a\sigma_b,\prod\sigma_{x_i})$ 乘 $Z_\varnothing^2$ 后是 $Z_{\{a,b\}\triangle T}Z_\varnothing$ 中 $a\nleftrightarrow b$ 的权，来自一次换源。该事件上 $a$ 所在分量必须含奇数枚 $x_j$，因为含 $a$ 但不含 $b$。按能与 $a$ 相连的端点并集上盖，逐项转换源 $\{a,x_j\}$，保留 $a\nleftrightarrow b$。另一色的源恰为 $\{b\}\triangle(T\triangle\{x_j\})$。带标签处理也允许格端点重合。给各端点乘 $w_{x_i}$ 并求和，再对偶 $k\ge2$ 以 $1/k!$ 求和；$k$ 种选择相等，第二色的权为 $1/(k-1)!$。得
$$
 0\le\operatorname{Cov}_0(\sigma_a\sigma_b,e^Y)
 \le \langle\sigma_aY\rangle_0\,\langle\sigma_b\sinh Y\rangle_0\,
         (\Pi^{(1)}_a\otimes\Pi^{(\sinh)}_b)(a\nleftrightarrow b).                    \tag{2}
$$
在第一色以 $w_xG(a-x)$ 抽一枚端点，再以 $a,x$ 作电流源。在第二色以
$(\prod w_{x_i})\langle\sigma_b\prod\sigma_{x_i}\rangle_0/j!$ 抽任意奇数 $j$ 枚端点及其位置，再以这批端点加 $b$ 作一份电流的源。两种概率分别除以上式对应的首、次因子。这是两份独立的**原零场有源电流**。可在有限自由盒先将 (2) 右端事件放宽为“在固定根盒中未接通”再耗尽；原磁源截断由正项和指数矩处理。[一般换源与构造](https://arxiv.org/html/2406.15243v2#S2.SS1)

## 从固定胞的奇磁矩识别两种根律

将两个根平移至 $0,u$。在一个固定根盒中，对任一组不同的边 $F$，置
$$
 T_F=\prod_{e\in F}(\tanh\beta_c)^{1-2(n_e\bmod2)} .
$$
以根 $i$、奇端点云的响应记为 $W=\sinh Y$ 或 $Y$。高温奇边展开在 $F$ 上切换奇偶，给
$$
 E_{\Pi_i^{(W)}}T_F=
 \frac{\langle \sigma_{\{i\}\triangle\partial F}\, W\rangle_0}
      {\langle\sigma_i W\rangle_0}.
$$
对 $W=\sinh Y$，借奇性该式等于有场局部奇观测的均值之比；[固定胞方向定理 (1)–(5)](cell-response-direction.md)给其极限正是 $i$ 根单有源 IIC 中的 $E^{i\infty}T_F$，源的固定强度和宏观位置均可保留。对 $W=Y$，也可直接以第一色的终端抽样。分母 $\gtrsim b_R\chi_R$，任何固定根盒内的终端权至多 $C b_R$，故终端逃向无穷，再用 Panis 的单端局部收敛。各估计在紧宏观位置上一致。

$T_F$ 在有限边盒的全部子集上张成奇偶图样的观测空间，两种单边函数 $1,(\tanh\beta_c)^{1-2(n\bmod2)}$ 线性独立。给定全图奇偶后各边重数按固定奇偶的 Poisson 权独立抽取，与远端选择无关。因此两种根电流的**正重数键图**也分别局部趋于普通单有源 IIC。两份原电流独立，故联立局部极限仍独立。对任意 $\varepsilon>0$，由所引的一端结论，先取固定盒使两根在该盒内已连通的概率大于 $1-\varepsilon$，随后才令 $R\to\infty$。于是 (2) 的避让因子趋零。$\langle\sigma_b\sinh Y\rangle_0=Z_R(f)m_b$，且逐项非负给 $\langle\sigma_aY\rangle_0\le Z_R(f)m_a$，其中 $Z_R(f)$ 在晚尺度一致有界。代回 (2) 即证 (1)。


对任意固定的非零正高斯源形状和 $0<t\le T<\infty$，把 $Y$ 换为 $tY$ 后 (1) 还对整个强度区间一致，包括随格距任意下降的 $t$。确实，$t$ 留在正紧集时固定胞的局部收敛和磁化下盖一致；若 $t\downarrow0$，第二色中恰有一枚远端的权重占比至少 $e^{-t^2 E Y^2/2}$。这因为逐项 Wick 上盖给 $\langle\sigma_b\sinh(tY)\rangle\le t\langle\sigma_bY\rangle e^{t^2EY^2/2}$。在单远端事件上第二色恰服从 $\Pi_b^{(1)}$。因而小磁强下的局部合流也一致，(2) 中 $\langle\sigma_a tY\rangle/m_a(tY)$ 的上盖仍由 $Z_R(t f)$ 支付。对一组固定源形状作对角选取，也允许上端 $T=T(R)$ 充分缓慢地趋于无穷。

## 对完整有限胞和磁场导数的后果

对固定胞中任意有界、翻转偶的观测 $F$，有
$$
 \langle F(\tau_a\sigma)\rangle_Y-\langle F\rangle_0
          =o_f(m_a^2)=o_f(\chi_R/R^3) .                                                     \tag{3}
$$
为证，用 Walsh 展开只需偶自旋积。取边界为其自旋集的一组固定边；Edwards–Sokal 耦合将它表示成这些边的有界乘积读数。非负场与零场的普通 FK 边可单调耦合，每条固定边 $ij$ 不同的概率恰为 $(1-e^{-2\beta_c})(\langle\sigma_i\sigma_j\rangle_Y-G_{ij})/2$。用 (1) 对有限多条边求和。固定邻点的磁化与 $m_a$ 两侧可比，由固定胞结果或格上有限能量比较可得。[偶胞的局部 FK 公式 (LE6)–(LE11)](../../critical-3d-ising-conformal-limit-phase-2-session-6/work/local-even-response.md)

令 $\mathcal N_R=R^3 b_R$。固定有限组高斯窗时，$\mathcal N_R^2\operatorname{Cov}_0(F,e^{\sum_j z_jX_{1/R}(f_j)})$ 在复参数紧集局部有界，由原格偶槽换源的两条跨腿及 Wick 包络给出。[两条跨腿的绝对级数](cell-response-direction.md) 对任意实正强度组它趋零，因而正规族与解析唯一性给每个固定复紧集的收敛及全部有限阶导数收敛。在实强度处，$\mathcal N_R^2(\langle F\rangle_Y-\langle F\rangle_0)$ 的每个固定源强导数也趋零，因为分母在实紧集附近一致无零。对各磁窗中心也可沿用同一复平移包络，得到位置导数版本。这把既有的两枚遥远固定自旋的能量退耦推广到完整外场及其全部有限源导数。

取固定格位移 $e\ne0$，从两份同场独立自旋配置可直接读出
$
 V_R(v;f)=G(e)-\tfrac12 E_{Y}^{\otimes2}
 [(\sigma^{1}_v-\sigma^{2}_v)(\sigma^{1}_{v+e}-\sigma^{2}_{v+e})].
$
(1) 及上一段的位置导数使 $\mathcal N_R^2V_R(v;f)$ 的连续位置剖面，与 $(\mathcal N_R m_v)^2$ 之差在每个固定实紧集以 $C^1$ 范数趋零。这里用 $m_{v+e}$ 的剖面只是 $m_v$ 剖面的 $e/R$ 平移，且有共同二阶导数上盖。$\mathcal N_Rm_v$ 在该紧集有统一正下界，故对任一单位向量 $e_1$ 沿格段积分得
$
 \frac R2\log\frac{V_R(v+e_1;f)}{V_R(v;f)}
       -R\log\frac{m_{v+e_1}}{m_v}\ \longrightarrow0 .                                  \tag{4}
$
取 $v=0$，用[定向格键选择定理](bond-magnetization-response.md)中的可数预定分离高斯源族，(4) 左边的第一项对每个源全实尺度收敛，当且仅当原场全实格距唯一。该读数只用两条相邻位置的有场连通协方差及一个零场常数，允许正磁化本身随尺度趋零。(3) 同时说明同胞图样与其全翻转图样的概率之和在二阶磁化标度上没有独立贡献。这个消去只用融合的固定格胞，距离与 $R$ 同阶的四端仍须单独比较。
