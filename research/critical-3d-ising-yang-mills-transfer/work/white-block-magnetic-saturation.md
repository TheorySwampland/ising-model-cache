# 在临界白块的增长尺度同时读取两项磁响应

取三维最近邻、单位耦合的精确临界无限体积自由态。用边长 $R$ 的立方，取其中所有白站为 $W$，$Y=\sum_{i\in W}\sigma_i$，$V=E_0Y^2$。只对这些白站给场 $H=T/\sqrt V$，其中 $T>0$ 预先固定；记全格的实际磁化为 $m_i$。所有格键保持原值。取 $u_R=\sum_{Q_R}G_c$，则 $V\asymp R^3u_R$。固定倍数的半径与边长在下文只改变常数。这个磁源可取 [临界白磁功 (7)–(10)](critical-white-spin-work.md) 所用的普通白窗；有界且下界为正的逐站权同样适用。

## 铺满原窗口的停止分割

把原立方按各坐标连续均分，取整时每轴边长至多差一。用 $C$ 记一枚子立方中的白站，$S_C=\sum_C\sigma_i$、$m_C=E_H S_C$。在同一场与零场各测一次，写
$$
 r_C=\frac{\operatorname{Var}_0S_C-\operatorname{Var}_HS_C}{m_C^2},
 \qquad
 1-r_C=\frac{E_HS_C^2-E_0S_C^2}{m_C^2}.                             \tag{1}
$$
若所有临界子列高斯，对每个充分大的 $R$ 存在只按这组原格读数选择的分割 $\mathcal C_R$，其白站互不重复并铺满 $W$，而且
$$
 \inf_{C\in\mathcal C_R}\mathrm{side}(C)\longrightarrow\infty,\qquad
 \sup_{C\in\mathcal C_R}\frac{\mathrm{side}(C)}R\longrightarrow0,
 \qquad c_T\le r_C\le \tfrac12\quad(C\in\mathcal C_R).                \tag{2}
$$
故每块中未截断二矩的实际增加、截断二矩的实际损失，都按该块自己的磁化平方支付一份固定的量。每个比值的分母可直接由真实磁化测取。在每一块都可从两个和式中同时剔除相互距离小于 $\epsilon_T\,\mathrm{side}(C)$ 的白站对，两项所留的量仍各至少是 $c'_T m_C^2$。两项允许由不同站对供应。

为证，记 $\Gamma_H$ 为有场截断两点。Ding–Song–Sun 的有号场差定理给 $\Gamma_0-\Gamma_H\succeq0$，各元由 GHS 非负，对角为 $m_i^2$。故存在单位向量 $v_i$，满足
$$
 \langle v_i,v_j\rangle=\frac{G_c(i,j)-\Gamma_H(i,j)}{m_i m_j},
 \quad 1-\langle v_i,v_j\rangle
       =\frac{E_H(\sigma_i\sigma_j)-G_c(i,j)}{m_i m_j},\quad
 r_C=\left\|\frac1{m_C}\sum_{i\in C}m_i v_i\right\|^2 .              \tag{3}
$$
具体是对 $m_x(g+H)+m_x(H-g)\le2m_x(H)$ 在有号 $g=0$ 处求二阶，再沿正场路径积分。$F_i=E_0(\sigma_iY)\asymp u_R$ 于母盒及一格邻层，由内八分立方、宇称的一格平移和 MMS 得到。同一正源的混合 Lee–Yang 下盖给 $H F_i/(1+H^2V/2)\le m_i\le HF_i$，因为 $-\kappa_4(\sigma_i,Y,Y,Y)\le3F_i V$。每个子块的磁化因而与 $H u_R |C|$ 一致可比。特别，当父块边长充分大，每个子块的磁化份额至少为固定 $p_T>0$。在 (3) 中合并这八个正平均，各对内积均非负，故任一子块 $C$ 与其父块 $C'$ 有 $r_{C'}\ge p_T^2 r_C$。[有号外场差定理](https://arxiv.org/abs/2107.09243) · [实际白块方差与有限场 Gram (5b)](white-spin-magnetic-work.md)

给出可以逐半径读取的两端限制。写 $D_R=-\kappa_4(Y,Y,Y,Y)/V^2$，$d_{Ks}$ 用固定大倍、覆盖边长 $s$ 的原临界白块的光滑正窗。令 $\xi_R$ 为母盒及一格邻层所有最近邻 $i,j$ 的
$$
 \frac{\operatorname{Cov}_0(\sigma_i\sigma_j,Y^2)}{2F_i F_j}
$$
的最大值。$\xi_R\to0$：按 $E_0(\sigma_i\sigma_x)E_0(\sigma_j\sigma_y)$ 取两外白端，这个比就是两个近根分离的概率。只要外端都走出事先固定的远盒，两份原临界有源流的有限接通见证就给统一的上盖。外端在半宽 $L$ 的近盒的质量至多 $C u_L/u_R$，与近根在母盒的位置无关。先令 $R\to\infty$，再扩大有限见证。这一步使用的是两外端都远时的局部极限。[实际近根接通与所有远端的量词 (2)](../../critical-3d-ising-lorentzian/work/current-ergodic-intersection.md) · [固定宽窗的近根见证 (5)](../../critical-3d-ising-free-tangent/work/thermal-window-rigidity.md)

对最近邻的未截断磁化增量，场中逐键热响应的原两根表示给 $E_H(\sigma_i\sigma_j)-G_c(i,j)\le (H^2/2)\operatorname{Cov}_0(\sigma_i\sigma_j,Y^2)$。用 $m_i\gtrsim_T HF_i$ 及 (3) 的 Hilbert 空间三角不等式，任一边长 $s$ 的子块均有
$$
 1-C_Ts^2\xi_R\le r_C\le
 C_T\left(\frac R s\right)^3\frac{u_s}{u_R}
                  \sqrt{d_{Ks}\,D_R}.                                \tag{4}
$$
路径可沿子块内部黑白交替，取整的端点至多多用固定数目的格步。证上侧时，两源加真空的根 $K$ 给 $G_c(i,j)-\Gamma_H(i,j)=G_c(i,j)E(1-e^{-2\Phi_K(HY)})$。删根磁功 $\Phi_K(HY)$ 至多 $H^2$ 乘删根前后零场方差之差的一半；在零场求二阶识别出该平均恰给 $-\kappa_4(\sigma_i,\sigma_j,Y,Y)/[2G_c(i,j)]$。所以方差损失至多 $H^2[-\kappa_4(S_C,S_C,Y,Y)]/2$。四槽 Hölder 再以母窗四阶和覆盖任意平移子块的小探针作上盖；$\operatorname{Var}_0 S_C\lesssim s^3u_s$，$m_C\asymp_T Hs^3u_R$，即得右式。[逐根磁功与删域方差 (2)–(3)](warm-root-distant-field.md) · [同窗校准及四槽输运](critical-white-spin-work.md) · [实场的逐键上盖 (2)](field-work-flow.md)

令 $c_T=p_T^2/2$。从根开始分割，每条分支在 $r_C\ge c_T$ 的首次停止。母块由 (4) 在全高斯时低于阈值；每个固定比例的大块同样如此，在小于充分小的固定倍 $\xi_R^{-1/2}$ 的尺度则已越过阈值。故首次停止一定发生，所有父块都足够大，父子比较给 $r_C<1/2$。更定量地，停止边长 $s$ 满足
$$
  s\ge c'_T\xi_R^{-1/2},\qquad
       (s/R)^3\,u_R/u_s\le C_T\sqrt{d_{Ks}D_R}.                     \tag{5}
$$
首式使用停止块本身的 $r_C\le1/2$。由于 $d_{Ks}$ 有界，$s/R\lesssim_T D_R^{1/6}$；若 $q(r)\asymp r^{-3/2}(\log r)^\alpha$、$\alpha>0$，则 $u_s/u_R\lesssim(s/R)^{3/2}$，得到 $s/R\lesssim_T D_R^{1/3}$。最后 (3) 中每对贡献介于零与 $m_i m_j$ 之间。白站磁化在该块内可比，近于 $\epsilon s$ 的对至多占 $C_T(\epsilon+s^{-1})^3$，分别从式 (1) 两项中扣去即得远端结论。

## 不施场时，一个实际大磁化事件如何分布到增长白块

另只在普通临界零场取样。写 $d=D_R$、$U=Y/\sqrt V$。将盒各轴等分成 $k$ 段，$\alpha_C=E_c(S_CY)/V\asymp k^{-3}$。若 $d\to0$，取
$$
    t=[d^{-1}\log(1/d)]^{1/4},\qquad
    k^3=o\!\left([d\log(1/d)]^{-1/2}\right).
$$
条件于真实报告 $Y\ge t\sqrt V$，所有这些确定的白胞同时满足
$$
     \max_C\left|\frac{S_C}{\alpha_C Y}-1\right|
                          \ \longrightarrow 0\quad\text{依概率}.      \tag{5a}
$$
例如可取 $k=\lfloor d^{-\gamma}\rfloor$、任意固定 $\gamma<1/6$。每个读数是白胞内实际带号的自旋和。阈值与各胞原两点预测由同一未改态标定；在这份条件律中若有预定正比率的报告至少一胞系统性欠占，就排除全高斯。

对任何逐站权 $0\le Z\le Y$，置 $\alpha=E_c(ZY)/V$、$F=(Z-\alpha Y)/\sqrt V$。此时 $E_c(FU)=0$、$E_c F^2\le\alpha$。$0\le b\le a$ 时 $aU\pm bF$ 的各站权非负，GHS 给其对数矩至多 $(a^2+\alpha b^2)/2$。取 $a=t$、$b=\epsilon t$、$0<\epsilon<1$，得到
$$
 \Pr(U\ge t,\ |F|\ge\epsilon\alpha U)
              \le 2\exp[-t^2/2-\epsilon^2\alpha t^2/2].              \tag{5b}
$$
分母还需准确到对数费用。写 $K(\lambda)=\log E_c e^{\lambda U}=\sum_j\log(1+p_j\lambda^2)$，$\sum p_j=1/2$、$\sum p_j^2=d/12$。取 $K'(\lambda)=t$，则 $\lambda=t+O(dt^3)$、$K''(\lambda)=1+O(d\lambda^2)$，因 $dt^2\to0$。在真实 $\lambda$ 场，中心化 $U$ 对方差 $K''(\lambda)$ 的正态律的 Kolmogorov 距离至多 $C d^{1/4}$。为见此，取 Fourier 截止 $L=c d^{-1/4}$。在 $|s|\le L$，各因子的复分母满足 $|1+p_j(\lambda+is)^2|\ge c'(1+p_j\lambda^2)$，故 $|K'''(\lambda+is)|\le C d(\lambda+|s|)$。从二阶 Taylor 式得到两特征函数之差至多 $C d(\lambda|s|^3+s^4)e^{-c's^2}$；此处 $d(\lambda L+L^2)=o(1)$。Esseen 平滑给所述界。以上也可先在包含磁窗的偶环面求证再自由耗尽，Lee–Yang 磁窗的参数在固定 $R$ 取热力学极限。

因此 $\lambda$ 场下区间 $[t,t+C_1 d^{1/4}]$ 的概率至少 $c_1d^{1/4}$。撤场并用 $K(\lambda)\ge\lambda^2/2-d\lambda^4/24$ 得
$$
       \Pr_c(U\ge t)\ge \exp[-t^2/2-C\log(1/d)].                    \tag{5c}
$$
把 (5b) 除以 (5c)，对全部白胞并界。所选 $k$ 使最小的 $\alpha_Ct^2$ 压过 $\log(1/d)+\log k$，证 (5a)。本段只条件化原态的一次磁量，不需要将一个温度下的尾事件搬到另一温度。[磁窗 Lee–Yang 谱及 Fourier 平滑的相关用法](warm-field-cluster-size.md)

这些正磁化也可在**原零场自由 FK** 的真实簇上区分。若某簇在母窗 $W$ 内的白足迹直径至多 $s$，将其对胞 $C$ 的有号贡献归入 $S_{\rm small}(C)$。对 $1\le s\le\mathrm{side}(C)$、$L\ge1$ 有
$$
   \Pr_c\{|S_{\rm small}(C)|\ge L\sqrt{|C|u_{2s}}\}
                                   \le C_1e^{-c_1 L}.                 \tag{5d}
$$
把 $C$ 分成边长约 $s$ 的小格胞 $j$。每个所留簇的白足迹至多交固定个小胞，故给定 FK 后该部分的符号方差至多 $C\sum_j E(S_j^2\mid {\rm FK})$。对 $p\ge1$，条件 Jensen、原零场 GHS 与 Minkowski 给此上盖的 $L^p$ 范数至多 $C p\sum_j\operatorname{Var}_c S_j\le C p|C|u_{2s}$。再用给定 FK 后各整簇的独立公平号，得 $S_{\rm small}(C)$ 的 $L^{2p}$ 范数至多 $Cp\sqrt{|C|u_{2s}}$，即 (5d)。

当 $k^3t^2u_{2s}/u_R\to0$，把 (5d) 用于阈值 $\epsilon\alpha_Ct\sqrt V$，所得负指数远大于 $t^2$。除以 (5c) 再对所有白胞并界，给定同一未改态事件 $Y\ge t\sqrt V$ 后，每一胞都满足 $|S_{\rm small}(C)|=o_P(\alpha_C Y)$，此处误差对全体胞同时成立。于是 (5a) 中各胞的正磁化必须由母窗白足迹直径超过 $s$ 的实际原簇承担。不同胞可由不同簇供给。正对数幂支可取 $k=\lfloor d^{-\gamma}\rfloor$、$s=\lfloor R d^\nu\rfloor$，其中 $\gamma<1/6$ 且 $\nu>1/3+2\gamma$；从 $d\ge R^{-o(1)}$ 知 $s=R^{1-o(1)}$。

## 增长胞的两项响应可以都由固定宏距的场传入

对 (2) 的每个停止胞 $C$，把它中心周围半宽 $b\ge 3s$ 立方中的白场全部撤去，仍保留母窗其余白站的 $H=T/\sqrt V$。记剩余磁源为 $Y_{\rm out}$，撤场前后的磁化、未截断二矩及方差分别比较。在插值中 GHS、GKS 给
$$
 0\le -\partial_{h_l}\Gamma(i,j)
   =m_i\Gamma(j,l)+m_j\Gamma(i,l)-\operatorname{Cov}(\sigma_i\sigma_j,\sigma_l)
       \le m_iG_c(j,l)+m_jG_c(i,l).
$$
同一上盖适用于非负的 $\partial_{h_l}E(\sigma_i\sigma_j)$。所以撤场使 $m_C$ 的相对改动以及两种二矩各自的改动除以原 $m_C^2$ 均至多 $C_Tu_{2b}/u_R$。只要 $u_{2b}/u_R$ 足够小，两项 (1) 的实量在撤场后仍各至少 $c'_T m_C^2$。

在正对数幂支，$b=\lfloor c_*R\rfloor$ 可用同一个充分小固定 $c_*>0$，因为 $u_{2b}/u_R\lesssim c_*^{3/2}$，而全部停止宽度 $s=o(R)$。取靠近胞中心的偶宇称站，以偶整数半径 $\asymp s$ 的 $\ell^1$ 球面 $\Sigma_C$ 隔开整胞和全部剩余磁场。它全白，只有 $O(s^2)$ 站。原零场与远场实验在这张壳**给定同一壁号**时的内部律完全相同。设 $f_C(\tau)=E_c(S_C\mid\Sigma_C=\tau)$、$g_C(\tau)=E_c(S_C^2\mid\Sigma_C=\tau)$。终态磁化是远场壳律下的 $f_C$ 均值，其二矩升幅恰为两种实际壳律下 $g_C$ 均值之差。特别，在普通未加场的临界壳上已有
$$
   \operatorname{sd}_c(g_C)\ge c_T m_C^2,\qquad
   \operatorname{sd}_c(f_C)\ge c_T m_C .                             \tag{5e}
$$
确实远场的密度 $e^{HY_{\rm out}}/E_c e^{HY_{\rm out}}$ 有二矩至多 $e^{2T^2}$；报出壳号只减小这个二矩。两次 Cauchy–Schwarz 即给 (5e)。整段近场已撤去，因此这里的普通墙迹不能只由场对本胞的直接磁化解释。

还有原精确零场的四端量。在正对数幂支，每个停止胞都满足
$$
 -\!\!\!\sum_{\substack{i,j\in C,\ |i-j|_\infty\ge c's\\
               k,l\in\operatorname{supp}Y_{\rm out},\
                        |k-l|_\infty\ge c'R}}\!
       \kappa_{4,c}(\sigma_i,\sigma_j,\sigma_k,\sigma_l)
                               \ge c'_T s^6u_R^2 .                     \tag{5f}
$$
先由远域独自造成的方差损及 (4) 的删根上盖，得全部四端之和至少 $c m_C^2/H^2\gtrsim s^6u_R^2$。四条跨胞磁腿的格距已至少 $c_*R/2$，故每个负四阶至多为两条交叉磁腿的积乘二，至多 $C_{c_*}h_R^2$。舍弃 $i,j$ 过近或 $k,l$ 过近的四元组，格点计数各只花 $C_{c_*}(c'+1/s)^3 s^6u_R^2$。选固定小 $c'$ 即得。这里五条端距是固定宏距，剩下的一条与本胞的实际增长宽度可比；所得磁权集中在这一类构形，还未给四端全部宏观分开的正常数。

## 直接取原两点规定的单胞极点

现在严格用 [单胞的七种白邻计数 (10)](critical-white-spin-work.md) 的 $X,Y,n,V=E_cY^2$。$X$ 是盒内黑站和，$Y$ 是其六个平移的均值。把该式的 $\eta$ 一次取到零，即 $t_*=n/(2V)$，$H=T/\sqrt V$；只有这项实验中的局部近邻和新增键改变，磁功仍全由未改临界白号的准确凸性差 $\mathcal B_R$ 读取。记 $\mu_-$ 为先把盒中每枚原黑白键减 $t_*/6$ 的零场参照，$\mu_J$ 为加完单胞正核后的真实终态。设
$$
 M=(X+Y)/2,\quad D=(X-Y)/2,\quad
 V_-=E_-M^2,\quad s_0=V_-/V,\quad d_-=-\kappa_{4,-}(M)/V_-^2,
 \qquad \omega_R=(1-s_0)_++\sqrt{d_-}.
$$
若全高斯，$s_0\to1$、$d_-\asymp d_W\to0$。前者由 $t_*u_R=O(1)$ 的真实降键稳定和原梯度源 $\operatorname{Var}_c(X-Y)\le Cn$ 得到，后者用原四阶的增键传输和 (8) 的逐站换色。由于 $G^-\le G_c$ 逐点且 $M$ 为正源，$(s_0-1)_+\le C u_R^{-1/2}$。剩余边际的 $u_R=R^{3/2+o(1)}$、原反泡下盖 $d_W\ge cJ_R/B_{CR}=R^{-o(1)}$，使这项小于 $o(\sqrt{d_-})$。[同一降键参照的四阶比较 (8)–(9)](critical-white-spin-work.md) · [原正窗的反泡下盖](bubble-four-point-bound.md)

恰按 $t_*$ 制备的七计数白律满足
$$
   \frac{\operatorname{Var}_JY}{V}\asymp\omega_R^{-1},\qquad
   \mu_J\!\left(|Y|\ge c_1\sqrt{V/\omega_R}\right)\ge c_2,\qquad
   \log E_J e^{T Y/\sqrt V}\ge c_1|T|/\sqrt{\omega_R}-C .            \tag{6}
$$
因此每个固定非零 $T$，若这一项在一列有界，即可回到原非高斯子列。定性发散也可在共同的 $\mu_-$ 上先只添 $(1-\eta)t_*$ 的正核，使用固定 $\eta$ 的校准和 GKS，再令 $\eta\downarrow0$。式 (6) 还保留真降去近邻导致的谱距离。

为证，$d\mu_J/d\mu_-$ 的未归一权恰是 $\exp[(M^2-D^2)/(2V)]$。暂只加 $M^2/(2V)$，其律记 $\mu_{\rm sq}$。以 $y=M/\sqrt{V_-}$ 作一维高斯积分，给定辅助实数 $u$ 后是 $\mu_-$ 中真实场 $uM/\sqrt{V_-}$。$u$ 的边际密度正比
$$
 \exp[-(s_0^{-1}-1)u^2/2-\mathcal R(u)],\qquad
  \frac{d_-u^4}{24(1+\sqrt{d_-/12}\,u^2)}
          \le\mathcal R(u)\le d_-u^4/24 .                             \tag{7}
$$
这是归一磁窗的 Lee–Yang 实乘积与 $x-\log(1+x)$ 的两侧界。对 $|u|\lesssim\omega_R^{-1/2}$ 指数统一有界，在足够大固定倍此尺度外由 $-c\omega_Ru^2$ 上盖。若 $s_0>1$，其 $o(\sqrt{d_-})$ 二次项可由 (7) 的大距下盖吸收。因此配分增量与 $\omega_R^{-1/2}$ 可比，各固定 $2j$ 阶 $u$ 矩与 $\omega_R^{-j}$ 可比。反向条件律 $u\mid y$ 为均值 $s_0y$、方差 $s_0$ 的正态，故 $y$ 亦有这些二阶和四阶估计。[临界平方倾斜的标量实积分](tilted-magnetic-feedback.md)

这里可定量恢复真正的两色制备。$\Lambda=d\mu_-/d\mu_c$ 只含有限盒内近邻能量。固定 $k=2,4$，对从原温到 $k$ 倍降键的区间积分零场能量方差，Lebowitz 以两条临界磁腿上盖每对键协方差，故 $\log E_c\Lambda^k\le C_k t_*^2 n B_{CR}\le C_k B_{CR}/J_R$。在原临界的均方梯度源 $2D=(I-P_1)\mathbf1_{D_B}\cdot\sigma$ 上，边流高斯支配给 $E_c e^{vD}\le e^{Cv^2n}$；在偶环面证后固定 $R$ 取临界极限。用两次 Cauchy–Schwarz、正磁源 $M$ 的原 GHS 及 $E_-e^{uy}\ge1$，得给定 $u$ 的实际律满足
$$
   \Pr_u(|D|>z\sqrt n)\le\min\{1,\exp[C(B_{CR}/J_R+u^2)-c z^2]\}.
$$
于是
$$
 \|\mu_J-\mu_{\rm sq}\|_{\rm TV}
   \le C E_{\rm sq}[1-e^{-D^2/(2V)}]
   \le C\,\frac{1+B_{CR}/J_R+\omega_R^{-1}}{u_R}
     =R^{-3/2+o(1)} .                                                \tag{8}
$$
同一尾界给 $E_{\rm sq}D^2/V$ 的相同上盖。用 $M$ 的四矩和 (8) 将其二矩传回真实制备，再以 $Y=M-D$ 替换。真实 $Y$ 四矩除以 $V^2$ 至多 $C/\omega_R^2$，由 $M$ 四矩和上述 $D$ 尾积分给出。Paley–Zygmund 与零场翻号对称遂给 (6) 后两项。此处 (8) 在整份构型的报告上成立。[边流高斯支配与原临界态](../../critical-3d-ising-free-tangent/work/layer-source-quartic-transfer.md)

在这同一格点剂量，增长内块另有保持原两点精度的检验。任取确定非负白窗 $Z$，各站权至多 $C$ 倍 $Y$ 的相应权，取
$\alpha_c=E_c(ZY)/V$。全高斯要求
$$
 \frac{\operatorname{Var}_J(Z-\alpha_cY)
        -\operatorname{Var}_c(Z-\alpha_cY)}{V}\longrightarrow0         \tag{9}
$$
对这些窗统一成立。比较用的是原临界两点规定的同一 $\alpha_c$，误差按 $V$ 而非按已放大的 $\operatorname{Var}_JY$ 衡量。于是只要一个预定的增长白子块在扣掉此真实首项后仍有 $cV$ 的剩余方差变化，原场就非高斯。

确实先取 $\alpha_-=E_-(ZM)/V_-$、$F=(Z-\alpha_-M)/\sqrt{V_-}$。在辅助场 $u$，任意两个由 $CM$ 逐站支配的正槽的协方差差，由 (4) 所用删根公式上盖于其与两个 $M$ 的负四阶乘 $u^2/(2V_-)$，从而至多 $C u^2 d_- V_-$。展开有号槽并积分 $F$ 与 $M$ 的混合协方差，利用 $E_-(FM)=0$，有 $|E_uF|\le C d_-|u|^3$、$|\operatorname{Var}_u F-\operatorname{Var}_-F|\le C d_-u^2$。对 (7) 的真实 $u$ 积分，二矩误差至多 $C(d_-/\omega_R+d_-^2/\omega_R^3)\le C\sqrt{d_-}$。为将二矩从 $\mu_{\rm sq}$ 传回 $\mu_J$，对每个固定 $u$ 用非负槽 $Z,M$ 的有场尾：相对于其有场均值，两侧位移的指数矩以原零场的 $O(V_-)$ 方差上盖（沿实源积分并用任意有号场的逐点 DSS）。有场均值各至多 $C|u|\sqrt{V_-}$。配合 (7)，$E_{\rm sq}F^4\le C(1+\omega_R^{-2})$，故 (8) 带来的绝对误差仍趋零。最后，$Z\le CY\le2CM$ 指逐站权，零场降键造成的 $G(Z,M)$ 变化至多 $2C$ 倍 $G(M,M)$ 的损失。原临界把 $M$ 换成 $Y$ 花 $O(V/\sqrt{u_R})$，于是 $|\alpha_c-\alpha_-|\le C[(1-s_0)_++u_R^{-1/2}]$。这个系数乘 (6) 的共同磁模标准差后，除以 $\sqrt V$ 仅费 $O(\sqrt{\omega_R})$；$M-Y$ 同样由 (8) 前的尾界支付。两边原参照的 $F$ 方差之差也由同一降键损失控制，证 (9)。

## 一张全白平衡面上的两种实际预测

另回到完全未改的临界自由态。令 $\nu=(1,1,1)$，取偶宇称为白，则 $\Pi=\{x:\nu\cdot x=0\}$ 完全由白站组成。最近邻步使 $\nu\cdot x$ 恰变一，所以给定 $\Pi$ 的实际号 $\tau$ 后，两边条件独立。对 $8/R\le\delta\le1$ 取 $Q_{6R}$ 中 $\pm\nu\cdot x\ge\delta R/4$ 的白站和 $F_\pm$。中心反演 $I x=-x$ 互换两块，在 $\Pi$ 上仍保留一个面内反演。用母盒的同一个 $V$ 归一，记 $Z(A)=E_c e^{A/\sqrt V}$，
$$
 \mathcal H_R(t,s)=
      \log\frac{Z(tF_+)^2 Z(sF_-)^2}
                       {Z(tF_++sF_-)Z(tF_+-sF_-)} .
$$
分母第一、第二项分别可取 $E[a_t(\tau)a_s(I\tau)]$、$E[a_t(\tau)a_{-s}(I\tau)]$，其中 $a_t(\tau)=E(e^{tF_+/\sqrt V}\mid\tau)$。这些条件期望使用同一份真实平衡墙号及原最近邻条件律。可先在中心反演对称的有限自由宿主用分离性计算，再耗尽。若要直接给定整张无限壁，则固定内窗的外边界依赖随外框远去而消失：DSS 把有号壁背景下两种外边界的磁差上盖于无壁背景的正负外边界差，后者在临界由全正立方的一臂趋零。对单调耦合的有限个内站求和即可。

设 $x_{22}=-\kappa_{4,c}(F_+,F_+,F_-,F_-)/V^2$。每个固定 $t,s>0$，有
$$
  0\le c_{t,s}\,x_{22}\le\mathcal H_R(t,s),\qquad
  D_R\le C\delta+C x_{22}/\delta .                                  \tag{10}
$$
第一式用两份独立原态 $\sigma,\sigma'$，记 $L=\{x:\sigma_x=\sigma'_x\}$。$L$ 的权为 $Z_{2c}(L)Z_{2c}(L^c)$，给定 $L$ 两幅诱导子图上的自由铁磁独立。该集合律正关联：诱导图的自由配分对顶点集对数超模，因加一站添入的正耦合随原集合增大，只能由 GKS 增价；对补集同样成立。写 $A=E_L e^{2tF_{+,L}/\sqrt V}$、$B=E_{L^c}e^{2sF_{-,L^c}/\sqrt V}$。则 $e^{-\mathcal H}=E(AB)/(EA\,EB)$。$A$ 的每个偶次幂系数随 $L$ 非减，$B$ 的每个偶次幂系数随 $L$ 非增，故 $EA\,EB-E(AB)$ 的每个混合系数都非负。$t^2s^2$ 系数恰为 $x_{22}/2$，于是 $\mathcal H\ge t^2s^2x_{22}/[2EA\,EB]$。$EA\,EB$ 由两窗的 GHS 和固定倍磁量上盖。

为证第二式，在母窗的四端和中去掉任一对 $\nu$ 投影距离小于 $\delta R$ 的项。对每一对被靠近的端用另一种跨配对的 $-U_4\le2G_{13}G_{24}$，先求两枚不受限远端，每腿至多 $C u_R$；薄片可用的第二端只有 $O(\delta R^3)$ 个。六种近对合计至多 $C\delta V^2$。其余四端按投影排序，中间两端至少相隔 $\delta R$。取 $O(1/\delta)$ 道预定偶整数截面，间距至多 $\delta R/2$；必有一道截面使两侧各有两端、各退入至少 $\delta R/4$。沿 $e_1$ 作偶整数平移，把所选截面送回同一张 $\Pi$，四端均落在上述两个 $Q_{6R}$ 半盒。每道截面的和由同一 $x_{22}V^2$ 支付；端次序只花固定常数，证得 (10)。因此若母窗在一列 $D_R\ge\epsilon>0$，一对预定宏距白半盒取固定小 $\delta=c\epsilon$、实际剂量 $t=s=1$，其纯白面两种预测须产生固定正差。若全高斯，任意固定 $\delta$ 的这项磁功差趋零，因两块的联合高斯矩及真实指数矩在固定剂量一致可积。

在正对数幂支还有每个尺度的供应。取两半盒内各两枚相隔固定宏距的实际白小立方，使四盒互相分离；限定所有磁端各入一盒。径向下盖 $q(CR)\gtrsim h_R=u_R/R^3$ 保住中心到每盒的腿，原四端的逐站反泡估计给 $-U_4\gtrsim h_R^2 J_R/B_{CR}$。求四个白端得 $x_{22}\gtrsim J_R/B_{CR}$。因而在**固定比例间隙、固定单位剂量及一张固定白面**，真实 $\mathcal H_R(1,1)\gtrsim 1/\log R$。这个下盖仍容许全高斯；宏观磁功固定偏差需要额外的两半条件磁化估计。[分离实端上的反泡标定 (1)](delayed-plane-interaction.md)

对一对预定的镜像小立方，也可让每个条件律都在有限图内计算。例如取中心在 $\pm 2Re_1$、半宽 $\lfloor R/8\rfloor$，各用同心、半径约 $R/2$ 的偶整数 $\ell^1$ 球面作 $\Sigma_\pm$。每张面都全白，含 $O(R^2)$ 站，两球互不相交。给定两张真实墙号后，两球内部相互独立且条件律分别只依赖自己的墙号。因此
$$
 x_{22}=2[E_c(F_+F_-)/V]^2-
     \operatorname{Cov}_c\!\left(
       E_c(F_+^2\mid\Sigma_+)/V,\ E_c(F_-^2\mid\Sigma_-)/V\right).     \tag{11}
$$
有限球内只读偶量，首项由相同磁块的原两点确定。上段固定宏距的正对数幂下盖也适用于这对小立方，在各自内部把两磁端放在两枚互相分离的小胞即可。

用原临界分离四点的高阶格差，还可对**这对事先固定的小立方及有限白壳**定性回传。在任一尺度列上，
$$
 D_R\to0\quad\Longleftrightarrow\quad x_{22}\to0
       \quad\Longleftrightarrow\quad\mathcal H_R(1,1)\to0 .           \tag{11a}
$$
其中没有给出任意振荡列上的线性比例常数。第一项趋零时，固定大窗由有限个平移母窗覆盖，四槽 Hölder 使各归一负四阶趋零；非负线性源的联合 Gaussian 矩收敛及正负指数矩的一致可积性给后两项。反之若 $D_R\ge\epsilon>0$，按 (10) 的近对删除取固定小 $\delta$，离对角紧集上必留有正份额。给四点原核 $-U_4/h_R^2$ 取进一步子列，其在全部两两不同的配置上局部一致收敛。极限实解析：原格证明对截断后的九维相对坐标核给 Fourier 上盖 $C_KR^9\min\{1,(C_KN/(R|p|))^N\}$，在任意离对角紧邻域 $K$、任意事先固定的 $N$ 适用。乘 $|p|^j$ 积分，取 $N=2j+12$，在 $C_KN/R$ 内外分开，得 $R^j$ 倍任意 $j$ 阶格差至多 $(C'_K j)^j$，额外的 $j^9$ 吸收进常数的 $j$ 次幂。逐阶紧性及差分分部求和把这些界送给极限导数；格差估计的 Fourier 输入只用了反射和原二点界。由近对删除和窗口方差 $V\asymp R^6h_R$，这个非负极限函数并非恒零。三维的有序四点离对角配置空间连通，故它在指定两立方中各自两个互离小开集的乘积内也不恒零。白格 Riemann 和中各端均有固定正格密度，一阶格差确保能取回该开集的正积分。于是 (11) 的 $x_{22}$ 在这个子列有正下盖，与 $x_{22}\to0$ 矛盾。(10) 的固定场下盖再给最后一个等价。[离对角真实格核的高阶截断及九维 Fourier 上盖，式 (8) 的证明](magnetic-four-point-modulus.md#一个严格暴露的站与对数精度)

## 保持偶模首项的两种白块粗化

取一对镜像的白磁块 $F_+,F_-$，用 $Q=F_++F_-$、$U=F_+-F_-$，此节令 $V_Q=E_cQ^2$。固定 $0<q<1$，直接由原零场白号，按
$$
 d\mu_z\ \propto\
   \exp\{q[Q^2+(2z-1)U^2]/(2V_Q)\}\,d\mu_c,\qquad 0\le z\le1 ,
$$
定义两种粗化间的实际插值。$z=0$ 全部新增键跨两块，$z=1$ 全在各块内部；中途最近邻原键保留，另添的键均非负。$\Phi_z=\log E_{\mu_z}e^{TQ/\sqrt{V_Q}}$。镜像使同一场下的 $U$ 均值始终为零。若 $\operatorname{Var}_{z,T}$ 表此真正偶场中的方差，则
$$
 \Phi_0-\Phi_1
      =\frac q{V_Q}\int_0^1
       [\operatorname{Var}_{z,0}U-\operatorname{Var}_{z,T}U]\,dz
       \ \ge0 .                                                       \tag{12}
$$
号由有限场的全矩阵比较给出，容许 $U$ 是有号窗。实际首项可用相同的两点矩阵验算：$E_c(QU)=0$、$E_cU^2\le V_Q$，所以二次参照下的偶场磁功对**每一** $z$ 都恰为 $T^2/[2(1-q)]$。这使 (12) 不花任何近邻热参照的差额。

若全高斯，两个临界块在选定协方差子列上联合高斯，故 $\sup_z|\Phi_z-T^2/[2(1-q)]|\to0$。传递指数矩时可取 $p>1$ 使 $pq<1$：新增的真实二次核在格站基底逐项非负，其各阶混合矩由原零场同协方差 Wick 上盖。相应二维高斯积分在 $pq<1$ 一致有限，因为标准化的偶、奇二次本征值绝对值至多 $pq$。同法以稍小的指数余量控制带固定次多项式的矩；归一分母由 Jensen 有正下盖。因此 (12) 内两份方差的差除以 $V_Q$ 对 $z$ 有统一 Lipschitz 常数，求导只增加 $qU^2/V_Q$ 的一个插入。在一个事先指定的 $z$ 处测得 $\operatorname{Var}_{z,0}U-\operatorname{Var}_{z,T}U\ge\epsilon V_Q$，就已有 $\Phi_0-\Phi_1\ge c_{q,T}\epsilon^2$，足以回到原临界场。$z=1/2$ 正是同一白磁块的纯 $Q^2$ 插入，(9) 则说明沿真正单胞极点，把与 $Q$ 正交的子块磁量保持到何种绝对精度。
