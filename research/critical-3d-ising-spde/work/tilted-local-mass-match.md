# 同一软刚度下按原磁腿校准裸质量

2026-12-01，作者推导。每站取 \(1/N\) 的均匀裸质量时，局域高斯网在 \(K_R=k/R\) 会放大原临界倾斜中的非恒定磁化均值。另一种仍严格局域的做法是，将同一份总裸质量逐站分配为 \(\pi_i=a_i\mu(\sigma_iY)\)。这能消掉整个线性响应，包含 \(D_R\to0\) 时出现的宽磁化区间。以下给出两种真实装置在相同刚度下可区分的结果，只更改裸质量和与之匹配的均值读法。[平质量的真实刚度窗口及其必要性](tilted-local-stiffness.md) · [有钳时的磁腿质量校准](tilted-local-boundary.md)

## 加权平均模式

令 \(a_i\ge0,\ Y=\sum_i a_i\sigma_i,\ \mu Y^2=1,\ d=3-\mu Y^4,\ X_i=a_i\sigma_i,\ F_i=\mu(\sigma_iY)\)。在边长 \(\asymp R\) 的自由立方中用无权近邻 Laplace 算子 \(L\)、刚度 \(K_R>0\)。实际裸二次型为 \(B=K_R L+\operatorname{diag}\pi\)，线性耦合为 \(\sum_iX_iH_i\)。令 \(t=\pi^{\mathsf T}H,\ \eta=H-t\mathbf1\)。因 \(B\mathbf1=\pi\)，在裸高斯中 \(t\sim N(0,1)\)，与协方差
\[
           C_\pi=B^{-1}-\mathbf1\mathbf1^{\mathsf T}
\]
的 \(\eta\) 独立。特别 \(C_\pi\pi=0\)。参照实验仍按 \(e^{tY}\) 重权，并保留独立横场。给原自旋，完整联合似然的未归一比为 \(e^{X\cdot\eta}\)，配分比恰为 \(E_\nu e^{D_\pi(X)}\)，其中 \(D_\pi(z)=z^{\mathsf T}C_\pi z/2\)。

记 \(k_R=K_RR\)，\(G_0=(K_R L)^+\)，\(J=I-\mathbf1\pi^{\mathsf T}\)。按普通空间平均给均值零向量 \(\xi\) 参数化 \(\eta=J\xi\)，可得
\[
  C_\pi=J(K_R L+\operatorname{diag}\pi-\pi\pi^{\mathsf T})^+J^{\mathsf T}
   \ \preceq\ C_*=JG_0J^{\mathsf T}+(b/k_R)\mathbf1\mathbf1^{\mathsf T}.   \tag{1}
\]
取固定大 \(b\) 使 \(C_*\) 还逐项非负。确实 \(\max\pi_i\le C/N\)，原 Neumann 核满足 \(G_{0,ij}\ge-C/k_R\) 和每行绝对值和 \(\le C N/k_R\)。所以去掉 \(\pi\) 平均后负部仍至多 \(C/k_R\)。另有 \(C_*\pi=(b/k_R)\mathbf1\)，以及 \(C_{*,ij}\le (C/K_R)[(1+|i-j|)^{-1}+R^{-1}]\)。这些界直接沿用立方热核估计。[三维实空间核与正温移 (1)](tilted-local-stiffness.md)

设 \(T_*=\operatorname{tr}(\operatorname{diag}(a)C_*\operatorname{diag}(a)G)\)，其中 \(G\) 是原零场二点矩阵。对充分大的固定 \(k_0\) 和 \(k_R\ge k_0\)，有
\[
 0\le \log(Z_\pi/Z_\nu)\le C(T_*+k_R^{-1}),\qquad
 \|P_\pi-P_{\rm ref}^{\pi}\|_{\rm TV}
       \le C\sqrt{T_*+k_R^{-1}}\quad(T_*+k_R^{-1}\le1).                 \tag{2}
\]
\(C,k_0\) 只依赖固定的盒形和探针。这次无需 \(k_R\sqrt d\to\infty\)。特别在有过去易感率包络指数 \(\zeta>1\) 的记录上，\(T_*\le C/k_R\)。于是 \(k_R\to\infty\) 即可保住整份联合；即使在同一记录取 \(k_R\sqrt d\to0\)，平质量装置已与其参照渐近完全可区分。

## 被消去的磁化均值

记 \(\mu_t=e^{tY}\mu/\mu e^{tY},\ m(t)=E_{\mu_t}X,\ \Delta(t)=t^2/2-\log\mu e^{tY}\)。只须考虑 \(t\ge0\)。由原磁协方差比较，\(\delta(t)=t\pi-m(t)\) 逐点介于零和 \(t\pi\) 之间，总和为 \(w(t)=\Delta'(t)\)。故
\[
  2D_\pi(m(t))=2D_\pi(\delta(t))\le b\,t w(t)/k_R
              \le 4b\,\Delta(t)/k_R .                                   \tag{3}
\]
最后的不等式对每个 Lee–Yang 因子由 \(2z^2/(1+z)\le4[z-\log(1+z)]\) 得到。与平质量计算相较，决定性的步骤是 \(C_\pi\pi=0\)，使 \(t\pi\) 的自能逐点精确为零。

还有一个真实三维的较强估计。令 \(f=w(t)/t\in[0,1]\)。质量 \(\delta/t\) 总和为 \(f\)，每站至多 \(C/N\)。对 \(C_*\) 上面的 Coulomb 上盖，在半径 \((fN)^{1/3}\) 内按最大密度求和，外部按总质量估计，给
\[
               D_\pi(m(t))\le C k_R^{-1}t^2 f^{5/3}.                     \tag{4}
\]
半径不足一时直接用 \(f\) 上盖单个势，仍有此式。对固定 \(M\)、\(|t|\le M d^{-1/4}\)，原实轴乘积给 \(f\le Ct^2d\)，因而 \(D_\pi(m(t))\le C_M d^{1/3}/k_R\)。在固定 \(k_R\ge k_0\) 的高斯化候选序列中，实际磁化非线性所致的这个横向均值费用在整个典型 Hubbard 窗内消失。

对中心波动，直接用正场的两副本比较：由 Jensen、同异域上的真实条件律以及重叠的 FKG，
\[
 E_{\mu_t} e^{pD_\pi(X-m(t))}
 \le \left(E_{\mu}e^{\,p'X^{\mathsf T} C_* X/2}\right)^2
 \le e^{C_pT_*} .                                                         \tag{5}
\]
这里只需 \(p\) 为固定常数，\(k_0\) 取到使 \(p'\,b/k_0<1/2\)。第一式中，两个同场自旋的差仅在异号域上有值，该域中真实场为零；随同号域增长而增加的实场权只能降低这一正平方型的全部偶矩。第二式用正耦合插值以及 (1) 中 \(C_*\pi=b\mathbf1/k_R\)。这是平质量的中心指数界在 (1) 的新协方差上的直接应用。[两副本中心指数界](tilted-stiffness-fluctuation.md) · [正温移的矩阵插值](interaction-interpolation.md)

用 \(D_\pi(X)\le2D_\pi(m)+2D_\pi(X-m)\) 合并 (3)、(5)。临界 Hubbard 参照的 \(t\) 密度正比于 \(e^{-\Delta(t)}\)，其实轴包络给任一足够小的 \(c>0\) 有 \(E[\Delta(t)e^{c\Delta(t)}]\le C\)。因此对 \(p=1,4\) 有 \(\log E_\nu e^{pD_\pi}\le C(T_*+k_R^{-1})\)，恰给 (2) 中配分及完整联合 \(\chi^2\) 比较所需的两项。

## 同一刚度的两个本地装置

实际平衡站点仍可运行原热浴，并令每个实坐标受独立白噪声，局部漂移为 \(-K_R(LH)_i-\pi_iH_i+X_i\)。积分掉自旋后，场势的 Hessian 精确等于
\[
 K_RL+L(W(H))+\operatorname{diag}(\pi-W(H)\mathbf1),\qquad
 W_{ij}(H)=a_i a_j\operatorname{Cov}_{\mu_{aH}}(\sigma_i,\sigma_j).
\]
其中所有项半正定。这个无钳装置的软场边际在任意 \(K_R\) 下均对数凹。其加权平均模也有对数凹的单时边际。[校准 Hessian 及实际 Ising 端点](tilted-local-rejection.md)

取同一侧置源、同一 \(K_R=k/R\)，其中 \(k\) 是足够大的固定数。对两个装置都从一份真实联合快照读取 \(S=X\cdot\eta/\sqrt{2D_{\perp}(X)}\)，各自使用事先指定的平均和协方差；分母为零时可另用独立标准正态。在裸 Hubbard 参照中两份 \(S\) 恰有同一标准正态律。在有上述易感率包络的记录上，磁腿质量版的实际 \(S\) 对全部尺度保持紧：由 (5) 及临界 \(t\) 尾界，\(E_\nu e^{2D_\pi}\le C_k\)，连同 \(d\nu_{\rm loc}\propto e^{D_\pi}d\nu\) 即得真实平衡下 \(D_\pi\) 的统一指数尾。给自旋后 \(S\sim N(\sqrt{2D_\pi},1)\)。对平质量版，同一记录若 \(d\to0\)，其 \(S\) 却趋于正无穷。两种实际平衡读数便可用一个渐增阈值以趋一概率分辨。二者原 Ising 耦合、磁探针和空间刚度相同。这个区分指出裸质量在空间上的安排会影响用软网寻找非高斯性的结论；仅测校准网能维持有界读数，还不能推出原 \(d\) 有正子列。

## 只由零场二点决定的横场预报

下文固定 \(k_R=k\ge k_0\)，取 \(R\to\infty,\ d_R\to0\) 且 \(\chi_u/\chi_R\le C(u/R)^\zeta\) 对 \(1\le u\le R\) 成立的记录，\(\zeta>1\)。\(G\) 始终来自题面的无限自由态，自由边界只用于辅助高斯网。记 \(P=\operatorname{diag}(a)G\operatorname{diag}(a)\)、\(E=\operatorname{diag}\pi-\pi\pi^{\mathsf T}\)。在非常数余弦模式空间上取
\[
 A=(I+G_0^{1/2} E G_0^{1/2})^{-1},\qquad
 V=G_0^{1/2}(P-\pi\pi^{\mathsf T})G_0^{1/2},\qquad
 \lambda_\alpha=\operatorname{eig}_\alpha(A^{1/2}VA^{1/2}).
\]
\(\operatorname{diag}\pi-P\) 是非负权 \(P_{ij}\) 的图 Laplace，且 \(\|G_0\|\max_i\pi_i\le C/k\)。故 \(0\le\lambda_\alpha\le C/(k+C)<1\)，且 \(\sum_\alpha\lambda_\alpha\le T_*\)。记 \(\rho(dt)\propto e^{-\Delta(t)}dt\) 为原临界 Hubbard 律。则
\[
 {Z_\pi\over Z_\nu}=\prod_\alpha(1-\lambda_\alpha)^{-1/2}+o(1),
 \qquad \|{\cal L}_{P_\pi}(t)-\rho\|_{\rm TV}=o(1).                       \tag{6}
\]
取独立标准正态 \(g,Z_1,Z_2,\ldots\)，令
\[
       S^{\rm pred}_R=g+
          \sqrt{\sum_\alpha{\lambda_\alpha\over1-\lambda_\alpha}Z_\alpha^2}.
                                                                            \tag{7}
\]
对所有 \(|u|\le1\) 的可测 \(u(t)\)，及 \(\|f\|_\infty,\operatorname{Lip}(f)\le1\) 的实函数 \(f\)，有
\[
 \sup_{u,f}\left|E_{P_\pi}\{u(t)f(S)\}
                - E_\rho u(t)\,E f(S^{\rm pred}_R)\right|\longrightarrow0. \tag{8}
\]
计算 (7) 不用原四点。即使横场有非消失的热涨落，校准的单一平均模在总变差上仍保持原临界倾斜，并与这项读数渐近独立。因而在上述易感率记录上，若实际 \(S\) 与 (7) 的有界 Lipschitz 距离有固定正下界，原 \(d_R\) 有正子列。

在普通实场 \(ta\) 的真实自旋上令 \(Z=G_0^{1/2}J^{\mathsf T}X=G_0^{1/2}(X-\pi Y)\)。由 (1) 的精确式，\(2D_\pi(X)=Z^{\mathsf T}AZ\)。先限于 \(|t|\le M d^{-1/4}\)，\(M\) 固定。对有限多个余弦坐标，直接使用同一普通场与同一归一化下已有的条件高斯定理。这里格点模式会随 \(R\) 改变，只需核对其中的正包络和投影：每个固定非零模式 \(v\) 有 \(\|v\|_\infty\le C/\sqrt N,\ \sqrt{\langle v,G_0v\rangle}\le C\sqrt{N/k}\)，故任何固定线性组合的系数 \(|b_i|\le C a_i\)。又 \(J^{\mathsf T}P\mathbf1=0\)，与 \(Y\) 的线性回归精确为零。原定理 (1)–(2) 遂给这些模式在全段上一致逼近零场协方差匹配的中心高斯；零场矩阵有界，允许它随 \(R\) 变化。[普通场的空间涨落 (1)–(3)](tilted-spatial-fluctuation.md) · [同号场对带符号探针的方差比较](sparse-tilt.md)

令 \(Q_m\) 投影至 \(|\ell|>m\) 的余弦模式。由 (4) 的证明，对较大的 \(JG_0J^{\mathsf T}\) 同样有 \(\|E_t Z\|^2\le C_M d^{1/3}/k\)，因为 \(J^{\mathsf T}\pi=0\)。同号实场的协方差按半正定序至多为零场协方差，故 \(\operatorname{Cov}_t Z\preceq V\)。为估计高频，取 \(h=(R/m)^2,\ 1\le m\le R\)。逐本征值有
\[
         Q_mG_0\preceq C K_R^{-1}\int_0^h e^{-sL}\,ds.
\]
又 \(V\preceq G_0^{1/2}P G_0^{1/2}\)。对 \(0\le s\le R^2\) 用反射热核上盖、\(\max a_i^2\le C/(N\chi_R)\) 及半径 \(\sqrt{1+s}\) 的二幂壳，得
\[
 \sum_{ij}a_i a_jG_{ij}(e^{-sL})_{ij}
   \le C R^{-\zeta}(1+s)^{(\zeta-3)/2}.
\]
这里可先将 \(\zeta\) 降到至多二。超过 \(R\) 的有界倍半径按立方易感率的倍增上盖；反射热核的指数尾使远壳可和。积分给 \(\operatorname{tr}(Q_m V)\le C_k m^{1-\zeta}\)。于是对真实 \(Z\) 及协方差 \(V\) 的高斯向量 \(Z^0\)，去掉高模后的均方余项在先增 \(R\)、再增 \(m\) 时一致消失。二次型中的截断误差由 Cauchy–Schwarz 及 \(\|A\|\le1\) 控制。这个步骤只在辅助网分解空间模式；没有假设原自旋的模式独立。[同一实空间热核和记录量词](tilted-local-stiffness.md)

由有限维结论和尾估计，\(D_\pi(X)\) 在上述全段普通场内一致逼近 \((Z^0)^{\mathsf T}AZ^0/2\) 的有界 Lipschitz 律。(4)、(5) 使 \(e^{D_\pi}\) 在段内一致可积，高斯侧由 \(\lambda_{\max}<1\) 和迹界亦然。段外用 (3)、(5) 给 \(E_t e^{D_\pi}\le C_k e^{C\Delta(t)/k}\)，增大 \(k_0\) 使 \(C/k<1/2\) 后，原 Lee–Yang 实轴包络使段外对 \(\rho\) 的加权积分随 \(M\to\infty\) 一致消失。这既证明配分式，也使 \(E_t e^{D_\pi}\) 在 \(L^1(\rho)\) 中只差一个与 \(t\) 无关的常数，得到边际总变差。给定 \(t,\sigma\) 后 \(S=g+\sqrt{2D_\pi}\)。经 \(e^{D_\pi}\) 重权的高斯二次型各本征系数变为 \(\lambda_\alpha/(1-\lambda_\alpha)\)。截断指数尾，利用平方根在有界区间的一致连续性，便得 (7)、(8)。
