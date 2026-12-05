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
