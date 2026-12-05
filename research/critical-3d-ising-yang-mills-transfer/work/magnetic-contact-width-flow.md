# 在相邻磁胞与真实温段间传递接通宽度

三维最近邻零场 Ising。用一枚边长固定倍 $a$ 的二幂立方 $P$ 作近窗，一枚平移后的同形远窗 $P'$ 作接收窗，两窗相隔 $\asymp a$。$Y=|P'|^{-1}\sum_{P'}\sigma$，$h_r=u_r/r^3$ 和 $d_r$ 在未改临界场的原宽窗上量取。令 $F_x=G_\beta(\sigma_x,Y)$。一倍指数长度的实验取 $a=\lceil\xi_\beta\rceil$。在温段上使用时先把两盒的地址和 $a$ 固定，允许 $\xi_\gamma$ 随实际温度 $\gamma$ 改变。以下每次需要一倍长度的强度时明取
$$
                \kappa h_a\le F_x\le C h_a\qquad(x\in P),
$$
$\kappa>0$ 固定。不要求协方差来自单一质量。[普通磁端取样、首宽及一倍长度读数 (A)–(C)](thermal-pair-interaction-match.md)

## 用同一宽窗读取相邻磁胞

从 $P$ 的同一 $s$ 子胞中独立均匀抽 $x,y$，子胞先均匀抽取。这一近端先验记 $\rho_s$。令 $D_\beta(x,y;Y)=-\kappa_{4,\beta}(\sigma_x,\sigma_y,Y,Y)$，并写
$$
 N_s=E_{\rho_s}D_\beta(x,y;Y),\qquad
 K_s=2E_{\rho_s}F_xF_y,\qquad p(s)=N_s/K_s .
$$
$p(s)$ 是用两根 $F$ 再加权的两源接通率。$s_\beta$ 是它首次不超过一半的二幂宽度。在全高斯反设下一倍长度的保腿列有 $s_\beta\to\infty$、$s_\beta=o(a)$、$p(s_\beta)\ge c_\kappa$。

取 DSS 给出的单位 Gram 向量 $v_x$，其内积是 $D_\beta(x,y;Y)/(2F_x F_y)$。$\Pi_s$ 表在 $P$ 的每个 $s$ 胞取算术平均，范数取均匀地址概率。原取样的分子、分母分别是 $2\|\Pi_s(Fv)\|_2^2,2\|\Pi_sF\|_2^2$。因此对任意嵌套的 $s\le r$，
$$
 p(s)-p(r)=
 \frac{\|(\Pi_s-\Pi_r)(Fv)\|_2^2
             -p(r)\|(\Pi_s-\Pi_r)F\|_2^2}{\|\Pi_s F\|_2^2}.        \tag{1}
$$
$F$ 的邻步差至多 $C h_a/a$，可把一步差平移到 $P'$ 的均匀站权，远窗一对相差一格的平移的对称差只占 $O(1/a)$，其中的每条磁腿由 MMS 上盖为 $C h_a$。故 (1) 中唯一的负误差对整段至多 $C_\kappa(r/a)^2$，无需逐层累积。相邻宽度上的接通损失可以用同一组 Hilbert 向量的平方差付款。

首宽的正常数也给其自身实际尺度的四点。对每枚 $s$ 子胞的均匀磁源 $M_B$ 用原磁四槽 Hölder，得到
$$
 N_s=E_B D_\beta(M_B,M_B,Y,Y)
        \le C\,h_s h_a\sqrt{d_{Cs}d_{Ca}},\qquad
 d_{Cs_\beta}d_{Ca}\ge c_\kappa (h_a/h_{s_\beta})^2 .              \tag{2}
$$
固定倍数的覆盖窗由临界未归一四点的增键单调性与平台覆盖给出。因而 $h_a/(h_{s_\beta}\sqrt{d_{Ca}})$ 沿一列有正下界就给 $d_{Cs_\beta}$ 的正常数。在 $q_c(r)\asymp r^{-3/2}[\log(2+r)]^\alpha$、$\alpha>0$ 的分支下，只要 $s_\beta\gtrsim a\,d_{Ca}^{1/3}$ 就闭合。更一般地 $s_\beta/a\le C_\kappa(d_{Ca}d_{Cs_\beta})^{1/3}$，这里用了对所有 $s\le a$ 都有 $h_a/h_s\gtrsim(s/a)^{3/2}$。先前的一倍长度自身有界比要求 $s_\beta\gtrsim a$。[不同真磁源的四槽 Hölder (3)](../../critical-3d-ising-lorentzian/work/first-order-current-diagonal.md)

## 移动温度只为真正的远热键付费

对固定两窗取 $\gamma_1\le\gamma_2<c$。增键及所有剩余端点的正性给
$$
 0\le F_x(\gamma_2)-F_x(\gamma_1)
       \le [\chi(\gamma_2)-\chi(\gamma_1)]/|P'|.
$$
$N_s$ 随温度非减。在起温满足保腿条件时，由此同时对所有 $s$ 得
$$
 p_{\gamma_2}(s)\ge
     \left[1+C\frac{\chi(\gamma_2)-\chi(\gamma_1)}{\kappa u_a}\right]^{-2}
             p_{\gamma_1}(s).                                       \tag{3}
$$
例如取 $\chi(\gamma_2)=(1+\epsilon)\chi(\gamma_1)$，$\chi(\gamma_1)\asymp u_a$，固定小 $\epsilon$。整个温段上 $F_x$ 保住原规范。实际区间 $I=[\gamma_1,\gamma_2]$ 满足 $|I|\chi(\gamma_1)\to\infty$，因为 $-\partial_\gamma\chi^{-1}=6b_0(\gamma)\to0$。固定 $K_s(\gamma_1)$ 作该段分母，$N_s(\gamma)/K_s(\gamma_1)$ 首次过半的宽度随 $\gamma$ 非减，因此也可选同一胞宽持续的子温段。此时最长段至少占总温宽除以可能出现的二幂宽度数。下一个积分不付这一次选择费用。

取 $\rho>0$ 足够小、$C_1$ 固定足够大，定义
$$
 V_\gamma(a)=\sum_{\rho a\le|t|_\infty\le C_1a}G_\gamma(0,t),\qquad
 J_{\rm far}(\gamma,a)=
 \sum_{\rho a\le|t|_\infty\le C_1a}
 \sum_{\substack{e\ {\rm 最近邻}\\
     \min({\rm dist}(e,0),{\rm dist}(e,t))\ge\rho a\\
     \max({\rm dist}(e,0),{\rm dist}(e,t))\le C_1a}}
       {\rm Cov}_\gamma(\sigma_{e^-}\sigma_{e^+},\sigma_0\sigma_t).
$$
内和只取距两个磁端都在 $[\rho a,C_1a]$ 的键。若 $I$ 中的同窗磁腿一致可比，$s_\gamma=o(a)$ 一致成立，则
$$
 J_{\rm far}(\gamma,a)\ge c_\kappa\,\frac{u_a^2}{s_\gamma^2},
 \qquad
 u_a^2\int_I\frac{d\gamma}{s_\gamma^2}
          \le C_\kappa\int_I J_{\rm far}(\gamma,a)\,d\gamma
          \le C_\kappa[V_{\gamma_2}(a)-V_{\gamma_1}(a)].              \tag{4}
$$
固定每一对远端 $z,w\in P'$。DSS 在两点 $\sigma_z,\sigma_w$ 处对有号外场求导给正半定矩阵，令 $\langle u_x,u_y\rangle=D_\gamma(x,y,z,w)/2$，此处不按 $F$ 归一。硬自旋给
$$
 \|u_x-u_y\|^2
  ={\rm Cov}_\gamma(\sigma_x\sigma_y,\sigma_z\sigma_w)
      +[G_\gamma(x,z)-G_\gamma(y,z)]
       [G_\gamma(x,w)-G_\gamma(y,w)] .                              \tag{5}
$$
首先在 $s=s_\gamma$ 有 $E_{\rho_s}{\rm Cov}_\gamma(\sigma_x\sigma_y,Y^2)\ge c_\kappa h_a^2$。删掉 $|z-w|<\rho a$ 的站对至多损失 $C\rho^3h_a^2$，由远近跨腿的 Lebowitz 上盖及两个远地址独立均匀得到。为避免尖截断，以下给所保留的远对乘 $[0,1]$ 上的光滑截位 $\psi((z-w)/a)$，在 $|z-w|\le\rho a$ 为零，$|z-w|\ge2\rho a$ 为一。对 (5) 的两点差乘积按这组远权求和，绝对值至多 $C_\rho |x-y|_1^2 h_a^2/a^2$。确实把第一、第二坐标的平移分别移到 $f(z)f(w)\psi((z-w)/a)$，其中 $f$ 是 $P'$ 的站权概率。对两变量各作一步差后的 $\ell^1$ 范数为 $O_\rho(a^{-2})$，由 $f$ 的一阶变化 $O(a^{-1})$ 与 $\psi$ 的一、二阶差给出。多步沿格路求和。在 $|x-y|=O(s)$ 时所有被移的磁腿仍在固定远距。

在各 $s$ 立方对 $u_x$ 用格 Poincaré，再按子胞、上述远对求和。每枚内部邻键右端重复用 (5)，两点差项此时只花 $O_\rho(h_a^2/a^2)$。故
$$
 c_\kappa h_a^2\le
 C\frac{s^2}{a^3}\sum_{e\subset P}\sum_{z,w}f(z)f(w)
     \psi((z-w)/a)\,{\rm Cov}_\gamma(\sigma_e,\sigma_z\sigma_w)
       +C_\rho (s/a)^2h_a^2 .
$$
误差可吸收。平移 $z$ 至原点，$e$ 离两端都相隔宏距，$z$ 本身只给 $O(a^3)$ 个平移。代 $f\le C a^{-3}$ 即得 $J_{\rm far}$ 的下盖。全部其它原键响应由 GKS 非负，故 $J_{\rm far}\le\partial_\gamma V_\gamma$。所有和可在有限图先取，最后在各实际无序温度耗尽。[固定近根 Gram 与真实近邻热导 (1)–(2)](magnetic-response-bond-range.md)

结合 (2) 与 (4)，正对数幂支若沿这样的温段有 $V_{\gamma_2}-V_{\gamma_1}\le C_\kappa |I|(u_a/a)^2d_{Ca}^{-2/3}$，就能取回非高斯子列。否则在全高斯反设中，相对于这个上盖的倍数必须发散。确实在上述 $\chi(\gamma_2)/\chi(\gamma_1)$ 有界及起温 $\chi(\gamma_1)\asymp u_a$ 的温段，固定窗的 $s_\gamma\to\infty$ 一致，来自 (C) 的 $\sup_{\gamma\in I} b_0(\gamma)\to0$。因而 $\sup_{\gamma\in I}d_{Cs_\gamma}\to0$，将 (2) 中的两个真缺口一并代入 (4) 即证。此条件只测一段温度中原宏观壳的响应，也可把端点差直接换为同段的 $J_{\rm far}$ 积分。

同一实际温段还可用[远窗实场的三远一近四阶比较 (4)](positive-field-magnetic-connection.md)。令 $X$ 为 $P$ 的均匀磁化，$D_{13}(\gamma)=-\kappa_{4,\gamma}(X,Y,Y,Y)$，$d=d_{Ca}$。该比较只用两窗的保腿和原 $d$，不要求段中各温度的指数长都等于固定的 $a$。它给 $h_{s_\gamma}/h_a\ge c_\kappa h_a^2/D_{13}(\gamma)\ge c_\kappa/d$。在正对数幂支与 (2)、(4) 合用，即有
$$
 J_{\rm far}(\gamma,a)\ge c_\kappa (u_a/a)^2
 \max\!\left\{\left(\frac{h_a^2}{D_{13}(\gamma)}\right)^{4/3},
                       (d\,d_{Cs_\gamma})^{-2/3}\right\}.           \tag{5a}
$$
特别是实际壳磁量增幅 $o\!\left(|I|(u_a/a)^2 d^{-4/3}\right)$ 沿列出现就够。若同一温段有 $d_{Cs_\gamma}=o(d)$ 在固定正份额上成立，有界倍的增幅也够。热键与两枚公开的磁端相隔宏距，这两枚磁端也彼此相隔宏距，均由 (4) 保留。

## 在同一份近根上将一端换到较大母胞

仍用完全未改的原格。按 $\rho_s$ 抽近端 $x,y$，揭示 $xy+\varnothing$ 两份电流的完整近根 $K$。令
$$
  \Delta_K(Y)=G_\beta(Y,Y)-G_{\beta,H-K}(Y,Y).
$$
以 $2G_\beta(x,y)\Delta_K(Y)$ 乘原近端和条件根的联合律，再除 $N_s$，得到概率 $\mathbb P_s^*$。这是用真实删根后的远窗磁方差损失选出的完整近根。四外端已经同通时那枚同时含两个远端的总分量在此没有被抽取。

在 $r\ge 16s$ 的二幂母胞中，令 $A_r(x)$ 为此母胞内离 $x$ 的立方距至少 $r/4$ 的站。则
$$
        p(r)\ \ge\ c_\kappa p(s)\,
                  \frac{E_s^*|K\cap A_r(x)|}{u_r}.                  \tag{6}
$$
它允许任意多个倍率直接相接。若 $s=s_\beta$ 的亏损加权近根在某个宏观祖胞中保有 $c u_r$ 的平均站数，便有原四点正常数。这个传递使用同一暖温、同一远窗、同一近根，没有支出将两枚原近端独立散到母胞的体积比。

固定远端 $z,w$，以 $L_{ij}(T)=G_{H-T}(i,j)/G(i,j)$ 写余图比。真实两源分离的删域分解保留一次访问，得
$$
 \begin{split}
 &G(x,y)E_{K_{xy}}\!\left[{\bf1}_{u\in K_{xy}}
                       (G(z,w)-G_{H-K_{xy}}(z,w))\right]\\
 &=G(x,u)G(u,y)G(z,w)
                 E_{K_{zw}}[1-L_{xu}(K_{zw})L_{uy}(K_{zw})]\\
 &\le \tfrac12\big[G(y,u)D_\beta(x,u,z,w)+G(x,u)D_\beta(y,u,z,w)\big].
 \end{split}                                                         \tag{7}
$$
上盖只保留括号中任一项并保留外面的一半时，所得又是该中项的下盖。等式可先就分离态揭示 $K_{zw}$，在其余图对 $xy$ 根作精确一访，再从无删图一访减去。没有把两枚确定格端换入不同的物理报告。对 $u\in A_r(x)$，它离同 $s$ 胞的 $x,y$ 均至少 $c r$，故最后两项剩余磁腿都至多 $C h_r$。按 $\rho_s$ 积分，其中一枚近端直接合计为一，另一枚归回 $P$ 的均匀站。把 $u$ 放宽到同 $r$ 母胞，得到 $N_s E_s^*|K\cap A_r(x)|\le C r^3h_r N_r$。$K_s,K_r$ 都在 $[2\kappa^2h_a^2,C h_a^2]$，即证 (6)。[两份实际分量的一访、分离式及换端 (2)–(3)](../../critical-3d-ising-lorentzian/work/rooted-arc-rescaling.md#不受尺度比限制的换端)

**同一个微观初值可以读出每一层的宽度。** 令 $s=1$，使 $x=y$。此时 $K=C_x$ 是一份普通双无源电流中含 $x$ 的分量，亏损加权后给定 $x$ 的归一即 $F_x^2$。记其条件律为 $\mathbb P_x^\dagger$。$x$ 本身在 $P$ 的混合权正比于 $F_x^2$。由 (7) 的等式及 $1\le1+L_{xu}\le2$，对每个站 $u$ 有
$$
  G(x,u)\frac{F_u}{F_x}\langle v_x,v_u\rangle
   \ \le\ \mathbb P_x^\dagger(u\in C_x)
   \ \le\ 2G(x,u)\frac{F_u}{F_x}\langle v_x,v_u\rangle .           \tag{7a}
$$
因此设 $B_r(x)$ 是 $P$ 中包含 $x$ 的 $r$ 胞。按上述 $x$ 权抽取同一个 $C_x$，则对每个二幂 $r\le a_0$ 同时有
$$
 \frac{K_r}{K_1}p(r)
 \le E^\dagger\!\left[
       \frac1{r^3}\sum_{u\in C_x\cap B_r(x)}\frac1{G_\beta(x,u)}
                   \right]
 \le 2\,\frac{K_r}{K_1}p(r).                                        \tag{7b}
$$
$a_0$ 为 $P$ 的格边长。这里各尺度共享一枚实际簇，且所除的是真实暖磁腿。未按磁损选簇时，单个 $u$ 的占点概率恰为 $G_\beta(x,u)^2$。式 (7a) 给出其在同一远磁测试下改权后的两个方向。若在物理尺度的某个固定倍子胞内，(7b) 的加权密度保持正常数，即可闭合。原单源两访的固定倍数并未保证这个密度在越过 $s_\beta$ 后继续保持。在 $r<s_\beta$ 的每个尺度，由定义它已经有正常数下盖。

## 亏损选出的整根有多少站

此节取 $a=\lceil\xi_\beta\rceil$，正对数幂两点，且一倍长度保腿。在 $s=s_\beta$ 有
$$
 \frac{c_\kappa}{h_s}\le E_s^* |K|
 \le C_\kappa u_a \sqrt{d\,\bar d}\,[1+\log(1/\bar d)]
       +o(u_a\sqrt d),\qquad
 \bar d=\max\{d,\sup_{a^{1/2}\le j\le C_0 a}d_{Cj}\},\quad d=d_{Ca}.
                                                                         \tag{8}
$$
尤其全高斯时 $E_s^*|K|=o(u_a\sqrt d)$。下盖用单站删点不等式 $\Delta_{\{v\}}(Y)\le G_\beta(v,Y)^2$。确实给定 $\sigma_v$ 后两个号所得磁化仅差符号，平均条件方差受删点零外场的方差上盖，由 DSS 逐对得出。依任意次序删除 $K$，后续磁腿由 GKS 上盖于初值，而 $\sup_v F_v\le C h_a$（在接收窗内亦然，由局部行和）。故逐根 $\Delta_K(Y)\le C h_a^2 |K|$。在权 $G(x,y)\rho_s$ 下用 Cauchy–Schwarz，$\mathbb E_{\rho_s}G(x,y)\le C h_s$、$N_s\gtrsim_\kappa h_a^2$，得到 (8) 左界。

为证上界，将 (7) 对全部 $u$ 求和。若 $r\ge Cs$ 且 $r\le C_0a$，按 $|u-x|\in[r,2r]$ 分壳，剩余腿上盖为 $C h_r$。对 $x,u$ 可在 $O(1)$ 个相邻 $r$ 胞中取平均。$z,w$ 仍为原远窗。每个壳归一后至多
$$
 C_\kappa u_r\,\min\left\{1,\ d(a/r)^3,\
                        \sqrt{d\,d_{Cr}}\,h_r/h_a\right\}.           \tag{9}
$$
第一项用两条到 $Y$ 的跨腿，第二项以全空间窗的原四阶及相对地址密度计，第三项对近侧两个 $r$ 胞与两枚 $a$ 远窗用四槽 Hölder。$r\le Cs$ 的整个内核直接按同胞先加一根 $G(y,u)$，其 $y$ 平均至多 $C h_s$。另一因子由 $C h_a^2$ 上盖，给至多 $C u_s$。对 $|u-x|>C_0a$，用 $a$ 的方胞铺满远区。剩余单腿由 $C h_a e^{-c|u-x|/a}$ 上盖，每个方胞中两枚近标已经解锁，$D$ 用全格暖四槽界 $C d h_a^2$。这一总尾至多 $C_\kappa d u_a$。

若 $s\ge a^{1/2}$，由 (2) 有 $u_s/u_a\le C_\kappa\sqrt{d\bar d}$。若 $s<a^{1/2}$，该项至多 $a^{-3/4+o(1)}u_a$。所有 $r<a^{1/2}$ 的费用亦如此。其余 $r$ 的两点对数因子与 $a$ 可比，于是 (9) 除以 $u_a$ 后至多
$$
 C_\kappa\min\{(r/a)^{3/2},\ d(a/r)^{3/2},\ \sqrt{d\bar d}\}.
$$
两侧几何尾可和，中间平台的二幂个数至多 $C[1+\log(1/\bar d)]$。因 $d=a^{-o(1)}$，合计即为 (8)。该结果限制了真实近根在导致远磁损时的全部格点体量。对于四个外端同通的总分量，远端本身还会带进其它臂，不能以 (8) 替代其场律。

这笔体量可实际用于无序温度运输。置 $M=E_s^*|K|$，另选 $\beta'\in[c/2,\beta)$、$\delta=\beta-\beta'$、$\xi'=\xi_{\rm ax}(\beta')$。对任意 $A\ge1$ 和 $C s\le R\le a$，有
$$
 \mathbb P_s^*\{K\not\subset x+Q_R\}
 \le A^{-1}+C_\kappa \frac{h_R}{h_a}
                         \exp[C\delta A M-cR/\xi'] .                 \tag{10}
$$
先用 Markov 剔除 $|K|>AM$。固定剩余整根的两色零、正奇、正偶边记录，降温只按其实际非零键付费。各边的两种正权为 $\sinh\beta,\cosh\beta-1$，从 $\beta'$ 到 $\beta$ 的对数比至多 $C\delta$。每个站接有限条键，余图规范 $(Z_{H-K}/Z_H)^2$ 随升温非增，故未归一两源根权增加至多 $e^{C\delta AM}$。远窗磁损始终用原温度，直接以 $G_\beta(Y,Y)\le C h_a$ 上盖。在降到齐次 $\beta'$ 的原格上，$x,y$ 位于每一外镜同侧，源加真空根触及该镜的未归一磁权至多 $2G_{\beta'}(x,\theta_{\rm face}y)$。六面相加并用 $q_{\beta'}(c'R)\le C h_R e^{-cR/\xi'}$。最后除以 $N_s\gtrsim_\kappa h_a^2$ 即为 (10)。例如若存在真实较小逆温 $\beta'<\beta$ 使 $\xi'/a\to0$、$\delta M=o(a/\xi')$，则付远窗损失的这枚根直径为 $o_P(a)$。此处降低逆温对应提高物理温度。该集中结论只关于近根。还须估计在它所占的较小域里删去该根对远磁量的效应。[源加真空的实际镜面命中上盖 (2)–(3)](../../critical-3d-ising-lorentzian/work/folded-brownian-barrier.md) · [局部降键时完整根的原规范](magnetic-root-encounter.md)
