# 从一条内切线的磁压控制任意更大原尺度的精确磁化

取真实格点半径 $r_i,L_i\to\infty$，$R_i=r_iL_i$，$V_i=L_i^3$，$\alpha_i=b_{R_i}/b_{r_i}$。在 $1/r_i$ 的原光滑窗归一化磁场趋于 $\mu$，设 $p=p_\mu$ 为其内禀均匀磁压。固定互不交的半开立方 $Q_1,\dots,Q_d$，以 $k_{R_i}$ 表示外尺度读数按其原奇偶格胞体积归一化的密度。若 $y_i$ 是允许值且 $\rho_i=y_i/(\alpha_iV_i)\to\rho$，则
$$
 \limsup_i -V_i^{-1}\log k_{R_i}(y_i)
 \ \le\ I_\mu(\rho):=\sum_j |Q_j|p^*(\rho_j/|Q_j|).                  \tag{1}
$$
$L_i$ 相对于 $r_i$ 可任意增长。界在 $\rho_i$ 的紧集上一致，取右侧为 $I_\mu(\rho_i)$。这条单向界只读取实际内尺度的切线，未设原格热力学磁压有上界。若 $p(h)$ 对每个 $h\ne0$ 都无穷，约定 $p^*(u)=0$；于是 (1) 恢复[任意正负联合点的零体积费用及两条场律](joint-point-crossover.md)。有限压时，即使 $p$ 在零处有尖点，各符号区域也有上述切线体积费用上盖。

## 一枚胞能在真边界下提供哪些磁化

均按 $b_{r_i}$ 记磁化。在边长 $\lfloor Dr_i\rfloor$ 的原格立方固定全部外部自旋 $\eta$，写 $Y$ 为其磁化，$F_\eta(t)=D^{-3}\log E_\eta e^{tY}$。固定实密度区间 $[-A,A]$。对任意小的 $\epsilon,\delta>0$，可取充分大但固定的 $D$，使对所有充分晚 $i$，除去概率 $\delta$ 的环境，同时对该区间任一 $u$ 有
$$
 \Pr_\eta(|Y/D^3-u|\le\epsilon)
               \ge \exp[-D^3(p^*(u)+C_A\epsilon)].                   \tag{2}
$$
有限压情形，[原条件磁压的体积极限 (2)](signed-cavity-pressure.md)在每个固定 $t$ 给 $F_\eta(t)\to p(t)$ 依概率（先 $i$ 后 $D$）。可使凸函数在任意固定紧区间上一致接近：先在稍大区间选一个有限细网，网值的共同上、下界由凸性在内区给统一斜率界，再用 $p$ 连续性。选 $H$ 使 $p(\pm H)>H(A+1)+2$，因 $p$ 超线性。好环境上 $F_\eta(t)-tu$ 在 $[-H,H]$ 的极小点 $\theta$ 落在内部，且 $F_\eta'(\theta)=u$，$\theta u-F_\eta(\theta)\le p^*(u)+\epsilon$。任意实倾斜和任意边界，Ding–Song–Sun 对条件二点的上盖与滑动红外给 $\operatorname{Var}_{\eta,\theta}Y\le CD^5$。条件均值恰为 $D^3u$，故倾斜概率在上述区间中至少 $1/2$（增大固定 $D$）。撤倾斜付 $D^3[p^*(u)+(H+1)\epsilon]$ 和常数，即得 (2)。[实场条件方差界](bounded-field-cell.md)

若 $p$ 无穷，改取固定很小的 $H>0$ 使 $H(A+2)\le\epsilon$。由同一条件压力稿的无穷分支，$F_\eta(\pm H)>H(A+1)+2$ 同时成立的概率可任意接近一。又 $|F_\eta'(0)|\le1$ 的概率可任意接近一，因为 $E Y^2\le C D^5$。于是在 $[-H,H]$ 有 $F_\eta(t)\ge-|t|$，上述极小点付出的费用至多 $H(A+1)$。相同的倾斜和撤倾斜给 (2)，此时 $p^*$ 恒为零。单胞结论只需使 $i$ 足够晚，起始点可依赖整个已固定的 $D$。

## 在宏观盒中支付精确费用

在每个 $R_i Q_j$ 内保留一枚外尺度边长很小但固定的立方，体积分数不超过 $\epsilon$；离它至少一格，尽量用上述 $D$ 胞铺满其余部分，胞之间留一格。对齐误差与隔层的体积分数在 $i\to\infty$ 时趋零。给定全部胞及保留盒并集以外的自旋，每胞条件核只读与自己的外邻层，各胞独立。选 (2) 中失效率远小于 $\epsilon/d$，Markov 给以高概率每组至多 $\epsilon$ 比例的坏胞。在保留盒用[外尺度条件密度区间](positive-box-sector.md)；以共同高概率，各组外尺度读数在某个有界 $z_j^*$ 附近固定半径 $a_0$ 的相容格点上均有条件密度 $\ge c_\epsilon$。这些常数可依赖保留盒的大小，先固定 $\epsilon$ 后使用。

揭示所有坏胞。记 $n_j$ 为第 $j$ 组好胞数，已揭示的磁化与暂按 $z_j^*/\alpha_i$ 填写的保留盒之和记作 $W_j$（内尺度单位）。除去小概率样本，可以同时要求
$$
 \left|n_j D^3/V_i-|Q_j|\right|\le C_Q\epsilon,\qquad |W_j|\le C_Q\epsilon V_i .
$$
后一项即使好胞的选择依赖外边界也成立。把已揭示部分写为原盒总量减去全部好胞和原保留盒；其绝对值期望由 $C_Q L_i^{5/2}+C_Q V_i/\sqrt D+C_\epsilon/\alpha_i$ 上盖。中项用所有候选胞的 $E|Y|\le CD^{5/2}$，无须跨胞独立。原保留盒的外尺度绝对磁化均值有界，临时中心也有界；可在好环境事件上用此估计。滑动红外给 $cL_i^{-5/2}\le\alpha_i\le C L_i^{-3/2}$。先使 $D$ 足够大，再送 $i\to\infty$，即可用 Markov 使联合好事件概率例如至少 $1/2$。

设每个好胞需提供的平均密度为 $v_j=(y_{ij}/\alpha_i-W_j)/(n_jD^3)$。它与 $\rho_{ij}/|Q_j|$ 相差至多 $C_{Q,A}\epsilon$，其中 $\rho_i$ 在给定紧集上。逐个揭示这些胞。在一组中累计读数高于已揭示胞数乘 $D^3v_j$ 时，要求下一胞落入 (2) 中以 $v_j-2\epsilon$ 为心的区间；偏低时改用 $v_j+2\epsilon$。每步可使累计偏差保持在 $[-3\epsilon D^3,3\epsilon D^3]$。由 $p^*$ 的局部 Lipschitz 性（$p$ 超线性；无穷分支为常函数），每胞所需的条件概率下界是
$\exp[-D^3(p^*(\rho_{ij}/|Q_j|)+C_{A,Q}\epsilon)]$。自适应选择不会改变余胞的条件核。最后将偏差换回外尺度，$3\alpha_i\epsilon D^3<a_0$ 最终成立。保留盒提供正确的奇偶点，每组支付的质量至少为 $2b_{R_i}c_\epsilon$。乘起概率并除以真实格胞体积，得 (1)，最后令 $\epsilon\downarrow0$。

## 原均匀磁压给出另一向界

若同一列的原热力学记录 $r_i^3P_{\rm lat}(b_{r_i})$ 有界，抽取后令 $\widehat p(t)=\lim_i r_i^3P_{\rm lat}(t b_{r_i})$。正场 GHS 与凸性确保子列在实紧集上一致收敛，且 $\widehat p\ge p$。则还有
$$
 \sum_j |Q_j|\widehat p^*(\rho_j/|Q_j|)
 \ \le\ \liminf_i -V_i^{-1}\log k_{R_i}(y_i).                        \tag{3}
$$
确实，[原格任意磁源的上盖 (SG1)](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/source-growth.md)将格点分区实压除以 $V_i$ 盖在 $\sum_j |Q_j|\widehat p(\theta_j)+o(1)$ 以下。对固定 $\theta$ 实倾斜，立方盒内实际每点场为 $b_{r_i}\theta_j$。[有界原压力记录下的格点密度上盖 (1)](bounded-field-cell.md)使倾斜后的外尺度密度至多 $C_\theta\alpha_i^{-d}V_i^{-d/2}$，对数为 $O_\theta(1+\log L_i)$。逐格点撤倾斜，先对每个固定 $\theta$ 取下极限，再在实轴上优化即得 (3)。特别在 $\widehat p=p$ 的记录上，任意 $L_i\to\infty$、任意符号目标均得到精确点的完整体积率 $I_\mu$，没有格距与体积之间的速率条件。若在某个密度观察到严格小于 $I_\mu$ 的费用，(3) 则量化原均匀磁压与内禀磁压必须留下的差距。

## 读过全部外自旋后仍能逐点达到同一体积率

令 $\mathcal H_i$ 为各 $R_iQ_j$ 并集外的原自旋，也允许揭示各盒相邻处的一层分界自旋。以 $k_{R_i}^{\mathcal H_i}$ 表示用同一格胞体积计量的条件密度。给定目标密度紧集 $C$，(1) 的一致形式成立于零场外部概率意义：对于每个 $\xi>0$，
$$
 \Pr_0\!\left(\sup_{\rho_y\in C}
   [-V_i^{-1}\log k_{R_i}^{\mathcal H_i}(y)-I_\mu(\rho_y)]>\xi\right)
                  \longrightarrow0,\qquad \rho_y=y/(\alpha_i V_i).
                                                                      \tag{4}
$$
上确界遍历相容的奇偶格点。事实上上述好胞、保留盒和坏胞揭示都可在任意预定的失败概率 $\delta'>0$ 以外取得，只须依次更小地选取单胞失败率、更大地取 $D,i$。已揭示其余部分的 Markov 截断同样做到这点。所有目标共享一个好事件 $G$，只在随后的好胞读数中选择不同符号。以至少 $1-2\delta'$ 的外部概率，有 $\Pr(G\mid\mathcal H_i)\ge1/2$。于是前述点下界对外部条件再平均只付一个因子 $1/2$，消去 $\delta'$ 即得 (4)。

在 $\widehat p$ 有界的记录上，(3) 对上述条件密度也在概率中紧集一致成立。令 $M^{\rm in}=M_{R_i}/\alpha_i$，$Z_\mathcal H(\theta)=E_0(e^{\theta\cdot M^{\rm in}}\mid\mathcal H_i)$，$\Lambda_i(\theta)=\log E_0 e^{\theta\cdot M^{\rm in}}$，以 $k_{\theta,\mathcal H}^{\rm in}$ 表示原格恒定分区场下给定同一外部的密度，单位为内尺度格胞。每个大盒只留一枚固定**内**物理大小的立方，进一步揭示它们以外的全部自旋。由[保留盒条件密度最大值的共同矩界](bounded-field-cell.md)与各保留盒的条件独立性，$\displaystyle E_\theta\sup_z k_{\theta,\mathcal H}^{\rm in}(z)\le C_\theta$，塔式及 Hölder 可去掉额外揭示。按外部边缘的密度变换，有
$$
 E_0[Z_\mathcal H(\theta)\sup_z k_{\theta,\mathcal H}^{\rm in}(z)]
   \le e^{\Lambda_i(\theta)} C_\theta .
$$
故除去概率 $C_\theta e^{-\epsilon V_i}$，**每个**相容点都满足
$\log k_{R_i}^{\mathcal H_i}(y)\le\Lambda_i(\theta)-V_i\theta\cdot\rho_y+\epsilon V_i-d\log\alpha_i$。对 $\rho_y$ 紧集，只需有限组 $\theta$ 达到其 Legendre 下界至 $\epsilon$：$\widehat p\ge p$ 超线性且有限，最优场强在共同紧集，使用有限网即可。这样保留了所有显微格点和外部选择的移动目标。

还有一种无须 $\widehat p$ 假设的匹配。先固定 $L$，沿 $r\to\infty$ 实现有限压切线，再在这条切线上令 $L\to\infty$，[有符号压力 (1)](signed-cavity-pressure.md)给出 $\Lambda_{r,L}(\theta)/V\to\sum |Q_j|p(\theta_j)$，按同样顺序使用保留胞上盖。因此在零场典型的**整份原格外部**上，所有紧密度区的精确点费用在此二次极限中一致趋于 $I_\mu$。前述 (4) 的下界证明也适用于该顺序，或者按对角反证：给定任一违反结论的 $L_j\to\infty$，都可在每个 $L_j$ 上任取充分晚的原格距以实现其内层上极限，同时保持内场收敛。若改以 $b_r$ 的内尺度格胞表示密度，换算的对数差为 $O(\log L)$。特别在假设的共存密度区中，条件于全部外自旋之后仍可以零体积率指定正负磁区。
