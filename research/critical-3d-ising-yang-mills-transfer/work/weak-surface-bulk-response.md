# 一个自由面站对远体层的正场响应

取三维最近邻单位耦合，$c=\beta_c$，$\mathbb H=\mathbb Z^2\times\mathbb Z_{\ge0}$，$\Pi$ 为底面。记 $q(b)=G_c(be_1)$、$u_b=\sum_{Q_b}G_c$、$h_b=u_b/b^3$。本文取 $q(b)\asymp b^{-3/2}[\log(2+b)]^\alpha$、$\alpha>0$，允许比值振荡。$d_{Cb}$ 是一枚固定正平台体窗在原全格的方差归一负四阶。$\Gamma_{\beta,h}^{\mathbb H}$ 始终是所写实际场向量 $h$ 下减去两点磁化乘积的连通核。

无序温度 $\beta=c-\delta$ 的均匀体磁化记为 $\mu=m_\beta(H)$。在每个小 $\delta>0$ 取 $H=12\delta\mu>0$。若原场所有子列高斯，存在固定 $a_0,a_1,c_0,K_0>0$，使一枚真壁站有
$$
 \sum_{\substack{|x_\parallel|_\infty\le K_0 b\\ w\le x_3\le K_0 b}}
 \Gamma^{\mathbb H}_{\beta,H+\lambda\mathbf1_{P_l}}(0,x)
       \ \ge\ c_0 b,\quad
 w=\left\lfloor\frac{b}{[\log(2+b)]^{16\alpha+9}}\right\rfloor ,
 \quad l=\lfloor a_0\delta b^2\rfloor,\quad
 0\le\lambda\le a_1 Hb .                                             \tag{1}
$$
$P_l=[-l,l]^2\times\{0\}$。取二幂 $r$ 满足 $\sqrt{h_r}\asymp\mu$，$D_r=\sup_{r\le j\le r^2,\ j\ {\rm 二幂}}d_{Cj}$。式 (1) 可取 $b\asymp a rD_r^{-2/3}$，其中 $a>0$ 固定且足够小。也可完全按齐次两点定半径。任意先固定的 $T\ge1$，取二幂 $b\in[Tr,2Tr]$，(1) 在所有充分小的 $\delta$ 成立，$a_0,a_1,c_0,K_0$ 可独立于 $T$。沿任一这类固定 $T$ 的温列，若左端为 $o(b)$，原场有非高斯子列。

## 临界半盒中横向错开的面片与体块

取全自由半盒 $\Omega=[-8b,8b]^2\times[0,8b]$，底面上的方片 $A=[3b,5b]\times[-b,b]\times\{0\}$，体块 $V=[-b/8,b/8]^2\times[b/2,b]$，各坐标取格站。对每个 $v\in V$、每个 $s>0$，有
$$
       m_{\Omega,c,s\mathbf1_A}(v)
            \ge c_1s\exp[-C_1 d_{Cb}s^2/h_b].                       \tag{2}
$$

在 $\Omega$ 下面邻接其镜像，只恢复 $A$ 中的原竖键得 $D$。源窗 $F$ 是以 $(4b,0,-b/2)$ 为心、半宽 $b/16$ 的原体自旋和。从任意 $y\in F$ 先垂直穿孔至深度 $v_3$，再在该层沿横向走到 $v$。整条折线与缺键保持至少 $c' b$ 的距离。以沿线站为心的半宽 $c'b/2$ 自由立方都在 $D$。其六面反射给任意两枚距离不超过 $4\epsilon b$ 的内点两点至少 $q(\lceil12\epsilon b\rceil)-6q(\lfloor c''b\rfloor)\gtrsim_\epsilon h_b$，其中 $\epsilon>0$ 依两点双侧常数预先取得足够小。

以 $\asymp\epsilon b$ 的固定步距沿折线取层层小盒，每盒半宽至多 $\epsilon b/10$。需从 $y$ 跨至远端的每个内盒均离 $y$ 至少 $c\epsilon b$。假定在前盒 $U$ 上 $G_D(y,z)\gtrsim h_b$，下一盒的每点 $v'$ 都有 $G_D(z,v')\gtrsim h_b$。这两腿也都至多 $C_\epsilon h_b$，而 $\sum_{z,w\in U}G_D(z,w)\le C_\epsilon b^6h_b$。同一份两源加真空的两访界给
$$
 G_D(y,v')\ge
 \frac{[\sum_{z\in U}G_D(y,z)G_D(z,v')]^2}
      {2\sum_{z,w\in U}G_D(y,z)G_D(z,w)G_D(w,v')}
       \gtrsim_\epsilon h_b .
$$
将每段在转角处等分即可保持步距的上下常数，源旁及终点处直接使用局部立方。盒数只依 $\epsilon$。于是 $G_D(v,F)\gtrsim b^3h_b$，同时每个下岸孔端 $i$ 有 $G_D(i,F)\lesssim b^3h_b$，因它离 $F$ 的法向距离至少 $b/3$。平移 $v,F,F,F$ 四槽到同一原体窗，给 $-\kappa_{4,D}(v,F,F,F)\le C d_{Cb}b^9h_b^2$。在下源窗施 $\pm t$，有序耦合的两下壁在每个孔端的不合率至多 $Ct b^3h_b$。有号背景比较及 GHS 的随机集上盖把上侧读数送到恰在 $A$ 施场 $s=C'tb^3h_b$ 的原自由半盒，得到 (2)。增域也给真半空间同一下盖。[自由内盒的两访界 (2)](../../critical-3d-ising-lorentzian/work/interior-point-correlation.md) · [四槽平移、正负场及随机不合地址 (2)–(4)](half-space-field-scale.md)

在 $\beta=c$，取任意小 $H>0$，此段写 $\mu=m_c(H)$。选 $s=K\mu$、$K$ 足够大及 $b$ 如 (1)，使 (2) 至少为 $c_2s\ge 2\mu$。原半空间匀体场的基线在各站至多 $\mu$；加同一片后磁化由 (2) 下盖。GHS 遂在每个 $k\in[b/2,b]$ 给
$$
 \sum_{z\in A}\Gamma^{\mathbb H}_{c,H}(z,(0,0,k))\ge c_3,\qquad
 C_{0,H}(3b)C_{k,H}(3b)\ge c_4 b^{-4},\qquad
 C_{0,H}(3b)\ge\frac{c_5}{b u_b}.                                   \tag{3}
$$
这里 $C_{j,H}(n)=\Gamma^{\mathbb H}_{c,H}((0,0,j),(n,0,j))$。确实对 $z=(n,z_2,0)\in A$，在 $x_1=n/2$ 反射，中心化自旋的 Cauchy–Schwarz 给每条真腿至多 $\sqrt{C_{0,H}(n)C_{k,H}(n)}$。切向正转移使同层轴向核非增，而 GHS 撤匀场、零场增域给 $C_{k,H}(3b)\le q(3b)\lesssim h_b$。格点镜和键中镜均可先用沿第一轴的有限横截面转移证明，再对横截面耗尽。

将面站移回原点，定义确定体块 $W_b=([-5b,-3b]\times[-b,b]\times[b/2,b])\cap\mathbb H$。(3) 第一式按深度相加，下盖 $\sum_{x\in W_b}\Gamma_{c,H}^{\mathbb H}(0,x)$ 达 $c b$。只在 $W_b$ 增匀场 $H/2$，沿程的所有站场都至多 $H$。由 GHS 保住同一连通核，故
$$
 m_{\mathbb H,c,(H/2)+(H/2)\mathbf1_{W_b}}(0)
             -m_{\mathbb H,c,H/2}(0)\ge c_6 H b .                    \tag{4}
$$
这项实际磁化差已将增场支撑限制在法向与切向均相隔固定比例 $b$ 的体块。原有首出路割线给表面总磁化 $m_\partial(H)\gtrsim H r_\chi$，其中 $u_{r_\chi}\asymp m_c(H)/H$。正对数幂时，若全高斯，旧标间距界实际给 $r_\chi\gtrsim b$。写 $Y=\mu^3/[H(\log(1/\mu))^{2\alpha}]$，则 $r_\chi/r\asymp Y^{2/3}$，$[r_\chi/(H\mu)^{-1/3}]^3\asymp Y$；旧界给 $Y\gtrsim 1/d_{r_\chi}$。用固定倍径平台窗比较，$D_r\gtrsim d_{r_\chi}$，这里 $r_\chi\in[r,r^2]$ 于充分小的场成立。式 (3)–(4) 将要求落实到普通连通核和一份局域加场实验。[首出边的伙伴割线 (13)](confined-magnetic-renewal-cost.md) · [实际场标间距 (3)–(5)](magnetic-mark-plane-crossing.md)

## 在同一只自由盒内补偿温差

以下比较适用于任意有限自由子图。记 $A_0$ 为其近邻邻接矩阵，$\beta=c-\delta$，$H>0$，$m^0_x=m_{\beta,H}(x)$，$C_{xy}=\Gamma_{\beta,H}(x,y)$。对任意非负场向量 $f$，写 $e_x=m_{\beta,H+f}(x)-m^0_x$。增域和 GHS 给每行 $\sum_y C_{xy}\le m^0_x/H\le\mu/H$，对称性给同一列和上盖。若 $\tau=6\delta\mu/H<1$，则有逐点比较
$$
 m_{c,\,H+f-\delta A_0m^0}
 \ \le\ m^0+(I-\delta C A_0)^{-1}e,\qquad
 \|(I-\delta C A_0)^{-1}\|_1,\
 \|(I-\delta C A_0)^{-1}\|_\infty\le(1-\tau)^{-1}.                 \tag{5}
$$
左端的各站场至少 $f+(1-\tau)H$。令 $v=m^0+(I-\delta C A_0)^{-1}e$，先在 $\beta$ 用场 $\bar h=H+f+\delta A_0(v-m^0)$。GHS 从 $H+f$ 积分，给 $m_{\beta,\bar h}\le m^0+e+\delta C A_0(v-m^0)=v$。沿 $0\le t\le\delta$ 用耦合 $\beta+t$ 和场 $\bar h-t A_0v$。设当时的磁化和协方差为 $m_t,C_t$。对每键用 GHS 的三阶不等式，有 $\frac{d}{dt}(m_t-v)\le C_t A_0(m_t-v)$。这些系数非负，有限维比较或 Gronwall 给 $m_t\le v$，终点即 (5)。核范数来自非负几何级数。因而整个温段都可使用原正场 Gibbs 图。

对每个 $\delta>0$ 足够小，上述自然温线上有解。无序侧 $\partial_\beta\chi\le6\chi^2$ 及 $\chi(c,0)=\infty$ 给 $1/\chi(\beta,0)\le6\delta$，而 $H/m_\beta(H)$ 从 $1/\chi(\beta,0)$ 连续增到无穷。每个解都满足 $m_c(H/2)\le\mu\le m_c(H)$，前一式亦由 (5) 取 $f=0$ 在全格耗尽得到，后一式由 GKS。剩余端点的临界等温线于是给 $H=\mu^{3+o(1)}$、$\delta=\mu^{2+o(1)}$。在该温线 $\tau=1/2$。[真实等温线和锐长度的端点 (1)](../../critical-3d-ising-lorentzian/work/critical-field-alternative.md)

## 近宏观深层与正壁剂量

在 (2) 的 $\Omega$ 取 $f=s\mathbf1_A$、$s=K\mu$。$K$ 先取大，随后取 $a$ 足够小，使 $d_{Cb}s^2/h_b\le1$。这由 $h_b\asymp b^{-3/2}(\log b)^\alpha$ 和 $D_r^{-1}=r^{o(1)}$ 保证。若 $b\in[Tr,2Tr]$ 而 $T$ 固定，在全高斯反设下同一指数趋零。由 (2)、(5) 和非负列和，对 $V$ 求和可得
$$
                       \sum_{x\in\Omega} e_x\ge c_7 s b^3 .         \tag{6}
$$
常数 $c_7>0$ 可独立于充分大的 $K$，只须 $K$ 使 $m^0\le\mu\le c_1s/(2e)$。在同一无序温度的自由半空间，令 $p_j^\beta$ 为底面全硬钉后第 $j$ 层的零体场磁化。GHS 先撤去匀体场、GKS 再增域及加硬正壁，得 $e_x\le p_{x_3}^\beta\le p_{x_3}^c$。对于任一 $w$ 满足 $|\Omega\cap\Pi|\sum_{j<w}p_j^\beta\le c_7s b^3/4$，从 (6) 扣除此薄层仍留同阶下盖。

式 (1) 指定的 $w$ 总可使用。在正对数幂支，原正边界立方上盖给 $p_j^c\le C(1+j)^{-3/4}[\log(2+j)]^{9\alpha/2+2}$，只须在所测站周围放半宽 $\lfloor j/2\rfloor$ 的全正立方。因此 $\sum_{j<w}p_j^c\le C b^{1/4}(\log b)^{\alpha/2-1/4}=o_T(\mu b)$，对每个固定 $T$ 成立。在 $b\asymp a rD_r^{-2/3}$ 上去掉分母中额外的一个对数幂也可，此项相对于 $\mu b$ 已为 $O_a(\sqrt{D_r})$。[临界普通有线一臂及同尺度平方泡 (1)](boundary-marginal.md)

由此也能把一枚面根固定在无限半格。先将 $\Omega$ 增大为 $\mathbb H$，但仍只在 $A$ 给场 $s$。在原 $\Omega$ 的每个深站，不开片场时的无限半空间基线至多比有限盒基线多 $\mu$。选 $K$ 时另使 $\mu|\Omega|\le c_7 s b^3/4$，开启片场时的磁化则由增域单调。记 $V_w=\Omega\cap\{x_3\ge w\}$，在同一真半空间令
$$
 X(t)=|A|^{-1}\sum_{i\in A}\sum_{x\in V_w}
             \Gamma^{\mathbb H}_{\beta,H+t\mathbf1_A}(i,x).
$$
前述深部磁增量恰为 $|A|\int_0^sX(t)\,dt$，所以该积分至少 $c_8s b$。$X(t)$ 非增且 $X(0)\le\mu/H$。取 $\lambda_*=\epsilon s\min(1,bH/\mu)$，$\epsilon$ 预先取得足够小，则 $X(\lambda_*)\ge c_8 b/2$。若已测得 $X(0)\le C b$，可取 $\lambda_*=\epsilon_C s$。在这条温线上 $bH/\mu=12\delta b\to0$，故第一选择为常数倍 $H b$。

最后删去 $A$ 内距其边缘小于 $l$ 的出发站。这些壁根至多 $C l b$ 枚，每根连到 $V_w$ 的和均至多 $\mu/H$。选 $l=\lfloor a_0\delta b^2\rfloor$、$a_0$ 足够小，所余仍为 $c b$ 的平均量。对每个所余 $i$，$i+P_l\subset A$。只留此小片的正场，GHS 逐对增加同一深层核。再将 $i$ 平移至原点，全部体端均在 (1) 的确定体层。对这些 $i$ 平均即证 (1)。在自然温线上 $l=b^{1/2+o(1)}$。有限正匀体场保证各步可先作有限自由耗尽，局域加场的有限和及积分也可直接交换极限。

## 整个弱面场窗口的上盖

在同一无序半空间取 $F_j(s)=m_{\mathbb H,\beta,s\mathbf1_\Pi}((0,0,j))$，其匀体场为零。$\mathcal A_s^\partial(\beta,H)$ 是另有均匀体场 $H$ 时，开启整张面场 $s$ 所得各深度磁增量之和。令 $L$ 为 $\beta$ 的普通零场 Simon–Lieb 锐长度，取 $0\in S\subset Q_L$ 使自由内图的真出口质量至多 $1/2$。对所有 $s\ge0$ 有
$$
       \mathcal A_s^\partial(\beta,H)
          \le 2\sum_{j=0}^{L+1}F_j(s)
          \le 2\sum_{j=0}^{L+1}p_j^\beta .                          \tag{7}
$$
先以 GHS 撤去匀体场，使每层增量至多 $F_j(s)$。对 $j>L+1$，以 $(0,0,j)$ 为心平移 $S$，里面没有任何面场。将底层场接到一枚辅助自旋，以通常的零场 Simon–Lieb 切到该自旋，可得 $F_j(s)\le\sum_z k(z)F_{j+z_3}(s)$。$k$ 是同一真出口核，$\sum k\le1/2$。暖零场有锐性，或直接由此式向底层迭代，保证 $\sum_j F_j(s)<\infty$。对 $j>L+1$ 相加，右侧至多整个深度和的一半，即 (7)。这里保留了实际暖温度、实际弱剂量；自由面剖面无需逐层单调。

配 $s=K\mu$，在自然温线由 (6) 及增域得 $\mathcal A_s^\partial(\beta,H)\ge c\mu b$。确实在增域后取得的深部面积和至少 $c s b^3$，$\Omega$ 每层站数 $O(b^2)$，再将片场扩及整面即可。另一方面 $L=\delta^{-2/3+o(1)}$，$p_j^\beta\le j^{-3/4+o(1)}$，故 (7) 上盖为 $\mu^{-1/3+o(1)}$。与同温下盖合在一起，若所有子列高斯，就有
$$
 \sum_{j\le L+1}F_j(K\mu)
       \gtrsim \mu^{-1/3}[\log(1/\mu)]^{2\alpha/3}D_r^{-2/3}.
                                                                         \tag{8}
$$
若在一列真实无序温度上，左端至多为 $C\mu^{-1/3}[\log(1/\mu)]^{2\alpha/3}$，便有非高斯子列。原先临界匀体场的上盖还差 $\mu$ 的 $1/6$ 个幂；(5) 和 (7) 在另一组真实温场参数上把上下幂配齐，余量取决于实际暖零体场的有限层剖面。仅以临界硬壁上盖它，会舍去无序温差和有限剂量造成的亏损。[移动硬壁及临界匀体场上盖 (3)–(5)](positive-wall-displacement.md) · [原场对数分支的磁化下盖 (6a)–(8)](half-space-field-scale.md)

## 临界匀体场中同一面站的上盖

记 $B(t,H)=m_{\mathbb H,c,t\mathbf1_\Pi+H}(0)$，$M=B(0,H)$，$\mu=m_c(H)$。令 $X(H)=\partial_H^+B(0,H)$、$Y(t)=\partial_H^+B(t,0)$。逐对 GHS 给
$$
 \mathcal A_s^\partial(c,H)\le
   \int_0^s\min\{X(H),Y(t)\}\,dt,\qquad
 X(H)\le M/H,\qquad Y(t)\le C_q t^{-q}\quad(q>4/3,\ 0<t\le1).
                                                                         \tag{9}
$$
最后一界由移动硬壁及 $p_j^c\lesssim_\epsilon j^{-3/4+\epsilon}$ 得出。若 $X(H)\ge1$，则积分至多 $C_q\min\{sX(H),X(H)^{1-1/q}\}$。有限 $X(H)$ 可先对有限磁端积分后再耗尽。[移动硬壁的弱场上盖 (3)](positive-wall-displacement.md)

只用临界端的两个场方向，也能看到在下一步热比较中收回的幂。记 $H_\partial(z)=G_{\mathbb H,c}(0,(z,0))$。若 $H_\partial(z)\le C(1+|z|)^{-p}$、$2<p\le5/2$，则自由同面易感率有限，$B(t,0)\le Ct$。设 $T(t,H)=\partial_t^+ B(t,H)$、$\rho=1-2/p$。GHS 给 $B(t,H)-B(t,0)\le M$。两站的未截断磁矩随非负场增大，故同面截断磁腿的损失逐站至多 $B(t,H)^2-B(t,0)^2$，也至多 $H_\partial(z)$。在真实切向格面求和得
$$
 \begin{split}
 0\le T(t,0)-T(t,H)
    &\le \sum_z\min\{H_\partial(z),\,C M(t+M)\}
        \le C[M(t+M)]^\rho,\\
 M&\le H Y(l)+C l[M(l+M)]^\rho.                                    \tag{10}
 \end{split}
$$
第二行是把磁化差绕过同一矩形 $(0,0),(l,0),(l,H),(0,H)$，再用 GHS 积分。取 $l=\epsilon M^{(1-\rho)/(1+\rho)}$，$\epsilon$ 足够小可吸收第二项。遂有 $M\le C H^{(p-1)/(p-1+q)}$。(9) 给 $\mathcal A_{K\mu}^\partial(c,H)\le\mu^{-3(q-1)/(p-1+q)+o(1)}$。若 $H_\partial(z)\le |z|^{-5/2+o(1)}$，令 $p\uparrow5/2$、$q\downarrow4/3$，得指数 $6/17$，距 $1/3$ 为 $1/51$。

真实无序温度让同一核在另一处承担这个差额。给定临界小场 $H>0$，取 $h=2H$、$\delta=h/[12m_c(h)]$、$\beta=c-\delta$。以下 $L$ 是此 $\beta$ 的零场锐长度。定义完全由临界零场轴向腿给出的
$$
 Q_\partial(L)=1+\sum_{n=1}^{L+1}n
                \sqrt{H_\partial(ne_1)q(n)} .
$$
则有
$$
 \frac{m_{\mathbb H,c,H}(0)}{H}\le
 2\chi_1(\beta,0)\le C(1+L)Q_\partial(L),
 \qquad
 \chi_1(\beta,0)=\sum_{x\in\mathbb H}G_{\mathbb H,\beta}(0,x).
                                                                         \tag{11}
$$
确实 (5) 在 $f=0$ 给 $m_{\mathbb H,c,H}(0)\le m_{\mathbb H,\beta,h}(0)$，因为 $6\delta m_\beta(h)\le h/2$。从暖零场积分给该面站的磁化至多 $h\chi_1(\beta,0)$。为把 $\chi_1$ 限在真盒内，取普通暖见证 $0\in S\subset Q_L$，出口质量至多 $1/2$。从任何 $x\in\mathbb H\setminus Q_{L+1}$ 向固定壁根 $0$ 切一次。截在 $\mathbb H$ 的 $S_x=(x+S)\cap\mathbb H$ 只保留原物理边，其自由二点及出口核逐项受 $x+S$ 的平移出口核上盖。对所有这样的 $x$ 相加，$\sum_{x\notin Q_{L+1}}G_{\mathbb H,\beta}(0,x)\le\chi_1(\beta,0)/2$。在所余盒内写 $x=(z,j)$，$n=|z|_\infty$。沿达到 $n$ 的切向坐标作中垂反射，分别将面腿、同层体腿升回临界，得到 $\sqrt{H_\partial(ne_1)q(n)}$。每层每个 $n\ge1$ 只有 $O(n)$ 个横址，正上方一列用一上盖，即证 (11)。这次比较同时保留原锐长与原表面谱。

在 $p_*=3/2$ 有 $L=H^{-4/9+o(1)}$。若仅知 $\sum_{z\in\mathbb Z^2}H_\partial(z)<\infty$，面内 MMS 和单调性给 $H_\partial(ne_1)\le C/(1+n)^2$。更一般，若 $H_\partial(ne_1)\le n^{-2-\zeta+o(1)}$，$0\le\zeta\le1/2$，则 $Q_\partial(L)\le L^{1/4-\zeta/2+o(1)}$。将 (11) 用于 (9) 的 $X$，再令 $q\downarrow4/3$，对每个固定 $K$ 有
$$
     \mathcal A_{K\mu}^\partial(c,H)
       \le \mu^{-5/12+\zeta/6+o(1)} .
                                                                         \tag{12}
$$
因此有限同面易感率已给指数 $5/12$。若同面上幂为 $5/2$，则 $M\le H^{5/9+o(1)}$，同一临界匀体场的吸附上盖与下盖都达到 $\mu^{-1/3+o(1)}$。既有体两点和有限膜结果在反设下给同面轴腿 $H_\partial(ne_1)\ge n^{-5/2-o(1)}$；所需的反向幂上盖仍是独立的自由面输入。精确幅度还受 (11) 中的真实锐长和切向和控制。仅将 $(1+L)Q_\partial(L)$ 与旧伙伴长度 $r_\chi$ 比较已经有 $Q_\partial\ge1$、$(1+L)\gtrsim r_\chi$，因为 $\chi(\beta,0)\gtrsim1/\delta$ 且全格暖见证给 $\chi(\beta,0)\le 2u_{L+1}$。故幂的配齐本身尚未排除这个分支，(1)、(3) 和 (4) 另保留实际正场与有限远体层的取样。[同面两点的原下幂及平衡壁差](face-path-survival.md) · [仅由零场同面峰闭合所需的幅度](surface-magnetic-scale.md)
