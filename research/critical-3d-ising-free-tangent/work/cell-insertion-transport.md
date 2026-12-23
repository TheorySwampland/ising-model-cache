# 两处真空扣除后每胞可只留一个磁对

取[两个分离区域的正块插入](neutral-block-pressure.md)及[分隔面后的逐胞积分](positive-cell-integration.md)。每一枚内部块体积 $n=r^3$，记 $X_C=S_C/\sqrt{n\chi_R}$，$m$ 为两处合计的块数，与 $(R/r)^3$ 可比，$\delta=\chi_{c_1r}/\chi_R$。每处的块源强为 $s,t\in[0,t_0]$，$t_0$ 固定且充分小。记
$$
 Z(s,t)=\mathbb E\prod_C e^{t_C X_C^2},\quad
 Z_1(s,t)=\mathbb E\prod_C(1+t_C X_C^2),\quad
 \mathcal L_Z(s,t)=\log Z(s,t)-\log Z(s,0)-\log Z(0,t).
$$
$Z(0,0)=Z_1(0,0)=1$。在 $\delta\to0$、$m\delta^2\le M<\infty$ 的共同尺度列上有
$$
     |\mathcal L_{Z_1}-\mathcal L_Z|
          \le C_M\big[(m\delta^3)^{1/2}+m\delta^3+st(s+t)\delta\big]
                 \longrightarrow0 .                                \tag{1}
$$
本式只对连通压力要求误差趋零。单个区域被截去的配分函数份额可以有正常数。结论在原模型的边际分支也有可选记录，无需假定临界指数存在。

## 两条跨腿控制四次插入的涨落

以下所有热矩先在原自由图加入真实正二次倾斜，随后取该律中的值。令 $C_{CD}=\langle X_C X_D\rangle$。零场磁矩和配对上盖及已证 Riccati 比较给 $C_{CC}\le C\delta$、$\|C\|_{2\to2}\le C$。后者也可逐项用原块矩阵的正 resolvent 上盖后再取行和，因为每行不超过常数。若 $C,D$ 分属两个宏观区域，另有 $C_{CD}\le C/m$。证明是在块 resolvent 的长度 $k+1$ 链选一枚跨区腿，原未扰动跨区矩阵元至多 $C r^3/R^3$，由宏观分离点的 MMS 上盖得出。对这条腿两端的链分别从外往内以行和或列和控制，费用至多 $C(k+1)(C't_0)^k/m$，求和即得。相同的估计适用于任一子组的非负二次倾斜。[原格 Riccati 与 Wick 读数](positive-cell-integration.md)

对两个不交块与固定正整数 $k,l$ 有
$$
 0\le\operatorname{Cov}(X_C^{2k},X_D^{2l})
 \le C_{k,l}\, C_{CD}^2 C_{CC}^{k-1} C_{DD}^{l-1}.                \tag{2}
$$
证明先取两个正磁源中的确定单项式。在总源加零源的真双电流中，截断协方差只保留存在一个分量各含奇数个左右源的事件。选第一个跨左右的相连对并用并集界换源，产生一条跨腿 $G(x,y)$ 和去掉两槽的磁矩上界。余下两组标号各有奇数，完全 Wick 配对仍至少包含一条跨腿。独立求和所有非负系数后，各配对里的其它两条跨腿可用 $C_{CD}^2\le C_{CC}C_{DD}$ 支付。重复格点可先按奇偶去除，在 Wick 上盖中把被去掉的同点槽配回，$G(x,x)=1$。当 $C=D,k=l=2$ 时同阶上界直接用八阶矩。特别地，$l=1$ 时也可在两枚 $D$ 槽上逐个应用有锚配对上盖，得到常数 $(2k)(2k-1)(2k-3)!!$，其中 $(-1)!!=1$。[双电流跨腿界 (8)](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit/work/local-vector-contact.md) · [有锚的磁对响应 (19)](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit/work/source-bond-defect.md)

令 $P=\frac12\sum_C t_C^2 X_C^4$，在实际倾斜律中，
$$
 \operatorname{Var} P\le C\delta^2\sum_{CD}C_{CD}^2
     \le C\delta^2\|C\|_{2\to2}\operatorname{tr}C
     \le Cm\delta^3 .                                               \tag{3}
$$
这里用的是跨块热涨落，单用逐块绝对期望求和会付 $m\delta^2$。写
$$
 F=\sum_C [t_C X_C^2-\log(1+t_C X_C^2)]\ge0 .
$$
逐项有 $0\le P-F\le\frac13\sum_C t_C^3 X_C^6$，故 $\mathbb E|F-P|\le C m\delta^3$。又 $\mathbb E F\le C m\delta^2\le C M$。由 (3)、$e^{-x}$ 在非负半轴的 Lipschitz 常数一及 Jensen，
$$
 \left|\log(Z_1/Z)+\mathbb E P\right|
    \le C_M\big[(m\delta^3)^{1/2}+m\delta^3\big] .                 \tag{4}
$$
该式在双区域和两个单区域的**各自真实二次倾斜律**下分别使用，未在截断后的非对 Gibbs 律中应用铁磁不等式。

还要比较 (4) 中留下的三个真空常数。在第一处固定 $s$，将第二处的源从零变为 $t$。则第一处的 $\mathbb E P$ 的变化为
$$
  \frac{s^2}{2}\int_0^t\sum_{C\in D_1,D\in D_2}
             \operatorname{Cov}_{s,v}(X_C^4,X_D^2)\,dv
       \le C s^2 t\delta ,
$$
用了 (2) 及 $\sum_{C\in D_1,D\in D_2} C_{CD}^2\le C$。另一处交换 $s,t$。因此这三个真空常数在连通压力中消去，误差为 (1) 所列量。

## 与全高斯反设同步选择尺度

设 $\rho_j=2^{-j}$、$j\ge3$，取 $a_j=3/2-1/j$。原二点已给 $\limsup_{n\to\infty} n^{-1}\log_2\chi_{2^n}\ge3/2$。对每个 $j$ 任选足够迟的二幂历史最大点 $S$，最大化截至 $S$ 的 $\chi_S/S^{a_j}$；这种记录任意晚。取 $R_j=S/2$，$r_j=\rho_jR_j$。历史记录性质、单调性和固定倍率比较同时给
$$
 \chi_{2R_j}\ge 2^{a_j}\chi_{R_j},\qquad
 \delta_j\le C\rho_j^{a_j},\qquad
 m_j\delta_j^2\le C\rho_j^{2a_j-3}\le4C .
$$
因为 $1\le a_j\le3/2$，舍入与固定倍率的常数可统一。故 (1) 同样适用于 $p_*=3/2$。若全场切向皆高斯，则可为同一预定磁包络选择更迟的上述 $R_j$，同时使 $r_j\to\infty$、$d_{\Phi,R_j}\rho_j^{-6}\to0$。由[原双区比较 (1)–(2)](neutral-block-pressure.md)，在这些真尺度上对每个固定小 $s,t>0$，有
$$
       \liminf_j \mathcal L_{Z_1}(s,t)\ge cst .                      \tag{5}
$$
若采用仓内端点振幅无界的结果，也可直接使用指数 $3/2$ 的严格历史最大点；上述对角选择仅依赖已有的较弱指数下界。[已发表的临界二点输入](https://arxiv.org/html/2404.05700v2#S1) · [记录与实际磁腿幅度](shell-thermal-response.md)

在给定全部原分隔自旋 $\mathcal S$ 后，各单元内部条件独立。置 $b_C=\mathbb E[X_C^2\mid\mathcal S]$，则精确有 $Z_1=\mathbb E_{\mathcal S}\prod_C(1+t_C b_C)$。所以边际端点也可只需跟踪边界因子 $b_C$；不再需要在每胞状态中另外携带独立的四阶因子。该结论支付的是局部重复插入，分离区域内不同胞的一次插入仍有真正的长距离相关。

## 换成一枚可继续作铁磁运算的辅助自旋

每胞也可加入一枚独立等权根自旋 $\xi_C$，仅通过 $\sqrt{2t_C}\,\xi_C X_C$ 接到原块。积分根后因子为 $\cosh(\sqrt{2t_C}X_C)$。记该族的配分比为 $Z_{\rm bin}$。在所有尺度上，只要 $t_0$ 足够小、区域间距保持固定正宏观比例，就有
$$
             |\mathcal L_{Z_{\rm bin}}-\mathcal L_Z|
                       \le Cst(s+t)\delta .                          \tag{6}
$$
这里不要求 $m\delta^2$ 有界。与一次截断相比，原自旋和这些新根在每次替换中仍是通常的二体零场铁磁图。

给一枚新的根加权向量 $h\ge0$。条件于其符号，旧系统处于 $\pm h$ 场。翻号对称、DSS 和 GHS 给旧站的新二点逐项至多 $C+(Ch)(Ch)^{\mathsf T}$；其中 $m_i(h)\le(Ch)_i$ 沿正场积分得到。于是每个正的根步也受加入协方差方向 $hh^{\mathsf T}$ 的 Gaussian Riccati 步上盖：正 resolvent 展开的首两项就是 $C+(Ch)(Ch)^{\mathsf T}$。逐个按实际次序复合；完整 Gaussian 的新协方差在合并所有秩一正增量后有确定值，各中间步处处可逆且行和有界。故任意子组为真根、其余为原正平方时，三项上盖 $C_{CC}\le C\delta,\ \sum_D C_{CD}\le C,\ C_{CD}\le C/m$（跨两区域）仍成立。每项校准都在原物理磁胞上。[任意实场的零场二点上盖](https://arxiv.org/html/2107.09243v3#S1)

逐胞替换。保留两边其它已经选定的实际因子，在基态中将当前胞 $C$ 略去。一次对数配分差用 $\ell_C=\log E e^{vX_C^2}-\log E\cosh(\sqrt{2v}X_C)$ 表示，$v=t_C$。若远区从零逐步打开，分两种情形计算该差的变化。远区全为普通正平方时，对每个 $X_D^2$，任一局部函数的期望导数是与它的协方差。远区全为根时按同一 $u$ 取根强 $\sqrt{2u}$，导数插入 $\xi_D X_D/\sqrt{2u}$。新根的磁腿满足
$$
 0\le\langle X_C\xi_D\rangle
     =m_{X_C}(\sqrt{2u}\,X_D)
     \le\sqrt{2u}\,\langle X_C X_D\rangle_{\text{去掉该根}},
$$
故第二情形在 (2) 的两枚远槽上仍付 $C/m^2$，$u\downarrow0$ 无奇性。先替换整处一，再替换整处二，恰只遇这两种远区。

具体地，对任一远插入 $O_D$（已包括上述根导数的系数），上述锚定证明给
$$
 |\operatorname{Cov}(X_C^{2k},O_D)|
 \le (2k)(2k-1)(2k-3)!!\,(C\delta)^{k-1}C/m^2 .
$$
把 $e^{v X_C^2}$ 和 $\cosh(\sqrt{2v}X_C)$ 作正系数展开，常数和 $vX_C^2$ 系数相同。两分母均至少一，其差 $O(v^2\delta^2)$，由磁 Wick 上盖可对所有 $k$ 求和。取远插入导数时，两级数从 $k\ge2$ 起的差至多 $C v^2\delta/m^2$；共用的一阶导数乘分母倒数之差至多 $C v^3\delta^2/m^2$。这里 $v\delta$ 有一致的小上界。故一次 $\ell_C$ 的远端变化至多 $C v^2\delta$ 乘远区强度再除以 $m$。逐胞求和并对调区域即得 (6)。

该二态辅助层还有统一的小影响条件。将原格积分后，其根 $C$ 的条件对数几率之一半是原格磁对数配分函数在 $H\pm\sqrt{2t_C}X_C$ 的半差。把另一根 $D$ 的符号更改一次，混合矩形积分及 DSS 给该半差变化的绝对值至多 $4\sqrt{t_Ct_D}\langle X_CX_D\rangle_{0}$。条件伯努利律的总变差不超过上述量的一半。原格胞磁二点行和有界，故根边际的 Dobrushin 影响行和至多 $C t_0<1$，与体积、格距及固定符号背景无关。这个条件允许在稀疏根上继续做有符号背景下的条件更新。它控制的是已积分后的根边际；其低阶作用中经过原模型的两条跨区磁腿仍可给正常数连通压力，不能由该收缩本身推得 (5) 的反向估计。
