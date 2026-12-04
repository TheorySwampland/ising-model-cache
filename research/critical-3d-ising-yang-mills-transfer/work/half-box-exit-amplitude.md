# 错开切向的真门与自由半盒出口

在三维原最近邻格，记 $c=\beta_c$、$q(r)=G_c(0,re_1)$、$h_b=u_b/b^3$、$d=d_{Cb}$。$H_{\partial,\beta}(k)$ 为真实自由半空间同面、相距 $k$ 的坐标轴两点，$p_\beta^+(n)$ 为同温全正外围立方中心磁化。令 $\beta_b$ 为[原体窗的半值温度](bubble-wall-amplitude.md)。在该文 (1) 的半径，取同一个 $R=\lfloor\lambda b\rfloor$、固定 $\epsilon$ 满足 $u_{\lfloor\epsilon R\rfloor}\le\theta_f u_R$。如全部原磁场子列高斯，以下比较在 $\beta_b\le\beta\le c$ 的**整段真实温带**成立。

在 $[-8b,8b]^2\times[0,8b]$ 中只保留镜面 $x_1=0$ 内的格片
$$
 \Gamma=\{0\}\times[-b,b]\times[b/4,2b],
$$
删掉该镜面中的其余站，两侧原键保持 $\beta$。记所得自由图为 $\Omega$，$\Omega_-$ 为其 $x_1\le-1$ 一侧。底面两张场片 $P_\pm$ 横半宽为 $b$、中心为 $(\pm4b,4b,0)$，$S_\pm$ 为各片的自旋和。令 $y^-=y-e_1$ 对 $y\in\Gamma$。仅在 $P_+$ 给正场 $s=\sqrt{h_b/d}$，将 $\Omega$ 上这次测得的站磁化记为 $m_y$。则
$$
 \frac{1}{\sqrt d}\ \le\
 C_{\epsilon,f}\frac{b^2\sqrt{h_b}}{|P_-|}
       \sum_{x\in P_-}\sum_{y\in\Gamma}
                   \beta G_{\Omega_-,\beta}(x,y^-)\,m_y
 \ \le\ C'_{\epsilon,f}\,
       \frac{p_\beta^+(\lfloor b/2\rfloor)}{\sqrt{h_b}}\,
                  b u_b H_{\partial,\beta}(2b).                       \tag{1}
$$
第一个上盖保留当次图中每个门站的实际受场响应及对应的未缝磁腿。第二个上盖只量一个真实半空间两点和一个真实有线一臂，切向距离始终是 $2b$，没有把端距换成 $b^{1-o(1)}$。单独看最后这个乘积，旧深部磁化下盖与普通共面零场腿已分别要求两个因子至少为 $c/\sqrt d,c'$；额外的约束是第一项所保留的**同门取权**及下文的真穿越数。

## 深磁窗穿过同一扇门

关于 $x_1=0$ 取镜像三维体窗 $X_\pm$，每个都是 $b/2\le \pm x_1\le b,\ |x_2|\le b/8,\ b/2\le x_3\le b$ 中的自旋平均。它们各有 $\asymp b^3$ 个站。只在 $P_+$ 的下方接回下半盒的原竖键，下方体源放在 $(4b,4b,-b/2)$ 周围的半宽 $b/16$ 立方。到 $X_-$ 任一点的折线先在 $P_+$ 内垂直穿孔，留在 $x_1\simeq4b$ 调整 $x_2$ 到目标值，再沿第一坐标穿 $\Gamma$；高度可在 $[b/2,b]$。沿线始终能放半宽 $c_2 b$ 的完整原立方，包括最后一次穿 $\Gamma$ 的区段。镜面缺站与底面缺键距这条走廊均有固定比例 $b$ 的余量。

由体窗半值及短距质量条件，$q_\beta(\lfloor c_3\epsilon R\rfloor)\ge c_f h_R\ge c'_f\lambda^{-1}h_b$。选 $\lambda$ 充分小即支配走廊自由内盒的六面镜费。有限个小立方的真实两访不等式沿上述折线传递，给深站至下方体源的磁权至少 $c_{\epsilon,f}b^3h_b$。每个下岸孔端的同源磁权至多 $Cb^3h_b$，而未归一混合负四阶由增域、升温及共同平移，上盖为 $C d b^9h_b^2$。在下源施 $\pm t$，给定有号下界外报告、用 DSS 比较两套场及 GHS 合并随机不合地址，得到 $E_{sP_+}X_-\ge c_{\epsilon,f}s$。这些是[原暖温走廊的 (3)–(4)](bubble-wall-amplitude.md#半值温度保有一段实际近腿) 对同一固定比例的新走廊的应用；没有以增域从未开门的旧图向删图取下盖。

令 $I=\log[E_0 e^{s(S_++S_-)}/(E_0 e^{sS_+})^2]$。切向镜面仍保持全部剩余键。对 $e^{sS_+}$ 与 $e^{tX_-}$ 作反射 Cauchy–Schwarz，用 $\operatorname{Var}_0(X_++X_-)\le Ch_b$ 及 GHS 指数矩，得 $I\ge c_{\epsilon,f}/d$。沿 $P_-$ 的场积分又有 $I\le s\sum_{x\in P_-}m_x$。两枚三维窗的方差只用体内行和；无需二维格面方差的短距包络。[用镜像三维窗扣除两片各自的磁功](bubble-wall-amplitude.md#从镜的另一侧量磁功)

对 $x\in P_-$ 用无场左半图作一次 Simon–Lieb 切割，出边恰是 $(y^-,y)$、$y\in\Gamma$。右端的磁化仍在原来的有孔图计算，就给 (1) 第一项。对于每个这样的 $x,y^-$，底面和竖直自由切面的**共同切向是 $x_2$**，而 $|x_2-y_2|\ge2b$。将左图沿此轴扩成无限条，在两点的中垂站镜或键镜作反射 Cauchy–Schwarz。底面对和竖面对各自都能增域到一个真正自由半空间，自配对的轴向格距正是 $|x_2-y_2|$。故 $G_{\Omega_-,\beta}(x,y^-)\le H_{\partial,\beta}(2b)$。另一方面 $y$ 周围半宽 $b/2$ 的立方不含场，外部全正、补全缺键给 $m_y\le p_\beta^+(\lfloor b/2\rfloor)$。$\Gamma$ 只有 $O(b^2)$ 枚键，证完 (1)。在正对数体支可固定 $\epsilon$ 取每个充分大的半径。一般全高斯支，对任给 $\eta>0$ 可取一固定 $\epsilon$ 使同一结论覆盖至少 $1-\eta-o(1)$ 的原泡权；在所有充分大振幅纪录及选定正下二幂密度的半径也成立。[原半径选择的量词 (6)](bubble-wall-amplitude.md#一枚半径同时保有的份额)

## 经过指定真门的次数

在同一有孔半盒将 $\Gamma$ 的跨键由左至右记作一枚门。零场源端按 $G_{\Omega,\beta}(x,x')/G_{\Omega,\beta}(S_-,S_+)$ 取于两底片。由 $I\le s^2G_{\Omega,\beta}(S_-,S_+)$，本两源规范至少为 $c_{\epsilon,f}/h_b$。取每个门站的跨键优先的有序奇边骨架，令 $N$ 为它实际跨门的次数，必为奇数。设该面同温行和有限，写 $t_\beta=\tanh\beta$、
$$
 \Theta_\beta=
  \left(t_\beta\sum_{z\ne0}H_\beta(z)\right)^2
                    -t_\beta^2\sum_{z\ne0}H_\beta(z)^2 ,
 \qquad H_\beta(z)=G_{\mathbb H,\beta}((0,0),(z,0)).
$$
则
$$
    \Pr(N\le2n+1)
       \le C_{\epsilon,f} b^6 h_b H_{\partial,\beta}(2b)^2
                                   \sum_{j=0}^n\Theta_\beta^j .        \tag{2}
$$
按真实跨键次序切开。首末帽都在自己的自由岸，合计端点各有 $O(b^2)$ 枚，每一腿至 $\Gamma$ 都受同一个 $H_{\partial,\beta}(2b)$ 上盖。首个门址有 $O(b^2)$ 种，穿越单位的额外因子为 $t_\beta$。中间每两次穿越之间不许零位移，且下一趟不能立刻回到两步前的门址，因为已用的奇键不会再用。按两步分组的行和遂至多 $\Theta_\beta$，可放开组间自避限制。这用有序骨架的实际首到和剩域乘法，未把无序真空过缝单位当成双方磁端的经过次数。[有序真门的两步上盖 (4)–(5)](../../critical-3d-ising-free-tangent/work/physical-seam-magnetic-mode.md#全强度镜面端口的自避阈值)

例如 $H_{\partial,c}(r)\le r^{-2-\zeta+o(1)}$、$\zeta>1/4$ 时，$\Theta_\beta\le C<\infty$，全高斯反设还给 $h_b=b^{-3/2+o(1)}$。故温带内以趋一概率，原源在这扇远离底壁的指定门至少跨过 $c_\zeta\log b$ 次。只把这批门键改为一个固定 $k_0\in(0,c/2)$，使上面的两步行和以 $\tanh k_0$ 代 $t_\beta$ 后小于一，两源总磁权就至多 $Cb^6H_{\partial,\beta}(2b)^2$。从 $k_0$ 恢复至 $\beta$，在当时的这对实际源上补一份同温真空，记 $N^{\rm br}(k)$ 为门内仅有一枚单位且剪去就断开两源的格键数。得到
$$
 \int_{k_0}^{\beta} E_k N^{\rm br}(k)\frac{dk}{k}
               \ \ge\ (2\zeta-1/2-o(1))\log b .                      \tag{3}
$$
这里的场端是未施场的原两张底片，按当时两点取权；全局单位桥的准确式逐键适用。频繁跨门与温积分的桥数是不同报告，后者不声称在端点 $\beta$ 仍有对应桥数。[补真空后的全局桥与热导 (13)](marked-shell-thermal-response.md#与同温原热导相配的全局单位桥)

## 标准半盒的同温角递推

回到原来的 $D_r=[-r,r]^2\times[0,r]$，底心 $a=0$。$V_\beta(r)$ 仍是底心到侧、顶全部出边的耦合加权零场磁通。对 $r\ge16$，取 $n=\lfloor r/8\rfloor$，所有 $\beta\le c$ 满足
$$
 V_\beta(r)\le C\sum_{j=0}^{r}(1+j)
   \min\{H_{\partial,\beta}(j),\ q_\beta(\lfloor c_4r\rfloor)V_\beta(n)^2\}.
                                                                         \tag{4}
$$
侧面出口 $y=(r,t,z)$ 的第一上盖没有切向小角的整条坏带。增域至 $x_1\le r,\ x_3\ge0$ 的直角楔；面对角站镜 $x_1+x_3=r$ 将 $y$ 送至底面 $y'=(r-z,t,0)$。$a,y'$ 在同侧，给镜面号后两半独立同律，留在本侧的条件协方差由 FKG 非负，故 $G(a,y)\le G(a,y')$。再增域至真自由半空间并用面内 MMS，得 $H_{\partial,\beta}(\max\{|t|,r-z\})$。其余侧面同理。顶面沿实现 $j=|y_\parallel|_\infty$ 的坐标在无限横向膜中反射 Cauchy–Schwarz，得同一上盖。各面角距等于 $j$ 的格址仅 $O(1+j)$，棱面重复有定界。

另一项从两端各作一次真实 Simon–Lieb 切割。在 $a$ 附近取标准半盒 $D_n$，在 $y$ 附近取以它为底心、沿它所在的真实侧或顶面向内的另一 $D_n$。如切至原盒棱角则先取与原域的交；域中实出边只是该标准半盒出边的子集，增域可用 $V_\beta(n)$ 支付。端帽之间相距至少 $c_4r$，余腿受原全格 $q_\beta(\lfloor c_4r\rfloor)$ 上盖。此论证也可把两次 $n$ 各自在 $1\le n\le r/8$ 内优化。

设实际临界包络为 $q_c(r)\lesssim r^{-3/2}[\log(2+r)]^\alpha$ 及 $H_{\partial,c}(r)\lesssim r^{-5/2}[\log(2+r)]^\gamma$，$\gamma$ 可为负。则逐半径、统一于整个暖侧有
$$
 V_\beta(r)\ \lesssim\
 r^{-1/2}[\log(2+r)]^{\max\{\gamma,(4\gamma+\alpha)/3\}} .           \tag{5}
$$
确实只需上盖 $V_c$。令 $A_r=\sqrt r\,V_c(r)$、$L=\log(2+r)$。按强归纳假设 $A_n\le M[\log(2+n)]^\nu$，$\nu=\max\{\gamma,(4\gamma+\alpha)/3\}$。在 $j=r/P$ 处分开 (4)；$1\le P\le r^{1/2}$ 时，较大 $j$ 直接给 $C L^\gamma P^{1/2}$，较小 $j$ 给 $C L^\alpha A_n^2/P^2$，两项均已乘 $\sqrt r$。取 $P=\max(1,(L^{\alpha-\gamma} A_n^2)^{2/5})$，整数取整只改常数。也可直接以归纳上盖选 $P$；对全部充分大的 $r$ 它为多对数。于是 $A_r\le C[L^\gamma+L^{(4\gamma+\alpha)/5} A_n^{2/5}]$。取足够大的归纳常数 $M$ 可吸收 $M^{2/5}$。对有限的初尺度或 $P>r^{1/2}$ 的小 $r$，也可先用原有的 $r^{-1/2+o(1)}$ 上盖保证优化 $P$ 在许可区间，再从固定大 $r$ 起强归纳。[标准半盒原有的幂上盖 (8)](localized-magnetic-defect.md)

特别在 $H_{\partial,c}(r)\lesssim 1/(r u_r)$ 的正对数体支，$\gamma=-\alpha$，故 $V_\beta(r)\lesssim r^{-1/2}[\log(2+r)]^{-\alpha}$。若给的是双侧同尺度包络，这就是 $r^2H_{\partial,c}(c_4r)$ 的振幅。一般 $\gamma>-\alpha$ 仍多 $(\log r)^{(\alpha+\gamma)/3}$；(1) 针对加权实验避开了这笔角递推费用，不能倒过来宣称同温标准半盒的每一项都小于该处单个表面两点。

## 标准半盒的原温度历史

不用角度假设也有逐温的半径平均。记 $L(\tau)$ 为原全格阈值 $1/2$ 的无序 Simon–Lieb 锐长度，$A_\beta(b)=\sum_{z\in\mathbb H\cap Q_{4b}}G_{\mathbb H,\beta}(0,z)$。取一个固定的 $a_0>0$ 足够小，置 $\mathcal T_\beta(b)=\int_0^\beta \exp[-a_0 b/(1+L(\tau))]\,d\tau$。有
$$
 \frac1b\sum_{b/2\le r\le b} V_\beta(r)
                    \le C b^{-1} A_\beta(b)^2 \mathcal T_\beta(b).    \tag{6}
$$
为证，在每个实际半盒将 $G_{D_r,\beta}(a,y)$ 从零耦合积分到 $\beta$；由 Lebowitz，每个内键 $e=zz'$ 的热导至多是两种方向的 $G_{D_r,\tau}(a,z)G_{D_r,\tau}(z',y)$。至少一条腿长于 $b/8$。于该腿的内端 $z$ 或 $z'$ 用真实锐长核迭代 $\lfloor c_5 b/(1+L(\tau))\rfloor$ 步，留住远端 $a$ 或 $y$。每步在删域与平移见证集的交上切，其行核由原格单个见证的平移核逐项上盖。因此总位移核非负、与 $z,y,r$ 无关，支撑在 $Q_{b/16}$，总质量至多 $C e^{-a_0 b/(1+L(\tau))}$。剩余两腿均可上盖到 $\beta$。无步可迭代时直接用单位点核。这里保留两枚真实面端，只平移中间键端。

固定取向、固定所得位移后，对一张侧面或顶面先求 $y,r$。以 $y$ 移为零，必要时转轴，将该腿增域到以其原出口面为真壁的自由半空间。出口的两个切向地址和整数 $r$ 给三个独立坐标；对每个固定中间键端，它们到被测半空间位移的映射单射，且都在 $Q_{4b}$ 内。故这条腿的合计至多 $A_\beta(b)$。另一条腿从固定底心出发，对 $z$ 求和亦只付 $A_\beta(b)$。分开哪一腿较长只多两倍，出口边重数与 $\beta$ 有界。最后积分即得 (6)。因此旧式 (10) 还要求 $b\sqrt{h_b}\,p_\beta^+(\lfloor b/2\rfloor)A_\beta(b)^2\mathcal T_\beta(b)\gtrsim_\epsilon 1/\sqrt d$；这是同一暖温的实际面体磁质量与只到该温度为止的热历史。

例如在 (5) 的两条临界对数包络下，已有的墙根厚壳上盖给 $A_\beta(b)\le C b[\log(2+b)]^{(\alpha+\gamma)/2}$。热时间在本分支有 $\mathcal T_c(b)\lesssim b^{-3/2}[\log(2+b)]^{5\alpha/2+1}$。具体要 $L(\tau)\le l$，可把无序易感率选到 $u_{\lfloor c_6 l/(\log l)^\alpha\rfloor}$：在真实锐长的一半应用 Duminil-Copin–Panis 的近临界下盖，按实际易感半径 $r$ 的长度界给 $L\lesssim r(\log r)^\alpha$；温差乘该易感率至多 $C B_{C l}\lesssim(\log l)^{2\alpha+1}$。于是距 $c$ 至多 $C l^{-3/2}(\log l)^{5\alpha/2+1}$ 就能达到此锐长。按 $l=b/2^j$ 的指数权 $e^{-c_7 2^j}$ 求和得到所写热时间；$l<\sqrt b$ 的尾指数小。故半径平均另受 $Cb^{-1/2}(\log b)^{\gamma+7\alpha/2+1}$ 上盖。这个显式上盖通常弱于 (5)，(6) 保留的同温 $\mathcal T_{\beta_b}(b)$ 和 $A_{\beta_b}(b)$ 仍可更小。[半空间体壳的两访比较 (4)](thermal-wall-free-energy.md#墙根到近临界锐长度的逐壳上盖) · [在真实锐长使用近临界下盖 (3)](magnetic-annulus-guard.md#自由删域中的双真空) · [易感率对应的长度及热温幅度 (3)–(4)](../../critical-3d-ising-free-tangent/work/near-critical-length-amplitude.md)
