# 临界二次倾斜容许把空间刚度降到多少

2026-12-01，作者推导。取原单位方差体磁源 \(Y=\sum_i a_i\sigma_i\) 和临界二次倾斜 \(\nu\propto e^{Y^2/2}\mu\)。固定正刚度的近邻高斯网能局域制备这份倾斜。以下允许刚度 \(K_R>0\) 随尺度下降，给出完整联合律继续逼近的充要条件。特别是取一套预先确定的本地弹簧 \(K_R=k/R,\ k>0\) 时，若原 Binder 缺口 \(d=D_R\to0\)，从**一份平衡自旋和场的同时快照**取得的归一能量必趋于正无穷。这是空间梯度刚度的条件，对每站的总质量仍取 \(1/N\)。[真实局域网 (1)–(4) 与原 Hubbard 参照](tilted-dipole-local-field.md) · [原临界倾斜的实轴包络](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/zero-spectrum.md#product-envelope)

## 可直接读出的临界尺度

辅助 Neumann 立方边长取固定倍 \(R\)，总点数 \(N\asymp R^3\)。位置选成使原正源的支撑落在第一坐标的首四分之一；原物理自旋仍为题面指定的无限热力学态。记 \(G\) 为其二点矩阵，\(F=Ga,\ \pi_i=a_i F_i\)。把 \((K_R L+N^{-1}I)^{-1}\) 在非常数模式的部分记 \(C_\perp\)，令
\[
 C_+=C_\perp+\frac{b}{K_R R}\mathbf1\mathbf1^{\mathsf T},\qquad
 J_+=\operatorname{diag}(a) C_+\operatorname{diag}(a),\qquad
 T_0=\operatorname{tr}(J_+G).
\]
固定几何常数 \(b\) 取得足够大，使 \(C_+\) 逐项非负。这个构造只用三维自由盒的热核：到 \(R^2\) 的无量纲时间，减去均匀模式最多积 \(-CR^{-1}\)；较晚的中心化核由余弦展开积分同样只付 \(C/R\)。非负质量的衰减因子不增加此费用。原 \(C_\perp\) 和 \(C_+\) 均半正定。[自由边界热核的负部界](tilted-local-boundary.md#局部区域的容量与趋一的相对精度)

令 \(P_{\rm ref}\) 为 \(\nu\) 的原自旋、条件 Hubbard 标量 \(t=Y+N(0,1)\)，以及与它们独立、协方差为 \(C_\perp\) 的横场 \(\eta\) 的联合律。令 \(P_{\rm loc}\) 取上述刚度的实际局域硬自旋网，\(t=\bar H,\eta=H-\bar H\)。沿任何 \(R\to\infty\)，下列三件事等价：

* \(\|P_{\rm loc}-P_{\rm ref}\|_{\rm TV}\to0\)。
* 两个实验的配分因子之比 \(Z_{\rm loc}/Z_\nu\to1\)，各自除过同一裸高斯配分因子。
* \(K_R R\sqrt d\to\infty\) 且 \(T_0\to0\)。

若 \(K_R R\sqrt d\) 足够大，定量上有
\[
 0\le\log(Z_{\rm loc}/Z_\nu)
 \le C_\varphi\big[T_0+(K_R R\sqrt d)^{-1}\big],\qquad
 \|P_{\rm loc}-P_{\rm ref}\|_{\rm TV}
       \le C_\varphi\sqrt{T_0+(K_R R\sqrt d)^{-1}}                       \tag{1}
\]
（后一式在方括号至多一时使用）。对有某个 \(\zeta>1\) 的过去易感率包络 \(\chi_u/\chi_R\le C(u/R)^\zeta,\ 1\le u\le R\) 的记录，有 \(T_0\le C/(K_RR)\)，即只需检验刚度乘积。这样的无界记录可由 \(\chi_R\gtrsim R^{4/3}\) 选取 \(1<\zeta<4/3\)，或直接使用既有严格记录。一般尺度保留实际 \(T_0\)。

确实，先在 \(s\le R^2\) 将 Neumann 近邻热核按三坐标反射，原格热核有 \(C(1+s)^{-3/2}\exp[-c\min(r,r^2/(1+s))]\) 的上盖；积分至 \(R^2\) 并求和反射像，给 \(C_+(i,j)\le C K_R^{-1}[(1+|i-j|)^{-1}+R^{-1}]\)。也可对三个一维反射步分别用余弦积与指数鞅取得该界。以 \(\max_i a_i^2\le C/(N\chi_R)\) 及真实二点非负性按二幂壳相加，所需的和为 \(\chi_R^{-1}\sum_{u\le CR}G(u)/(1+|u|)\)，这里对格点 \(u\) 求和。给定的过去包络使其为 \(O(R^{-1})\)。不取记录时，原红外 \(G(u)\le C/(1+|u|)\) 在半径 \(\sqrt{\chi_R}\) 内求和，较远处直接付 \(C\chi_R/\sqrt{\chi_R}\)，所以总有 \(T_0\le C[K_R^{-1}\chi_R^{-1/2}+(K_RR)^{-1}]\)。

## 正温移控制真实似然尾

设 \(X_i=a_i\sigma_i,\ D_\perp=X^{\mathsf T}C_\perp X/2\ge0\)。给定自旋后积分横场恰得 \(Z_{\rm loc}/Z_\nu=E_\nu e^{D_\perp}\)，完整联合的相对密度则是 \(e^{X\cdot\eta}/E_\nu e^{D_\perp}\)。由于 \(C_+-C_\perp\) 是正的常数模，逐构形 \(D_\perp\le \sigma^{\mathsf T}J_+\sigma/2\)。只须上盖原 \(\nu\) 中一项正铁磁温移的指数矩。

将 \(sJ_+,\ 0\le s\le4\) 以平方型的一半加入原零场，保留真实磁源 \(a\)，其二点、磁腿、方差及未归一缺口分别记 \(G_s,F_s,v_s,d_s\)。在此段另施普通场 \(u a\) 的自旋均值记 \(m_s(u)\)。令 \(\lambda=\max_{i:a_i>0}(J_+F)_i/a_i\)。\(C_+\) 每行和恰为 \(bN/(K_RR)\)，而 \(\pi_j\le C/N\)，故 \(\lambda\le C/(K_RR)\)。直接使用正相互作用插值的 Lebowitz 矩阵比较得
\[
  F_s\le (1-s\lambda)^{-1}F,\qquad
  v_s\le (1-s\lambda)^{-1},\qquad
  \operatorname{tr}(J_+G_s)\le T_0/(1-s\lambda),\qquad
  F_s^{\mathsf T}J_+F_s\le \lambda/(1-s\lambda)^2 .
\]
迹界是把逐项二点上盖与 \(J_+\ge0\) 收缩；几何级数中的矩阵 \(G^{1/2}J_+G^{1/2}\) 半正定，最大本征值由 \(J_+G a\le\lambda a\) 上盖。其余各式不涉及改变方差规范。原未归一四点的铁磁耦合单调性给 \(d_s\ge d\)。[同一原模型对正耦合的矩阵插值 (3)–(6) 及单调性的适用范围](interaction-interpolation.md)

在 \(s\) 温移后的原模型再按 \(e^{Y^2/2}\) 倾斜。其 Hubbard 分布的额外二次指数是 \((v_s-1)u^2/2\)。当 \(\lambda/\sqrt d\) 足够小时，原 Lee–Yang 实轴包络按 \(d_s^{1/4}u\) 重标仍给 \(E_su^2\le C/\sqrt{d_s}\le C/\sqrt d\)。给 \(u\) 后，逐点有 \(|m_s(u)|\le |u|F_s\) 和 \(\operatorname{Cov}_{s,u}(\sigma_i,\sigma_j)\le G_{s,ij}\)。所以正温移配分函数对 \(s\) 的对数导数由 \(\tfrac12[\operatorname{tr}(J_+G_s)+E_su^2 F_s^{\mathsf T}J_+F_s]\) 上盖。积分到一和四，分别给 (1) 的配分界和 \(E_\nu e^{4D_\perp}\le\exp(C[T_0+\lambda/\sqrt d])\)。真实联合的 \(\chi^2\) 散度加一是 \(E_\nu e^{4D_\perp}/(E_\nu e^{D_\perp})^2\)，从而得总变差上盖。

## 看得到的偏移与反向推论

令 \(w\) 为第一坐标的首个非恒定 Neumann 余弦模式，归一为二范数一。在上述源支撑布置中，\(c/\sqrt N\le w_i\le C/\sqrt N\) 对每个源站成立；对应 \(C_\perp\) 本征值与 \(N/(1+K_RR)\) 同阶。设 \(Y_w=\sqrt N\sum_iw_i a_i\sigma_i\)，则
\[
             D_\perp\ \ge\ c\,Y_w^2/(1+K_RR).                            \tag{2}
\]
在 \(\nu\) 的 Hubbard 实场 \(u a\) 下，\(u>0\) 时 \(\mu_uY_w\ge c\mu_uY\)，且 \(\operatorname{Var}_{\mu_u}Y_w\le C\)。负场可整体翻号。上述原实轴包络使 \(|u|\in[d^{-1/4},2d^{-1/4}]\) 有统一正概率；Lee–Yang 一阶磁化下盖给此段 \(|\mu_uY|\ge c|u|\)。在给定场下用单侧方差界，得到
\[
 \nu\!\left(D_\perp\ge\frac{c}{(1+K_RR)\sqrt d}\right)\ge c.             \tag{3}
\]
若 \((1+K_RR)\sqrt d\to0\)，则 \(D_\perp\to\infty\) 于 \(\nu\) 概率。此时 \(d\to0\)，可先把 \(|u|d^{1/4}\) 限在一个远离零的任意固定大紧区，其余概率可任意压小；在紧区内 \(|\mu_uY_w|\to\infty\)，条件方差保持有界。

全联合收敛迫使 \(D_\perp\to0\) 于 \(\nu\) 概率。事实上在一份快照上读取
\[
       S_R=\frac{X\cdot(H-\bar H\mathbf1)}
                    {\sqrt{X^{\mathsf T}C_\perp X}} .                    \tag{4}
\]
在参照律下其条件分布是 \(N(0,1)\)；在实际局域网中则是 \(N(\sqrt{2D_\perp},1)\)，且自旋边际从 \(\nu\) 按 \(e^{D_\perp}\) 重权。因此用 \(S_R>0\) 检验即得两联合律的总变差至少为 \(cE_\nu[\min(1,\sqrt{D_\perp})]\)。源外有空区且源非零，分母始终为正。配分因子比趋一也由 Jensen 迫使 \(D_\perp\to0\)。结合 (3)，二者均要求 \(K_RR\sqrt d\to\infty\)。

此时补到正矩阵的项 \(bY^2/(2K_RR)\) 在 \(\nu\) 下趋零于概率，因为 \(E_\nu Y^2=O(d^{-1/2})\)。记 \(D_+=D_\perp+bY^2/(2K_RR)\)。\(\nu\) 恰是加入 \(a_i a_j\) 正二体作用的零场铁磁律，故 \(E_\nu D_+\ge T_0/2\)。把真实四次矩以上界 Wick 配对代入 \(D_+^2\)，其各系数非负，而 \(J_+\) 及二点矩阵半正定，给 \(E_\nu D_+^2\le3(E_\nu D_+)^2\)。所以 \(D_+\to0\) 于概率必要求 \(T_0\to0\)，证完反向。

在确定的 \(K_R=k/R\) 装置中，原 \(d\to0\) 会令 (4) 在**实际**联合律下依概率趋于正无穷，且两份完整实验的总变差趋一。这里实际的 \(D_\perp\) 随标量正倾斜随机增大，用 (3) 后的发散结论即可。反之，若一列无界尺度上有固定 \(b,p>0\) 使该局域平衡读数的 \(\Pr(S_R\le b)\ge p\)，则原 Binder 有正子列。在有上述易感率包络且 \(d\ge\delta>0\) 的记录上，取一次足够大的固定 \(k=k(\delta)\)，(1) 与 \(T_0\le C/k\) 也保证该实际读数以固定概率落在有界区间。纸面上的热网比较已可在这个收缩的刚度尺度辨认原磁场非高斯性；尚缺对实际 \(S_R\) 的独立紧性或有界区间正质量下盖。
