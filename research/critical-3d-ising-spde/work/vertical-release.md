# 撤去全部竖键后，两份原 Langevin 仍保留的远窗信号

2026-11-30，作者推导。假设在本单元的严格二点记录上，单层方差归一磁化的缺口 \(d=D_R\to0\)。在共同磁化刚越过双层临界耦合的更宽区间中，本文构造一个制备实验。全部竖键撤去以后，两层各自按原零场最近邻 Langevin 生成元独立演化。以趋一概率，两份初态的协同信号在一枚固定宏观窗中贯穿一段发散的真实时间。初态的相关性及它的指数代价在证明中保留。[竖键与原扩散的定义](vertical-response.md) · [临界窗内的两种近侧耦合](interface-transport.md) · [临界窗及其局部谱估计](saturation-pressure.md)

## 越过临界耦合的平衡分离

沿用 \(a_i,F_i=(Ga)_i,w_i=a_i/F_i,\ Y=\sum_i a_i\sigma_i,\ \mu Y^2=1\)，\(\pi_i=a_iF_i\)，以及 \(T=W^{1/2}GW^{1/2}\) 的单位 Perron 向量 \(u_i=\sqrt{\pi_i}\)。在探针的正支撑中固定两枚具有正距离的宏观窗口 \(A,B\)，要求各自的 \(\pi\) 质量至少为 \(\pi_*>0\)。这在严格记录的正平台小窗内一致成立。它们不必覆盖全源。记
\[
      O_D=\sum_{i\in D} w_i\sigma_i^1\sigma_i^2,\qquad
      J_R=\chi_R^2/R^3,\qquad s=\delta/\sqrt d.
\]
取 \(\sqrt d\ll\delta\le\delta_0\)，其中 \(\delta_0>0\) 是足够小的固定常数。全开态在原探针支撑上施竖键 \((1+\delta)w_i\)。减弱态只在 \(A\) 内把这个系数减少 \(L\delta\)，其余完全相同。常数 \(L\) 足够大，再取 \(\delta_0\) 足够小，使所有竖键非负。以下常数可依赖两窗、原形状与记录包络。

在任一被测窗 \(D=A,B\)，全开和减弱态分别满足
\[
 \mathbb P_{\rm on}(O_D<c_2\delta/d)\le C e^{-c s^2},\qquad
 \mathbb P_{\rm low}(O_D>c_1\delta/d)\le C e^{-c s^2},\qquad
                                  0<c_1<c_2 .                         \tag{1}
\]
这里特别可以测量开关时没有改动的远窗 \(B\)。证明所需的全开配分函数满足
\[
             Z_{\rm on}\ge c\,\delta^{-1/2}\exp(c\delta^2/d).          \tag{2}
\]
令 \(\gamma=1+\delta\)。它至少是两份独立原磁化的 \(P(\gamma)=\mathbb E e^{\gamma Y_1Y_2}\)，由竖键张量矩的正交投影得到。为保留 (2) 的前因子，取 \(\ell^2(\mathbb N_0)\) 中向量 \(v_n=\gamma^{n/2}\mathbb E Y^n/\sqrt{n!}\) 及 \(e_{h,n}=\exp[-h^2/(2\gamma)](h/\sqrt\gamma)^n/\sqrt{n!}\)。内积核 \(\langle e_h,e_k\rangle=\exp[-(h-k)^2/(2\gamma)]\) 的卷积算子范数至多 \(\sqrt{2\pi\gamma}\)，从而
\[
   P(\gamma)=\|v\|^2\ge(2\pi\gamma)^{-1/2}
            \int_{\mathbb R}\exp[(1-\gamma^{-1})h^2-2\Delta(h)]\,dh ,
       \quad \Delta(h)=h^2/2-\log\mu e^{hY}.
\]
从紧区间截断 \(h\) 后放大即可证明此 Hilbert 空间估计。Lee–Yang 界 \(\Delta(h)\le d h^4/24\) 适用于所有实 \(h\)。在 \(h_*^2=6\delta/(\gamma d)\) 附近、宽度 \(c/\sqrt\delta\) 内，二次减四次的指数至少为 \(3\delta^2/(\gamma^2d)-C\)。这里仅需 \(\delta\ge\sqrt d\)。这给出 (2)。[单层压力包络](sparse-tilt.md)

把一枚具有正 \(\pi\) 质量的窗 \(D\) 减弱 \(L\delta\) 后，正的高斯比较矩阵可用
\[
               (1+\delta)T-L\delta T^{1/2}\mathbf1_D T^{1/2}
\]
的谱来计算；这与非对称乘积在物理坐标的写法有相同非零特征值。\(T\) 的 Perron 值一有固定谱隙。沿 \(u\) 的对角扰动为 \(\delta(1-L\pi(D))\)。分解试探向量到 \(u,u^\perp\)，对交叉项用原谱隙吸收，即得最大特征值至多 \(1+\delta(1-L\pi(D))+C_L\delta^2\)。选择 \(L>3/\pi_*\)，最大值至多 \(1-c\delta\)，其余仍在 \(1-c'\) 以内，且平方迹有界。即使再把某一窗的竖键增加 \(c''\delta\)，取 \(c''\) 充分小，该结论仍成立。由于实际耦合均非负，独立两份原自旋的逐项 Wick 上界给这些配分函数至多 \(C\delta^{-1/2}\)。减弱态的配分函数又至少 \(c\delta^{-1/2}\)，因为它支配全源系数 \(1-(L-1)\delta\) 的正耦合，而该齐次配分函数有[秩一投影下界 (1)–(3)](vertical-response.md)。

对全开态，计算 \(\mathbb E_{\rm on}e^{-L\delta O_D}\)，用 (2) 除上述单窗减弱后的上界，得至多 \(Ce^{-cs^2}\)。对减弱态，\(\mathbb E_{\rm low}e^{c''\delta O_D}\le C\)。两次 Markov 不等式给 (1)，先选 \(c_2\) 足够小，再选 \(c_1\)。前因子已消去，式 (1) 因而允许 \(s\to\infty\) 任意慢。

## 同一个原噪声坐标上的两种制备

采用[不添加竖边高斯行的原格点提升](vertical-response.md)。坐标始终只是两份原单层的格点行及普通边行。每点的 \(m_i^k(z)=\tanh(\ell_i\cdot z_k)\)。对任何被测窗，固定现场读数
\[
                    B_D(z)=\sum_{i\in D}w_i m_i^1(z)m_i^2(z).
\]
各耦合都测量同一个函数。给定 \(z\)，竖键强度 \(v_i^{\rm phys}=\gamma_i w_i\) 下的自旋对在不同格点独立。其重叠条件均值为 \((m_i^1m_i^2+\tanh v_i^{\rm phys})/(1+\tanh(v_i^{\rm phys})m_i^1m_i^2)\)。因此 \(|B_D-\mathbb E[O_D\mid z]|\le C\sum_iw_i^2\le C/J_R\)。条件 Hoeffding 界说明 (1) 也适用于 \(B_D\)，常数之间可另留固定空隙。严格记录有 \(J_R\to\infty\)，所以条件高斯提升不会淹没 \(\delta/d\) 量级的门限。

写 \(\rho_{\boldsymbol\gamma}\) 为任一这些耦合的连续平衡态。与 \(\rho_0\) 相比，其密度乘上 \(\prod_i[1+\tanh(\gamma_i w_i)m_i^1m_i^2]\) 后归一。所有扩散使用同一加性噪声 \(\sqrt2I\)。因此对任意两个上述强度分布、以及固定的微观辅助系数，有点态界
\[
   \|\nabla B_D\|^2\le C/J_R,\qquad
   \|\nabla\log\rho_{\boldsymbol\gamma}-
               \nabla\log\rho_{\widetilde{\boldsymbol\gamma}}\|^2
    \le \frac{C}{J_R}
            \|\boldsymbol\gamma-\widetilde{\boldsymbol\gamma}\|_\infty^2 .
                                                                        \tag{3}
\]
用每点项的有界导数、\(\ell_i\) 组成的矩阵的统一算子界及 \(\sum w_i^2\le C/J_R\) 即得。对共用初态的路径，漂移变换的 Girsanov 似然 \(L_T\) 满足
\[
 \mathbb E_{\rm ref} L_T^2
        \le \exp\!\left[\frac C{J_R}\int_0^T
                  \|\boldsymbol\gamma(t)-\boldsymbol\gamma_{\rm ref}\|_\infty^2dt
                 \right].                                               \tag{4}
\]
取平方后的随机指数鞅，用 (3) 控制其补偿；该界也适用于有界、预定的时变耦合。

在参考平衡轨迹中，可逆扩散的正、反向鞅分解给
\[
 \mathbb P_{\rm ref}\!\left(\sup_{0\le t\le T}|B_D(z_t)-B_D(z_0)|>u\right)
                           \le C\exp[-cJ_Ru^2/T].                       \tag{5}
\]
这里对 \(B_D\) 的正反向鞅分别作最大指数不等式，(3) 逐路径控制二次变差。用 (5) 及 (1) 先控制参考过程从各自典型侧跨过两个门限之间的中点。再以 Cauchy–Schwarz 和 (4) 换到同一预定协议。在任何强度都与两端相距 \(O(\delta)\) 的协议中，从两种制备出发的轨迹，直到
\[
                       T=c\,J_R/d                                    \tag{6}
\]
分别停在远窗中点门限的两侧，例外概率至多 \(C e^{-c'\delta^2/d}\)。常数 \(c>0\) 取小以吸收换律成本。协议可在初始瞬间就把两种耦合置于相同中间值；整个读取时间内使用完全相同的局域生成元。

更直接地，两类初态在时刻零**同时撤去全部竖键**，随后运行相同的两份独立原单层零场 Langevin。此时 (4) 的强度差至多是固定常数。取
\[
                 T=c\,J_R\,\delta^2/d                                 \tag{7}
\]
即可得到同样的两侧结论及 \(Ce^{-c'\delta^2/d}\) 误差。因此在 (7) 上只观察原动力学的远侧读数 \(B_B\)，两种初态产生的记录总变差趋一。取固定的小 \(\delta>0\)，(6)、(7) 都为 \(J_R/d\) 量级，初态的误判概率指数为 \(1/d\)。若 \(\delta\downarrow0\) 而 \(\delta/\sqrt d\to\infty\)，远窗的可分幅度为 \(\delta/d\)，(7) 依然发散。以上路径估计在固定有限自由盒先推导；固定 \(R\) 后竖键及测量支撑有限，平衡概率可按题面先做自由盒穷竭，所有动态不等式的常数对充分大自由盒一致。两个原生成元独立演化，层间记忆来自制备时留下的物理相关。

要用 (7) 排除原题的高斯化，需要证明实际独立热浴或 Langevin 能够更早消除这个**指定制备**留在远窗的信号。它的平衡概率与路径似然已经计入。把制备态直接替换成两份独立原平衡态，所得的是另一项实验。
