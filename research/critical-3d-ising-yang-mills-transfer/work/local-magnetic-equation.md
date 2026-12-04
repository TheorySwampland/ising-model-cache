# 真实局域磁方程在多个分离小胞中的响应

在三维临界最近邻 Ising 的无限体积自由态中，记 $u_r=\chi_r$、$h_r=u_r/r^3$、$J_r=u_r^2/r^3$，$D=-\kappa_4$。在逆协方差有正跳的原尺度上，每个小胞的条件磁化都有一份最佳线性预测读不到的方差，所有小胞的这些方差可以同时计数。在胞外指定四个远磁源时，删去每胞所得的四阶响应也可以沿同一真实删图链相加。只用该胞内两次磁损的乘积作下盖，其总量受胞的边界面积限制。

## 每个胞的最佳线性外部读数都少一份方差

取一个原尺度子列 $r\to\infty$，使按 $r^3u_r$ 归一的磁化有协方差切核 $C=F(-\Delta)$，$P=1/F$ 为非仿射完全 Bernstein 函数。余下的全高斯平方边际中，有这种真正的方差记录。选定对称开立方 $D_0$ 及在其内部的非负非零、镜面对称光滑测试 $f$。在放缩格 $r^{-1}\mathbb Z^3$ 中放置 $N$ 枚 $D_0$ 的平移，中心为 $Kj$、$j\in A\subset\mathbb Z^3$、$|A|=N$，其中 $K$ 是一个固定大整数。记 $S$ 为全部立方的格点补，$F_j$ 为相应平移测试的原磁化，单位是 $(r^3u_r)^{-1/2}\sum_x$。一些常数 $K,c,C>0$ 及该子列的全部充分大 $r$，对于**任意**有限 $A$ 和实数 $a_j$ 均给出
$$
 c\sum_{j\in A}a_j^2\ \le\
 E\left|\sum_{j\in A}a_j\big(E[F_j\mid\sigma_S]-\Pi_S F_j\big)\right|^2
 \ \le\ C\sum_{j\in A}a_j^2 .                                      \tag{1}
$$
$\Pi_S$ 是投到所有微观 $S$ 自旋的闭线性张成。两侧都允许 $A$ 随 $r$ 任意增长。原 Gibbs 条件律只通过每个空腔的一层外邻点看见 $S$。故给定 $S$ 后各腔独立，单腔的 $s_r=E\operatorname{Var}(F_j\mid\sigma_S)$ 与其余空腔的设置无关。写 $G^{\rm lin}_{S,ij}=E[(F_i-\Pi_SF_i)(F_j-\Pi_SF_j)]$，则 (1) 中间的矩阵精确是 $G_S^{\rm lin}-s_r I$。这一步已经去掉可由别的胞重复使用的同一项条件噪声。[原格分域条件与全微观线性预测](../../critical-3d-ising-lorentzian/work/microscopic-shell-prediction.md)

先给 $s_r$ 一个与单腔线性剩余严格隔开的上盖。另取一对距反射平面有正距离、互为镜像的同形立方，只作这一对的计算；它们的间距先固定，与 (1) 最后的 $K$ 分开选。以 $H_0$ 记连续 $P(-\Delta)$ 在单腔的 Dirichlet 算子，$g_1=\langle f,H_0^{-1}f\rangle$。把镜侧的腔反射回来，在两腔并内的 Dirichlet 算子为
$$
 \begin{pmatrix} H_0&-T\\-T&H_0\end{pmatrix},\qquad
 T(x,y)=J(x-\theta y),\qquad
 g_-=\langle f,(H_0+T)^{-1}f\rangle < g_1 .                         \tag{2}
$$
其中 $J(z)=\int m e^{-\sqrt m |z|}(4\pi |z|)^{-1}\,\kappa(dm)$，$\kappa$ 是 $P$ 的非零内部表示测度。跨面的 Yukawa 核在切向 Fourier 变量中为 $e^{-\omega x_3}e^{-\omega y_3}/(2\omega)$，$\omega=(|k_\parallel|^2+m)^{1/2}$，故 $T\succeq0$。又 $J>0$ 在两腔差集上一致，$H_0^{-1}f$ 非负非零，遂有 $\langle H_0^{-1}f,T H_0^{-1}f\rangle>0$。预解恒等式给 (2) 的严格不等式。有限腔上的逆有界，例如 $P(|k|^2)$ 在 $|k|\ge\epsilon$ 有正下界，腔内支撑使 $|k|<\epsilon$ 的 $L^2$ 份额至多为 $C|D_0|\epsilon^3$。[从属逆核及分离两球的一次正跳 (3)–(5)](../../critical-3d-ising-lorentzian/work/positive-shell-jump.md)

在原格给出固定大盒扣除这两腔后的全部自旋。反对称读数 $F_1-F_2$ 的未释方差为 $2s_r$，故不超过同一区域的最佳线性剩余。对这个固定有界区域，全格点线性预测收敛到同协方差参考中的线性预测。所需的系数紧性只用原归一谱的多项式下盖；极限系数支撑于该区域闭包，按两腔与外盒的 Lipschitz 边界分片内移、磨光即可由内部测试逼近。最后将大盒耗尽，线性投影递增到两腔外的全部观测，其反对称剩余恰为 $2g_-$。这里先固定外盒再取原格极限。因此
$$
                    \limsup_r s_r\le g_-<g_1 .                      \tag{3}
$$
连续条件方差的另一写法是对支撑在两腔内的磁势 $v$ 取 $2\langle f_1-f_2,v\rangle-\langle v,P(-\Delta)v\rangle$ 的上确界。有限能量且支撑在闭腔的磁势可先分开两腔，再将单腔向内作微小伸缩、磨光。$1+P(|k|^2)$ 至多二次增长且是温和 Fourier 权，伸缩的相邻尺度比有一致上盖，这些操作在该范数中收敛。支撑有界时用前面的低频吸收即可先恢复 $L^2$ 范数。故这份变分恰用 (2) 的算子。[紧域的原格线性系数极限 (2)–(4)](../../critical-3d-ising-lorentzian/work/microscopic-shell-prediction.md) · [固定区域的支撑逼近](../../critical-3d-ising-lorentzian/work/positive-shell-jump.md#常数与格点回归)

现在只用一个**实的单腔试样**将 (3) 复制到任意多个胞。选 $v\in C_c^\infty(D_0)$，使 $2\langle f,v\rangle-\langle v,P(-\Delta)v\rangle>g_1-\epsilon$，其中 $8\epsilon<g_1-g_-$。对于不同平移，$\langle v_i,P(-\Delta)v_j\rangle=-\iint v_i(x)J(x-y)v_j(y)\,dx\,dy$。径向递减的 $J$ 离开原点可积，这是 Lévy 测度在 $|x|>1$ 的有限性。对 $K\mathbb Z^3$ 用球壳体积比较，取足够大而固定的 $K$ 后，异胞的绝对行和至多 $\epsilon$。故连续的全部平移能量矩阵上盖为 $(\langle v,P(-\Delta)v\rangle+\epsilon) I$。

这个上盖可一致传回全部原格平移。记 $\rho_r(k)=\widehat G(k/r)/u_r$，$k\in[-\pi r,\pi r]^3$，$Q_r=1/\rho_r$。原格上 $Q_r(k)\le C\prod_i(1+k_i^2)$，在各坐标面以外的紧集，$Q_r(k)\to P(|k|^2)$ 局部一致。$Q_r$ 在每个 $|k_i|$ 单调增加，向外补上小坐标并用 $P$ 在零处的连续性，于每个紧集遂有 $Q_r(k)\le P(|k|^2)+o(1)$。在平移格的对偶基本胞中，将 $|\widehat v_r(k)|^2 Q_r(k)$ 对 $2\pi\mathbb Z^3/K$ 的平移求和；$\widehat v_r(k)=r^{-3}\sum_x v(x/r)e^{-ikx/r}$ 在格频区任意阶一致衰减，紧频上一致趋到 $\widehat v$。故该周期化乘子的上界也以 $o(1)$ 精度传回，所有有限平移系数共用。用 $\sum a_j v_j$ 作原格受支撑变分的试样，
$$
 a^*G^{\rm lin}_Sa\ \ge\
 2\big\langle\sum a_j f_j,\sum a_j v_j\big\rangle_{\rm grid}
      -\big\|\sum a_j v_j\big\|_{Q_r}^2
 \ \ge\ (g_1-3\epsilon)\sum a_j^2 .                                \tag{4}
$$
第一项因支撑分离严格对角。第一步在格上亦可直接用 Cauchy–Schwarz，将真实磁系数 $\sum a_j f_j$ 减去任意 $S$ 支撑的线性预测，再用 $v_j$ 与这些预测在空间配对为零。此法只须单腔的固定试样，无须无限强势估计一致于胞数。结合 (3) 得 (1) 的下盖。

上盖可以在相同原格直接给出。取每轴一个长度 $m_r\asymp Kr/3$ 的整数平移，令 $Y_j=\prod_{d=1}^3(I-\tau_{m_r e_d})F_j$。除 $F_j$ 外的七个磁窗全在 $S$，所以 $G^{\rm lin}_S\preceq\operatorname{Gram}(Y_j)$。$\rho_r$ 的每单位动量立方体质量一致有界，且按每轴绝对坐标单调递减，因而 $\rho_r(k)\le C\prod_d\min(1,|k_d|)^{-1}$。三次平移差平方分别消去三个坐标面的奇性。以光滑 $f$ 的格 Fourier 衰减再做同一周期化，Gram 的谱上界仅依赖 $K,f$，证毕。[原谱单调性、全格点逆谱上盖与单位动量盒质量 (2)](../../critical-3d-ising-lorentzian/work/microscopic-shell-prediction.md#放缩后格点逆谱的一致上界)

特别可把这些胞放进目标宏观立方。若所有原场切向高斯，$B_r\to\infty$、$J_r/B_r\to0$，而 $J_s$ 在三维无界。因此 $\max_{s\le r}J_s=o(B_r)$，先舍去有限前段，再对其余全部 $s\le r$ 用 $J_s=o(B_s)$ 即得。在 (1) 的每个真 $r$ 取首个 $J_R\ge B_r$ 的二幂 $R$。$J$ 的一步增幅有统一上界，所以
$$
 R/r\longrightarrow\infty,\qquad B_r\le J_R\le C B_r,
 \qquad N\asymp (R/r)^3 .                                            \tag{5}
$$
这些 $R$ 为二幂前缀创高。取位于 $Q_R$ 内的平移，(1) 便在所需尺度对准确给出 $N$ 份读数。对四个固定外部宽窗，仍需证明这些读数可以通过其原磁四点测出。举例说，把胞磁化按总磁化单位相加，(1) 付得的平方下界量级只是 $Nu_r r^3/(u_R R^3)\asymp u_r/u_R$。每个余项还严格垂直于任何支撑在 $S$ 的线性磁化。[原尺度的反泡下界](bubble-four-point-bound.md) · [三维振幅的无界纪录 (5)](adaptive-bubble-doubling.md) · [目标芯的供给](interior-cell-contact.md)

固定三枚支撑在 \(S\) 中、相互分离的远磁窗 \(X_1,X_2,X_3\)，令 \(W=X_1X_2X_3-\sum_{\{a,b\}}E[X_a X_b]X_c\)。记 \(M_i=E[F_i\mid\sigma_S]-\Pi_SF_i\)。(1) 的上盖及原格条件期望给
$$
 \sum_i\left|D(F_i,X_1,X_2,X_3)-D(\Pi_S F_i,X_1,X_2,X_3)\right|^2
     =\sum_i|E[M_iW]|^2\le C E[W^2].                                \tag{5a}
$$
若只有 \(m\) 份这样的真实外窗三次读数，在所有线性骨架磁化之后再将它们加入线性投影，全部 \(M_i\) 的未释方差之和至少为 \(c(N-m)\)。确实由这 \(m\) 份读数新增的 Gram 矩阵秩至多 \(m\)，在其核上仍有 (1) 的下盖。这限定了固定三次读数能辨认的方向数，并未上盖一个读数对所有胞磁化的相干和。

## 四远端的删孔响应

取有限自由图 $H$，四个非负线性磁源 $X_i$ 两两分离，亦均避开被删的站。写 $C_{ij}=E X_iX_j$。在 $x$ 的真实局部场 $t_x=\sum_{y\sim x}J_{xy}\sigma_y$ 下，令
$$
 Q_x=\cosh(t_x)(\sigma_x-\tanh t_x)^2,\qquad
 \frac{E_H(Q_x A)}{E_HQ_x}=E_{H-x}A
 \quad(A\text{ 只依赖 }x\text{ 外自旋}).                            \tag{6}
$$
给定邻点后，$E_x Q_x=1/\cosh t_x$，恰消去积掉中心自旋所得的 $\cosh t_x$。对任一整胞 $K$，亦可用只有边界键的正权 $Q_K=\exp(-\sum_{e\in\partial_E K}J_e\sigma_{e_1}\sigma_{e_2})$ 实现两侧解耦。在 $H$ 与 $H-K$ 的两点中取 $\bar C_{ij}=(C^H_{ij}+C^{H-K}_{ij})/2$。定义
$$
 W_K=\prod_{i=1}^4 X_i-\sum_{i<j}\bar C_{ij}X_kX_l,qquad
 \frac{\operatorname{Cov}_H(Q_K,W_K)}{E_H Q_K}
     =D_H(X_1,X_2,X_3,X_4)-D_{H-K}(X_1,X_2,X_3,X_4)\ge0 .          \tag{7}
$$
每个 $k,l$ 是对应余下两槽。对三种无序配对，各端二点的中点乘另一端删损之和恰为二点乘积差；实际四矩差留在左端。符号来自原铁磁负四阶的增键单调性。在任何逐孔顺序中用当前图重新取中点，(7) 可无重复相加，四枚远端始终在外。若只在左端作完整图的 Wick 扣减，每种配对另留下两个删损的乘积。[真实负四点的增键比较](free-box-transfer.md)

逐条真实键的删损有一份确定的二次下界。固定其他物理耦合，加一条键时所有期望都是无此键与终端有此键两律的同一个仿射混合，设混合坐标为 $p\in[0,1]$。这来自 $e^{J\sigma_x\sigma_y}=\cosh J(1+\tanh J\,\sigma_x\sigma_y)$ 及配分函数归一。令 $A=\sum_{ij|kl}\Delta C_{ij}\Delta C_{kl}$。则 $D(p)=(1-p)D(0)+pD(1)-p(1-p)A$。在零点的右导数非负，故沿该步
$$
                  \Delta D\ge\sum_{ij|kl}\Delta C_{ij}\Delta C_{kl}.
                                                                         \tag{8}
$$
右侧三项均非负，可将每孔边界的全部逐键价格收在 (7) 内。对于整孔，只由 (8) 加键通常得不到不同键上磁损的交叉项。[真实二元边混合](marginal-block-root.md)

即使能不打折地保留这些跨键乘积，其总量亦有上盖。取 $X_i$ 为四个固定光滑正宽源，单位均是 $(R^3u_R)^{-1/2}$。对任意单调的逐孔序列，以 $\Delta_j C_{ab}$ 记移除第 $j$ 个胞在当前图的整个两点损失。Lebowitz 给每条边 $(x,y)$ 的热导数上盖 $G(X_a,x)G(X_b,y)+G(X_a,y)G(X_b,x)$，各正磁势在原图至多 $C\sqrt{h_R}$。删域后只会变小，外窗两点本身一致有界。只去掉边界实键便可使各内胞与外窗解耦，从而
$$
 0\le\Delta_j C_{ab}\le C\min(1,h_R|\partial_E K_j|),\qquad
 \sum_j\sum_{ab|cd}\Delta_j C_{ab}\,\Delta_j C_{cd}
          \le C\min\big(1,h_R\max_j|\partial_E K_j|\big).            \tag{9}
$$
第二式只用同一条有序真实链上 $\sum_j\Delta_j C_{ab}\le C$。它逐历史成立，包括按先前已确定的删图选择下一孔。在平方边际 $h_R=R^{-3/2+o(1)}$，若各立方半宽 $r=o(h_R^{-1/2})$，整个二磁损乘积趋零，不随胞数增加。阈值为 $R^{3/4+o(1)}$。例如 $G(re_1)\asymp r^{-3/2}(\log r)^b$、$b>0$ 时，(5) 的芯满足 $\log r\asymp(\log R)^{2b/(2b+1)}$。这些胞的四端响应 (7) 若想累计出正常数，须使用其中的其余真四阶部分。固定 $R$ 后各有限删域可先作自由耗尽。[原临界真实行和](bubble-four-point-bound.md#从原临界格点到场子列)

同一估计可对全部内部站使用一条共同的连续空位钟。令内部的磁自旋为 \(S_x=(\sigma_{x,+}+\sigma_{x,-})/2\)，保持每条原横作用 \(J_{xy}S_xS_y\)，站内给竖键 \(-\tfrac12\log z_x\)、\(0\le z_x\le1\)。所有耦合均铁磁。积掉两种零自旋表示后，真正单站先验在 \(\pm1\) 各有权 \(1/2\)，在零有权 \(z_x\)。在其他剂量固定时，记 \(M=Z_{x\ {\rm 活}}/Z_{x\ {\rm 空}}=E_{x\ {\rm 空}}\cosh(\sum J_{xy}S_y)\in[1,\cosh(6\beta_c)]\)，活态率 \(\theta=M/(M+z_x)\)。四源均在这些站外；本步的两点和四矩都是活、空两条件律的仿射混合。两条件律可在同一铁磁图上分别认同站内自旋和删去站的横边来实现。用 (8) 前的二元混合式但只用 \(D_1\ge D_0\)，直接微分得
$$
 -\partial_{z_x}D\ \ge\
 \frac{M^2-z_x^2}{M}
       \sum_{ij|kl}(-\partial_{z_x}C_{ij})(-\partial_{z_x}C_{kl}).
                                                                    \tag{9a}
$$
各位点可在同一条非减实路径上积分。固定一个活站而切断其横键时，其两点损失仍受 \(C h_R\) 上盖，因为所有其他站内键认同后即为原硬模型，单条横边热导数用同一真实正磁势支付。于是 \(-\partial_{z_x} C_{ij}\le C h_R\)，而沿全路径的两点总损失不超过 \(C\)。(9a) 的全部配对乘积积分至多 \(C h_R\)，即使许多站同时操作也成立。路径中还有同一真实活、空分支之间的四阶差；该项未被这个上盖约束。[原空位模型与实删孔两点的关系](../../critical-3d-ising-spde/work/scalar-vacancy-flow.md)

## 局部三次磁坐标的尺度检验

令 $C$ 为上述从属磁协方差。局部三次磁场坐标在首阶产生的一个四槽形状是
$$
 \mathcal E_C(f_0,f_1,f_2,f_3)
       =\sum_a\int f_a(x)\prod_{b\ne a}(Cf_b)(x)\,dx .               \tag{10}
$$
对任何三个允许的空间阻尼势，取 $T_0=W_1+W_2+W_3$，$T_i=-W_i$，在共同稳定段中写 $P_a=(I-T_a C)^{-1}$、$h_a=C P_af_a$。非负 $f_a$ 给非负 $h_a$，放大模用正级数，阻尼模用正的被杀预解。由 $P_a f_a=f_a+T_a h_a$ 和 $\sum_aT_a=0$ 严格得到
$$
          \mathcal E_C(P_0 f_0,\ldots,P_3 f_3)
                     =\sum_a\int f_a\prod_{b\ne a}h_b\ \ge0 .       \tag{11}
$$
因此即使四个裸源完全分离，真实四字符符号与非局域跳跃也同时容许 (10) 这个形状。三个独立势即使空间上不均匀，传输中显式乘势的四项仍精确相消。[四个实际字符的允许势及首阶回传 (18)](marginal-replica-normalization.md#一枚放大磁源与三枚独立阻尼磁源) · [微观三次磁坐标](../../critical-3d-ising-lorentzian/work/gradient-cubic-self-energy.md#全部单点三次条件式)

原小胞给另一个独立检验。固定同形非负源定义每个 $d_r$，$0<\delta<3/2$。全高斯剩余边际给 $d_R/h_R=R^{3/2+o(1)}$，故 $R^{-\delta}d_R/h_R$ 有无界的二幂前缀新高。沿此列取 $r=eR$，$e$ 为任一固定二幂小数，用 $R$ 的空间和磁化单位测边长 $e$ 的同形胞 $f_e$。令 $C_R=G/h_R$，$R^{-3}\sum$ 为格积分，$D_R$ 用同一单位。Jensen 给 $\mathcal E_{C_R}(f_e^4)\ge4\langle f_e,C_R f_e\rangle^3/(\int f_e)^2$，而 $\langle f_e,C_R f_e\rangle/(\int f_e)^2\asymp h_r/h_R$。所以
$$
     \frac{D_R(f_e^4)/d_R}{\mathcal E_{C_R}(f_e^4)}
            \le C\frac{d_r}{d_R}\frac{h_R}{h_r}\le C e^\delta .     \tag{12}
$$
先固定 $e$ 取双核极限，再令 $e\downarrow0$，任何归一的原首阶极限 $U$ 都无法满足全正源上的 $U\ge c\mathcal E_C$、$c>0$。这也排除同一列上以正常数振幅出现且其余张量为正测度的这种场基项。(12) 没有排除带号分解内部的相消。在 $h_r\sim c r^{-3/2}\ell(r)$、$\ell$ 正慢变时，也可在真实四层首阶记录 (7) 上作此检验：固定 $e$ 后 $H_{eR}/H_R\to1$，该记录给 $d_{eR}/d_R\le e^{-\eta}(1+o(1))$，$0<\eta<3/2$，故右侧为 $O(e^{3/2-\eta})$。一般振荡情形中，(12) 的记录与四层首阶记录分别取得。[原尺度的双层记录及小胞检验 (7)–(11)](marginal-replica-normalization.md#在另一条真实记录上把两份误差付到四点的量级)

## 一枚真远磁端迫出两个三源胞之间的六阶累积量

在正则平方包络 \(G(ne_1)\asymp n^{-3/2}\ell(n)\)、\(\ell\) 正且慢变下，还能把真正磁四点带入逐胞累计。沿 (5) 选 \(N\asymp(R/r)^3\) 个距一枚固定正宏观磁窗 \(X\) 为 \(\asymp R\) 的小胞，\(X\) 按原宏观方差量级归一。每个胞内放三枚互相分离、互距及边长均为固定正比例 \(r\) 的正体源 \(Y_{ia}\)、\(a=1,2,3\)，按 \((r^3u_r)^{-1/2}\) 归一。三枚小立方指标即足够；也可固定光滑的正平台测试。记
$$
 W_i=\prod_{a=1}^3Y_{ia}
           -\sum_{\{a,b\}}E[Y_{ia}Y_{ib}]Y_{ic},\qquad
 S_{ij}=\kappa_6(Y_{i1},Y_{i2},Y_{i3},Y_{j1},Y_{j2},Y_{j3}).
$$
取第一枚小源作芯，把两枚距离 \(\asymp r\) 的分离小源与给定真远窗 \(X\) 作三个独立端。真三远端下盖给
$$
 -E[W_iX]=D(Y_{i1},Y_{i2},Y_{i3},X)
       \ge c d_r\sqrt{h_R/h_r}.                                      \tag{13}
$$
确实两条胞内归一磁腿为常数量级，跨宏距的一条为 \(\asymp\sqrt{h_R/h_r}\)。改变固定比例的芯或在光滑窗里留正平台，只需固定次平移覆盖与四槽 Hölder 来比较原 \(d_r\)。整个应用中四个磁源支撑两两分离。[真 Ising 的一胞三端 (2)](two-remote-magnetic-ends.md#保留三条实际远腿)

把 \(\sum_i W_i\) 与同一 \(X\) 作 Cauchy–Schwarz。对 \(E[W_i W_j]\) 作矩与累积量分拆，余下三种项为三条跨胞磁腿的永久积、九个跨胞二点各乘对侧四槽的 \(\kappa_4\)、以及 \(S_{ij}\)。中项逐项非正。各 \(Y\) 的归一二点至多 \(C_\epsilon(1+|i-j|)^{-3/2+\epsilon}\)，故三腿永久积的每行和一致有界。由六阶自身的正号及 (13) 得
$$
 \frac1N\sum_{i,j}S_{ij}
       \ge c d_r^2\frac{u_R}{u_r}-C,\qquad
 d_r^2\frac{u_R}{u_r}\ \ge\
 c\left(\frac Rr\right)^6\left(\frac {u_r}{u_R}\right)^3
       \longrightarrow\infty.                                      \tag{14}
$$
后式用原反泡下盖 \(d_r\ge cJ_r/B_r\)、(5) 和 Potter 界 \(u_R/u_r\le C_\epsilon(R/r)^{3/2+\epsilon}\)。这给出同一目标芯上必须存在的真六阶长程响应。

还可排除其中任意固定对数份额的近端。三源在胞 \(i\)、三源在胞 \(j\)，取其中各一源作有号增键六阶分拆的两个尖端。若其中的二点已跨胞，就以交叉磁腿支付；若二点为同胞，余下的四槽含三枚一侧与一枚对侧，以四阶的极小交叉配对给同一跨胞磁腿。其余归一二点均有界，故
$$
 0\le S_{ij}\le C_\epsilon (1+|i-j|)^{-3/2+\epsilon}.
$$
给定 \(0<\tau<1\)，先选足够小的固定 \(\epsilon>0\)，在 \(|i-j|\le(R/r)^{1-\tau}\) 求和后，每行至多 \(C_\epsilon(R/r)^{(1-\tau)(3/2+\epsilon)}\)。这比 (14) 的 \(\gtrsim_\epsilon(R/r)^{3/2-3\epsilon}\) 严格小一个幂，因此即使 (14) 左侧只保留间距大于 \(r(R/r)^{1-\tau}\) 的两胞，仍保有其发散下盖。这笔累积没有选择碰撞位置。[两尖端分属不同因子的正六阶上盖 (4)](two-remote-magnetic-ends.md#固定小剂量只付二阶误差)

式 (13) 是三枚小窗与一枚宏观窗的实际四点。(14) 是两组三个分离小窗的六点，按每个小胞计的空间和发散；每个固定宽宏观六阶仍可趋零。两枚三次读数各经一条磁腿相连，足以承担由 (13) 推出的平方量级。实际上 \(E[W_i X]=E[(\Pi_{\rm spin}W_i)X]\)，其中 \(\Pi_{\rm spin}\) 投到全体线性磁自旋。若用 (1) 中垂直于骨架的方向检测四个宏观外窗，须界定这一可由单磁腿传出的部分及真正的分离四阶余项。
