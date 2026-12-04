# 一层实际本色接触与擦标后的法向位置

在[格层回访的原试验 (4)–(7)](layer-contact-return.md#同一层上的重复与跨层回访)中，独立取两套 $YY+0$。$K_1,K_2$ 是带标完整根，$P_1,P_2$ 是其中带源颜色自己的根。以法向整数 $j$ 分工作立方 $U$，$\Pi_j$ 表在 $U$ 中的该层；有 $\asymp R$ 层，每层 $\asymp R^2$ 个站。设 $\rho_x=\Pr(x\in K_i)\asymp h_R$ 于 $U$，$M=\sum_{x\in U}\rho_x\asymp u_R$、$W=\sum_{x\in U}\rho_x^2\asymp J_R$。写 $N_j=|K_1\cap K_2\cap\Pi_j|$、$N=\sum_jN_j$。带标律 $\Pr_*$ 将普通双套报告乘 $N/W$，再由这 $N$ 枚共同站均匀抽 $x$。以下每个真实接触都限定在 $U$ 内，除非对事件另行注明。

## 本色占据份额给出多少同层接触

在第一套输出上任选 $Z\subseteq K_1\cap U$，可用独立随机数，不读第二根和共同标 $x$。记 $\xi_Z=E|Z|/M$，$p_Z$ 为 $\Pr_*$ 下 $Z\cap K_2\cap\Pi_{j(x)}\ne\varnothing$ 的概率。则
$$
    c\xi_Z\ \le\ p_Z\
        \le\ C\xi_Z [\log(e^2/\xi_Z)]^2.                             \tag{1}
$$
零份额取零。特别可取 $Z=P_1\cap U$，此时 $\xi=\xi_Z$ 是普通本色占据相对于完整磁根占据的真实均值份额。下盖只计 $x\in Z$，其带标概率恰为 $W^{-1}\sum_z\rho_z\Pr(z\in Z)$。上盖则包括同层的任意横向命中。

对 $z\in K_1\cap U$ 定义面内磁势 $H_1(z)=\sum_{v\in K_1\cap\Pi_{j(z)}}G(z,v)$。在 $z\in K_1$ 的条件律，其 $k$ 次矩的 $k$ 次根至多 $Ck^2$。在[单根的带标访问链](../../critical-3d-ising-lorentzian/work/conditional-arc-scale.md#每组带固定标签的访问)中保留 $z$。每次消去一个其它面站 $v$ 时，对应的链腿和权 $G(z,v)$ 之积按 Cauchy–Schwarz 求和，至多为 $\sum_{v\in\mathbb Z^2}G((v,0))^2<\infty$。两外端的磁势除以 $F_z^2$ 有固定上盖。取 $k$ 为 $t$ 的小固定倍数，对起始站加总得 $E\#\{z\in K_1\cap U:H_1(z)>Ct^2\}\le CM e^{-t}$。于是
$$
 E\sum_{z\in Z} H_1(z)
     \le C M\,\xi_Z [\log(e^2/\xi_Z)]^2 .
$$
这可由积分时将超过阈的站数均值上盖为 $M\min(\xi_Z,Ce^{-t})$ 得到。对第二套用原两访 $\Pr(v,z\in K_2)\le Ch_R G(v,z)$，便有 $W p_Z\le Ch_R E\sum_{z\in Z}H_1(z)$，证 (1)。

例如令 $s_R=M/R\asymp R^2 h_R$。若每层只按第一根给至多 $b$ 枚候选，包括一条本色路首次或末次穿该层的格址，则 (1) 给
$$
 p_Z\le C a[\log(e^2/a)]^2,\qquad a=\min(1,Cb/s_R).                 \tag{2}
$$
因为普通报告中 $E|Z|\le CbR$。即使法向上每层必经，在三维剩余边际，固定枚数的这种横向候选仍只给 $R^{-1/2+o(1)}$ 的上盖。两端分居格层两侧可以保证有候选；它们所占的磁质量另由 (1) 计价。

也可以先计普通报告中真正有接触的层。令 $Y_j$ 数 $\Pi_j$ 中指定的真实共同站，$0\le Y_j\le N_j$，定义 $D_Y=\#\{j:Y_j>0\}$、$\lambda=W^{-1}E\sum_j Y_j$。可取 $Y_j=|P_1\cap K_2\cap\Pi_j|$ 或 $|P_1\cap P_2\cap\Pi_j|$。在 $\lambda>0$ 时，
$$
 \frac{cW\lambda}{[\log(e^2/\lambda)]^4}\ \le\ E D_Y\ \le\ W\lambda,
 \qquad
 \lambda\ \le\ \Pr_*(Y_{j(x)}>0)\
       \le C\lambda[\log(e^2/\lambda)]^4.                            \tag{3}
$$
事实上 $E\sum_jN_j{\bf1}_{N_j>Ct^4}=W\Pr_*(N_{j(x)}>Ct^4)\le CWe^{-t}$，由[同一被标层的高阶矩 (6)](layer-contact-return.md#只需首个本色接触层与所标层相同)。取 $t=C'\log(e^2/\lambda)$，余下报告至多给每个实接层 $Ct^4$ 枚站，得第一项下盖。带标概率为 $W^{-1}E\sum_jN_j{\bf1}_{Y_j>0}$，在同一阈值处分开亦得第二组界。对单侧本色有 $\lambda=W^{-1}\sum_{z\in U}\rho_z\Pr(z\in P_1)\asymp\xi$。当两侧均为本色独立同律时，$\lambda=W^{-1}\sum_z\Pr(z\in P_1)^2\ge c\xi^2$，这里对格站求和用 Cauchy–Schwarz。故一份已证的普通本色占据下盖可以直接转为同层实际接触供应。例如分开两个磁窗、在必经厚壳内用局部降温所得的本色站数可用于同一壳的分层，所需一访上下盖和两套相同源律须同时保持。[必经厚壳中的本色站数 (11)](reflected-root-contact.md#两份独立本色根在指定中层的真实格点接触) 式 (3) 允许同一次普通碰撞在许多层都有实际共站，未指定哪一层用来结算原四点。

## 第二枚共站在法向上要走多远

在同一份带标输出上再独立均匀选一枚共站 $y$，允许 $y=x$。写 $H=\{P_1\cap K_2\ne\varnothing\}$，这次可在全格相遇，原试验有 $\Pr_{\rm ord}(H)\le d_Y$、$\Pr_*(H)\ge2/3$。令 $\mathcal B_{s,R}$ 为 $U$ 中所有厚 $2s+1$ 法向层带的平方磁行和上确界，行的起点取在同带内。对 $1\le s\le cR$ 置 $a_s=d_Y\mathcal B_{s,R}/W$。有
$$
 \Pr_*(H,\ |j(y)-j(x)|\le s)
       \le C\min\{1,a_s[1+\log_+(1/a_s)]^4\}.                       \tag{4}
$$
给定 $x\in K_1\cap K_2$，$L_s=\sum_{|j-j(x)|\le s}N_j$ 的 $k$ 阶矩的 $k$ 次根至多 $Ck^4\mathcal B_{s,R}$。在两套正磁访问链的乘积中用 Cauchy–Schwarz，把固定 $x$ 以外的每个标站沿平方链消去，每步只在该带内求和。又有 $E_*[{\bf1}_H/N]=\Pr_{\rm ord}(H,N>0)/W\le d_Y/W$。式 (4) 左边恰是 $E_*[{\bf1}_H L_s/N]$。在 $L_s\le Ct^4\mathcal B_{s,R}$ 时使用倒数的上盖，余下用 $L_s/N\le1$ 与带标尾 $Ce^{-t}$。取 $t$ 与 $1+\log_+(1/a_s)$ 成固定比即可。

在振幅前缀新高上，$\mathcal B_{s,R}\le C(B_{Cs}+J_R)$，由[薄层的壳计数 (1)](layer-contact-return.md#体磁量与平方磁量分别由哪个距离支付)。因此在 $B_s\asymp J_R$、$d_Y\to0$ 的配准半径，已发生真实单侧接触的共同标记律，第二站以 $1-O(d_Y[1+\log(1/d_Y)]^4)$ 的条件概率在法向上与第一站相隔超过 $s$。这里的两枚抽样站均在实际的两根增广分量上；事件 $H$ 不指定本色相遇发生在这两站中哪一处。

最后令 $\mu(j)=N_j/N$ 为输出带标报告的层号分布。允许看过两份输出才选择至多 $b$ 个长度 $s$ 的整数区间，仍不读 $x$。以固定长度 $s$ 的格段平铺，它们共被至多 $2b$ 个格段覆盖。Cauchy–Schwarz 及两次独立抽标给
$$
 E_*\!\left[{\bf1}_H\sup_{I_1,\ldots,I_b}
                      \mu(I_1\cup\cdots\cup I_b)\right]
       \le \sqrt{2b\,\Pr_*(H,\ |j(y)-j(x)|\le s)} .                  \tag{5}
$$
在配准厚度与全高斯反设下，若 $b\,d_Y[1+\log(1/d_Y)]^4\to0$，这些事后选择的法向带仍只能找回趋零的磁标份额。式 (1)–(3) 支付在同一法向位置存在真实接触的质量，(4)–(5) 估计擦去标记以后从输出读回位置的费用。[将指定层读回原非高斯子列的条件 (7)](layer-contact-return.md#只需首个本色接触层与所标层相同)
