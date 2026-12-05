# 两个长度的两点质量与同一条宏距磁根的两端占站

在三维最近邻精确临界零场无限自由态，假设原场所有标度子列高斯。考虑下述可以只从原两点 $G$ 辨认的一类尺度。它允许大尺度切核含有集中在原点的白噪声协方差。令 $a_n\to\infty$、$a_n/b_n\to0$、$U_n>0$，要求下列两种正测度按紧支撑连续测试收敛：
$$
 \frac{1}{U_n}\sum_zG(0,z)\delta_{z/a_n}\ \longrightarrow\ \nu,\qquad
 \frac{1}{U_n}\sum_zG(0,z)\delta_{z/b_n}\ \longrightarrow\
                         \delta_0+\frac{c}{|x|}\,d^3x .               \tag{1}
$$
$\nu$ 为概率测度、$\nu(\{0\})=0$、$c>0$。第一项的全部质量恰好等于第二项的原点原子。这里没有假定全部两点历程有正对数幂。比如在[相继分开的正质量格谱 (5)](bubble-short-magnetic-root.md#曲率记录与白接触的量词)的协方差对照中，小尺度取当期 Yukawa 长度 $r_n$，$U_n$ 取该极点在零动量的值，$b_n$ 取使下一极点的 Coulomb 项在动量 $1/b_n$ 也达到 $U_n$ 的长度，即满足 (1)。把本页应用于 Ising 时，两次收敛都要由实际磁腿提供。

给 $0<\tau<1$ 取 $R=\lfloor\tau b_n\rfloor$、$Q=Q_R$。两枚固定非负光滑端窗 $f,g$ 位于单位盒内部、彼此相隔正距离，按 $f(a/R)g(b/R)G(a,b)$ 取两端。抽原 $ab$ 源与独立真空的完整分量 $K$。置
$$
             \mu_K=\frac1{U_n}\sum_{z\in K\cap Q}\delta_{z/R}.
$$
先取 $n\to\infty$，再取 $\tau\downarrow0$，在以下意义下有唯一极限：
$$
        (a/R,b/R,\mu_K)\ \Longrightarrow\
        (X,Y,E_1\delta_X+E_2\delta_Y).                              \tag{2}
$$
$(X,Y)$ 的密度与 $f(x)g(y)/|x-y|$ 成正比，$E_1,E_2$ 彼此独立、各服从均值一指数律，且独立于端点。确切地，取任何内层子极限再取外层极限都给 (2)，也可选一列真实 $R$，使 $R/a_n\to\infty$、$\tau\downarrow0$ 时得到同一收敛。原两端始终相隔 $c'R$，路径须逐站穿越中间区域。这列上的原跨窗磁权只占整个盒两点总量的 $\asymp\tau^2$；(2) 使用该磁权归一后的普通两源律。

## 在旧长度支付白噪声部分的平方涨落

令 $F_x=\sum_{y\in Q}G(x,y)$、$V=\sum_{x\in Q}F_x$、$\pi_x=F_x/V$、$P_{xy}=G(x,y)/F_x$。写 $\epsilon=\tau^2$。在固定 $\tau$ 的内层极限，$u_{2R}/U_n=1+O(\epsilon)+o(1)$，$u_r=\sum_{Q_r}G(0,z)$；$Q$ 内各 $F_x\asymp U_n$，在盒内任意预定正比例深处还满足 $1-o(1)\le F_x/U_n\le1+C\epsilon+o(1)$。下盖可先用围绕 $x$ 的一枚 $K_0a_n$ 小盒再令 $K_0\to\infty$，盒边则用向内的八分盒。对每个固定光滑格采样 $v(x/R)$，
$$
              \limsup_n\|(I-P)v\|_\infty\le C_v\epsilon .             \tag{3}
$$
在 $|y-x|\le\lambda R$ 用连续模，再令 $\lambda\downarrow0$；更远的原行和至多 $C\epsilon U_n+o(U_n)$，由 (1) 直接扣去原子。

对任意已揭余图 $D$，给站 $y$ 用一枚余图的普通双无源根 $C_y$，记 $\Delta_y G_D$ 为删去它以后逐对磁腿的损失。冻结站钟率 $1/F_y$。$T_D(x,z)=G_D(x,z)/F_x$ 适配原 $\pi$；已删站以零延拓。对确定向量 $v$，平方跳率为
$$
 {\cal N}_D(v)=\frac1V\sum_{x,y\in Q}
  \frac{E_{00,D}[(\Delta_y G_D(x,v))^2]}{F_xF_y}.
$$
有两个不同强度的上盖
$$
 {\cal N}_D(v)\le 2\|v\|_\pi^2,\qquad
 \limsup_n\sup_{D,\ \|v\|_\infty\le1}{\cal N}_D(v)\le C\epsilon^2 . \tag{4}
$$
首式先将 $v$ 换成 $|v|$。[准确两访亏损 (2)](fixed-clock-magnetic-root.md) 及负四阶的交叉配对上盖，使分子至多 $2G(x,y)G(x,|v|)G(y,|v|)$。代入得到 $2\langle P|v|,P^2|v|\rangle_\pi\le2\|v\|_\pi^2$。

第二式只需估常数一测试。设 $l=K_0 a_n$。对 $|x-y|\le l$，**先把被删的磁腿拆开再平方**。一份源在 $x+Q_{2l}$ 内，另一份在其外。两份平方之和乘二即可。远源给 $x,y$ 的各自磁势至多 $u_{3R}-u_l$，在内极限除 $U_n$ 后至多 $C\epsilon+\eta_{K_0}$，$\eta_{K_0}\to0$。这里 $u_{3R}$ 覆盖所有站差，原子外为 Coulomb 质量。仍用上述交叉配对上盖，总费用至多 $C(\epsilon+\eta_{K_0})^2$。

近源可以移回原图，按正四阶的增键单调性，用 $G(x,y)[-\kappa_{4,H}(x,y,Y',Y')]$ 上盖其平方，$Y'$ 为 $x+Q_{2l}$ 的全磁窗。该项对 $y$ 求和是 $o_{K_0}(U_n^3)$，这里表示每个**固定** $K_0$ 时随 $n$ 趋于零。具体先取 $|x-y|\le\lambda a_n$，交叉配对至多费 $Cu_{\lambda a_n}u_{4l}^2$，因 $\nu$ 无原子最后可令 $\lambda\downarrow0$。其余 $G(x,y)\le C_{\lambda,K_0}U_n/a_n^3$ 由 MMS 与小盒行和得到。固定三个相对位移，把锚和所有槽作同一平移，后者在一枚固定倍 $a_n$ 盒内至少有 $c a_n^3$ 个合法平移。故三个自由槽的负四阶总和至多是该盒未归一负四阶的 $C/a_n^3$ 倍。盒方差为 $O_{K_0}(a_n^3U_n)$，其归一缺口由全高斯趋零。这就确证了旧长度上那一份真平方跳可以消去。[原四阶与正窗的场极限](bubble-four-point-bound.md)

在 $l<|x-y|<\lambda R$，行和只付 $u_{\lceil\lambda R\rceil}-u_l$，归一后上限为 $\eta_{K_0}+C\epsilon\lambda^2$。$|x-y|\ge\lambda R$ 则用固定倍大盒归一负四阶 $o(1)$ 乘 $C_{\lambda,\tau}$，因为这些磁腿逐站至多 $C_{\lambda,\tau}U_n/R^3$。先取内层尺度极限，再令 $K_0\to\infty$ 及 $\lambda\downarrow0$，得到 (4)。若 (1) 中白原子的质量超过 $\nu$ 的全部质量，中间带这一步会留下余额。

## 原两源律的空间占站变换

给一枚固定光滑正函数 $h$，各格点钟的剂量改为 $h_z/F_z$，$h_z=h(z/R)$，历时一。记 $A=\operatorname{diag}(h_z)$，$X=A^{1/2}P A^{1/2}$，$X_t=A^{1/2}T_{D_t}A^{1/2}$。由余图一访，$X_t$ 的条件漂移为 $-X_t^2$。对外测 $v=A^{-1/2}f$ 和终时一，[真实终端向量的恒等式 (2)](critical-short-magnetic-root.md) 把 $\langle v,[X(I+X)^{-1}-E X_1]v\rangle_\pi$ 上盖于 $\int_0^1(1-t)E{\cal N}_t^X(b_t)\,dt$，其中 $b_t=(I+tX)(I+X)^{-1}v$。两侧都具半正定性，故两不同测试可用几何均值。$\mathcal N^X_D(b)\le\|h\|_\infty^2\mathcal N_D(A^{1/2}b)$，两个因子来自时钟与左乘矩阵。由 (3) 及两个正预解的差恒等式，
$$
 \limsup_n\sup_{0\le t\le1}
 \|b_t-(I+tA)(I+A)^{-1}v\|_\pi\le C_{h,f}\epsilon .
$$
因为 $(X-A)(I+A)^{-1}v$ 是 $(P-I)$ 作用在有界光滑权之后再乘 $A^{1/2}$。对这个微小向量差用 (4) 的第一式，对剩余有界向量用第二式。于是 $X_1$ 相对预解的混合双线性误差至多 $C_{h,f,g}\epsilon^2+o(1)$。

再将该确定预解在 $A$ 处展开一次。$I-(I+X)^{-1}$ 的线性差是 $(I+A)^{-1}(X-A)(I+A)^{-1}$，余项在两个外测试上至多是两份 $\|(X-A)(I+A)^{-1}v\|_\pi$ 的乘积。对角参照在这两个分开的测试之间为零。得到
$$
 \limsup_n\left|\langle f,E T_{D_1}g\rangle_\pi
     -\left\langle \frac{f}{1+h},P\frac{g}{1+h}\right\rangle_\pi\right|
                       \le C_{h,f,g}\epsilon^2 .                     \tag{5}
$$
按原 $f,g$ 磁端取样，前者除以 $\langle f,Pg\rangle_\pi$ 就是 $E\exp[-\sum_{z\in K\cap Q}h_z/F_z]$。分母在 $n$ 的上下极限均为 $\asymp\epsilon$，常数对小 $\tau$ 一致。这来自 (1) 在不交端窗间的 Coulomb 项；测试的格卷积可一致逼近其连续卷积。故按真实磁端归一后 (5) 的余项为 $O_{h,f,g}(\epsilon)$。

可将站权 $1/F_z$ 换成 $1/U_n$。一访给 $E\sum_{K\cap Q}1/F_z=\langle Pf,Pg\rangle_\pi/\langle f,Pg\rangle_\pi=O(1)$，分子由 (3)、支撑分离及分母的量级上盖。在距边小于 $\lambda R$ 的薄层，固定 $\tau$ 时，这项均值至多 $C\lambda/\epsilon$，因两腿的行和都为 $O(U_n)$；先送 $\lambda\downarrow0$ 即可。在内部，两权的相对差至多 $C\epsilon+o(1)$。连续改指数的有界导数因而只花 $O_h(\epsilon)$。任意非负光滑 $h$ 可先加一枚小正常数，最后用同一均量上盖令它趋零。把两个端窗再乘任意光滑非负观测，对其**未归一**变换重用 (5)，再除原端窗规范。得到极限对任一组端测试 $f_1,g_1$ 和剂量 $h$ 的积分为
$$
 \frac{\int f(x)g(y)f_1(x)g_1(y)\,
     |x-y|^{-1}(1+h(x))^{-1}(1+h(y))^{-1}\,dx\,dy}
      {\int f(x)g(y)|x-y|^{-1}\,dx\,dy}.                            \tag{6}
$$
盒紧、总质量均值有界；这些 Laplace 变换及两端乘积测试决定极限，给出 (2)。沿一列有 $|K\cap Q|/U_n\Rightarrow\operatorname{Gamma}(2,1)$，其倒数平方的均值必发散。沿该对角列还可慢选真实增长的 $s$，让母盒短尾在阈值 $U_n/s$ 处为 $\asymp s^{-2}$。任何与两端窗均相隔固定正距的闭壳，在同一列上的普通条件平均站数除 $U_n$ 趋零；这最后一句从远端两腿的一访直接给出 $O(\epsilon)$，不必以概率收敛交换均值。

该分支把部分来自较早极点的白噪声切核接回了真正的两源占站，并保留了两磁端越来越小的选择概率。还需要在同一份原根上证明最近邻穿壳有足额磁质量，或者在原协方差上排除 (1)。白原子由很多中间层共同支付时，(4) 中的消元也仍须另证。

## 全格的根与同一无序温度

式 (2) 还可把母盒外的全部真站计进来。对含两端、半宽 $L R$ 的盒，普通 $ab+0$ 根碰到一张面时，其未归一权至多 $2G(a,\vartheta b)$，$\vartheta$ 为该面的格反射。对原端窗求和再除 $G(f,g)$，在 (1) 的大尺度测度上，分子、分母都只取离对角的 Coulomb 项。镜像后两窗相距 $\asymp L R$。于是对每个固定大 $L$，
$$
       \limsup_{\tau\downarrow0}\limsup_n
             P_{fg,0}(K\not\subset Q_{LR})\le C/L .                 \tag{7}
$$
同一界也能先固定小 $\tau$ 取内极限，常数与 $\tau,L$ 无关；此处用的是两端在格镜像后的窗积分。对固定 $L$，在上一证明把钟的支撑改到 $Q_{LR}$，在单位 $LR$ 中缩小两端窗，末端测试仍为固定的光滑函数。白原子仍由同一个 $\nu$ 支付，其余归一质量换成 $O(L^2\tau^2)$。先送 $\tau\downarrow0$ 再送 $L\to\infty$ 即得 (2) 对 $U_n^{-1}\sum_{z\in K}\delta_{z/R}$ 的整格有限测度弱收敛，特别 $\lvert K\rvert/U_n\Rightarrow\operatorname{Gamma}(2,1)$。取对角列时同时纳入整数 $L$ 即可。这里用 (7) 控制的是逃逸概率，不推断全格归一质量的一矩收敛。[原完整源根的镜面逃逸上盖 (2)–(3)](../../critical-3d-ising-lorentzian/work/folded-brownian-barrier.md#真不触面的完整记录)

对每个固定 $t>0$，给全格所有键取同一耦合 $\gamma_n=c_{\rm I}-t/U_n$，$c_{\rm I}=\beta_c$。固定整枚完整根的顶点、两个颜色的内部零、正奇、正偶状态和其出边的零值。内部正边每个颜色至多 $3|K|$，在 $[c_{\rm I}/2,c_{\rm I}]$ 上相应的 $\sinh J,\cosh J-1$ 对数导数有界。根外两份无源配分规范之比在减键时只增，故同端窗有 $G_{\gamma_n}(f,g)/G_c(f,g)\ge E_{fg,0}\exp[-C t|K|/U_n]$，$G_c$ 此处指临界磁腿。取 (2)、(7) 的两重下极限，得到
$$
 \liminf_{\tau\downarrow0}\liminf_n
       \frac{G_{\gamma_n}(f,g)}{G_c(f,g)}
                         \ge (1+Ct)^{-2}.                            \tag{8}
$$
温度只依 $n,t$，所有固定倍的观测半径使用同一温度。该下盖保留的临界磁腿本身只占 $\asymp\tau^2$ 的盒磁量，故不直接给整体四点。[固定整根后的两温磁权](magnetic-root-encounter.md#裸色访问而局部体量过薄的原权)

## 在同一原格把两端放远，整根的中位数须大幅下降

若 (1) 中旧长度的核是单一正质量 Yukawa 概率核，取其 Fourier 约定为 $\widehat\nu(k)=m^2/(m^2+|k|^2)$，$m>0$。保留同一对固定形状的端窗 $f,g$，令 $d_0>0$ 为两支撑的欧氏距离。可在原尺度对中取 $k_n\to\infty$、$\tau_n\downarrow0$，满足 $r_n=\lfloor k_na_n\rfloor\ll R_n=\lfloor\tau_n b_n\rfloor$。在两个距离分别按实际磁权选端，取两份各自普通的全格根 $K_{r_n},K_{R_n}$。则
$$
 \frac{|K_{r_n}|}{k_n U_n}\ \xrightarrow{\ \mathbb P\ }\ \frac{m d_0}{2},
 \qquad
 \frac{|K_{R_n}|}{U_n}\ \Longrightarrow\ \operatorname{Gamma}(2,1).
                                                                         \tag{9}
$$
两次归一使用同一 $U_n$。因此把端距增加无界倍数后，整根中位数相对先前的中位数趋于零。原长路以最近邻键贯通，至少有其端间格距那么多站；(9) 决定的是更大的真实格点数。任一能独立禁止这种分位下降的原格估计，都会排除 (1) 的单质量支与全高斯的并存。

为证第一式，先固定 $k,L,t>0$，以 $r=\lfloor ka_n\rfloor$ 作两端尺度，在 $Q_{Lr}$ 用均匀剂量 $t/U_n$。在 $a_n$ 的单位下，盒和端窗都为固定形状；原近钟误差用 (4) 的旧长度估计即可单独消到零。具体先扣 $|x-y|<\lambda a_n$ 的磁行和，它除 $U_n$ 后趋于 $\nu(Q_\lambda)$；其余由固定倍盒的实际负四阶支付。对原两点的确定预解可在该固定盒取强极限：光滑紧支撑测试的卷积由 (1) 在紧集一致收敛，盒的截断可用二范数逼近，正算子一致有界。随后送 $L\to\infty$。固定 $k$ 时，(14) 型的六面真实逃逸费用由镜像两窗与原两窗的 Yukawa 磁权比上盖，随 $L$ 趋零。确定参照则由增大的盒内杀势单调收敛到全空间的常杀 Green。故对全格真根，
$$
 \lim_n E_{r,0}\exp[-t |K_r|/U_n]=
 \frac{\int f(x)g(y)|x-y|^{-1}e^{-km\sqrt{1+t}|x-y|}\,dx\,dy}
      {\int f(x)g(y)|x-y|^{-1}e^{-km|x-y|}\,dx\,dy}.                \tag{10}
$$
最右式正是 $(-\Delta+m^2+t m^2)^{-1}$ 与 $(-\Delta+m^2)^{-1}$ 的 Yukawa 磁腿之比，分子与分母前面的 $m^2$ 相同。对每个固定 $k$ 在 (10) 取 $t/k$。按分母归一的两端距离依概率趋于 $d_0$，因为每个 $(d_0,d_0+\eta)$ 均含有正磁窗权，而更远端距有严格的额外指数衰减。$k(\sqrt{1+t/k}-1)\to t/2$，故所得 Laplace 极限为 $\exp[-m d_0t/2]$。按可数稠密的正 $t$ 对角，同时纳入 (2)、(7) 并使 $R_n/r_n\to\infty$，得到 (9)。固定总剂量 $t/U_n$ 时，(10) 在较小端距趋零；较大端距的同一真实整根变换却趋于 $(1+t)^{-2}$。两个极限均用普通源律，临界整根的无限均量没有进入比较。[无白切核的真实钟输运与单质量支](bubble-short-magnetic-root.md#单质量一支的真几何读数)

## 在那批更远的根上连续量旧长度的格壳

在 (9) 的纯质量支上，取固定 $M>0$，限定大端距的真实报告满足 $|K|\le M U_n$。其极限概率为 $1-(1+M)e^{-M}>0$。若 $a$ 是这枚远根的实际起点，置 $\mathcal S_j(a)=\{w:j a_n\le |w-a|_2<(j+1)a_n\}$、$N_j(a)=|K\cap\mathcal S_j(a)|$。对任意固定整数 $j\ge1$，记 $\limsup_{\rm far}=\limsup_{\tau\downarrow0}\limsup_{n\to\infty}$，则
$$
 \limsup_{\rm far} E_{fg,0}\!\left[
       \frac{N_j(a)}{U_n};\ |K|\le M U_n\right]
             \le C_{m,M}(j+1)\exp[-m^2j^2/(4M)] .                    \tag{11}
$$
终点 $b$ 周围的同形格壳也满足此式。对每个固定 $j$，这批根都要以最近邻路穿过该壳，格点数至少 $a_n-O(1)$；(11) 是真实条件概率为正常数的整批远根上的上盖。没有整根体量条件时，旧长度一访的尾部只以 $e^{-mj}$ 的尺度衰减。

为证，对 $t>0$ 记 $H_n(x,y;t)=G(x,y)E_{xy,0}e^{-t|K|/U_n}$。在同一组全格站钟的删域中读两条真实磁腿，得到
$$
 G(a,b)E_{ab,0}[\mathbf1_{\{w\in K\}}e^{-t|K|/U_n}]
             \le H_n(a,w;t)\,G(w,b).                                \tag{12}
$$
可先只在有限盒给钟，再扩大到全格。两腿是在同一余域相乘，只在这笔上盖中放回 $(w,b)$ 的全部原格键。[同一访问站的两侧真实磁腿 (7)](magnetic-root-distance-order.md)

将 (12) 按原端窗、$w=a+l$、$l\in\mathcal S_j(0)$ 求和。对固定 $j,\tau$，$|l|/R\to0$，故把 $a$ 平移 $l$ 后，剩下的 $G(w,b)$ 端窗磁权与原 $G(f,g)$ 的比趋于一，且对这些 $l$ 一致。具体可将平移移到光滑端窗上，其一致差为 $O_j(a_n/R)$，再用两点行和及 $\asymp_\tau R^3 U_n$ 的原分母。另一方面，$U_n^{-1}\sum_l H_n(0,l;t)\delta_{l/a_n}$ 在远离原点的壳上由质量 $m\sqrt{1+t}$ 的真实大尺度预解上盖。这里的极限可从 (10) 的证明以固定光滑端窗平移、对所有小窗取平均得到，再令起窗收缩到一点；$H_n\le G$ 的紧集质量上盖和 $\nu$ 对球面无原子允许取格壳指标。于是给 (12) 除 $U_n G(f,g)$ 后，右端上极限至多 $m^2(j+1)e^{-m j\sqrt{1+t}}$。在所求短事件中乘回 $e^{tM}$。大 $j$ 时取 $\sqrt{1+t}=mj/(2M)$；有限小 $j$ 调整常数，即得 (11)。

还有同一样本中的多尺度含义。取 $0<\lambda<m^2/(4M)$。在 (9) 的对角列可同时取 $J_n\to\infty$，$(J_n+1)a_n=o(R_n)$，使
$$
 \limsup_n E_{fg,0}\!\left[
   \sum_{j=1}^{J_n} e^{\lambda j^2}
       \frac{N_j(a)+N_j(b)}{U_n};\ |K|\le M U_n\right]<\infty .      \tag{13}
$$
这是先对有限组 $j$ 用 (11)，再以其可和上盖取对角。两端各自在实际格点位置的环都可同时测量，环内不按已访站重取样。要与最近邻的逐环下盖产生矛盾，还需把 $J_n$ 的增长配到原磁质量或实现真实命中的最低格点数；仅有 (1) 两个弱极限没有这样的定量收敛速率。
