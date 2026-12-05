# 删去远处小真空簇时，一个有号磁窗的方差增加量

在三维最近邻精确临界无限自由态固定锚 $0$。取边长与 $R$ 可比的立方体窗 $U$，其中每个站到锚的距离均在 $[c_0R,C_0R]$。记 $g_i=G(0,i)$（$i\in U$）、$J_U=\sum_{i\in U}g_i^2$。在 $U$ 预掷独立公平号 $\eta_i$，仅用原两点作一次修正，令
$$
 v_i=\eta_i-g_i\frac{\sum_{j\in U}g_j\eta_j}{J_U}.
$$
另抽普通双无源原点簇 $C$。固定 $0<\rho<c_0$，只在 $\operatorname{rad}_0 C<\rho R$ 时计入删簇后磁窗 $\sum v_i\sigma_i$ 的方差增加量，其余报告记零。将这项**有号差**对真空图平均，记为 $A_R(v)$。掩码在抽根以前确定。

令 $d=d^\square_{C_1R}$ 为覆盖锚及窗的充分大固定倍立方的归一负四阶。若 $q(r)\asymp r^{-3/2}[\log(2+r)]^\alpha$、$\alpha\ge0$，则每个大 $R$ 都有
$$
 E_\eta\left[\left(1-\frac{A_R(v)}{J_U}\right)^2\right]\le C_\rho\sqrt d,
 \qquad
 d\ge c_\rho\left(1-\frac{E_\eta A_R(v)}{J_U}\right)^2 .             \tag{1}
$$
因此，沿一列原尺度独立证明平均增量至多为 $(1-\delta)J_U$（$\delta>0$ 固定），或相对偏差的均方保持正常数，都给原场非高斯子列。这里 $J_U\asymp J_R=u_R^2/R^3$；$\alpha>0$ 时这个绝对增量发散。四维精确临界的同一实验有 $E_\eta A_R(v)^2=O(1)$。证明还给出掩码期望与原磁损根半径之间的准确系数。

## 磁损根与预测值

在任一有限自由宿主上，记 $G_C=G_{H-C}|_{U\times U}$，删站作零延拓。写
$$
 Y=gg^\mathsf T,qquad
 X=E_{00}[\mathbf1_{\{\operatorname{rad} C<\rho R\}}(G_U-G_C)],
 \qquad L=E_{00}[\mathbf1_{\{\operatorname{rad} C\ge\rho R\}}(G_U-G_C)].
$$
双无源删根的一访逐项给 $X+L=Y$。删站的铁磁单调性给逐项 $0\le L_{ij},X_{ij}\le g_i g_j$。所计小根与 $U$ 不交，故 $X_{ii}=0$，$\operatorname{tr}L=J_U$。这些是逐项不等式，允许 $X,L$ 各自有负特征值。[实际删根的一访、平方损与自由耗尽](critical-vacuum-root-radius.md#有限图中的方差损和实际占站)

用非负实窗 $g$ 的删簇方差损取权，记它的长根概率为
$$
 p=\frac{g^\mathsf T Lg}{J_U^2},\qquad
 \|L\|_{\rm HS}^2\le \sum_{ij}g_i g_j L_{ij}=J_U^2 p .               \tag{2}
$$
这里的磁损律只取权一次，原锚到该窗的磁腿为 $G(0,g)=J_U$。令 $P=gg^\mathsf T/J_U$。因 $v=(I-P)\eta$，完整真空平均的有号损 $v^\mathsf TYv$ 逐个掩码恰为零。小根造成的方差增加 $A_R(v)=-v^\mathsf TXv=v^\mathsf TLv$。后一个等号也表明，若把大小两类根都计入，这两个有号响应恰好抵消。对独立公平号用二次型的期望和方差，得
$$
 \frac{E_\eta A_R(v)}{J_U}=1-p,\qquad
 \frac{\operatorname{Var}_\eta A_R(v)}{J_U^2}
 =\frac{2}{J_U^2}\sum_{i\ne j}\left|\big[(I-P)L(I-P)\big]_{ij}\right|^2
 \le 2p .                                                            \tag{3}
$$
首式用 $\operatorname{tr}(PL)=J_U p$。不限制维数或两点幂，(3) 已给 $E_\eta A_R(v)^2\le (1+p^2)J_U^2\le2J_U^2$。

三维上述包络下，$g_i\asymp h_R=u_R/R^3$ 于 $U$，$J_U\asymp R^3h_R^2$。记 $D_0(g^3)=-\kappa_4(\sigma_0,\sum g_i\sigma_i,\sum g_i\sigma_i,\sum g_i\sigma_i)$。固定锚亦有
$$
 D_0(g^3)\le C h_R^3 R^{-3}d(R^3u_R)^2 .
$$
确实将锚与三个端同时平移 $cR^3$ 次，所得各槽均在 $Q_{C_1R}$ 内，正四槽可逐项求和。单根平方损上盖 $E_{00}[(g^\mathsf T(G_U-G_C)g)^2]\le 2J_U D_0(g^3)/3$。又普通真空原点根的六面逃逸率至多 $C_\rho q(c'\rho R)\le C_\rho h_R$。Cauchy–Schwarz 给 $p^2\le C_\rho d$。这与 (3) 证明 (1)，右端涉及的四点始终在未改原态求取。先固定 $R$ 耗尽宿主，根的有限性和有限窗上的有界磁矩允许这些等式传到无限体积。[固定锚的平移估计](incipient-root-scale-transfer.md#在同一普通簇上改变磁窗的尺度) · [负四阶与标度子列](bubble-four-point-bound.md#从原临界格点到场子列)

## 需要多少个负模

以 $X_-$ 记 $X$ 的负谱绝对值。零迹及沿 $g$ 的 Rayleigh 商给第一式。对 $X$ 的负谱空间压缩 $X=Y-L$，在这个空间 $-X\preceq L$，得第二式：
$$
 \operatorname{tr}X_-\ge J_U(1-p),\qquad
 \|X_-\|_{\rm HS}^2\le J_U^2p .                                    \tag{4}
$$
若 $0<p<1$，负谱一阶和的平方除以平方和至少为 $(1-p)^2/p$。在 $d\to0$ 的分支至少需要 $c_\rho d^{-1/2}$ 个有效模式。任意预选一个秩为 $k$ 且像含 $g$ 的正交投影 $P_k$，其正交补上的有号迹为
$$
 -\operatorname{tr}[(I-P_k)X(I-P_k)]
 =J_U-\operatorname{tr}(P_k L)\ge J_U(1-\sqrt{kp}) .                \tag{5}
$$
可把 $U$ 分为 $k$ 个等大立方，各自只扣除 $g$ 在本胞的方向。对 $k\le c_\rho d^{-1/2}$，在这些胞内逐胞平衡的预定测试上，负迹总量仍至少 $J_U/2$。相应胞宽约为 $R d^{1/6}$。若用新的独立站号在每胞作该投影，一份掩码的方差仍至多 $2J_U^2p$。此处估计的矩阵已经对普通小根平均。

沿同时控制小窗缺口的半径，还能缩小测试胞。令各胞边宽为 $l$，$R^{2/3}\le l\le cR$，记 $\Delta$ 为覆盖 $R,l$ 两种窗及其固定倍数的归一四阶上盖。对每胞 $U_j$ 写 $g^{(j)}=g\mathbf1_{U_j}$，$J_j=\|g^{(j)}\|_2^2$，以 $p_j$ 记这一正窗的长根概率。上述分胞投影的期望除以 $J_U$ 恰为 $1-\sum_j J_j p_j/J_U$。有
$$
  \frac1k\sum_j p_j^2
  \le C_\rho\Delta (h_l/h_R)^{3/2} .                                \tag{6}
$$
为核对固定锚与缩窗的费用，先用 $p_j^2\le C_\rho h_R D_0((g^{(j)})^3)/J_j^3$，其中 $J_j\asymp l^3h_R^2$。把所有胞和锚一起平移 $cR^3$ 次。对每个平移，用一批预定的边宽 $Cl$ 的扩大胞 $V_i$ 覆盖移后的各胞，每个扩大胞付有界次。于是 $\sum_j D_0((g^{(j)})^3)\le C h_R^3 R^{-3}\sum_i D(A,V_i,V_i,V_i)$，$A$ 是锚的平移窗，$D=-\kappa_4$，预定扩大胞有 $O(k)$ 个。四槽 Hölder 给每项至多 $C\Delta(R^3u_R)^{1/2}(l^3u_l)^{3/2}$。代入即得 (6)。在对数幂包络下，取 $l\ge C_\rho R\Delta^{4/9}$ 足使该分胞掩码的平均增量至少 $J_U/2$。这是对整批实际小窗的估计。[局部及全窗的四槽估计](critical-short-magnetic-root.md#选择一列半径及真实降温比较)

## 测量的量级

原三维体窗中，单次全窗平衡改动每个公平号的量为 $O_{\mathbb P}(R^{-3/2})$，这个界对全窗站一致。对独立掩码，$E_\eta G_U(v,v)=|U|-\operatorname{tr}(PG_U)$，所减的一项至多是最大行和 $C u_R$。原方差的掩码方差至多 $2\|G_U\|_{\rm HS}^2\le C|U|B_{CR}$，其中 $B_s=\sum_{Q_s}G(0,z)^2$。故原有号磁窗的方差在掩码概率下是 $(1+o(1))|U|$；(1) 读取的增量在量级 $J_R$，相对原方差只有 $h_R^2$ 的量级。若完全取消对站号的修正，因 $\operatorname{tr}X=0$，其删小根增量的掩码期望严格为零。

亦可全程使用未经修正的独立 $\pm1$ 站号。写 $A_R^{\rm iid}(\eta)=-\eta^\mathsf T X\eta$ 为这份实际有号磁窗的删小根增量，$S_R=g^\mathsf T\eta/\sqrt{J_U}$ 在抽根以前已知。由 $Y=gg^\mathsf T$ 及 (2)，
$$
 E_\eta\left[\left(\frac{A_R^{\rm iid}(\eta)}{J_U}-1+S_R^2\right)^2\right]
 =\frac{2}{J_U^2}\sum_{i\ne j}L_{ij}^2\le2p .                       \tag{7}
$$
因为 $A_R^{\rm iid}(\eta)+J_U S_R^2=\eta^\mathsf T L\eta$ 的期望恰为 $J_U$。三维本支上 $\max_i |g_i|/\sqrt{J_U}=O(R^{-3/2})$，故独立号的 $S_R$ 收敛至标准正态 $Z$。全高斯反设要求 $A_R^{\rm iid}(\eta)/J_U\Rightarrow 1-Z^2$。例如只保留预掷号列中 $|S_R|\le1/2$ 的部分，其概率趋于 $\Pr(|Z|\le1/2)>0$；在所保留的号列中，以趋一概率测到至少 $J_U/2$ 的真实方差增加。这个选择只读原两点及预定站号。对 (7) 中已知的 $S_R^2$ 作校准，同样可用均方偏差直接下盖原四点。

只测单格层时必须重算规范。在三维距锚 $\Theta(R)$ 的 $O(R^2)$ 站面片上，$J_U\le C R^2h_R^2=O(J_R/R)$。(3) 使整张片的相同掩码实验均方根也至多为这个量。另一种实测是把互不重用的同层近邻站预先配对，每对用相反的同一枚独立公平号。在仅计小根时，增加量的掩码均值恰为 $2\sum_{ij\ \text{配对}} X_{ij}$，单层合计仍至多 $C R^2h_R^2$。全体积的负谱结论尚未保证由预定近邻配对承担固定份额。

在四维最近邻临界原态，同取远处边长 $\Theta(R)$ 的四维体窗。红外两点上盖 $g_i\le C R^{-2}$ 和 $|U|=O(R^4)$ 给 $J_U\le C$，于是同一掩码、同一原点小根限制的增加量始终二矩有界。这个结论无需判定四维两点的对数振幅。三维由 (1) 得到的发散压力是全高斯反设的必要后果；独立压低小根给出的实际方差增加量，才会把这个差别用于证明。[四维原格两点上盖及已有的对数范围](four-dimensional-detour.md#四维的一枚真实近邻键)
