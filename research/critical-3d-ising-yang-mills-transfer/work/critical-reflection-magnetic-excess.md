# 临界反射中的近邻热响应与磁路站数

三维单位最近邻、零场、精确临界无限自由态。写 $q(j)=G(0,je_1)$、$u_R=\sum_{Q_R}G(0,z)$。Duminil-Copin–Panis 的自由出口先付出正常数，再以两条磁腿的乘积从上估。本页在增回删簇以前读同一镜的两个热响应，并在一条有序奇路逐次首出不同的平移随机域。以下对数支只要求双侧包络
$$
       q(j)\asymp (1+j)^{-3/2}\Lambda_j,\qquad
          \Lambda_j=[\log(2+j)]^\alpha,\qquad \alpha\ge0 .
                                                                    \tag{1}
$$
两次使用真实反射的结论都可先于任何宏观四点假设。与已得中壳薄根下盖接合后，若 $d=d^\square_{C_0R}$ 是原固定倍立方的归一负四阶，则
$$
 d\gtrsim \Lambda_R^{-12}[\log\log(10+R)]^{-9/2}
       \quad\text{于全部大半径},\qquad
 d\log(e/d)\gtrsim \Lambda_R^{-8}[\log\log(10+R)]^{-3}
       \quad\text{于原向后纪录列}.                                    \tag{2}
$$
第二项在 $d\to0$ 的全高斯反设下作这项纪录选择。因 $J_R=u_R^2/R^3\asymp\Lambda_R^2$，(2) 将原全径的 $(1+J_R)^{-15}$ 改进为 $J_R^{-6}$ 除以所列迭代对数，将原纪录的 $(1+J_R)^{-10}$ 改进为 $J_R^{-4}$ 除以迭代对数。第一项在 $\alpha<1/12$、第二项对 $d$ 的隐式下盖在 $\alpha<1/8$ 时，严格提高原反泡下盖的 $(\log R)^{-1}$。这给相应四点衰减速率设限，正的 $\alpha$ 仍容许更慢的衰减。[此前的平方噪声与原出口 (8)](magnetic-shell-noise.md)

## 同一折叠源的删域磁腿

先在关于站镜 $\theta$ 对称的有限自由盒中工作。$a,x,y$ 在开近岸，$e=xy$ 是一枚真键，$c=\theta y$。记 $d_x=G(a,x)-G(a,\theta x)>0$，$d_y$ 同样定义。取一份普通 $ax$ 有源整数，条件于其折叠的源分量避镜，令 $K$ 为这个分量连同其镜像的顶点集，$p_y=P(y\in K)$、$M_y=E G_{H-K}(y,c)$，删站处磁腿补零。对于相应的镜键 $f=(\theta x,\theta y)$，仅在完整原图求热导，有
$$
 \begin{aligned}
   U_e&=\partial_{J_e}G(a,c)-\partial_{J_f}G(a,y),\\
   0&\le U_e-d_x M_y
       = G(x,y)d_y-d_xp_y
       \le G(a,y)G(y,\theta x),\\
   d_x M_y&\le\min\{d_xG(y,c),\,U_e\}
                  \le\partial_{J_e}G(a,c).
 \end{aligned}                                                        \tag{3}
$$
若 $a,x,y$ 重合，后面的壳和先用原裸上界处理这些近项。固定镜位及格端后耗尽自由盒，(3) 仍成立。基本折叠抽样及下盖为 $\beta_c\sum_{x\sim y}d_xM_y\ge c_0$，和取在 $Q_n$、镜面在 $x_1=n$。镜面上的端口按原裸权即可估计。[原折叠源的同一余图，式 (2.18)–(2.28)](https://arxiv.org/html/2404.05700v2#S2.SS2) · [逐站一访和同一删域磁腿 (1)、(4)](../../critical-3d-ising-free-tangent/work/folded-shell-gain.md)

令 $F_1=\langle\sigma_a\sigma_x\sigma_y\sigma_c\rangle$、$F_2=\langle\sigma_a\sigma_{\theta x}\sigma_y\sigma_c\rangle$。将其未归一电流按折叠的 $a$ 根分类；投影后 $a,x$ 必在同一分量。该分量碰镜的两项等重，在 $x$ 到镜面的路上交换近远两份单位即可。若该分量避镜，$F_1$ 的根不能含 $y$，否则其近岸有三枚奇点、远岸一枚，和每岸偶性冲突。圈定这枚根以后，余图的源为 $y,c$，因此这部分正给 $d_x M_y$。$F_2$ 的避镜根则必须含 $y$。在该根内一条 $x$ 到 $y$ 的确定折叠路上逐单位交换近远颜色，将分岸源从 $(ay,\theta x\,\theta y)$ 变为 $(ax,\varnothing)$，避镜分量与 $y$ 的成员身份都保留。每个固定总重数用编号单位等权着色，这个双射给第二部分 $d_xp_y$。所以 $F_1-F_2=d_x(M_y-p_y)$。热导定义和两镜键的等能量即给 (3) 中的等号。

令 $L$ 为普通零源折叠后未附面的近岸。在上述条件源律，给定 $L$，近岸是一份 $ax$ 源加一份真空，揭示权乘 $G_L(a,x)/d_x$。因此 $d_xp_y=E[G_L(a,y)G_L(y,x)]$。两因子各以原格同腿为上限，且 $E G_L(a,y)=d_y$、$E G_L(y,x)=G(y,x)-G(y,\theta x)$，这给 (3) 的上下误差。最后 $\partial_{J_f}G(a,y)\ge0$ 由 GKS。式 (3) 将已有的两个非负项配回 DCP 的同一删域镜腿。在一枚确定正场 $h\delta_a$ 下也能直接测量 $\tanh(h)U_e$，它等于 $\operatorname{Cov}(\sigma_x\sigma_y,\sigma_c)-\operatorname{Cov}(\sigma_{\theta x}\sigma_c,\sigma_y)$；对零场作一站倾斜即得。[镜面真空的双正项及库仑支的能量亏损 (8)–(9)](../../critical-3d-ising-lorentzian/work/folded-vacuum-dirichlet.md)

以 $\epsilon(s)$ 记上确界，两份独立有源整数从指定相邻站分别出发，各自另一端与两邻站的距离至少 $s$，读两源在并图中未接通的概率。真实有向键热导是两种远端指派的磁腿乘积分别乘这种分离概率，再相加。在真实三维临界有 $\epsilon(s)\to0$，对两远端的方向及相对距离一致。于是例如在 $d_x\gtrsim G(a,x)$、三个远距都发散的实际端口，$M_y/G(y,c)\to0$。[有向热导及相邻两根的本地接通见证](../../critical-3d-ising-free-tangent/work/thermal-window-rigidity.md#有限体积中相邻磁根的热斜率) · [原三维齐次态的无条件近根分离极限 (2)](../../critical-3d-ising-lorentzian/work/current-ergodic-intersection.md)

同一式还给三维精确临界自由半空间的一项无条件上盖。设 $y$ 距壁 $j$、$x\sim y$ 亦在半空间 $H^+$。在 (3) 中有
$$
 U_e-d_xM_y=E[G_L(a,y)(G(x,y)-G_L(x,y))]
      \ge d_y[G(x,y)-G_{H^+}(x,y)] .
$$
取与 $y$ 同深的 $a$，切向距为 $s_j\to\infty$，慢选以使 $q(s_j)/q(2j)\to\infty$。此时 $d_y\sim q(s_j)$，原磁腿对一格平移的比由 GKS 统一上盖，故 $\partial_{J_e}G(a,c)\le C\epsilon(\min(s_j,2j)-2)q(s_j)q(2j)$。每个近邻方向因而都有
$$
                G(x,y)-G_{H^+}(x,y)=o(q(2j)).                       \tag{3a}
$$
在 (1) 下可直接取 $s_j=\lfloor j^\kappa\rfloor$、$0<\kappa<1$。这一严格振幅界也适用于 $q(j)$ 有振荡的原三维临界态。它与已有的自由壁能量幂 $j^{-3/2+o(1)}$ 相容。[真实壁能与两点谱的既有比较 (2)–(5)](free-wall-energy-spectrum.md)

即使把掠过镜面的端口也全数计入，每个固定 $0<\kappa<1$ 仍有
$$
                  \epsilon(\lfloor n^\kappa\rfloor)
                       \ \gtrsim_\kappa\ \Lambda_n^{-4}.              \tag{4}
$$
确实，至根或至镜距离不超过 $2n^\kappa+3$ 的区域，裸权总和分别至多 $Cq(c'n)u_{3n^\kappa+O(1)}$ 和 $C\Lambda_n^2 n^{-(1-\kappa)/2}$，均为 $o(1)$。第二项用深度 $j=n-y_1$ 的原差腿上盖 $C(j+1)q(\lfloor n/4\rfloor)/n$ 及 $O(n^2)$ 个横向站。其余端口的两个有向热导配对均可用 $\epsilon=\epsilon(\lfloor n^\kappa\rfloor)$。$j\ge n/2$ 的部分至多 $C\epsilon q(\lfloor n/2\rfloor)u_{Cn}\le C\epsilon\Lambda_n^2$。在 $j<n/2$ 将 (3) 的两项取小，所得总和至多
$$
 C n^2 q(\lfloor n/4\rfloor)\Lambda_n
       \sum_{j=1}^n (j+1)^{-3/2}\min\{(j+1)/n,\epsilon\}
              \ \le\ C\Lambda_n^2\sqrt{\epsilon}.
$$
和式在 $j\simeq n\epsilon$ 分割，若 $n\epsilon<1$ 则全用 $\epsilon$。与原正常数出口比较即得 (4)。还可把见证选在更远的确定区域。令 $A_n=n^3q(n)^2\asymp\Lambda_n^2$。根半径小于 $\eta nA_n^{-2/3}$ 的裸权至多 $C\eta^{3/2}$，壁深小于 $\eta nA_n^{-2}$ 的裸权至多 $C\sqrt\eta$，均由刚才的同一两项求和得到。$\eta$ 足够小则原出口尚存一半。把余部的 $U_e/[G(a,x)G(y,c)+G(a,y)G(x,c)]$ 上确界代回上段的 $\epsilon$，得每个大 $n$ 有一枚实际键，使该比至少 $c'A_n^{-2}$，且两种格距分别至少 $\eta nA_n^{-2/3}$ 和 $\eta nA_n^{-2}$。独立上盖这些原单键有号热响应于一列即可排除 (1) 的对应分支。

同一正通量也能在一份普通 $ac$ 单色整数中直接数。上文 $F_1$ 的避镜项 $d_xM_y$ 中，$xy$ 及其镜键均为零。向 $xy$ 添一个单位正好把四源换为 $a,c$，权乘 $\beta_c$。其逆事件 $\mathcal B_n(x,y)$ 要求原 $xy$ 恰一个单位；抽去它后折叠的 $a$ 根含 $x$，同时与 $y$ 及镜面分离。故
$$
          G(a,\theta_n y)\Pr_{a,\theta_n y}(\mathcal B_n(x,y))
                         =\beta_c d_xM_y .                            \tag{4a}
$$
对固定 $y$，至多一枚入射键满足这一条件，因折叠图中从 $a$ 至 $y$ 的一条简单路须以这枚键作最后一步。以 $a=0$，在 $R\le n\le2R$ 合计 (4a) 的受保留内区；交换求和后，远端 $c=\theta_n y$ 落在半径 $R$ 至 $6R$ 的固定倍数盒壳。按这些远端的真实 $G(0,c)$ 取权，在同一份 $0c$ 裸源上逐张镜数事件。其均数至少为 $c'R/u_R$，因为未归一供给为 $c''R$，端权总量至多 $Cu_R$。被查的 $y=\theta_n c$ 全在穿过真实终端 $c$ 的同一条格线上。

## 一条有序奇路的连续首出

仍只用 (1)。$r$ 为整数，$m$ 在 $[r,2r]$ 的整数内均匀选取。以当前磁端 $w$ 为心，给一份独立普通全格零源电流按 DCP 的六个站镜定义随机余域 $S_m\subset w+Q_{m-1}$。在任一含 $w$ 的删边宿主 $H$ 上，对有序奇路按固定邻边顺序读到首次离开 $S_m$；另端 $b$ 位于 $w+Q_{2r+1}$ 以外。记 $t=\tanh\beta_c$。末键 $u\to y$ 的所有前缀的未归一权之和至多 $tG_{S_m}(w,u)$。这是先在 $H\cap S_m$ 添一枚外叶所得的真实前缀比较，再用 GKS。余程仍在删掉整份已查前缀的图，可保留任意非负路权。若前缀已经遇到 $b$ 则无须再次切割，以下的几何余量使这种情况在所做步骤中不会发生。[实际前缀、末键与余程的分解 (2)–(3)](../../critical-3d-ising-lorentzian/work/folded-exit-compensation.md#保留首出的最后一键)

在首次离域的 $y$ 任选一张实际附着的面，$j$ 为它到该面的格距。若存在 $j\le h$ 的附面称为近出口，其余为远出口。隐含常数独立于 $H,w,r$。对 $1\le h\le r/8$ 有两笔费用
$$
 \begin{aligned}
 E\!\sum_{\text{近出口前缀}}\rho_H
       &\le C\Lambda_r^2\sqrt{(h+1)/r},&
 E\!\sum_{\text{全部出口前缀}}\rho_H&\le C\Lambda_r^2,\\
 \Pr\{\ w\notin S_m\ \text{或给定路径在前 }N
                  \text{ 步从远出口离开}\ \}
       &\le 6q(2r)+\frac{C(N+1)\Lambda_r}{r\sqrt h}.&
 \end{aligned}                                                        \tag{5}
$$
首行在 $w\in S_m$ 时计费，否则置零。由 DCP 逐对上盖，首项至多 $Cr^2 q(\lfloor r/4\rfloor)r^{-1}\sum_{j\le h}(j+1)q(2j)$，六面只乘常数。深部 $j\ge m/2$ 全部磁量至多 $Cq(\lfloor r/4\rfloor)u_{Cr}$，给出全出口上界。第二行反过来先固定一条路径。对它已访问的每个站 $y$ 和每个法向，面位 $m$ 每增一格，$j=m\mp(y_i-w_i)$ 就增一；折叠真空中该站附面的准确概率为 $q(2j)$。只计 $j>h$ 后按 $m$ 平均的费用至多 $r^{-1}\sum_{j>h}q(2j)\le C\Lambda_r/(r\sqrt h)$。对有限站表作并合，再用根附面的六面上盖即可。域选自全格，故第二行对任何删边图里的已定整路也成立。

对于振荡的原两点，(5) 中的近出口上界可原样使用 $Crq(\lfloor r/4\rfloor)\sum_{j\le h+2}(j+1)q(2j)$，每站远面位的上界可用 $C r^{-1}\sum_{h<j\le4r+2}q(2j)$。上端截断因首出站仍在所选立方内。只要前项及 $N$ 乘后项各低于 $1/8$，下文无倾斜的短程递推即以这些真实读数工作。在非退化端口，也可直接对 (3) 的 $\min\{d_xG(y,\theta y),U_e\}$ 求和作为近项，其他端口保留裸权。由此同一次温场的真实近邻热响应和下一枚首出可以在同一列配准。

取小常数 $\eta_1,\eta_2>0$，依次令
$$
 h=\lfloor \eta_1r/\Lambda_r^4\rfloor,\qquad
 N_r=\lfloor \eta_2r^{3/2}/\Lambda_r^3\rfloor .
$$
对充分大 $r$，两者均趋无穷，(5) 的近出口总权和第二行在 $N=N_r$ 时可分别压至 $1/8$。取整及 $|\Gamma|$ 站与步的固定因子均可通过 $\eta_1,\eta_2$ 吸收。现在在含 $w+Q_{2r+1}$ 的指定区 $W$ 内逐步给实际路径权一个因子 $e^{-\lambda}$，只计两端都在 $W$ 的步。令 $F_{\lambda,H}(w,b)$ 为这些权的未归一和。把 (5) 的第二行先对每条已定路使用，可将相应弃去的权记在 $F_{\lambda,H}(w,b)/8$ 内。余下的近出口前缀和至多 $1/8$，超过 $N_r$ 步才离域的前缀因在 $W$ 内实走超过 $N_r$ 步，其总权至多 $C\Lambda_r^2e^{-\lambda N_r}$。于是对某个固定 $\rho<1$，
$$
 F_{\lambda,H}(w,b)\le
    \rho\,\sup_{\substack{|y-w|_\infty\le2r+1\\H'\subset H}}
                    F_{\lambda,H'}(y,b),\qquad
 \lambda=C_1\log(2+\Lambda_r)/N_r .                                 \tag{6}
$$
$C_1$ 可先选到使长前缀的费用 $\le1/8$。此处从未用任一删图磁腿的下界。每次应用 (6) 时重新抽独立真空与面位，磁权逐次分解的始终是同一枚原有序路。

设 $|a-b|_\infty\asymp R$，以 $W=a+Q_{\delta R}$ 作一枚远离 $b$ 的固定小比例立方。从 $a$ 迭代 $k=\lfloor c_\delta R/r\rfloor$ 次，可预先取 $c_\delta$ 很小，使每张局部立方都在 $W$，最后起点仍离 $b$ 至少 $cR$。由 (1)、MMS、GKS，末项未倾斜磁腿的上盖为 $C G(a,b)$，也适用于任意删图。原路每条实际奇边至多走一次，区内步数至多为 $6|\Gamma\cap W|$。所以
$$
 \Pr^{a,b}_{\rm ord}\{|\Gamma\cap W|\le n\}
           \le C\exp[6\lambda n-c_\delta R/r].                       \tag{7}
$$
当 $r=R/k$、$k$ 不超过任意预定的 $\log R$ 固定幂时，$\Lambda_r\asymp\Lambda_R$；整数舍入只改常数。对 $x$ 及其倒数在这个多对数范围内，取 $k\asymp [x\log(2+\Lambda_R)]^{-2}$ 中足够小的固定倍数，得到
$$
 \Pr^{a,b}_{\rm ord}\{|\Gamma\cap W|\le x R^{3/2}/\Lambda_R^3\}
   \le C\exp\{-c/[x\log(2+\Lambda_R)]^2\}.                         \tag{8}
$$
若所选 $k$ 有界，可用概率上盖一。保留无倾斜的短程版本也可在 $x=O(1)$ 定标：在至多 $N_r/6$ 个区内站的事件上，每次离域前至多走 $N_r$ 步。用 (5) 除去坏面位、只留近出口，在该事件的未归一权上逐次得到同样的 $\rho$ 收缩。取 $r\simeq x^{2/3}R$ 的足够大固定倍数，得 (8) 右侧另可上盖为 $C\exp(-c x^{-2/3})$。这些尾界先在给定删边图中用全格的反射域及无倾斜磁腿估计，固定 $R,r$ 再耗尽自由宿主；在无限态的普通两端权上才除以 $G(a,b)$。

三维原梯度与 $q(2j)$ 在 (5) 给出可趋零的 $\sqrt{h/r}$。四维真实临界的红外上界为 $q(j)\le C(1+j)^{-2}$，相同计数只给 $Cr^2q(\lfloor r/4\rfloor)\log(2+h)$；该论证在增长的壁厚上没有同一收缩。这是多镜比较中维数进入的位置。[DCP 定理 1.3 及四维下盖的原分母](https://arxiv.org/html/2404.05700v2#S1.SS1)

## 同一必穿中壳的四点速率

取原临界短根试验的远窗 $A,B$ 及厚闭壳 $M$，$M_0$ 是其内较窄的必穿厚壳；$M_0$ 与 $M^c,A,B$ 均相隔 $cR$。$A,B$ 依原磁权抽端，$K$ 为源加独立真空的完整分量，在其第一色取普通有序奇路 $\Gamma$。已得对任意固定 $p$，除 $O((\log R)^{-p})$ 的普通率外，
$$
  |\Gamma\cap M_0|\ge k_*(R),\qquad
  u_R/k_*(R)\le C_p(\log R)^{4\alpha+1}\sqrt{\log\log(10+R)} .
$$
对固定 $z\in M_0$，将过 $z$ 的路只在首次抵达 $z$ 时截开。前缀权和至多 $G(a,z)$，接下来的图可任意缺边。在 $z+Q_{\delta R}\subset M$ 内对余程用 (6)，末腿上盖为 $C G(z,b)$。因此以 (7) 的 $r=R/k$ 给区内步数计费，再对 $z$ 求和，得
$$
 \Pr\{|K\cap M|\le n\}\le C_p(\log R)^{-p}
       +C\frac{u_R}{k_*(R)}\exp[6\lambda n-c k] .                   \tag{9}
$$
这里用 $\sum_{z\in M_0}G(a,z)G(z,b)/G(a,b)\lesssim u_R$，固定窗对数包络给出一致常数。$\Gamma\subset K$，所以这次付费在所计的完整根报告上有效。[同一有序路在必经内壳的已有粗站数，式 (3)–(5)](magnetic-crossing-mass-cost.md#已过中壳的锚与逐尺度站数)

取 $k=C_p\log\log(10+R)$。因 $\log(2+\Lambda_r)\le C_\alpha\log\log(10+R)$，(9) 给
$$
 \Pr\!\left\{|K\cap M|\le
       \frac{c_pR^{3/2}}{\Lambda_R^3[\log\log(10+R)]^{3/2}}\right\}
                     \le C'_p(\log R)^{-p}.                           \tag{10}
$$
在同一原报告中，给 $|K\cap Q_R|\le C u_R/s$ 的短根事件记作 $E_s$。先固定充分大的 $s$，其概率至少 $c_s>0$ 于所有充分小的 $d$。真实中壳的另一上盖为 $\Pr\{|K\cap M|\ge C u_R/T\mid E_s\}\le C'(s^{-1}+s^2T^2\Xi_R)+o(1)$，其中 $\Xi_R=d^{2/3}$ 可取全部半径，向后纪录列可取 $\Xi_R=d\log(e/d)$。取 $T=\delta_s\Xi_R^{-1/2}$ 且 $\delta_s>0$ 充分小。$T\ge s$ 在 $d\to0$ 时成立，反泡下盖使 $T$ 至多为固定对数幂；所用条件律的右侧可压至 $1/2$。于是 $\Pr\{|K\cap M|\le C_s u_R\sqrt{\Xi_R}\}$ 有正常数下界。与 (10) 比较并用 $u_R\asymp R^{3/2}\Lambda_R$，得到 $\Xi_R\gtrsim\Lambda_R^{-8}[\log\log(10+R)]^{-3}$，即 (2)。$d$ 已有正常数下盖的半径直接满足第一式。所省下的是旧实路逐壳温度比较中的一整个 $\log R$ 因子；$s$ 从始至终只需一个固定值。[同一薄中壳、平方噪声及条件尾 (7)](short-root-shell-return.md#必经过壳的短根可以有多薄) · [普通宏距端的固定短根概率 (1)](critical-short-magnetic-root.md)
