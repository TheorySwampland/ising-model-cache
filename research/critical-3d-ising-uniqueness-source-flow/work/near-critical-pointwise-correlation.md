# 用二点半质量半径控制全格的热衰减

沿用[临界前的封闭面与半质量半径](near-critical-susceptibility-radius.md)的定义及公式编号。(1)–(7) 指前文。这里 $\beta_c/2\le\beta<\beta_c$，$q(r)=G_\beta(r e_1)$，$\chi=\sum_xG_\beta(x)$，$J_r=\sum_{0\le k\le r}(1+k)q(k)$，$\ell=\chi/J_\infty$。给出真实两点在全格的逐点下界，以及超过 $\ell$ 后的指数上界。

## 全空间的热两点下包络

同一长度还给出全格逐点式
$$
          G_\beta(x)\ge c(1+|x|)^{-3/2}\exp[-C|x|/\ell],
           \qquad x\in\mathbb Z^3 .                                  \tag{8}
$$
先说明 $\ell\le CL(\beta)$。记 $L=L(\beta)$，在定义中选含根、直径 $\le C L$ 且总出口费用小于 $1/2$ 的有限域。对 $|x|_\infty=r\ge C_2 L$，用其平移迭代 Simon–Lieb 出口上盖 $\lfloor c r/L\rfloor$ 次；每步的确定性最远位移不超过 $CL+1$。取小 $c$ 使剩下的每个端点仍距 $x$ 至少 $r/2$。MMS 在最后一项保留 $q(\lfloor L\rfloor)$ 的上盖，故 $G_\beta(x)\le C e^{-cr/L}q(\lfloor L\rfloor)$。在 $r\ge B L$ 求和，得 $\chi-\chi_{BL}\le C(B+1)^2e^{-c'B}L^3 q(\lfloor L\rfloor)\le C(B+1)^2e^{-c'B}\chi_L$。取固定大 $B$，由 (2) 的中位数比较即得 $\ell\le CL$。[锐长度的出口迭代，式 (1.11) 前后](https://arxiv.org/html/2404.05700v2#S1.SS1)

再取小固定 $a>0$，使 $r\le2a\ell$ 时 (3) 适用。$\chi_{a\ell},\chi_{2a\ell}\asymp\chi$，由 (2) 在固定大倍数 $C_1\ell$ 截住总质量，再用定倍半径比较。因而 $q(\lfloor a\ell\rfloor),q(\lfloor2a\ell\rfloor)\asymp\chi/\ell^3$。正转移表示 $q(n)=\int_0^1 z^n\,d\pi(z)$ 使 $n\mapsto\log q(n)$ 凸。由这两点的割线斜率至少为 $-C/\ell$，在 $r\ge2a\ell$ 得 $q(r)\ge c(\chi/\ell^3)e^{-Cr/\ell}$。式 (1) 及 $\ell\le CL$ 使 $\chi\ge c\ell^{3/2}$，故远段也有 (8) 的下盖。在其它方向用 $G_\beta(x)\ge q(|x|_1)$；有界的小长度及取整由单条最短路和 $\beta\ge\beta_c/2$ 统一处理。这里的全空间结论保留真实热长度和指数衰减，未要求一份单一临界幂拟合全部距离。


## 把格面移到两端之间，恢复指数关联长度

实际上存在与 $\beta$ 无关的 $c,C>0$，当 $r\ge\ell$ 时有
$$
            q(r)\le C\frac{J_\infty}{r^2}e^{-cr/\ell},\qquad
            \frac{\chi-\chi_r}{\chi}\le C e^{-cr/\ell}.             \tag{9}
$$
由 (8) 的证明，在 $r\ge\ell$ 还有 $q(r)\ge c(\chi/\ell^3)e^{-Cr/\ell}$。因此真实指数关联长度 $\xi(\beta)$ 与每个 $p>0$ 的矩关联长度 $\xi_p(\beta)$ 均与 $\ell$ 可比。锐长度则满足
$$
                     c\ell\le L(\beta)\le C\ell\big[1+\log^+(\chi/\ell^{3/2})\big]\le C\ell\log(2+\ell).        \tag{10}
$$
特别，(3) 的逐点 $r^{-3/2}$ 下盖至少一直成立到 $r\le c L(\beta)/\log(2+L(\beta))$。这些长度在三维的数值临界指数尚未确定，若其中一项有正的临界幂指数，则其余各项同指数。

为取得真正的指数衰减，要把封闭面估计中的磁势限制到两枚源之间。对整数 $r\ge2$ 及 $0<d\le1/50$，只要 $dr$ 大于固定常数，便有
$$
 q(\lceil(2+20d)r\rceil)
           \le C d^{-A}\,r^2 q(r)^2/J_r.                            \tag{11}
$$
取两枚非负光滑格窗，半宽 $dr$，中心分别在原点与 $\lceil(2+10d)r\rceil e_1$，各自在半宽 $dr/2$ 小盒上恒为一。删去以原点为心、半宽 $\lfloor(1+5d)r\rfloor$ 的格立方表面所触的键。取一枚光滑截断 $\theta$，在表面恒为一，支撑在 $(1+3d)r\le |x|_\infty\le(1+7d)r$，各阶 $j$ 的格差至多 $C_j(dr)^{-j}$。可由两枚各坐标光滑截断的盒乘积相减构造。截断及所需的有限差分邻点距两枚源都至少 $r$，增大 $dr$ 的固定下界可吸收全部取整。

记 $f$ 为两格窗之和。在以上薄壳上，$G_\beta*\Delta^\alpha f$ 的绝对值至多 $C_\alpha r^3 q(r)(dr)^{-|\alpha|}$，因为磁源的每个位移都由轴向 MMS 上盖 $q(r)$ 支付。$v=\theta(G_\beta*f)$ 具有相同各阶上盖。应用[六面共同延拓的 (3)–(6)](closed-surface-susceptibility.md)：其中 $\widehat v$ 的乘积包络里的 $\chi_r$ 现可换为 $C d^{-A_0}r^3q(r)$，而频率权及 $J_r$ 均保留原值。确实该包络只需各坐标分部求和至一个固定阶 $N$，最多使用 $3N$ 阶格差，故代价只是 $d$ 的固定负幂。删面后的方差损失因而至多 $C d^{-2A_0}r^8q(r)^2/J_r$。另一方面，GKS 与两源分离使损失至少为原跨窗协方差的两倍。保留的两个小盒共有至少 $c(dr)^6$ 对站，每对的 $\ell^1$ 距离至多 $(2+20d)r$。MMS 及正性给 (11)。

在 $r\ge C_1\ell$ 有 $J_r\asymp J_\infty$。置 $u(r)=r^2q(r)/J_\infty$，由 (4) 初始有 $u(r)\le C(\ell/r)^2$。取 $r_0=\lceil K\ell\rceil$，$d_j=(j+10)^{-2}$、$r_{j+1}=\lceil(2+20d_j)r_j\rceil$。因 $\sum d_j<\infty$ 且 $r_j\ge2^j r_0$，对所有 $j$ 有 $r_j\asymp 2^j r_0$，以足够大的固定 $K$ 同时保证 $d_j r_j$ 超过 (11) 的格距阈值。应用 (11)，
$$
 u(r_{j+1})\le C(j+10)^{2A}u(r_j)^2 .
$$
将负对数除以 $2^{j+1}$ 求和，全部成本至多 $\sum_{j\ge0} 2^{-j-1}\log[C(j+10)^{2A}]<\infty$。再取固定 $K$ 使 $-\log u(r_0)$ 超过此数加一，得 $u(r_j)\le e^{-2^j}$。由 $q$ 单调及 $r_{j+1}/r_j$ 有界传到中间整数，证明 (9) 第一式（固定倍内用 (4) 与 $J_r\asymp J_\infty$）。再按三维壳求和，$J_\infty\ell=\chi$ 给第二式。随 $j$ 缩小窗宽，使几何所用半径比例的乘积保持在二倍递推的常数倍内。

(9) 的尾积分给每个 $p>0$ 的矩上盖，原中位数给下盖。按轴二点的对数衰减读 $\xi$，(8) 的远段证明及 (9) 分别给 $\xi\ge c\ell$ 及 $\xi\le C\ell$。取整数 $r$ 与 $L(\beta)$ 可比且不超过锐长度，在这一级 DCP 折叠下盖给 $q(r)\ge c/(rJ_r)\ge c/(rJ_\infty)$。当 $r\ge\ell$ 时与 (9) 比较，令 $y=r/\ell$，得到
$$
       y e^{cy}\le C J_\infty^2/\ell
                 = C(\chi/\ell^{3/2})^2.
$$
这给出 (10) 中依赖归一化磁化率的上盖，$r<\ell$ 由常数项覆盖。再用 $\chi\le C\ell^2$，得到普适的对数上盖。
