# 宽窗电流在错开的标点上怎样接回本色根

在原三维最近邻零场临界自由态上，取固定非负光滑磁窗 $f=f_R$，在其内平台取固定比例立方 $W$。记 $G$ 为两点，$u_r=\sum_{Q_r}G$、$B_r=\sum_{Q_r}G^2$、$h_r=u_r/r^3$、$J_r=u_rh_r$，并写 $F=Gf$、$V=G(f,f)$、$d_R=-\kappa_4(M_f)/V^2$。先固定 $R$ 并作自由耗尽。以下的电流、额外测试磁臂及平移标点均处于该原态。

## 两枚近标点只付外部的平方泡

独立抽两套普通 $ff+0$ 电流，端对按 $f_i f_jG(i,j)/V$ 选取。$K_i$ 为各套的完整源分量，$S$ 为第一套只用原有源颜色的本色根。置 $\rho_x=F_x^2/V=\Pr(x\in K_1)$。对 $1\le s\le c_0R$，令 $W+Q_s$ 仍在固定平台邻域，其中 $\rho_y\asymp h_R$。考虑同一对样本上的标点数及单侧命中率
$$
 N_s=\frac1{|Q_s|}\sum_{x\in W,\ z\in Q_s}
             \frac{h_R}{\rho_{x+z}}\mathbf1_{\{x\in K_1,\ x+z\in K_2\}},
 \qquad a_s=\frac{E[N_s\mathbf1_{\{S\cap K_2\ne\varnothing\}}]}{EN_s}.
$$
有仅依固定磁窗与平台的常数，使
$$
 EN_s\asymp J_R,\qquad
 E N_s^2\le C J_R[ J_s+B_{CR}-B_{\lfloor c s\rfloor}],\qquad
 d_R\ge c\,\frac{J_R a_s^2}{J_s+B_{CR}-B_{\lfloor c s\rfloor}}.       \tag{1}
$$
首项恰为 $h_R\sum_{x\in W}\rho_x$。单套两访至多 $2F_xF_{x'}G(x-x')/V$。两套独立，故二阶矩至多
$$
 C J_R\sum_{|v|_\infty\le CR}G(v)
          \frac1{|Q_s|^2}\sum_{z,z'\in Q_s}G(v+z-z').
$$
在 $|v|\le4s$，位移差的每个取值概率至多 $1/|Q_s|$，这部分至多 $C u_{6s}^2/s^3\le C J_s$。在 $|v|>4s$，两因子均至多 $q(\lfloor |v|/2\rfloor)$，其中 $q(r)=G(re_1)$，距离用最大范数。按壳计数并用 $G(w)\ge q(3|w|)$，其和至多 $C(B_{CR}-B_{\lfloor c s\rfloor})$，可取固定小 $c$ 并放大 $C$。固定倍径的 $u_{6s}\le C u_s$ 同样由 MMS 与壳计数得到。最后由单侧增广界 $\Pr(S\cap K_2\ne\varnothing)\le d_R$ 及 Cauchy–Schwarz 得 (1)。[本色加单侧真空的配分比较、两访与四点](bubble-four-point-bound.md#去掉共点偏置)

按 $N_s$ 加权并选择其中一对标点，$x$ 的律恰为 $\lambda_x=\rho_x/\sum_W\rho$，$z$ 独立均匀于 $Q_s$。给定 $x,y=x+z$，两套各自按 $x\in K_1$、$y\in K_2$ 的条件律独立。特别，第二套的总整数可由两份独立的 $yb$ 源生成，每份端点按 $f_bG(y,b)/F_y$ 抽。该表示包含两条都接到真实远端的本色路。[逐标点的两臂换源](bubble-four-point-bound.md#在真实共同点选择配对)

## 可以直接移走一条远处相遇的本色磁臂

抽 $x\sim\lambda$ 和第一套的 $x\in K_1$ 条件律，再独立按 $f_bG(x,b)/F_x$ 抽端及普通 $xb$ 源。令 $\Gamma$ 为从 $x$ 出发的有序奇边迹擦环所得的真实简单路。在一个给定的 $S$ 上，以下只问这条磁臂是否在距 $x$ 超过 $t$ 处遇 $S$。设 $s<l<t$，外端在 $x+Q_{2t}$ 以外时，记从 $x$ 换至 $y\in x+Q_s$ 对 $x+Q_l$ 外部边报告的总变差上盖为 $e_{s,l}$。设这些 $xb$ 源的有序迹首达 $x+\partial Q_t$ 后再返 $x+Q_l$ 的概率至多 $v_{l,t}$。若 $G(x,b)/G(y,b)\le C$ 在上述远端区一致成立，则
$$
 \Pr\{\Gamma\cap S\cap(x+Q_t)^c\ne\varnothing\}
    \le C a_s+C\,u_{2t}/u_R+e_{s,l}+v_{l,t}.                          \tag{2}
$$
给定 $x,S,b$，只查 $b$ 能否通过 $x+Q_l$ 外的本色路接到 $S$。除去晚返，$\Gamma$ 的任何上述远碰都交出此报告，其概率在挪动近根时至多差 $e_{s,l}$。由于 $F_x,F_y\asymp u_R$，远端的两种实际抽样权之比有界。新 $yb$ 本色路连同它的远端逐记录属于标在 $y$ 的第二套完整根，所以对 $z$ 平均后该报告受 $C a_s$ 支付。近外端的原抽样概率至多 $C u_{2t}/u_R$。证明只在一份独立测试臂上花一次换端误差。若只见到两色并图远处有桥，桥中可以使用测试臂以外的中性单位，(2) 的外部报告须另行证实。

例如当 $q(r)\asymp r^{-3/2}(\log r)^\alpha$，$\alpha$ 固定时，取 $s=\lfloor R/(\log R)^A\rfloor$、$l=\lceil s(\log R)^K\rceil$、$t=\lceil l(\log R)^K\rceil$，先定足够大的 $K$ 再定 $A>2K$。保护环给 $e_{s,l}+v_{l,t}=o(1)$，远端的比值由 MMS 与包络支付。晚返估计在 $|b-x|\ge2t$ 时也适用：有序迹前两段的两访计数只留 $G(w,b)/G(x,b)$，$w\in x+Q_{2l}$，此比一致有界；外端薄时 $|v-x|=t$ 的 $G(v,b)/G(x,b)$ 也一致有界。薄例外用两端同一局部降温即可。再由分壳，$(J_s+B_{CR}-B_{\lfloor cs\rfloor})/J_R\le C_A(1+\log\log R)$。若 (2) 左侧沿某列有固定正下界，原宽窗即在同列满足 $d_R\ge c/(1+\log\log R)$。[正则包络的外边报告与换端 (7)](magnetic-annulus-guard.md#可移动的近根及小窗外的实际接通) · [有序迹晚返的热冷比较 (3)](mixed-root-bridge.md#真骨架的晚返回)

## 一枚普通本色根在许多分开的盒内受到实际命中

在仍开放的固定正对数幂 $q(r)\asymp r^{-3/2}(\log r)^\alpha$、$\alpha>0$ 上，任一列若 $\limsup d_R(1+\log\log R)>0$，就已有子列 $d_R\ge c/(1+\log\log R)$。在每条 $d_R(1+\log\log R)\to0$ 的子列上可取
$$
 \log\log R\ll v_R\ll\min(\log R,1/d_R),\qquad
 s=\lfloor R e^{-v_R}\rfloor,\quad
 l=\lceil s(\log R)^K\rceil,\quad t=\lceil l(\log R)^K\rceil.
$$
对上段的固定大 $K$，在这些窗口上有
$$
 \Pr\{\Gamma\cap S\cap(x+Q_t)^c\ne\varnothing\}=o(1).                 \tag{3}
$$
确实，从 $cs$ 到 $CR$ 有 $O(1+v_R)$ 个二幂壳，每壳的平方和及 $J_s$ 都至多 $C J_R$，因为 $\log s\sim\log R$。由 (1) 有 $a_s\le C\sqrt{d_R(1+v_R)}=o(1)$。$t/R\to0$，故 $u_{2t}/u_R=o(1)$。换端与有限远端晚返余量同上段，代 (2) 得 (3)。有限尺度式 (1)–(2) 亦可保留每个 $R$ 自己所测的平方泡增量及保护费用。三维原模型已由无条件峰值界排除了全尾子对数幂振幅。[真实原尺度峰值 (5)](adaptive-bubble-doubling.md#在同一前缀另选可检验的协方差)

另一方面，在同一套 $x\in K_1$ 条件律上，令 $r_x(S)$ 为上述独立 $x$ 臂在任何位置遇 $S$ 的概率。对每个固定 $x$，首碰前换源给 $\Pr_x(r_x(S)\le\eta)\le C\eta$，$0<\eta<1/2$。令 $r_x^{(t)}(S)$ 只计在 $x+Q_t$ 内的实际路径相遇。由 (3) 与 Markov，对固定小 $\eta$ 有
$$
 \Pr_{\lambda,\,x\in K_1}\{r_x^{(t)}(S)<\eta\}\le C\eta+o_\eta(1).
                                                                         \tag{4}
$$
因为 $r_x-r_x^{(t)}$ 至多为远碰率，而 $r_x<2\eta$ 的比例已有逐点上盖。此处测试路可取上述擦环后的真路；原注入的探索用未擦环的查询，作为靶的独立路径允许事先按此规则选。[任意条独立本色靶路的逐标下尾 (15)](marked-arm-recoloring.md#首次碰到两个靶以前可换哪一条源)

撤去偏置可在同一份普通 $ff+0$ 图中同时保住许多这样的站。确切地，存在固定 $c_1,c_2,c_3>0$，使以至少 $c_1$ 的概率，可在 $W\cap K_1$ 选出至少 $c_2u_R/u_t$ 枚两两相距超过 $5t$ 的站 $x_i$，每站都有 $r_{x_i}^{(t)}(S)\ge c_3$。每次遇到的都是同一枚普通 $ff$ 本色根的实际站。

为证，$E|K_1\cap W|\asymp u_R$，由单套两访有 $E|K_1\cap W|^2\le C u_R^2$，故以固定正概率有至少 $c u_R$ 个站。由 (4)，坏站数的均值至多 $(C\eta+o_\eta(1))u_R$。将 $W$ 按边长 $t$ 的固定格盒平铺，$m_C=|K_1\cap W\cap C|$，两访还给 $E\sum_C m_C^2\le C u_R u_t$。选 $\eta=c_3$ 充分小并对后两项使用 Markov，可在正概率的同一批样本中保有 $c' u_R$ 个好站和 $\sum_Cm_C^2\le C' u_Ru_t$。Cauchy–Schwarz 及对格盒作固定种间隔着色即得站列。给定此图，可以从各站各抽一枚独立的真实测试磁臂；以趋一的条件概率，有固定正比例的臂在彼此不交的这些盒邻域遇到 $S$，因为 $u_R/u_t\to\infty$。即使要求其外端在 $x_i+Q_{2t}$ 以外，每次只少 $o(1)$ 的概率。

## 冻结本色根后的一张真实条件方差预算

任一有限无场铁磁图都可把许多独立开局改为对同一枚第二根的计数。只揭出第一套的真本色根 $S$，包括内部整数与跨出边为零的报告。在其补图重抽该色的普通真空，并独立抽一份全域真空。这正好生成给定 $S$ 的 $K_1$。令 $m_x=m_x(S)=\Pr(x\in K_1\mid S)$。对任一确定非负权 $w_x$，有
$$
 d_f\ge
 \frac{(\sum_x w_x\rho_x^2)^2}
 {4\sum_{x,x'}w_xw_{x'}\Pr(x,x'\in K_2)\,E[m_x m_{x'}]},\qquad
 d_f=-\kappa_4(M_f)/V^2.                                               \tag{5}
$$
取 $N=\sum_xw_xm_x\mathbf1_{x\in K_2}$，给定 $S$ 时所有指示数读自**同一枚**独立 $K_2$。条件于 $x\in K_2$，从 $x$ 抽一条真 $xf$ 路可逐记录留在 $K_2$，由两臂表示。故
$$
 E[N\mathbf1_{S\cap K_2\ne\varnothing}]
 \ge\sum_x w_x\rho_x E[m_x r_x(S)]
 =\sum_x w_x\rho_x^2 E[r_x(S)\mid x\in K_1]
 \ge\tfrac12\sum_xw_x\rho_x^2.
$$
最后一步用共点重拆 (15) 的一次矩。在未条件的两套试验上 $\Pr(S\cap K_2\ne\varnothing)\le d_f$，加 Cauchy–Schwarz 即得 (5)。分母里两枚 $m$ 也可用共享同一完整 $S$、独立重抽其余整数的两个续流 $K,K'$ 来读。取 $w=\mathbf1_W$，用两访可把分母上盖为 $C h_R\,E\sum_{x\in K\cap W,y\in K'\cap W}G(x-y)$。因而只要此交叉能量至多 $C u_R^2 h_R$，就有原宽窗的正常数接通。

相较使用同一枚 $K$ 作两次计数，(5) 在有限图精确减去了条件方差。令 $I_x=\mathbf1_{x\in K_1}$、$P_{xx'}=\Pr(x,x'\in K_2)$，$w$ 亦表示相应的对角矩阵。两种二矩分母之差（省去因子四）是
$$
 E\,\mathrm{tr}\,[wPw\operatorname{Cov}(I\mid S)]\ \ge\ 0.           \tag{6}
$$
两个矩阵都半正定。采用两访上盖中的 $G$ 作为矩阵时也有完全相同的方差扣除。此比较无需逐坐标条件正关联，也无须先证明许多磁臂属于同一枚独立第二根。

条件密度 $m_x$ 亦可用一枚与 $S$ 独立的原双真空分量 $C_x^0$ 直接读出，逐个固定 $S,x$ 有
$$
        m_x(S)\ \le\ \Pr^{0,0}_H(C_x^0\cap S\ne\varnothing)
                \ \le\ 2m_x(S).                                      \tag{6a}
$$
当 $x\in S$ 三项的两个概率都为一。其余情形置 $E=H-S$，在 $E,E$ 的双真空揭出 $x$ 的完整分量 $C$，含边界零边。其真空配分比较为 $\theta_C=Z_{H-C}Z_E/(Z_H Z_{E-C})\in[0,1]$，其中 $Z$ 按独立站归一，区间上盖来自 GKS。恢复第二色至 $H$ 后，所有避开 $S$ 的相同完整记录只多一枚 $\theta_C$；恢复两色则多 $\theta_C^2$。故给定 $S$ 后原 $K_1$ 与 $x$ 不相接的概率为 $E\theta_C$，原全图独立双真空的 $C_x^0$ 避 $S$ 的概率为 $E\theta_C^2$。由 $1-\theta\le1-\theta^2\le2(1-\theta)$ 即得。不同 $x$ 的上述覆盖可以在同一枚独立全图双真空上同时取；求 $m_xm_y$ 的可比试验则用两份独立双真空覆盖同一个已冻结的 $S$。

还可从这份原条件律直接下盖 (1) 的 $a_s$。置 $M=\sum_{x\in W}\rho_x$，在移位计数中保留 $W$ 的边界零延拓，
$$
 k_y=\mathbf1_W(y)m_y,\qquad
 \bar k_y=|Q_s|^{-1}\sum_{x\in y+Q_s}\mathbf1_W(x)m_x,\qquad
 L_s=M^{-1}E\sum_y\min(k_y,\bar k_y).
$$
则 $0\le L_s\le1$ 且 $a_s\ge c L_s^2$。事实上标在 $y$ 的第二根逐记录包含测试 $yf$ 路，故 $a_s\ge M^{-1}E\sum_y\bar k_y r_y(S)$。在 $r_y<\eta$ 的站，$E\sum k_y/M$ 的这部分至多 $C\eta$，由 (15) 和原标记的精确条件密度。其余站用 $\min(k_y,\bar k_y)$，得 $a_s\ge\eta(L_s-C\eta)$，选 $\eta=c L_s$ 即得。$L_s$ 只读一枚确定本色根后的真实访问概率与其平移平均，完全免除分别比较每一枚稀有远桥。在正对数幂及上述 $s=R/(\log R)^A$ 的取值，任一列若 $L_s$ 有正下界，就给 $d_R\ge c/(1+\log\log R)$。要得到正常数，还需把 (5) 的交叉磁能压到所给门槛，或在固定宏观平移范围保有一份这样的重叠。

## 只有仍贴近本色根的标记需要支付内层能量

设 $F_l$ 为原 $x\sim\lambda,\ x\in K_1$ 的标记在 $\operatorname{dist}_\infty(x,S)>l$ 的概率。此处 $F_l$ 是一个概率，与两点势 $F_x$ 以尺度或站指标区分。令 $v(l)$ 上盖这些远站的 $m_x(S)$。当两点具有 $q(r)\asymp r^{-3/2}\ell(r)$ 的正慢变振幅时，
$$
 d_R\ \ge\ c\,\frac{J_R F_l^4}
               {J_s+B_{CR}-B_{\lfloor cs\rfloor}+u_s v(l)}.          \tag{7}
$$
这里 $1\le s\le c_0R$，$l\ge4$。下段的镜面估计给全格原态的 $v(l)\le12q(2l)$。

具体地，在 (5) 的随机测量 $N$ 中，用 $m_x\mathbf1_{\{\operatorname{dist}(x,S)>l\}}$ 代替 $m_x$。由逐标下尾 (15)，$E_{\lambda,x\in K_1}[r_x(S)\mathbf1_{\{\operatorname{dist}>l\}}]\ge\eta(F_l-C\eta)$，故选 $\eta=cF_l$ 后，$E[N\mathbf1_{S\cap K_2\ne\varnothing}]\ge c J_R F_l^2$。以单套两访上盖第二根，前述 $EN^2$ 至多是 $Ch_R$ 乘真实条件密度的 $G$ 能量。两指标距离至多 $4s$ 的能量至多 $C u_R u_s v(l)$，用一端的逐站上盖及 $E\sum_W m_x\le C u_R$。

对远指标，令 $G_s$ 是两端各平滑一次均匀 $Q_s$ 位移所得的原磁核。$G_s$ 半正定且逐项非负。在 $|x-y|>4s$ 由 MMS 与固定倍率比较有 $G(x-y)\le C G_s(x-y)$。舍去远端及 $\operatorname{dist}>l$ 的限制，条件 Jensen 按整个 $G_s$ 二次型使用，得到
$$
 E\sum_{x,y\in W}G_s(x-y)m_xm_y
 \le E\sum_{x,y\in W\cap K_1}G_s(x-y)
 \le C u_R[J_s+B_{CR}-B_{\lfloor c s\rfloor}].
$$
末项是 (1) 同一卷积和。原核的截断不必半正定。两种能量相加即证 (7)。

## 全格双真空的镜面费用与本色根的足迹

以下各式对原三维临界自由态的全部尺度成立。对每个 $x$ 和整数 $l\ge1$，全格普通双真空有
$$
 \Pr^{0,0}\{C_x^0\cap(x+\partial Q_l)\ne\varnothing\}
         \le 6[2q(2l)-q(2l)^2]\le12q(2l).                            \tag{8}
$$
有限反射比较允许两枚标签都放在 $x$，此时源边界为空，$G(x,x)=1$，标记分量即含 $x$ 的完整双真空分量。对距 $x$ 为 $l$ 的一个坐标镜面，其不触概率至少 $(1-G(x,\theta x))^2$。在偶环面应用时同一反射还有正对的第二个固定面；对两个固定面的命中上盖也涵盖第一个面。对六面求和即可。先固定 $R,l$ 并耗尽环面；到达 $x+\partial Q_l$ 在首次到达时已由有限盒内的边见证，各像点两点取原自由态的值。[有限反射比较 (10)–(14)，含重复标签与偶环面](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/native-component-finite-volume-localization.md) · [一枚镜面的不触平方界 (3)](../../critical-3d-ising-lorentzian/work/folded-brownian-barrier.md#真不触面的完整记录)

由 (6a)，对每份冻结的 $S$，距 $S$ 超过 $l$ 的每个 $x$ 有 $m_x(S)\le12q(2l)$。这里 (8) 用在**独立的全图双真空**，因此可以先固定本色根；没有在随机删域内反射。对固定的窗尺度，磁端均在有限支撑；以同一反射式对每对固定源加其真空估计越出远盒的概率，至多为固定有限个趋于零的像点二点除以该源的原二点。双真空由 (8) 同样紧。故 (6a) 和下述带标及独立测试的估计也可先在偶环面证明，将根记录截在大固定盒内后耗尽，再撤去截断。

取任一确定 $w\ge0$ 支撑在 $W$，记 $M_w=\sum_x w_x>0$、$U_w=\sup_{x\in W}\sum_{y\in W}G(x-y)w_y$。$\Pr_{*,w}$ 是先按 $w_x\rho_x/\sum w_y\rho_y$ 抽 $x$，再条件于第一套的 $x\in K_1$；$r_x(S)$ 仍是独立真实 $xf$ 路命中本色根的概率。保留这一实际命中率，直接得到
$$
 \begin{split}
 \sum_{x\in W}w_x E_S r_x(S)^2&\le C d_R U_w/h_R,\\
 E_{*,w}\!\left[\frac{r_x(S)^2}{m_x(S)}\right]
     &\le \frac{C d_R U_w}{h_R^2 M_w},\\
 d_R&\ge c\,\frac{h_R^2 M_w}{q(2l)U_w}\,
       \Pr_{*,w}(\operatorname{dist}_\infty(x,S)>l)^3 .               \tag{9}
 \end{split}
$$
第一行的期望取未标记的普通 $ff$ 本色根。为证，给一枚独立 $K_2$ 赋分 $N=\sum_x w_xr_x(S)\mathbf1_{x\in K_2}$。标在 $x$ 的第二套含一条独立 $xf$ 测试路，故 $E[N\mathbf1_{S\cap K_2\ne\varnothing}]\ge\sum_xw_x\rho_x E_S r_x(S)^2$。用两访和 $2r_x r_y\le r_x^2+r_y^2$，有 $EN^2\le C h_R U_w\sum w_x E_S r_x^2$。以 Cauchy–Schwarz 和单侧原四点界即得第一行。换回原标记时 $S$ 的密度正比于 $m_x(S)$，且 $\sum w_x\rho_x\asymp h_R M_w$，得第二行；零密度处原标记不取样。由 (15)，对任一标记事件 $A$，取 $\tau=c\Pr_{*,w}(A)$ 有 $E_{*,w}[r_x^2\mathbf1_A]\ge\tau^2(\Pr_{*,w}(A)-C\tau)\ge c'\Pr_{*,w}(A)^3$。在远离 $S$ 事件再用 (8) 即得末行。在只选 $r_x(S)\ge\tau$ 的标记时，远离概率直接受 $C d_R q(2l)U_w/(\tau^2 h_R^2M_w)$ 上盖。

特别对 $w=\mathbf1_W$，$U_w\lesssim u_R$，$M_w\asymp R^3$。故 $F_l\le C[d_R q(2l)/h_R]^{1/3}$。对 $l\le R$，MMS 和内盒壳计数给 $q(2l)\le C u_R/l^3$，从而 $F_l\le C(R/l)d_R^{1/3}$。固定任意 $\eta>0$ 有 $d_R\ge c_\eta F_{\lfloor\eta R\rfloor}^3$，长宽比可变时只须 $d_R q(2l)/h_R\to0$ 就有 $F_l\to0$。在 $u_R/R^{3/2}$ 的向内前缀新高列，$q(2l)/h_R\le C(R/l)^{3/2}$，故可达 $l\gg R d_R^{2/3}$。该列上一张固定比例格平面片的均匀站权也有 $U_w/M_w\le C h_R$，因每个平面二幂壳有 $O(j^2)$ 个站而两点上盖为 $C h_R(R/j)^{3/2}$。因此平面内的标记具有同样的末行估计。

原几何的另一个定量后果只用一枚 $S$。对 $w=\mathbf1_W$ 设 $A_\tau(S)=\{x\in W:r_x(S)\ge\tau\}$，$0<\tau<1/2$，则
$$
 \frac{E_S|A_\tau|}{|W|}\le C d_R/\tau^2,\qquad
 \frac{E|K_1\cap(W\setminus A_\tau)|}{E|K_1\cap W|}\le C\tau,
 \qquad
 \Pr_*\{m_x(S)\le b h_R/d_R\}\le C b^{1/3}.                         \tag{10}
$$
前两项分别为 (9) 首行和逐标下尾。(9) 次行在 $m_x\le b h_R/d_R$ 上给 $E_*[r_x^2\mathbf1_A]\le Cb$，即得第三项。用 (6a) 还可将其中的 $m_x$ 换为独立原双真空 $C_x^0$ 命中同一枚 $S$ 的概率。故只读本色根而选出的稀少格站，能承载近乎全部的增广磁标记，其典型真空命中率相较未条件的一访单位 $h_R$ 至少增长到 $h_R/d_R$ 的量级。

取 $\tau=d_R^{1/3}$ 时，$A_\tau$ 的体积分数与漏掉的磁标记份额均为 $O(d_R^{1/3})$ 于 $d_R\to0$。也可完全用真实零源边生成一批覆盖站。给定 $S$，独立抽 $n$ 份全图双真空，将每份里所有碰到 $S$ 的分量取并，记作 $D_n$。所有格站共用同一批双真空，另将原 $K_1$ 的续流保持独立。由 (6a) 和并界，
$$
 \frac{E|D_n\cap W|}{|W|}\le C n h_R,\qquad
 \frac{E|K_1\cap(W\setminus D_n)|}{E|K_1\cap W|}
       \le C\min\{1,[d_R/(n h_R)]^{1/3}\}.                          \tag{10a}
$$
给定 $S,x$ 时漏掉率至多 $\exp(-n m_x)$；在原标记律对 (10) 的下尾作 Laplace 积分即给右项。取 $n=\lceil d_R^{1/4}/h_R\rceil$，两项均至多 $C(d_R^{1/4}+h_R)$。这些真覆盖簇全部实际碰到同一本色根；每份真空都用于全窗，未对不同标记宣称独立。

若 $d_R\to0$，给 $K_1\cap W$ 每站质量 $u_R^{-1}$，得到的随机正测度在空间缩放 $R^{-1}$ 后，其距本色根超过任意固定 $\eta$ 的质量均值趋零。也可把每枚站的质量移动到最近的 $S$ 站；磁端在固定窗内，所有移动距离至多 $CR$。由上面的 $F_l$ 尾，宏观单位的平均移动距离至多 $C d_R^{1/3}[1+\log(1/d_R)]+C/R$，前缀新高列还可改为 $C d_R^{1/3}+C/R$。于是共同弱极限的增广占据测度支撑在本色根的闭足迹上。这个结论允许两枚独立本色根在同一宏观位置附近仍无真正的格站接通。

在上述前缀新高列，所得足迹以固定正概率承载维数至少 $3/2$ 的非零测度。写 $\mu_R=u_R^{-1}\sum_{x\in K_1\cap W}\delta_{x/R}$。对任意固定 $0<p<3/2$，由两访有
$$
 E\iint (|z-z'|_\infty+R^{-1})^{-p}\,d\mu_R(z)d\mu_R(z')
 \le \frac C{u_R}\sum_{|v|\le CR}G(v)
                    \bigg(\frac R{1+|v|}\bigg)^p\le C_p .          \tag{11}
$$
最后的二幂壳和按 $G(v)\le C h_R[R/(1+|v|)]^{3/2}$ 收敛。由一、二访，$E\mu_R(1)\ge c$ 且 $E\mu_R(1)^2\le C$，故每个极限都有固定正概率质量非零。在固定足够大的宏观紧盒中取本色闭足迹的 Hausdorff 子列，盒子可选到每个 $W$ 站的一枚最近 $S$ 站始终位于其中。对 (11) 先截断对角核再过极限，任一共同极限测度几乎必然对所有有理 $p<3/2$ 有限能量。非零质量和足迹支撑给所称维数。相同计数也给端点核 $|z-z'|^{-3/2}/[1+|\log|z-z'||]^{1+\epsilon}$ 的有限能量，任意固定 $\epsilon>0$；内壳的额外费用之和为 $\sum_{j\ge1}j^{-1-\epsilon}$。无修正端点能量仍可能发散。
