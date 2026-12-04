# 一枚完整本色根对独立磁场的线性预测

在三维最近邻临界自由态，按固定非负宽窗 $f$ 的 $f_a f_bG(a,b)/V$ 抽两端，$V=G(f,f)\asymp R^3u_R$、$u_R=\sum_{Q_R}G$。揭出有源颜色自己的完整根 $S$。另取与该报告独立的原自旋场。即使看过全部 $S$ 才选择磁窗和线性系数，剩余平方边际下在 $S$ 观测自旋所能解释的宽窗方差也只有
$$
 E_S\sup_{\substack{|g|\le\mathbf1_{Q_{MR}}\\
               \operatorname{supp}\mu\subset S,\ \mu\ne0}}
     \frac{|\mu^\mathsf T Gg|^2}{V\,\mu^\mathsf T G\mu}
          \le C_M\,\frac{J_R}{B_R},\qquad
     J_R=u_R^2/R^3,\quad B_R=\sum_{Q_R}G^2.                           \tag{1}
$$
$M$ 为任意固定常数。$\mu$ 可带任意符号，观测点可在整枚根的任意远处。系数只依 $S$，不读取第二份自旋后再调系数。对 $p_*>1$ 有带 $C R^{-\zeta}$ 余量的同式；在剩余端点 $q(r)=r^{-3/2+o(1)}$ 时 $J_R/B_R=R^{-o(1)}$，吸收该项即得 (1)。此结果把普通磁容量所付的平方泡确定为这一类线性试验的硬限制。[本色根的局部正容量 (1)–(3)](reflected-root-contact.md#覆盖一枚本色根已经花掉整个平方泡)

## 对任意有号观测比较两个格磁核

用真实轴向磁谱的同格从属参照 $C=F(\mathcal L)$。对有限支撑任意实权有二次型界 $cC\preceq G\preceq C_0 C$，常数与测试的支撑无关。确实，在零附近 $|\widehat G-\widehat C|\le C/|k|$，且 $\widehat C(k)\asymp u_{\lfloor1/|k|\rfloor}\ge c_{p'}|k|^{-p'}$，$1<p'<p_*$。后者用 $F(r^{-2})\asymp u_r$、Duminil-Copin–Panis 的临界下盖与 MMS。离开零后，两个乘子均有有限上盖和正下盖。对 $G$，红外界给上盖；给定偶子格时奇子格各站条件独立且方差 $\ge\operatorname{sech}^2(6\beta_c)$，反向也成立，故全协方差至少为单位阵的一个正倍数。[同格参照、动量误差与格点比值 (1)–(2)](../../critical-3d-ising-lorentzian/work/lattice-magnetic-markov-reference.md) · [谱值与盒行和](separator-dose-rate.md#同一格上保住可变小球的跳跃)

取 $1<p'<\min(p_*,2)$。任意上述 $g$ 有
$$
 \int |\widehat g(k)|^2
       \frac{|\widehat G(k)-\widehat C(k)|^2}{\widehat G(k)}\,dk
                          \le C_M R^{5-p'} .                          \tag{2}
$$
零附近的比值至多 $C |k|^{p'-2}$。在 $|k|\le1/R$ 用 $\|\widehat g\|_\infty\le C_M R^3$，在其外用 Plancherel 给 $\int |\widehat g|^2\le C_M R^3$，即可得到 (2)。因为 $V\ge c R^{3+p'}$，误差能量相对 $V$ 至多为 $C R^{-2(p'-1)}$；这里没有对可事后选择的 $g$ 假设光滑性。对 $\mu$ 以权 $\widehat G$ 用 Cauchy–Schwarz，故只须对 $|\mu^\mathsf T Cg|^2/(\mu^\mathsf T C\mu)$ 给出所需上盖。

对任意有限 $T$，这个比值在 $\mu$ 支撑于 $T$ 时的上确界恰为 $\langle (Cg)_T,C_{TT}^{-1}(Cg)_T\rangle$。对 $g\ge0$，$e_T^g=C_{TT}^{-1}(Cg)_T$ 是从 $g$ 出发的参照游走首次命中 $T$ 的次概率质量，故逐站非负。$C_{TT}^{-1}\mathbf1$ 为非负平衡测度，其总和等于正荷容量 $\operatorname{Cap}_C(T)$；这也可由回返的最后退出分解得到。于是
$$
  \langle (Cg)_T,e_T^g\rangle
     \le \|(Cg)_T\|_\infty^2\operatorname{Cap}_C(T).
$$
对带号 $g$，首次进入核逐站给 $|e_T^g|\le e_T^{|g|}$。若 $T$ 分成若干不交 $T_j$，在 $z\in T_j$ 还有 $e_T^{|g|}(z)\le e_{T_j}^{|g|}(z)$，因为首次进入全部 $T$ 的同一时刻也是首次进入 $T_j$。因此可以逐块按 $(C|g|)$ 自己的磁势平方收费。由二次型比较，$\operatorname{Cap}_C(T_j)\le C\operatorname{Cap}^+_G(T_j)$。在真实精度矩阵上无需预设首次进入的解释或其非对角符号。

## 在整枚根上向外计费

内盒 $Q_{c_0R}$ 取 $c_0$ 足够大以包含 $f,g$ 的全部支撑并留有固定余量。其中 $\sup C|g|\le C_M u_R$，由局部正容量上盖 $E\operatorname{Cap}^+_G(S\cap Q_{c_0R})\le C u_R/B_R$，内盒的归一贡献至多 $C J_R/B_R$。对外面任一壳 $A_r=Q_{2r}\setminus Q_r$、$r=c_0R\,2^j$，给它留出 $Q_{3r}\setminus Q_{r/2}$ 的缓冲。冻结 $S$，向缓冲内所有真空起点求和，[原双真空三访及 Cauchy–Schwarz (3)](reflected-root-contact.md#覆盖一枚本色根已经花掉整个平方泡)给
$$
 B_r\, E_S\operatorname{Cap}^+_G(S\cap A_r)
   \le C \sum_{x\in Q_{3r}\setminus Q_{r/2}}\frac{(Gf)_x^2}{V}
   \le C_M\, r^3 q(c r)^2/h_R,\qquad h_R=u_R/R^3 .
$$
每个目标站的半宽 $r/4$ 盒都在同一缓冲内，$B_{c'r}\asymp B_r$ 的常数固定。$S$ 可先截在任意有限盒，费用不依截断。对该壳 $\sup C|g|\le C_M R^3 q(c r)$，其中 $c>0$ 可固定取得足够小，来自同格参照的逐站相对误差及 MMS。故其归一贡献至多 $C r^3 q(cr)^4/(h_R^2 B_r)$。又有 $q(cr)\le C h_R R/r$：已知 $q(t)/q(s)\le C s/t$ 于 $t\ge s$，且 $q(R)\le C h_R$，有限近壳只需固定倍率的行和。于是各壳费用至多 $C(R/r)J_R/B_R$。遍取全部二幂和 (2) 即得 (1)；有限支撑系数递增取上确界也覆盖所有平方可积的线性观测。

若观测 $k$ 枚本色根的并集，各自按同一宽窗取普通根边际，根之间的依赖可以任意。首次进入并集在每一根上的质量仍不超过单独首次进入该根的质量，重叠站可事前按编号划分。于是 (1) 右侧在各根贡献上乘 $k$，(2) 的格点余项只付一次。在 $J_R/B_R\to0$ 的分支，哪怕 $k=o(B_R/J_R)$，这些原磁根上全体自旋的**最佳线性预测**也只解释消失份额的宽窗方差。

## 线性投影与原色相遇的差

取第二个目标磁窗仍为 $f$。对已经给定的 $S$，真实双真空清除全部碰到 $S$ 的分量，记归一的平均方差损失为 $A_S$。由源分量避开清除的恒等式，$A_S$ 等于一份独立 $ff+0$ 增广根碰到 $S$ 的概率。令 $P_S$ 为同样自旋站集上最佳线性观测的归一方差，等于 (1) 中取 $g=f$ 的逐根上确界。硬清除的平方漂移或其有限剂量预解上盖给 $A_S\ge P_S$。两枚普通本色根直接相交的概率至少为 $d_R/3$，给其中一根增加真空后的概率至多 $d_R$。从而在剩余平方边际
$$
         0\le E(A_S-P_S),\qquad
         \frac{d_R}{3}-C\frac{J_R}{B_R}
                       \le E(A_S-P_S)\le d_R .                       \tag{3}
$$
若 $d_R B_R/J_R$ 沿某列发散，真实命中在首阶上全部由这种线性预测以外的部分传递。若只处在原反泡下盖的量级，(3) 仍允许二者同阶。要取得正常数四点，需在真实命中或其物理多次返回中发现超过这一线性费用的独立供应。[单侧的真实增广界 (4)](physical-arm-encounter.md#给自由体磁腿保留一份完整真空) · [两本色根的直接相交 (1a)](marginal-cell-fusion.md#两枚原本色根的直接相交与近接代价) · [真实清除与确定线性投影](graded-separator-absorption.md#删域噪声及两源抵消)
