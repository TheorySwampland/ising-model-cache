# 原生分裂响应的一条磁腿可统一标定

考虑固定格距 stencil 的四次、六次余项。在两线性磁源的分裂项中，把不含纵向差分的整组局部自旋与远处单磁源的关联替换为一个常数乘二点函数。下面直接用临界原律确定这个常数。另一条腿用反射控制在一阶导数的尺度。两步合并，在完整 Ward 归一化下留下 $o(\chi_R)$ 的标定误差。这给出各阶分裂项共享的一条磁腿；证明完整余项趋零仍要求 $o(1)$ 精度。

## 局部奇算符与一条磁腿

记 $G(x,y)=\langle\sigma_x\sigma_y\rangle$，$t=\tanh\beta_c$。对任意固定有限支撑奇多项式 $O$，存在原律常数 $c(O)$ 满足
$$
\lim_{|y|\to\infty}\frac{\langle O\sigma_y\rangle}{G(0,y)}=c(O).
\tag{1}
$$
对单项式 $O=\sigma_S$，取一条有限边集 $H$ 使 $\partial H=S\mathbin{\triangle}\{0\}$。奇偶子图 $\omega$ 是源为 $\{0,y\}$ 的随机电流逐边取模二，权重正比于 $t^{|\omega|}$。双射 $\omega\mapsto\omega\mathbin{\triangle}H$ 把源换成 $S\mathbin{\triangle}\{y\}$，故该比值精确等于
$$
\mathbb E^{0,y}_{\beta_c}\!
\left[t^{\sum_{e\in H}(1-2\mathbf1_{\{n_e\ \mathrm{odd}\}})}\right].
\tag{2}
$$
先在包含 $H,0,y$ 的有限自由盒取比，再作自由盒穷尽。式 (2) 的被积函数是有界局部函数。[Panis，定理 3.1](https://arxiv.org/html/2406.15243v1#S3) 在 $d\ge3$ 的精确临界最近邻模型给出 $\mathbf P^{0,y}\to\mathbf P^{0,\infty}$ 的局部极限，远端趋近无穷的方向任意。故 (2) 在该极限下的期望给出 $c(\sigma_S)$；对多项式作线性延拓即可。常数与求值时所选的边链无关。

置 $U_x(F)=\langle\sigma_x X_a(f)\rangle$，$u_R=\chi_R/A_R$。对固定光滑磁源和宏观紧集中的 $ax$，(1) 给
$$
\langle O_x X_a(f)\rangle=c(O)U_x(F)+o(u_R)
\tag{3}
$$
一致成立，包括重叠源。给定 $\epsilon$，取 $M$ 使 $|y-x|>M$ 时的误差不超过 $\epsilon G(x,y)$。该部分求和至多 $C_f\epsilon u_R$。有限内区贡献至多 $C_{f,M}/A_R=o(u_R)$，因为 $\chi_R\to\infty$。同证适用于局部奇 cumulant-Wick 多项式。

## 含纵向差分的腿

设 $d_x=\sigma_{x-e_1}-\sigma_{x+e_1}$。取其反射平面 $y_1=x_1$ 上的有界偶自旋函数 $V_x$。[反射分解](reflected-split.md) 给出，在正号半侧 $y_1<x_1$，
$$
|\langle d_x V_x\sigma_y\rangle|\le\|V_x\|_\infty
[G(x-e_1,y)-G(x+e_1,y)] .
$$
对反射点取反号，平面上为零。设横向位移为 $z$，法向距离为 $k\ge1$，记 $G(k,z)=G(0,(k,z))$。比较 $f(ay)$ 和 $f(a\theta_x y)$ 得因子 $C_fak$，从而
$$
|\langle d_x V_x X_a(f)\rangle|\le C_{f,V} a u_R .
\tag{4}
$$
事实上，离散 Abel 求和给
$\sum_{k=1}^L k[G(k-1,z)-G(k+1,z)]\le 2\sum_{k=0}^L G(k,z)$。
只需 $L=O(R)$、$|z|=O(R)$；固定倍数盒子的两点质量 $O(\chi_R)$。这里 $f$ 可以跨过反射平面，无需对磁场作微观梯度假设。

## 所有原始分裂项在同一个尺度上的形式

从[固定原稿](https://github.com/TheorySwampland/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/exact-spin-ward-contact.md)的有限程余项出发，用原律累积量作 Wick 排序。各 Wick 单项式均可写成 $:d_x\sigma_{x+S}:$，其中 $|S|=3$ 或 $5$，所有 $S$ 中的 slot 都位于反射平面。反射使每个含 $d$ 的纯局部累积量为零，因而 $:d\sigma_I:=d:\sigma_I:$。把不同单项式及其实际系数 $b_S$ 保留下来。

两外部磁源分别进入两个累积量时，对包含 $d$ 的块，搭配 $S$ 的任一偶数大小子集 $I$，补集 $J=S\setminus I$ 为奇数大小。精确分裂项为
$$
\sum_{S,I}b_S\big[
   \langle d_x:\sigma_{x+I}: F\rangle
   \langle :\sigma_{x+J}:G\rangle+(F\leftrightarrow G)\big].
$$
该式的 $G$ 作为单独字母表示第二个磁源。令
$$
H_x=\sum_{S,I} b_S c(:\sigma_J:)\,d_x:\sigma_{x+I}: .
$$
由 (3)、(4)，一致地，分裂响应等于
$$
\langle H_xF\rangle U_x(G)+\langle H_xG\rangle U_x(F)
       +o(a u_R^2).
\tag{5}
$$
所以乘 $h(ax)/(2a)$ 再求和误差为 $o(\chi_R)$，主项为 $O(\chi_R)$。这一式同时包含 $3+3$ 型分组以及含单独 $d$ 的分组。特别地 $I=\varnothing$ 的标定部分为 $\alpha d_x$，$\alpha=\sum_S b_S c(:\sigma_S:)$。取二次散度修正 $-\alpha d_x\sigma_x$ 可从分裂主项去掉这部分。修正也会把其带符号 $\kappa_4(d_x,\sigma_x,F,G)$ 转入余项，两侧必须记在同一候选上。

若使用[消去单 slot 的散度修正](https://github.com/TheorySwampland/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/native-ward-multipole.md)，需加回平移差 $Q_{x-e_1}-Q_{x+e_1}$ 的实际贡献。对单个固定偶 Wick 单项式 $Q=:\sigma_V:$，其二源分裂为对所有奇子集 $I\subset V$ 的两组单磁腿乘积，按 $F$ 所在一侧枚举。由 (3)，该分裂等于 $c_Q U_x(F)U_x(G)+o(u_R^2)$，其中 $c_Q=\sum_{|I|\ \mathrm{odd}}c(:\sigma_I:)c(:\sigma_{V\setminus I}:)$。把平移差移到 $h$，差分系数有界；总误差仍为 $o(\chi_R)$。线性组合的其它有限 stencil 散度亦同。这里的计算始终追踪指定的 Wick 分裂，不改变其余全连通部分。

## 一个固定宏观检验

分别取中心在 $-2e_1,-4e_1,0$、半径小于 $1/8$ 的非负非零光滑磁窗 $f,g$ 和测试 $h$。在具非零正 Yukawa 混合的实际二点极限 $K$ 上，$U_x(G)/u_R\to(K*g)(ax)>0$，$\langle d_x F\rangle/(a u_R)\to-2\partial_1(K*f)(ax)>0$，在 $\operatorname{supp}h$ 上一致。卷积导数来自把差分移至光滑源，严格符号来自每个 Yukawa 核在这两个分离区域上的径向严格递减性。固定的格点偏移保留这两个极限。[已存的子列构造](https://github.com/TheorySwampland/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/nonsummable-tangent.md)给出这一类型的实际非接触子列。

[直角三点的严格反射界](reflected-split.md)将 $-\kappa_4(d_x,\sigma_x,\sigma_{x+e_2},F)$ 在这些测试上双边比较于 $\langle d_xF\rangle$，常数与尺度无关。因此取原四次 Wick stencil 中 $d_x\sigma_x\sigma_{x+e_2}\sigma_{x+c_j}$ 的分裂，令 $c_j$ 是剩余横向邻点，单腿为 $\sigma_{x+c_j}$，完整相反取向已经包含于 $d_x$。该组带实际正系数及 $F\leftrightarrow G$ 的贡献在 Ward 归一化后为负，其绝对值为 $\Theta(\chi_R)$。这是指定原 stencil 的子和。这个测试的两处磁窗均避开 $h$，所以平移接触严格为零。需要其它分裂、全连通响应和候选散度在原权重下作抵消；(5) 尚未估计所需差额。

## 与介观三次条件算符的匹配

使用同单元的三次条件算符 $P_x$ 和介观导数 $d_{b,x}=\sum_v k_b(v)\sigma_{x+v}$，$b=\lfloor R^{27/29}\rfloor$。把 $P=Q+C$ 分解为原律 Wick 一次部分 $Q$ 和三次部分 $C$。条件中心化给出精确的一腿恒等式
$$
\langle C_xX_a(g)\rangle=-\langle Q_xX_a(g)\rangle
       +A_R^{-1}g(ax)\mathbb E w_x .
\tag{6}
$$
因此在 $h$ 的支撑与磁源分离时，四次项中以 $d_b$ 为单腿的分裂与 $d_b Q$ 二次项的二个跨源配对严格抵消，按不重复 slot 的展开计算时可忽略有限重合项。对固定 $|v|=O(1)$，奇核光滑给 $|k_b(v)|\le Cb^{-5}$，故其任何有界局部多项式的总 Ward 响应至多 $CR^4 b^{-5}=o(1)$。也可先从 $d_b$ 中去掉整个固定邻域，随后精确做没有重合的 Wick 展开。用 (6) 时要保留原归一化因子 $1/\bar w$。

将二次散度 $d_b Q$ 整体移入余项会破坏应力候选的非零通量。事实上，$d_b C$ 产生的其余二次项均为 $G(d_b,\sigma_{x+s})$ 乘固定局部 Wick 对。奇性给 $G(d_b,\sigma_x)=0$，移动核 $s$ 个格距再作差给
$$
|G(d_b,\sigma_{x+s})|\le C b^{-5}\chi_{Cb}\le Cb^{-3}
\qquad (|s|=O(1)).
$$
去掉近 $v$ 时增加 $O(b^{-5})$。这些二次项的总和为反演奇函数，按反演对固定相对位置的配对作有限步望远镜和，通量的局部系数总量为 $O(b^{-3})$。对固定局部 Wick 对 $:\sigma_i\sigma_j:$ 和两磁窗，由 GKS、Lebowitz 不等式并对磁窗权重取绝对值得 $|\langle :\sigma_i\sigma_j:FG\rangle|\le C u_R^2$。因此余下短程通量与两磁源、光滑应变的完整响应在 Ward 归一化下至多
$$
C R^3 b^{-3}u_R^2 = C\chi_R b^{-3}=o(1).
$$
承载非零平移响应的二次通量必须保留 $d_b Q$ 或另一项同归一化的改进。式 (6) 给出真实的跨阶抵消，但将这对项一起从通量估计删除会丢掉非零 Ward 测试。含 $d_b$ 的多 slot 累积量、全连通六点量和该通量的插入界仍需联合控制。

## 在 $\chi_R/R^2\to0$ 的子列消去整个一次混合

还有一项可以在 Ward 所需的 $o(1)$ 精度完成。沿任一满足 $\chi_R/R^2\to0$ 的磁矩收敛子列，取
$$
b=\left\lceil R\max\{R^{-2/29},(\chi_R/R^2)^{1/4}\}\right\rceil .
$$
则 $b/R\to0$、$b\ge R^{27/29}$ 且 $\chi_R/b^2\to0$。三次条件算符的接触证明仍成立，误差为
$O(R^{5/2}b^{-17/6}+(b/R)^2+R/\chi_R)$，其三项都趋零。

$Q_x$ 的线性 slot 位于中心和六个近邻，立方对称迫使
$$
Q_x=q_*\sigma_x+q_\Delta\Delta_{\rm lat}\sigma_x,\qquad
\Delta_{\rm lat}\sigma_x=\sum_{|e|=1}(\sigma_{x+e}-\sigma_x).
$$
$q_*$ 是 $Q$ 的所有线性系数之和，由原律局部收缩确定。对平滑紧支 $h$ 和两磁窗，实际混合响应满足
$$
\left|R\sum_x h(ax)\langle (\Delta_{\rm lat}\sigma_x)d_{b,x}FG\rangle\right|
 \le C_{f,g,h}\chi_R/b^2 .
\tag{7}
$$
证明时将 $\Delta_{\rm lat}$ 移到 $h d_b$，用
$$
\Delta_{\rm lat}(h d_b)
 =h\Delta_{\rm lat}d_b+(\Delta_{\rm lat}h)d_b
 +\sum_{|e|=1}(h_{x+e}-h_x)(d_{b,x+e}-d_{b,x}).
$$
首项的核 $\Delta_{\rm lat}k_b$ 是奇函数，满足 $\sum_v |v|\,|\Delta_{\rm lat}k_b(v)|\le Cb^{-2}$。交换 $x,x+v$，用 $(h_x-h_{x+v})/2$ 取代 $h_x$，得到系数预算 $C/(Rb^2)$。第二项的预算是 $C/(R^2 b)$，最后一项是 $C/(Rb^2)$，其中 $\|\nabla k_b\|_1\le Cb^{-2}$。原插入均值由反演为零，故可把各展开项写成中心化自旋对，再用前述 GKS、Lebowitz 界 $C u_R^2$，其常数与两局部 slot 的距离无关。求和至多 $O(R^3)$ 个 $x$ 后再乘上 $R$，即得 (7)。

于是三次条件构造所产生的**整个二次通量散度**，在任意这些两源 Ward 混合检验上与
$$
(q_*/\bar w)\,\sigma_x d_{b,x}
$$
相差 $o(1)$。这里沿用实际系数、原律和磁场单位，近 $v$ 的退化单项和内部 Wick 收缩分别由上节的 $O(R^4b^{-5})$、$O(\chi_R b^{-3})$ 处理。简单对流项本身是精确格点散度：对 $k_b(v)=-k_b(-v)$ 的每一对位移沿连接两个中心的格点路径作望远镜和。式 (7) 比较的是配上 $\nabla h$ 的通量；一般张量测试的插入界仍待建立。保留余项时，原来写作六点连通及 $G\kappa_4$ 的四次响应与同一闭合义务相接。

### 剩余系数的严格正性

$u=\tanh(2\beta_c)$，$g_1=G(0,e_1)$，$S=\sum_{i<j}G(e_i,e_j)$，其中指标遍历六个有向单位向量。展开 $s^2,s^3$ 并按原律作三次 Wick 收缩，一次部分的总系数为
$$
q_*=1+6c-6(p+16q)+60c\,g_1+(2c-24q)S.
$$
这里 $2c\sigma_0\sum_{i<j}\sigma_i\sigma_j$ 的两种含中心收缩共给 $60c\,g_1$；邻点间收缩给 $2c S$；$-6q\sum_{i<j<k}\sigma_i\sigma_j\sigma_k$ 的每对邻点出现四次。代入三次算符系数得
$$
(5-3u^2)q_* =5-15u+30u^2g_1+u^2(1-u)S .
$$
GKS 给 $S\ge15 g_1^2$。原点与 $e_1$ 间保留直边，并对 $e=\pm e_2,\pm e_3$ 保留 $0,e,e+e_1,e_1$ 的三步路径。四条支路内点互不相交。求和消去内点再用 GKS 给 $g_1\ge g=\tanh(\operatorname{arctanh}t+4\operatorname{arctanh}(t^3))$，$t=\tanh\beta_c$。

下面给出该初等下界的有理算术正性证书，适用于所有 $0\le t\le1$（端点取有理延拓）。记
$$
D=1+4t^4+6t^6+4t^{10}+t^{12},\quad
g=[t(1+6t^6+t^{12})+4t^3(1+t^6)]/D,\quad u=2t/(1+t^2),
$$
$$
N=(1+t^2)^3 D^2 [1-3u+6u^2g+3u^2(1-u)g^2].
$$
$N$ 为 30 次整系数多项式。对 $(l,r)=(0,1/4),(1/4,1)$，作代换
$(1+z)^{30}N((l+rz)/(1+z))$。在两段中其 31 个系数的最小值均为
$43294805087736677/1152921504606846976>0$。此整数计算可直接以如下递推重现：设 $n_i=[t^i]N$，依次把 $n_i(l+rz)^i(1+z)^{30-i}$ 相加，取各次幂系数的最小值。两段覆盖 $[0,1]$，分母为正，故 $q_*>0$。这固定了介观二次通量的符号，尚需估计它的连通磁响应。

### 同一候选覆盖所有固定磁阶

(7) 和内部收缩通量的估计实际上对同一子列上任意固定个磁源成立。对任意偶数个外部磁点组成的带标号列表 $A$（允许重合），随机电流 switching 给
$$
\operatorname{Cov}(\sigma_i\sigma_j,\sigma_A)
=\langle\sigma_i\sigma_j\sigma_A\rangle\,
 \mathbf P^{\{i,j\}\triangle A,\varnothing}
   (i\not\leftrightarrow j\text{ in the union}) .
$$
源集按标号个数模二取值。$i=j$ 时协方差为零。上式事件发生时，$i$ 所在的分量必须包含至少一个标号 $x\in A$，因为每个分量内带标号源点总数为偶数。对标号取并集界并对 $i,x$ 作 switching，得到
$$
0\le\operatorname{Cov}(\sigma_i\sigma_j,\sigma_A)
\le\sum_{x\in A}G(i,x)\langle\sigma_j\sigma_{A\setminus\{x\}}\rangle .
$$
若 $x=i$，相应切换为恒等操作，$G(i,i)=1$。最后一个矩用原律的磁矩配对上界，$j$ 必须与另一个外部标号相配。先在有限自由盒证明，再作穷尽，用磁窗权重的绝对值求和，便得 $|\langle :\!\sigma_i\sigma_j\!:\prod_r F_r\rangle|\le C_n u_R^2$，不依赖 $|i-j|$，也不要求磁窗不相交。奇数磁阶响应由自旋翻转为零。将这一界代入上节两项通量估计，$O(\chi_R/b^2)$ 和 $O(\chi_R/b^3)$ 同时在每个固定磁阶成立，$q_*,b,\bar w$ 的选取完全相同。这升级的是对散度测试的候选替换，四次体项的完整响应和张量紧性仍是待证量。

### 选定通量代表后的一般张量测试

(7) 还可用于任意光滑紧支张量测试，须为混合项明确指定通量代表。逐点的格点 Green 恒等式为
$$
d_{b,x}\Delta_{\rm lat}\sigma_x=\sigma_x\Delta_{\rm lat}d_{b,x}
 +\sum_{e=e_1,e_2,e_3}\nabla_e^-
 [d_{b,x}\sigma_{x+e}-\sigma_x d_{b,x+e}] .
$$
首项按奇核 $\Delta k_b$ 取格点路径通量，总系数预算 $O(b^{-2})$。方括号内的通量逐项中心化，散度不变。对任意测试分量 $g_x=g(ax)$，它的负号与 $g$ 配对可写成
$$
\sum_x \sigma_x\big[g_x(d_{b,x+e}-d_{b,x-e})
                       +(g_x-g_{x-e})d_{b,x-e}\big] .
$$
中心化等价于对重排后的自旋对取中心化。第一项每点系数总量 $O(b^{-2})$，第二项为 $O((Rb)^{-1})$。与任意固定数磁源的混合界由上节得到：整个混合通量在 $\sum_x g(ax)T_x$ 单位下至多 $C\chi_R/b^2$。近 $v$ 的碰撞贡献和内部二次收缩也可用有限步局部路径表示，其通量系数预算分别为 $O(b^{-5})$ 和 $O(b^{-3})$。必要时在立方群下平均路径，使平移方向和通量分量同步变换。

基于此代表，沿上述自适应 $b$ 的同一子列，**所有局部一次混合及内部 Wick 收缩可在任意平滑张量测试、任意固定磁阶的混合响应中以 $o(1)$ 删除**。保留下来的是 $q_*/\bar w>0$ 乘由 $\sigma_x d_{b,x}$ 得到的简单二次路径通量。其它微观路径选取可能相差无散度项。此处没有给出留下的通量自身的分布界或应力极限。

## 再作一次有限程改进可覆盖全部磁场子列

上面的非饱和条件可从**改进后的构造**中完全去掉。固定 $b=\lfloor R^{27/29}\rfloor$，令
$$
P_x^\sharp=(1-\gamma\Delta_{\rm lat})P_x,\qquad
\gamma=q_\Delta/q_*.
$$
严格正性保证系数有限且与 $R$、磁源无关。新得分为 $P_x^\sharp d_{b,x}/\bar w$。这是支持只额外增加一个格距的三次因子，并保留立方对称。它在每个固定磁阶仍然生成同一个平移接触。逐项说明如下：$P^\sharp$ 是平移 $P_{x+s}$ 的有限线性组合，其权重和为 $1$。从 $d_b$ 暂时去掉一个固定邻域内的所有位移（包含所有这些 $s$ 及其近邻）。因奇核 $k_b(0)=0$ 且 $\|\nabla k_b\|_\infty\le Cb^{-5}$，这一替换对原 Ward 混合响应的总损失 $O(R^4b^{-5})=o(1)$。在每项对 $P_{x+s}$ 作取条件期望时，$d_{b,x}$ 现在独立于被积分的自旋坐标。重新放回删去的核只增加同阶有界误差。原有的 $w_{x+s}-\bar w$ 块平均和冻结估计对固定平移原样成立；磁单腿的权重函数变成 $h(ax)f_i(a(x+s))$。其光滑导数与 $h f_i$ 的导数只差 $O(a)$。每项接触均有同一极限，权重和给出所需单位。

原律 Wick 排序与平移可交换，因而新的线性部分恰为
$$
Q_x^\sharp=q_*\sigma_x-(q_\Delta^2/q_*)\Delta_{\rm lat}^2\sigma_x .
$$
四次体项的内部收缩仍是有限多个固定 stencil，每个含一次 $G(d_b,\sigma_{x+s})=O(b^{-3})$，重复 slot 按前述近区处理。它们的通量在任意固定磁阶与一般张量测试上仍为 $O(\chi_R/b^3)$。

给出四阶差分项的显式通量。记
$B_e(U,V)_x=V_x U_{x+e}-U_x V_{x+e}$。将上节 Green 恒等式使用两次，有
$$
d_b\Delta^2\sigma=\sigma\Delta^2d_b+
 \sum_e\nabla_e^-[B_e(\Delta\sigma,d_b)+B_e(\sigma,\Delta d_b)] .
$$
$\Delta$ 在本式均为 $\Delta_{\rm lat}$。第一项取奇核 $\Delta^2 k_b$ 的路径通量：其沿路径的系数预算为 $\sum_v |v|\,|\Delta^2 k_b(v)|\le C b^{-4}$。光滑核给 $\|\nabla^j k_b\|_1\le C_j b^{-1-j}$。对任意测试分量 $g_x=g(ax)$，$B_e(\sigma,\Delta d_b)$ 按上节的重排把中心化自旋对的每点系数总量界成 $C_g(b^{-4}+R^{-1}b^{-3})$。对 $B_e(\Delta\sigma,d_b)$，同一重排先给出 $-\Delta\sigma_x$ 乘
$$
g_x(d_{b,x+e}-d_{b,x-e})+(g_x-g_{x-e})d_{b,x-e}.
$$
再把 $\Delta$ 移到整个括号。第一项的平移差已给核一个导数，其余两次差分每次落在 $g$ 上付 $O(R^{-1})$、落在核上付 $O(b^{-1})$。第二项已给 $g$ 一次差分。因 $b\le R$，两类每点系数总量都为 $O_g(b^{-4})$。所有通量逐项中心化，按原律的全磁阶二点对协方差界求和，得到对任意固定光滑张量测试
$$
\left|\Big\langle T[\,d_b\Delta^2\sigma\,](g)
                     \prod_r F_r\Big\rangle\right|
 \le C\chi_R b^{-4}.
$$
此记号表示本段指定的通量代表在单位 $\sum_x g(ax)T_x$ 下的插入。

所以在**每条实际磁矩收敛子列**，同一 $P^\sharp d_b/\bar w$ 产生的二次应力通量，在每个固定磁阶、每个平滑紧支张量测试的混合响应中，与
$(q_*/\bar w)\,T[\sigma_xd_{b,x}]$ 相差 $o(1)$。误差预算为 $O(\chi_R/b^3+\chi_R/b^4)$ 以及近区局部通量误差；由 $\chi_R\lesssim R^2$ 和 $b\asymp R^{27/29}$ 一致趋零。$\sharp$ 的选择没有增加 Wick 最高次数。尚需对这一个显式、物理半径趋零的二次通量证明插入界，并估计与它同一构造的四次余项完整带符号响应。
