# 在精确临界的一枚普通宏距磁根上测短尾

在三维最近邻精确临界零场无限自由态，考虑旧四点下盖容许的分支
$$
 q(r)=G(0,\lfloor r\rfloor e_1)\asymp
        r^{-3/2}[\log(2+r)]^\alpha,\qquad \alpha\ge0 .
$$
令 $Q=Q_R$，$u=u_R=\sum_Q G(0,z)$，$d_*=d^\square_{C_0R}$ 是足够大固定倍立方的方差归一负四阶，$Y=\sum_Q\sigma_x$、$V=G(Y,Y)$。取两枚固定比例的体窗 $A,B$，均离 $Q$ 边界至少 $cR$、彼此相隔至少 $cR$，例如两枚小立方。按原两点磁权在 $A,B$ 各抽一端，再取这两端有源电流和一份独立普通真空的完整磁根 $K$。计 $N=|K\cap Q|$。若 $d_*\to0$，这个原格实验有
$$
 c\,s^{-2}\ \le\ P_{AB,0}\{N\le C_1 u/s\}
                  \ \le\ C\,s^{-2},
 \qquad  s_0\le s\le c_1 d_*^{-1/6}.                                \tag{1}
$$
常数只依原两点包络及固定窗形。在所有临界子列高斯的反设下，另有一列实际 $R$ 可以将剂量上限提高到 $c_2[d_*\log(e/d_*)]^{-1/4}$。两头始终相隔宏距，计数包含源、终点附近**全部**真站；$Q$ 之外的站可以任意多。这个下尾不需要先选择具有固定暖磁量的温度列。

## 当两头和中段都计时，原两点的参照差几何级

采用[固定时钟的一访、平方跳与漂移 (2)–(6)](fixed-clock-magnetic-root.md)。$F_x=G(x,Y)\asymp u$ 于盒内，$a_x=1/F_x$、$\pi_x=F_x/V$，$P(x,y)=G(x,y)/F_x$ 于 $Q\times Q$。$T_t$ 是真空各站按已定钟率 $a_x$ 清除至 $t$ 后的同一算子，分母保持 $F_x$。设 $R_s=P(I+sP)^{-1}$、$\overline T_s=E T_s$。对实测试 $v$ 及一枚预定终剂量 $s$，置
$$
 b_t=(I+tP)(I+sP)^{-1}v,\qquad z_t=(T_t-R_t)b_t,\quad 0\le t\le s .
$$
因为 $b'_t=R_t b_t$、$R_t b_t$ 不随 $t$ 变，$z_t$ 的条件漂移是 $-T_tz_t$。比较 $\langle b_t,T_tb_t\rangle_\pi$ 与其确定参照的导数，给精确式及其上盖
$$
 \begin{split}
 0\le \langle v,(R_s-\overline T_s)v\rangle_\pi
   &=\int_0^s E\|z_t\|^2_\pi\,dt\\
   &\le\int_0^s(s-t)\,E\mathcal N_t(b_t)\,dt .                      \tag{2}
 \end{split}
$$
$\mathcal N_t(b)$ 表 $T_tb$ 的条件平方跳率，内积均用 $\pi$。上侧用 $\frac d{dt}E\|z_t\|^2=-2E\langle z_t,T_tz_t\rangle+E\mathcal N_t(b_t)$。混合测试的误差由正半定性及两个对角误差的几何均值给出。

为指定测试，取支撑在 $A,B$ 内的两枚固定缩放光滑非负 bump $\varphi,\psi$，在更小的同心窗有正下界。令 $v_x=u\varphi(x/R)/F_x$、$w_x=u\psi(x/R)/F_x$。也可把支持稍扩以分别从上盖两窗的指标，保持支撑互不相交。对这些固定窗，所有 $1\le s=R^{o(1)}$ 都有
$$
        \frac{c}{s^2}\le\langle v,R_s w\rangle_\pi\le\frac{C}{s^2},
 \qquad \|(I+sP)^{-1}v\|_\pi^2+
        \|(I+sP)^{-1}w\|_\pi^2\le C/s .                             \tag{3}
$$
这里使用的是原格两点所定的非局部传播。具体以[原磁谱的格上 Markov 参照及两球之间的实跳](separator-dose-rate.md#同一格上保住可变小球的跳跃) $C=F(\mathcal L)$ 替 $G$，$\mathcal L$ 为格 Laplacian。当前包络下，其逆的跳核在两球间逐站下盖为 $c/(R^3u)$，且固定倍盒上 $C-G$ 的绝对行列和至多 $C'uR^{-\zeta}$，某个 $\zeta>0$。令 $P^C(x,y)=C(x,y)/F_x$；两算子在 $\ell^2(\pi)$ 中的差为 $O(R^{-\zeta})$。两正算子的 $t$ 预解都为收缩，故以 $P^C$ 替 $P$ 时，$R_s$ 的算子误差至多 $O(R^{-\zeta})$，$(I+sP)^{-1}$ 的误差至多 $O(sR^{-\zeta})$。

在 $P^C$ 的参照里，$\langle v,(P^C)^{-1}v\rangle_\pi=(u^2/V)\langle\varphi,C_Q^{-1}\varphi\rangle\le C'$。压到 $Q$ 的逆形式用全格零延拓作试探，所费至多 $CR^3/u$，来自 $1/F(\lambda)\le C(1+R^2\lambda)/u$ 和光滑格差，$\psi$ 同样。谱定理及 $v,w$ 支撑分离给 (3) 的两个上盖：交叉用 $P^C(I+sP^C)^{-1}=s^{-1}I-s^{-2}(P^C+I/s)^{-1}$ 再作能量 Cauchy–Schwarz。下盖在物理 Green 上只留这两球及一次从第一球到第二球的真实跳，杀灭其余出球尝试。各球内还保留格点钟势 $s/F_x$；对同一光滑 bump 的 Dirichlet 能量仅增至 $C(1+s)R^3/u$，故其在该球的 Green 二次型至少 $c R^3 u/(1+s)$。两球各提供这一行和的固定份额，乘实跳率并除 $V$ 即得下盖。这样即使两端所在的区域也被完全计时，仍有 $s^{-2}$ 的参照磁量。

## 控制真实平方跳与去掉软剂量

对任意已确定的实权 $b$，在每张余图都有 $E\mathcal N_t(b)\le C\sqrt{d_*}\,\|b\|_\pi^2$。证明在[两访平方损 (2)](fixed-clock-magnetic-root.md#把两访的差额精确读成普通真空根的平方损)取测试 $|b|$，将 $G_{H_t}$ 及逐站负四阶由 $H$ 上盖。所余核为
$(Vu^2)^{-1}\sum_{x,y,i,j\in Q}|b_i b_j|G(x,y)[-\kappa_4(i,j,x,y)]$
乘固定常数。固定三个位移再平移所有站，$|b_i b_j|$ 的和至多 $\sum b_i^2$；在固定倍大盒无 $b$ 的核上，每组位移至少有 $cR^3$ 个平移。大盒的无权核按 $|x-y|$ 截断，如固定钟 (3) 所得上盖为 $C\sqrt{d_*}$。此处只为终端向量的空间二范数付费。[确定向量的平移求和](separator-dose-rate.md#终端系数只付空间平方平均)

又对上述固定有界的 $v$，在 $1\le t\le c d_*^{-1/2}$，$E\mathcal N_t(v)\le C\sqrt{d_*}/(1+t)$，这是[保留实际剩余磁势的近对噪声 (6)](fixed-clock-magnetic-root.md#三维真体窗中可以到达的短根尾)；因 $|v|\le C$ 可用 $\mathbf1$ 的同次清除上盖。取
$b_t=(t/s)v+(1-t/s)(I+sP)^{-1}v$，两项各付上段对应费用。由 (2)、(3) 得
$$
   |\langle v,(R_s-\overline T_s)w\rangle_\pi|
                     \le C s\sqrt{d_*}.                              \tag{4}
$$
确实 $(t/s)^2/(1+t)$ 及 $1/s$ 分别乘 $(s-t)$ 积分都至多 $Cs$。原盒的 $d_R^\square\le C d_*$ 来自未归一四槽同号及固定倍体量比较。$s\le c_1d_*^{-1/6}$ 时 (4) 小于 (3) 下界的一半。

$\langle v,\overline T_s w\rangle_\pi$ 是原 $ff+0$ 磁根按 $v(x)w(y)e^{-sW}$ 取的均值，$W=\sum_{K\cap Q}1/F_z$。在 $W>A_0/s$ 的部分至多花 $e^{-A_0/2}\langle v,\overline T_{s/2}w\rangle_\pi\le C e^{-A_0/2}/s^2$，固定足够大的 $A_0$ 即可扣净。反向对实际指标用两枚略放大的测试及 $e^{sW}\le e^{C A_0}$ 于所计事件。原 $ff$ 端点在所定两窗的联合质量由真实两点包络上下夹在正常数之间，$W\asymp N/u$。这完成 (1)。所有有限剂量先在固定 $R$ 耗尽原自由宿主；额外时钟只在有限盒内，普通源与真空分量的有限性及有限支撑两点收敛足够取极限。

## 选择一列半径及真实降温比较

为提高 (1) 的剂量，取整数区段 $I_j=[\exp(2^j),\exp(2^{j+1}))$，$M_j=\sup_{n\in I_j}d^\square_n$。反泡下盖和正对数包络给 $M_j\gtrsim 2^{-j}$。故有无穷多个 $j$ 满足 $M_{j-1}\le4M_j$。各取 $n_j\in I_j$ 使 $d^\square_{n_j}\ge M_j/2$，令 $R=n_j/C_0$（格盒可取整）。$d_*\asymp M_j$；在 $R^{2/3}\le r\le R$，用来包住一枚 $r$ 胞的固定倍平台缺口也受 $C d_*$ 上盖，因这些尺度都在 $I_{j-1}\cup I_j$，$C_0$ 可先定足够大。固定倍的取整误差可通过正四槽 Hölder 及有限平移覆盖吸收。

在平方跳核中将 $|x-y|$ 分成二幂壳。若此距量级为 $r$，将 $x,y$ 置于同一扩大 $r$ 胞作四槽 Hölder，得到空间二范数系数的三种上盖
$$
 C\min\{(r/R)^{3/2},\ d_*(R/r)^{3/2},\
       (J_r/J_R)\sqrt{d^\square_{C r}d_*}\},\qquad J_r=u_r^2/r^3 .
$$
第三项由 $O(R^3/r^3)$ 枚扩大胞，各用自身 $(r^3u_r)\sqrt{d^\square_{Cr}}$ 及整个磁窗 $(R^3u_R)\sqrt{d_*}$，乘壳上 $C u_r/r^3$ 的剩余腿、再除 $R^3u_R^3$ 得到。$\alpha\ge0$ 给 $J_r/J_R\le C$。$r<R^{2/3}$ 的首项合计 $O(R^{-1/2})$；其余壳只从 $(r/R)^{3/2}\asymp d_*$ 起需每壳付 $Cd_*$，总共 $C d_*\log(e/d_*)$。于是对所有 $b$ 有 $E\mathcal N_t(b)\le C d_*\log(e/d_*)\|b\|_\pi^2$。$b_t$ 在 $\ell^2(\pi)$ 的范数有界，(2) 的误差至多 $C s^2 d_*\log(e/d_*)$。和 (3) 比较，得所述 $s\le c_2[d_*\log(e/d_*)]^{-1/4}$。因此沿这列从 $1$ 到所示上限，原宏距根的短尾始终有同一个二次幂。

一个无场几何后果为
$$
 E_{AB,0}\min\{(u/N)^2,\ s_{\max}^2\}\asymp 1+\log s_{\max},
 \qquad s_{\max}=c_1d_*^{-1/6}                                     \tag{5}
$$
于全部上述大半径；在所选列可用更大的 $s_{\max}$。这是对 (1) 作尾积分所得，端点和阈值的固定因子只改常数。沿一列若此完整根的归一逆二阶矩有界，则无法有 $d_*\to0$。

还可只量另外一真温度的锐长度 $L(\gamma)$，$\beta_c/2\le\gamma<\beta_c$。把 $Q$ 内部的近邻键减去 $\beta_c-\gamma$，其外保持原温。对 (1) 的每份短根，两色内部非零键权至多付 $C(\beta_c-\gamma)u_R/s$ 的负对数；根外两份无源配分之比在减键时只增。因全部改温键都在 $Q$ 内，根远在盒外的部分没有费用。反向以 $L(\gamma)$ 的真实 Simon–Lieb 出口核，从 $A$ 内每端迭代至少 $c R/[1+L(\gamma)]$ 步，保持各出口及其键在冷盒内，末磁腿用 $q(cR)$ 支付。若 $L(\gamma)$ 已与 $R$ 可比，直接用原态上盖。于同一组实际温度与剂量，因而有
$$
  \frac{R}{1+L(\gamma)}
       \le C\left[1+\log s+\frac{(\beta_c-\gamma)u_R}{s}\right]
            \qquad (s_0\le s\le s_{\max}).                           \tag{6}
$$
[真冷出口与仍在远距的最后一腿](magnetic-annulus-guard.md#自由删域中的双真空) 这把 (1) 中的短根落实为原模型的另一项两点约束。只知 $N=R^{3/2+o(1)}$ 或只知稀疏中间壳的概率，均容许 (5) 发散；要闭合仍须获得同一列上真正的短尾上盖、实际温长的更快下降，或排除这里使用的临界两点分支。
