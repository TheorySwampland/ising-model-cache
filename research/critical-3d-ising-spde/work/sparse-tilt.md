# 稀疏子格对临界二次倾斜与四阶缺口的保留

2026-11-30，作者推导。固定[题面](../input/problem.md)的精确临界无限体积自由态 \(\mu\)。每个 \(L^3\) 胞只保留一个原自旋。对于显式增长的周期 \(L\)，下文比较完整的二次倾斜测度，允许两边分别用自己的零场方差归一化。在原场可能趋于高斯的子列上，稀疏线性探针以相对误差 \(o(1)\) 保留四阶缺口。由此得到可使用原零场条件律重构的稀疏观测实验。其剩余自旋仍取原模型的联合分布。

## 源、尺度与先前输入

设 \(a_x=\varphi(x/R)/\sqrt{V_R}\ge0\)，\(Y=\sum a_x\sigma_x\)，\(\mu(Y^2)=1\)，\(A=\sum a_x\)，\(S=\sum a_x^2\)，\(a_*=\max a_x\)。令 \(D=3-\mu(Y^4)>0\)、\(\epsilon=(D/3)^{1/4}\)，以及 \(q_R=m_+(A a_*)=o(1)\)。空间计数和本单元前一批估计给
\[
 V_R\asymp R^3\chi_R,\quad S\asymp \chi_R^{-1},\quad
 A\asymp R^{3/2}\chi_R^{-1/2},\quad
 \epsilon^{-2}\le 2Aq_R,\quad cR^{4/3}\le\chi_R\le CR^2 .          \tag{1}
\]
方差比较只需探针在一个小立方体上取正下界、紧支撑和 \(\chi_{CR}\asymp_C\chi_R\) 的定倍比较。对联合测度 \(P\propto e^{-h^2/2+hY}\,dh\,d\mu\)，\(\epsilon h\) 的密度具有统一的高斯上包络乘二次多项式。特别地，对某绝对 \(\alpha>0\) 有 \(E_P e^{\alpha\epsilon^2 h^2}\le C\)。[方差计数](tilted-heat.md) · [辅助场包络和 (1)](path-entropy.md) · [磁化率定倍比较](https://github.com/ACACIA0047/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit/work/susceptibility-bound.md)

取整数 \(1\le L\le R\)，胞 \(B_z=Lz+\{0,\ldots,L-1\}^3\)，锚点 \(o_z=Lz\)，保留系数 \(b_{o_z}=\sum_{x\in B_z}a_x\)，其余 \(b_x=0\)。记 \(X=\sum b_x\sigma_x,\ U=X-Y,\ v=\mu X^2\)，并设
\[
 b_R^{\rm err}=L/R+L^3 S,\qquad \theta=b_R^{\rm err}/\epsilon^2.
\]
以下 \(b_R^{\rm err}\) 简记 \(b\)，有下标的 \(b_x\) 始终指自旋系数。常数可依赖固定探针与原格点模型。

使用两条可定位的先前结果。

* 胞内中性荷 \(b_x-a_x\) 的红外流能量给 \(\operatorname{Var}_\mu U\le d^2,\ d^2=(29/\beta_c)L^3S\)。原稿 SD4–SD10 以三维胞的 Neumann 格林函数对角界构造流，并给零场次高斯估计 \(\mu(e^{tU})\le e^{d^2t^2/2}\)。其 SD15–SD18 对有界源的比较含随源强增长的 Laplace 因子。[标量抽稀原稿](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-scalar-decimation.md)
* 对同号外场 \(g\ge0\)，任意**带符号**线性自旋量 \(U\) 满足 \(\operatorname{Var}_{\mu_g}U\le\operatorname{Var}_\mu U\)。全负外场由整体翻转处理。使用的是原稿 (3.1) 的 Loewner 比较，证明先对任意实外场下一个自旋对的协方差在零场处求二阶导，再加上两个可固定的铁磁自旋。单纯的逐项比较在此处不足。对有限支撑外场和探针，有限自由盒结果按有界倾斜传给指定无限体积态。下文也单独使用任意场协方差的逐项零场上界与非负性。[带符号二次型的证明](https://github.com/ACACIA0047/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md) · [Ding–Song–Sun 的原始逐项不等式](https://arxiv.org/abs/2107.09243)

## 全实源上的对数母函数误差

记 \(K_T(h)=\log\mu e^{hT}\)，\(\mu_{hT}=e^{hT-K_T(h)}\mu\)。对所有实 \(h\)，
\[
 \left|\mu_{hY} U\right|\le C |h| L/R,\qquad
 |K_X(h)-K_Y(h)|\le C b h^2 .                                      \tag{2}
\]
证明第一式时令 \(m_h(i)=\mu_{hY}\sigma_i\)。对同一胞的两点 \(o_z,x=o_z+j\)，平移不变性将 \(m_h(x)\) 写成在平移后的外场下观察 \(\sigma_{o_z}\)。在外场与其平移之间插值，磁化导数等于该处的实际协方差。两套源系数逐点之差至多 \(C L/(R\sqrt{V_R})\)，且支撑以及所有参与的锚点均在半径 \(C R\) 以内。逐项协方差比较给
\[
 |m_h(o_z)-m_h(x)|\le C |h| \frac{L\chi_{\lceil CR\rceil}}{R\sqrt{V_R}} .
\]
乘 \(a_x\) 并求和，由 \(A/\sqrt{V_R}\le C R^3/V_R\) 与 (1) 得第一式。余下沿 \(Y+tU\) 插值，\(t\in[0,1]\) 上的系数非负。带符号方差比较因此将对数母函数的二阶 \(t\) 导数控制在 \(h^2d^2\) 内。保留一次导数 \(h\mu_{hY}U\) 即得 (2)。同一计算给出
\[
 {\rm KL}(\mu_{hX}\Vert\mu_{hY}),\quad
 {\rm KL}(\mu_{hY}\Vert\mu_{hX})\le h^2 d^2/2.                     \tag{3}
\]
(2) 除以 \(h^2\) 后令 \(h\to0\) 给 \(|v-1|\le Cb\)。充分小时 \(b\) 保证 \(v\in[1/2,2]\)。令 \(\bar X=X/\sqrt v\)。同号场比较还给 \(|K_X'(u)|\le v|u|\)，故 \(|K_{\bar X}(h)-K_Y(h)|\le C b h^2\)。对 \(\bar X-Y\) 的零场方差上界为 \(C(d^2+b^2)\)。在 \(Y,\bar X\) 的凸组合处再次使用同号场比较，(3) 对 \(\bar X\) 成立，右端改为 \(C h^2(d^2+b^2)\)。

## 二次倾斜的完整实验

对 \(T=X,\bar X,Y\) 定义 \(P_T(dh,d\sigma)=(\sqrt{2\pi}Z_T)^{-1}e^{-h^2/2+hT}\,dh\,d\mu\)，\(Z_T=\mu e^{T^2/2}\)。在 \(\theta\) 足够小时，
\[
 \left|\log (Z_{\bar X}/Z_Y)\right|+
 {\rm KL}(P_Y\Vert P_{\bar X})+{\rm KL}(P_{\bar X}\Vert P_Y)
 \le C\theta .                                                     \tag{4}
\]
将 \(\bar X\) 换为 \(X\) 同样成立。辅助场边际的未归一化密度比是 \(e^{\ell(h)}\)，其中 \(|\ell(h)|\le C\theta(\epsilon h)^2\)。用 \(|e^x-1|\le |x|e^{|x|}\) 和 (1) 后的指数矩，得到 \(E_{P_Y}e^{\ell}=1+O(\theta)\)。它等于 \(Z_{\bar X}/Z_Y\)。同理两边的 \(E(\epsilon h)^2\) 一致有界。于是两个 \(h\) 边际的各向相对熵均为 \(O(\theta)\)。给定 \(h\)，由 (3) 和熵链式法则得到 (4)。自旋边际的全变差距离为 \(O(\sqrt\theta)\)。给定锚点自旋后，\(P_{\bar X}\) 可用原零场条件律还原全部其余自旋，所用还原核与 \(h\) 无关。

在原始临界倾斜自旋态 \(\nu\) 上还得到直接的同构型读数误差。先在给定 \(h\) 的测度 \(\mu_{hY}\) 下用 (2) 控制均值，并用同号场比较控制方差，再对 \(h\) 平均得
\[
 E_\nu (X-Y)^2\le C\big[d^2+(L/R)^2/\epsilon^2\big].               \tag{5}
\]
若 \(\theta\to0\)，两项均趋零。这是原稀疏自旋和与实际磁化在同一临界二次倾斜构型上的绝对均方误差。

## 稀疏线性探针保留缺口的相对量级

\(\bar X\) 和 \(Y\) 都是非负系数、方差一的 Ising 磁化源，因此各自都有 Lee–Yang 乘积。即便 \(D\) 本身趋零，仍有
\[
 \left|\frac{3-\mu\bar X^4}{D}-1\right|\le C\sqrt\theta .           \tag{6}
\]
为证此式，对任一这样的 \(T\) 记 \(D_T=3-\mu T^4\)，\(\epsilon_T=(D_T/3)^{1/4}\)，\(\Delta_T(h)=h^2/2-K_T(h)\)。写 \(\psi(x)=x-\log(1+x)\)。Lee–Yang 乘积给 \(\Delta_T(h)=\sum_j\psi(p_jh^2/2)\)，其中 \(\sum p_j^2=\epsilon_T^4\)、\(\max p_j\le\epsilon_T^2\)。由 \(\psi(x)/x^2\) 在正轴上递减得
\[
 \psi(\epsilon_T^2h^2/2)\le\Delta_T(h)\le\epsilon_T^4 h^4/8.
\]
在 \(h=1/\epsilon\) 用 (2) 的归一化版本，得到 \(\epsilon_{\bar X}/\epsilon\) 有绝对上界（对固定模型与探针取充分小的 \(\theta\)）。逐项使用 \(|\psi(x)-x^2/2|\le x^3/3\)，且 \(\sum p_j^3\le\epsilon_T^6\)，得
\[
 \Delta_T(h)=\epsilon_T^4h^4/8+O(\epsilon_T^6 h^6).
\]
取 \(h=u/\epsilon,\ u^2=\sqrt\theta\) 应用于两组源，消去相同的 \(h^2/2\)。对数母函数误差至多 \(C\theta u^2\)，两个余项至多 \(Cu^6\)。除以 \(u^4\) 得 (6)。[既有 Lee–Yang 乘积](https://github.com/ACACIA0047/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/zero-spectrum.md)

## 非线性条件预测量与周期的选择

令 \(\mathcal A\) 是包含 \(X\) 信息的锚点记录，甚至可以只读携带非零系数的有限个锚点。设 \(m=\mu(Y\mid\mathcal A)\)。条件 Jensen 给 \(K_m\le K_Y\)。在 \(K_m\) 的变分下界中选 \(\mu_{hX}\)，锚点可测性使 \(\mu_{hX}m=\mu_{hX}Y\)。于是
\[
 0\le K_Y(h)-K_m(h)
 \le K_Y(h)-K_X(h)-h\mu_{hX}(Y-X)
 ={\rm KL}(\mu_{hX}\Vert\mu_{hY})
 \le h^2d^2/2 .                                                     \tag{7}
\]
在 \(P_m\) 下给定 \(h,\mathcal A\)，其余自旋服从 \(\mu(\cdot\mid\mathcal A)\)。因而精确有
\[
 {\rm KL}(P_m\Vert P_Y)=\log(Z_Y/Z_m)\le C d^2/\epsilon^2 .          \tag{8}
\]
右端通过对 (7) 在 \(P_Y\) 的 \(h\) 边际上使用 Jensen 得到。\(\mu m^2\in[1-d^2,1]\) 由原态条件方差最优性给出。在只比较自旋边际时，\(m\) 换成 \(m/\sqrt{\mu m^2}\) 仍改变 \(o(1)\) 的全变差距离：由 (7)–(8)，\(P_m\) 的 \(h\) 边际密度不超过 \(C\) 倍 \(P_Y\) 的相应密度。由于 \(h\mid\sigma\sim N(m,1)\)，Jensen 给 \(E_{P_m} e^{\alpha\epsilon^2m^2}\le C\)。因此增加的二次指数 \(O(d^2)m^2\) 将自旋测度改变的全变差距离为 \(O(d^2/\epsilon^2)\)。此处未使用非线性 \(m\) 的 Lee–Yang 性质。(6) 仅用于线性锚点探针。

由 (1) 令 \(k=L\sqrt{R/\chi_R}\)，则 \(\theta\le C q_R(k+k^3)\)。因此全部大尺度均可取 \(L=\lfloor\sqrt{\chi_R/R}\rfloor\)，也可取完全预定的 \(L=\lfloor R^{1/6}\rfloor\)。后一选择把每胞保留比例降到 \(O(R^{-1/2})\)，且 \(\theta=O(q_R)=o(1)\)。若仅在临界泡图发散选出的无界尺度集上考察，\(\chi_R\ge R^{3/2-o(1)}\) 可使前一选择达到 \(R^{1/4-o(1)}\)。最后的泡图推论使用既有 \(\sup_N\chi_N/N^\alpha=\infty\) 对每个 \(\alpha<3/2\) 的结论并作对角选择。[原尺度选择](https://github.com/ACACIA0047/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit/work/euclidean-tangent-field.md)

本估计对源和倾斜实验给出了显式周期。固定周期下隐藏图的质量和完整作用量局域性见[隐藏图原稿](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-hidden-flow.md)，其局域性常数依赖 \(L\)。证明中未对显式增长周期的有效作用量作截断。实际稀疏锚点间仍有来自原态的长距离相关。须在该相依的锚点边际上进一步证明固定区间回返或四阶缺口的正下界，方可取得题面的非高斯子列。

## 同一平衡态精度下的热浴路径分离

在 \(\theta\to0,L\to\infty,D\to0\) 的上述尺度上，取单位方差稀疏源 \(\bar X\)，记 \(\bar a_{o_z}=b_{o_z}/\sqrt v\)、\(\bar S=\sum\bar a_{o_z}^2,\ \bar\epsilon=((3-\mu\bar X^4)/3)^{1/4}\)。Cauchy 不等式给 \(\bar S\le CL^3S\)，反向使用非零胞数至多 \(C(R/L)^3\)、\(\sum b_{o_z}=A\)、\(S\asymp A^2/R^3\)，得到 \(\bar S\asymp L^3 S\)。(6) 给 \(\bar\epsilon/\epsilon\to1\)。\(\max\bar a_{o_z}\sum\bar a_{o_z}\le C L^3 a_*A\le C L^3 S=o(1)\)。最后一个比较使用固定光滑正探针满足 \(a_* A/S=O_\varphi(1)\)。可见稀疏源加到各处的条件场一致趋零，路径似然中的热浴率及其对局部场的导数仍有相同的有限能量常数。

比较原磁化倾斜和稀疏磁化倾斜各自的平稳速率一逐点热浴全路径 \(Q^Y,Q^{\bar X}\)，在同一段时间
\[
 T_*=\frac{\epsilon^2}{S L^{3/2}}
\]
上观察。两条对照路径分别以 \(Y,\bar X\) 的倾斜平衡态起步，随后都使用原始零场热浴。由于两条对照路径条件于起点的核完全相同，(4) 和数据处理使其全路径距离为 \(o(1)\)。对于 \(Q^Y\)，\(T_* S/\epsilon^2=L^{-3/2}\to0\)，故其至相应对照路径的全变差趋零。对于 \(Q^{\bar X}\)，\(T_*\bar S/\bar\epsilon^2\asymp L^{3/2}\to\infty\)，且 \(\bar\epsilon\to0\)，故其至对应对照路径的全变差趋一。此处沿用[路径熵公式 (4)–(5) 及其检验事件](path-entropy.md)，只使用方差归一化的正 Ising 源、微观附加场一致小、Lee–Yang 辅助场包络与平稳性，上段已为稀疏源核对所需条件。三角不等式遂给
\[
 \|Q^Y_{[0,T_*]}-Q^{\bar X}_{[0,T_*]}\|_{\rm TV}\longrightarrow1.   \tag{9}
\]
两种热浴在这一时窗内仍可产生彼此可区分的完整自旋翻转记录，即使其静态平衡态满足 (4)。此结论的观察者看到全部格点的路径，仅观察锚点时的判别力仍是另一个问题。
