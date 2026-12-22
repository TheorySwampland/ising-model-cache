# 在原单层上同时读出任意面磁窗与远处体磁窗的平移接触

在原临界自由态的一条实际磁子列上，取水平面的一块闭圆盘 $D$ 与远处的一个闭三维球 $B$。选择球心差对立方体九个镜法向都有非零投影，再把两块支撑取得足够小，使这些投影区间分别有正间距。第一磁腿是在 $D$ 上任意光滑的真实单层磁窗，取 $n\ge2$，其余是 $B$ 中任意固定数目的真实体磁窗，各体窗支撑两两分离。磁窗形状、位移场和磁阶均不参与以下系数的选择。

固定一个与 $D,B$ 分离的紧应变区 $C$。可把 $C$ 取为环绕 $D$ 的厚球壳，同时远离 $B$。存在一列只用原单层中心化自旋对的局部对称张量，使每个紧支光滑位移 $h$，只要 $\mathrm{supp}(\mathrm{sym}\nabla h)\subset C$ 且 $h|_B=0$，都有
$$
 \lim_R\langle T_R(\mathrm{sym}\nabla h)\,X_R^D(f)
                   \prod_{j=2}^n X_R(g_j)\rangle
 =\int_{D\times B^{n-1}}f(y)\prod_{j=2}^n g_j(z_j)\,
       h(y)\cdot\nabla_y S_n(y,z_2,\ldots,z_n)\,d^2y\,d\boldsymbol z .       \tag{1}
$$
$S_n$ 是同一子列的原磁矩。散度移到应变时取负号，即题面的约定。取 $h$ 在 $D$ 附近为常矢量，$n=2$ 并选两个正窗，径向严格递减的协方差给出非零接触。两个源窗的形状均可独立改变。结论在固定紧支、固定阶与固定互异体窗缓冲上的有界 $C^1$ 测试球中一致。构造利用已选源区和应变区，系数未取得反射范数控制。

## 磁子列和单层读取

用[原格双向纪录尺度][scale]选 $R\to\infty$，使 $\chi_m/\chi_R\le C(m/R)^s$ 于 $1\le m\le R$，某个 $1<s<4/3$。该选择的磁子列具有非零、无原点接触的协方差 $k(r)=\int e^{-mr}\rho(dm)/(4\pi r)$。归一化核在正距离紧环上一致收敛，且近零有 $k(r)\le Cr^{s-3}$。[原尺度选择与核紧性][radial] 给出这些输入。平面可取 $x_3=0$，
$$
 X_R^D(f)=(R/A_R)\sum_{j_3=0}f(j/R)\sigma_j,\qquad A_R^2=R^3\chi_R .
$$
这是有界二阶矩的磁迹。事实上 $G(j)\le C\chi_{|j|}/(1+|j|)^3$（原轴单调比较并在小盒内求和），平面双和里切向距离小于 $dR$ 的部分至多
$$
 C(R/\chi_R)\left[1+\sum_{1\le l\le dR}\chi_l/l^2\right]
 \le C[R/\chi_R+d^{s-1}].
$$
这对法向错开少数宏观距离的两平面也一致，按切向距离分环使用同一轴上界。正距离处用核的一致收敛。故沿法向光滑化一层、先去格距再令平滑厚度趋零，即在 $L^2$ 差的意义下读回这一个原格面的磁场。对固定的其它已光滑磁腿和固定平滑的内部自旋对，Cauchy–Schwarz 与 Ising 磁矩包络足以传递这一差。这一步不将一个厚窗的已有误差除以其厚度。

## 由一个格点磁对提取指定的磁腿

以下先在连续磁矩上算。内根记作 $p,q$，$y\in D$，其余根 $\boldsymbol z$ 在 $B$ 的紧集内两两保持固定正距离。先固定一个小的 $\eta>0$。令 $u$ 遍历平面上 $D$ 的一个略大开片，取 $q=u\pm\eta v$，其中 $v$ 对九个镜法向均有非零投影。把 $p$ 放在 $u+t e_3$。在 $|t|\ll\eta$，用[原 Ising 偶组双跨配对界][cross]得到
$$
 S_{n+2}(p,q,y,\boldsymbol z)-k(p-q)S_n(y,\boldsymbol z)
   =k(p-y)S_n(q,\boldsymbol z)+E(p,y;q,\boldsymbol z),\qquad |E|\le C_{n,\eta}.  \tag{2}
$$
为此把 $p,y$ 作为一组，其余根作为另一组。每个余项都用两条跨组腿，所有这些距离在此处有与 $t$ 无关的下界（$q$ 离外平面有正法向距离）；组内剩余标签也有此下界。中心化的减项亦有界。下文估计会把这个真正的多点余项消掉。

对函数 $L(p)$ 定义法向差
$$
 D_\epsilon L(u)=\tfrac12[
 L(u+\epsilon e_3)+L(u-\epsilon e_3)
 -L(u+2\epsilon e_3)-L(u-2\epsilon e_3)] .
$$
用在 $k(p-y)$ 时得到非负的二维卷积核 $P_\epsilon(u-y)$。直接极坐标积分给它的质量
$$
 a_\epsilon=\tfrac12\int\frac{e^{-m\epsilon}-e^{-2m\epsilon}}{m}\rho(dm)
   \ge c\epsilon
$$
（零质量核按连续值）。对任一 $d>0$，$|u-y|>d$ 的尾质量等于
$2\pi\int_{\sqrt{d^2+\epsilon^2}}^{\sqrt{d^2+4\epsilon^2}} rk(r)\,dr=O_d(\epsilon^2)$。故 $P_\epsilon/a_\epsilon$ 是近似恒等核，即使总谱质量无穷。分子用四个离面格层实现，未把内部自旋压在源自旋上。

要除以 $a_\epsilon$，需控制 (2) 的真实余项。对任意固定 $0<\delta<1$，有
$$
 |\partial_{p_3}^2 E|\le C_{n,\eta,\delta}|p-y|^{-2-\delta},
       \qquad 0<|p-y|\ll\eta .                                         \tag{3}
$$
下面给出参数一致性的理由。写 $r=|p-y|$。九个法向中总能取三个线性无关者，使 $|n_j\cdot(p-y)|\ge cr$：取最大坐标及它与另两坐标的适号对角线。对这三方向，$p$ 和 $y$ 的投影与远根组 $B$ 分离，且与 $q$ 的投影相隔 $c_v\eta$，只需 $r$ 充分小。沿每个方向，把投影顺序中紧贴 $p$ 的前后两道严格切口作整组平移，其差只移动 $p$；位于最端时可用单个切口及共同平移。各切口宽至少 $cr$。由[有限镜面解析证明的严格切口界 (13) 及 Chebyshev 系数界 (14)][analytic]，在这些切口向量张成的空间中有半径 $c_n r$ 的联合复邻域，界为 $C_{n,\eta}r^{-b_n}$，$b_n$ 与导数阶数无关。具体地，取所需有限个切口向量的独立子族，实参数各变 $O_n(r)$ 时切口仍开；每一坐标的椭圆有 (13) 的统一上界，再用 (14) 取较小的共用复多圆。其跨度包含 $p$ 的三个独立平移，所用基和次序只有有限种。只涉及最小实际点距及所取的切口宽度，远处两根投影偶然相同不影响界。$k$ 和 (2) 的乘积项有同类局部界。这给 $|\partial_{p_3}^N E|\le C_{N,n,\eta}r^{-N-b_n}$。再用 (2) 在实轴上的有界性提高低阶估计：在 $N$ 个间距 $l=c_Nr^{1+b_n/N}$ 的实点上作 Taylor 插值，二阶导数至多 $C(l^{-2}+l^{N-2}r^{-N-b_n})$。取 $2b_n/N<\delta$ 得 (3)。这一步只在 $p$ 单根上取导，$q$ 固定。

现在对紧片上的 $u$ 积分。$|u-y|<4\epsilon$ 区由 (2) 贡献 $O_{n,\eta}(\epsilon^2)$；余区用 (3) 和对称差的二阶 Taylor 余项，给
$$
 \sup_{y,\boldsymbol z} \int |D_\epsilon E(u,y;q,\boldsymbol z)|\,d^2u
     \le C_{n,\eta,\delta}\epsilon^{2-\delta}.                          \tag{4}
$$
这里 $q=q(u)$ 在取每个法向差时固定。离开小对角后的其它区域是无碰撞紧集，其导数界有限。因 $a_\epsilon\ge c\epsilon$，(4) 除以 $a_\epsilon$ 后消失。这给出对任意有界权的一致误差，没有使用四点的 Gaussian 分解。

给定在该开片紧支的光滑权 $b(u)$，将 (2) 乘 $b$ 并按 $D_\epsilon/a_\epsilon$ 沿面读出，极限是 $b(y)S_n(y\pm\eta v,\boldsymbol z)$。在两种符号间再取中心差并除 $2\eta$，后令 $\eta\downarrow0$，得到 $b(y)\partial_v S_n(y,\boldsymbol z)$。这两步的次序固定，(4) 的常数可以依赖 $\eta$。取三条独立且对九镜面均一般的方向，即可重建三个导数。奇数 $n$ 由自旋反演精确为零。以上均在给定的 $y,\boldsymbol z$ 紧集上一致。

## 把测量放回原应变区

对 $G(x)=1/(4\pi|x|)$，令
$$
 M_{ij,\nu}(x-y)=\delta_{j\nu}\partial_iG(x-y)
   +\delta_{i\nu}\partial_jG(x-y)-\delta_{ij}\partial_\nu G(x-y).
$$
对 $x\in C$，用 $M_{ij,\nu}(x-u)$ 乘在 $D$ 上恒为一的面内光滑截断作上节的 $b$；截断支撑与 $C$ 仍有缓冲。对称张量所要求的混合密度是
$M_{ij,\nu}(x-y)\partial_{y^\nu}S_n(y,\boldsymbol z)$。因
$G*(-2\partial_i H_{i\nu}+\partial_\nu\operatorname{tr}H)=h_\nu$
于 $H=\mathrm{sym}\nabla h$，对 $x$ 积分即为 (1)。张量的一般 $H$ 读数也由该密度给定。

上节的内根对起初在源面附近。要在应变区 $x$ 附近实现同一测量，用[双根解析延拓](shear-continuation.md)的线性包思想，同时移动两根。固定有限阶段，将磁阶和各自的紧外构形集作有限直和，取各紧集上的上确界范数。在 $\mathbb R^3\setminus (D\cup B)$ 内选两个互异的内根。这个构形空间道路连通：圆盘和分离的实心球的补集连通，去掉两内根重合的余维三对角不破坏连通性。原中心化矩随两内根为取值于上述 Banach 空间的实解析函数；在无碰撞紧集上逐点复解析邻域用有限覆盖统一。由 Hahn–Banach，任何消去 $x$ 附近任意小开球内所有内根对的连续线性泛函，均沿此域消去所有内根对。因此已求出的加权 $u$ 积分（可先取有限求积和）属于该小球内原自旋对读数的闭线性包。各参考 $q$ 与四个 $p$ 均在此域内。这里使用外磁坐标上的一致逼近，允许两个磁窗独立改变形状。

每阶段对 $C$ 取网格，先在有限网点求这一组系数。对 $x$ 在各网格小块内使用相应网点的内根对，按 $H$ 在该小块的积分加权。目标在 $x$ 上光滑，误差受网格步长控制。由此微观插入只依赖距 $Rx$ 为 $o(R)$ 的原自旋，$ij$ 和 $ji$ 取同一组系数。此构造可依赖两个源区的位置。有限组内根可直接取最近的两个原格点，每对乘 $(R^3/A_R)^2$ 并减去该对的真实二点。固定阶段的全部内外配置离碰撞集有正距；[原格高点矩的紧集一致收敛][point]使舍入后的读数对外部格点位置一致收敛到刚刚拟合的核。这还给一个比固定光滑窗更强的误差界：将每个实测的格点核和同位置的目标核相减，差的上确界趋零，故可用任意有界总变差的格点源测量该误差。原面窗与体窗用各自二维、三维的格点体积和，连续目标的 Riemann 和在固定 $C^1$ 测试球上一致。令阶段足够慢，同时穷尽磁阶、体窗间固定缓冲和各测试球即得 (1)。允许的有限格点系数在每个阶段固定；镶嵌网格及内根模板的物理支撑都趋零。

## 真正体磁窗上的一次失败检验

还可让同一列 $T_R$ 在紧贴 $D$ 上方、与 $D$ 留有正距的一切固定第一体窗上给零。具体地，在 $D$ 上方取一个小圆柱，其底盘与 $D$ 同心，留在被 $C$ 环绕的平移区内。第 $j$ 档将高度 $[1/j,t_0]$ 的闭柱也当作第一根的外构形集，同时保留 $D$ 的全部测试。这时已排除两块分离的实心域 $B$、闭柱和圆盘，补集仍连通，对源面的逼近仍可在它们之间的薄层中进行。对第一根在闭柱内的测试，先取 $\eta$ 足够小，再取 $\epsilon\ll\eta$；所有内外根保持正距。完整矩的 $D_\epsilon$ 一致为 $O_{j,\eta}(\epsilon^2)$，除以 $a_\epsilon$ 后趋零。上述同一个双根闭包论证于是同时实现柱内的零响应与面上的 (1)。

例如 $h$ 在这一小柱与 $D$ 的邻域内取同一非零常速度、在 $B$ 附近为零。原磁 Ward 要求柱内的正体窗与远处正体窗给出非零接触，但所得局部序列在这些源上读数趋零。这是固定普通三维磁窗上的实测差额。还可选取球壳远离 $D,B$ 的一小片及其中的 $H$，使一般 $H$ 的面源测量非零，且有一个允许的水平镜面将这片与全部源隔开（将 $B$ 置于 $D$ 上方，取壳下方的片即可）。若这片上的 $T_R(H)$ 反射范数有有界子列，则将面窗从上述开柱中以一侧光滑窗逼近时，反射 Cauchy–Schwarz 强迫面读数也为零。所需外态差的 OS 范数平方只涉及面窗、远窗及其镜像；选窗在各自互异的紧片，四根的真实分离密度连续，先取格距极限再令厚度趋零即得差范数趋零。故该片的反射范数必发散。平面磁迹本身是真实有界磁态，发散发生在为这种选择性响应构造的几何插入上。

[scale]: shrinking-contact.md
[radial]: https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/radial-tangent-field.md
[analytic]: https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/higher-point-analyticity.md
[cross]: https://github.com/TheorySwampland/ising-model-cache/blob/1ee952da7ca78ee5c264301ac8317e3580bf2f93/research/critical-3d-ising-stress-renormalization/work/two-cross-contact.md

[point]: https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/lattice-higher-point-convergence.md
