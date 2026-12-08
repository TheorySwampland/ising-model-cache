# 弱曲背景的全位移 Ward 与平直问题的标量 Poisson 条件

在[指定的原三维临界态与精确窗方差归一](../input/foundation.md)下，沿任一实际磁切线的原格距子列，固定任意数目的普通光滑磁窗。用[条件力](thermal-contact.md)记其一次混合读数为
\[
 W(h)=-\sum_i M_n(f_1,\ldots,\operatorname{div}(h f_i),\ldots,f_n).
\]
以下算子、格上插入均同时用于全部窗和全部固定阶，包括相交的窗。每个 \(W\) 在力锚上支撑于磁窗支撑并集，且对紧支 \(h\) 有局部 \(C^1\) 界。记 \(Eh=(Dh+Dh^t)/2\)。取固定标架中的立方对称调和多项式
\[
 q(x)=\sum_{i=1}^3 x_i^4-\tfrac35|x|^4,\qquad b=\nabla q,\qquad
 g_\varepsilon=e^{2\varepsilon q}\delta .
\]
这里用 \(g_\varepsilon\) 指定**测试应变**；自旋和条件力始终取自同一个平直原格 Gibbs 态。对任意 \(\varepsilon\ne0\)，存在一个有限阶、收缩读取半径的原格局部对称张量，在所有光滑紧支位移 \(h\) 的应变
\[
 H_\varepsilon(h)=\tfrac12 e^{-2\varepsilon q}{\cal L}_h g_\varepsilon
                 = Eh+\varepsilon (b\cdot h)I
\]
上实现 \(W(h)\)。这包括在任意多只分离源体上独立刚性的位移。若取未归一的半 Lie 导数为试验，只需把张量再乘光滑函数 \(e^{-2\varepsilon q}\)。

## 从五阶应变数据恢复位移

存在两个与 \(\varepsilon\) 无关的多项式系数线性微分算子 \(A,B:\mathrm{Sym}^2\to\mathbb R^3\)，阶数至多为五，使
\[
 (\varepsilon^{-1}A+B)H_\varepsilon(h)=h,\qquad
 A(Eh)=0,\qquad B(\phi I)=0.                                      \tag{1}
\]
构造如下。取点 \(x\)，在平直度量下写 \(C=\operatorname{dev}H\)，并记 \(\omega_h=\operatorname{div}h/3\)。对 \(H=H_\varepsilon(h)\)，\(C=\operatorname{dev}Eh\)。存在唯一欧氏共形 Killing 多项式
\[
 K(z)=a+\Omega z+d z+2(u\cdot z)z-|z|^2u,\qquad \Omega^t=-\Omega ,
\]
与 \(h\) 在 \(x\) 的值、\(Dh\) 的反对称部分、\(\omega_h,\nabla\omega_h\) 相同。把上式写到 \(z-x\) 坐标看，最后一项的散度除以三是 \(2u\cdot(z-x)\)，故这十个数逐一确定系数。

把 \(v=h-K\) 在 \(x\) 的六阶 Taylor 数据仅用 \(C\) 写出。零阶为零，一阶为 \(C(x)\)，且 \(\omega_v(x)=0,\ \nabla\omega_v(x)=0\)。其余用
\[
 \partial_i\partial_j v_k
 =\partial_i C_{jk}+\partial_j C_{ik}-\partial_k C_{ij}
 +\delta_{jk}\partial_i\omega_v+\delta_{ik}\partial_j\omega_v
 -\delta_{ij}\partial_k\omega_v.
\]
定义 \(N_{ij}=\partial_i\partial_l C_{lj}+\partial_j\partial_l C_{li}-\Delta C_{ij}\)。对 \(Ev=C+\omega_v I\)，代入恒等式
\(\partial_i\partial_l(Ev)_{lj}+\partial_j\partial_l(Ev)_{li}-\Delta(Ev)_{ij}
=\partial_i\partial_j\operatorname{tr}(Ev)\)，直接得到
\[
 \partial_i\partial_j\omega_v=N_{ij}-\tfrac14\delta_{ij}\operatorname{tr}N .
\]
继续微分两式即可，六阶 \(v\) 只用五阶 \(C\)。在独立的对称张量试验上，用同一表达式并对各微分指标作对称化，定义形式 Taylor 数据 \(V_x(C)\) 及散度除以三的五阶数据。兼容应变上这些都是刚才的真实 Taylor 数据。

取下式在 \(x\) 的五阶 Taylor 多项式，把它重新展开到原点，只保留齐次次数 \(3,4,5\) 的系数：
\[
        \operatorname{tr}H/3-\operatorname{div}V_x(C)/3
                      -\varepsilon b\cdot V_x(C).                         \tag{2}
\]
在兼容试验上，截断前的五阶数据等于 \(\omega_K+\varepsilon b\cdot K\) 的五阶数据。右侧已经是五次多项式，且 \(\omega_K\) 至多一次，故所保留的多项式精确是 \(\varepsilon b\cdot K\)。

映射 \(K\mapsto b\cdot K\) 在这十维空间单射。三次项在三条坐标轴上分别读出 \(a_i\)，因为 \(b(te_i)=(8/5)t^3 e_i\)。四次项在坐标轴先给 \(d\)，再由 \(x_i^3x_j\ (i\ne j)\) 的系数读出 \(\Omega_{ij}\)；径向四次项对反对称矩阵贡献为零。五次项在各轴分别给 \((8/5)u_i t^5\)。因此可分次数取固定线性左逆（四次项的膨胀系数取球面正交投影，见下节），作用于 (2) 保留的系数，求出共形场在 \(x\) 的值，再除以 \(\varepsilon\)。所得算子就是 \(\varepsilon^{-1}A+B\)，其中 \(B\) 只取决于 \(C\)。\(A(Eh)=0\) 也可直接验证，把 (2) 中的显式 \(\varepsilon\) 项删去，对 \(H=Eh\) 只余一次多项式 \(\omega_K\)。整套构造不用除以 \(b(x)\) 或任一曲率特征值，特别在对称中心亦成立。

## 平直极点及其可测系数

把各导数以有限邻点差分代替，定义原格插入 \(T_{-1,a}=A_a^*F_a,\ T_{0,a}=B_a^*F_a\)，在归一应变上用 \(T_{\varepsilon,a}=\varepsilon^{-1}T_{-1,a}+T_{0,a}\)。对固定 \(\varepsilon\)，系数在每个紧集光滑有界。[有限阶算子转置](compact-displacement.md)给所有固定普通应变和磁窗的同子列混合极限 \(T_{-1}(H)=W(AH),\ T_0(H)=W(BH)\)，可用联合光滑测试；所增加的原格读取距离为 \(O(a)\)。由 (1)，
\[
 T_{-1}(Eh)=0,\qquad
 W(h)=T_0(Eh)+p(b\cdot h),\qquad p(\phi)=T_{-1}(\phi I).                  \tag{3}
\]
于是极点系数在平直意义下守恒，它的迹正好给弱曲测试在平直极限留下的有限响应。若沿原格取 \(\varepsilon_a\to0\)，可先对每档固定 \(\varepsilon\) 完成收敛，再缓慢升档，以同一列实现所有固定 \(h\) 的变动应变测试；这不产生 \(T_{\varepsilon,a}\) 在独立平直试验上的一致界。

若传播部分 \(k\ne0\)，取两只间距为正的小正磁窗，令 \(h\) 在第一只附近为沿连心线的常向量，在第二只附近为零。正 Yukawa 谱给 \(k'(r)<0\)，缩窗后
\(\iint f(y)g(z)(h(y)-h(z))\cdot\nabla k(y-z)\,dy\,dz\ne0\)。
这两个窗看见 \(W(h)\ne0\)，但 \(Eh\) 在两个窗附近全零，故 \(T_0(Eh)=T_{-1}(Eh)=0\)。于是同一个固定纯迹测试 \(I(b\cdot h)\) 的 \(T_\varepsilon\) 响应精确是 \(W(h)/\varepsilon\)。任何从接触力经局部微分转置得到、且通过该弱曲 Ward 的张量也有此下界，因为同样看不见源外的 \(Eh\)。这个下界局限于接触构造；一般平直应力可以通过源外传播承载相对平移荷。

## 一个充分的原格标量条件

现只需为 (3) 中的**一个显式局部标量**寻找原格局部 Poisson 原函数。确切说，若存在同一原格的收缩半径标量列 \(U_a\)，在普通光滑锚测试和全部磁窗上有混合分布极限 \(U\)，满足 \(\Delta U=p\)，则令
\[
 S_{ij}=b_j\partial_i U+b_i\partial_j U-\delta_{ij}b_l\partial_l U .
\]
因 \(\partial_i b_j=\partial_j b_i,\ \operatorname{div}b=\Delta q=0\)，分布乘积法则给 \(\partial_i S_{ij}=b_j\Delta U\)。对紧支 \(h\)，\(S(Eh)=-p(b\cdot h)\)，故 \(T_0-S\) 在平直应变上实现全体 \(W(h)\)。格上同样只增一层差分，可把差商移到光滑试验，并沿原子列慢取连续导数的模板（或将试验导数作格上取样）。这给出平直一次 Ward 的充分条件；平移协变、尺度路径的统一界及多次插入仍各需验证。

对每一固定磁窗组，\(p\) 在力锚上紧支，可以用三维 Newton 基本解卷积构造连续分布解。该卷积在源外产生读数，尚缺在同一原临界态上以收缩物理支撑实现它的标量。上面的两窗检验也排除了仅再取条件接触力的有限阶局部转置来充当这样的通用 \(U\)。


## 源外第一项及一个球壳测量

对固定磁源组记 \(d_W=W(x\mapsto x)\)，用在全部磁窗附近取一的紧支截断定义，值与截断无关。以单位球面面积测量选四次项的左逆，使任一齐次四次多项式 \(Q\) 给出的膨胀系数为
\[
                 d(Q)=\frac{\int_{S^2}Q q\,d\theta}{4\int_{S^2}q^2\,d\theta}.
\]
这与前述左逆相容，因为 \(b\cdot x=4q\)，而 \((\Omega x)\cdot\nabla q\) 与 \(q\) 球面正交（旋转保持面积）。其余四次系数按旋转像求逆，并可在补空间任意延拓。将齐次投影逐次作用于 \(A(\phi I)\) 可知，次数至多二的 \(\phi\) 给零，三次多项式只给共同平移；四次齐次 \(Q\) 只给膨胀与共同转动。原磁矩的平移、旋转不变性因此给
\[
        p(\phi)=0\quad(\deg\phi\le3),\qquad
        p(Q)=d(Q)d_W,\qquad p(q)=\tfrac14 d_W .                        \tag{4}
\]
同样可在磁窗附近截断这些多项式。对两个有正距的非负非零磁窗，在 \(k\ne0\) 的分支有
\(d_W=\iint f(y)g(z)|y-z|k'(|y-z|)\,dy\,dz<0\)。

从而对 \(U_N=-(4\pi|\cdot|)^{-1}*p\)，球面方向为 \(\theta\)、距原点为 \(R\) 时有
\[
 U_N(R\theta)= -\frac{d_W}{36\int_{S^2}q^2\,d\theta}\,
                    \frac{q(\theta)}{R^5}+O(R^{-6}).
\]
确实，Newton 核的球谐展开对支撑小于 \(R\) 的锚分布可逐项作有限阶微分。对面积正交归一的球谐，次数 \(l\) 的投影系数为 \(-1/(2l+1)\) 乘相应实心球谐的 \(p\)-矩，再乘 \(R^{-l-1}\)。式 (4) 消去前三次及常数，在四次空间投影到调和的 \(q\) 即得上式。余项对方向一致。对上述两窗，这给出严格非零的四次多极矩。

对于任意分布解 \(\Delta U=p\)，包括加入任意整调和项的解，取径向 \(\chi_R\) 在包含全部源的半径 \(R\) 球内为一、在 \(2R\) 球外为零。因 \(q\) 调和，以下是仅用**源外球壳**的一次精确校准：
\[
                 U\big(\Delta(\chi_R q)\big)=d_W/4 .                    \tag{5}
\]
每个这样的球壳都须在原模型里传输同一个膨胀响应；这给出了标量充分条件中可单独从两个分离磁窗检验的一项。
