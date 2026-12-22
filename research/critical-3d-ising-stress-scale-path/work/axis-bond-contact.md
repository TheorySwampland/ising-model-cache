# 原轴键差的二阶磁接触、格点通量和磁窗挖去薄层

用[两正窗的原轴键差](axis-bond-response.md)的符号
$$
 D_x=\sigma_x L_x,\qquad
 L_x=\sigma_{x+e_2}+\sigma_{x-e_2}-\sigma_{x+e_3}-\sigma_{x-e_3},
 \qquad A_R^2=R^3\chi_R,\quad U_R=A_R/R^3 .
$$
以下给原轴键在首枚普通磁窗穿过锚、第二枚普通磁窗保持正物理间距时的**全尺度幂下界**，并使两磁窗本身始终分离。首窗挖去宽 $O(\log R)$ 格的相遇层后，幂下界仍成立。证明用到双镜正图的符号、原二点的[相对衰减](point-ratio.md)与一个二维离散望远镜。并给出全部固定磁阶上源读法的精确二阶接触，以及两枚严格外窗的墙投影消去判据。

## 源击中锚时的完整算符

逐构形 $D_x\sigma_x=L_x$。写 $\mathcal D=\partial_2^2-\partial_3^2$，$\mathcal D_{\rm lat}=T_{e_2}+T_{-e_2}-T_{e_3}-T_{-e_3}$。任意固定紧支光滑 $h$ 及磁积 $\mathcal F_R$，包括重叠的磁源，有精确有限格距等式
$$
 \frac{R^2}{A_R}\sum_x h(x/R)\langle D_x\sigma_x\mathcal F_R\rangle
 =\langle X_R(R^2\mathcal D_{1/R}h)\mathcal F_R\rangle
 \longrightarrow\langle\Phi(\mathcal D h)\mathcal F\rangle.             \tag{1}
$$
$\mathcal D_{1/R}$ 对宏观测试移位 $1/R$，收敛沿原有磁矩子列，不需新应力紧性。因而在未经额外归一的应变体积和里，将一枚完全分离的原磁腿 $F$ 换成 $F+(R^2/A_R)\sigma_x$ 所产生的**全部固定阶读数之差**就是 (1)，这里其余磁积仍为 $\mathcal F_R$。当 $\chi_R/R\to\infty$，这项源读法改动本身以一致范数趋零。对一正传播磁切线，取 $h$ 为原点附近非负小窗、另一个磁窗在第二轴远处的正小球，Yukawa 混合满足 $k''(r)-k'(r)/r>0$，使 (1) 的极限严格正。这是具体的二阶磁后代算符进入接触读数。

这里的 $\chi_R/R\to\infty$ 也可定量付清。[Duminil-Copin–Panis 定理 1.3，式 (1.13)](https://arxiv.org/html/2404.05700v2#S1.Thmtheorem3) 在三维、固定 $\beta=\beta_c$ 的原式为
$$
 q(n)\ \ge\ \frac{c_1/\beta_c}
 {\chi_{4n}+n\sum_{k=0}^{4n}(k+2)q(k)},\qquad N_1\le n\le L(\beta_c)=\infty .
$$
此处 $q(0)=1$，正整数 $k$ 有 $k+2\le3k$，固定 $1/\beta_c$ 可吸收入常数。MMS 逐 $\ell^1$ 球壳给 $\sum_{k=1}^{4n}k^2q(k)\le C\chi_{4n}$；用红外 $kq(k)\le C$ 在 $\ell=\lceil\sqrt{\chi_{4n}}\rceil$ 前估计、之后提取 $1/\ell$，得 $\sum_{k=0}^{4n}(k+2)q(k)\le C\sqrt{\chi_{4n}}$。固定比例滑尺度比较 $\chi_{4n}\le C\chi_n$ 和红外 $\chi_n\le Cn^2$ 遂给 $q(n)\ge c/(n\sqrt{\chi_n})$。又 $\chi_n\ge cn^3q(n)$，故 $\chi_n\ge cn^{4/3}$，(1) 所需的源幅度 $R^2/A_R$ 至多 $CR^{-1/6}$。这一推导没有假设临界指数存在。

## 远磁腿的全尺度通量

存在固定光滑非负 $g$，支撑在负第二轴的开扇区及其一块有界延伸中，并有原点附近的固定小锚球 $B$，使
$$
 \langle D_x\sigma_x X_R(g)\rangle\ \ge\ c\,\frac{R q(R)}{A_R},
 \qquad x/R\in B,\quad q(R)=\langle\sigma_0\sigma_{\lfloor R\rfloor e_1}\rangle . \tag{2}
$$
若该尺度子列在 $e_1$ 有传播核，则 $q(R)/U_R^2\to k(e_1)>0$，右侧为 $c U_R/R^2$ 的量级。该量级的匹配上界由把二阶差移至 $g$ 并以 $C\chi_R$ 控制行和得到。公式 (2) 本身对所有充分大临界尺度成立。

令 $a=e_2+e_3,\ b=e_2-e_3$，则
$$
 \mathcal D_{\rm lat}=(T_a-1)(T_b-1)T_{-e_2}.
$$
$G(u)=\langle\sigma_0\sigma_u\rangle$，过 $x$ 的两斜镜把根差 $L_x$ 写成 $-4d_{x+e_2}$。在 $--$ 扇区，一枚磁自旋的 $d$ 项符号也是负。双镜正展开逐点给 $\mathcal D_{\rm lat} G(y-x)=\langle L_x\sigma_y\rangle\ge0$ 于该扇区；同号也适用于 $++$。因此在 $--$ 的正 $g$ 中可只保留下列点，并无需剪去其余点后另付误差：
$$
 y=x-(e_2+i a+j b+t e_1),\qquad
 i,j=I,\ldots,J-1,\qquad |t|\le R/8,\quad
 I=\lceil R/16\rceil,\quad J=\lceil K R\rceil .
$$
对每个 $t$ 用 $G(-u)=G(u)$ 并就 $i,j$ 相继望远镜，和恰为四个角值
$$
 G(Ia+Ib+te_1)-G(Ia+Jb+te_1)-G(Ja+Ib+te_1)+G(Ja+Jb+te_1).
$$
第一角距的 $\ell^1$ 范数小于 $R$，MMS 给其下界 $q(R)$；两个负角的最大坐标均至少 $J$，故各至多 $q(J)$。取一个固定大 $K$ 使 $q(J)\le q(R)/4$，可由任一固定 $0<b_0<1$ 的原二点相对衰减保证。每层至少留下 $q(R)/2$，共有 $\asymp R$ 个不同的 $t$。这些点在宏观变量中对全部 $x/R\in B$ 落在 $--$ 内的同一紧集上，并同原点留有固定余量；可选 $g$ 在其上为一且支撑仍在所有这些 $--$ 扇区中，得到 (2)。

甚至在远处**每个轴向格点**也有 $\langle L_x\sigma_{x+ne_2}\rangle\ge c q(n)/n^2$。MMS 使该值至少是 $q(n-1)-2q(n)+q(n+1)$。轴正传递给 $q(n)=\int_0^1 s^n\,d\mu(s)$；由 $q(Kn)\le q(n)/2$ 和 Cauchy--Schwarz，
$$
 q(n)/2\le q(n)-q(Kn)
 \le (K-1)n \sqrt{q(n)\int s^n(1-s)^2d\mu(s)} .
$$
积分不大于上述二阶格差。二维格通量 (2) 从这个方向上自然的曲率符号进一步读到了一个体磁窗的幅度。

同一正幂可直接在有限磁场、有限铁磁键改动中测量。给锚 $x$ 加磁场 $t$，并在其正负第二轴邻键中等概率选择一条增强 $\lambda>0$；另一模型改选正负第三轴。对任意零源基线磁积 $\mathcal F$，两模型读数之差为
$$
 \frac{\tanh\lambda}{2(1+\tanh\lambda\,q(1))}
 \{\langle D_x\mathcal F\rangle+\tanh t\,\langle L_x\mathcal F\rangle\}.
 \tag{2a}
$$
这由 $(1+\tanh t\,\sigma_x)(1+\tanh\lambda\,\sigma_x\sigma_{x+v})$ 直接展开；两分母由轴对称和零场翻转完全相同。若 $\mathcal F=X_R(g)$ 为上述一枚远处普通磁窗，第一项由奇性为零，故 (2) 逐锚给正的 $c(t,\lambda) Rq(R)/A_R$。测量端完全位于远处，锚磁场与几何改动均是真实有限参数。对一般外磁积取 $t$ 与 $-t$ 的差只留下 (1) 的二阶磁接触，取两者平均只留下原零场的轴键差读数。

原轴向二点在三维还有一个无指数假设的全尺度对数增益，
$$
                         q(n)\ge c\,\frac{\log(2n)}{n^2}.                 \tag{2b}
$$
使用的已知格点输入为[临界二点下界定理 1.3，式 (1.13)](https://arxiv.org/html/2404.05700v2#S1.Thmtheorem3)、MMS 上比较及三维红外界；正传递谱 $q(t)=\int_0^1 s^t d\mu(s)$ 给所有 $t>0$ 的对数凸性，与整数原值一致。固定充分大 $C_0$，使 $kq(k/2)\le C_0$ 及 $nq(n)\le C_0$ 对整数 $k,n\ge1$ 成立（半整数由单调性和相邻整数界）。对 $1\le k\le n$，在 $k/2,n$ 之间对 $k$ 作对数凸插值，后一端的权重 $\theta=k/(2n-k)\ge k/(2n)$。于是
$$
 kq(k)\le C_0[kq(n)/C_0]^\theta
       \le C_0\exp[-(k/(2n))\log(C_0/(nq(n)))] .
$$
令 $B_n=1+\log(C_0/(nq(n)))$。对几何级数求和，得 $\sum_{k\le n}kq(k)\le Cn/B_n$（对数小于一时直接用红外）。$n<k\le4n$ 的部分至多 $C n^2q(n)\le Cn/B_n$。MMS 依最大坐标分壳又给 $\chi_{4n}\le 1+Cn\sum_{k\le4n}kq(k)$。既有红外与式 (1.13) 直接给 $q(n)\ge c/n^2$，故 $B_n=O(\log(2n))$。特别 $k=0$ 项贡献的 $2n$ 也为 $O(n^2/B_n)$。其余 $k+2$ 权至多 $3k$；式 (1.13) 因此给 $n^2q(n)\ge c B_n$。若 $q(n)\ge n^{-3/2}$，(2b) 已成立；其余情形 $B_n\ge\frac12\log n-O(1)$，亦得 (2b)。这个论证没有将该文的“若 $\eta$ 存在”结论当作逐点下界。于是 (3) 的全尺度体积下界可加强为 $c_hR^{-3}\log(2R)$，(7) 的跨配对体积下界可加强为 $c_hR^{-2}\log^2(2R)$。

## 两枚固定正窗及可移除的近锚层

首窗 $f$ 要允许应变锚在其正平台内，但无需随锚移动。记 $u_\pm=(u_2\pm u_3)/\sqrt{2}$，选
$$
 f(u)=\alpha(u_1)\,\varphi(u_+-\delta)\,\varphi(u_--\delta),
$$
其中 $\alpha\ge0$ 在零附近正，$\varphi$ 为非负、偶、在正半轴非增的光滑紧支窗；二者支撑及 $\delta>0$ 皆可小到与 $g$ 严格分离，且 $\varphi(\delta)>0$。选小球 $B$ 使 $f(x/R)\ge c$ 且两斜坐标均小于 $\delta$。对每个过 $x$ 的镜对，在正侧的这个单因子权重不小于其反侧值。两因子可乘，故折叠的 $F=X_R(f)$ 正好具有 $A_F+B_F+C_F-E_F$ 的符号，四个大写量各是相应角色的非负线性组合（包括镜上退化轨道）。$g$ 全在 $--$，其符号为 $A_G-B_G-C_G-E_G$。真实 $\langle D_xFG\rangle$ 的幸存四项全部非负。特别保留 $A_F$ 在真实固定轨道 $x$ 的单点即可，(2) 给
$$
 \langle D_x X_R(f)X_R(g)\rangle
   \ge \frac{f(x/R)}{A_R}\langle L_xX_R(g)\rangle
   \ge c\,\frac{R q(R)}{A_R^2}.                                      \tag{3}
$$
对固定非负非零 $h\in C_c^\infty(B)$，裸体积和至少 $c_h R q(R)/\chi_R$。由原三维红外 $\chi_R\le C R^2$ 及临界逐点下界 $q(R)\ge c R^{-2}$，这是全尺度的 $c_hR^{-3}$；在有传播的实际磁切线上加强到 $c_hR^{-2}$。这里第一磁窗穿过三维锚球，两枚磁窗彼此始终保持严格正的物理间距。

还可从第一腿**删去包含锚的整层**，而不是另添一个格点磁源。令
$$
 F_{x,d}=A_R^{-1}\sum_{|y_1-x_1|\ge d} f(y/R)\sigma_y,\qquad
 1\le d=o(R).
$$
两次斜镜均不改第一坐标，故原折叠正锥不变。格点 $y=x+d e_1$ 是两镜的固定轨道，只读 $a_y=\sigma_y$，系数仍至少 $c/A_R$。沿 $x$ 到 $y$ 的直线，所有中间点亦为固定轨道；给定全部角色模长，线上的 $a$ 位恒存在，每条原轴邻边有强度 $\beta_c$。条件符号的多体铁磁 GKS 先给
$\langle a_xa_y d_pE_G\rangle_r\ge\langle a_xa_y\rangle_r\langle d_pE_G\rangle_r$，再仅保留这条链的铁磁键，得第一因子至少 $(\tanh\beta_c)^d$。$p=x+e_2$。如此
$$
 \langle D_x F_{x,d}X_R(g)\rangle\ge
           c(\tanh\beta_c)^d\,R q(R)/A_R^2.                            \tag{4}
$$
如果 $d=\lfloor\epsilon\log R\rfloor$，首次磁读取与每个锚均相隔发散的格点距离，(3) 中裸应变体积和的幂次只额外损失 $\epsilon|\log\tanh\beta_c|$。对支撑差的非负包络使用两点行和，均方误差 $\sup_{x/R\in B}\|F_{x,d}-X_R(f)\|_2^2\le C d/R$；固定高阶误差由磁配对界同样消失。因此这是真实磁场读法中留下同一极限的挖层。它建立在消失物理间距处；三个固定宏观分离窗的原下界仍见[轴键原稿](axis-bond-response.md)。

## 两个严格外窗的墙投影判别

原轴键与面对角键在同一类源投影上服从不同的**逐构形条件恒等式**。取经过 $x$、交换 $e_2,e_3$ 的镜面，$\eta$ 为整面自旋。取正侧 $p=x+e_2,\ q=x-e_3$，$P=\sigma_p-\sigma_q$，则 $D_x=\sigma_x(P-\theta P)$。任意两个正侧磁多项式 $F,G$，记 $m_F=\mathbb E[F\mid\eta]$，$k_F=\operatorname{Cov}(P,F\mid\eta)$。由[两半的真实 Gibbs 条件独立](plane-regression.md)，
$$
 \langle D_x F\,\theta G\mid\eta\rangle
       =\sigma_x(k_Fm_G-m_Fk_G).                                     \tag{5}
$$
因此任一有限窗组的条件响应矩阵是反对称矩阵，秩至多二，其四阶 Pfaffian 逐条件精确为零。对两枚各自去掉墙条件均值的磁源则
$\langle D_x(F-m_F)\theta(G-m_G)\mid\eta\rangle=0$。只投影第一腿留下 $\sigma_x k_F m_G$，只投影第二腿留下 $-\sigma_x m_F k_G$。这是未经改动的最近邻轴键，在两枚均与根及镜面严格分离的普通磁窗上所测得的外部响应分解。与同稿面对角键测得的条件传播量之积比较，此轴分量在两腿均去掉墙回归时完全消失。因此两正窗原有的严格分离响应必须通过至少一个真实的墙条件均值传递，不可能由两侧同时保留的条件涨落单独产生。公式 (5) 未将平均后的反对称矩阵秩也限制为二。

## 在三个严格分离的区域中测量补偿的符号和幂次

式 (5) 的两个因子各有可以直接测量的原两点均值。令 $b_F=\sigma_xm_F$。给定镜墙的半空间独立立刻给
$$
 \mathbb E b_F=\langle\sigma_x F\rangle,\qquad
 \mathbb E k_F=\langle (P-\theta P)F\rangle=\langle L_xF\rangle .
$$
所以真实原矩的精确分解为
$$
 S_x=\langle D_x F\,\theta G\rangle=W_x+\Gamma_x,\qquad
 W_x=\mathbb E k_F\,\mathbb E b_G-\mathbb E b_F\,\mathbb E k_G,\quad
 \Gamma_x=\operatorname{Cov}_\eta(k_F,b_G)-\operatorname{Cov}_\eta(b_F,k_G).
 \tag{6}
$$
此处两个协方差均在**同一面真实自旋的边际**中计算。因 $L_x$ 对当前镜奇、$\sigma_x$ 对镜偶，$W_x$ 也等于原两项跨配对
$\langle L_xF\rangle\langle\sigma_x\theta G\rangle+
  \langle\sigma_xF\rangle\langle L_x\theta G\rangle$。$\langle\sigma_x L_x\rangle=0$，故原有号四阶累积量恰好是 $\Gamma_x$。改为两份独立墙样本，分别读二因子，则行列式给出 $W_x$；两者的差由一张镜面内的反对称协方差完全承担。

现在取两枚**各自远离锚球且互相分离**的固定正窗 $F=X_R(f),\theta G=X_R(g)$。将第一窗放在 $++$、第二窗放在 $--$，相应宏观平台分别覆盖 (2) 的正向矩形及负向矩形；这两块紧实区域彼此及与锚球均有正的欧氏间距，与 $R$ 无关。过 $x$ 的镜变动时 $G=\theta_x X_R(g)$ 随之变，但实际被测的 $f,g$ 固定。对 $F$ 和物理的 $\theta G$ 分别应用 (2)，再各保留其近角旁一块具有 $\asymp R^3$ 个点且距 $x$ 的 $\ell^1$ 距离小于 $R$ 的正平台，MMS 得
$$
 \mathbb E k_F\ge c R q(R)/A_R,\qquad
 -\mathbb E k_G\ge c R q(R)/A_R,\qquad
 \min(\mathbb E b_F,\mathbb E b_G)\ge cR^3q(R)/A_R .
$$
特别全尺度、逐锚有
$$
 W_x\ge c\,R^4q(R)^2/A_R^2,\qquad
 \max\{S_x,\,-\Gamma_x\}\ge W_x/2.                                  \tag{7}
$$
有传播的磁子列给 $W_x\gtrsim U_R^2/R^2$；更确切地，用二阶位移移到两个整窗，在 $z=x/R$ 的紧集有
$$
 \frac{R^2 W_x}{U_R^2}\longrightarrow
 (\mathcal D K*f)(z)(K*g)(z)+(K*f)(z)(\mathcal D K*g)(z)>0 .
$$
严格正号亦由上面的格通量和 $q(R)/U_R^2\to k(e_1)>0$ 保证。体积应变和中非负 $h$ 给 $\sum h W_x\ge c_h R^4 q(R)^2/\chi_R$，亦即普适的至少 $c_h R^{-2}$；传播子列的量级至少是 $c_h\chi_R/R^2$。对总和可作同一个二择：若原轴键应变和小于该明确 $W$ 总和的一半，则真实墙协方差的反对称组合必为负，绝对值至少为另一半。这个结论给出三处宏观分离时、原四点需要怎样在一张墙的可测涨落中抵消跨配对及其付出的自然幂幅度。它未证明原两正窗在每一尺度都落在第一支。


最后有一个直接联系原平移问题的全尺度选择。若 $R^3q(R)/\chi_R$ 沿某个尺度列趋零，则由[归一化磁场紧性与分离点收敛](../input/foundation.md) 抽取一个实际原磁切线，其 $k(1)=0$。正 Yukawa 质量表示迫使传播谱为零；固定磁归一使剩余接触方差严格正。[原 Gibbs 接触分解](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/gibbs-contact-splitting.md) 因而给纯 Gaussian 白噪声切线，已有[原白体积得分](white-volume.md)在这条实际子列实现所需全阶一次平移 Ward。反之，只须排除实际纯白切线，就有 $q(R)\ge c\chi_R/R^3$ 在一切充分大尺度成立。代回 (7) 得三个固定分离区域上真正的全尺度判别
$$
 \max\{S_x,-\Gamma_x\}\ge c\,U_R^2/R^2,\qquad
 \max\Big\{\sum_x h(x/R)S_x,-\sum_x h(x/R)\Gamma_x\Big\}
           \ge c_h\,\chi_R/R^2.                                      \tag{8}
$$
如果在同一尺度列上这两种可测量相对于相应单位同时趋零，该列便具有上述完整 Ward 的纯白子列。对于其余尺度，公式 (8) 没有排除原轴剪切小而墙上的负连通补偿达到自然幂的第二支。
