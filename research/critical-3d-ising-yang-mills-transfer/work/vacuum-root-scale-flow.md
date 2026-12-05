# 一枚磁损选根与远处两枚普通无源分量的配分交互

三维最近邻精确临界零场无限自由态。取一对关于格点平面 $\Pi$ 镜像的立方 $P,P'=\theta P$，边长为 $R$ 的固定正倍数，彼此和各自到平面的距离均为 $\asymp R$。$X,Y$ 分别是两盒自旋的均匀平均，$U=G(X,Y)$，$h_R=u_R/R^3$，$q(n)=G(0,ne_1)$。$d_{CR}$ 用包住两盒的固定倍宽临界磁窗测量。在 $P,P'$ 中独立匀选 $x,y$。在两份**独立**的普通双无源报告中，各抽其起点的完整分量 $K,L$。取 $1\le r\le c_0R$，$c_0$ 足够小，使 $x+Q_r$ 与 $y+Q_r$ 处处无相邻键且各在自己的半空间。

令 $A_r(K)=\mathbf1_{\{\operatorname{rad}_xK\le r\}}$，$A_r(L)$ 用 $y$ 定义。$Z$ 采用每站归一的自旋先验。只对满足两个半径截断的报告计算下式，两站集自动不交。
$$
 \Theta(K,L)=\frac{Z_H Z_{H-K-L}}{Z_{H-K}Z_{H-L}},\qquad
 \Phi_r=E_{\rm ind}\,[A_r(K)A_r(L)(\Theta(K,L)^2-1)] .
$$
四个配分之比可先在有限宿主量取，再自由耗尽。$\log\Theta\ge0$ 由 GKS 的双键热积分得到。这些普通簇先以原概率抽取，不按站数或磁损加权。[磁损选根与非高斯的原半径判据 (1)–(6)](critical-vacuum-root-radius.md)

## 同一镜面的两份独立磁源

对全部这样的 $R,r$ 有
$$
 d_{CR}\ \ge\ \frac{U^4}{C h_R^3 q(\lfloor c r\rfloor)}
                   \left(1-\frac{\sqrt{\Phi_r}}{U}\right)_+^2 .      \tag{1}
$$
特别在 $U\ge\kappa h_R$ 的半径，只须在同一列的 $r=\lfloor\epsilon R\rfloor$ 得到 $\Phi_r\le(1-\delta)U^2$，其中 $\epsilon,\delta>0$ 固定，就有原磁场非高斯子列。这个振幅允许普通两孔有与二点平方同阶的相互作用。在 $q(s)\asymp s^{-3/2}(\log(2+s))^\alpha$、$\alpha\ge0$ 的分支，若所有子列高斯，取 $r=\lceil A R d_{CR}^{2/3}\rceil$，则
$$
                 \frac{\Phi_r}{U^2}\ge (1-C_\kappa A^{-3/4})_+^2 .   \tag{2}
$$
先定大常数 $A$ 即可保住任意预定的固定份额。这是在两枚直径限制均为 $o(R)$ 的普通根上得到的压强。

为证，先在镜面对称的有限自由盒计算。两份无源流用同一编号 $1,2$。令 $\mathcal A$ 是这**同一张双无源图**在 $P$ 内对 $A_r(C_x)$ 的地址平均。它是负半侧键的函数。对于两份确定不交的小分量记录，其同图概率等于两图独立概率乘 $\Theta(K,L)^2$。因为冻结两色的内部记录和全部零出边以后，剩余的正权恰是双真空配分。这给
$$
             \operatorname{Cov}_{00}(\mathcal A,\theta\mathcal A)=\Phi_r.    \tag{3}
$$
记 $Q_K(Y)=G_H(Y,Y)-G_{H-K}(Y,Y)$ 和 $F_x=G(x,Y)$。给其中一色在 $P'$ 插入 $Y$ 的两枚磁端，端点按 $f_zf_wG(z,w)/G(Y,Y)$ 加权，$f_z=\mathbf1_{P'}(z)/|P'|$。若 $A_r(K)=1$，该分量在插源后仍无源，其同一记录的概率乘 $G_{H-K}(Y,Y)/G(Y,Y)$。所以普通律减插源律的 $\mathcal A$ 均值，乘 $G(Y,Y)$，恰是 $M_r=E_{x,00}A_r(K)Q_K(Y)$。

在平面上把每枚面内键拆成两条各占原强度一半的平行键，各归一侧。给两色在 $\Pi$ 的半侧源奇性 $\eta_1,\eta_2$ 后，两侧独立且为镜像的条件律。记 $a=E(\mathcal A\mid\eta_1,\eta_2)$，则 (3) 为 $\operatorname{Var}a$。令 $b_i(\eta_i)$ 是右半侧第 $i$ 色插入 $Y^2$ 后对插入前的配分比，包含原两窗站权，重合端亦按通常对称差处理。连通有限半盒允许所有偶数个平面奇端。两侧接回给
$$
 E b_i=G(Y,Y),\quad
 \operatorname{Var}b_i=\operatorname{Cov}(Y^2,(\theta Y)^2),
 \quad \operatorname{Cov}(a,b_i)=-M_r .
$$
两色独立，中心化的 $b_1,b_2$ 正交。向两者同时投影给出准确因子二：
$$
   2M_r^2\le \Phi_r\,\operatorname{Cov}(Y^2,(\theta Y)^2)
                       \le 2\Phi_r U^2 .                              \tag{4}
$$
方差为零时第一式由协方差也为零取得。末式为 Lebowitz 四点界；$X=\theta Y$。若只给一色插端，(1) 的可支付振幅会少一半。

两色的联合插源还能直接读取同一枚小根的平方损失。记 $B=\operatorname{Cov}(Y^2,(\theta Y)^2)$、$S_r=E_{x,00}A_r(K)Q_K(Y)^2$。两色同时在右半侧插入 $Y^2$ 时，每项小根记录的未归一权乘 $G_{H-K}(Y,Y)^2$。将两种单插和不插的值一同扣除，有 $E[a(b_1-G(Y,Y))(b_2-G(Y,Y))]=S_r$。两个中心似然的乘积与它们各自都正交，其范数平方为 $B^2$，故在 $B>0$ 时
$$
              \Phi_r\ge \frac{2M_r^2}{B}+\frac{S_r^2}{B^2}.          \tag{4a}
$$
把第一色改用右侧另一枚实际非负源 $Z$，中心似然乘积便准确给 $E_{x,00}A_r(K)Q_K(Z)Q_K(Y)$，范数平方是 $\operatorname{Cov}(Z^2,(\theta Z)^2)B$。这提供了两窗在同一枚普通根上平方取权的独立通道。若想仅用这一项把平方损失转成偏置根的正概率，仍须控制 $Q_K(Y)$ 的上尾；(4a) 本身只给受限二矩。

整个根平均 $E_{x,00}Q_K(Y)=E_x F_x^2\ge U^2$。原来按磁损选根的四阶恒等式给 $E_{00}Q_K(Y)^2\le (2/3) F_x[-\kappa_4(\sigma_x,Y,Y,Y)]$。$F_x\lesssim h_R$，后一磁量对 $x$ 平均至多 $C d_{CR}h_R^2$，由正平台和原负四槽同号得到。普通根的六镜面上盖为 $Cq(\lfloor cr\rfloor)$。因此
$$
              0\le E_xF_x^2-M_r\le C\sqrt{d_{CR}h_R^3 q(\lfloor cr\rfloor)} .
$$
和 (4) 合并即为 (1)。正对数幂下 $q(cr)/h_R\le C(R/r)^{3/2}$，得 (2)。固定 $R,r$ 后先自由耗尽即可，所有被选小根的图记录都在有限盒内。式 (3) 也让 $\Phi_r$ 有有界几何观测的热力学极限。[普通根的平方损及六面界 (2)–(3)](critical-vacuum-root-radius.md)

同一个 $\mathcal A$ 还能与各子胞的磁源比较。取 $P$ 的一个固定有限划分 $P_j$，$\pi_j=|P_j|/|P|$，$X_j$ 为子胞自旋平均，$Y_j=\theta X_j$。给各色插入正组合 $\sum_j\pi_jY_j^2$，半面方差至多 $2S$，其中 $S=\sum_{i,j}\pi_i\pi_j G(X_i,Y_j)^2$。另一方面 $E_x\sum_j\pi_jG(x,Y_j)^2\ge S$。每个子胞的长根损失单独由上段吸收，常数可依这一预定划分。若全高斯且 $r=\epsilon R$，在保腿列有 $\Phi_r\ge S-o(h_R^2)$。可先固定任意精细的划分取极限；这里没有将格点上恒等于一的 $\sigma_z^2$ 换成连续磁场平方。

格点梯度允许从固定划分收回整个同簇振幅。对 $n=|z_i|\ge2$，
$$
    |G(z+e_i)-G(z)|\le C n^{-1}q(\lfloor n/3\rfloor)
$$
（改变正负方向只移一格）。在第 $i$ 轴的正转移表示中，将一格差写为 $T^{n-1}(1-T)$，横向平移是与 $T$ 对易的酉算子；用 $\lambda^{n-1}(1-\lambda)\le Cn^{-1}\lambda^{\lfloor n/3\rfloor}$ 和 Cauchy 即得。在 $|z_i|\ge\delta R$ 的区域它至多 $C_\delta h_R/R$。对 $x,y$ 的独立均匀地址计数时，任一 $|x_i-y_i|\le 2\delta R$ 的份额为 $O(\delta)$，所有 $G(x,y)\le C h_R$。因而每边划成边长 $\zeta R$ 的小立方，$S$ 与 $E_{x,y}G(x,y)^2$ 的差至多 $(C\delta+C_\delta\zeta^2)h_R^2$，$\zeta$ 先取小于固定倍 $\delta$。先固定划分送 $R\to\infty$，再依次送 $\zeta,\delta$ 到零，得到全高斯的必要条件
$$
       \Phi_{\epsilon R}\ge E_{x,y}G(x,y)^2-o(h_R^2).                 \tag{4b}
$$
前一步可用 $\Phi_r\ge S-2(E_x\sum_j\pi_jG(x,Y_j)^2-E_{x,00}A_r(K)\sum_j\pi_j Q_K(Y_j))$，由此也包括 $S$ 很小的半径。[轴向转移梯度及 MMS 夹逼](https://arxiv.org/html/2404.05700v2#S1.SS2)

令 $p_r=P_{00}(\operatorname{rad}_0C_0>r)$。在**同一份**原双无源图上，(3) 等于两锚的根均伸出各自 $r$ 盒的概率减 $p_r^2$。其中若两锚同簇，因相距大于 $2r$，它们必都伸出。此扇区的平均权正是 (4b) 右端的 $E_{x,y}G(x,y)^2$。所以
$$
 P_{x,y,00}\!\left(
  C_x\ne C_y,\ \operatorname{rad}_xC_x>r,\ \operatorname{rad}_yC_y>r
                  \right)\ge p_r^2-o(h_R^2),\qquad r=\lfloor\epsilon R\rfloor . \tag{4c}
$$
在 $q(C_0R)\gtrsim h_R$ 的纪录，普通根臂的二矩下盖给 $p_r\asymp_\epsilon h_R$，故**已经去掉所有同簇报告的概率**仍须达到两份独立长臂概率乘积的 $1-o(1)$ 倍。沿一列若两枚实际不同长簇只达到该乘积的 $1-\delta$ 倍，便可闭合。这里只观察有限两锚与两处实际到达；可由同图域中的四个概率直接读出。这个结论没有假设双无源支撑具有 FKG 或 BK 性质。

## 将另一窗的两个磁端合在一枚实际近邻键上

先固定小根 $K$，令 $H_s$ 只将它的出边耦合改为 $s\beta_c$，其余包括内部键仍为原强度。对 $e=ij\in\partial_E K$，写 $\nu_{y;i,j}^{H_s}$ 为该图中 $y$ 的普通双无源根 $L$ 按 $G_{H_s}(i,j)-G_{H_s-L}(i,j)$ 取权后的律。归一为 $G_{H_s}(i,y)G_{H_s}(j,y)$；该积为零时把整个被积项置零。于是有
$$
 \Phi_r=2\beta_c E_{x,y,00}\!\left[
   A_r(K)\sum_{e=ij\in\partial_EK}\int_0^1
   G_{H_s}(i,y)G_{H_s}(j,y)\,
            \nu_{y;i,j}^{H_s}(\operatorname{rad}_y L\le r)\,ds\right]
       \le C h_R^2 B_{Cr}.                                           \tag{5}
$$
确实，由 (3) 先揭 $K$，括号外的第二枚小根概率差就是 $P_{00,H-K}(A_r(L))-P_{00,H}(A_r(L))$。对每个距 $K$ 宏远的小 $L$ 记录，升温时其内部两色权不变，负导数等于它当时的普通概率乘 $2\beta_c\sum_{e\in\partial_EK}[G_{H_s}(i,j)-G_{H_s-L}(i,j)]$。在当时图上对 $L$ 求和即得等式。远磁腿分别至多 $C h_R$，而 $E_{00}A_r(K)|\partial_EK|\le 6\sum_{Q_r}G^2$，得到右界。因而在 (2) 的同一尺度，按实际出边、剂量及两磁腿组成的总权归一后，单键远端的剩余概率至少 $c_\kappa/B_{Cr}$。只有第一枚普通根的出边被改温；无需将第二枚根误当成齐次图取样。

也能排除只有一边长大的热报告。$\Phi_{t,r}$ 表 (3) 的左测试限制到 $t\le r$，右测试仍用 $r$。反射正性给 $\Phi_{t,r}^2\le\Phi_{t,t}\Phi_{r,r}$，其中 $\Phi_{r,r}=\Phi_r$。按两孔非负交互 $\Theta^2-1$ 取权后，至少一边半径不超过 $t$ 的概率至多 $2\sqrt{\Phi_{t,t}/\Phi_r}$。对确定小孔，GKS 的双热积分使其交互至多为两枚覆盖立方的交互。这两立方各只切 $O(t^2)$ 枚出边，内部配分在比值内消去。记 $\tau_R$ 为相应两区原邻键能协方差的最大值。逐对热导的分子是两色非负分离记录的和，双切口上的减键只减小未归一分子，配分平方比至多 $e^{Ct^2}$。所以立方的 $\log\Theta\le C t^4 e^{Ct^2}\tau_R$。两固定近邻根的 IIC 有有限接通见证，故在分离保腿列 $\tau_R/h_R^2\to0$。若 $\Phi_r\ge c h_R^2$，按这次普通两孔交互取权，两边的半径均以趋一概率大于 $c_1\sqrt{\log(h_R^2/\tau_R)}$，$c_1>0$ 取足够小，且将所测 $t$ 截在 $r$ 与小固定倍 $R$ 内。这个联合律与仅按一枚磁损选根的律不同。[近邻源的有限接通](../../critical-3d-ising-lorentzian/work/current-ergodic-intersection.md#有限远端冷侧及固定磁源) · [确定切口的原热比较](vacuum-root-boundary-response.md)

## 在一份齐次普通奇图上测壳质量

令 $\eta$ 为未改温、无磁源的一份临界电流的奇边图，$w_\eta(z)$ 是原点与 $z$ 在同一奇边分量的概率，容许多个圈在站上接合。记 $W_\eta(R)=\sum_{a_0R\le |z|_\infty\le a_1R}w_\eta(z)$，常数只由两盒和 $c_0$ 的形状决定。逐固定相距宏远的锚以及平均后分别有
$$
 \begin{aligned}
 \Phi_r(x,y)&\le
 2\sum_{u\in x+Q_r,\ v\in y+Q_r}
           G(x,u)^2\,w_\eta(v-u)\,G(y,v)^2,\\
 \Phi_r&\le C\,B_r^2 R^{-3}\, W_\eta(R).                            \tag{6}
 \end{aligned}
$$
先将独立两孔的超额改为**同一张**双无源图中两枚小异簇上 $1-\Theta^{-2}$ 的期望。对确定的 $K,L$，精确奇图删孔比较给 $1-\Theta^{-2}\le 2P_\eta(K\leftrightarrow L)$。给第三张普通 $\eta$ 独立取样，再对它在 $K,L$ 上的两端求和。前两簇仍在同一图；给 $K$ 后第二枚在 $H-K$，故同图异簇的两枚占站率由两个全格 $G^2$ 的积上盖。最后对 $x,y$ 平均，每个真实奇边位移在第二锚求和时至多出现一次，再合计两端的近泡，得到 (6)。[普通高温奇图的删孔比较 (2)](parallel-line-current.md#两处删站对几何奇边的确切费用)

若需在一枚奇分量上去除大量重复站，可给实际 $\eta$ 的每个分量 $M$ 记 $T_x(M)=\sum_{u\in M\cap(x+Q_r)}G(x,u)^2$。在同一个 $\eta$ 报告内先用第二枚根的余域占站率，再用第一枚根的占站率，得 $\Phi_r(x,y)\le 2E_\eta\sum_M\min(1,T_x(M))\min(1,T_y(M))$。这保留了同一枚未加磁源的分量须在两岸各给一次实接触。

由 (1)、(6)，在每个 $U\ge\kappa h_R$ 的全高斯半径，同一批普通奇分量必须满足
$$
                W_\eta(R)\ \ge\ c_\kappa J_R/B_{\epsilon R}^2,
      \qquad J_R=R^3 h_R^2.                                         \tag{7}
$$
这里 $\epsilon>0$ 可任取足够小的固定数，先固定再取大尺度。正对数幂支上，右边为 $c(\log R)^{-2\alpha-2}$。因而只读原点一枚普通奇簇，其各站用 $(\log(2+|z|))^{2\alpha+1}$ 加权的均量必须发散。有限的这个矩已经排除全高斯。仅有普通奇簇的未加权均量有限，仍容许 (7) 的壳下盖。

无需假设磁振幅正则，还有
$$
   \sum_{|z|_\infty\le L} B_{\,1+|z|_\infty}\,w_\eta(z)
                       \ \ge\ c\log B_L-C                            \tag{8}
$$
于全高斯反设的所有充分大 $L$。为说明好半径的选择，令 $R_j=2^j$、$b_j=B_{R_j}$、$a_j=R_j^3 q(R_j)^2$。MMS 的轴向上下夹逼使真实平方泡的每个二幂壳增量在 $c a_{j+k}$ 与 $C a_{j-k}$ 间，$k$ 固定。又
$$
       J_{R_j}\le C\sum_{i\le j+k}2^{-3(j-i)/2}a_i,
$$
由 $u_{R_j}\le C\sum_{i\le j+k}2^{3i}q(2^i)$ 后用带权 Cauchy 即得。剩余分支有 $b_{j+k}/b_j\to1$、$b_j\to\infty$，故至 $N$ 为止 $\sum a_j/b_j\asymp\log b_N$，且 $\sum J_{R_j}/b_j\le C(1+\log b_N)$，固定平移不改这些比较。取 $k_0$ 使 $U\ge q(2^{j+k_0})$，可由两窗所有位移的 $\ell^1$ 距离上盖及 MMS 取得。在 $q(2^{j+k_0})<\kappa h_{R_j}$ 的坏半径，$a_{j+k_0}\le C_{k_0}\kappa^2J_{R_j}$。固定足够小的 $\kappa$，从总的 $\sum a_{j+k_0}/b_j$ 扣去这些坏项，余量仍至少 $c\log b_N-C$。好半径上 $J_{R_j}\ge c a_{j+k_0}$，由立方内的轴向两点下盖。在这些半径对 (7) 两侧乘 $b_j$ 求和，$B_{\epsilon R_j}\asymp b_j$，真实奇图的固定倍壳重叠有界，壳内各 $B_{1+|z|_\infty}\asymp b_j$。最后将外半径固定缩小一个倍率以落入 $Q_L$，慢变给 (8)。

(8) 的检验完全在齐次单色奇图；(5) 的检验在两孔的一次真实热恢复中；(1) 则容许直接对两枚普通零场小分量的配分超额给严格的振幅上盖。现有双无源占站上盖 $w_\eta(z)\le G(0,z)^2$ 对这三个读数均留有余量。本页没有确定原三维奇簇的这个加权矩，也没有从它的幂指数推出非高斯性。
