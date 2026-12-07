# 所有磁场子列上的同一混合张量候选

[匹配尺度的推导](local-insertion.md)控制了 $\chi_R/R^2\to0$ 时的同一候选。现在用额外的**局部散度修正条件得分**，把核的归一化与物理支撑半径分别选取。下面的构造同时适用于每条实际磁场矩收敛子列、任意固定磁阶，无需选择磁化率分支。得到对称、局部支撑的一次插入混合分布候选及一个有界的 Ward 检验。其散度是否具有目标接触仍未确定。

## 调整有限程得分

沿用[标量混合计算](scalar-mixing.md)的符号。$P_*$ 的原律线性 Wick 部分为 $q\Delta\sigma$，$q\ne0$，平均接触为 $w_*=\mathbb E w_{*,x}>0$。另一个三次条件得分 $D_x$ 的线性部分因立方对称而可写为 $\lambda_D\sigma_x+d\Delta\sigma_x$，其中 $\lambda_D<0$。$d$ 是固定格点系数。对所有足够大的 $R$ 取
$$
 b=\left\lfloor\min\{\sqrt{\chi_R},R^{3/4}\}\right\rfloor,\qquad
 q_R=q\,b^2/\chi_R,\qquad
 \alpha_R=(q_R-q)/\lambda_D,qquad
 S_{R,x}=P_{*,x}+\alpha_R\Delta D_x .                                \tag{1}
$$
$\alpha_R$ 有界。$\Delta D$ 是相邻条件得分平移的有限线性组合，权重和为零，额外的微观半径仅一格。取前稿的径向环形奇核 $k_{b,\nu}$ 及相应 $d_{b,x}$，用 $L_{R,x}=S_{R,x}d_{b,x}/w_*$。各方向与源数共享全部系数。

先对每个 $D_{x+s}$ 在其中心 $x+s$ 积分。环形核保证 $d_{b,x}$ 不依赖被积分的自旋。式 [two-cross-contact.md](two-cross-contact.md) 的两条跨对估计对星形的有限平移一致成立。平移后的接触测试是 $h(ax)f_i(a(x+s))$；它及其一阶导数与 $hf_i$ 的差为 $O(a)$。因此 $\Delta D$ 的常数接触因权重和为零而相消，$P_*$ 的接触仍有单位归一化。沿所有尺度 $b\gtrsim R^{2/3}$、$b\le R^{3/4}$，这里用到输入的 $\chi_R\gtrsim R^{4/3}$。式 (3) 的误差加 $O(a)$ 一致为 $O(R^{-1/3})$。这项误差已含重叠磁源。

得分的线性 Wick 部分严格等于
$$
 q_R\Delta\sigma_x+\alpha_R d\Delta^2\sigma_x .                       \tag{2}
$$
星形外的位移槽只会在乘三次 Wick 部分时产生有界个短程二次收缩，其系数仍为 $O(\chi_{Cb}/b^5)=O(b^{-3})$。吸收全部二次项后，余项在原律下严格为四次 Wick 多项式。其余步骤须一直使用式 (1) 的同一候选。

## 弱极限及有限尺度误差

分别对式 (2) 的两项构造通量。对第一项使用 [local-insertion.md](local-insertion.md) 中的 $U_i+V_i$，乘 $q_R/w_*$。对第二项使用离散 Green 公式两次。记 $B_i(A,B)_x=B_x A_{x+e_i}-A_x B_{x+e_i}$，则
$$
 d_b\Delta^2\sigma=\sigma\Delta^2 d_b
 +\sum_i\nabla_i^-[B_i(\Delta\sigma,d_b)+B_i(\sigma,\Delta d_b)].
$$
第一项的奇核 $\Delta^2 k_b$ 用居中自旋对的路径通量，系数绝对值乘路长的总量为 $O(b^{-4})$。对 $B_i(\sigma,\Delta d_b)$，将第一项的自旋移回 $x$，产生核的额外一阶差分或光滑测试的一阶差分，重排后每点系数绝对值和为 $O_g(b^{-4}+R^{-1}b^{-3})$。对 $B_i(\Delta\sigma,d_b)$ 先同样重排，再把 $\Delta$ 从 $\sigma$ 移到测试乘核上。测试上的一次差分至多 $C_g/R$，核上一次差分将其 $\ell^1$ 界再除以 $b$；由于 $b\le R$，所得系数和仍为 $O_g(b^{-4})$。逐项中心化后，可直接使用[任意固定磁阶的自旋对协方差界](two-cross-contact.md)。这里允许紧支的各张量分量独立取测试函数。完整的二阶拉普拉斯通量预算为 $C_{n,f,g}\chi_R/b^4$，短程收缩通量预算为 $C_{n,f,g}\chi_R/b^3$。两者均趋零：$b\asymp\sqrt{\chi_R}$ 时用 $\chi_R\to\infty$，$b\asymp R^{3/4}$ 时用 $\chi_R\lesssim R^2$。

其余核的归一化现在是 $q_R\chi_R/b^2=q$。因此对同一原律、同一 $R$ 上的任意固定磁源积 $\mathcal F$，有
$$
 \sum_{x,i}g_i(ax)\langle T_{i\nu,R}(x)\mathcal F\rangle
 =\frac{q}{w_*}\sum_i\int g_i(x)K_{i\nu}(t)\,
                         M_R(dx\,dt;\mathcal F)+o(1),                  \tag{3}
$$
其中 $M_R$ 是 [local-insertion.md](local-insertion.md) 的有界归一化二自旋对分布，此处使用式 (1) 的 $b$。$K_{i\nu}=2\partial_i\partial_\nu j+\tfrac12t_i\partial_\nu\Delta j$。误差来自 $O(b/R)$ 的锚点移动、光滑核的有限差分逼近及上面两项消失的通量，均由磁窗的 sup 范数、应力测试的固定有限阶半范数和紧支集控制。

由 (3) 可从**每条实际磁场矩收敛子列**同步再抽取一次，使一个应力与任意固定数目磁源的混合分布收敛，磁场极限保持原值。径向核给出极限张量的对称性。每个格点插入可测于物理半径 $O(b/R)$ 的球，对两个应力的反射范数和重构为 OS 算符仍无结论。该归一化也允许张量的磁混合极限为零。

## 剩下的平移等式

对 $\mathcal F=FG$，式 (3) 中的 $M_R$ 可改为 $M_R^c$，即将 $\langle(\sigma_x\sigma_{x+v}-G(v))FG\rangle$ 换成 $\kappa_4(\sigma_x,\sigma_{x+v},F,G)$。证明与前稿相同：两个磁腿在位移 $v$ 上的变化均为 $O(b/R)$（各自以 $u_R$ 为单位），常数项被 $\int K_{i\nu}=0$ 消去。于是这个候选的两源平移 Ward 等式正是
$$
 -\frac{q}{w_*}\sum_{i,\nu}\int(\partial_i h_\nu)(x)K_{i\nu}(t)\,
                    M_R^c(dx\,dt;FG)
 \longrightarrow
 \sum_\nu\big[\langle\Phi(\partial_\nu(h_\nu f))\Phi(g)\rangle+
                \langle\Phi(f)\Phi(\partial_\nu(h_\nu g))\rangle\big]. \tag{4}
$$
该检验覆盖一般紧支 $h$。两个磁窗分居不同区域时，可取无散度紧支位移场，在一窗附近作固定平移而在另一窗附近为零。此时右侧是可由磁二点函数读出的相对平移，左侧只剩 $t$ 方向上的二阶球谐分量。按 switching，$M_R^c$ 是原生双电流连接概率乘原二点权重的带符号平均，因此要估计的是这个概率在指定位移方向上的变化。若目标接触非零而该方向分量趋零，(4) 会留下恰好等于目标接触的差额。现有估计给出左侧一致有界；其符号、数值和普遍归一化尚未证出。高磁阶已有同一场的接触与插入界，完整散度匹配仍待完成。
