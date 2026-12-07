# 一次原格高磁化尾部记录强迫非高斯到自由场的尺度流

固定非零非负紧支光滑测试 $f$。设 $X_R=X_{1/R}$ 是原临界自由态的方差归一磁场，$\Lambda_R(t;f)=\log E e^{tX_R(f)}$。以下三条等价：

1. 有 $R_i,t_i\to\infty$、$t_i^{2/5}=o(R_i)$ 使 $\Lambda_{R_i}(t_i;f)\le C t_i^{6/5}$，其中 $C$ 固定。
2. 有 $R_i,T_i\to\infty$、$T_i^2=o(R_i)$ 使 $\Pr\{X_{R_i}(f)>T_i\}\le e^{-cT_i^6}$，其中 $c>0$ 固定。
3. 原模型有一条场切线 $\nu$，其单位正磁场的体积压力 $p_\nu(1)$ 有限，且其二点 Källén–Lehmann 质量测度在质量零处有正原子。这里 $p_\nu$ 是[从这条场自身的任意大盒定义的压力 (1)](bulk-magnetic-profile.md)。

这样的 $\nu$ 是**非高斯场**，而其全部大尺度伸缩 $\mathcal R_s\nu$ 在 $s\to\infty$ 时趋于原窗归一化的**无质量高斯自由场**。因此条件 1 或 2 中任何一种实际记录都足以严格否定题面唯一性。条件对一枚 $f$ 成立，就对每枚这样的测试成立。证明使用原格场、FKG、GHS、滑动红外磁化率比较及任意切线的正质量谱表示；无需原四点的反泡图估计，也无需先有协方差正则变化。[模型与伸缩接口](../input/foundation.md) · [任意切线的正谱与自由场刚性](../../critical-3d-ising-uniqueness-source-flow/work/relative-momentum-profile.md)

## 同一个格距上的尾概率和压力

条件 1 用 Chernoff 界，取 $T_i=2(C+1)t_i^{1/5}$，即得条件 2。反向固定 $T,R$，设该尾概率至多 $e^{-D}$、$D=cT^6$。取 $t=D/(8T)$。若 $\Lambda_R(t;f)>D/4$，连续性给 $0<h<t$ 使 $\Lambda_R(h;f)=D/4$。GHS 在正源上给 $\Lambda_R(2h;f)\le4\Lambda_R(h;f)$。对 $e^{hX_R(f)}$ 用 Paley–Zygmund，至少以 $\frac14e^{-D/2}$ 的概率有
$$
               X_R(f)\ge [D/4-\log2]/h > T
$$
（$D$ 充分大）。这和记录矛盾。因此 $\Lambda_R(t;f)\le D/4=O_c(t^{6/5})$，且 $t^{2/5}\asymp_c T^2$。这个转换只需一个阈值的概率上界。

## 从实源选出一个内尺度

现在假设条件 1，写 $R=R_i$、$L=t_i^{2/5}$、$r=R/L\to\infty$、$H_u=\sum_{|x|\le u}G(x)$、$b_u=b(1/u)$，令 $\alpha_i=t_i b_R/b_r$。原窗方差比较、固定倍率倍增和滑动红外界给
$$
 \alpha_i\asymp L\sqrt{H_r/H_R},\qquad H_R/H_r\le C L^2,\qquad
                           \alpha_i\ge c_0>0.                           \tag{1}
$$
立方磁化率与球磁化率在此仅用于常数比较。在 $f$ 有正下界 $\gamma$ 的固定开盒中排入边长 $\lfloor s r\rfloor$ 的不交格立方；对任意固定 $s\ge1$，充分晚时可取至少 $c_f (L/s)^3$ 枚。各盒原指数均由 $r$ 而非 $R$ 归一。其余非负源可舍去，盒间 FKG 和条件 1 给
$$
 \log E\exp\{\gamma\alpha_i\, b_r\!\sum_{x\in [0,\lfloor sr\rfloor)^3}\sigma_x\}
 \ \le C_f s^3.                                                         \tag{2}
$$
常数与固定的 $s$ 无关，允许足够晚的阈值依赖 $s$。在 $s=1$ 时，锐盒归一磁化的方差有统一正下界。用对称性和 $\cosh z\ge1+z^2/2$，由 (2) 得 $\alpha_i\le C_f'$。回代 (1) 得
$$
 H_R/H_r\asymp L^2,\qquad
 c s^2\le H_{sr}/H_r\le C s^2\quad(1\le s\le L),                     \tag{3}
$$
其中第二个下界来自 $H_R/H_{sr}\le C(L/s)^2$。

在内尺度 $r$ 抽一条场律收敛子列，极限记为 $\nu$。由 (1) 可把 (2) 的场强统一减为 $\gamma c_0$，然后对每个固定 $s$ 取内尺度极限。用[锐盒的二阶逼近及指数矩](bulk-magnetic-profile.md)得到 $\Lambda_\nu(\gamma c_0\mathbf1_{sQ})\le C_f s^3$。故 $p_\nu(\gamma c_0)<\infty$，由 GHS 亦有 $p_\nu(1)<\infty$。这是用一个外尺度的真实磁源支付内切线上**所有**大盒的体积压力。

以 $H_\nu(s)$ 表示切线二点位移测度在半径 $s$ 球内的质量。正半径球面均无极限质量，(3) 给 $c s^2\le H_\nu(s)/H_\nu(1)\le C s^2$ 对所有 $s\ge1$ 成立。切线的接触原子质量为 $b$，正则核为 $\int e^{-m|x|}\rho(dm)/(4\pi|x|)$。直接积分有
$$
 H_\nu(s)/s^2=b/s^2+\int k(ms)\rho(dm),\qquad
                   k(x)=\int_0^1 u e^{-xu}\,du .
$$
在 $s\ge1$ 用 $k(m)$ 支配，该权对 $\rho$ 可积。故右端趋于 $\rho(\{0\})/2$，由 (3) 严格为正。这证明条件 3。注意这里的零质量原子贡献长程 $1/|x|$ 尾，与位移原点处的接触原子 $b$ 不同。

## 这条内切线的红外极限

正质量零原子使 $H_\nu(s)\asymp s^2$，锐盒和原光滑窗在大尺寸 $s$ 的磁化方差均 $\asymp s^5$。若 $\nu$ 自身为高斯场，则每体积的对数矩母函数至少按 $s^2$ 增长，与 $p_\nu(1)<\infty$ 矛盾。一般地，若 $\nu$ 含独立的高斯加项而它的协方差在该正盒上的方差是超体积的，Jensen 用于其独立中心化余项亦给同一矛盾。

另一方面，在全部 $s\to\infty$ 上，把位移推前至单位尺度并除以 $s^2$。其在每枚半径 $v>0$ 的球中的质量趋于 $\rho(\{0\})v^2/2$；旋转不变即得正比于 $1/|x|$ 的无接触核。按原光滑窗归一固定系数。$\mathcal R_s\nu$ 的每个场律聚点仍在原切线集中，Coulomb 协方差的原场刚性迫使其为同一个无质量高斯自由场。于是所选两条场律确实不同，且有确定的伸缩方向；全部固定混合矩随之收敛。[端点刚性及原窗校准](ball-variance.md)

最后由条件 3 构造条件 1 的记录。写 $V_\nu(s)=E_\nu X(\psi(\cdot/s))^2$、$t_s=\sqrt{V_\nu(s)}\asymp s^{5/2}$。在外切线 $\mathcal R_s\nu$ 上，$t_s$ 强度下 $f$ 的对数矩母函数就是 $\Lambda_\nu(f(\cdot/s))$。以恒定正场的大盒盖住该源，有限体积压力 (1) 给 $\Lambda_\nu(f(\cdot/s))\le C_f s^3=O_f(t_s^{6/5})$。先取实现 $\nu$ 的内半径 $r_j\to\infty$。对每个固定 $s$，实际外半径 $s r_j$ 的场律趋于 $\mathcal R_s\nu$，实指数矩也收敛。令 $s\to\infty$ 并逐个选足够晚的 $j$，便得到所需 $R_i=s_i r_{j(i)}$，同时 $t_{s_i}^{2/5}/R_i\to0$。$j(i)$ 还可选到使这个外半径序列的零场极限本身就是无质量高斯自由场。

推论是：若题面全场唯一，则对每枚上述真实磁源，在 $R,t\to\infty$、$t=o(R^{5/2})$ 时必有 $\Lambda_R(t;f)/t^{6/5}\to\infty$；在 $R,T\to\infty$、$T=o(\sqrt R)$ 时必有 $-\log\Pr(X_R(f)>T)=o(T^6)$。这比[先固定一条切线再取高阈值](sixth-tail.md)多控制了实格距与阈值同时移动。是否存在条件 1 的有限型记录仍是原格点上的开放问题。

## 有限型记录可落入的磁强范围

另采用[原四点反泡图与 Yukawa 展开导出的两起点界 (2)](bubble-coulomb-loss.md)。仍用上文 $L=t^{2/5}$、$r=R/L$。写 $B_r=\sum_{|z|\le r}G(z)^2$、$c_r=H_r^2/[(4\pi/3)r^3 B_r]$。由 (3) 的两端下界及所引式 (2)，每条条件 1 的记录都必须满足
$$
                              L c_r\le C_f' .                           \tag{4}
$$
此处常数也依赖压力记录的上界。这给上述非高斯内切线附加了 $c_r\to0$ 的原尺度性质。按各自泡图方差归一化，该内尺度上两个独立原自旋副本的重叠场趋于白噪声；这与同尺度**磁场**的非高斯性可以同时成立。[原重叠白噪声分支](../../critical-3d-ising-conformal-limit-phase-2-session-6/work/replica-overlap-normalization.md)

(4) 还排除了一整段实际源强。固定一个足够大的起点，应用同一两起点界，得 $H_u\le C u^{2-\eta}$；必要时降低 $\eta$ 使 $0<\eta<1/2$。原格 MMS 给 $G(z)\le C(1+|z|)^{-1-\eta}$。对 $1\le v\le r$ 分割平方和，内球用此幂上盖，外部去掉一个 $G$ 因子，得
$$
       B_r\le C[v^{1-2\eta}+H_r v^{-1-\eta}]
          \le C' H_r^{(1-2\eta)/(2-\eta)}.
$$
末步取 $v=\min(r,H_r^{1/(2-\eta)})$，截到 $r$ 时没有外部项。由原全尺度 $H_r\ge c r^{4/3}$，故 $c_r\ge c r^{-\beta}$，其中 $\beta=3-4/(2-\eta)\in(0,1)$。于是 (4) 给 $L\le C_f' r^\beta$。令 $\gamma=\beta/[2(1+\beta)]<1/4$。条件 2 若成立，同尺度的阈值必须有 $T_i\le C R_i^\gamma$，因为从尾记录到压力记录的转换保持 $L\asymp_c T_i^2$。因此在
$$
      T/R^\gamma\to\infty,\quad T=o(\sqrt R),
      \qquad\hbox{或}\qquad
      t/R^{5\gamma}\to\infty,\quad t=o(R^{5/2}),
$$
分别无须任何唯一性假设，就有 $-\log\Pr(X_R(f)>T)=o(T^6)$ 或 $\Lambda_R(t;f)/t^{6/5}\to\infty$。这些有限尺度强度界继承本节所引的原四点估计的研究地位。开头三条的等价性不依赖该输入。
