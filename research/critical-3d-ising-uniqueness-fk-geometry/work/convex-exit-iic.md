# 任意凸区域的临界与趋临界退出条件

令 $d\ge3$，$\phi_j$ 是最近邻 $\mathbb Z^d$ 上零外场的自由 FK–Ising 律，$\beta_j\to\beta_c$。令 $V_j=C_j\cap\mathbb Z^d$，其中 $C_j$ 是开或闭凸集，$V_j^c$ 非空且 $\operatorname{dist}_\infty(0,V_j^c)\to\infty$。设 $A_j=\{C_\omega(0)\cap V_j^c\ne\varnothing\}$；这是原图根簇穿出所给区域的事件。对每个固定键窗 $K$，
$$
       \mathcal L_{\phi_j}(\omega_K\mid A_j)\longrightarrow\nu_K
                    \quad\text{于全变差},                                      \tag{1}
$$
$\nu$ 为 Panis 临界远点 IIC。形状、朝向、偏心程度可以随 $j$ 任意变化，允许无界区域。内顶点边界的命中也给同一极限。欧氏球和格立方盒均包括在内。在 $d=3$，可在 (1) 中保留任意趋远区的完整分划和根簇标记。证明只使用 $2^d$ 个坐标正交象限，无需对凸体的面或法向计数。

## 单调目标的换源与平移

对 $s\in\{-1,1\}^d$ 写 $O_s=\{u:s_i u_i\ge0\ \forall i\}$。先令非空目标 $U_j$ 趋远，且 $U_j+O_s\subseteq U_j$。记 $m_j(u)=\phi_j(u\leftrightarrow U_j)$。平移给 $m_j(u)\ge m_j(0)$ 对 $u\in O_s$ 成立，因为 $U_j-u\supseteq U_j$。在[首终端补偿换源](free-one-arm-iic.md)中将半格缓冲改为 $O_s$。对于 $H_i=O_s\cap(B_{r_i}\setminus B_l)$，由临界两点函数 $G$ 的各坐标反射对称，
$$
       a_i=\sum_{u\in H_i}G(u)\ge 2^{-d}\,[\chi(r_i)-\chi(l)] .
$$
故沿原证明选取的任意大倍增半径，对角二阶矩仍一致有界。非对角两项只用 $G(v-u)/G(v)\to1$、$G(v-u)\to0$ 及 $a_i\to\infty$，均允许该正交象限。删去先前终端簇的误差、补偿矩及局部换源误差按[移动温度的有限历史估计](near-critical-free-arm.md)趋于相应临界界，所需的单边比值在全部缓冲点成立。于是根点按命中 $U_j$ 的条件局部律趋于 $\nu$。同一论证适用于每个固定平移 $U_j-w$。

令 $T(U)=\{0\leftrightarrow U\}$，$t_j(U)=\phi_j(T(U))$。对于单位坐标向量 $e$，$b^\pm=\{0,\pm e\}$，开边两端的根簇相同，因而
$$
 t_j(U_j)\,\phi_j(b^+\text{ 开}\mid T(U_j))
 =t_j(U_j-e)\,\phi_j(b^-\text{ 开}\mid T(U_j-e)).
$$
两条件开概率均趋于同一正数 $\nu(b^+\text{ 开})$，由格点反射不变性及根有无限簇即得。故任意固定平移 $w$ 均有 $t_j(U_j-w)/t_j(U_j)\to1$，沿有限格路逐步使用上述等式即可。对于坐标单位步，$U_j-e$ 和 $U_j$ 嵌套；若 $w\in O_s$ 或 $-w\in O_s$，较大的平移也直接嵌套。在这些情形
$$
       \phi_j\big(T(U_j)\mathbin\triangle T(U_j-w)\big)
                                  =o(t_j(U_j)).                                \tag{2}
$$

## 全部支持方向的有限分组

设 $S_j=V_j^c$。令 $U_{j,s}=\{x:x+O_s\subseteq S_j\}$，其中 $x$ 遍历格点。各 $U_{j,s}$ 在 $O_s$ 方向单调，且
$$
                     S_j=\bigcup_s U_{j,s}.                                    \tag{3}
$$
事实上，对任何 $x\notin C_j$，凸集分离给一条线性不等式，其朝向 $x$ 的闭半空间包含 $x$ 且与 $C_j$ 不交。对闭凸集用点与凸集的严格分离；对开凸集用过 $x$ 的弱分离，开性保证所有内点在严格的另一侧。取法向各坐标的符号（零坐标任选），$x+O_s$ 全在这闭半空间中。于是凸体的所有外部点都被 (3) 收入。更一般，以下只需格点补集有 (3) 的表示。

对任一单位坐标步 $e$，(3) 给
$$
 \phi_j(T(S_j)\mathbin\triangle T(S_j-e))
 \le \sum_s \phi_j\big(T(U_{j,s})\mathbin\triangle T(U_{j,s}-e)\big)
 =o(t_j(S_j)).                                                                \tag{4}
$$
每个非空组用 (2)，且 $t_j(U_{j,s})\le t_j(S_j)$，共有固定的至多 $2^d$ 项。时而为空的组在非空子列使用同一证明。对固定平移后的 $S_j$ 同样成立，沿有限格路相乘即得 $t_j(S_j-w)/t_j(S_j)\to1$。现在对整个 $S_j$ 用[自由单臂的全格缓冲](free-one-arm-iic.md)，及[温度同时取极限的论证](near-critical-free-arm.md)，即得 (1)。

在三维，对任意 $N_j\to\infty$，以 $Z_j$ 记录 $B_{N_j}$ 外的物理键、所有远顶点在全图中的同簇分划，以及与零同簇的全部远顶点。则
$$
 d_{\rm TV}\!\left(\mathcal L_{\phi_j}(\omega_K,Z_j\mid A_j),\
             \nu_K\otimes\mathcal L_{\phi_j}(Z_j\mid A_j)\right)\longrightarrow0 .
$$
[首终端外部换流与绕开固定内盒](near-critical-free-arm.md)只用目标趋远、固定根平移比趋一和根簇的首终端标记，故用 (4) 后原证明直接适用。

## 固定厚度边界扰动

令 $h\ge0$ 为固定整数，$V^{-h}=\{x:x+B_h\subseteq V\}$，$V^{+h}=V+B_h$ 为格点侵蚀和膨胀。对 $s$ 也视为有符号对角格向量。由 (3)，
$$
 (V_j^{-h})^c=S_j+B_h=\bigcup_s (U_{j,s}-h s),\qquad
 \bigcup_s(U_{j,s}+h s)\subseteq (V_j^{+h})^c\subseteq S_j .
$$
第一式用 $U_{j,s}+B_h=U_{j,s}-hs$；第二式用 $x+hs+B_h\subseteq x+O_s$。在每个组中，两个平移的目标和原目标依次嵌套。由 (2) 对至多 $2^d$ 组求和得
$$
 t_j((V_j^{-h})^c)-t_j((V_j^{+h})^c)=o(t_j(S_j)).                            \tag{5}
$$
于是任取格区域 $V'_j$ 满足 $V_j^{-h}\subseteq V'_j\subseteq V_j^{+h}$，退出 $V'_j$ 与退出 $V_j$ 两个事件的对称差概率为 $o(\phi_j(A_j))$。在**整个物理配置空间**上，两种条件律的全变差距离趋零，故 (1) 及其三维标记版本同样成立。这容许边缘处的非凸凹凸和格点取整误差。

具体地，按最近邻图定义的内顶点边界是 $\partial_{\rm in}V=\{x\in V:\exists\, y\sim x,\ y\notin V\}$。从深处的原点命中它等价于退出 $V\setminus\partial_{\rm in}V$，而 $V^{-1}\subseteq V\setminus\partial_{\rm in}V\subseteq V$，故由 (5) 得所述内边界结论。对任一固定范数的半径 $R$ 球，半径加减常数的格球均在某个固定厚度边层内；这也给对应退出概率在全部半径上的固定半径增量比趋一。
