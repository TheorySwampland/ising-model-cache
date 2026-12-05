# 在两个相隔幂次格距的存活磁端比较清除与降温

令 $c=\beta_c$，假定三维齐次零场临界轴向两点有双侧包络 $q_c(r)\asymp r^{-3/2}[\log(2+r)]^\alpha$，$\alpha\ge0$。写 $k=2\alpha+1$，$B_R\asymp(\log R)^k$，$J_R\asymp(\log R)^{2\alpha}$，$u_R\asymp R^{3/2}(\log R)^\alpha$。令 $G_\beta(v)=\langle\sigma_0\sigma_v\rangle_\beta$，$e(\beta)=G_\beta(e_1)$。对真正齐次温差有
$$
 \sup_{v\in\mathbb Z^3}
       [G_c(v)-G_{c-\delta}(v)]
       =o\!\left(\delta[\log(1/\delta)]^k\right)\qquad(\delta\downarrow0).
                                                                         \tag{1}
$$
这个上盖对端距没有指数费用。付出的条件是同一条近邻键的**真实温差割线**，它已由普通单色中性根控制。[固定键的温差割线 (5)](local-magnetic-erasure-temperature.md)

## 磁端附近留下的热量

取无序温度 $\beta<c$，令 $m=1+|v|_\infty$。精确热导是 $\partial_\beta G_\beta(v)=\sum_f\operatorname{Cov}_\beta(\sigma_0\sigma_v,E_f)$，每枚无向键计一次。对一个端点 $z$ 满足 $|z|_\infty\le 8m$ 的键，Lebowitz 两个交叉配对使这批协方差之和至多为
$$
 C[\log(2+m)]^{2\alpha}.                                             \tag{2}
$$
事实上把两磁端周围半径 $m/4$ 的球各自分出，在其中一球可用 $Cq_c(\lfloor c' m\rfloor)$ 支付较长磁腿，另腿行和至多 $C u_{10m}$。余下两腿都由同一上盖支付，只有 $O(m^3)$ 个站。近邻平移和有界 $m$ 只影响常数。这一步保留了两端之间的实际格距，否则会多付一个对数。

在 $r=|z|_\infty>8m$ 处，取穿过主轴方向中点的站镜或键镜，使磁端与热键分居两岸。中心化后用反射 Cauchy–Schwarz。磁端与自身镜像的截断四点至多为两个跨镜 Wick 配对，由 Lebowitz 及 MMS 均为 $O(q_\beta(\lfloor c' r\rfloor)^2)$。实热键的镜像自配对至多为纵向键能协方差 $C_{{\rm b},\beta}(\lfloor c' r\rfloor)$。这里 $c'>0$ 取固定小值；轴热量在充分大距离单减。在每个共同的真实 $\beta$，于是
$$
 \sum_{|z|_\infty>8m}\sum_{f=(z,z+e_i)}
   \operatorname{Cov}_\beta(\sigma_0\sigma_v,E_f)
       \le C\sqrt{\mathcal B(\beta)\,e'(\beta)},\qquad
       \mathcal B(\beta)=\sum_x G_\beta(x)^2 .                        \tag{3}
$$
为核对求和，将 $r$ 分为二幂壳用 Cauchy。$\sum_r r^2q_\beta(\lfloor c' r\rfloor)^2\lesssim\mathcal B(\beta)$ 由各壳较内、固定比例的一批站和 MMS 得到。另一平方和 $\sum_r r^2 C_{{\rm b},\beta}(\lfloor c' r\rfloor)\lesssim e'(\beta)$：每壳在较内、固定比例的环带取 $\Theta(r^3)$ 枚平行实键，使其一范数加一小于该轴距，由全角向**下盖**每枚都支付该轴热量。各内环带有界重叠。所用角向上下两界在每个无序温度均有效。[真实热键的轴向双侧比较 (1)](thermal-angular-supply.md)

只需控制真实温带上的泡积分。令 $\tau=c-\beta$，取 $u_a\asymp1/\tau$。齐次热微分上盖给 $\chi(\beta)\lesssim B_a^2/\tau$；这是在实际温度的易感率估计。截在 $n=\lceil1/\tau\rceil$，内泡至多为 $B_n$，外泡至多为 $q_c(n)\chi(\beta)=o(1)$，因 $a$ 为 $1/\tau$ 的固定幂量级（允许对数修正）。故 $\mathcal B(c-\tau)\le C[\log(1/\tau)]^k$，在 $0<\tau<\delta$ 的积分至多为 $C\delta[\log(1/\delta)]^k$。[无序易感率上盖 (4)](../../critical-3d-ising-free-tangent/work/near-critical-length-amplitude.md)

对 (3) 的温积分再用 Cauchy，得到
$$
 G_c(v)-G_{c-\delta}(v)
 \le C\delta[\log(2+m)]^{2\alpha}
   +C\sqrt{\delta[\log(1/\delta)]^k[\,e(c)-e(c-\delta)\,]} .          \tag{4}
$$
先在离开 $c$ 的温带作微分，再由临界连续性与非负导数取端点。这里用的始终是两份同温反射热量；无需各中间温度的能量导数都小。由固定键的割线知第二项为 $o(\delta[\log(1/\delta)]^k)$。$m\le1/\delta$ 时第一项也小一个对数；$m>1/\delta$ 时直接用 $G_c(v)\le C\delta^{3/2}[\log(1/\delta)]^\alpha$。由此得 (1)。

## 在同一尺度和同一剂量保留两个端点的邻域

固定 $0<\kappa<1$，取 $m=1+|v|_\infty\to\infty$，$m\le R^\kappa$；方向可随尺度改变。在 $Q_R$ 每站以 $s/u_R$ 的独立 Poisson 钟清除所中双无源整簇，记余图 $D$。取 $T=Q_{\lfloor m^\gamma\rfloor}(0)\cup Q_{\lfloor m^\gamma\rfloor}(v)$，其中 $0<\gamma<1/2$。在另一实验中，$Q_R$ 内键强取 $0\le1-\tanh J'_e/\tanh c\le C_0s/u_R$，盒外任意 $0\le J'_e\le c$。有仅依 $\kappa$ 与两点包络的 $a_\kappa,c_\kappa>0$，使
$$
 \begin{aligned}
 E_{00}[(G_c(v)-G_D(0,v)){\bf1}_{T\subset D}]
       &\ge a_\kappa\,s B_R/u_R ,\\
 0\le G_c(v)-G_{J'}(0,v)&=o(s B_R/u_R),
 \qquad 1\le s\le c_\kappa B_R/J_R .                                \tag{5}
 \end{aligned}
$$
对热项，先用 GKS 将结果同自由盒 $Q_R$ 内全部降至 $c-\delta$ 比较，$\delta=C_1s/u_R$ 足够。齐次全格温差由 (1) 给出，$\log(1/\delta)\asymp\log R$ 于全段一致。该无序全格与自由盒两点之差至多 $C q_c(\lfloor c'R\rfloor)$：按实际温度在 $0,v$ 源的有序奇路测试是否出盒，碰到每张面所需的未归一权至多为单源沿该面折叠后的像端磁腿；六面求和。两端离六面都有固定比例余量，且 $h_R/(sB_R/u_R)\lesssim J_R/B_R\to0$。盒外若一直为 $c$，可直接用齐次全格 GKS，亦无此外项。[自由截断及六面磁误差 (6)](../../critical-3d-ising-free-tangent/work/near-critical-length-amplitude.md) · [单色源沿真面的折叠换源](../../critical-3d-ising-lorentzian/work/folded-vacuum-dirichlet.md)

对清除项，[完整根的一访、二访和端点存活 (2)](local-magnetic-erasure-temperature.md)对所有这些 $v$ 一致。其中一访的未归一权满足
$$
 \sum_{z\in Q_R}G_c(z)G_c(z-v)
     \ge c \sum_{C m\le 2^j\le R/2}(1+j)^{2\alpha}
     \ge c'_\kappa B_R .                                             \tag{6}
$$
每个所计壳的两腿均由该壳半径一个固定大倍率的轴腿下盖。二访至多 $C u_RJ_R$，故二阶减项相对 $sB_R/u_R$ 至多 $C sJ_R/B_R$，可按 $\kappa$ 选 $c_\kappa$ 吸收。删到 $T$ 时合计至多再付 $G_c(v)|T|(s/u_R) B_{2R}=o(sB_R/u_R)$，因为 $3\gamma<3/2$。一访上盖也为 $C B_R$，由 Cauchy 直接得到。选 $|v|_\infty=\lfloor R^\kappa\rfloor$ 时，这给出相隔真正空间幂次的两端以及各自幂次宽的完整存活邻域。(5) 仍是在两种操作间比较，四枚彼此宏观分离的未改磁端尚未由此恢复。

更接近 $R$ 时可以保留实际代价。设 $\sqrt R\le m\le R/4$，$L=\log(R/m)$，并从本次实验的 $\delta=C_1s/u_R$ 读取
$$
 \varepsilon_R(s)=
       \frac{e(c)-e(c-\delta)}{\delta B_R}.
$$
在 $1\le s\le c_0 B_R/J_R$ 上 $\sup_s\varepsilon_R(s)\to0$，由固定键的温割线及此范围的 $\log(1/\delta)\asymp\log R$。若
$$
              1+s+(\log R)\sqrt{\varepsilon_R(s)}=o(L),              \tag{7}
$$
(6) 至少给 $c J_R L$，因为每个保留壳都有 $\log |z|\asymp\log R$。二访减项除以 $(s/u_R)J_R$ 至多 $Cs$，温差 (4) 及盒截断同样归一后至多 $C[1+(\log R)\sqrt{\varepsilon_R(s)}+1/s]$。两片端邻域被删的费用在此单位下为 $O(G_c(v)|T|\log R)=o(1)$。故存活端的删簇损至少为 $c(s/u_R)J_R L$，整段真实降温的损失为该量的 $o(1)$ 倍。固定 $s$ 时可依实测割线选 $L\to\infty$、$L=o(\log R)$，由此得到 $m=R^{1-o(1)}$ 的同一对端点。固定宏观比例对应有界 $L$，(7) 未覆盖该情形。

## 固定比例磁端上的真实温窗

在固定宏观比例，还可使用原四阶已经支付的齐次温窗。记 $d_R$ 为临界宽磁窗负四阶除以方差平方，$H_R^{\rm mag}=u_R/R^{3/2}$，取 $e_R=\delta u_R d_R^{1/4}/\sqrt{H_R^{\rm mag}}$。对 $0<\eta<2/3$ 固定及 $e_R\le1$，双侧对数幂包络给 $\sum_{Q_{2R}}(G_c-G_{c-\delta})\le C_\eta e_R^\eta u_R$。在任意固定 $0<\theta<1/8$，这一界可读回**每对预定格站**：
$$
 \sup_{\theta R\le |v|_\infty\le2\theta R}
 \frac{G_c(v)-G_{c-\delta}(v)}{h_R}
       \le C_{\eta,\theta}(e_R^{2\eta/5}+R^{-2}).                   \tag{8}
$$
沿最长坐标作时间，在 $|z|_\infty\asymp\theta R$ 的每个坐标都有 $|\nabla_i^2 G_\beta(z)|\le C_\theta q_c(\lfloor c_\theta R\rfloor)/R^2\le C_\theta h_R/R^2$，对 $\beta\le c$ 一致。时向二阶差的谱乘子为 $4\sinh^2(E/2)$，横向的 $4\sin^2(k_i/2)$ 由格谱锥受同一量上盖。给 $G_c-G_{c-\delta}$ 在以 $v$ 为心的半宽 $\lfloor aR\rfloor$ 对称立方求均值，逐坐标消去一次差，中心误差至多 $C_\theta a^2h_R$；均值由非负性至多 $C a^{-3}e_R^\eta h_R$。在 $e_R$ 足够小时取 $a=\max\{R^{-1},e_R^{\eta/5}\}$，其余范围直接用临界腿上盖。[齐次真实温窗 (1)–(3)](cold-magnetic-phase-space.md) · [格能–动量锥及格差控制](../../critical-3d-ising-free-tangent/work/ym-kinetic-transfer.md)

沿全高斯反设，令 $\delta=C_1s/u_R$，取 $s\ge1$ 且 $s d_R^{1/4}/\sqrt{H_R^{\rm mag}}\to0$。此范围内 $s=R^{o(1)}$，由原反泡四阶下盖及对数幂包络。仅在 $Q_R$ 内降温时，GKS 及 (8) 给出 $o_\theta(h_R)$ 的真实磁损。同时在相同端点做整簇清除，一访在 $C\theta R$ 与 $R/2$ 间的壳至少给 $cJ_R\log(1/\theta)$，二访减项在剂量一为 $C J_R/u_R$。总磁损随 $s$ 递增，而在任一当前剂量需扣的端邻域费用至多为 $C_\theta h_R R^{3\gamma} s B_R/u_R=o(h_R)$，此处 $T=Q_{\lfloor R^\gamma\rfloor}(0)\cup Q_{\lfloor R^\gamma\rfloor}(v)$、$\gamma<1/2$。所以充分小且固定的 $\theta$ 给
$$
 \inf_{\theta R\le |v|_\infty\le2\theta R}
 E_{00}[(G_c(v)-G_D(0,v)){\bf1}_{T\subset D}]
     \ \ge\ [c\log(1/\theta)-C-o_\theta(1)]h_R .                    \tag{9}
$$
常数 $c,C$ 不依 $\theta$。若还允许 $Q_R$ 之外任意减键，则须在 (8) 的上盖加 $C'h_R$，$C'$ 对 $\theta<1/8$ 一致。先选 $\theta$ 再送 $R$，(9) 仍可超过这项的任给固定倍数。宏环结论使用真实宽窗温度预算；(1)–(7) 的温割线结论允许较宽的剂量，归一由历史泡而来。
