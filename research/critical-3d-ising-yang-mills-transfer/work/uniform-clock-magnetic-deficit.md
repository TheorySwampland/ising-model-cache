# 全格匀钟的磁行和及有限宽度亏损

取三维最近邻精确临界自由态，假设全尾 $q(r)\asymp r^{-3/2}[\log(2+r)]^\alpha$，$\alpha\ge0$ 固定。写 $u_l=\sum_{Q_l}G(0,x)$、$J_l=u_l^2/l^3$、$B_l=\sum_{Q_l}G(0,x)^2$、$X_l=\log\log(10+l)/\log(2+l)$。在真实 $0x+\varnothing$ 整根 $K$ 上置 $K_h(x)=G(0,x)E^{0x,0}e^{-h|K|}$。令 $\delta(h,w)=1-h\sum_x e^{-|x|^2/w^2}K_h(x)$。有一个固定 $C_0$，对 $w\ge C_0l$、$s=h u_l\ge1$、充分大的 $l$，
$$
 0\le\delta(h,w)\le C\,[\,s^{-1}+J_l/B_l+s^3X_l\,].                 \tag{1}
$$
其中 $l$ 可在固定 $h,w$ 下选择。在 $h=(\log R)^{203/500}/u_R$、$w=R(\log R)^{-1/50}$ 时，取 $s\asymp X_R^{-1/4}$，$l/w\to0$ 且 $\log l\sim\log R$。因此 $\delta(h,w)\le(\log R)^{-1/4+o(1)}$；与 $\alpha=6/25$ 时同一真实读数的下盖 $(\log R)^{-27/125-o(1)}$ 冲突。非负性由全格恒钟的 $h\sum_x K_h(x)\le1$。[原匀钟下盖及格上参照 (1)–(2)](signed-magnetic-exit-response.md) · [全格钟的原微分式 (5)](short-root-mass-transport.md#全格端点求和的首项常数)

## 外部硬钟进入内窗的真实容量

取 $Q=Q_l$。普通双无源原图中先揭尽碰 $Q_{10l}^c$ 的分量，其余站集 $D\subset Q_{10l}$，$P=Q\setminus D$。记 $C_*$ 为原磁谱的格 Markov 参照，$\operatorname{cap}_*$ 为其全格容量。则
$$
                  E\,\operatorname{cap}_*(P)
                      \le C\,l^3 q(l)/B_l.                            \tag{2}
$$
为证，$x\in Q$ 的本簇若越出 $Q_{10l}$，其真实一臂率至多 $Cq(l)$。记 $U_x$ 为本簇在以 $x$ 为心、$l^{1/4}$ 至 $l^{1/2}$ 的壳上对 $x$ 的 $C_*$ 势。对每个固定 $N$ 有
$$
       \Pr(x\in P,\ U_x<c B_l)\le C_N q(l)(\log l)^{-N}.            \tag{3}
$$
确实，在该根穿越 $x+\partial Q_{3l}$ 的实际站 $v$ 周围取 $v+Q_{\lfloor l/16\rfloor}$。由原格局部降温，对每个预定 $v$，$x,v$ 同簇而这枚小盒内的同簇站少于 $k_l\ge u_l/(\log l)^{C_\alpha}$ 的概率至多 $C_A l^{-A}q(l)^2$，$A$ 可任意固定。对面上 $O(l^2)$ 站求和。其余报告至少有 $k_l$ 枚伙伴 $y$ 在 $2l\le |y-x|_\infty\le4l$。对每枚伙伴保留 $x,y$ 同簇与 $U_x<c B_l$，则原权恰为 $G(x,y)^2$ 乘同端双源 $xy,xy$ 的真根低势率。后者至多 $\exp[-c\sqrt{\log l\,\log\log l}]$。求和再除回 $k_l$，因 $l^3 q(l)^2/k_l\le Cq(l)(\log l)^{C_\alpha}$，得到 (3)。[同一真实分量在远过壳站的体量与薄例外 (2)–(3)](magnetic-annulus-guard.md#自由删域中的双真空) · [预定有限磁端的壳势低尾 (1)](magnetic-shell-potential-tail.md)

以 $e_P$ 记平衡荷，$C_*e_P\le1$ 在全格成立。对 $U_x\ge cB_l$ 的站，将 $e_P(x)U_x$ 对 $x$ 求和、交换站次序。所收的所有壳站都在 $Q_{2l}$ 且其本簇碰 $Q_{10l}^c$，每站所收至多一。因此正常站的荷均值至多 $C l^3 q(l)/B_l$。其余站逐点 $e_P\le1/C_*(0,0)$，(3) 取 $N>2\alpha+2$ 即得 (2)。这里 $P$ 包含所有来自外部的真实簇，允许各簇在内窗紧邻。

## 在同一余域恢复内钟的磁量

取固定非负光滑 $f(x)=\phi(x/l)$，支撑在 $Q$，$\|f\|_2^2\asymp l^3$，以下二范数用实际计数测度。对每份 $D$，真实零场两点矩阵在全体实向量上满足 $G_D\succeq c C_*^D$，其中 $C_*^D$ 是参照在首次出 $D$ 时杀死的 Green。实际 $D$ 有限，只须在原全格删除其有限外顶点边界 $\partial D$ 就能隔离它。一次删站后的两点矩阵上盖给定该站正号时的条件协方差，后者恰是零场 Schur 补；前者上盖后者用 DSS 的正场协方差矩阵序。逐站删除并用 Schur 补的变分单调性，可将原 $G\succeq c C_*$ 传到条件剩余协方差。参照只杀 $\partial D$ 时在 $D$ 的 Green，在矩阵序上支配再杀 $D^c$ 的 Green，由多杀站的 Schur 补或 Dirichlet 变分得出。因而对支撑于 $D$ 的 $v$，
$$
                    \langle v,G_D^{-1} v\rangle
                             \le C\mathcal E_*(v),                     \tag{4}
$$
右侧以全格零延拓计能量。有限边界允许先在自由宿主证明每次 Schur 比较，再固定格尺度耗尽。[DSS 的全实二次型版本 (1)](finite-field-thermal-spectrum.md#实场的矩阵序) · [全格 $G\succeq c C_*$ 及逐站 Schur 补 (7)](magnetic-shell-equilibrium-charge.md#从平衡荷到真实删域方差)

令 $b_P$ 为 $P$ 在 $Q_{Cl}$ 的参照平衡势，盒外延为零，$C$ 足够大固定。固定倍盒的杀死 Green 在 $P^2$ 逐项至少为全格的一半，所以 $\mathcal E_*(b_P)\le2\operatorname{cap}_*(P)$，且由盒内 Green 最大行和 $\|b_P\|_2^2\le C u_l\operatorname{cap}_*(P)$。$v=f(1-b_P)$ 在全部已删站为零，且 $\|v-f\|_2^2\le C u_l\operatorname{cap}_*(P)$。由 $0\le b_P\le1$ 和 Dirichlet 形式的乘积差分，$\mathcal E_*(v)\le C[l^3/u_l+\operatorname{cap}_*(P)]$；光滑 $f$ 的能量界用原格符号 $\Psi(l^{-2})\asymp1/u_l$。记 $S_D=G_D(I+hG_D)^{-1}$，在删站取零。$h\langle f,S_D f\rangle$ 等于在 $D$ 上对 $v$ 取 $2\langle f,v\rangle-\|v\|_2^2-h^{-1}\langle v,G_D^{-1}v\rangle$ 的最大值。取上述试探，(2)、(4) 给
$$
       1-\frac{h E\langle f,S_Df\rangle}{\|f\|_2^2}
              \le C[s^{-1}+(1+s^{-1})J_l/B_l].                       \tag{5}
$$
[固定倍盒的平衡势、能量及二范数比较 (8)](boundary-magnetic-transport.md#全格任意真孔的容量与实际远窗损失)

给定外部硬揭，$D$ 内两份电流仍是该诱导图上的独立真空，故现在才于 $D$ 的每站独立开 $h$ 钟。以 $T_D$ 记内钟结束时的真实余图零场两点。在这个确定的 $D$ 用匀钟终端平方误差，统一有
$$
 0\le \frac{h\,E[\langle f,(S_D-T_D)f\rangle\mid D]}{\|f\|_2^2}
                                     \le C s^3 X_l .                   \tag{6}
$$
具体用原 $u_l$ 归一，钟的终时为 $s$。条件初核为 $G_D/u_l$，各时刻的确定插值 $(I+tG_D/u_l)(I+sG_D/u_l)^{-1}f|_D$ 是二范数收缩。删簇平方跳率用未改原格的磁腿及未归一负四阶逐项上盖，把测试零延拓至 $Q_{10l}$，按相对位移作共同平移，得 $C X_l$ 倍测试二范数平方。该上盖只需真实宿主是 $Q_{10l}$ 的子图，全格各固定倍及中间半径有 $d_r\asymp1/\log r$。终时误差的两次时间积分给 $s^2 X_l$，乘回 $h u_l=s$ 得 (6)。[任意确定测试的均匀钟误差 (2)、(15)](critical-short-magnetic-root.md) · [对数包络的逐径四点量级 (1)](localized-magnetic-root-projection.md)

全格每站仅开 $h$ 比在盒外给无穷剂量保留更多非负源权。对每对原端，源插入式逐根比较这两个避钟因子，故 $\langle f,K_h f\rangle\ge E\langle f,T_D f\rangle$。先在有限宿主硬揭并条件化，固定盒后耗尽；临界普通根和固定端根几乎必有限，可由六面一臂控制所需报告。最后置 $a(z)=\langle f,\tau_z f\rangle/\|f\|_2^2$。若 $z$ 在支撑差集内且 $z\ne0$，取 $N\le C l/|z|$ 使 $\tau_{Nz}f$ 与 $f$ 不交。三角不等式给 $1-a(z)\ge1/N^2\ge c|z|^2/l^2$。其余 $z\ne0$ 有 $a(z)=0$。所以对 $w\ge C_0 l$，$a(z)\le e^{-|z|^2/w^2}$。由 $K_h(z)\ge0$，同一匀钟的高斯窗行和支配 $\langle f,K_h f\rangle/\|f\|_2^2$，(5)–(6) 证得 (1)。

## 同一时刻的逐站磁行和及整根站数

令 $D_h$ 为全格每站开 $h$ 钟后的余图，$Z_h=\sum_y G_{D_h}(0,y)$、$\bar\chi(h)=E Z_h=\sum_y K_h(y)$。固定上述对数幂包络，记 $\epsilon(h)=[\log\log(1/h)/\log(1/h)]^{1/4}$，只取充分小 $h>0$。选 $l$ 使 $h u_l\asymp X_l^{-1/4}$，亦有 $\log l\asymp\log(1/h)$。令 $w\uparrow\infty$，(1) 给 $0\le1-h\bar\chi(h)\le C\epsilon(h)$。由真正匀钟的一访漂移 $-\bar\chi'(h)=E Z_h^2$，逐站随机行和还有
$$
                  E(1-hZ_h)^2\le C\epsilon(h)\log(e/\epsilon(h)).    \tag{7}
$$
这里包含原点已被删去的全部报告。[匀钟真实导数 (5)](short-root-mass-transport.md#全格端点求和的首项常数)

具体地，令 $D(z)=1-he^z\bar\chi(he^z)$。真实源的 $\bar\chi$ 是站数正测度的 Laplace 变换，故在 $|\Im z|\le\pi/4$ 其模至多 $1+1/\cos(\pi/4)$；用 $\bar\chi(\Re t)\le1/\Re t$ 即可。在实区间 $[-1,1]$，(1) 使 $|D|\le C\epsilon(h)$。在其外接且完全落在此带的一枚固定 Bernstein 椭圆展开 Chebyshev 级数，系数由 $C\rho^{-k}$ 上盖，某个 $\rho>1$。这是将 $z=(v+v^{-1})/2$ 代入再在 $|v|=\rho$ 作 Cauchy。截到 $k_0=\lceil C_j\log(e/\epsilon(h))\rceil$，余下的前 $j$ 阶导数在中心均为 $O_j(\epsilon(h))$。截断多项式在整实段上为 $O(\epsilon(h))$；在中心其第 $j$ 阶导数至多 $C_j k_0^j\epsilon(h)$，可对相应的三角多项式用 Bernstein 导数不等式并在 $\cos\theta=0$ 处换回变量。故每个固定 $j$ 都有 $|D^{(j)}(0)|\le C_j\epsilon(h)[\log(e/\epsilon(h))]^j$。真正行和的均方差恰为 $D(0)+D'(0)$，证 (7)。

在端 $y$ 与真实有限根的联合律中，以 $G(0,y)e^{-h|K|}/\bar\chi(h)$ 对端和 $0y+\varnothing$ 根同时取权，记为 $P_h$。上式同样给所有固定整数 $j\ge1$
$$
 E_h[(h|K|)^j]=j!+O_j\!\left(\epsilon(h)[\log(e/\epsilon(h))]^j\right).
                                                                         \tag{8}
$$
因为左边为 $(-1)^j h^j\bar\chi^{(j)}(h)/\bar\chi(h)$，将 $h\partial_h$ 的导数逐阶代回即可。若实际端宽还满足 $h u_{\lfloor w/C_1\rfloor}\ge C_1\epsilon(h)^{-1}$，$C_1$ 足够大，则对任何固定 $j\ge0$，$E_h[(h|K|)^j;|y|\ge w]\le C_j\epsilon(h)$。在 $h/2$ 用 (1) 选择同阶的 $l$，$\mathbf1_{\{|y|\ge w\}}\le(1-e^{-1})^{-1}(1-e^{-|y|^2/w^2})$ 控制其远端权，再用 $v^j e^{-v}\le C_j e^{-v/2}$。所以固定阶站数和实际远端的位置可在同一次全格试验配准。

## 同一全格真钟的全部格动量

上盖还可同时检验所有格动量。令 $g(k)=\widehat G(k)$，在 $k=0$ 约定 $g^{-1}(0)=0$。则在本页的双侧固定对数幂包络下，对全部 $k\in[-\pi,\pi]^3$ 一致有
$$
 0\le \frac{h}{h+g(k)^{-1}}-h\,\widehat K_h(k)
                 \le C\epsilon(h),\qquad h\downarrow0 .               \tag{9}
$$
这次测试允许远端按格动量取有号权；$K_h$ 始终含真实整簇的全部站。以下用 $\lambda_*(k)=1/F(\widehat{\mathcal L}(k))$ 表同一磁谱参照的格精度。

首先，对任何确定站钟强度表 $v$，平均余磁核 $\overline G(v)=E G_{D_v}$ 满足
$$
 -\partial_{v_z}\overline G(v)
             =E[G_{D_v}(\cdot,z)G_{D_v}(z,\cdot)]\succeq0.           \tag{10}
$$
这是同一真实删域的一次簇跳平均，在有限图每一实方向都可检验。因此将外部钟从 $h$ 增至无穷所得的 $E T_D$，作为二次型仍被全格 $\overline G(h)=K_h$ 上盖，允许复测试分取实、虚两部。终端平方漂移的比较还给 $0\preceq K_h\preceq (G^{-1}+h)^{-1}$。对紧支测试可先令钟在有限集合上再增加到整格。参照侧可在 $G^{1/2}$ 坐标用 $I+hG^{1/2}\mathbf1_{Q_L}G^{1/2}$ 的递增二次型取极限。真核侧用源插入及有限端权作有界收敛。平移不变性给 (9) 的第一侧。$K_h$ 的行和有限，其谱连续；原 $g^{-1}$ 在零点连续延为零，故可逐动量表述。

选 $s=h u_l\asymp X_l^{-1/4}$ 如 (7)。取前述实光滑非负窗 $\phi_l(x)=\phi(x/l)$，$f_k(x)=e^{ik\cdot x}\phi_l(x)$，$V_0=\|\phi_l\|_2^2$。由 (5)–(6)，$1-h\langle\phi_l,K_h\phi_l\rangle/V_0\le C\epsilon(h)$。对 $a(z)=\langle\phi_l,\tau_z\phi_l\rangle/V_0\le1$ 用 $K_h(z)\ge0$，于是
$$
 \left|h\widehat K_h(k)-h\langle f_k,K_h f_k\rangle/V_0\right|
       \le h\sum_z K_h(z)(1-a(z))\le C\epsilon(h).
$$
对 $|k|\ge l^{-1/3}$，原红外界给 (9) 左侧不超过 $h\,g(k)\le Ch l^{2/3}=l^{-5/6+o(1)}$。下只估 $|k|<l^{-1/3}$。

对全格原精度能量 $\mathcal E_G(v)=\langle v,G^{-1}v\rangle$，(4) 的有限边界 Schur 比较先给 $\langle v,G_D^{-1}v\rangle\le\mathcal E_G(v)$，只需 $v$ 支撑于 $D$。确实可在删去 $\partial D$ 以后对其余坐标再取 Schur 补，这只会降低 $D$ 上的协方差；右边即把 $v$ 零延拓的逆能。原低动量磁谱满足 $g^{-1}(\xi)=(1+O(l^{-c}))\lambda_*(\xi)$ 于 $|\xi|\le2l^{-1/3}$，由全角误差 $O(|\xi|^{-1})$ 和 $F(\widehat{\mathcal L}(\xi))=|\xi|^{-3/2+o(1)}$ 即可。在其它格动量两个精度均有界。$\phi_l$ 的 Fourier 平方质量在距中心 $l^{-1/3}$ 之外的份额小于任一固定的 $l$ 负幂。因而只对光滑 $f_k$ 可得
$$
    \mathcal E_G(f_k)/V_0
         \le (1+O(l^{-c}))[\lambda_*(k)+C/u_l]+O(l^{-5}).
$$
所用的调制估计对任意非负格函数 $v$ 均有
$\mathcal E_*(e^{ik\cdot x}v)\le\lambda_*(k)\|v\|_2^2+\mathcal E_*(v)$。从对称跳率 $j(z)$ 的 Dirichlet 形式展开，余项为带 $\cos(k\cdot z)$ 的 $\sum_z j(z)[\|v\|_2^2-\langle v,\tau_zv\rangle]$，故有此上盖。

对粗糙的真实孔势 $b_P$，只用 $\mathcal E_G\le C\mathcal E_*$。由 (2) 及盒内行和，$E\|\phi_l b_P\|^2/V_0\le C d_l$，其中 $d_l=J_l/B_l$。乘积差分给 $E\mathcal E_*(\phi_l b_P)/V_0\le C d_l/u_l$：含 $\nabla b_P$ 的项由容量支付，另一项先在每站对 $\min(1,|z|^2/l^2)$ 的跳率求和，再乘 $\|b_P\|^2$。沿刚才的调制估计，$E\mathcal E_G(f_k b_P)/V_0\le C d_l[\lambda_*(k)+1/u_l]$。把 $f_k$ 与 $f_k b_P$ 的能量范数相加，得到
$$
 E\langle f_k(1-b_P),G_D^{-1}f_k(1-b_P)\rangle/V_0
 \le (1+C\sqrt{d_l}+O(l^{-c}))\lambda_*(k)+C/u_l .
$$
在 (5) 的变分式选 $v=[h/(h+\lambda_*(k))] f_k(1-b_P)$。同未乘 $(1-b_P)$ 的试探相比，线性项及普通范数平方在 $V_0$ 单位至多差 $C\sqrt{d_l}$。能量项中 $\lambda_*(k)/h$ 已乘 $[h/(h+\lambda_*(k))]^2\le1$，其乘积一致有界。于是 $h E\langle f_k,S_D f_k\rangle/V_0$ 至少是 $h/(h+\lambda_*(k))-C[s^{-1}+\sqrt{d_l}+l^{-c}]$。对 $f_k$ 用 (6) 的实、虚部，付 $C s^3X_l$；(10) 给同一真核的下盖。最后，低频的 $\lambda_*$ 换回 $g^{-1}$ 只差 $O(l^{-c})$ 的归一磁量，且 $\sqrt{d_l}=o(\epsilon(h))$。这证 (9)。[原磁谱与从属格核的全角比较](../../critical-3d-ising-lorentzian/work/lattice-magnetic-markov-reference.md)

## 从同一匀钟迁移到任意站址表

在有限零场铁磁图，置 $A_v=E G_{D_v}$、$V=\operatorname{diag}v$，定义真实平均磁核的逆与匹配预解的逆之差 $Q_v=A_v^{-1}-G^{-1}-V$。这两个逆使用同一宿主。由 (10) 精确得到
$$
 \partial_{v_z}Q_v
 =A_v^{-1} E[(G_{D_v}-A_v)e_z e_z^{\mathsf T}(G_{D_v}-A_v)] A_v^{-1}
 \succeq0,\qquad
      0\preceq Q_v\preceq Q_{h{\bf1}}\quad(0\le v_z\le h).           \tag{11}
$$
这里 $A_v$ 在有限剂量严格正定，$Q_0=0$。这使两份不均匀钟表都能由同一齐次原格的**逆磁响应**定价。每个地址的额外逆响应就是该站随机磁行的协方差经真实均核校准后的值。给任意确定 $f$ 及 $S_v=(G^{-1}+V)^{-1}$，还有 $0\preceq S_v-A_v\preceq S_v Q_{h{\bf1}} S_v$，由预解恒等式或变分式即得。

在无限齐次三维原格及本页两点包络下，对任意固定 $0<\theta\le1$，任意确定表 $\theta h\le v_z\le h$，有全空间一致估计
$$
    h\|S_v-A_v\|_{2\to2}\le C\theta^{-2}\epsilon(h).
                                                                         \tag{12}
$$
格址可以各自决定剂量。为证，记 $a(k)=g(k)^{-1}$、$q_h(k)=\widehat K_h(k)^{-1}-a(k)-h$。由 (11)，$q_h(k)$ 非负且随 $h$ 非减。若 $t=\max\{h,a(k)\}$ 小于充分小的固定数，(9) 在 $t$ 给 $t\widehat K_t(k)\ge1/4$，故 $q_h(k)\le q_t(k)\le C t\epsilon(t)$。其余 $k$ 有 $q_h(k)\le C$。后一上盖来自每张余图的 $G_D\succeq c\mathbf1_D$（对两个棋盘色轮流作条件方差），且原点在无源双流中孤立并无钟的概率有统一正常数下盖。孤立事件的概率可固定删除该站的至多六根键，以两份真空配分比的有限能下盖支付。分 $a(k)\le\sqrt h$ 与 $a(k)>\sqrt h$ 两区，有
$$
         h\sup_k\frac{q_h(k)}{(h+a(k))^2}\le C\epsilon(h).
$$
其中前区 $\epsilon(t)\le C\epsilon(h)$，后区额外有 $h/(h+a(k))\le\sqrt h$。最后 $\|(G^{-1}+h)S_v\|\le1+\|(h-V)S_v\|\le\theta^{-1}$，回 (11) 的变分上盖即得 (12)。固定 $h,\theta$ 传至无限格时，$A_v$ 的逐项上盖 $e^{-\theta h |x-y|_1}$ 来自真根的最近邻连通，孤站下盖在自由宿主上一致。因而实磁核和其逆均可强收敛；(11) 的两钟比较也可先把两端共有的 $G^{-1}$ 从两边消去。对 $A_v\preceq S_v$ 先只在有限站施钟，用初始全格磁核的终端漂移，再依 (10) 及递增的确定杀率形式耗尽。[真实站钟的终端正误差](critical-short-magnetic-root.md#当两头和中段都计时原两点的参照差几何级)

另对任意 $k$ 令 $Z_h(k)=\sum_y e^{ik\cdot y}G_{D_h}(0,y)$。由 (10) 对所有地址求和、平移不变性及 (7) 的二矩可积性，$E|Z_h(k)|^2=-\partial_h\widehat K_h(k)$。在 (7) 的解析估计中，把标量 $D$ 换成 $D_k(z)=he^z/(a(k)+he^z)-he^z\widehat K_{he^z}(k)$。其复数带上界仍与 $k$ 无关，实段由 (9) 支付。于是
$$
 \sup_k E\left|h Z_h(k)-\frac{h}{h+a(k)}\right|^2
                   \le C\epsilon(h)\log(e/\epsilon(h)).              \tag{13}
$$
左侧内的均方差等于 $D_k'(0)+(2h/(h+a(k))-1)D_k(0)$。由 Plancherel，这也是任意确定源的平均全格平方误差算子界。尤其在常数剂量处，沿任意有界实站权 $b$ 只改变钟量，实际导数 $-E[G_{D_h}\operatorname{diag}(b)G_{D_h}]$ 和匹配预解导数之差的算子范数，乘 $h^2$ 后至多为 $C\|b\|_\infty\epsilon(h)\log(e/\epsilon(h))$。写 $G_{D_h}=S_h+(G_{D_h}-S_h)$，两个一次项用 (9)，二次项用 (13)。温度和原电流图不随该站钟扰动改变。
