# 普通奇源的必经键与自由膜的热振幅

取三维单位最近邻、零场、精确临界无限自由态，$c=\beta_c$。本页检验全尾双侧包络
$$
 q(r)=G_c(0,re_1)\asymp(1+r)^{-3/2}\Lambda_r,\qquad
 \Lambda_r=[\log(2+r)]^\alpha,\quad \alpha>0 .
 \tag{1}
$$
写 $u_r=\sum_{Q_r}G_c$、$h_r=u_r/r^3$、$J_r=u_rh_r\asymp\Lambda_r^2$、$B_r=\sum_{Q_r}G_c^2\asymp[\log(2+r)]^{2\alpha+1}$。此支已有 $d_r^\square\asymp J_r/B_r\asymp1/\log r$，并已排除 $\alpha<17/78$。以下在两个不同的原模型报告中进一步限制余支。在临界裸奇图中，实际必经键站数与 $u_r$ 的比趋零，端值 $\alpha=17/78$ 会强制其趋零得足够慢。在两张实际自由壁之间，每面积配分交互的下盖比只保留完整能量方差时多出一项泡振幅。[原窗的双侧量级 (1)](localized-magnetic-root-projection.md) · [原格逐尺度分界 (9)](ordered-magnetic-shell-passage.md)

## 一枚普通裸奇源有多少全局必经键

在有限零场铁磁图 $H$，令 $Y=\sum f_a\sigma_a$、$f\ge0$、$F_i=G_H(i,Y)$、$V=G_H(Y,Y)>0$。普通 $ff$ 源先按 $f_af_bG_H(a,b)/V$ 抽有序磁端 $a,b$，再取一份 $ab$ 电流的奇边图。令 $P_e$ 为删去奇边 $e=uv$ 会断开这两个磁端的概率。对 $fu$ 源的裸奇图，$S$ 为 $u$ 的整枚奇边分量，$g_e=E_{fu}[G_{H-S}(v,Y)/F_v]$，删去的站补零。则
$$
 V P_e=2t_e F_uF_v\,g_e,\qquad t_e=\tanh J_e.                       \tag{2}
$$
确实，高温图以 $\prod_{\eta}t_i$ 取权。固定一份 $au$ 图含 $u$ 的分量 $S$，其补域剩余图按普通偶图计数。乘以 $G_{H-S}(v,b)$ 将这一补域的偶图配分代成 $vb$ 图配分。此时 $u,v$ 不连，添回缺席的 $e$，准确产生 $e$ 为 $ab$ 必经边且 $u$ 在 $a$ 侧的图。删 $e$ 及识别两岸是逆变换。另一指派经交换 $a,b$ 等重，得到二倍。$a=u$ 的孤立源标照计，$a=b$ 没有必经边。两源以外的旁支不会被误计为割键。

取 $Y_r=M_{Q_{6r}}=\sum_{Q_{6r}}\sigma_a$，在其普通 $ff$ 源中数两端间有多少枚位于 $Q_r$ 的必经奇边，记为 $N_r$。定义
$$
 b_r=\frac{E_{ff}N_r}{u_r},\qquad
 p_r=\max_{e\subset Q_{3r}}\frac{\operatorname{Cov}_c(E_e,M_{Q_r}^2)}{u_r^2},
 \qquad E_{uv}=\sigma_u\sigma_v .
$$
在每个大半径有
$$
 0\le b_r\le C,\qquad c/B_r\le p_r\le C(b_r/B_r)^{1/4}.             \tag{3}
$$
对 $Q_r$ 内各个同向的 $e$，将取得 $p_r$ 的键及其磁窗一起平移到 $e$，用 $Y_r$ 包含平移窗。逐端热量非负，故 $\tau_e=\operatorname{Cov}_c(E_e,Y_r^2)/(2F_uF_v)\ge c_0p_r$；可用立方对称选所需方向。此处 $F_u,F_v\asymp u_r$、$V\asymp r^3u_r$，(2) 给 $\sum_{e\subset Q_r}g_e\asymp r^3 b_r$ 及 $b_r\le C$。原首次命中界为 $-\kappa_4(Y_r)\ge c_1\sum F_uF_v^3\tau_e^4/g_e$，对每个固定方向成立。对该方向用 $\sum 1/g_e\ge c_2r^6/\sum g_e$，代入 $-\kappa_4(Y_r)\lesssim d_{6r}^\square(r^3u_r)^2$ 得 (3)。零分母时所配热量为零。下盖沿用原临界深平台。可对每个固定 $r$ 先作自由耗尽。固定 $a,b$ 时，在一条预定有限格路上翻转奇性，把普通偶图与 $ab$ 图双射，权比介于 $t^{m}$ 与 $t^{-m}$，$m$ 是路长、$t=\tanh c$。临界普通偶图包含于各簇几乎必有限的普通 FK；翻转有限条边保持该性质。故判别必经边的根可先截半径再取极限。[同一裸奇分量出现在分母的逐键不等式 (11)](current-encounter.md#从普通-fk-割键到四磁源首次命中) · [原热导下盖 (4)](reflected-source-escape-rate.md)

对一份普通单色无源奇图，记 $C_x$ 为 $x$ 的奇边分量。以 $u$ 为每条正向格键 $e=uv$ 的起站，只按未偏无源律测删去奇分量后的真实磁损，记
$$
 z_r(s)=\frac1{r^3u_r^2}\sum_{e\subset Q_r}E_\varnothing\!
    \left[\mathbf1_{\{e\text{ 奇},\ \operatorname{rad}_u C_u\ge s\}}
             Q_{C_u}(Y_r)\right],\qquad
 \pi(s)=E_\varnothing[\operatorname{Cap}_{G_c}(C_0)\,;\,
                 \operatorname{rad}_0 C_0\ge s].
$$
这里 $Q_A(Y)=G_H(Y,Y)-G_{H-A}(Y,Y)$。
容量为支撑在实际站集上的正概率测度的最小磁自能的倒数。已有 $E_\varnothing\operatorname{Cap}_{G_c}(C_0)<\infty$；$C_0$ 包含于普通双无源根，故几乎必有限。任取固定 $0<\gamma<1/3$，令 $\epsilon=p_{Cr}$，$C$ 为足够大的固定整数。则
$$
 b_r\le C_\gamma\{\epsilon^{\,1/3-\gamma-o(1)}
                 +z_r(\epsilon^{-\gamma})\},\qquad z_r(s)\le C\pi(s),\qquad b_r\longrightarrow0 .
 \tag{4}
$$
这里的尾属于一份无外标、无真空补色的普通图。为证，$t=\tanh c$，奇边开率的两种源之差由高温配分微分准确给出
$$
 P_{ff}(e\text{ 奇})-P_\varnothing(e\text{ 奇})
       =\frac{t}{1-t^2}\frac{\operatorname{Cov}_c(E_e,Y_r^2)}{V}.
$$
在普通偶图的 $e$ 奇事件上，$e$ 属于一条圈，固定其所在分量 $C_u$。把两磁端都放在余图，所计 $ff$ 图中 $e$ 仍为非必经奇边，其总概率恰为 $E_\varnothing[\mathbf1_{\{e\text{ 奇}\}}G_{H-C_u}(Y_r,Y_r)/V]$。减去这部分所得上界为
$$
 \frac{P_e}{h_r}\le C\epsilon+
 C E_\varnothing\!\left[\mathbf1_{\{e\text{ 奇}\}}\frac{Q_{C_u}(Y_r)}{u_r^2}\right].
$$
确定孔的投影上盖给 $Q_A(Y_r)/u_r^2\le C\operatorname{Cap}_{G_c}(A)$。可用一枚稍大的平滑正平台盖住指示窗；参照格 Green 与 $G_c$ 对所有格距逐项可比，故两种正容量可比。当 $\operatorname{rad}C_u\ge s$ 时保留 $e$ 奇的指示及 $Q_{C_u}$，在全部原键平均后恰是 $z_r(s)$，由容量上盖即得 $z_r(s)\le C\pi(s)$。在半径小于 $s$ 时，将 $C_u$ 与双无源整根 $K_u$ 耦合成子集。对 $Y_r$ 删去 $Q_T(u)$ 内的源，再恢复，正的差额被 $K_u$ 的对应差额逐磁端上盖。其均值至多 $C u_{2T}/u_r$ 个 $u_r^2$ 单位。对小根外源用独立普通 FK 探查，$|C_u|\le c/b_+(T/4)$ 时每根支出 $C\epsilon |C_u|u_{3T}$；其余小根由 $|K_u\cap Q_s(u)|$ 的二矩支出。故小根总费至多
$$
 C\{u_{2T}/u_r+\epsilon B_su_{3T}+b_+(\lfloor T/4\rfloor)U_s\},
 \qquad U_s=\sum_{v,w\in Q_s}G_c(0,v)G_c(v,w)G_c(w,0).
$$
正边界一臂 $b_+(T/4)\le T^{-3/4+o(1)}$、$U_s\le s^{3/2+o(1)}$。取 $s=\lceil\epsilon^{-\gamma}\rceil$、$T=\lceil\epsilon^{-4/9}s^{2/3}\rceil$ 得 (4)。$C$ 可预定，使查键区的导数由同一 $p_{Cr}$ 支付。全体 $e$ 的这份上盖一致，求和后回到 $b_r$。[普通单色容量 (6)](neutral-current-sprinkling-range.md) · [任意格孔的方差投影 (8)](boundary-magnetic-transport.md#全格任意真孔的容量与实际远窗损失) · [同一普通 FK 探查及一二访 (10)–(11)](vacuum-root-boundary-response.md#对普通根先平均查键费再恢复孔内的磁端)

置 $L=\log(2+R)$、$l=\log(2+L)$，以 $\bar b_R$ 记 $[c_1R/L^K,C_1R]$ 内 $b_r$ 的上确界，$K,C_1$ 取原热核查端所需的固定常数。由逐端反射平滑及各半径的 Gram 三角界，原相邻热源的远端分离上盖变为 $\eta_R\le C l^8(\bar b_R/B_R)^{1/4}$。确实每个同尺度步只用 (3) 的 $p_r$ 并付 $[\log(2+1/p_r)]^6=O(l^6)$，链长 $O(l)$。原厚壳判据为 $1\le C\Xi(1+J_R\sqrt{\eta_R})^3(1+J_R\eta_R)^3$，其中 $\Xi\le Cl/L$。若两个括号的增长项皆大于一，代入给 $1\le C l^{37}L^{(78\alpha-17)/8}\bar b_R^{9/8}$；若仅第一项大于一，给 $1\le C l^{13}L^{(42\alpha-11)/8}\bar b_R^{3/8}$。两者都有界会使右端趋零。于是
$$
 \begin{split}
 &\alpha=17/78 \quad\Longrightarrow\quad
                       \bar b_R\gtrsim l^{-296/9}\quad(R\text{ 充分大}),\\
 &\bar b_R=O(L^{-\sigma})\text{ 沿一列},\quad0\le\sigma\le1
              \quad\Longrightarrow\quad \alpha\ge(17+9\sigma)/78 .
 \end{split}                                                           \tag{5}
$$
在端值，以任一固定 $\gamma<1/3$ 定真半径 $s_r=p_{Cr}^{-\gamma}$。式 (4) 首项在整段查端窗比 $l^{-296/9}$ 小，故 (5) 的同一窗还强制 $\sup_r z_r(s_r)\gtrsim l^{-296/9}$。这项只数真正的大奇边分量对独立宏观磁窗所造成的删损。若其上盖在某固定 $\kappa>0$ 下满足 $z_r(p_{Cr}^{-\gamma})\le C(p_{Cr}^{-\gamma})^{-\kappa}$ 于所有大 $r$，其中 $\gamma=1/[3(1+\kappa)]$，令 $\theta=\kappa/[3(1+\kappa)]$。于是 $b_r\le Cp_{Cr}^{\,\theta-o(1)}$。在 (3) 以固定倍径迭代，若 $p_r\le B_r^{-\lambda+o(1)}$，下一步为 $\lambda'=(1+\theta\lambda)/4$。先作任意固定轮数、再趋于无穷，得到 $p_r\le B_r^{-1/(4-\theta)+o(1)}$，而 (5) 前的厚壳式强制
$$
                       \alpha\ge\frac{17-2\theta}{78-24\theta}.
\tag{6}
$$
只有外括号增长时的门槛 $(11-2\theta)/(42-12\theta)$ 更高。条件 (6) 读取实际删域二点；只估普通根有哪些站则遇到如下障碍。[原热核的六维平滑及跨半径传递 (5)–(6)](reflected-source-escape-rate.md) · [同一份余图中的厚壳判据 (1)、(7)](ordered-magnetic-shell-passage.md)

事实上，(1) 下无源奇簇的容量尾自身已有全尾下盖
$$
                  \pi(s)\gtrsim [\log(2+s)]^{-14\alpha-8}.           \tag{6a}
$$
取 $A_s=Q_{2s}\setminus Q_s$、$N_s=|C_0\cap A_s|$。一对固定键同属一条简单奇圈的概率至少为 $c^2$ 乘该两键的热协方差。由实际全角下盖及轴向热量 $C_{\rm b}(n)\gtrsim n^{-3}(\log n)^{-5\alpha-4}(d_{Cn}^\square)^{-1/2}$，得到 $EN_s\gtrsim(\log s)^{-5\alpha-7/2}$。另一方面，单色奇簇的二访由双无源三访 $2G_c(0,z)G_c(z,w)G_c(w,0)$ 上盖，故
$$
 E\sum_{z,w\in C_0\cap A_s}G_c(z,w)
         \lesssim s^3q(s)^2 B_{4s}\lesssim(\log s)^{4\alpha+1}.
$$
对 $C_0\cap A_s$ 取匀荷后在普通样本中作 Cauchy–Schwarz，即得 (6a)。因此用 $\pi(s)$ 代掉 $z_r(s)$ 会使 (6) 要求的正幂尾在该两点支上本来就不能实现。在 $\alpha=17/78$，$14\alpha+8<296/9$，容量上盖也不够检验 (5) 的端值。本路线留下的可区分量是同一批大奇根删后**实际**磁损占容量预算的份额。[同一简单奇圈与指定的两枚真实键 (3a)](parallel-line-current.md) · [全部键向的原热比较 (1)](thermal-angular-supply.md) · [轴向热量与原四阶 (11)](critical-energy-correlation.md)

## 对任意弱化子图作一份带能量的壳估计

令 $H$ 为任意零场子图，所有真实键强在 $[0,c]$。测量的第一枚键 $e$ 满足 $J_e\ge c_0>0$。两组所测键位于法向跨度 $O(n)$ 的一条或有界多条带内，横截面先取边长 $L_0\gg n$ 的自由方形，面积 $A_0$。令 $\mathcal C_s$ 为两键格距在 $[s,2s)$ 的协方差之和除以 $A_0$，取二幂 $s$，相交与同键并入底壳。对非负的这些和有
$$
 \mathcal C_s\ \le\ Cn J_s
         \min\{B_s^{-1/4},\,1,\,n/s\}.                              \tag{7}
$$
它一致于工作图其余处的删键及弱化。若 $W$ 是带上所选键能之和，则
$$
 \frac{\operatorname{Var}_H W}{A_0}\lesssim n B_n^{3/4},\qquad
 \frac{\operatorname{Cov}_H(W,W')}{A_0}
       \lesssim n J_n B_n^{-1/4}\log(2+B_n)                          \tag{8}
$$
在两带格距至少 $c_1 n$、合并后的法向跨度 $O(n)$ 时用第二式。各固定壳的估计可在横向耗尽后取用，常数与 $L_0$ 无关。

把第一键按边长 $s$ 的立方分组。对一个立方内的每枚 $e=uv$，第二键 $ij$ 的两端均在一枚固定倍扩大立方内，并限于实际报告的带。以 $Y$ 表这一扩大立方与含全部所测层的带相交所得的站和，多留一层缓冲。写 $\rho_i=[G_H(u,i)+G_H(v,i)]/2$、$\rho_Y=\sum_Y\rho_i$。热核的真实 Gram 表示为 $H_e(i,j)=\operatorname{Cov}_H(E_e,\sigma_i\sigma_j)=\rho_i\rho_j\|v_i-v_j\|^2$。以 $\rho_i/\rho_Y$ 对这些向量取均值 $m$，则
$$
 \sum_{\substack{ij\text{ 第二键}\\d(e,ij)\asymp s}} H_e(i,j)
 \le C q(\lfloor c_2 s\rfloor)\sum_{i\in Y}\rho_i\|v_i-m\|^2
 = C' q(\lfloor c_2s\rfloor)\frac{H_e(Y,Y)}{\rho_Y}.                \tag{9}
$$
这是因为每个远端腿 $\rho_i$ 都由临界轴核及 MMS 上盖，且每站仅邻接有限枚键。$\rho_Y=0$ 时该壳无贡献。按固定方向应用 (2) 所引原首次命中界的较弱一侧 $g_e\le1$，得立方内 $\sum_e[H_e(Y,Y)/\rho_Y]^4\le C[-\kappa_{4,H}(Y)]$；分母比较只用 $F_u^3F_v\le(2\rho_Y)^4$。令 $\vartheta=\min(1,n/s)$。由零场负四阶逐键单调及同号性，在齐次临界一枚 $Cs$ 立方中铺入至少 $c/\vartheta$ 个法向互不相交的 $Y$ 平移，得到
$$
 -\kappa_{4,H}(Y)\le C\vartheta\,d_{Cs}^{\square}(s^3u_s)^2 .
$$
第一键个数 $O(s^3\vartheta)$。Hölder 合计 (9)，每胞支出至多 $C\vartheta s^3 J_s^{3/4}(d_{Cs}^{\square})^{1/4}$。每面积有 $O(s^{-2}\max(1,n/s))$ 枚第一胞，得到 (7) 中 $CnJ_s B_s^{-1/4}$。有限截面中有贡献的 $s\lesssim L_0$，相同计数适用。直接用两条交叉磁腿与每枚第一键可用的第二键数 $O(s^3\vartheta)$，另得 $CnJ_s\vartheta$。把两界取小即证 (7)。[任意零场铁磁图的热核距离 (4)](critical-energy-correlation.md) · [同图的逐键首碰 (11)](current-encounter.md#从普通-fk-割键到四磁源首次命中) · [负四阶增键单调及原作者订正](https://arxiv.org/abs/2611.09151)

当 $s\le n$，$B_{2s}-B_s\asymp J_s$，壳费之和至多 $C n B_n^{3/4}$。当 $n\lesssim s\le n B_n^{1/4}$，$J_s\asymp J_n$、$B_s\asymp B_n$，每壳付相同上盖，共 $O(\log(2+B_n))$ 壳。更远用 $n/s$ 及几何求和，包括任意大的横向距离。即得 (8)。在原齐次临界图还可对单枚第一键在 (9) 直接用 (3)，此时整壳费至多 $C nJ_s (b_{Cs}/B_s)^{1/4}$；非均匀弱化图的 (7) 使用同一图的首次命中，未将齐次 $b_s$ 搬入余图。

另取齐次无序侧 $c/2\le\beta<c$，$a=\lceil\xi_\beta\rceil$ 是轴向指数长。轴向正转移的谱底给 $q_\beta(\lfloor c_2s\rfloor)\le Cq_c(\lfloor c_3s\rfloor)e^{-s/(Ca)}$。在 (9) 使用这一真实远磁腿，将所有键在三维大盒求和并除体积，每壳至多 $C e^{-s/(Ca)}J_sB_s^{-1/4}$。因此实际单键能 $e(\beta)=G_\beta(0,e_1)$ 的热斜率满足
$$
 e'(\beta)\lesssim B_a^{3/4},\qquad
 e(c)-e(c-t)\lesssim_\alpha
             t[\log(2/t)]^{3(2\alpha+1)/4}\quad(t\downarrow0).       \tag{10}
$$
此处先固定无序温度耗尽全格，对所有三个真实键向求和。边际支已有 $\xi_{c-t}\le t^{-2/3-o(1)}$，故积分对数项给出第二式。所有热导均在本温的真实自由态测取。[原平方边际的无序长度](free-wall-energy-spectrum.md#自由膜配分交互的半值温度) · [先前的两侧能量读数](thermal-energy-endpoint.md)

## 两张自由壁之间的真实热振幅

在无限柱中删去 $z=0,1$ 之间的所有法向键为切面 $A$，$B$ 为平移 $n$ 格的同切面；$\Theta z=n+1-z$ 交换这两道切面。令 $X_A=\exp(-c\sum_{e\in A}E_e)$，$\Psi_c(n)$ 为横向自由耗尽后每面积的 $\log[E(X_A\Theta X_A)/(E X_A)^2]$。记 $D_j=e(c)-G_{\{z\ge1\},c}(j e_3, j e_3+e_1)$，这是第 $j$ 层切向单键的自由壁亏损。则对每个大 $n$，
$$
 n^2\Psi_c(n)\ \gtrsim\
   \left[\frac{D_{2n}}{q(2n)}\right]^2
                   \frac{B_n^{1/4}}{\log(2+B_n)}.                   \tag{11}
$$
取 $W$ 为 $\lceil5n/4\rceil\le z\le\lfloor7n/4\rfloor$ 中所有一个固定切向的键能和。记 $E_A$ 为只删 $A$ 的期望，$\Phi_A(t)=A_0^{-1}\log[E_A e^{-tW}/E e^{-tW}]$。将两个均已按各自全格均值归一的因子 $X_A$ 与 $e^{-tW}$ 分置中镜两侧，反射 Cauchy–Schwarz 给
$$
 \Psi_{c,A_0}(n)\ge2\Phi_A(t)-
       A_0^{-1}\log\frac{E e^{-t(W+\Theta W)}}{(E e^{-tW})^2}.
 \tag{12}
$$
末项是两实带各自弱化 $[0,t]$ 过程中的带间热协方差在 $[0,t]^2$ 的积分。两带相距 $\asymp n$，当 $t\le c/2$ 时 (8) 给 $Ct^2 n J_n B_n^{-1/4}\log(2+B_n)$。$\Phi_A(0)=0$，横向耗尽后 $\Phi_A'(0)=\sum_{5n/4\le j\le7n/4}D_j\gtrsim nD_{2n}$，最后一步用添层单调。

还需从下控制 $\Phi_A(t)$，其二阶导是带方差在切图和全图之差。设只在 $W$ 将每键弱化 $t$，在这两个图上相应两点分别记 $G_{{\rm cut},t},G_{{\rm full},t}$。对 $W$ 内的 $i,j$ 有
$$
 0\le G_{{\rm full},t}(i,j)-G_{{\rm cut},t}(i,j)
       \le C\,[q(n)+tJ_n] .                                        \tag{13}
$$
为证，再弱化 $W$ 关于实际站镜 $z=0$ 的像带，剂量仍是 $t$。所得对称全图给定第零层后两侧条件独立。条件协方差由 DSS 上盖于自由半格核，其右半图恰含原弱带；两条件磁化的乘积平均准确是该对称全图的 $G(i,\theta_0 j)\le Cq(n)$。接回负半空间像带时，对每个像键的真热导用两条交叉腿上盖。由 (1) 按横向壳求和，$\sum_{z\in\mathbb Z^2}G_c((z,m))^2\le C n^{-1}\Lambda_n^2$ 对 $m\asymp n$ 成立，横向 Cauchy–Schwarz、再对 $O(n)$ 个像层求和给 $C tJ_n$。此处的站镜 $\theta_0$ 与 (12) 的中镜各有自己的作用。

对带中相距 $\asymp s$ 的两键，热协方差等于两个交叉磁腿积之和减去负四阶。删面使负四阶减小，故全图减切图的热协方差至多为两项磁腿积之差。用 (13) 于差腿，用 $Cq(\lfloor c_2s\rfloor)$ 于余腿。设 $P=B_n^{-1/4}$、$K_t=1+t u_n$、$s_0=\lfloor n(P/K_t)^{2/3}\rfloor$。当 $0\le t\le C B_n^{1/4}/u_n$，$s_0$ 至少是 $n$ 除以一个固定对数幂；$s\le s_0$ 的全部壳按每面积计至多
$$
 C n q(n)K_t u_{C s_0}\le C'n J_n P.
$$
在 $s_0<s\le nB_n^{1/4}$ 的 $O(\log(2+B_n))$ 个二幂壳直接舍去切图非负热协方差，按 (7) 全图每壳至多 $C nJ_nP$。超过上述截距再用 $n/s$ 求和。于是整个实际温段的 $\Phi_A''(t)\ge-C nJ_nP\log(2+B_n)$，常数一致于横向截面。积分、取横向极限及使用 (12) 得
$$
 \Psi_c(n)\ge c_4tnD_{2n}-C_4t^2 nJ_nP\log(2+B_n).
$$
取 $t=c_5D_{2n}/[J_n P\log(2+B_n)]$，$c_5$ 固定足够小。因 $D_{2n}\le Cq(n)$、$q(n)u_n\asymp J_n$，此剂量在所证温段且趋零。利用 $n^3q(2n)^2\asymp J_n$ 即得 (11)。[原膜的自由切面配分及中镜 (7)–(9)](free-wall-energy-spectrum.md#两张自由壁的实际配分与相邻厚度之差) · [负四阶单调对删域热协方差差的确切方向](thermal-root-information.md) · [任意有号壁条件的两点比较](https://arxiv.org/abs/2107.09243)

例如，若在同一列宽度读到 $D_{2n}\gtrsim n^{-3/2}(\log n)^\delta$ 及 $n^2\Psi_c(n)\lesssim(\log n)^\omega$，则 (11) 强制
$$
                       \alpha\ge (8\delta-4\omega+1)/6 .              \tag{14}
$$
取 $\delta=-1/4,\ \omega=-1$，原单壁能量与双壁配分的这两项上、下盖若在一列同时成立，便排除 $17/78\le\alpha<1/2$。若只测双壁，已有 $\sum_n n^{1/2}(\log n)^{3\alpha+1}(1+\log\log n)D_n=\infty$。用单调性及 (11) 上盖 $D_n$，可得仅需逐厚度取数的临界检验：若 $n^2\Psi_c(n)\lesssim(\log n)^{-b}$ 在所有充分大 $n$ 成立，必有 $b\le(30\alpha+15)/4$。四维真实临界的同一单壁能量求和对任意固定对数权均收敛。式 (3)、(4)、(7)、(10)、(11) 只假定 (1)；当前没有推出 (14) 两项读数的上述示例振幅，实际大奇根删损的速率亦仍待确定。[单壁能量的加权发散与四维对照 (6a)](free-wall-energy-spectrum.md)

## 强钟余项对同一枚必经键的要求

用[实际回收两近端后的强钟比较 (5)–(6)](magnetic-exit-scale-balance.md#实际首出地址和所需四阶)替换 (5) 中较早的首出上盖。保留 $\bar b_R$ 为同一 $[cR/L^K,CR]$ 上的必经键份额上确界，$L=\log(2+R)$、$l=\log(2+L)$。对所有大 $R$，在非平凡的两项都大于一时，至少有
$$
 1\le C l^{1484}J_R^{195}d_R^{89}\bar b_R^{45}
   \qquad\text{或}\qquad
 1\le C l^{164}J_R^{19}d_R^9\bar b_R^5.                              \tag{15}
$$
事实上 $\eta_R\le C l^8(d_R\bar b_R/J_R)^{1/4}$。在该强钟式中把 $A,I_0$ 的增长项分别以上盖 $Cl^4J_R^{7/8}(d_R\bar b_R)^{1/8}$、$Cl^8J_R^{3/4}(d_R\bar b_R)^{1/4}$ 代入，平方跳 $X\le Cl d_R$。两种支付分别取 $44$ 次方与四次方即得 (15)。若只有 $A$ 的增长项大于一，则用 $X A^{30/11}\gtrsim1$，给 $1\le C l^{524}J_R^{105}d_R^{59}\bar b_R^{15}$；两者皆有界与 $X\to0$ 不容。即使 $I_0$ 所用的上界较大，也可用实际的 $I_0\le C A$ 处理 $A$ 有界的情况。

原包络下 $d_R\asymp 1/L$。因此若沿一列窗有 $\bar b_R=O(L^{-\sigma})$、$0\le\sigma\le1$，便须
$$
 \alpha\ge\frac{89+45\sigma}{390}.
 \qquad
 \alpha=\frac{89}{390}\ \Longrightarrow\
                 \bar b_R\ge c l^{-1484/45}\quad\text{于每个大 }R.     \tag{16}
$$
(15) 第二种所需的 $\alpha\ge(9+5\sigma)/38$ 更大，只有 $A$ 增长时所需的 $(59+15\sigma)/210$ 对此整个 $\sigma$ 区间也更大。在端值 $89/390$ 这两种选择均与对数幂冲突，故剩 (15) 首项。这给同温裸源一个比 $b_R\to0$ 更精确的检验。独立证 $\bar b_R=O(1/\log R)$ 的一列便可排除全部 $\alpha<67/195$。目前已经证明的是 (3)–(4)；这样的衰减速率尚未取得。

无序实温的单键信息也可直接与临界磁化减半的热量相接。置 $v=\chi(c-t)$，用 $u_R\asymp A v$ 定 $R$，$A$ 取充分大固定常数，$a_\pm(t)=\pm(e_{c\pm t}-e_c)/t$。对数幂支的 $B_R\asymp[\log(1/t)]^{2\alpha+1}$。式 (10) 给 $a_-(t)\le C B_R^{3/4}$，而[临界场压强的两温比较 (1)](thermal-magnetic-block-cost.md#等号处的零场热力学检验)及 $d_R\asymp J_R/B_R$ 要求 $(a_-+a_+)(t v)^2\ge cB_R$。故在 $a_+/a_-$ 有界的任一列，必须 $t v\gtrsim B_R^{1/8}$；若 $t v=o(B_R^{1/8})$，同一温列的 $a_+/a_-\gtrsim B_R^{1/4}/(t v)^2\to\infty$。这项二择保留一枚格键及一对实际温度。
