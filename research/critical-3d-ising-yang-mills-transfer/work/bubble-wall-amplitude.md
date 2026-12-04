# 平方泡半径上的同温有线臂与自由半盒出口

在三维临界最近邻 Ising 原自由态，记 $c=\beta_c$、$q(b)=G_c(be_1)$、$u_b=\sum_{Q_b}G_c$、$h_b=u_b/b^3$、$J_b=u_b^2/b^3$。令 $d=d_{Cb}$ 是一枚固定宽正平台体窗的方差归一负四阶，平台盖住下述两侧体源及其所需的平移。固定非零非负光滑体窗 $f$。取充分小、与所需泡份额无关的固定二幂比例 $\lambda>0$，置 $R=\lfloor\lambda b\rfloor$。在原全格令 $\beta_b<c$ 为 $\sum f(x/R)\sigma_x$ 的零场方差降至临界一半的实际温度。以下比较对整个 $[\beta_b,c]$ 同时成立。

在底面自由的半盒 $[-r,r]^2\times[0,r]$ 内，$V_\beta(r)$ 是底面中心通往顶侧面的自由出口磁通，每枚出边乘 $\beta$。$p_\beta^+(n)$ 是全正外围立方中心磁化。存在 $\theta_f>0$，使对每个固定 $0<\epsilon<1/8$，只要原临界体量满足
$$
                    u_{\lfloor\epsilon R\rfloor}\le\theta_f u_R,       \tag{1}
$$
所有充分大的此类 $b$ 及所有 $\beta_b\le\beta\le c$ 都有
$$
 b^2\sqrt{h_b}\ p^+_\beta(\lfloor b/2\rfloor)
          \min_{1\le r\le b}V_\beta(r)\ \ge\ c_{\epsilon,f}\,d^{-1/2}.
                                                                         \tag{2}
$$
取整均在原格进行。$\theta_f,\lambda$ 只依窗和固定几何。式 (2) 不需自由面易感率上盖，也不需指定两点的慢变因子。右侧四阶、半值温度和式 (1) 用的都是这一个 $b$ 的原模型数据。

## 半值温度保有一段实际近腿

滑动红外给 $u_b\le C(b/R)^2u_R$，从而 $h_R\ge c_0(b/R)h_b$。所有固定比例距离 $\alpha b$ 的全格磁腿均至多 $C_\alpha h_b$，由轴向单调和立方求和即可。任取 $\beta\in[\beta_b,c]$。同温方差至少为 $c_fR^3u_R$。在该方差的两端和中，相距至多 $\epsilon R$ 的部分至多为 $C_fR^3u_{\lfloor\epsilon R\rfloor}$。固定 $\theta_f$ 让这项不超过一半。按 MMS 以上盖轴腿控制余下各项，得到
$$
 q_\beta(\lfloor c_1\epsilon R\rfloor)\ge c'_f h_R
                                \ge c''_f\lambda^{-1}h_b .            \tag{3}
$$
这里 $c_1,c'_f,c''_f$ 均独立于 $\epsilon,\lambda$。可以先取 $\lambda$ 使最后一项超过下述走廊的六面镜费 $C h_b$ 再加 $h_b$。同一 $\lambda$ 也给 $u_R\asymp_\lambda u_b$ 和 $J_R\asymp_\lambda J_b$。原热四点式于是保证 $(c-\beta_b)u_b\ge c_{f,\lambda}(J_b/d)^{1/4}$，因为小窗未归一负四阶受大平台支配，两窗方差的比只花固定常数。[实际半方差温带 (13)](current-encounter.md) · [滑动红外及体量比](surface-magnetic-scale.md)

取真自由盒 $\Omega=[-8b,8b]^2\times[0,8b]$。底面 $P_+=[3b,5b]\times[-b,b]\times\{0\}$，$P_-$ 是其关于 $x_1=0$ 的像。上半盒下面邻接其镜像，只在 $P_+$ 恢复实际强度 $\beta$ 的原竖键，得到 $D$。下方源 $F$ 是以 $(4b,0,-b/2)$ 为心、半宽 $b/16$ 的体自旋和。在走廊上从 $y\in F$ 垂直穿孔至深度 $[b/2,b]$，再切向走到 $|v_1|\le b,\ |v_2|\le b/8$ 的 $v$。每点距缺键均至少固定比例 $b$。由 (3) 及有限立方的六面反射，每对沿走廊相距不超过 $c_2\epsilon R$ 的站有 $G_{D,\beta}\ge h_b$，其中 $c_2$ 固定取小。这里以临界 $C h_b$ 上盖暖图的镜费，只以下盖 (3) 使用暖磁腿。

沿走廊逐段用同一自由图的两访下盖。若中转小盒为 $U$，前端 $y$、下一站 $v'$ 到 $U$ 的距离至少 $c_3\epsilon R$，则
$$
 G_D(y,v')\ \ge\
 \frac{[\sum_{z\in U}G_D(y,z)G_D(z,v')]^2}
 {2\sum_{z,w\in U}G_D(y,z)G_D(z,w)G_D(w,v')} .
$$
小盒边宽是固定比例 $\epsilon R$，在固定 $\epsilon,\lambda$ 后，至多 $C/(\epsilon\lambda)$ 次传递。分母的两枚外腿各至多 $C_{\epsilon,\lambda}h_b$，盒内总和至多 $C b^3u_b$。故 $G_D(v,F)\ge c_{\epsilon,f}b^3h_b$。下岸每枚孔端到 $F$ 的磁势至多 $C b^3h_b$。对 $(v,F,F,F)$ 同时平移四槽，利用未归一负四阶在增域、升至 $c$ 时的单调性，得 $-\kappa_{4,D,\beta}(v,F,F,F)\le C d\,b^9h_b^2$。下侧体源的正负场比较遂给每个上述 $v$ 在同温原自由盒中的逐站磁化
$$
        m_{\Omega,\beta,s P_+}(v)\ge c_{\epsilon,f}s
                       \exp[-C_{\epsilon,f}d s^2/h_b],\qquad s>0.      \tag{4}
$$
具体地，在 $F$ 上给 $\pm t$ 场，磁功下盖为 $tG_D(v,F)\exp[t^2\kappa_{4,D,\beta}(v,F,F,F)/(6G_D(v,F))]$。孔端的不合边际至多 $Ctb^3h_b$；给定有号报告后对不合地址用 GHS 平均，以 $s=C'tb^3h_b$ 的确定场上盖。端间所用的原竖键均保持 $\beta$，且充分大 $b$ 有 $\beta_b\ge c/2$。[原有限半盒的错孔与两访走廊](weak-surface-bulk-response.md) · [体源磁功及有号面场比较 (2)–(4)](half-space-field-scale.md)

## 从镜的另一侧量磁功

记 $S_+,S_-$ 为两张底片的自旋和，$I(s)=\log\frac{E_0e^{s(S_++S_-)}}{(E_0e^{sS_+})^2}$。所有平均都在同一个 $\Omega,\beta$ 上计算。令 $X_-$ 为 $-b\le x_1\le-b/2,\ |x_2|\le b/8,\ b/2\le x_3\le b$ 内自旋的算术平均，$X_+=\vartheta X_-$ 为镜像。两枚三维体窗均有 $\asymp b^3$ 站，故 $V=\operatorname{Var}_0(X_++X_-)\le C h_b$，同侧与异侧的二点在全格体量中分别都可求和。

在切向镜面对 $e^{sS_+}$ 与 $e^{tX_-}$ 作反射正性 Cauchy–Schwarz。再用 Jensen 和零场 GHS 的指数矩界，对所有 $t\ge0$ 有
$$
 t E_{sP_+}X_-\le \log E_{sP_+}e^{tX_-}
                \le \tfrac12 I(s)+\tfrac14 t^2V .
$$
优化得 $I(s)\ge 2(E_{sP_+}X_-)^2/V$。另一方面，积分两片场并用 GHS 给 $I(s)\le s\sum_{x\in P_-}m_x(sP_+)$。以 $Z_{++},Z_{+-}$ 为两片在 $(s,s),(s,-s)$ 时的真配分，FKG 给 $\log(Z_{++}/Z_{+-})\ge I(s)$。代 $s=T\sqrt{h_b}$ 得
$$
 \log(Z_{++}/Z_{+-})\ \ge\ I(s)\ \ge\
        c_{\epsilon,f}T^2e^{-C_{\epsilon,f}dT^2},\qquad
 \frac1{|P_-|}\sum_{x\in P_-}m_x(sP_+)
     \ge \frac{c_{\epsilon,f}T}{b^2\sqrt{h_b}}e^{-C_{\epsilon,f}dT^2}.
                                                                         \tag{5}
$$
两张片的单片磁功在 $I(s)$ 中按各自的实际配分扣掉。对镜上二维探针，其方差另须用二维壳和控制；这里 (5) 只用两枚三维探针各自的体方差，在只知 (1) 的半径亦成立。在高泡份额上若需要同时保留原二维探针，还可交上短距好事件 $q(t)\le Kq(b)(b/t)^a$、$3/2<a<2$；任一固定宽二维磁片的临界平均方差均至多 $C_aK h_b$，每片单独按二维壳相加可得。[两弱片的单片磁功和赔率](coplanar-surface-field.md) · [平方泡的二维可积短腿 (2)](bubble-sampled-shell.md)

对 $x\in P_-$，由 $x$ 向上切半宽、高度均为 $r\le b$ 的自由半盒。其内没有场，出边后端到 $P_+$ 至少为固定倍 $b$；该站磁化由同温全正立方 $p_\beta^+(\lfloor b/2\rfloor)$ 上盖。Simon–Lieb 因此对每个 $r$ 给 $m_x(sP_+)\le V_\beta(r)p_\beta^+(\lfloor b/2\rfloor)$。在 (5) 取 $T=d^{-1/2}$ 即得 (2)。相同的 (5) 给两张有限弱片在真实半值温度的同异号配分比至少 $\exp(c_{\epsilon,f}/d)$。[真实半盒出口切割 (10)](localized-magnetic-defect.md)

## 一枚半径同时保有的份额

令 $S_N=\int_1^N b^2q(b)^2\,db$，按 $d\mu_N=b^2q(b)^2\,db/S_N$ 抽半径并在使用格域时取整。假设全部子列高斯，则 $S_N\to\infty$、$u_b=b^{3/2+o(1)}$、$d_{Cb}\to0$。式 (1) 的失配份额有显式上盖
$$
 \limsup_N\mu_N\{u_{\lfloor\epsilon R\rfloor}>\theta_f u_R\}
             \le C_f\epsilon^3/\lambda .                              \tag{6}
$$
事实上 $u_R\ge c\lambda^2 b^3q(b)$，由滑动红外及 $b^3q(b)\le C u_b$。用非增的轴核上盖实际短距体量，有限格取整的常数可含于积分上端的固定倍。对每个 $0<x\le1$，换元得 $\|q(bx)/q(b)\|_{L^2(\mu_N)}\le x^{-3/2}(1+C/S_N)^{1/2}$，在 $[0,1]$ 上用有界正插值。Minkowski 遂将 $u_{\lfloor\epsilon R\rfloor}/u_R$ 的二范数从上控制为 $C\lambda^{-2}\int_0^{C\epsilon\lambda}x^{1/2}dx\le C\lambda^{-1/2}\epsilon^{3/2}$，固定有界半径的泡份额趋零。Chebyshev 即给 (6)。因而任给 $\eta>0$，可固定 $\epsilon$ 使 (2)、(5) 在至少 $1-\eta-o(1)$ 的同一批泡半径、包括各自真实 $\beta_b$ 的整段温带成立。没有对两个因子分别选半径。

还有两个确定性的选择。若 $u_b/b^{3/2}$ 在此前尺度创高，则 $u_{\lfloor\epsilon R\rfloor}/u_R\le C\lambda^{-1/2}\epsilon^{3/2}$，由纪录上盖分子、滑动红外下盖分母。这一次固定小 $\epsilon$ 即适用于每个充分大纪录。另取 $b=2^j,\epsilon=2^{-L}$，$\lambda$ 如前亦为固定二幂。一般平方边际下，$\log_2(u_R/u_{2^{-L}R})$ 在前 $n$ 枚二幂的平均趋于 $3L/2$，由前后错位 $L$ 项及 $\log_2u_{2^n}=(3/2+o(1))n$。每项至多为 $2L+C$，失配时至多为 $A=\log_2(1/\theta_f)$。满足 (1) 的下前缀密度遂至少为 $(3L/2-A)/(2L+C-A)$。任意预定 $\delta>0$ 均可取一个固定 $L$，使同温乘积下盖和弱片赔率在下二幂密度至少 $3/4-\delta$ 的半径同时成立。此密度是从原点数起的前缀密度。

于是全高斯要求 (2) 左端的温带下确界在原泡权下依概率趋于无穷，更精确地，乘上 $\sqrt{d_{Cb}}$ 后其倒数在该泡权下紧。如果一列泡中有固定正份额能在任一指定的带内温度把这项实乘积上盖为常数，便有原场非高斯子列。对振幅纪录中的任一无穷子列亦可如此检验。剩余的独立输入是对同一真实半盒出口和有线磁化的上盖，或对同一有限盒两片扣除各自磁功后的赔率上盖。
