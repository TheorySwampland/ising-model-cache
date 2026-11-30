# 原单层块热浴的熵耗散与撤场时间

2026-11-30，作者推导。在 \(p_*<3/2\) 的严格记录上，写 \(\chi=\chi_R,\ J=\chi^2/R^3,\ d=D_R\)。两层用同位竖键制备后将它们全部撤去，冻结第二层，只让第一层在半宽为固定倍数 \(R\) 的块中运行原零场、每点速率一的热浴。若 \(\sqrt d\ll\delta\le\delta_0\)，全开与局部减弱两种制备在远窗产生的信号相差 \(u=\delta/d\) 量级。对每个 \(T=o(J\delta/d)\)，原热浴的整段轨迹仍以趋一概率位于各自一侧。此前局域扩散的撤场比较以 \(J\delta^2/d\) 为时钟，并给指数误判率。此处延长了 \(\delta\downarrow0\) 时的时钟，所得误判率见 (5)。[制备的两侧阈值及先前的释放式 (1)、(7)](vertical-release.md)

## Gibbs 制备的有限时间熵预算

先取任意有限自由外图，单层零场律为 \(\mu\)，所有物理竖键位于有限支撑 \(I\)。两层初态为
\[
 d\nu=Z^{-1}e^\Phi\,d(\mu\otimes\mu),\qquad
 \Phi(\sigma,\tau)=\sum_i\gamma_i w_i\sigma_i\tau_i,\qquad
 w_i=a_i/(Ga)_i .
\]
固定 \(\tau\) 和第一层块 \(Q\) 外的原构型。块内以最近邻条件概率逐点热浴，边界使用实际冻结的自旋。也容许 \(Q\) 是整个自由图。给定 \(\zeta=(\tau,\sigma_{Q^c})\)，以 \(\mu_Q^\zeta\) 为该边界下的单层零场律，\(\lambda_t^\zeta\) 为撤场后的实际块内律，记
\[
 H_t=E_{\nu(\zeta)}\,{\rm KL}(\lambda_t^\zeta\Vert\mu_Q^\zeta),\qquad
 W_Q^2=\sum_{i\in Q}(\gamma_iw_i)^2 .
\]
初始条件密度的对数恰为 \(\Phi\) 加一项只依赖 \(\zeta\) 的数。令 \(E_t\) 表示在实际冻结数据及热浴上取平均。有
\[
 \begin{aligned}
 H_0-H_t&=E_0\Phi-E_t\Phi-
      E_{\nu(\zeta)}{\rm KL}(\lambda_t^\zeta\Vert\lambda_0^\zeta),\\
 0\le H_0-H_t&\le E_0\Phi-E_t\Phi\le C t W_Q^2 .                    \tag{1}
 \end{aligned}
\]
这是对任意时长真实翻转的预算，允许边界具有任意符号。给定冻结数据时也有逐条相同的 (1)。

具体地，设 \(f=\lambda_t^\zeta/\mu_Q^\zeta\)，对称翻转边权为 \(c_{xy}=\mu_Q^\zeta(x)q(x,y)\)。有限图初始密度严格为正，故
\[
 -H'_t=\mathcal I_t=\frac12 E_{\nu(\zeta)}
       \sum_{xy}c_{xy}(f_y-f_x)(\log f_y-\log f_x).
\]
若 \(F(\sigma,\zeta)\) 在块内的单点翻转增量绝对值至多为确定的 \(s_i\)，记 \(L_F^2=\sum_{i\in Q}s_i^2\)。用 \((b-a)^2/(a+b)\le (b-a)(\log b-\log a)/2\)，边型 Cauchy–Schwarz 及每点翻转率至多一，得
\[
 |E_tF-E_0F|\le C L_F\sqrt{t(H_0-H_t)} .                            \tag{2}
\]
对 \(F=\Phi\) 有 \(L_F\le2W_Q\)。将 (2) 与 (1) 第一行合用，约去非负的同一读数损失，即得 (1) 末项。证明中没有对 \(\mathcal I_t\) 作时间单调性假设。在 \(t=0\)，令 \(v_i=\gamma_i w_i\tau_i\)、\(h_i=\beta_c\sum_{j\sim i}\sigma_j\)，还有精确读数
\[
 \mathcal I_0=\sum_{i\in Q}E_0\,v_i
             [\tanh(h_i+v_i)-\tanh h_i]\asymp W_Q^2 .                 \tag{3}
\]
这是将 \(-L\Phi\) 的期望先按初始条件的单点 Gibbs 分布求和。比较常数对于有界 \(\sup_i|\gamma_i|\) 一致，因为 \(w_i\le1\) 且局部水平场有界。

## 整段实际自旋路径

对同一原跳链及同一 \(F\)，
\[
 E\sup_{s\le T}|F_s-F_0|
 \le C L_F\sqrt T\,[1+\sqrt{H_0-H_T}]
 \le C L_F\sqrt T\,[1+\min(\sqrt{H_0},\,C\sqrt T W_Q)].              \tag{4}
\]
在固定有限块内，反向过程在正向时刻 \(s\) 的翻转率为 \(q_s^*(x,y)=q(x,y)f_s(y)/f_s(x)\)。把前向 Dynkin 鞅与整个区间上反向 Dynkin 鞅的相应增量相减，得到 \(2(F_s-F_0)\) 减去 \(\int_0^s(L-L_v^*)F(X_v)\,dv\)。两鞅的期望平方变差均至多 \(T L_F^2\)。对反向率，这一项交换 \(x,y\) 后就是前向率下的平方增量和。Doob 不等式支付两项时间上确界。余下的漂移差取期望绝对值后，由 \(\sum c_{xy}|f_y-f_x||F_y-F_x|\le C L_F\sqrt{\mathcal I_s}\) 上盖，再对时间积分即得。给定 \(\zeta\) 逐条推导，随后用 Jensen 平均即可。跳点的左、右版本取相同的上确界。

对[竖键释放](vertical-release.md)的全开与减弱两种真实制备，\(\sup_i|\gamma_i|\le C,\ \sum_i w_i^2\le C/J\)。在被测窗 \(B\) 读 \(O_B=\sum_{i\in B}w_i\sigma_i\tau_i\)，更新该窗任意子集都满足
\[
 E\sup_{s\le T}|O_B(s)-O_B(0)|\le C(\sqrt{T/J}+T/J).
\]
取两初始阈值之间的固定比例中点 \(m_R\asymp u\)。一次在全开态，另一次在减弱态，各自冻结所抽的第二层和第一层实际边界，随后使用相同的零竖键第一层更新规则。两种误判概率之和满足
\[
 {\mathbb P}_{\rm on}(\inf_{s\le T}O_B(s)\le m_R)
 +{\mathbb P}_{\rm low}(\sup_{s\le T}O_B(s)\ge m_R)
 \le C e^{-c\delta^2/d}+C\,\frac{\sqrt{T/J}+T/J}{\delta/d}.           \tag{5}
\]
这是原自旋路径的最大偏差界。对 \(T=o(J\delta/d)\) 右端趋零，取足够小的固定倍数 \(T=c'J\delta/d\) 仍有固定的区分优势。对不同窗口，短时误差还可在 (4) 中保留各自的实际 \(L_F\)。固定 \(R\) 后先耗尽制备的自由外盒，因 \(Q\) 有限，其更新只依赖块及一圈邻居，初始数据的有限维收敛就能传递整段 \(Q\) 内路径的概率。

## 只读一层的低频磁化

在不依赖 \(d\) 的均匀竖场 \(\gamma=1\) 上，设 \(b=d^{-1/4}\)。严格记录已给 \(E_0Y_k^2\asymp b^2,\ E_0Y_k^4\le Cb^4,\ E_0(Y_1-Y_2)^2\le2\)，以及 \(E_0 O=O(b^2),\ \log Z\ge0\)。从而整个双层相对独立原态的熵至多 \(Cb^2\)，(1) 中经平均的条件 \(H_0\) 亦至多为此数。取 \(\varphi\) 正平台内的固定光滑非负窗 \(B\)，\(Y_B=\sum_i a_if_i\sigma_i\)，其中 \(\pi(f)=\sum_i a_i(Ga)_i f_i\ge c_B>0,\ 0\le f_i\le C_B\)。制备下 \(Y_B^1-\pi(f)Y_1\) 有一致二阶矩。[临界竖键熵与差模，式 (1a)–(1c)](collective-mode.md) · [临界窗的磁化矩及横向空间误差，式 (6)、(14a)](saturation-pressure.md)

Paley–Zygmund 或二、四阶矩插值给 \(E_0|Y_2|\ge c b\)。故冻结 \(\tau\) 并记其磁化符号为 \(S=\operatorname{sgn}Y_2\) 后，\(E_0[S Y_B^1]\ge c' b\)。该真实块热浴对 \(S Y_B^1\) 有 \(L_F^2\le C/\chi\)。由 (4)，
\[
 \frac1b E\sup_{s\le T}|Y_B^1(s)-Y_B^1(0)|
 \le C\sqrt{\frac{T}{\chi}}\,
       \left[b^{-1}+\min\left(1,\frac{\sqrt{T/J}}b\right)\right].
                                                                         \tag{6}
\]
因此对所有 \(T\le c\chi\)，只用被冻结的另一层提供一个初始符号，原单层零场块热浴的 \(B\) 窗仍满足 \(E[S Y_B^1(T)]\ge c_B'b\)。若 \(T=o(\chi)\)，归一磁化在该时段内的实际最大变化趋于零。这一结论允许冻结宏观块的实际外部。它说明制备下的慢空间磁化会限制一次普通单层刷新的作用。

## 一座自由块上的熵收缩门槛

另取真正的自由块 \(\Gamma=Q_{MR}\)，在其中制备并更新第一层的全部格点。这里 \(M\) 可在严格记录上预先固定得足够大。给本盒自己的 \(G_\Gamma\) 配置 \(a^\Gamma,w^\Gamma,\ d_\Gamma,\ J_\Gamma\)，以本盒的磁化方差归一化。已有的自由盒内磁腿下界和全格上界给 \(J_\Gamma\asymp J,\ \operatorname{Var}_\Gamma M_R(\varphi)\asymp\operatorname{Var}_\mu M_R(\varphi)\)。零场负四阶 Ursell 随自由域扩大而增加，遂有 \(d_\Gamma\le C d\)。具体地，在原平台内取固定比例小窗，有限自由二点对所需全部位移有 \(c\chi_R/R^3\) 下界，平方泡及支撑内行和上界直接由全格支配。故严格记录的 Perron 隙、平方迹和竖键制备 (1)–(2) 的常数在这些自由块一致。下面用本盒实际 \(d_\Gamma\)，再向原无限态传回。[固定半宽比的自由磁腿与缺口比较](dynamic-wick-square.md) · [严格记录制备中所用的谱和压力](vertical-release.md)

选小的固定 \(\delta>0\)，以 \(\gamma=1+\delta\) 准备全开态。记 \(m=E_\nu O\)，此处 \(O\) 取整个支撑。对 \(\log Z\) 在 \(1\) 与 \(1+\delta\) 作凸割线。已有 \(\log Z(1)\le\frac14\log(1/d_\Gamma)+C\) 及 \(\log Z(1+\delta)\ge c\delta^2/d_\Gamma-\frac12\log\delta-C\)。故 \(m\ge c'\delta/d_\Gamma\) 于 \(d_\Gamma\) 足够小时成立；同一计算对 \(\delta/\sqrt{d_\Gamma}\to\infty\) 保真，因为对数误差只有 \(O(1+\log(\delta/\sqrt{d_\Gamma}))\)。固定 \(\theta\in(0,1)\) 时严格记录的高斯行列式给 \(\log E_{\mu_\Gamma^{\otimes2}} e^{\theta O}\le C_\theta\)。对双层相对熵 \(H_{\rm pair}\) 用变分式，并保留它的精确配分函数式，有
\[
      \theta m-C_\theta\le H_{\rm pair}=\gamma m-\log Z(\gamma)
                   \le \gamma m .
\]
由于交换两层对称，\(H_{\rm pair}=2H_{\rm marginal}+I(\sigma;\tau)\)，而冻结 \(\tau\) 的单层平均初熵 \(H_0=H_{\rm marginal}+I(\sigma;\tau)\)。故
\[
  H_0\asymp m\gtrsim\delta/d_\Gamma,\quad
  0\le \frac{H_0-H_T}{H_0}\le C\frac{T d_\Gamma}{J\delta}.            \tag{7}
\]
特别地，初态的熵是和其实际平均重叠同量级的有限数。式 (7) 约束这笔熵的相对损失，即使微超临界配分函数只知道一侧的标量估计也适用。

定义 \(\rho_\Gamma\) 为该**原单层**自由块的 modified log-Sobolev 常数，约定 \(\mathcal I(f)\ge\rho_\Gamma\operatorname{Ent}_{\mu_\Gamma}(f)\)。在 (3) 直接代入上述实际条件制备再对 \(\tau\) 求平均，得到 \(\rho_\Gamma J\delta\le C d_\Gamma\le C' d\)。但零场试探密度 \(1+\epsilon Y\) 在 \(\epsilon\to0\) 已给 \(\rho_\Gamma\le2\mathcal E(Y,Y)/\operatorname{Var}Y\le C/\chi_R\)，故 \(\rho_\Gamma J\le C\chi_R/R^3\to0\)。全块统一的 modified log-Sobolev 常数无法在这一判据中产生固定 Binder 下界。

式 (7) 仍提供一个只用真实初态的检测。固定小 \(\delta\)，给定 \(K<\infty,\eta>0\)。若在无界严格记录的这些自由块上
\[
        H_0-H_{KJ}\ge\eta H_0 ,                                       \tag{8}
\]
则 \(d\ge c\eta\delta/K\) 于该列所有充分大的尺度，或 \(d\) 已高于适用小缺口估计的固定门槛。初态 \(\gamma=1+\delta\)、时钟 \(KJ\) 与退火单层熵都能用二点数据、固定竖场及单层块热浴定义，无需预知 \(d\)。也可使用 (5) 的单个阈值事件，若在半数初始窗宽之内，其实际热浴读数以固定概率失去全开态的信号，则所用时间需至少为 \(cJ\delta/d_\Gamma\)。在自由块的原条件平衡末态，对每一枚冻结 \(\tau\)，正门限事件的概率至多为 \(1/2\)，因为单层自旋反演改变 \(O_B\) 的符号。

如改在无限态中冻结第一层块外自旋，则完整的单层条件熵还包含外部边际的熵。记 \(H_{\rm all}=E_{\nu(\tau)}{\rm KL}(\nu(\sigma\mid\tau)\Vert\mu)\)，\(H_{\rm out}=E_{\nu(\tau)}{\rm KL}(\nu(\sigma_{Q^c}\mid\tau)\Vert\mu_{Q^c})\)。链式法则给块内可耗散初熵 \(H_0=H_{\rm all}-H_{\rm out}\)，其中 \(H_{\rm out}\) 在冻结实验中严格保存。自由块的 (7) 已避开这笔边界费用。进一步的路径比较表明，对于此处的自由块，在 \(T=o(J\log R)\) 上实际耗散的初熵比例总是趋零。因此 (8) 的固定时钟门槛已被排除；式 (1)–(7) 的熵预算、路径估计及低频磁化仍适用。[原单层释放时钟的下界](release-clock.md)
