# 三维原格厚壳上的平移荷与外层的反号分布

在[任一实际方差归一化磁切线](../input/foundation.md)上构造一族原自旋的对称二次张量。给定一根磁源 $w$，其余任意固定个普通磁窗的积为 $F$，写 $d_j(w)=\partial_{w_j}\langle\Phi(w) F\rangle$。磁窗可在 $w$ 的任何时间侧，可相互重叠或覆盖 $w$。以下对整个三维混合磁矩取原格极限，包括与这根磁源同时的格层。令 $G(p)=1/(4\pi|p|)$，$\varphi\ge0$ 是预定的光滑径向概率密度，支撑在 $1<|p|<2$，$\varphi_b(p)=b^{-3}\varphi(p/b)$。对向量 $d$ 定义
$$
 S_{ij}(g,d)=\partial_i g\,d_j+\partial_j g\,d_i-\delta_{ij}\partial_l g\,d_l .
$$
横纵各方向用同一模板，无需磁场时间片迹或谱倍增。

取 $h_0\downarrow0$，模板物理半径 $O(h_0^{1/12})$。在 $r\downarrow0$ 与 $h_0$ 的任意固定正比 $r/h_0=\lambda$ 上有以下三维分布极限；先在固定调节参数去格距，也可作慢对角：
$$
 r^2\langle T^{h_0}_{ij}(w+rp)\Phi(w)F\rangle
       \longrightarrow S_{ij}(G-\varphi_{1/\lambda}*G,d(w)).             \tag{1}
$$
若 $r/h_0\to0$，右边为 $S_{ij}(G,d(w))$。于是对任意紧支光滑位移 $v$，在 $r/h_0=\lambda$ 的应变积分极限为
$$
 \lim \int \partial_{x_i}[v_j((x-w)/r)]\,
                    \langle T^{h_0}_{ij}(x)\Phi(w)F\rangle\,dx
     = d(w)\cdot\left(v(0)-\int \varphi_{1/\lambda}(p)v(p)\,dp\right).   \tag{2}
$$
在 $r\ll h_0$，第二项消失，包住 $w$ 的光滑厚壳读到全部平移荷。在 $r=h_0$，同一候选在 $h_0<|x-w|<2h_0$ 出现大小相等、方向相反的散度分布。可以用支撑在该环内的光滑位移单独测它。对于 $r\gg h_0$ 通量趋零，固定普通磁测试上这个族的张量也弱趋零。这个可调模型的误差已回到同一组原磁矩中；其局部壳荷尚不能给固定物理尺度上的平移 Ward。[此前空带守恒张量的有序壳极限](hemisphere-flux.md)属于另一套候选。

## 以有限正原磁滤波保留 Coulomb 奇性

协方差的全三维 Fourier 乘子是 $\widehat K(q)=\gamma+\int (|q|^2+m^2)^{-1}\rho(dm)$，含允许的白接触 $\gamma$。令 $f(s)=\gamma s+\int s/(s+m^2)\rho(dm)$。实际归一化给 $f\not\equiv0$，$\int(1+m^2)^{-1}\rho(dm)<\infty$。由完全 Bernstein 函数的积分表示和倒数定理，$a=1/f$ 为 Stieltjes 函数。$a(1+|q|^2)$ 是一个有限正径向测度 $A$ 的 Fourier 变换：常数项为点质量，resolvent 为三维正热核混合，总质量 $a(1)$。各 Stieltjes 项逐项给 $0\le1-a(1+s)/a(s)\le(1+s)^{-1}$。[倒数定理与相同的层滤波用法](crossing-fusion.md)

因此 $Q=A*K=G+B$，其中 $B$ 连续有界：Fourier 差的绝对值至多 $|q|^{-2}(1+|q|^2)^{-1}\in L^1(\mathbb R^3)$。取 $\epsilon=8h_0^{1/12}$，以在 $|u|<\epsilon/2$ 为一、支撑于 $|u|<\epsilon$ 的光滑非负径向截断（至多一）乘 $A$ 得 $A_\epsilon$，写 $Q_\epsilon=A_\epsilon*K$。有
$$
 0\le Q_\epsilon(u)\le C(1+|u|^{-1}),\qquad
 |Q_\epsilon(u)-G(u)|\le C(1+\epsilon^{-3})\quad (|u|<\epsilon/4).      \tag{3}
$$
第二界用去掉的质量离该区域有 $\epsilon/4$ 的间距；接触项在其上为零，单调的规则核 $k$ 由单位球质量给 $k(\epsilon/4)\le C\epsilon^{-3}$。所用卷积皆可先在磁窗上作正磨光。特别地纯白接触也允许，此时未截断的 $A$ 为 Yukawa 测度。

## 同一组原自旋的三维分频

令 $h=h_0 2^{-j}$，$j=0,1,\ldots$，$\tau=h^{1/12}$。取三维非负光滑单位球窗 $\eta$，写 $D_{l,h}(x)=\partial_{x_l}\Phi(\eta_{\tau,x})$。令 $P(x)=\Phi(A_{\epsilon,x})$，下标 $x$ 均指从原点平移到 $x$。记 $[UV]_0=UV-E(UV)$ 并置
$$
 V_{l,h}=[P D_{l,h}]_0,\qquad W_{il,h}=[P\,\partial_i D_{l,h}]_0,qquad
 L_{il}=\sum_h (\varphi_{h/2}-\varphi_h)* (\partial_i V_{l,h}-W_{il,h}),
 \qquad T_{ij}^{h_0}=L_{ij}+L_{ji}-\delta_{ij}L_{ll}.                  \tag{4}
$$
卷积仅平移锚，所有导数可移到光滑窗上。每项只用 $O(\epsilon)$ 内的原磁自旋，磁翻转偶，连续极限的制备旋转等变。这个特定的组合在首项中只对 Coulomb 腿取导。

给定 $w,F$，写 $m(x)=\langle\Phi(x)F\rangle$。$m$ 及所有固定阶导数一致有界。将共同平移的微分移给 $F$ 各光滑窗，磁配对界及正协方差在单位球上的一致质量给此结论，包括覆盖 $w$ 的普通窗。$d_{l,h}(x)=\langle D_{l,h}(x)F\rangle$ 与 $\partial_l m(x)$ 在每个固定 $C^k$ 范数相差 $O_F(\tau)$。实际配对给
$$
 \langle V_{l,h}(x)\Phi(w)F\rangle=Q_\epsilon(x-w)d_{l,h}(x)+E_{l,h},
 \qquad
 \langle W_{il,h}(x)\Phi(w)F\rangle
       =Q_\epsilon(x-w)\partial_i d_{l,h}(x)+E'_{il,h},
 \quad |E_{l,h}|\le C_F\tau^{-4},\quad |E'_{il,h}|\le C_F\tau^{-5}.     \tag{5}
$$
把 $P$ 的标号与 $w$ 作为第一组，用[原 Ising 偶组双跨配对界](surface-source.md)式 (2) 的分组。余项中这两根必须各自与另一组的不同标号配对。$D$ 的标号只出现一次；无论它与 $P,w$ 还是普通窗相配，以单位球的协方差质量和磁测度总变差 $\|A_\epsilon\|\le a(1)$，至多付 $C\tau^{-3-k}$，其中 $k=1,2$。其它跨腿一端为固定光滑磁窗，均有界。居中减项同理。奇数总磁阶给零。有接触质量时，先将 $w,P$ 用正窗磨光，两个未用 $P$—$w$ 边的配对仍有相同的绝对界；极限余项是有界密度。这避免对奇异磁点的逐构形乘法。固定 $w$ 的核可由整体平移及对 $w$ 的分布测试取得，外普通窗在平移中光滑。

## 全频带求和及反号荷

与 $\psi_r(x-w)=r^{-3}\psi((x-w)/r)$ 配对，$\psi$ 为固定三维紧支光滑窗。把 $\Delta_h=\varphi_{h/2}-\varphi_h$ 移到测试上。若 $h\ge r$，$k=0,1$ 阶导数的 $L^1$ 范数至多 $C h^{-k}$，附加权 $|x-w|^{-1}$ 的积分至多 $C h^{-k-1}$。若 $h<r$，相应两界为 $C r^{-k}(h/r)^2$ 与 $C r^{-k-1}(h/r)^2$。后者用零常数与零一阶矩、Taylor 余项及直径 $O_\psi(r)$ 的支撑；低频界直接缩放卷积核。这些界对紧测试族一致。

于是 (5) 两余项乘 $r^2$ 的总误差，对 $r\le h_0$ 至多 $C(r^{1-4/12}+r^{2-5/12})$，与时间次序无关。对 $r/h_0$ 为任意固定正比亦得同阶上界。将 $d_{l,h},\partial_i d_{l,h}$ 换成 $\partial_l m,\partial_{il}m$ 的误差用 (3) 第一界和上段带权估计，几何级数给 $O_F(r^{1/12})$。剩余项的共同锚滤波严格相消到 $1-\varphi_{h_0}*$。故主项为
$$
 (1-\varphi_{h_0}*)\big(\partial_i[Q_\epsilon(\cdot-w)\partial_l m]
                         -Q_\epsilon(\cdot-w)\partial_{il}m\big).
$$
在距 $w$ 为 $O_\psi(r+h_0)$ 的区域，按 (3) 第二界把 $Q_\epsilon$ 改为 $G$ 的代价在缩放测试上为 $O_F((1+\epsilon^{-3})(r+r^2/\max(r,h_0)))$。冻结 $\partial_l m$ 为 $d_l(w)$ 的相应代价为 $O_F(r)$，由 $|\nabla G(u)|\le C|u|^{-2}$ 及一阶 Taylor 界得。于是对固定比值即得 (1)。$r\le h_0$ 时，低通的 Coulomb 导数至多 $C h_0^{-2}$，在内壳结论的总误差为 $O_{F,\psi}(r^{1/12}+(r/h_0)^2)$。取散度用 $\Delta G=-\delta_0$ 给 (2)。在 $h_0/r\to0$ 时直接用 $h\le h_0<r$ 的测试界与 (5)：主项至多 $C(h_0/r)^2(1+r)$，两余项至多 $C r^{1-4/12}(h_0/r)^{2-4/12}+C r^{2-5/12}(h_0/r)^{2-5/12}$，这里 $r$ 有界。这给外壳结论。固定的一般光滑锚窗也可用同一高频界；选择一根磁腿为 $w$ 后对其普通窗积分，就得到所有固定磁阶的弱零极限。

原格实现只用原态的混合矩收敛。固定有限档和调节参数，先把 $A_\epsilon$ 作紧支正磨光；此时 (4) 的每项是平移的两个普通磁窗的积，用原方差归一化和原居中，锚作三维格点求和。取极限用[固定磁阶矩收敛与共同测试界](../input/foundation.md)，也适用于总体平移及光滑非乘积测试的有限和逼近。去磨光时将其移到锚及第二腿光滑窗上，等价于在联合测试中以光滑核逼近测度卷积；对带 $w$ 的读数先以普通源处理，再取锚相对 $w$ 的测试。固定阶段中，亦可把内外两磁槽的共同平移用原格站点作平均，原平移不变性把单根固定到一格点的锚定分布等同于共同平移后的体窗平均（权的积分为一）。以上频带尾的可和界对固定光滑测试球一致；按有限档、磨光、原格距缓慢对角即可同时实现各普通测试及任一预定的内、过渡、外尺度序列，不假定未知的原格收敛速率。全程没有删除同时间的格点对。所计算的正反两项在同一候选中同时出现：单独保住源附近的 Coulomb 型张量及三项平移归一，仍允许其在更外面一个趋零的尺度被完全抵消。
