# 两次正交反射给出的剪切符号与固定面轨道的严格亏损

以下全部磁腿属于原三维最近邻临界自由 Ising 态，$F=X_R(f),G=X_R(g)$，$A_R^2=R^3\chi_R$，$U_R=\chi_R/A_R$。两个结论采用不同的磁窗。两个正交反射给出真正面对角剪切的符号和一种只含四点累积量的读法。一个反射配合局部 FK 重接，给固定根、两个远磁窗的反射四点方向差双边界。后一个下界在确切原磁归一化下取得非零量级。

## 四个反射角色

沿法向 $i,j$ 的两道正交平面反射格点；各镜面可过格点，也可过相邻格层的中面。先取对群 $\mathbb Z_2^2$ 对称的有限自由盒。以对称轴正侧的格点为每个轨道的代表。对于四点轨道，把四个自旋 $\sigma_{\varepsilon_i,\varepsilon_j}$ 写成四个实 Fourier 角色
$$
 S_\alpha=\tfrac14\sum_{\varepsilon_i,\varepsilon_j=\pm1}
                 \chi_\alpha(\varepsilon)\sigma_{\varepsilon_i,\varepsilon_j},
 \qquad T_0=S_0,\quad T_i=S_i,\quad T_j=S_j,\quad T_{ij}=-S_{ij}.
$$
$\chi_0=1,\chi_i=\varepsilon_i,\chi_j=\varepsilon_j,\chi_{ij}=\varepsilon_i\varepsilon_j$。若轨道较小，等价地重复缺失的镜像采样再作同一变换，不容于该稳定子群的角色恒为零。

在每个轨道的独立点计数测度上，**所有 $T$ 单项式的矩都非负**。四自旋有偶数个负号时，恰有一个 $T$ 非零，取值 $\pm1$ 且两号等概率。有奇数个负号时，四者绝对值都是 $1/2$，变号后的四个符号均匀分布在乘积为正的八种情形。故每个单项式对符号的均值为零或正。双点轨道只有两个可能非零的角色，每次恰一个为 $\pm1$，单点轨道只有 $T_0$。即使按只依绝对值的正局部函数重加权，这一矩性质仍成立。

两不同邻接轨道间的最近邻键之和在角色坐标中是 $\sum_\alpha c_\alpha T_\alpha(x)T_\alpha(y)$，$c_\alpha\ge0$。因为可用相同反射标记列举整组键，群正交消去不同角色；落在格点镜面上时只保留共同角色。越过半格镜面到自身镜像的一组键留在单个轨道内，给各 $T_\alpha^2$ 的线性组合，将其指数作为上述正局部重权。故将轨道间耦合指数展开，任一含各轨道 $T$ 的乘积的未归一化期望都由非负项组成。有限盒极限保留这些不等式。这个结论只涉及磁窗的指定反射角色。

取 $F_i$ 关于第 $i$ 镜面奇、关于第 $j$ 面偶，$G_j$ 关于 $i$ 偶、关于 $j$ 奇，二者在正象限都非负。则它们是 $T_i,T_j$ 的非负线性组合（边界点按轨道大小计数）。若两镜面过格点根 $x$，它只给 $T_0(x)$。对任何正象限的 $p$，用以 $x$ 为中心的双反射算子 $\mathrm{Alt}_{ij}\sigma_p=\sigma_{++}-\sigma_{+-}-\sigma_{-+}+\sigma_{--}$，有
$$
 \kappa_4(\sigma_x,\mathrm{Alt}_{ij}\sigma_p,F_i,G_j)
   =\langle \sigma_x\,\mathrm{Alt}_{ij}\sigma_p\,F_iG_j\rangle
   =-4\langle T_0(x) T_{ij}(p) F_iG_j\rangle\le0 .                   \tag{1}
$$
各二点配对均因角色不同为零。此式对任意间距成立，包括发散的介观分裂。特别地，对正象限有同一符号的任意双奇核，可在 (1) 中求和；轴向简单热核的 $D_iD_j p_t$ 即属此类。

若两镜面经过一个 $ij$ 格面的中心，四角属于一个轨道。对同一单个轨道有 $T_0T_{ij}=T_iT_j$：当只有一角色非零时两边均零，其余情况由四个符号积为正得到。因此真正的面对角剪切满足逐构形恒等式及原律符号
$$
 Q=\sigma_{--}\sigma_{++}-\sigma_{-+}\sigma_{+-}
   =-8T_0T_{ij}=-8T_iT_j,\qquad
 \langle QF_iG_j\rangle=-8\kappa_4(T_0,T_{ij},F_i,G_j)\le0 .         \tag{2}
$$
在此累积量的角色基底中，所有二点配对严格缺席。若在一组格面上使用以各面中心平移的同一对光滑磁窗，不等式可直接对任意非负的紧支面权求和。这给出一个允许外磁测试随插入位置平移的联合混合分布测试。固定一对磁窗时，(1)–(2) 只在它们实际具有所需奇偶性的镜面交线上成立。正项展开还控制真实有限磁源。给零场原律乘 $e^{tF_i+sG_j}$ 后，原律反射奇偶性给
$$
 Z(t,s)\langle Q\rangle_{t,s}
 =-8\sum_{a,b\ge0}\frac{t^{2a+1}s^{2b+1}}{(2a+1)!(2b+1)!}
       \langle T_0T_{ij}F_i^{2a+1}G_j^{2b+1}\rangle .
$$
右侧每个矩均非负，因而任意有限实 $t,s$ 都有 $ts\langle Q\rangle_{t,s}\le0$。可再乘若干偶偶、取非负权的磁源的正强度指数，结论和奇偶选取相同。此处控制的是未除去 $Z$ 的分子各阶系数，及除去 $Z$ 后的一点均值符号。正项展开没有给出临界尺度上的统一非零下界。

上述折叠的两镜面还可以同取沿面对角的格点镜面
$(z-x)_i=(z-x)_j$、$(z-x)_i=-(z-x)_j$。两反射分别交换两坐标及交换后同时变号。格点到两镜面的整数法向坐标 $(z-x)_i\mp(z-x)_j$ 在最近邻一步至多变 $1$，故正开侧的边不能一步跳到负开侧；在公共正扇区取代表时，每一组跨不同轨道的边仍能以相同反射标记逐个列举，前述正展开保持成立。此时 $x\pm e_i,x\pm e_j$ 组成一个四点轨道，$x+e_i,x-e_i$ 的双角色符号为正。令 $F_1$ 对第一镜面奇、第二面偶，$G_2$ 对第一面偶、第二面奇，两者在正扇区非负。(1) 及 (2) 分别给出
$$
\begin{aligned}
 &\langle\sigma_x(\sigma_{x+e_i}+\sigma_{x-e_i}
             -\sigma_{x+e_j}-\sigma_{x-e_j})F_1G_2\rangle\le0,\\
 &\langle(\sigma_{x+e_i}\sigma_{x-e_i}
             -\sigma_{x+e_j}\sigma_{x-e_j})F_1G_2\rangle\le0.
\end{aligned}
$$
第一项是原最近邻键能在两轴方向的无迹差。两式也都对上述有限强度倾斜满足相应的符号。故三种非对角面对角剪切及两种独立对角键能差，都有明确的原磁源锥，具体奇偶性随分量的镜面而变。

## 同一原 Ising 系统上沿线的有限强度键比较

现在固定两道镜面及其整条交线，沿交线选任意有限组不同高度 $k$，每层一处上节的四点轨道，给任意 $\lambda_k\ge0$。比较两种全铁磁 Gibbs 改动。在半格坐标镜面的情形，加一条强度 $\lambda_k$ 的面对角铁磁键，第一模型每层连接 $++,--$，第二模型每层连接 $+-,-+$。在面对角格点镜面的情形，只加强原有最近邻键：第一模型将每层中心 $x_k$ 至 $x_k\pm e_i$ 的两键增强 $\lambda_k$，第二模型将至 $x_k\pm e_j$ 的两键增强同样数值。记两律为 $\mu_1,\mu_2$。单独反射一面将两图互换，故零磁源分母精确相等。取各自在正扇区非负、两镜角色分别为 $1,2$ 的 $F_1,G_2$，对任意实 $t,s$ 有
$$
 ts\left(\langle e^{tF_1+sG_2}\rangle_{\mu_2}
       -\langle e^{tF_1+sG_2}\rangle_{\mu_1}\right)\ge0.              \tag{2c}
$$
两生成函数之差中只存 $F_1,G_2$ 均为奇数次的项，且这些项的矩差全非负。层数、间隔及各自的增强强度均任意。

具体地，每层记两因子为 $W_1,W_2$，置 $N=(W_1+W_2)/2,M=(W_2-W_1)/2$，写 $a=\cosh\lambda_k,b=\sinh\lambda_k$。$q_1=\sigma_{++}\sigma_{--},q_2=\sigma_{+-}\sigma_{-+}$，$q_1+q_2=2(T_0^2-T_1^2-T_2^2+T_{12}^2)$ 只依轨道绝对值。面对角键给
$$
 N=a+b(q_1+q_2)/2>0,\qquad M=4b T_0T_{12}.
$$
最近邻键增强时，$\sigma_x$ 是镜面交线上的单点，且
$$
 N=\big[a^2+b^2(q_1+q_2)/2\big]+2ab\,\sigma_xT_0,\qquad
 M=2ab\,\sigma_xT_{12}+4b^2T_0T_{12}.
$$
括号是至少为 $a^2-b^2=1$ 的局部绝对值权。故 $N$ 是正局部绝对值权加非负系数角色单项式，$M$ 全由系数非负、总反射角色双奇的单项式构成。把 $\prod_k(N_k+M_k)-\prod_k(N_k-M_k)$ 展开，只存奇数个 $M$。每一项在原折叠律中用已证正性，余下的所有局部绝对值因子直接吸收到各轨道计数测度。由两镜对称性，磁阶也必须双奇。先在有限对称自由盒证明，再取无限体积极限，即得 (2c)。沿线可选随 $R$ 增长的 $O(R)$ 层，(2c) 仍逐尺度精确；该方向的缩放极限幅度尚无严格下界。

## 两种连通分裂的确切 Hessian 差

对任意两个固定磁腿 $F,G$，无需指定奇偶性，记 $a_F(z)=\langle\sigma_zF\rangle$、$a_G(z)=\langle\sigma_zG\rangle$。在每个面中心 $c$ 用上节的四个角色，令 $K_A=\kappa_4(T_0,T_{ij},F,G)$、$K_B=\kappa_4(T_i,T_j,F,G)$。同一自旋构形上两个局部乘积相等，故四自旋矩及来自两局部腿互配的一项均消去。剩余两种配对应用四角色的乘法公式给出逐面精确的恒等式
$$
 K_A-K_B=S_{ij}(a_Fa_G)(c)=\tfrac14\sum_{\varepsilon_i,\varepsilon_j}
                 \varepsilon_i\varepsilon_j(a_Fa_G)(c+(\varepsilon_i e_i+\varepsilon_j e_j)/2).
                                                                    \tag{2a}
$$
例如由向量腿互配减去标量与双奇腿互配，右侧得到
$S_i a_F S_j a_G+S_j a_F S_i a_G+S_0 a_F S_{ij}a_G+S_{ij}a_F S_0a_G$。
这是局部自旋平方恒等于 $1$ 的四点连通接触，因而对原四点函数不需新的混合估计。现在取任一原二点位移测度收敛的子列，记极限为 $C$，约定 $a_{X_R(f)}/U_R\to C*f$。将两重格点差分移到 $h$，格面格点和即给
$$
 \lim\frac{R^2}{\chi_R}\sum_c h(c/R)(K_A-K_B)
   =\tfrac14\int (\partial_{ij}h)(C*f)(C*g) .
                                                                    \tag{2b}
$$
在宏观紧集上卷积对光滑磁测试一致收敛。若原极限含非零径向 Yukawa 部分，取 $f$ 在 $i$ 奇、$j$ 偶的远球对，$g$ 在 $j$ 奇、$i$ 偶的另一远球对，使它们在正象限非负。在两镜面的交线上，$\partial_{ij}[(C*f)(C*g)]=\partial_i(C*f)\partial_j(C*g)>0$。故可取固定非负 $h$ 支撑在交线旁的一个三维小球，使 (2b) 严格正。这一归一化精确支付两种剪切连通分裂的差；式 (2a) 中相同的四自旋矩仍需另行确定。

同一接触的对角部分也可在格点上取到。在点 $x$ 写 $d_\pm\sigma=\sigma_{x\pm e_i}-\sigma_x$、$\Delta_i\sigma=d_+\sigma+d_-\sigma$，由
$2\sigma_x\Delta_i\sigma+(d_+\sigma)^2+(d_-\sigma)^2=0$ 及
$\kappa_4(\sigma_x,\sigma_x,F,G)=-2a_F(x)a_G(x)$ 得
$$
 -\kappa_4(\sigma_x,\Delta_i\sigma,F,G)
 -\tfrac12\sum_{\pm}\kappa_4(d_\pm\sigma,d_\pm\sigma,F,G)
   =\Delta_i(a_Fa_G)(x).
$$
因此取非对角 $4(K_A-K_B)$、上述对角式，全张量在 $R^2/\chi_R$ 单位下的作用为 $\int H_{ij}\partial_{ij}[(C*f)(C*g)]$。若 $H=\mathrm{sym}\,\nabla v$ 且 $\operatorname{div}v=0$、$v$ 光滑紧支，两次分部后 $\partial_i\partial_j H_{ij}=\Delta\operatorname{div}v=0$，整项确切消失。这个分裂差只能给出一个显式 Hessian 改进。

## 固定面对角的严格双边比较

以下只折叠一个过格点 $x$ 的镜面，记反射为 $\theta$，取
$p=x+e_i$ 或 $p=x+e_i\pm e_j$。$F$ 为奇、在正半侧非负，$G$ 为偶非负，支撑距 $x$ 超过下述固定的局部修改区。存在与远磁窗及尺度无关的 $c_\beta>0$，使
$$
 c_\beta\,\langle(\sigma_p-\sigma_{\theta p})F\rangle\langle\sigma_xG\rangle
 \le -\kappa_4(\sigma_x,\sigma_p-\sigma_{\theta p},F,G)
 \le \langle(\sigma_p-\sigma_{\theta p})F\rangle\langle\sigma_xG\rangle .
                                                                         \tag{3}
$$
这将[固定星形及掩膜的折叠方法](https://github.com/TheorySwampland/ising-model-cache/blob/deafe5f7b0b51769aa9e094d157434fba8469ee9/research/critical-3d-ising-stress-renormalization/work/reflected-split.md)中的严格损失推广到两个外磁腿及面对角位移。[原全阶反射方向上界](https://github.com/TheorySwampland/ising-model-cache/blob/deafe5f7b0b51769aa9e094d157434fba8469ee9/research/critical-3d-ising-stress-renormalization/work/reflected-shear.md)

设 $D$ 是两侧自旋不同的正侧站点集，$A$ 为其补集。给定掩膜后，$D$ 与 $A\cup H$ 上是独立零场铁磁图。令
$$
 J=\mathbf1_{p\in D}\langle\sigma_p F_D\rangle_D,\qquad
 B=\langle\sigma_x G_A\rangle_A .
$$
折叠磁源保留原权（奇源在 $D$ 上取两侧之差、偶源在 $A$ 上取两侧之和，平面采样一次）。$J$ 随 $D$ 增、$B$ 随 $D$ 减，掩膜和固定一处后的掩膜都有 FKG，且各站点两种成员条件概率均有固定正下界。由条件分解
$$
 \kappa_4=2\operatorname{Cov}(J,B),\quad
 2\mathbb EJ=\langle(\sigma_p-\sigma_{\theta p})F\rangle,\quad
 \mathbb EB=\langle\sigma_xG\rangle .
$$
于是非正号和右界直接成立。由于 $J$ 需要 $p\in D$，该条件下的 FKG 还给 $\mathbb E JB\le\mathbb E J\,\mathbb E[B\mid p\in D]$。下面证后一条件均值至多 $(1-c_\beta)\mathbb E B$。

以 $p=x+e_i+e_j$ 为例，记 $c=x+e_j$ 在平面上，$v=x+e_i+2e_j$ 在开侧。比较同一其余掩膜下把 $p$ 放入 $A$ 或 $D$ 的两图。把有限个附近开侧点强制为 $A$，包含 $v$、$x+e_i$ 和 $x+e_i+e_k$，$k$ 是第三轴。增加 $p$ 后只先保留其两条边 $cp,pv$，求和掉新自旋得一条 $c v$ 的额外铁磁耦合 $j_*=\operatorname{arctanh}(\tanh^2(2\beta))>0$，其余边可由 GKS 加回。远处源权不受所加点影响。

对远 $y\in A\cup H$，当 $cv$ 的耦合从 $0$ 增至 $j_*$ 时，$\partial_{J_{cv}}\langle\sigma_x\sigma_y\rangle$ 至少是 FK 中 $x,c$ 同簇、$v,y$ 同另一簇的概率。事实上四自旋矩包含两种不交配对事件，而 $x,y$ 同簇且 $c,v$ 同簇的概率由 FK 关联至少为两连接概率之积。该额外事件的概率在整个耦合区间至少为 $s_\beta\mathbb P(x\leftrightarrow y)$。为见此，令 $K=\{x,c\}$。开 $xc$，闭掉 $K$ 的全部出边。在不接触 $K$ 的固定小盒内打开一组通路，使 $v$ 连到 $K$ 的每个原有外邻点（为正在增加的 $cv$ 边只需闭边）。所有平面外邻点可沿二维平面绕过相邻两站点；$v$ 经 $x+2e_j$ 接入该网络；另一个可能的开侧外邻点 $x+e_i$ 经 $x+e_i+e_k,x+e_k$ 接入。在删 $p$ 图中 $c$ 的开侧邻点缺席。故任一本来从 $x$ 连至 $y$ 的路径在最后离开 $K$ 后，仍有其原尾部并被 $v$ 接上。固定有限边改动的 FK 条件概率比有一致正下界：要求打开的边强度均有固定正下界，额外边只要求关闭且强度有固定上界。该手术给出所称比较。积分可得在这些附近成员均属于 $A$ 时，加入 $p$ 后的 $B^+$ 至少为 $(1+c)B^-$；任意其它成员配置上仍有 $B^+\ge B^-$。对 $p=x+e_i-e_j$ 取反射网络。对 $p=x+e_i$ 用 $K=\{x\}$，新有效边为 $xv$，$v=x+e_i+e_j$，平面四邻居可沿固定环连通；同样得到严格因子。

给定 $p\in A$，上述强制其余有限点入 $A$ 的事件与 $B^-$ 同为 $D$ 的减函数，由 FKG 及有限能量，它与 $B^-$ 的乘积均值至少为 $c'\mathbb E[B^-\mid p\in A]$。其余 $D$ 在 $p\in D$ 条件下随机支配在 $p\in A$ 条件下的分布。因此
$\mathbb E[B\mid p\in A]\ge(1+c'')\mathbb E[B\mid p\in D]$。再用 $p\in A$ 的正概率下界得 $\mathbb E[B\mid p\in D]\le(1-c_\beta)\mathbb EB$，完成 (3)。结论由对称有限自由盒传至题面无限态。

## 同一固定磁窗在一个三维厚窗里的非零量级

取原磁矩子列，其协方差位移测度含非零正径向 Yukawa 部分，其余至多是接触项。[已有子列输入](https://github.com/TheorySwampland/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/nonsummable-tangent.md) 关于 $z_i=0$，取 $f=f_+-f_+\circ\theta_0$，其中 $f_+\ge0$ 非零，在 $z_i>1$ 的小球内；$g$ 为另一对反射远球上的非负偶源，各源与下述锚窗保持固定正距。取非负非零 $h$ 支撑于有界的 $|z_i|<\delta$，$\delta>0$ 足够小但固定。对每个锚点 $x$ 改按过 $x$ 的平面分解，写 $F=F_o+F_e$，$G=G_e+G_o$。因自旋对为奇，只有 $(F_o,G_e)$ 与 $(F_e,G_o)$ 两组保留。

小 $\delta$ 下，$f_o$ 在正半侧仍非负：该侧只能见到正球而反射侧只能见到负球。$g_e$ 仍非负、远离局部手术。按原二点测度及光滑测试平移，式 (3) 中第一乘积一致可比于 $U_R^2/R$。具体地，单根与偶远源在单位 $U_R$ 下趋于协方差卷积，正 Yukawa 部分使其在该紧集有严格正下界。反射差与奇远源在单位 $2U_R/R$ 下趋于该卷积的法向导数（位移的固定切向部分只改变 $O(1/R)$ 的宏观锚点），正侧球和负号负侧球贡献同一正号。先在 $z_i=0$ 得严格正下界，再用光滑性与紧性选定 $\delta$。测度收敛对这些平移光滑源及其有限阶导数一致，故不需要点态两点导数界。
另一方面，另一组 $f_e,g_o$ 的固定阶物理光滑范数均为 $O(\delta)$。用上一链接的带符号单反射上界及跨源二点界，其贡献至多 $C\delta^2 U_R^2/R$。缩小固定 $\delta$ 后，整个三维窗内，对于 $p=x+e_i$ 或 $x+e_i\pm e_j$，
$$
 c_h \ \le\
 -\frac R{\chi_R}\sum_x h(x/R)\,
      \kappa_4(\sigma_x,\sigma_p-\sigma_{\theta_xp},F,G)
 \ \le C_h                                                        \tag{4}
$$
沿上述子列的充分大尺度成立。归一化用的是 $R^3U_R^2=\chi_R$，两条磁腿取原 $A_R$。这是完整原四点累积量的方向差，采用相同的固定远磁窗。$p=x+e_i+e_j$ 与 $p=x+e_i-e_j$ 各自都有这个量级和同一符号；把它们相减得到另一角投影时可能抵消。式 (4) 的非零量级不能直接赋予 (1)–(2) 的双反射剪切。后者已经有确切符号，完整平移 Ward 仍须决定它的幅度及其与接触的匹配。

对于介观相对位移的双反射中点以及与标量响应的比较，见平行单元的[中点双反射](https://github.com/TheorySwampland/ising-model-cache/blob/0493a4221af26dc1d43e3e91373d399f5172f41c/research/critical-3d-ising-stress-renormalization/work/double-reflection.md)和[反射输运](https://github.com/TheorySwampland/ising-model-cache/blob/0493a4221af26dc1d43e3e91373d399f5172f41c/research/critical-3d-ising-stress-renormalization/work/reflection-transport.md)。
