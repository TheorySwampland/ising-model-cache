# 固定原位公共占点的乘积与条件根律

两份独立的三维临界无限自由 FK–Ising 图在同一盒 $Q_R=[-R,R]^3\cap\mathbb Z^3$ 中，各自选一枚簇（例如盒内占点最多的完整簇，平局照同一规则只读本图）。用 $\sqrt{R^3\chi_R}$ 归一每份盒内单簇占点测度 $\mu_{i,R}$，用 $\chi_R=\sum_{Q_R}G$ 归一原坐标下两簇共有站点的测度 $\nu_R$，空间均缩放为 $x/R$。设 $p_*<3/2$，取[磁化率纪录](intersection-measure.md)上的任一单簇联合极限 $(\mu_1,\mu_2)$。则原位公共测度沿同一子列联合收敛，其极限完全由这两份质量确定。取非负光滑单位积分核 $\varphi$，支撑在单位球，$\varphi_\epsilon(z)=\epsilon^{-3}\varphi(z/\epsilon)$。对任意有界 Lipschitz 测试 $f$ 和 $0<\epsilon\le1/4$，有
$$
 E\left|\nu(f)-\iint f(x)\varphi_\epsilon(x-y)\,
                        \mu_1(dx)\mu_2(dy)\right|^2
             \le C_f\epsilon^{3-2p_*}.                                \tag{1}
$$
位移准确固定为零，允许 $f$ 在盒面非零。从而沿二进 $\epsilon\downarrow0$ 卷积读数还几乎处处收敛，由所选的任一标准核得到同一公共质量。独立选出的最大簇在此前给出的非零分支上满足此式；(1) 本身不以反泡下界为前提。若已知 $G(x)\asymp(1+|x|)^{-p}$、$1\le p<3/2$，同一证明覆盖所有趋于无穷的半径列，右边用 $3-2p$。

## 在固定原位比较同一份交点名单

令 $a_x=f(x/R)\mathbf1_{Q_R}(x)$。对两图内全部簇对 $C,D$ 同时写
$$
 J_{CD}(v)=\chi_R^{-1}\sum_x a_x\mathbf1_C(x)\mathbf1_D(x-v).
$$
这里第二站先允许落到盒外。置 $A_f(y)=\sum_x a_xa_{x+y}$，则独立性与同簇指标给**固定位置**的恒等式
$$
 \begin{aligned}
 E\sum_{C,D}[J_{CD}(0)-J_{CD}(v)]^2
 &=\chi_R^{-2}\sum_y A_f(y)G(y)[2G(y)-G(y+v)-G(y-v)]\\
 &=\chi_R^{-2}\sum_y \Delta_v(A_f G)(y)\,\Delta_vG(y),              \tag{2}
 \end{aligned}
$$
其中 $\Delta_v H(y)=H(y+v)-H(y)$。第一图的两测试站相距 $y$；第二图因两个指标之差有四项，产生上面的二阶差分。第二行通过平移求和得到，不要求核的二阶差分点态同号。此前[平移公共质量的强紧性](translated-intersection.md)对一个簇对的位移函数给空间平均控制；(2) 直接支付原位本身的均方费用。

纪录 $R=R_j$ 有 $3/2<s_0\le s_j\uparrow s=3-p_*\le2$，$\chi_l\le C\chi_R(l/R)^{s_j}$ 对 $1\le l\le C_0 R$ 成立。写 $d_v=|v|_\infty$，$1\le d_v\le R/2$。在 $|y|\le C d_v$ 以及其平移附近，(2) 右侧绝对值由 $C_f R^3 B_{C'd_v}/\chi_R^2$ 控制，至多 $C_f(d_v/R)^{2s_j-3}$。在远处 $|y|\asymp l\gtrsim d_v$ 的二幂壳上，MMS 和离点一阶格梯度分别给 $|G|\le C\chi_l/l^3$、$|\Delta_vG|\le C d_v\chi_l/l^4$（近区常数取得充分大）。又 $|A_f|\le C_fR^3$、$|\Delta_v A_f|\le C_f R^2d_v$，后者分别计盒面改变的站和内点测试值的改变量。故每壳的贡献至多
$$
         C_f(d_v/R)^2(l/R)^{2s_j-5}.
$$
只需算到 $l\le C R$，等比和仍为 $O_f((d_v/R)^{2s_j-3})$。这里 $B_l=\sum_{Q_l}G^2$ 的纪录上界、MMS 与格梯度输入均见[纪录与离点梯度](translated-intersection.md)。

再令 $J^Q_{CD}(v)$ 要求 $x-v\in Q_R$，以便完全由两份盒内质量构成。在 $J_{CD}(v)-J^Q_{CD}(v)$ 中只有 $O(R^2d_v)$ 个面层站点可作第一站。对所有簇对将此差平方求和后取期望，相同相对位移使每对站的连通因子为 $G(y)^2$，故总费用至多 $C_f R^2 d_v B_{2R}/\chi_R^2\le C_f d_v/R$。由于 $0<2s_j-3\le1$，合并得到
$$
 E\sum_{C,D}|J^Q_{CD}(0)-J^Q_{CD}(v)|^2
              \le C_f(d_v/R)^{2s_j-3}.                                 \tag{3}
$$
此式保留涵盖所有簇对的同一枚原始占点，在选出簇对后仍给相同上盖。

用权 $R^{-3}\varphi_\epsilon(v/R)$ 对 $J^Q_{CD}(v)$ 平均，结果恰为 $\iint f(x)\varphi_\epsilon(x-y)\,\mu_{1,R}(dx)\mu_{2,R}(dy)$。固定 $\epsilon$ 后这些权之和随 $R\to\infty$ 趋一。由 (3)、Jensen 及 $E|J^Q_{CD}(0)|^2\le C_f R^3B_{2R}/\chi_R^2\le C_f$，均方误差的上极限至多 $C_f\epsilon^{2s-3}$。单簇和交点质量均紧，对联合聚点以非负连续平方测试用下半连续性得到 (1)。固定核的读数仅用两份极限质量；再送 $\epsilon\downarrow0$，任一聚点中的 $\nu(f)$ 必为它们的同一均方极限。用可数稠密测试识别正测度，从而即使只先指定了两单簇的联合极限，也能识别整列的公共测度。二幂带宽的几乎处处结论由可求和的均方误差得到。

## 抽取同一真实交点时的两份簇环境

取两份规则相同的单图选择，故极限 $\mu_1,\mu_2$ 独立同律。其均值测度 $\lambda=E\mu_i$ 有紧支撑和有限质量。它有 $L^2(\mathbb R^3)$ 密度 $h$，并且
$$
       E\nu(dx)=h(x)^2\,dx,\qquad
       E[\nu(dx)\mid\mu_i]=h(x)\mu_i(dx) .                            \tag{4}
$$
先在 (1) 取 $f=1$、$\varphi=\psi*\check\psi$，其中 $\psi$ 光滑非负、对称、支撑在半个单位球且积分为一。卷积读数的期望为 $\|\psi_\epsilon*\lambda\|_2^2$，在 $\epsilon\downarrow0$ 时有界。弱 $L^2$ 紧性与测度意义的逼近恒等遂给 $\lambda=h\,dx$，卷积也在 $L^2$ 强趋于 $h$。

对任意有界可测单簇标记 $F$，记 $h_F\,dx=E[F(\mu_i)\mu_i(dx)]$，则 $|h_F|\le\|F\|_\infty h$。对两份图分别乘标记 $F_1,F_2$，(1) 中卷积读数的期望由独立性准确等于 $\int f h_{F_1}(\varphi_\epsilon*h_{F_2})dx$（取上述对称核）。送带宽至零得到
$$
 E[F_1(\mu_1)F_2(\mu_2)\nu(f)]
              =\int f(x)h_{F_1}(x)h_{F_2}(x)dx .                      \tag{5}
$$
先后置标记为一即得 (4)。$h$ 的 Lebesgue 版本对 $\mu_i$ 几乎处处也有确定意义，因为其均值为 $h\,dx$。

当 $E\nu(1)>0$，以 $\nu(dx)dP/E\nu(1)$ 抽一个公共标记站。由 (5)，站的位置密度为 $h^2/\int h^2$。给定该位置 $x$，两枚宏观簇质量的条件律独立，每一枚都是单簇质量在 $x$ 的 Palm 律，即对标记 $F$ 的条件均值为 $h_F(x)/h(x)$。这个结论涉及整个宏观质量测度，不只涉及两幅图各自的微观键窗。它把固定原位交集的极限选择归还给单簇质量极限；这些单簇质量在所有尺度的唯一性及未归一二点振幅仍须建立。

## 未归一的固定位移读数

对任意非零固定格向量 $v$，定义
$$
 \mathcal D_G(v)=\sum_y[G(y+v)-G(y)]^2 .
$$
不用任何严格指数假设。若 $f$ 支撑于盒的内部，则全部半径上有
$$
 \lim_{R\to\infty}\frac{\chi_R^2}{R^3}
       E\sum_{C,D}|J^Q_{CD}(0)-J^Q_{CD}(v)|^2
             =\Big(\int f^2\Big)\mathcal D_G(v),\qquad
 \mathcal D_G(v)\asymp B_{|v|_\infty}\gtrsim \log(2+|v|_\infty).       \tag{6}
$$
第一步先取 $R\to\infty$，第二个比较对所有非零 $v$ 使用同一常数。由于 $f$ 远离面，固定 $v$ 最终无第二站切边误差。红外和一次格梯度给大 $|y|$ 上 $G(y)\le C/|y|$、$|\Delta_vG(y)|\le C_v/|y|^2$，故 $\mathcal D_G(v)<\infty$；$G(0)=1$、$G(nv)\to0$ 给严格正性。在 (2) 中 $R^{-3}A_f(y)\to\int f^2$。展开两个差分的乘积，其主项用 $\sum|\Delta_v G|^2<\infty$ 控制；涉及 $R^{-3}\Delta_v A_f$ 的余项至多为 $C_{f,v}R^{-1}\sum_{|y|\le CR} G(y+v)|\Delta_vG(y)|=O_{f,v}(R^{-1}\log R)$，即得极限。

记 $r=|v|_\infty$。在 $|y|\le Cr$ 的部分直接上盖 $C B_{C'r}\le C' B_r$。在 $|y|\asymp l\ge Cr$ 的二幂壳，用前引梯度与[滑动红外估计 (5)](cylinder-resolvent.md)，即 $q(c l)\le C\chi_r/(r^2 l)$，得该壳的差分平方和至多 $C\chi_r^2/(r^2 l)$；全部远壳至多 $C\chi_r^2/r^3\le C'B_r$。下盖取固定充分大整数 $K$。滑动红外给
$$
 \|G(\cdot+Kv)\|_{\ell^2(Q_r)}
       \le (C/K)\chi_r/r^{3/2}\le (C'/K)\sqrt{B_r}.
$$
故 $\sqrt{\mathcal D_G(Kv)}\ge \sqrt{B_r}/2$，另一方面平移望远镜给 $\sqrt{\mathcal D_G(Kv)}\le K\sqrt{\mathcal D_G(v)}$，得所需下界。

最后，Duminil-Copin–Panis 的临界下界给 $J(R)=\sum_{k\le R}(1+k)q(k)\gtrsim\sqrt R$。置 $a_j=2^{3j/2}q(2^j)$。由轴向单调性，$2^{-k/2}J(2^k)\le C\sum_{0\le j\le k}2^{-(k-j)/2}a_j$（起始有限项可并入）。对 $k\le n$ 平方求和，离散卷积的 $\ell^1*\ell^2$ 界给 $n\le C\sum_{j\le n}a_j^2\le C' B_{2^n}$，末步为内接壳上的 MMS 下界。这证明 (6) 的对数增长。[DCP 点态下界与 $J$ 的比较](cylinder-resolvent.md)

若确有方向一致的固定振幅 $G(x)\sim A|x|^{-p}$，$1\le p<3/2$，则这个占点差的极限还保留未归一振幅。对任一欧氏单位向量 $e$，有
$$
 \mathcal D_G(v)\sim A^2 |v|^{3-2p}
        \int_{\mathbb R^3} (|x+e|^{-p}-|x|^{-p})^2dx
        \qquad(|v|\to\infty).                                          \tag{7}
$$
在任一 $v/|v|\to e$ 的子列上，避开两个奇点并截去无穷远便是格点 Riemann 和；每个相对半径 $\delta$ 的小球贡献至多 $C\delta^{3-2p}$，相对半径 $M$ 外用格梯度逐壳求和至多 $C M^{1-2p}$，两者都已除以 $|v|^{3-2p}$。由旋转变量代换，积分与 $e$ 无关。式 (6) 本身没有选出严格指数或 (7) 的振幅。
