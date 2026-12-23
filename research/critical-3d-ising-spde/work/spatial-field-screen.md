# 一张稀疏磁场平面与三维细管的屏蔽界

2026-11-30。作者推导。对[题面](../input/problem.md)的固定探针 \(Y=M_R(\varphi)/\sqrt{V_R}\)，记 \(D_R=3-\mu Y^4\)。在下述表面二点和受控的尺度上，一张**事先指定的单层方格网**就能保存 \(D_R\) 的常数倍，读数取单位归一化正外场下的体磁化方差损失。格点数为 \(\Theta(R^3/\chi_R)\)，这也是容许常数损失所需的最小阶。相反，三维中可由一条薄曲线覆盖的有界强度源，其损失至多为逆对数阶。两项均使用普通线性外场与原无限体积自由态。

## 空间与响应输入

记 \(G(z)=\mu(\sigma_0\sigma_z)\)，\(q(r)=G(re_1)\)，\(\chi_r=\sum_{|z|_\infty\le r}G(z)\)，\(u_R=(\chi_R/R^3)^{1/2}\)。取整数 \(R\ge2\)，整数取整只改变固定常数。已知 \(q(|z|_1)\le G(z)\le q(|z|_\infty)\)，\(q\) 递减，\(\chi_s\le C(s/r)^2\chi_r\) 对 \(s\ge r\ge1\) 成立。由原固定支撑的方差比较 \(V_R\asymp_\varphi R^3\chi_R\)，每点响应 \(v_x=\mu(Y\sigma_x)\le C_\varphi u_R\) 一致于 \(x\)。后者也可从包围探针的盒与 \(q(s)\le C\chi_s/s^3\) 得到。[三维输入 SBP5–SBP7](../../critical-3d-ising-conformal-limit-phase-2-session-4/work/sparse-boundary-pins.md) · [旧的空间压力比较 SP3、SP6–SP9](../../critical-3d-ising-conformal-limit-phase-2-session-4/work/spatial-pressure-response.md)

对非负系数的线性量 \(B=\sum b_x\sigma_x\)，写 \(A_h(B)=1-\operatorname{Var}_{hB}Y\)，其中磁场态的密度正比于 \(e^{hB}\)，\(h\ge0\)。GHS 将磁化均值从上控制为 \(h\mu(YB)\)，也保证 \(A_h(B)\ge0\)。GKS 给 \(\mu_{hB}Y^2\ge\mu Y^2=1\)，因 \(Y^2\) 是自旋对乘积的非负线性组合。因此对一切强度
\[
 0\le A_h(B)\le [\mu_{hB}Y]^2\le h^2[\mu(YB)]^2.                    \tag{1}
\]
此外，记 \(K_Z(B,C)=-\kappa_4(Z,Z,B,C)\)。对正 \(Z\)，核 \(K_Z\) 的格点元素非负且矩阵半正定。对 \(\mu B^2=1\) 与固定 \(h>0\)，已有的逐根外场估计给 \(c_h K_Y(B,B)\le A_h(B)\le C_h K_Y(B,B)\)，求和的根权为 \(Y\) 的系数对。[逐根比较式 (1)](source-geometry.md) · [四阶矩阵与正锥 Minkowski 不等式](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md)

## 预定平面

固定 \(\varphi(x_0)>0\) 处的小立方体，使 \(x_0+[-8\rho,8\rho]^3\) 在 \(\varphi\) 的一个正下界区域内。取最近格点 \(c_R\) 到 \(Rx_0\)，以及
\[
 L=\max\{1,\lceil\sqrt{\chi_R/R}\rceil\},\qquad
 P_R=c_R+\{(Li,Lj,0): |i|,|j|\le\lceil 2\rho R/L\rceil\},
 \qquad W_R=u_R\sum_{x\in P_R}\sigma_x .
\]
格距、原点和边长仅依赖零场二点数据与固定探针。已有 \(cR^{4/3}\le\chi_R\le CR^2\)，故 \(L=o(R)\) 且 \(|P_R|\asymp_\rho R^3/\chi_R\)。设 \(B_R=W_R/\sqrt{\mu W_R^2}\)。若取定倍 \(C_0>4\rho+4\) 且
\[
 \sum_{k\le C_0R}(k+1)q(k)\le C_1\chi_R/R ,                         \tag{2}
\]
则对每个固定 \(h>0\)
\[
 c_{\varphi,h,C_1}D_R\le A_h(B_R)\le C_h\sqrt{D_R}.                  \tag{3}
\]
\(h\) 在正的紧区间上时常数可统一。

证明分三步。第一，在平面方格中每格点包含自身的协方差行和至多 \(1+C L^{-2}\sum_{k\le C_0 R}(k+1)q(k)\)。这是将网格半径 \(j\) 上的 \(O(j)\) 项与 \((j-1)L<k\le jL\) 的轴向和比较，使用了 \(q\) 递减。故 \(c\le\mu W_R^2\le C\)，下界只用对角项。单位归一化磁场在每个选中自旋上施加强度 \(\asymp h u_R\)。

第二，在 \(x_0+[-\rho,\rho]^3\) 内取另一个固定的非零光滑非负小探针 \(\psi\)，置 \(Z=M_R(\psi)/\sqrt{V_R}\)，保留原分母。用有正下界的 \(\psi\) 的有限多个格点平移覆盖 \(\varphi\) 的支撑，换算到格点时取最近整数平移并保留固定覆盖余量。正系数的四阶缺口根 \((-\kappa_4)^{1/4}\) 单调、平移不变并满足三角不等式，故 \(-\kappa_4(Z)\ge c_\varphi D_R\)。同样的探针转移机制已用于已有的磁化结果。[固定探针转移](slow-force-response.md)

取平移 \(v=(u_1,u_2,k)\)，其中 \(0\le u_1,u_2<L\)，\(|k|\le\lceil 2\rho R\rceil\)。令 \(\bar W\) 为所有 \(W_{R,v}\)（\(W_R\) 平移 \(v\)）的等权平均。在 \(\psi\) 的支撑内，每个格点都由某个平移覆盖，对应系数为 \(u_R/\Theta(RL^2)\asymp1/\sqrt{V_R}\)。故 \(Z\) 的系数由 \(C\bar W\) 的系数逐项控制。核 \(K_Z\) 的非负性和半正定性依次给出
\[
 -\kappa_4(Z)\le C K_Z(\bar W,\bar W)
       \le C\max_v K_Z(W_{R,v},W_{R,v})
       \le C'K_Y(W_R,W_R).                                           \tag{4}
\]
最后一步将每个网格平移回同一个 \(P_R\)；同时平移的 \(Z\) 的支撑仍在 \(\varphi\) 的正下界区内，故四阶核逐项比较可用。这一步消除了依赖四点数据的选层、选相位。除以已控的 \(\mu W_R^2\)，再用逐根比较，得到 (3) 左边。

第三，对任一方差一正探针 \(B\) 置 \(D_B=-\kappa_4(B)\le2\)。先将 \(Y,B\) 分别除以各自四阶缺口的四次根，再对其和用正锥 Minkowski。和的四阶缺口至多 16，两个纯项各为 1，其余混合项均非负。由二二项的系数 6 得 \(K_Y(B,B)\le(7/3)\sqrt{D_RD_B}\)。退化情形由连续性处理。这给出 (3) 右边。

条件 (2) 是已有稀疏边界面论证中的表面行和条件；在该论证提供的正密度尺度上可用。它在原电流选定的 SQ 尺度上也成立：若其记录高度为 \(g_R\)，则 \(\chi_R\asymp R^3g_R\)，在记录范围内 \(q(k)\le Cg_R[R/(1+k)]^{3/2}\)，范围外的定倍余段用单调性。因此左边至多 \(C R^2g_R\)。在 (64) 的同一子列，(3) 给固定 \(P_R\) 的真实有限场损失至少 \(c_{\varphi,h}R^{-2/5}[\log(2+R)]^{-7/5}\)。该原稿使用的固定包络可按 (4) 前述有限平移覆盖转给 \(\varphi\)，原方差分母按固定探针比较。此幂次沿用电流结论；本稿把它放到预定的稀疏面磁场。早先 SBP3 给一张外边界面在固定**单点**场强时的常数损失，其归一化强度随尺度增长。本稿 (3) 的面位于体探针的正下界区，采用固定**归一化**强度。[旧面的尺度及场强 SBP2–SBP4、表面行和](../../critical-3d-ising-conformal-limit-phase-2-session-4/work/sparse-boundary-pins.md) · [SQ 二点输入 WC4–WC6](../../critical-3d-ising-non-gaussian-tangent/work/native-window-connection.md) · [宽窗口容量下界 (64)](../../critical-3d-ising-non-gaussian-tangent/work/ope-current.md#combined-lower-bound-without-a-bounded-height-hypothesis)

对任意由 \(N\) 个位置承载且 \(\mu B^2\le1\) 的正场，\(\sum b_x\le\sqrt{N}\)，故 (1) 给
\[
 A_h(B)\le C_\varphi h^2N\chi_R/R^3.                                  \tag{5}
\]
预定网格正处在 (5) 容许常数损失的最小数量级。格点数充分本身不保证有常数损失。

## 细管的对数代价

设任意非负有限支持外场 \(B\) 的方差至多一。在每个整数尺度 \(\ell\le s\le R\)，假设侧长 \(s\) 的格点立方体用 \(C_*R/s\) 个即可覆盖其支撑。这包括半径 \(O(\ell)\)、中心线长度 \(O(R)\) 的弯曲管道。对所有位置、正系数和 \(h\ge0\)，有
\[
 A_h(B)\le \frac{C_{\varphi,C_*}h^2}{1+\log(R/\ell)}.                \tag{6}
\]
当 \(R/\ell\to\infty\) 时，使损失达到固定正数的归一化强度至少须有 \(\sqrt{\log(R/\ell)}\) 阶。

写 \(a=\sum b_x>0\)、\(p_x=b_x/a\)。任一边长 \(\ell\) 的立方体 \(Q\) 内有
\[
 {\rm Var}\left(\sum_{x\in Q}p_x\sigma_x\right)
       \ge c\,\frac{\chi_\ell}{\ell^3}\left(\sum_{x\in Q}p_x\right)^2.
\]
用包含 \(Q\) 及其 \(\ell\) 邻域的侧长 \(O(\ell)\) 立方体自旋和作 Cauchy–Schwarz 即得，分子中的每个协方差行和至少 \(\chi_\ell\)，分母的方差至多 \(C\ell^3\chi_\ell\)。将支撑分配给 \(\ell\) 尺度的覆盖盒，即使盒相交也只给每点分配一次。由于所有协方差非负，求和得到 \({\rm Var}(B)/a^2\ge c\chi_\ell/(\ell^2 R)\)。

另由各尺度覆盖盒内的概率质量平方和，\(J_s=\sum_{|x-y|_\infty\le s}p_xp_y\ge c s/R\)。MMS 下界与分部求和给
\[
 \frac{{\rm Var}(B)}{a^2}
 \ge q(3R)J_R+\sum_{s=\ell}^{R-1}\big[q(3s)-q(3s+3)\big]J_s
 \ge \frac cR\left[\ell q(3\ell)+\sum_{s=\ell+1}^{R}q(3s)\right].
\]
这一不等式中的 \(J_s\) 表示源对的接近概率。为看出对数，沿整数尺度求和：
\[
 \frac{\chi_R}{R^2}\sum_{s=\ell}^R\frac1s
 \le C\sum_{s=\ell}^R\frac{\chi_s}{s^3}
 \le C'\left[\frac{\chi_\ell}{\ell^2}
                  +\sum_{j=\ell+1}^R q(j)\right].
\]
左边来自滑动红外比较；右边将 \(\chi_s\) 写为 \(\chi_\ell\) 加上更多壳层，每层至多 \(Cj^2q(j)\)。在最后的 \(q\) 和中，直至 \(3\ell+3\) 的项由 \(C\chi_\ell/\ell^2\) 控制，因为 \(q(\ell)\le C\chi_\ell/\ell^3\)；更远项由常数倍的 \(\sum_{s=\ell+1}^R q(3s)\) 控制。上面两条方差下界合起来，再用一次 \(\chi_\ell/\ell^2\ge c\chi_R/R^2\)，得到
\[
 \frac{{\rm Var}(B)}{a^2}\ge c\,u_R^2[1+\log(R/\ell)].
\]
最后 \(\mu(YB)\le C_\varphi u_R a\)，代入 (1) 即得 (6)。

因此弯曲细线及其移动位置无法在有界强度提供所需的衰减。预定平面则保留了全部已知的原四阶幅度。余下待证量已可只在这个特定的稀疏平面外场上表述：在同一表面尺度集合内，是否存在无界子列，使固定 \(h>0\) 的 \(A_h(B_R)\) 有统一正下界？
