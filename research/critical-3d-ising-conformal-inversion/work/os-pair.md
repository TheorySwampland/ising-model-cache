# 四点反演的 OS 二自旋态

取具有全律 Euclidean 与尺度协变、反射正性及 $Q_{ij}=A|x_i-x_j|^{-2\Delta}$ 的同一实际候选。考察互异端点，沿用分离点矩收敛及解析性。固定配对 $12,34$，记该两条边长为 $\ell,r$，并定义
$$
K(X)=(\ell r)^{2\Delta}S_4(X).
$$
对任意反演像 $Y$，四点协变等价于 $K(X)=K(Y)$，因二点函数已携带同样的变换权重。全部论证使用候选已有的相似对称和 OS 内积。

## 一般构型的精确公式

对非共面四点，选垂直于两条配对边的单位法线为 OS 时间方向，让两对的时间差 $T>0$。记两中点之差的横向投影为 $b$。在横向平面中，令第一对沿单位向量 $e$，第二对沿 $O_\theta e$，其中 $O_\theta$ 为平面转动。把反射面放在两层之间，使左、右两对到平面的距离分别为 $\ell u,ru$，其中
$$
u=T/(\ell+r).
$$
置 $V_u$ 为高度 $u>0$，以横向原点为中心、两端在 $\pm e/2$ 的二自旋乘积所给的 OS 态。用趋于点源的光滑窗定义此态。两种宽度在 OS 内积中的交叉矩趋于同一分离四点值，故近似在 OS 范数中为 Cauchy。真空期望为 $A$，置 $w_u=V_u-A\Omega$。OS 时间平移为 $e^{-hH}$（$h\ge0$），有 $w_{u+h}=e^{-hH}w_u$。这是反射正性与时间平移的正收缩半群；在这个子空间也可直接用[有限个反射面的原稿](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit/work/higher-point-analyticity.md)式 (9)–(13) 的矩阵 Laplace 表示。

横向平移记为 $\tau_z$，横向转动仍记为 $O_\theta$。$U_t$ 为以反射平面内原点为中心、倍率 $e^t$ 的酉膨胀。它在每个点自旋上带 $e^{t\Delta}$ 的因子。三者保持反射正内积及真空，横向 Euclidean 变换与 $H$ 对易，且
$$
U_t e^{-hH}U_t^*=e^{-e^t hH}.
$$
这些关系先在试验函数态上成立，再取上述点态和闭包。把第一对的尺度和位置从两边同时消去，得到
$$
B_X=\tau_{b/\ell} O_\theta U_{\log(r/\ell)},\qquad
K(X)=A^2+\operatorname{Re}\langle w_u,B_X w_u\rangle
=A^2+\|w_u\|^2-\tfrac12\|(1-B_X)w_u\|^2. \tag{1}
$$
反射前后水平尺度相同，长度因子恰为 $(\ell r)^{2\Delta}$。定义 $D(T)$ 为两对长度均一、横向中点与方向重合、时间差为 $T$ 的四点函数，则 $\|w_u\|^2=D(2u)-A^2$。

任取两个非共面点组 $X,Y$，分别算得 $(u,B_X),(v,B_Y)$。各自把第一对方向取为同一参考方向，用 Euclidean 对称识别两个 OS 空间。调换次序使 $u\le v$，由式 (1) 得
$$
K(X)-K(Y)=
\langle w_u,(1-e^{-2(v-u)H})w_u\rangle
-\tfrac12\|(1-B_X)w_u\|^2+\tfrac12\|(1-B_Y)w_v\|^2. \tag{2}
$$
前项为 $D(2u)-D(2v)$。反演目标取 $Y=IX$。若某一侧共面，只需在两侧同时以 $Y_j=IX_j$ 逼近，使各 $X_j,Y_j$ 非共面且不碰撞，再在左端取连续极限；不要求 $w_0$ 存在。对共圆构型两侧均可用一般四点逼近。

## 只用对角矩的界

令 $\mu_u$ 为 $w_u$ 的 $H$ 谱测度，其 Laplace 变换为 $D(2u+h)-A^2$。由于 $B_X^*HB_X=(\ell/r)H$，$B_Xw_u$ 的能量分布为 $m_*\mu_u$，这里 $m(E)=(\ell/r)E$。按谱划分 $\{J\}$ 对内积分块后用 Cauchy–Schwarz，得
$$
|\langle w_u,B_X w_u\rangle|\le
\inf_{\{J\}}\sum_J\sqrt{\mu_u(J)(m_*\mu_u)(J)}
=\int\sqrt{d\mu_u\,d(m_*\mu_u)}=:\mathcal A_X.
$$
等号按两个测度对其和的密度用简单函数逼近得到。原格两自旋乘积满足 Griffiths 第二不等式，故
$$
0\le K(X)-A^2\le\mathcal A_X,\qquad
-\mathcal A_Y\le K(X)-K(Y)\le\mathcal A_X. \tag{3}
$$
这只需 $D$ 在正时间轴上的数值。再用总质量给出 $\mathcal A_X\le D(2u)-A^2$。不同尺度的谱测度不重合时第一层界更紧。式 (3) 在固定正交比时一般有正余量。

近几何也有双侧界。设 $N_u=\|w_u\|$ 和 $\delta^2=D(2u)+D(2v)-2D(u+v)$，则 $\delta=\|w_u-w_v\|$。在 $w_u$ 处比较两个酉变换，再将其中的态换成 $w_v$，得
$$
|K(X)-K(Y)|\le (N_u+N_v)\delta+
N_u\|(1-B_X^*B_Y)w_u\|. \tag{4}
$$
最后一项的群元素写成平移、转动、膨胀的积后，其位移范数至多是三种单独位移范数之和（逐项望远镜并用酉性）。这三项的内积分别只用等长平行点对的平移、共中心等长点对的转角、同向共中心的不等长点对。

## 固定交比上的有限形变

给定 $T_0>0$，取 $\ell=e^s,r=e^{-s}$，令
$$
b=0,\qquad T_s=\sqrt{T_0^2-\sinh^2s}>0,\qquad
u=\frac{T_s}{2\cosh s},\qquad v=T_0/2 .
$$
固定横向夹角 $\theta$。内部两条边长积恒为一，其余两组对边各自等长，平方分别恒为 $T_0^2+(1\pm\cos\theta)/2$。这条轨道保留全部四点共形交比。$s=0$ 时是对边等长的四面体。任意非共圆交比都有这类代表，将两组对边等长四面体中的一对对边缩至一即可。$u\le v$。

记 $P_n$ 为横向 $SO(2)$ 的实余弦/正弦频率 $n$ 的正交子空间投影（$n=0$ 单独取），置 $w_{n,u}=P_n w_u$。成对的两个相反频率需一起保留。以 $\theta$ 为变量，$K(s,\theta)-A^2$ 的余弦级数各项为 $k_n(s)\cos(n\theta)$，其中 $k_n(s)=\operatorname{Re}\langle w_{n,u},U_{-2s}w_{n,u}\rangle$。通过 $e$ 的横向反射固定 $w_u$ 且与膨胀及 $P_n$ 对易，使正弦项消失；每个角度的级数由各扇区范数平方之和控制。令 $D_n(T)=\|w_{n,T/2}\|^2$。于是
$$
 k_n(s)-k_n(0)=
 \underbrace{D_n(2u)-D_n(2v)}_{\ge0}
 -\tfrac12\underbrace{\|(U_{2s}-1)w_{n,u}\|^2}_{\ge0}. \tag{5}
$$
两项分别量出时间间距缩短和点对相对尺度改变的实际贡献。给定 $T_0$，沿此轨道对所有角度都协变，恰要求各个角频率的这两项相抵。对某个固定角度，只需余弦加权后的相消。

例如任意 $\theta$ 的误差绝对值至多是两项非负总量之和，即
$$
 [D(2u)-D(2v)]+[D(2u)-K(s,0)].
$$
所以这条轴向轨道上，所有角度的误差可以用相同尺度的镜面对齐点对和不等长的平行共圆点对估计。该和通常损失两项之间的相消。

取 $U_t=e^{itL}$。正时间给出 $w_{n,u}-w_{n,v}=O(|u-v|)=O(s^2)$。固定 $u=v$ 时的膨胀矩阵元在 $t=0$ 二阶可微，由分离点解析性及对紧角群的一致性可得。谱定理（应用 $[1-\cos(t\lambda)]/t^2$ 和 Fatou）遂给 $w_{n,v}\in\operatorname{Dom} L$。由 $2u=T_0-(T_0+T_0^{-1})s^2/2+O(s^4)$，式 (5) 给出
$$
 k_n''(0)=-(T_0+T_0^{-1})D_n'(T_0)-4\|L w_{n,v}\|^2. \tag{6}
$$
这里 $-D_n'(T_0)=\langle w_{n,v},H w_{n,v}\rangle$。已取得的是原候选上的恒等式及比较界。使式 (2) 在完整反演轨道上归零仍需原模型的时间与膨胀、平移、转动响应之间的定量关系。

## 对角数据的必要条件

式 (6) 导出一个只需角分量对角函数的检验。令 $T=T_0$，$w=w_{n,T/2}$，$F=D_n(T)>0$，$\mathcal E=-F'(T)$，$\mathcal M=F''(T)$。则 $\mathcal E=\langle w,Hw\rangle$，$\mathcal M=\|Hw\|^2$。由 $H U_t w=e^{-t}U_t Hw$，
$$
\left.\frac{d}{dt}\langle U_t w,H U_t w\rangle\right|_{0}=-\mathcal E.
$$
这里 $U_t w$ 可在范数中求导，且 $H U_t w\to Hw$，展开内积的差即得导数。减去常数算符 $\mathcal E/F$ 不改变导数。Cauchy–Schwarz 因而给出
$$
\mathcal E\le 2\|Lw\|\sqrt{\mathcal M-\mathcal E^2/F}.
$$
当 $\mathcal E>0$ 时根号严格为正，式 (6) 蕴含无条件于反演的上界
$$
 k_n''(0)\le (T+T^{-1})\mathcal E-
 \frac{F\mathcal E^2}{F\mathcal M-\mathcal E^2}. \tag{7}
$$
若候选共形，沿所有角度的上述固定交比轨道均有 $k_n''(0)=0$。整理 (7)，得到
$$
(\log D_n)''(T)\ge
\frac{-(\log D_n)'(T)}{T+T^{-1}}, \qquad
\frac{d}{dT}\left(\sqrt{1+T^2}\,[-(\log D_n)'(T)]\right)\le0. \tag{8}
$$
若 $\mathcal E=0$，该谱态仅在零能有质量，(8) 同样成立。这个检验在 $D_n>0$ 的非空角扇区使用。普通 OS 正性给出 $\log D_n$ 的凸性，(8) 还指定曲率的正下界。若在某个 $n,T$ 上严格违背 (8)，(7) 就给出严格负的形状曲率，推出至少一个角度的四点共形缺陷。原格是否满足这个更强的不等式尚待估计。有限 $s$ 的必要检验也可直接在式 (3) 的谱重叠论证中取 $w_{n,u}$，得到 $D_n(T_0)\le\operatorname{Aff}(\mu_{n,u},(E\mapsto e^{2s}E)_*\mu_{n,u})$。

## 有限个对角读数的检验

对 $y>0$，把 OS 点对放在高度 $t(y)=\tfrac12\tanh y$，长度取 $\ell(y)=\operatorname{sech} y$，乘上 $\ell(y)^{2\Delta}$，减去真空项并投影到 $P_n$。任取 $N\ge2$ 个 $y_i>0$，这些态的实际 Gram 矩阵 $G$ 总为正半定。对第 $i,j$ 项，先共同比例缩放使两长度积为一。此时同交比的等长点对时间间距满足
$$
T_{0,ij}^2=\frac{(t_i+t_j)^2+(\ell_i-\ell_j)^2/4}{\ell_i\ell_j}
=\sinh^2\!\left((y_i+y_j)/2\right).
$$
末等式来自 $\ell_i^2+4t_i^2=1$ 和 $\cosh(y_i+y_j)$ 的加法公式。若上述轴向形变在所有角度都协变，就必须有
$$
G_{ij}=M_{ij}:=D_n\!\left(\sinh((y_i+y_j)/2)\right).
$$
对角元 $G_{ii}=M_{ii}$ 只需尺度对称。故任一 $\lambda_{\min}(M)<0$ 都给出
$$
\max_{i\ne j}|G_{ij}-M_{ij}|\ \ge\ -\lambda_{\min}(M)/(N-1).
$$
这里用到零对角的矩阵差的算符范数至多是最大非对角元绝对值的 $N-1$ 倍。此式使完全由等长点对角分量得到的谱负值，直接对应于至少一个不等长构型的固定交比形变误差。

对每个 $N$，所有这样的 Hankel 矩阵都为正半定是必要条件。函数 $f(y)=D_n(\sinh y)$ 在每条 $[y_0,\infty)$ 上有界，因为 $D_n(T)\le D(T)-A^2$ 且后者随 $T>0$ 递减。对平移后的每条半轴应用同一有界正 Hankel 表示并用 Laplace 唯一性衔接，必要条件可写成 $f(y)=\int_{[0,\infty)}e^{-yh}\,d\nu_n(h)$，对任意 $y>0$ 有限，$\nu_n\ge0$。所以 $f$ 需要完全单调，且 $\log f$ 在非零扇区凸；后者正是式 (8)。这项检验尚未给出实际临界候选的 Hankel 负值或完整协变。

## 同一球面上的带符号响应

上述 Gram 向量正好是
$$
v_n(y)=U_{\log\operatorname{sech}y}\,w_{n,\sinh(y)/2}.
$$
原始点对的两个端点都在半径 $1/2$ 的球面上。用 $U_t=e^{itL}$、$w_u'=-Hw_u$、$U_tH=e^tHU_t$ 微分，得到
$$
v_n'(y)=-\tfrac12 Hv_n(y)-\tanh(y)\,iL v_n(y).
$$
正高度下两个生成元所需范数导数已在式 (6) 证明。对 $G_n(y,z)=\operatorname{Re}\langle v_n(y),v_n(z)\rangle$，$H$ 的自伴性使下式的两个时间项逐项消去，$iL$ 的反自伴性给出
$$
(\partial_y-\partial_z)G_n(y,z)=
(\tanh y+\tanh z)\operatorname{Re}\langle v_n(y),iL v_n(z)\rangle . \tag{9}
$$
在 $y+z$ 固定时，从 $(y,z)$ 到对角点积分即可得到实际轴向误差。因 $G_n(y,y)=D_n(\sinh y)$，轴向匹配恰要求所有 $y,z>0$ 的右端为零。对角处它自动为零。这个有符号矩阵元由原模型点对、空间膨胀及 OS 反射内积定义。

具体地，任取 $T_0>0$，用该轨道的 $y=z=\operatorname{arsinh}T_0$ 为起点，沿 $y+z=2\operatorname{arsinh}T_0$ 移动。相对长度参数 $s=(\log\operatorname{sech} y-\log\operatorname{sech} z)/2$ 在该起点沿此线的导数为 $-\tanh y\ne0$，所以覆盖 $s=0$ 的一个开邻域。若式 (9) 对所有角扇区的这些非对角矩阵元消失，先在各 $T_0,\theta$ 的这个邻域取得轴向协变，再由四点函数沿 $|\sinh s|<T_0$ 的实解析性延拓到整个连通区间。带横向位移的一般四点比较仍由式 (2) 给出。

## 任意弦的响应足以判定完整四点反演

现在允许横向点对 $P=\{p_1,p_2\}$ 是半径 $R=1/2$ 的横向圆上的任意非零弦，含不经过圆心的弦。把高度 $u$ 的这个二自旋态乘 $|p_1-p_2|^{2\Delta}$ 并减去 $A\Omega$，记为 $w_{P,u}$。仍有
$$
v_P(y)=U_{\log\operatorname{sech}y}w_{P,\sinh(y)/2},\qquad
(\partial_y-\partial_z)\operatorname{Re}\langle v_P(y),v_Q(z)\rangle
=(\tanh y+\tanh z)\operatorname{Re}\langle v_P(y),iL v_Q(z)\rangle. \tag{10}
$$
求导与式 (9) 相同，不需要选择角频率。这里四个物理点全在半径 $R$ 的球面上。左弦和右弦的高度分别为 $-R\tanh y$ 与 $R\tanh z$，横向坐标分别为 $\operatorname{sech} y\,p_i$ 和 $\operatorname{sech} z\,q_j$。四点实内积加回 $A^2$ 就是按两弦长度归一的 $K$。对每条跨弦边，平方距离除以 $\operatorname{sech}y\operatorname{sech}z$ 等于 $(\cosh(y+z)-4 p_i\cdot q_j)/2$；弦内长度也只含各自的 $\operatorname{sech}$ 因子。故 $y+z$ 固定时全部交比不动。几何上，沿 $(\partial_y-\partial_z)$ 移动使左、右两条弦上每个点的有符号纬度参数 $-y,z$ 以相同速率减少。这是保球共形流，保持每个点的横向经度。

**四点判据。** 在本稿相似对称、Riesz 及分离点解析输入下，四点对所有允许的反演协变，当且仅当对所有两条横向弦及 $y,z>0$ 都有
$$
\operatorname{Re}\langle v_P(y),iL v_Q(z)\rangle=0. \tag{11}
$$
源端点须互异。必要性由保球共形流和式 (10) 给出。下面证明充分性，说明横向偏移的构型也在覆盖范围内。

以 $J=S_4/H_4$ 消掉权重，$H_4$ 是三个 Riesz 二点配对积之和。沿该共形流 $K/J$ 固定，由 (10)–(11) 得 $J$ 沿相应方向的导数为零。在一个具有正的三个坐标 $a,b,c$ 的对边等长四面体附近工作；可取顶点 $(a,b,c),(a,-b,-c),(-a,b,-c),(-a,-b,c)$。每个足够近的一般四面体都有唯一外接球，以相似变换将其球心移至原点、半径化为 $R$。对每种配对，取两条配对边的公法向 $n$。在所选对称代表处，三种配对的公法向沿三条坐标轴，每种配对的两条弦位于球心平面两侧。边的叉积非零、公法向线性独立、弦高严格异号都在邻域内保持。因此式 (10) 能在该开集中的每个点组上提供三个独立方向。

写球面上一点为 $x=R(\operatorname{sech} t\, d+\tanh t\,n)$，$d\perp n$ 为固定单位经度。沿有符号纬度的增加方向，其速度为
$$
 B_n(x)=R n-\frac{n\cdot x}{R}x
 =\frac R2 n-\frac1{2R}\bigl(2(n\cdot x)x-|x|^2n\bigr).
$$
后式仅用 $|x|=R$。首项是公共平移，其余是特殊共形生成元。三个公法向独立，生成元对 $n$ 线性，故 $J$ 的全部三个特殊共形 Ward 导数在该开集消失。撤掉对外接球的相似归一也保持这个结论：把生成元中的原点作平移产生的额外项仅由平移、转动和膨胀组成，$J$ 对这些生成元本已不变。上述 Ward 导数在连通的有标号分离四点构型空间实解析，因而处处为零。沿相似群与特殊共形单参数群积分得到连通共形群的不变性（遇到个别贯穿极点的轨道，先在避开极点的稠密点组积分，再取连续极限）。原有空间反射补足反演的取向。至此 (11) 确实等价于四点目标。

式 (11) 把四点问题集中为实际 OS 空间中两条同球弦之间的一类带符号膨胀矩阵元。它不要求单独使时间项或膨胀范数小；式 (10) 已经消去了公共时间项。原格仍缺对非对角弦的式 (11) 的估计，且即便四点通过，高阶混合矩仍需独立接入。

在 Ising 配对上界下，式 (8) 及有限 Gram 检验还限制上述正测度的谱底。对镜面对齐的等长点对，
$$
0\le D_n(T)\le D(T)-A^2\le A^2[T^{-4\Delta}+(1+T^2)^{-2\Delta}].
$$
若 Hankel 正性成立，则 $\nu_n([0,4\Delta))=0$，因为 $D_n(\sinh y)=O(e^{-4\Delta y})$，在更低能区的任何正质量将违反此界。因此 $e^{4\Delta y}D_n(\sinh y)$ 也完全单调。在非空角扇区这给出
$$
-\sqrt{1+T^2}\,\frac{D_n'(T)}{D_n(T)}\ge4\Delta.
$$
谱参数按本稿的 $y$ 定义，此处没有使用离散径向谱或 OPE 假设。
