# 局部分离后重连的两臂换到远处分开的四端

取零场最近邻 Ising 的有限自由图 $H\subset\mathbb Z^3$，强温为 $\beta_c$，记 $G=G_H$、$W(a,b,c,d)=-\kappa_{4,H}(a,b,c,d)\ge0$。对相邻 $u,v$，抽源分别为 $a,u$ 和 $v,b$ 的两份独立临界电流。记 $S_s$ 为 $u,v$ 在两色并图的 $Q_s(u)$ 内不相连，$S_\infty$ 为全图也不相连。在 $S_s\setminus S_\infty$ 中，两段磁路近处确实避开，远处才重连。以下把这个事件的权由 $W(a,b,u,x)$ 和 $W(a,b,v,x)$ 从上支付，其中 $|x-u|_\infty\asymp s$。对不同重连半径相加仍只付一次四点总质量。

## 把长绕路从相邻两根换出

记 $A_s(u)=\{x:\lceil s/2\rceil\le |x-u|_\infty\le s\}$，$s\ge8$ 为整数。对 $x\in A_s(u)$ 置

$$
 C_x=G(v,x)W(a,b,u,x)+G(u,x)W(a,b,v,x).
$$

对任一 $M\ge1$，取 $B_{s,M}$ 为单份 $u,v$ 源电流的正支撑内，在 $A_s(u)$ 中存在从内壳到外壳、步数不超过 $M+2$ 的简单路。下面的界保持实际有限图的权，

$$
 G(a,u)G(v,b)P^{au,vb}(S_s\setminus S_\infty)
 \le \frac{1}{M}\sum_{x\in A_s(u)} C_x
       +G(a,b)G(u,v)P^{uv}(B_{s,M}).                            \tag{1}
$$

可首先取 $M=\lfloor s/3\rfloor$，此时对充分大的 $s$ 末项恰为零。若只计 $S_s\setminus S_\infty$ 的任一依赖总图的子事件，仍可照用右侧。重合标签按奇偶加源，连接仍以标签所在顶点判定。

为证，在左侧事件上四个端点全相连，按同温换源将两色改成 $a,b$ 及 $u,v$，保留完整总图和原始未归一权。此时第二色的单色根分量必走出 $Q_s(u)$；否则它自身即可在盒内连起 $u,v$。记 $A$ 为这个单色出盒事件。另抽 $u,v$ 源加同温真空，$K$ 为其完整并图根分量，其内保留两色。固定实际 $K$ 以后删去它，有

$$
 P^{uv,ab}(A,\text{四标记同簇})
    =E^{uv,0}\!\left[\mathbf1_A\left(1-\frac{G_{H-K}(a,b)}{G_H(a,b)}\right)\right]
    \le P\{A,\ \Gamma_{ab}\cap K\ne\varnothing\}.                \tag{2}
$$

最后的 $\Gamma_{ab}$ 是独立的原 $a,b$ 有序奇边骨架。等式用 $A$ 只依赖单色 $u,v$ 根分量：四端分离时还原 $a,b$ 决定残图的磁权，$A$ 已由揭露记录确定。对固定 $K$，避开它的骨架在删图内逐条未归一权不减，故其未删图避开概率至多为 $G_{H-K}(a,b)/G_H(a,b)$。[原图与删图的逐条骨架权及接触比较](../../critical-3d-ising-lorentzian/work/first-backbone-meeting.md)

在 $A$ 上，如果 $|K\cap A_s(u)|<M$，原生 $u,v$ 根分量中一条由 $u$ 出盒的简单路，在末次离开内层至首达外层的这段给出 $B_{s,M}$。其概率可用单色律上盖。在剩下的事件用 $|K\cap A_s|/M$ 计数。每次在 $x\in K$ 换源，将 $G(u,v)$ 乘该一访的质量变为 $G(u,x)G(v,x)$ 乘两份 $u,x$ 及 $x,v$ 源的权；原完整 $K$ 此时就是两色的共同根 $x$ 的分量。

为撤掉这两条同时锚在 $x$ 的源，不另引第三份观测真空。对确定的目标集 $B$ 记 $E_B=\{C_x\cap B\ne\varnothing\}$，此处 $C_x$ 暂指 $x$ 的并图分量。则

$$
 P^{ux,xv}(E_B)
   \le P^{ux,0}(E_B)+P^{0,xv}(E_B)-P^{0,0}(E_B).                 \tag{3}
$$

在 $x$ 与 $B$ 分离的事件，揭露 $B$ 所碰的全部分量 $L$。两对源各含 $x$，各自的另一端也必须在 $L$ 以外。因此左侧的失败概率正是 $E^{0,0}[\mathbf1_{x\notin L}r_1r_2]$，其中 $r_1=G_{H-L}(u,x)/G_H(u,x)$、$r_2=G_{H-L}(x,v)/G_H(x,v)$，删掉标签时取零。两个单源失败概率各留对应的一个比。$0\le r_i\le1$ 与 $(1-r_1)(1-r_2)\ge0$ 给 (3)。这也是原部分单调性对任意确定目标集的应用。[Aizenman–Duminil-Copin，引理 A.1 和式 (A.13)](https://arxiv.org/html/1912.07973v4#A1.SS1)

取 $B=\Gamma_{ab}$ 再平均。独立裸骨架遇 $u,x$ 源加一份真空的概率至多为原 $a,b$ 与 $u,x$ 两条带源电流并图命中概率的二倍；乘回 $G(a,b)G(u,x)$，恰由 $W(a,b,u,x)$ 上盖。$x,v$ 项同理。这就证明 (1)。这里保留裸 $a,b$ 骨架十分重要，(3) 不会将两份各自额外加有真空的分量碰合直接认成物理四点。[首次相遇比较 (1)](../../critical-3d-ising-lorentzian/work/first-backbone-meeting.md)

## 真正的短磁路费用

给 $u,v$ 源电流另补一份逆温 $\nu<\beta_c$ 的独立空源，记 $m(\nu)=1/\xi_{\exp}(\nu)$，$h_\nu=\log(\beta_c/\nu)$。对任一固定 $x,y$，两色总图只要有至多 $M+2$ 单位步的连接，就按可辨单位与预定次序取一条最短路并沿路换色。选择只看总单位图，因此可逆，付费至多 $e^{(M+2)h_\nu}$。源变成强色 $u,v,x,y$、弱色 $x,y$。四点矩至多一，亚临界轴向超乘性及 MMS 给 $G_{\nu,H}(x,y)\le e^{-m(\nu)|x-y|_\infty}$。在两层边界的 $O(s^4)$ 对端点上求和，得

$$
 G(u,v)P^{uv}(B_{s,M})
       \le C s^4\exp\{(M+2)h_\nu-(s/2-2)m(\nu)\}.                \tag{4}
$$

这只用辅助真空来支付单色短路事件，不对将要研究的相遇另外加一条磁腿。[有限次可辨单位换色](thermal-channel-length.md#有限次可辨单位交换)

在分支 $p_*=3/2$，对每个固定的 $0<\delta<1/2$ 可取 $M_s=\lfloor s^{3/2-\delta}\rfloor$，(4) 的右侧为 $O(\exp[-s^{c_\delta}])$。取 $0<\eta<2\delta/3$，令 $\chi(\nu)=s^{(3/2)(1-\eta)}$。真实温差给 $h_\nu=s^{-(3/2)(1-\eta)+o(1)}$，真实轴向长度为 $s^{1-\eta+o(1)}$。于是 $(M_s+2)h_\nu=o(1)$ 且 $s m(\nu)=s^{\eta+o(1)}$。特别地，重新选根可实际计入接近 $s^{3/2}$ 枚不同的环内顶点。需要更精确的费用时可直接测试 (4) 中实际 $h_\nu,m(\nu)$ 和整数 $M_s$。[端点分支的真实温差和轴向长度](massive-pole-weight.md#两份单粒子权重的收支)

## 最后仍然分离的半径

取原有限自由盒 $H=Q_{\lceil M_0 R\rceil}$，固定大 $M_0$；磁源 $f_R\ge0$ 和相邻有向根 $(u,v)$ 的抽样与[同温局部必经定理 (4)](critical-vacuum-bypass.md#从一枚必经单位发出两条同温臂)相同。有向根和两外端的联合权为 $f_R(a)f_R(b)G(a,u)G(v,b)/Z_{\rm e}$。写 $u_R=\sum_{Q_R}G_c$，$Z_{\rm e}\asymp R^3u_R^2$：上界由磁势 $O(u_R)$，下界在 $f$ 有正下界的一个内盒用六面反射与固定倍率比较。选固定平滑 $\psi\ge f$ 在 $H/R$ 上至少为一，$V_\psi=G_{c,\mathbb Z^3}(\psi_R,\psi_R)\asymp R^3u_R$，$d_\psi=-\kappa_{4,c}(\sigma(\psi_R))/V_\psi^2$。盒内四点由全格逐项上盖。[临界盒方差及六面反射](near-critical-length-amplitude.md) · [四点随耦合的单调性](https://arxiv.org/abs/2207.12247)

选 $s_0\ge8$，$s_j=2^j s_0$，$s_J\asymp R$，$s_J\le R$。令 $E_j=S_{s_j}\setminus S_{s_{j+1}}$（$j<J$），$E_J=S_{s_J}\setminus S_\infty$。这些事件互斥；若发生 $E_j$，记最后分离尺度 $s_{\rm last}=s_j$。在 (1) 只计 $E_j$，将各行乘 $M_{s_j}/q(\lfloor s_j/4\rfloor)$，其中 $q(n)=G_c(ne_1)$。各外壳上的 $G(u,x),G(v,x)$ 均由该轴值上盖。对 $a,b$ 按 $f_R$ 求和并对有向根求和。给定重新选取的两标签 $u,x$，它们的距离只能属于固定数目的上述二幂环；若 $v$ 代替 $u$，也只移动一枚格步。每个 $u$ 仅有六个邻点。因此所有右侧的真实四点质量之和由 $C V_\psi^2 d_\psi$ 上盖，**没有尺度数的因子**。

具体地，若 $p_*=3/2$、$s_0\ge R^\lambda$、$\lambda>0$ 固定，则对上述 $M_s=s^{3/2-\delta}$ 有

$$
 d_\psi\ge \frac{c}{R^3}\sum_{j=0}^J
       \frac{M_{s_j}}{q(\lfloor s_j/4\rfloor)}\Pr_{\rm fused}(E_j)
          -O_{\lambda,\delta,M_0,f}(e^{-R^c}).                      \tag{5}
$$

这里 $c>0$ 在误差中可调小，因 (4) 足以支付体积、温度和端点归一的任意固定幂次。选择略小的 $\delta$ 及轴向幂上盖，亦可用 $s_j^{3-\delta}$ 替代每个权。特别地，半径 $s_0$ 的同温双臂供应由真正的全局分离概率 $\Pr(S_\infty)=\partial_\beta V_{\beta,H}|_{\beta_c}/Z_{\rm e}$ 与 (5) 中这些互斥的外部重连支付。对任意固定 $0<\theta<1$，在 $s_0=\lfloor R^{1-\theta}\rfloor$ 上因此有

$$
 d_\psi\ge \frac{c M_{s_0}}{R^3 q(\lfloor s_0/4\rfloor)}
    \left[\frac{c'}{\epsilon u_R}
            -\frac{\partial_\beta V_{\beta,H}|_{\beta_c}}{Z_{\rm e}}\right]_+
    -O(e^{-R^c}).                                                     \tag{6}
$$

这里 $\epsilon$ 与双臂供应使用同一实际弱温。两条硬铁磁磁腿在远处重连后产生的四点量确实位于分开 $s_j$ 的两个新端上。(5) 允许保留原事件对 $a,b$ 所加的任何位置要求，在右侧只累积这些外端的四点。若 $a,b$ 以及它们同 $u$ 的间距都大于 $3s_j$，四个输出标签均隔开至少 $c s_j$。同一真实有限盒中的全局分离率已经是 $o(1)$，距 (6) 仍差同 $1/(\epsilon u_R)$ 的相对比较。若 $s_0/R\to0$，即使有全部双臂供应的重连，(6) 仍会支付尺度和温差的费用。[临界有限盒热斜率，式 (4)](thermal-window-rigidity.md#有限体积中相邻磁根的热斜率)

在首个尺度 $s=s_0$ 可显式扣除外端的所有近碰。令 $d_\psi^{\rm sep}(s/4)$ 只累计四标签两两 $\ell^\infty$ 距离均至少 $s/4$ 的原格四点，分母仍为同一 $V_\psi^2$。融合抽样中，$a,b,u$ 有任一对相距至多 $3s$ 的概率至多 $C\chi_{Cs}/u_R$。例如固定 $a,v$ 后，$b\in Q_{3s}(a)$ 的 $G(v,b)$ 行和至多 $C\chi_{Cs}$，近区和远区分别由明显的盒包含和 MMS 轴向上盖得到；再对 $a$ 与 $u$ 求另一磁腿的行和，除以 $Z_{\rm e}$ 即可。其余两对相同计费。对保留的外端应用单尺度 (1)，每个重根 $x\in A_s(u)$ 同 $a,b$ 都至少相距 $2s$，所以

$$
 d_\psi^{\rm sep}(s/4)\ge \frac{c M_s}{R^3 q(\lfloor s/4\rfloor)}
 \left[\frac{c'}{\epsilon u_R}
  -\Pr_{\rm fused}(S_\infty)-\frac{C\chi_{Cs}}{u_R}\right]_+
 - O(e^{-R^c}).                                                    \tag{7}
$$

端点分支在 $s=R^{1-\theta}$ 有 $\chi_{Cs}/u_R=R^{-3\theta/2+o(1)}$，此项比双臂供应 $1/(\epsilon u_R)\ge R^{-o(1)}$ 小。若要从此尺度直接推断固定宏观分离，逐记录已有简单障碍：取 $u=(0,0,0),v=(0,1,0)$，第一色是一条由 $u$ 至 $a=(R,0,0)$ 的直路；第二色从 $v$ 沿平行直线到 $(s+1,1,0)$，走一格到 $(s+1,0,0)$，再沿第三轴到 $b=(s+1,0,R)$。在有限自由盒中给这两条路各一单位、其余零，具有正电流权。两路在 $Q_s$ 内分离，却在 $Q_{s+1}$ 内已经重连。要给宏观 $s_{\rm last}$ 分配正概率，需估计原律中此类提前重连的总权。
