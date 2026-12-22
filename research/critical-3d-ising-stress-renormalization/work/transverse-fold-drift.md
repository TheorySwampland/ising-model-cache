# 横向行耦合如何进入折回响应

上一批的[平面电流](planar-momentum.md)将三维真实磁源的剩余矩阵元写成折回算符 $W=K_{\rm ch}-p$。先把第二横方向的耦合关掉，可以证明每个非零折回都具有与横截面无关的正转移能量。再在真实三维磁源的缓冲区打开这一个耦合，可以定量算出哪些微扰阶数仍然看不到有量级的响应。

## 独立行的折回能隙

取偶数边长 $N$ 的横向环面。$K$、$X$、$Z$ 和行 Jordan–Wigner 动量沿用上稿。令 $h>0$ 满足 $K\propto\exp(h\sum X)$，纵向行内键耦合为 $b>0$，下文取 $h\ge b$。行坐标的正向取为平移 $S$ 作用在单翻转 ket 上的运动方向，行 Fourier 变换与下文的切口电流均用此约定。第二横方向的耦合取 $\eta$，在上稿的 $V$ 坐标中未经正归一化的转移为
$$
 T_\eta=K^{1/2}\exp(bB_1+\eta B_2)K^{1/2},
 \qquad B_j=\sum_x Z_xZ_{x+e_j}.
$$
$T_0$ 分为独立行，记 $H_0=-\log(T_0/\lambda_0)$，$\lambda_0=\|T_0\|$。三维原参量为 $b=\eta=\beta_c$ 和 $\tanh h=e^{-2\beta_c}$。也可取 $h=b$ 检验无磁质量的行起点。

行内 Fourier 费米子按行宇称取反周期（偶）或周期（奇）格。对每个 $0<k<\pi$，把真空与双占据配成偶块，以真空为 $\tau_z=+1$。将 $Z_xZ_{x+1}$ 展成相邻的费米子跳跃与成对产生、湮灭项并做 Fourier 变换，偶块上的 $\sum X$ 为 $2\tau_z$，$\sum ZZ$ 为 $2(-\cos k\,\tau_z+\sin k\,\tau_x)$，其中可调整双占据基相位。两种单占据态上这两个生成元的块均为零。略去各行各格相同的 $K$ 标量因子，偶块转移行列式为一，半迹为
$$
 \cosh\epsilon(k)=\cosh(2h)\cosh(2b)-\sinh(2h)\sinh(2b)\cos k .
$$
其特征值为 $e^{\pm\epsilon(k)}$，两单占据的特征值均为一。自反模 $k=0,\pi$ 的转移为 $\exp[(h-b\cos k)(1-2n(k))]$。这是有限行转移的经典谱；这里辨认其与上稿同一个 $K_{\rm ch}$ 的共同本征基。[Iorgov–Lisovyy，§2](https://arxiv.org/abs/1012.2856)

对两个非自反动量的偶块重新对角化只在两个占据差为零的向量间旋转。因此 $n(k)-n(-k)=m(k)-m(-k)$，这里 $m$ 是转移准粒子占据；在两单占据态保留原有标号。$\pi$ 模有 $m(\pi)=n(\pi)$。各行相应格的形式真空转移特征值为原公共因子乘 $\exp(\frac12\sum_k\epsilon(k))$，每次准粒子占据付出 $e^{-\epsilon(k)}$。

为控制行数随 $N$ 的增长，必须控制宇称真空能差。写 $A=\cosh(2h-2b)\ge1$，$B=\sinh(2h)\sinh(2b)>0$。函数 $x\mapsto\operatorname{arcosh}(A+Bx)$ 的导数是两个正的逆平方根之积乘 $B$。对两因子分别用 Laplace 积分再卷积，得到导数为正测度的 Laplace 变换。积分回去给出常数加 $1-e^{-sx}$ 的正混合（$A=1$ 取极限）。在 $x=1-\cos k$ 处，$e^{s\cos k}$ 各 Fourier 系数均非负，可从 $e^{se^{ik}/2} e^{se^{-ik}/2}$ 的展开直接看出。因此 $\epsilon$ 的所有非常数 Fourier 系数非正。它们绝对可和：对 Abel 和先在 $k=0$ 取径向极限，使用 $\epsilon$ 在零点的连续性和所有非常数系数同号。反周期格的 $\sum_k\epsilon(k)$ 减周期格之和等于 $-2N\sum_{r\in 2\mathbb Z+1}\widehat\epsilon(rN)\ge0$。偶 $N$ 的反周期格没有自反模，各偶块都取最大特征值即为合法偶真空。故用真实 $\lambda_0$ 归一化后，在每个共同行占据态上严格有
$$
 H_0\ge\sum_{\rm row}\sum_k\epsilon(k)m_{\rm row}(k).
$$
没有每行累积的有限尺寸误差。$\epsilon(k)\ge c|k|$ 对 $|k|\le\pi$ 成立，常数仅依赖 $h,b$，在 $h=b$ 也成立。于是 $|K_{\rm ch}|+\pi n(\pi)\le C H_0$。总动量 $p\in(-\pi,\pi]$ 是 $K_{\rm ch}+\pi n(\pi)$ 的主值，故 $|p|\le |K_{\rm ch}|+\pi n(\pi)$。由 $W\in\pi\mathbb Z$ 得到
$$
 [W,H_0]=0,\qquad |W|\le C H_0\mathbf 1_{H_0\ge c_*},\qquad
 \|W e^{-\ell H_0}\|\le C'e^{-c_*\ell/2}\quad(\ell\ge1).             \tag{1}
$$
特别地，即使把每一行调至二维临界，在任意两侧有物理缓冲的多项式范数态间，$W/a$ 都指数消失。这是整空间的非零折回阈值。上一原稿中最近邻电流在无第二横方向时的精确守恒单独不给出这个阈值。

## 两侧横向插入产生的第一个矩阵元

令 $P_0=e^{-H_0}$，$P(\eta)=T_\eta/\lambda_0$，并只在本节用这个固定分母。考察有 $d_-,d_+$ 个缓冲格步的算符 $P(\eta)^{d_-}W P(\eta)^{d_+}$，$d_\pm\asymp R$。$A=P'(0)$ 的范数不超过 $N^2$，$P''(0)$ 的范数不超过 $N^4$，因为 $B_1,B_2$ 对易且 $\|B_2\|\le N^2$。在零阶用 (1)。一阶的横向插入只在 $W$ 一侧，另一侧仍有完整缓冲，故一阶算符范数至多 $C N^2(d_-+d_+)e^{-c\min(d_-,d_+)}$。两次都在同侧或同层的项仍然指数小。二阶导数唯一可能留下的项为
$$
 2\sum_{u<d_-,\,v<d_+}
 P_0^{d_--1-u} A\,P_0^u W P_0^v\,A P_0^{d_+-1-v},                \tag{2}
$$
这里 $u,v$ 为从零起的格步数。$u+v\ge D$ 的尾在 $D\ge1$ 时至多 $C N^4 (D+1)e^{-cD}$。故未消去的项要求在切口的两侧各进入一次行耦合。没有从 (2) 的形式推断它非零。

对 $P_0$ 的归一化本征态，取外部特征值 $\lambda,\mu\ge e^{-c_*/2}$，(2) 的矩阵元等于
$$
 2\lambda^{d_--1}\mu^{d_+-1}
 \left\langle e_\lambda,
 A\,\frac{W}{(1-P_0/\lambda)(1-P_0/\mu)}\,A e_\mu\right\rangle
 + O\big(\operatorname{poly}(N,R)e^{-c\min(d_-,d_+)}\big).
$$
两个逆仅定义在 $W\ne0$ 的共同谱上。该式对 (2) 的双几何级数逐边求和即可，且保留 $W$ 的符号。在 $h=b$ 的无质量行模型中，低能奇磁源可以存在；上式给出下一步应计算的两个横向键之间的折回矩阵元。

## 在三维真实磁源缓冲中排除低阶展开

现在固定三维原参量，保留真正的磁源准备态、$\eta=\beta_c$ 和实际归一化 $\lambda_\eta=\|T_\eta\|$。严格的三维红外界给出 $\beta_c\le 1/3.9567<\tfrac12\log(1+\sqrt2)$，故 $h>b=\beta_c$。[Fröhlich–Simon–Spencer，§3](https://math.caltech.edu/SimonPapers/65.pdf)

记 $g=2(h-b)>0$。当全球自旋宇称为奇时，至少一个行处于奇宇称；因 $h>b$，其准粒子真空为偶，故上述谱给出 $H_0\ge g$。设 $L=e^{bB_1/2}K^{1/2}$，$A_j=L^*B_2^j L/\lambda_0$，包括 $A_0=P_0$。它们保持全局宇称。由 $\|L\psi\|^2=\lambda_0\langle\psi,P_0\psi\rangle$ 和 $\|B_2\|\le N^2$，
$$
 \|A_j\|_{\rm odd}\le e^{-g}N^{2j}.
$$
还需判断真正的归一化。取 $T_0$ 的全偶乘积 Perron 向量 $\Omega_0$。$L\Omega_0$ 的归一化向量仍在各行独立自旋反转下不变，故 $B_2$ 的均值为零。Jensen 不等式给出 $\langle\Omega_0,T_\eta\Omega_0\rangle\ge\lambda_0$，因此 $\lambda_\eta\ge\lambda_0$。

在两单磁源之间保留总长度 $M=d_-+d_+\asymp R$ 的源自由缓冲。只在其中展开
$$
 T_\eta/\lambda_\eta
 =(\lambda_0/\lambda_\eta)\sum_{j\ge0}\eta^j A_j/j!.
$$
外部实际单磁源态全局宇称为奇，原转移和 $V$ 坐标变换保持它。两侧范数为多项式量级就足够，包括原方差归一化的平滑有限支撑单磁源。在两个缓冲之间插入 $W$，$\|W\|=O(N^2)$；若改为真实端点的 $\sin p$，其范数至多一。记缓冲总展开阶数为 $s$。在 $N\asymp R$ 下，两源间所有 $s\le J$ 项（含 $a^{-1}$）的绝对量之和受
$$
 C R^{M_0} e^{-g M}\sum_{s=0}^{J}\frac{(\beta_c N^2 M)^s}{s!}
                                                                    \tag{3}
$$
控制。$M_0$ 只记录外部态、插入和 Ward 的固定多项式预算。证明就是对每层用上述奇宇称范数，按 $s$ 对 $M$ 个指数因子用多项式系数公式相加。选 $c_0>0$ 使 $M\ge c_0R$。若 $J\le \kappa R/\log R$ 且 $\kappa>0$ 足够小，则 (3) 为 $O(e^{-cR})$；例如忽略 $s!$ 已给出 $3\kappa<g c_0$ 的严格余量。这是实际耦合处原缓冲展开的估计，没有把外部态或分母换成独立行模型。

因而从固定三维行内耦合出发，任何在该缓冲横向键 Taylor 展开中保持至多上述阶数的近似，连期望出现的非零平移接触幅度也无法传过缓冲。此结论只计这种全缓冲展开的总阶数，重求和或改用无质量行起点可改变计数。在三维实际尺度上，(3) 对更高阶的总和不提供符号估计，(1) 的正能隙也只属于独立行转移。尚未证明三维真实折回误差消失。

## 原三维态的完整带符号切口漂移

不对行耦合作 Taylor 展开，还有一条直接检验实际折回响应的恒等式。它将长程改进电流在两个相邻切口间的漂移，化到原生四源电流。取一行上的有向段 $I=[s,s+j-1]$ 和配对端点 $P_s=\{s,s+j\}$。在一个 $Z$ 配置 $\sigma$ 上记
$$
 \Delta_I=\sigma_s\sigma_{s+j}-\sigma_{s-1}\sigma_{s+j-1},\qquad
 t_I=\sum_{x\in I}\sigma_x(\sigma_{x-e_2}+\sigma_{x+e_2}).
$$
上稿的实反对称 $J_j$ 在 $Z$ 基中把整个 $I$ 反转，其矩阵元为 $(J_j)_{\sigma^I,\sigma}=\Delta_I/4$，再对全部行段相加。事实上，两个端点中一个给 $Z$，另一个给 $iY$ 并连同所有内部 $X$ 一起翻转；把相同翻转段的两项合并即得。纵向边界和 $\sigma_{s-1}\sigma_s+\sigma_{s+j-1}\sigma_{s+j}$ 与 $\Delta_I$ 的乘积恒等于零。

记 $D=\exp[(bB_1+\eta B_2)/2]$。$J_j$ 与 $K$ 对易，将物理切口移动一层的正规化交换子在原配置基恰为 $F_j=D^{-1}[J_j,D^2]D^{-1}$，可沿用[最近邻电流的交换子恒等式](https://github.com/TheorySwampland/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/flat-shear-conservation-defect.md)。翻转 $I$ 的 $F_j$ 矩阵元为 $\Delta_I\sinh(\eta t_I)/2$。把它插在原转移 $T=DKD$ 的左侧，令 $\tau$ 是下一层配置、$\beta_t$ 是垂直键耦合，即得严格的经典密度
$$
 \frac{(F_jT)_{\sigma,\tau}}{T_{\sigma,\tau}}
 =\frac14\sum_I \Delta_I\,
   (1-e^{-2\eta t_I})\prod_{x\in I} e^{-2\beta_t\sigma_x\tau_x}.     \tag{4}
$$
这是任意 $j$ 的切口漂移。其纵向部分精确消失，式 (4) 保留真实横向相互作用的全部阶数。所有外部磁源置于此切口之外。把 (4) 乘 $d_{N,j}$ 求和得到上稿同一局部候选的漂移；按实际两个切口分别用长段尾估计，也可用于 $J_{\rm lift}$。$p$ 与真实转移对易，所以两切口间同样是 $iW$ 的漂移（电流取反对称约定）。

以下固定各向同性三维原耦合。令 $L(I)$ 为该段的未来垂直键，$B(I)$ 为中央切片上从 $I$ 指向相邻两行的横键。对原高温奇边子图 $\gamma$ 定义
$$
 U_I(\gamma)=(-1)^{|\gamma\cap L(I)|}\,
                     \mathbf1_{|\gamma\cap B(I)|\ {\rm odd}},\qquad
 D_s(\gamma)=U_I(\gamma)-U_{I+1}(\gamma).
$$
这里 $I+1=[s+1,s+j]$。取两个不同的外部磁源 $Y=\{y_1,y_2\}$，$G_C=\langle\sigma_C\rangle$。在高温展开中，式 (4) 的两个反键因子之差恰产生 $2U_I$。将 $\Delta_I$ 第二项的全平面求和改标号，得到
$$
 \langle F_j\,;Y\rangle_{\rm cut}
 =\frac12\sum_{\rm row,\,s} G_{P_s\triangle Y}\,
             \mathbb E^{P_s\triangle Y}_{\rm HT}D_s .                 \tag{5}
$$
左边表示带 $F_j T$ 的实际经典插入与两外部自旋的期望。两项已在同一真实四源权重下相减。关于 $P_s$ 中点的纵向反射保持 $P_s$，交换 $I$ 与 $I+1$，故 $\mathbb E^{P_s}_{\rm HT}D_s=0$ 对每个锚点都成立。

式 (5) 还可精确限制到与切口连通有关的事件。用两个独立原生随机电流，通过各边占据数的奇偶得到第一电流的 $D_s$。令 $H_s=L(I)\cup B(I)\cup L(I+1)\cup B(I+1)$ 为所查询的边，$E_s$ 为从二电流之和的支撑中删除这些边后 $y_1$ 和 $y_2$ 仍然连通的事件。则
$$
 \begin{split}
 G_{P_s\triangle Y}\mathbb E^{P_s\triangle Y}_{\rm HT}D_s
  ={}&G_{P_s\triangle Y}
        \mathbb E^{P_s\triangle Y,\varnothing}[D_s(\mathbf n_1)\mathbf1_{E_s^c}]\\
     &-G_{P_s}G_Y
        \mathbb E^{P_s,Y}[D_s(\mathbf n_1)\mathbf1_{E_s^c}].          \tag{6}
 \end{split}
$$
在给定的带重数总边图上，对 $E_s$ 选一条确定的避开 $H_s$ 的两源路径，沿其逐边选固定副本交换两电流颜色。源从 $(P_s\triangle Y,\varnothing)$ 变为 $(P_s,Y)$。路径以外的颜色、$D_s$ 和事件均保持，故两种权重的 $E_s$ 部分完全相等。在第二种原律下未限制的 $D_s$ 期望因独立性和上述中点反射为零，移项即得 (6)。这是带原律实际权重的等式。$E_s^c$ 允许两外部磁源原已断开，或每条连接它们的支撑路径都必须用所查询的边。

两个补充估计量化该等式的范围。第一，对固定源集 $C$ 的每个 $U_I$，可在每个 $x\in I$ 取一个位于法向与 $e_2$ 平面、从前一切片延至后一切片的 $2\times1$ 矩形边界。不同 $x$ 所选的六边圈边不相交，每圈只交一条 $L(I)$ 边且避开全部中央水平边 $B(I)$。按这些圈翻转的轨道分组，保持源与横向奇穿越事件，得到
$$
 |\mathbb E_{\rm HT}^C U_I|
 \le \left(\frac{1-t^6}{1+t^6}\right)^j
        \mathbb P_{\rm HT}^C(|\gamma\cap B(I)|\ {\rm odd}),\qquad
 t=\tanh\beta_c .                                                       \tag{7}
$$
(7) 用在未限制的 (5) 上。$E_s^c$ 的连通性不必在翻圈下保持，因此不能直接将 (7) 再乘到 (6) 的右侧。

第二，令 $V_s$ 是 $H_s$ 的端点和 $P_s$。在 (6) 的两种双电流律下，$E_s^c$ 都要求 $y_1$ 在总支撑中与某个 $z\in V_s$ 连通：在第一种律下含 $y_1$ 的分量必含另一个总源，若它先到达 $P_s$ 就已经到达 $V_s$，若它连接 $y_2$ 则须经过 $H_s$；在第二种律下第二个电流已把 $y_1,y_2$ 连上。对该事件取并集上界并对 $y_1,z$ 作无标记 switching。第一种律得到 $G_{y_1z}G_{P_s\triangle\{z,y_2\}}$ 的和，第二种律得到 $G_{y_2z}G_{P_s\triangle\{z,y_1\}}$ 的和。对四点矩用零场配对上界，及 $|D_s|\le2$，得
$$
 |G_{P_s\triangle Y}\mathbb E^{P_s\triangle Y}_{\rm HT}D_s|
 \le C\sum_{z\in V_s}\left[
 G_{y_1z}\sum_{w\in P_s\cup\{z\}}G_{y_2w}
 +G_{y_2z}\sum_{w\in P_s\cup\{z\}}G_{y_1w}\right].                 \tag{8}
$$
这里两点函数都在同一原圆柱；若 $z$ 和端点重合，四点配对上界仍成立。式 (8) 把两个远磁源各付到微观查询集合，给出无符号控制；没有产生 Ward 归一化所需的带符号小量。式 (5)–(6) 留下可直接估计的实际差额，且漂移消失后仍需确定一个切口的电流幅度。
