# 平方边际的真实热斜率、磁量谷值与正质量峰

取三维最近邻、单位耦合、零场 Ising 无限体积自由态，$c=\beta_c$，$u_{\beta,r}=\sum_{Q_r}G_\beta$，$u_r=u_{c,r}$，$q_\beta(r)=G_\beta(\lfloor r\rfloor e_1)$，$H_r=u_r/r^{3/2}$，$B_r=\sum_{Q_r}G_c^2$。$d_r$ 为同一个固定光滑非负宽磁窗在临界、按其自身方差归一的负四阶累积量。改变固定的宽度常数和正平台形状，使用四槽平移覆盖作常数比较。以下重点是剩余的 $p_*=3/2$，即 $\liminf[-\log q_c(r)]/\log r=3/2$。此时 $u_r=r^{3/2+o(1)}$。若全部原场切向高斯，则 $d_r\to0$，且新的真实首碰下盖给 $d_r\ge c_0 H_r^2/B_{C r}$。因此 $H_r^2/B_r\to0$，$B_{2r}/B_r\to1$。[原首碰下盖 (12)–(13)](marked-arm-recoloring.md#首次碰到两个靶以前可换哪一条源) · [平方泡的单步比较 (4)](vacuum-return-scale.md#由平方泡的真实增量选取比较盒)

## 一个真实温度的局部磁斜率

对任意趋近 $c$ 的严格亚临界温度，写 $v=\chi(\beta)$，$p(v)=\partial_\beta\chi(\beta)/(6v^2)$。对 $R\ge C r\ge C$ 的原整数半径，有

$$
 d_R^{1/4}\ \ge\
 \frac{c_1}{R^{3/4}\sqrt{u_R}\,u_{\beta,R}}
 \left[\partial_\beta u_{\beta,r}
       -C_1 r^3 q_\beta(\lfloor R/C_1\rfloor)
                            \frac{\partial_\beta\chi(\beta)}{v}\right]_+ .
 \tag{1}
$$

这是齐次两点及其实际热导数的检验。在同一半径，还可与临界的 $d_R\ge c_0 H_R^2/B_{CR}$ 取较大下盖。式 (1) 的误差只收费于**两外端相距至多 $r$，同时至少一端离热键超过 $R$** 的记录。特别只要右侧在一列有正常数下界，便已取得原临界非高斯子列。

为证，在原相邻根 $0,e$ 取两份同温有源电流。两条磁腿的外端 $a,b$ 分别按 $G_\beta(a)/v,G_\beta(b-e)/v$ 独立抽取。$S$ 是两对源在实际并图中分离。各向同性给 $\Pr(S\mid e)=p(v)$。固定朝向，写 $\rho(a)=[G_\beta(a)+G_\beta(a-e)]/(2v)$。由负四点在两外槽的半正定性，存在实 Hilbert 空间中的单位向量 $\zeta_a$，使交换两外端后的对称条件律为

$$
 dP_S^{\rm sym}(a,b)
 =\frac{\rho(a)\rho(b)}{2p(v)}
                \|\zeta_a-\zeta_b\|^2 .
$$

置 $\bar\zeta=\sum\rho(a)\zeta_a$，$\omega(a)=\rho(a)\|\zeta_a-\bar\zeta\|^2/p(v)$，则 $\sum\omega=1$。由平方三角不等式，上面的联合概率逐点至多 $\rho(a)\omega(b)+\omega(a)\rho(b)$。若 $|a-b|_\infty\le r$ 且 $\max(|a|_\infty,|b|_\infty)>R$，两个外端都在 $Q_{R-r}$ 以外。固定 $\omega$ 一端，只有 $O(r^3)$ 个候选 $\rho$ 站，每站权至多 $C q_\beta(\lfloor R/C\rfloor)/v$。由于事件对称，原条件律也有同一上盖。又因三维壳质量，$q_\beta(\lfloor R/C\rfloor)\le C'v/R^3$，故此条件概率还至多 $C'(r/R)^3$。这里没有将普通磁尾除以小的分离概率。[真实两外端的 Gram 恒等式 (1)–(3)](../../critical-3d-ising-free-tangent/work/massive-fusion-bias.md#幸存端点中有一半保留原磁腿的单点律)

对 $e$ 平均，$6v^2p(v)\Pr(|a-b|_\infty\le r\mid S)=\partial_\beta u_{\beta,r}$，由有向近邻键换源和全格平移得到。立方窗在坐标置换与反射下不变，所用位移事件对个别朝向亦有同一概率。给 $Q_R$ 中每一枚内部热键在两外端各放同一固定光滑磁窗 $f_R$，使其在 $Q_{3R}$ 为一。其分离的未归一质量 $A_e=F_u F_{u+e}\tau_e$ 至少为 (1) 中括号的正常数倍。这里 $F=G_\beta f_R$，$\tau_e$ 用这两个真实宽端重抽。原首次命中不等式在该温度从每个键收取 $cF_uF_{u+e}^3\tau_e^4=c A_e^4/(F_u^3 F_{u+e})$。平台中的两磁势皆至多 $C_f u_{\beta,R}$。对 $cR^3$ 枚键求和，临界未归一负四点支配同温值，再除 $V_{c,R}^2\asymp_f R^6u_R^2$，即得 (1)。可先固定 $\beta,R$ 在有限自由盒计算再耗尽，亚临界两点绝对可和。最后的临界宽窗固定，热导数始终在完整自由态读取。[首次命中原不等式 (11)](current-encounter.md#从普通-fk-割键到四磁源首次命中) · [原近邻热钟](../../critical-3d-ising-free-tangent/work/massive-kinetic-clock.md)

例如在任意两枚真正温度 $\beta_1<\beta_2<c$，令 $v_i=\chi(\beta_i)$。把 (1) 的正部放回积分，并用铁磁单调性，得到只需端点的版本

$$
 d_R^{1/4}\ \ge\
 \frac{c_2[\ u_{\beta_2,r}-u_{\beta_1,r}-
       C_2r^3 q_{\beta_2}(\lfloor R/C_2\rfloor)\log(v_2/v_1)\ ]_+}
 {(\beta_2-\beta_1)R^{3/4}\sqrt{u_R}\,u_{\beta_2,R}} .
 \tag{2}
$$

$v_2$ 可以很大。只要该处实际的轴向磁尾足够轻，(1)–(2) 仍可检测核心的热增量。

## 用普通磁腿的一个分位数定位整段

令 $\beta(v)$ 为 $\chi(\beta(v))=v$ 的实际温度。给定 $0<\eta<1/4$，选择 $r$ 使冷端
$$
             \sum_{|x|_\infty>r}G_{\beta(2w)}(x)\le \eta w/8 .
 \tag{3}
$$
也可将左侧换为这段 $[w,2w]$ 在 $Q_r$ 外实际建立的磁量。取充分大的固定 $C_3$、$R=\lceil C_3r\rceil$。存在 $E_w\subset[w,2w]$、$|[w,2w]\setminus E_w|\le\eta w$，使对其中每个真实温度都有

$$
          d_R\ \ge\
         \frac{c\,w^4 p(v)^4}{R^3 u_R^2} .
 \tag{4}
$$

确实，实际易感率时钟的正性给 $\int_w^{2w}\Pr_v(|a-b|_\infty>r\mid S)\,dv\le\eta w/8$。除去至多 $\eta w/2$ 的历时，该条件概率至多 $1/4$。上节远处相消的 $C'(r/R)^3$ 上盖可再取至多 $1/4$，从而条件两端均在 $Q_R$ 的概率至少一半。每个内键的 $A_e\ge c v^2p(v)$，在首次命中式中可只用 $F\le v$ 得 (4)。这一步允许轻的长腿在二阶矩或指数关联长度中占主要地位。

因此只要 $p(v)$ 在该段一份大于 $\eta w$ 的实际历时上至少为 $c R^{3/4}\sqrt{u_R}/w$，就有原临界非高斯子列。全段其他时刻的分离率可以任意低。原半方差温宽涉及逆分离概率，少数很慢的时刻可以支配该温宽，(4) 仍能使用其余的真温度。

例如，假设端点的真实轴值满足 $q_c(r)\asymp r^{-3/2}(\log r)^a$，$a>0$，且沿一列 $w\to\infty$ 可取 (3) 的 $r\le C w^{2/3}(\log w)^{-b}$。可直接放大至此确定半径。若超过 $\eta w$ 的历时上 $p(v)\ge c(\log w)^{-s}$，由 MMS 的 $u_R\asymp R^{3/2}(\log R)^a$ 和 (4)，有

$$
        d_R\gtrsim
          \max\{(\log R)^{-1},(\log w)^{6b-2a-4s}\}.                 \tag{5}
$$

第一项来自 $H_R^2/B_R$，因 $B_R\asymp(\log R)^{2a+1}$。在 $3b=a+2s$ 时第二项已经排除全高斯，严格超过时这些输入彼此不相容。若冷端分位数与 $u_r\asymp w$ 的临界磁半径可比，则 $b=2a/3$，关于热分离率的门槛为 $s\le a/2$。该条件尚未经原模型独立验证。它没有给 $\ell_{\beta(2w)}$ 或 $\xi_{\beta(2w)}$ 任何上盖。

也可只测这一段的真温宽 $\Delta_w=\beta(2w)-\beta(w)$。由 $\Delta_w=\int_w^{2w}dv/[6v^2p(v)]$，至少一半历时有 $p(v)\ge c/(w\Delta_w)$。以 $\eta<1/4$ 将这部分与 $E_w$ 相交，得到 $d_R\gtrsim[R^3u_R^2\Delta_w^4]^{-1}$。式 (5) 中 $p$ 的历时条件因而可由 $w\Delta_w\lesssim(\log w)^s$ 替代。在 $\beta(2w)$ 至 $c$ 之间无论还有多长热尾，已测到的倍增段仍可单独使用。

## 同温历史泡的幅度

若全高斯，端点的慢变泡给每个固定 $K<\infty$ 及所有满足 $B_R^{-K}\le\chi(\beta)/u_R\le B_R^K$ 的实际温度以

$$
                \log B(\beta)/\log B_R\longrightarrow1,\qquad
                B(\beta)=\sum_x G_\beta(x)^2 ,
 \tag{6}
$$

在整个温带一致。为证，设 $P_R=R^{-1/2}\sum_{j\le R}(j+2)q_c(j)$。壳上 Cauchy–Schwarz 及 Duminil-Copin–Panis 的临界点态界给 $c/\sqrt{B_R}\le H_R\le C P_R\le C'\sqrt{B_R}$。由同温热宽及锐长度比较，$\delta u_R\le C_K B_R^{K+1}$、$\xi_\beta/R\le C_K B_R^{K+1}$，其中 $\delta=c-\beta$。$s_-=\lfloor R B_R^{-M}\rfloor$、$s_+=\lceil R B_R^M\rceil$ 取充分大的固定 $M=M(K)$。用 $u_{s_-}/u_R\le C B_R(s_-/R)^{3/2}$ 得 $\delta u_{s_-}=o(1)$，原温窗的泡稳定界使 $B_{\beta,s_-}\ge(1-o(1))B_{s_-}$。在 $s_+$ 之外，正转移的指数尾给 $B(\beta)\le(1+o(1))B_{C s_+}$。慢变使这两个比较半径之间各二幂的 $\log(B_{2s}/B_s)=o(1)$，历时为 $O_M(\log B_R)$，故两端 $\log B_{s_\pm}/\log B_R\to1$。若这段各二幂的最大相对泡增量乘 $\log B_R$ 还趋零，同证有 $B(\beta)/B_R\to1$。这项一致性使用两点平方和及锐长度，未使用边际轴值的正则变化。[同温长度、热宽及小温差稳定 (3)–(6)](../../critical-3d-ising-free-tangent/work/near-critical-length-amplitude.md) · [DCP 的三维临界分母](https://arxiv.org/html/2404.05700v2#S1)

各实际半径还有一个收支。由 $B_{2r}-B_r\le C H_r^2$ 及首碰下盖，$\sum_{j=m}^{n}d_{2^j}\ge c\log(B_{2^{n+1}}/B_{2^m})$。原三维 $B_{2^n}/n\to\infty$，因此 $\limsup_j j\,d_{2^j}\ge c'>0$。否则从任意晚时刻起将 $d_{2^j}\le c' /j$ 求和会给 $B_{2^n}\le C n^{1/2}$，取足够小的 $c'$ 即矛盾。此推论允许 $d_{2^j}$ 趋零，定量排除其在所有充分大半径都为 $o(1/\log R)$。[三维原泡超过对数的定理 (7)](../../critical-3d-ising-lorentzian/work/marginal-shell-scale.md#轴向尺度轮廓与出现频率)

## 每个指定半径的温宽和它以前的好环

固定非负非零的光滑宽窗 $f$，令 $\beta_-(R)$ 为它的方差减半温度，$T_R=(1-\beta_-(R)/c)u_R$。对 $p_*=3/2$，取 $D>1$、$0<\vartheta<\log D$，置 $r_j=\lfloor\exp(D^j)\rfloor$ 并记
$$
 k(R)=\#\{j\ge1:r_{j+1}\le R,\ B_{r_{j+1}}\ge e^\vartheta B_{r_j}\},
 \qquad A_R=e+\max_{2\le s\le R}H_s^2 .
$$
则每个充分大的 $R$ 有
$$
 \log(e+T_R)\ \ge\ c_1 k(R)-C
      \ \ge\ c_2\,\frac{\log\log R}{1+\log A_R}-C'.                  \tag{6a}
$$
这里测的是**该半径本身**在原无限态的半温宽。同一批好环也给每个当前谷的四点树图上盖
$$
                d_R\le C R^{-3/2}+C H_R^2 e^{-c_3 k(R)} .            \tag{6b}
$$
例如若存在固定 $D,\vartheta$，使 $B_{\lfloor r^D\rfloor}\ge e^{2\vartheta} B_r$ 对所有充分大整数 $r$ 成立，则某个 $\kappa>0$ 使每个大 $R$ 都有 $d_R\le C H_R^2(\log R)^{-\kappa}$、$T_R\ge c(\log R)^{\kappa/4}$。常数由真实泡增长参数确定。

为证，沿用原好环的多电流混合及计数。此处 $G_c(x)=|x|^{-3/2+o(1)}$，普通正边界单臂至多 $r^{-3/4+o(1)}$。因此在给定固定色数、近根及内报告位于 $Q_n$、远根及外报告在 $Q_N$ 之外时，$N\ge n^{D_0}$、$D_0$ 充分大固定，临界内外乘积绝对误差至多 $C/\sqrt{\log n}$，对任意远端一致。具体地，Panis 的 (5.13)–(5.25) 在 $n<s<m<M<N$ 上的总失误至多 $C[s^2/m+n^2s^{-1/2}+M^4 N^{-1/2}]$。首项为原式 (5.15)。第二项使用临界普通 FK 从内面过至外面的上界 $Cn^2 s^{-1/2}$，第三项再以临界 $G_c(x)\ge c(1+|x|)^{-2}$ 支付 (5.23) 的条件磁端。取 $s=n^6,m=n^{16},M=m^4,N=M^{12}$。原定理 5.3、引理 5.4 给至少 $c\log n$ 个稀疏正规环及 $C/\sqrt{\log n}$ 的转换误差。先在正规远端用 (5.31) 比较转换权，随后以 $N$ 为下一次内半径再用同一个分解。第二次的中介端都在第一次的适用区，先取一个边际再取一般外事件，给出任意远端的乘积误差。只要将 $D_0$ 固定到容纳两层幂间距即可。[一般远端的两层转换](../../critical-3d-ising-lorentzian/work/bubble-growth-window.md#消除不规则远端对换源的影响) · [Panis 定理 5.3 及式 (5.13)–(5.35)](https://arxiv.org/html/2406.15243v2#S5) · [边际普通正边界单臂](boundary-marginal.md)

在每个计入 $k(R)$ 的好环，$B_{r_{j+1}}-B_{r_j}\ge(1-e^{-\vartheta})B_{r_{j+1}}$，且 $B_{2r_{j+1}}\le C B_{r_{j+1}}$。两套独立的同根磁臂加真空的一访与两访二矩遂给正常数相遇率。两侧各加两个固定大幂相隔的保护环。实际骨架晚返或剥离后余图渡越的误差在每对 $s<t$ 上至多 $C s^2t^2q_c(\lfloor t/2\rfloor)^2=o(1)$。远端平移比由 $|v|\ll|x|^{1-\epsilon}$ 时 $|G_c(x-v)/G_c(x)-1|\le C|v||x|^{-1+o(1)}$ 支付。这使用三维点态量纲与原格梯度。删去开头、末尾固定个指标，中间按固定间隔稀疏，仍有 $c k(R)-C$ 个完整原环，其支撑都在 $Q_{\sqrt R/8}$ 内，任何两个相邻支撑都留足混合幂距。可预先放大固定间隔，使第 $i$ 次 $C/\sqrt{\log n_i}$ 的费用至多 $(1-q_0)q_0^{i-1}$，$q_0<1$ 依赖给定的单环命中率。原部分换源与确定性环计数便对互距大于 $\sqrt R$ 的四个外磁端，以 $C e^{-c_3 k(R)}$ 乘全树图。这里允许环中增量集中在其一个端部。树图以本窗积分，余下至少一对距离不超过 $\sqrt R$ 的部分用交叉配对，即得 (6b)。同一上盖适用于宏观 $\ell^1+\ell^\infty$ 范数有界的可移动四枚宽源，只乘各范数的积：近对的费用直接由交叉配对，树心至远处的磁势用滑动红外的 $1/|z|$ 上盖，或用原卷积行和、四次范数估计。[完整好环和原格换源](../../critical-3d-ising-lorentzian/work/sparse-bubble-jump.md#将有增量的物理环完整放入保护区) · [四源多环计数 (CP13)–(CP25)](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/current-pressure.md#4-separated-annuli-with-exponentially-small-avoidance-probability) · [平滑树图 (5)](../../critical-3d-ising-lorentzian/work/marginal-current-tree.md#有界磁化率振幅上的实际高斯性)

用同一真实磁窗的 $d_R\ge cH_R^2/T_R^4$，因 $H_R^2=R^{o(1)}$、$k(R)=O(\log\log R)$，得 (6a) 首式。对每个 $s\le R$ 有 $c\log(2+s)\le B_s\le C A_R\log(2+s)$。因此每个完整的 $\log(B_{r_{j+1}}/B_{r_j})$ 至多 $C_D+\log A_R$，未计入者至多 $\vartheta$。截至 $R$ 之前最后一个完整指标 $n$ 时，所有增量之和至少 $n\log D-O_D(1)$，且 $n=(\log\log R)/\log D+O_D(1)$。由 $\vartheta<\log D$ 得次式。[当前半方差温带给出的下盖 (13)](current-encounter.md#从普通-fk-割键到四磁源首次命中)

对**温宽历史最大值**，更直接的既有结论已比 $\exp(c\sqrt{\log\log R})$ 强。若 $N=\log\log R$，原无条件前缀下盖给 $\log(2+\max_{s\le R}s^{3/2}q_c(s))\ge c\sqrt{N\log N}$。由 $H_s\ge cs^{3/2}q_c(s)$、$T_s\gtrsim\sqrt{H_s}$，在 $w=c_fu_s$ 的真温度又有 $T_s\le C_f[c-\beta(w)]w$，该大小也传给相应热前缀。此处只须选 $c_f$ 使 $\|f_s\|_2^2w\le V_{c,s}/2$，且 $\log\log u_s=\log\log s+O(1)$ 由 $cs\le u_s\le Cs^2$。因而把全模型的 $[c-\beta]\chi(\beta)$ 上盖为 $\exp(o(\sqrt{\log\log\chi}))$ 已经违反原无条件下限。全尾 $q_c(r)\asymp r^{-3/2}(\log\log r)^a$ 亦早已排除。(6a) 的新增量词是可对给定的晚 $R$ 及其实际好环测 $T_R$，它可以位于更早的大振幅记录之后。[原无条件前缀式 (1)](../../critical-3d-ising-lorentzian/work/local-bubble-jump.md) · [加强的前缀式 (1)](../../critical-3d-ising-lorentzian/work/marked-bubble-annulus.md)

## 慢变轴值在当前谷须支付的环数

设真实轴值 $q_c(r)=r^{-3/2}\ell(r)$，其中 $\ell$ 只对物理半径 $r$ 正慢变，允许它在对数坐标上不规则，并可从先前的峰降下很远。则对上述任意固定 $D,\vartheta$，每个充分大的 $R$ 有
$$
                   \log(2+\ell(R))\ge c_4 k(R)-C_4 .                \tag{6c}
$$
特别地，若每个固定幂次环满足上一节的正相对增量，则存在 $a>0$，使 $\ell(R)\ge c(\log R)^a$ 在每个充分大半径成立。以往同一平方泡条件在一般轴值上给某个 $\limsup$ 下盖。这里增添的是物理半径的正则变化，所得约束落到**该半径自己的谷值**，不需要其振幅支配过去各尺度。[平方泡增长给出的原上极限 (1)–(2)](../../critical-3d-ising-lorentzian/work/bubble-growth-window.md) · [无界历史与当前泡图的原比较](../../critical-3d-ising-lorentzian/work/bubble-amplitude-budget.md)

证明直接复用实际格点精度对偶。由正则变化与已知边际壳定理，$H_R\asymp\ell(R)\to\infty$。令 $g=H_R$。Potter 界对每个充分大 $R$ 给 $u_s/u_R\le C(s/R)^{5/4}$ 于 $1\le s\le R$，以及 $G_c(z)/(u_R/R^3)\le C[R/(1+|z|)]^{7/4}$ 于各固定宏观盒。$\sum_{n\le CR}(n+2)q_c(n)\le C u_R/R$ 也只付当前尺度的 $u_R$，由上述历史隔二幂求和得到。[真实边际壳定理 (1)、(7)](../../critical-3d-ising-lorentzian/work/marginal-shell-scale.md) · [正则边际的核与热幅度](../../critical-3d-ising-free-tangent/work/near-critical-length-amplitude.md#正则边际支的热响应落在泡图给定的温度带内)

如 (6c) 失败，可取 $k(R)/\log(2+g)\to\infty$。式 (6b) 的移动源版给实际误差 $e_R=C[R^{-3/2}+g^2 e^{-c_3k(R)}]$。对每个固定 $M$ 都有 $g^M e_R\to0$。在 $I=Q_{\lfloor\delta R\rfloor}$、$S=Q_R\setminus I$、$O=\mathbb Z^3\setminus Q_R$ 取 $\delta=g^{-2}$，以 $\chi_R^{-1}$ 为每站单位钟。固定宽度 $R/2$ 的真实折叠试验给总出口质量期望 $C q_c(cR)[u_{CR}+R\sum_{n\le CR}(n+2)q_c(n)]\le C g^2$；全部短跳的期望至多 $Cq_c(cR)u_{2\delta R+2}\le Cg^2(\delta+1/R)^{5/4}=o(1)$。故存在同一确定出口核，其总质量至多 $Cg^2$，短跳质量至多 $1/2$。清除壳上响钟的普通双真空分量，真实余图的内外双线性磁量对单位宏观 $\ell^1+\ell^\infty$ 源至多 $Cg^2/\sqrt t$。真实清除与初始磁核的线性预解误差则至多 $C(1+t)^7 e_R^{1/6}$。原定量证明只使用上面的 $7/4$ 行包络和移动宽源缺口，因而常数对当前所有这些谷一致。格上操作可在固定 $R,t$ 先自由耗尽。[确定折叠出口和真实穿壳清除 (2)–(5)](../../critical-3d-ising-lorentzian/work/stopped-shell-contact.md) · [移动源的双线性误差与筛分 (3)–(5)](../../critical-3d-ising-lorentzian/work/logarithmic-shell-exclusion.md#有限强度的双线性误差)

在格胞内积中以 $\chi_R^{-1}G_c$ 为矩阵 $C_R$，$Q=C_R^{-1}$。轴向正则变化、离对角径向切核和上面的短距行和给固定穿孔动量上的 $Q(k)\to c|k|^{3/2}$。在内窗放单位质量的平滑近似恒等核，在 $O$ 固定一枚外测试，对两者分别作三轴各三阶格差分，所得源记作 $f,g'$。原格精度证人保证可预选外测试，使 $|\langle f,Qg'\rangle_R|\ge c_0$，且 $\|Qf\|_*+\|Qg'\|_*\le C\delta^{-K}$，$K$ 固定。这里 $\delta R\to\infty$，格差分严格支撑在相应内、外窗。精度配对极限由支配收敛给出：内测试的 Fourier 变换有共同多项式上盖，外测试快降，$\prod_i k_i^6 |k|^{3/2}$ 非多项式。这个步骤要求固定频率收敛，不要求其误差比 $1/g$ 的幂更小。线性预解 $(Q+t\mathbf1_S)^{-1}$ 与两源的对偶恒等式于是给
$$
  c_0\le C\delta^{-2K}
       [(1+g^2)t^{-1/2}+(1+t)^7 e_R^{1/6}].
$$
取 $t=g^{16(K+1)}$，右边趋零，得 (6c)。这也明确区分了早先可任意高的振幅峰与当前接受清除检验的半径。[有界代价的原格精度证人及对偶恒等式 (7)–(9)](../../critical-3d-ising-lorentzian/work/logarithmic-shell-exclusion.md#有统一源费用的原格精度证人)


## 只用临界两点检查格上运动方程

以下只读临界的 $G=G_c$。记 $h=u_R/R^3$、$b=B_{CR}/H_R^2$，$C$ 是足够大的固定数。选择满足 $q_c(12R)\ge c_0 h$ 的一列，$c_0>0$ 固定，包括临界归一两点有单一正质量 Yukawa 峰的子列。对固定放缩质量 $m>0$ 定义

$$
 K_m=-\Delta_{\rm lat}+m^2/R^2,\qquad
 E_m(t)=\left[\frac{R^4}{h}(K_m^2 G)(2t e_3)\right]^{1/2}
                 \quad(t\text{ 为整数},\ t\ge2).
 \tag{7}
$$

$\Delta_{\rm lat}f(x)=\sum_{|e|_1=1}[f(x+e)-f(x)]$。$E_m(t)$ 只需轴上及离轴至多两个格步的真实二点。反射正性使方根非负。取法向平移的正转移谱，$K_m\sigma$ 是有限支撑的实奇观测且关于自身中心的法向反射对称，所以此反射范数随 $t$ 非增。

若全高斯，取任意 $s=s(R)\to\infty$、$s/R\to0$，及固定 $\lambda>0$ 使 $\log(R/s)\ge\lambda b$。则有

$$
 \frac {c_3}{b}\ \le\
 C\!\!\sum_{\substack{s\le u\lesssim R\\u=2^j s,\ j\ge0}}
     (u/R)^2 E_m(\lfloor c_4 u\rfloor)
            [q_c(\lfloor c_4u\rfloor)/h]^{3/2}
             +C_m E_m(\lfloor c_4 R\rfloor).                         \tag{8}
$$

常数可依 $c_0$；$c_4>0$ 可固定取小。可以检验任一固定 $m>0$，$m$ 在正数紧区间中时常数一致。若在 $c_4s\le t\le R$ 真有 $q_c(t)\le C h(R/t)^p$、$p<4/3$，右边至多 $C_m E_m(\lfloor c_4s\rfloor)$。只要这项为 $o(1/b)$ 就得到原非高斯子列。$p=4/3$ 时需再乘 $1+\log(R/s)$，$p>4/3$ 时需乘 $(R/s)^{3p/2-2}$。这里的 $p$ 是当前一段的上盖，可以在 $p_*=3/2$ 时只检验一段局部库仑窗；(8) 本身直接使用实际 $q_c$。在 $b=O(\log R)$ 时允许任意固定 $s=R^\alpha$、$0<\alpha<1$，因而能到达对数的边际。这个判据对同一半径以外的热尾没有要求。

**四个固定端的初值。** 令 $a=-Re_1$、$b_1=0$、$c_1=Re_1$、$x_0=3Re_2$，$S=[-R,R]e_1$，$W(y)=-U_4(a,b_1,c_1,y)/h^2$。在四个确定磁端的首碰不等式中，将共同标记限于 $Q_{R/8}(2Re_3)$。从四个真实端到该窗的腿均在 $ch$ 与 $Ch$ 之间，下界用 $q_c(12R)\ge c_0h$ 和 MMS，上界用体行和。该不等式的分子 $T^2\gtrsim R^6h^8$，两项 $D$ 各至多 $C R^3 h^4 B_{CR}$。故 $W(x_0)\ge c/b$。四点的极小配对上盖给所有 $y$ 上 $0\le W(y)\le C$，因为从 $y$ 到三个轴端中总有一端的间距至少为 $R$。[保留全部确定外端的原首碰式 (14)](marked-arm-recoloring.md#首次碰到两个靶以前可换哪一条源)

**管外的差分。** 写 $u=\mathrm{dist}_\infty(y,S)$，$u\ge s$。取一个坐标法向和一张整数格面将 $y$ 与三轴端隔开，双方离面均至少 $c_4u+2$。当 $y$ 的第一坐标落在线段投影外，可在达到距离的坐标上选面，投影内则取横向达到距离的轴。应用反射空间的 Cauchy–Schwarz，一端是 $K_m\sigma_y$，另一端是
$$
 Y=\sigma_a\sigma_{b_1}\sigma_{c_1}
         -G(a,b_1)\sigma_{c_1}-G(b_1,c_1)\sigma_a-G(c_1,a)\sigma_{b_1}.
$$
前端范数至多 $R^{-2}\sqrt h\,E_m(\lfloor c_4u\rfloor)$。$u\le R$ 时，$Y$ 的反射平方范数由六点 Wick 上盖及它的线性项支付，每一配对腿最多 $Cq_c(\lfloor c_4u\rfloor)$。在 $u\ge R$ 时，三端及其三个像点的任一完全配对至少一根跨面。该腿最多 $C q_c(\lfloor c_4u\rfloor)$，其余各最多 $C h$，三枚线性项也满足同一总上盖。由此得
$$
 |K_m W(y)|\ \le\ C R^{-2} E_m(\lfloor c_4u\rfloor)
 \begin{cases}
 [q_c(\lfloor c_4u\rfloor)/h]^{3/2},&s\le u\le R,\\
 [q_c(\lfloor c_4u\rfloor)/h]^{1/2},&u>R.
 \end{cases}
$$

**真实格上的管边界。** 用带杀灭率 $m^2/R^2$ 的格点简单随机游走解管外 Dirichlet 问题。管内壳 $u\le\operatorname{dist}_\infty(y,S)\le2u$、$u\le R$ 有 $O(Ru^2)$ 个站，离 $x_0$ 至少 $cR$ 的部分格 Green 上盖为 $C/R$。最后一个 $u\asymp R$ 的壳也可直接用总 Green 质量 $R^2/m^2$。在 $u\ge R$ 全部用此质量，就得到 (8) 的两项差分费用。剩余的收费是首次碰到厚 $s$ 线段时的 $W$。

从 $x_0$ 命中长 $L$、厚 $s$ 且离 $x_0$ 至少 $cR$ 的轴段，其未杀灭概率至多 $CL/[R(1+\log(L/s))]$，这里 $L\ge2s$。事实上，轴段厚管上的单位概率荷在距离 $O(t)$ 内的点对质量至少 $ct/L$，由沿轴分成 $O(L/t)$ 个长 $t$ 的盒可见，$s\le t\le L$。按二幂 $t$ 对三维格 Green 核 $\asymp(1+|z|)^{-1}$ 的能量求和，得管容量至多 $CL/[1+\log(L/s)]$。远点的命中概率由该容量乘以 $C/R$ 上盖。

给定 $0<\epsilon<1/10$，先将每枚轴端前后长 $2\epsilon R$ 的三段取出。在这些段用 $W\le C$，命中总费用至多 $C\epsilon/[1+\log(\epsilon R/s)]$。其余管边界上四个点沿第一轴的坐标两两相距至少 $c\epsilon R$，全高斯时其 $W=o_\epsilon(1)$ 一致成立。为说明此处不需要平方泡与 $H_R^2$ 可比，在各个轴向时间空隙保留 $c_\epsilon R$ 个转移步。以 $j=O(\eta R)$ 平移空隙以后的一组点，反射两边各自的尖端范数由相互宏观分离的 Wick 腿支付，乘积至多 $C_\epsilon h^2$。法向用 $\|(1-e^{-jH})e^{-c_\epsilon R H}\|\le C_\epsilon |j|/R$，切向用原硬谱锥，归一化误差均为 $C_\epsilon\eta$。平移各间距的三个坐标并作小盒平均，再利用全格共同平移。对固定 $\eta>0$，所得归一化四点由正性、固定宽源覆盖及 $C_{\epsilon,\eta}d_R$ 上盖。先取尺度极限再令 $\eta\downarrow0$ 即得一致小量。这是分离格端转移估计的单次差分，只用了这些固定正空隙上的 $G\le C_\epsilon h$。[分离格端的转移差分证明](../../critical-3d-ising-lorentzian/work/separated-aperture-cumulant.md#分离原端的任意阶转移估计) · [原时间与切向动量的谱锥](../../critical-3d-ising-lorentzian/work/local-transfer-cone.md)

于是管边值费用乘 $\log(R/s)$ 后的上极限至多 $C\epsilon$。送 $\epsilon\downarrow0$ 得 $o(1)/\log(R/s)$，由 $\log(R/s)\ge\lambda b$ 可以从 $W(x_0)\ge c/b$ 中吸收。这证明 (8)。若只知 $W\le C$，同一证明给 $C/\log(R/s)$，就失去了任意固定 $\lambda>0$ 这项余量。对某个真实峰只有固定倍率的 Yukawa 切向时，(7) 还没有相对于 $1/b$ 及其移动内半径的精度。

在有真实内向库仑上盖 $q_c(t)\le C hR/t$ 的峰上，可以把回看区间进一步缩短。在 $b\to\infty$ 的子列，取 $L=K\sqrt b$、$s=\lfloor R e^{-L}\rfloor\to\infty$，其中 $K$ 充分大、固定。若该上盖适用于 $c_4s\le t\le R$，则对任意固定 $m>0$ 有纯原核下盖
$$
       \sup_{c_4s\le t\le R}\sqrt{t/R}\,E_m(\lfloor t\rfloor)
                              \ge c_m b^{-3/2}.                      \tag{9}
$$
可将 $c_4$ 再固定缩小以容纳整格取整。这条式子也可以不假定该列高斯。

记左边为 $\eta$。每一枚管内二幂壳在 (8) 的差分费用最多 $C\eta$。首次在细管碰到 $y$ 后，若 $y_1\ge0$ 就移动 $-Re_1$，反之移动 $Re_1$。以独立的同一格点游走将这个端点送往包住余下三端的厚 $4s$ 半线段管，其起点距该管至少 $cR$。这次若碰到 $z$，两次在任一预定原轴端 $k$ 的 $t$ 邻域内停下的概率至多
$$
           C\,[(t/R)/(1+\log(t/s))]^2,\qquad s\le t\le R .
$$
第一次用上述容量，第二次在给定 $y$ 后仍独立，管的选择只有两种。事件只要求停在所列子段，可由曾碰该子段从上支付。

第二次的反射平方须同时计算。把剩下三点中最近的轴端与 $y$ 组成 $A=\sigma_y\sigma_k$，$\mu=E A$，另一轴端记为 $j$，距这对至少 $cR$。在 $\|(A-\mu)\sigma_j\|_{\rm OS}^2$ 展开式中，GKS 给 $E[A\sigma_j\theta\sigma_j]\ge\mu G(j,\theta j)$。故六点 Wick 上盖中的 $\mu^2G(j,\theta j)$ 被另外三项抵消。对高度为 $u$ 的壳，其余一次跨面配对至多 $C(\mu h+h^2)q_c(c_4u)$，三次跨面配对至多 $Cq_c(c_4u)^3$。另两枚原线性扣除的系数皆为 $O(h)$。因此这次的三端范数除以 $h^{3/2}$，至多为此前的 $C[q_c(c_4u)/h]^{3/2}$ 加 $C(1+\sqrt{\mu/h})[q_c(c_4u)/h]^{1/2}$。由第一次的分段容量和库仑上盖，$E[\mathbf1_{\rm hit}\sqrt{\mu/h}]\le C\sum_{s\le t\lesssim R}(t/R)^{1/2}/[1+\log(t/s)]\le C$，半径取二幂。故两次差分合计仍是 $C_m\eta(1+L)$；$u\gtrsim R$ 用带杀灭 Green 的总质量。

最后四端含两个相距 $R$ 的原轴端和 $y,z$。若 $y,z$ 同落在距一枚原轴端 $O(t)$ 以内，并且两者中较远者与它相距 $\asymp t$，可将此较远者与该端配成一根磁腿，另一根宏观长。其它情形皆可用两根宏观长腿作极小配对。两次返回实际格距均至少为 $s-O(1)$。因此末端 $W$ 的期望至多 $C\sum_{s\le t\lesssim R}(t/R)/[1+\log(t/s)]^2\le C/(1+L)^2$，这里还包括两处分别在两个不同原端附近的情形。逐壳求和从 $t\le\sqrt{sR}$ 和余段拆开即可。于是 $c/b\le C/(1+L)^2+C_m\eta(1+L)$。取足够大的固定 $K$ 得 (9)。例如若 $H_R/b^{3/2}\to\infty$，具有上述实际内向库仑段且 (7) 的余量在该窗只为 $O(H_R^{-1}\sqrt{R/t})$ 的正质量历程已经排除。三个整层差的转移谱方差使用另一份实际观测，不能拿它的 $H_R^{-2}$ 下盖当作 (7) 的上盖。
