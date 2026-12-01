# 融合四端的同一真实分量在直至宏观的许多壳上有磁容量

取近侧磁端 $b,u$，$|b-u|_\infty\le r$；远端 $d,v$ 距 $u$ 为 $R$ 的固定正倍数，与工作壳留余量。设原三维临界最近邻自由态满足 $q(t)=t^{-p}\ell(t)$，$1<p<3/2$，$\ell$ 正慢变。置 $p_0=p(b,d;u,v)$，$K_*$ 为 $bd,uv$ 两份真正有源电流在四端接通条件下的共同完整分量。对 $Cr\le s\le cR$，取以 $u$ 为心的格立方壳 $A_s=Q_{2s}\setminus Q_s$，均匀概率 $\nu_s$。$C,c$ 可依固定远窗余量选取。写
$$
        Y_s=\frac{1}{q(s)}\sum_{z\in A_s}\nu_s(z){\bf1}_{z\in K_*}.
$$
存在几何常数 $c_0,C_0>0$，若 $1-p_0\le c_0$，则对于每一上述壳
$$
             E_*Y_s\ge c_0,\qquad E_*Y_s^2\le C_0 .                \tag{1}
$$
同时，该占据测度的 $G/q(s)$ 能量期望有与壳尺度无关的上界，见下文 (6)。不需假定改变近端到壳上以后仍有高接通率。因此外壳可取固定正比例的 $R$，对每个尺度接通的分量始终是起初同一份 $K_*$。

也可在宏观窗、近侧小壳中抽取物理外端。以 $G(b,d)G(u,v)$ 或上下定常数可比的先验取端，再条件于真实全连，只须用先验平均的 $1-p_0\le c_0$。例如取 $r\le R^k$、$k<(3-2p)/(2-p)$，在宏观宽体归一四点趋零时，原融合定理使这一条件在所有充分大的 $R$ 上成立。[融合端的真实接通率 (1)–(2)](annular-magnetic-survival.md) · [全连分量的一访恒等式 (3)](connected-current-mass.md)

## 从同一真实源孔保留下的两段同时存活

在有限自由图，记 $S=(b,d,u,v)$，$U(S)=-\kappa_4(S)/2=p_0G(b,d)G(u,v)$。独立取 $K\sim Q_{uv}$，即 $uv+0$ 完整源分量，置 $D=H-K$、$\Gamma_{ij}=G_D(i,j)/G(i,j)$，删点处补零。对每个实际 $z$ 有
$$
 U(S)P_*(z\in K_*)\ge
          G(b,z)G(z,d)G(u,v)\,
                   E_K[1-\Gamma_{bz}\Gamma_{zd}].                   \tag{2}
$$
确实在一访恒等式选 $i=b$。首项 $G(b,z)U(z,d,u,v)$ 给出右侧中的 $1-\Gamma_{zd}$。在其余三个非负项里保留 $j=d$；其分离余图正是同一 $uv+0$ 的 $D$，给出 $(1-\Gamma_{bz})\Gamma_{zd}$。[一访恒等式的原分量揭示](connected-current-mass.md#在四源一色记录中只换两个标记)

令 $\lambda_z=G(b,z)G(z,d)/G(b,d)\asymp q(s)$。在 $D$ 中取 $bd+0$ 源分量 $T$，令 $Z=\sum_z\nu_s(z){\bf1}_{z\in T}/\lambda_z$。原一访与两种次序的二访给
$$
 \sum_z\nu_s(z)\Gamma_{bz}\Gamma_{zd}=\Gamma_{bd}E_D Z,
             \qquad \Gamma_{bd}E_D Z^2\le C_1.                     \tag{3}
$$
若 $G_D(b,d)=0$，首式两边及二访左边均取零。第二式的未归一有序上界以 $G(b,z)G(z,w)G(w,d)/G(b,d)$ 及其交换 $z,w$ 的一项支付，两者都至多 $Cq(s)G(z,w)$。除以 $\lambda_z\lambda_w$ 再对 $\nu_s\otimes\nu_s$ 求和，用壳上平均 $G(z,w)\le Cq(s)$ 即得。由 $E_K\Gamma_{bd}=1-p_0$ 及 Cauchy–Schwarz，
$$
 \begin{split}
 E_{K,z\sim\nu_s}[\Gamma_{bz}\Gamma_{zd}]&\le \sqrt{C_1(1-p_0)},\quad\text{从而}\\
 E_{z\sim\nu_s}[p(b,z;u,v)+p(z,d;u,v)]&\ge1-\sqrt{C_1(1-p_0)} .   \tag{4}
 \end{split}
$$
这是在每一枚单独选定的壳上读原孔，不要求其他壳参加平均。将 (2) 除以 $G(b,d)G(u,v)\lambda_z$，由 (4) 得
$$
 p_0 E_*\sum_z\nu_s(z){\bf1}_{z\in K_*}/\lambda_z
                    \ge 1-\sqrt{C_1(1-p_0)} .                     \tag{5}
$$
$\lambda_z\asymp q(s)$ 即证 (1) 下盖。混合外端时，先对未条件的端点按其先验求和；$p_0$ 正是全连条件律的取端密度因子，根号用 Jensen。[余图磁腿的一次与两次访问 (3)–(4)](fused-hole-propagation.md#一次多壳标记外侧续腿的系数为一)

## 原磁能及跨许多壳的首次钟

写 $d\mu_s(z)=\nu_s(z){\bf1}_{z\in K_*}/q(s)$，定义 $\mathcal E_s=\iint [G(z,w)/q(s)]\,d\mu_s(z)d\mu_s(w)$。对同壳 $z,w$，四端已连分量的原二访给
$$
 \begin{split}
  p_0 P_*(z,w\in K_*)&\le C[q(s)G(z,w)+q(s)^2],\\
  p_0 E_*[Y_s^2+\mathcal E_s]&\le C.                               \tag{6}
 \end{split}
$$
在二访式首行，每个近端 $i$ 的 $G(i,z)$ 是 $O(q(s))$，余下三端与 $w$ 的四阶 $U$ 用两跨腿乘积上盖于 $Cq(R)^2$。若 $i$ 是远端，这两个因子分别是 $O(q(R))$、$O(q(s)q(R))$。在该式第二行的两条外腿上，若两槽都来自近端，则剩余两远槽与 $z,w$ 的 $U$ 用两条远近腿上盖于 $Cq(R)^2$。若两槽都来自远端，剩下近端各接 $z,w$，上盖 $Cq(s)^2$。一近一远时余下 $U\le Cq(s)q(R)$。除回 $G(b,d)G(u,v)\asymp q(R)^2$ 即得首行。对该行求和，再分别不乘及乘 $G/q(s)$。正则 $p<3/2$ 给壳上 $G/q(s)$ 的平方行和一致有界，包括 $z=w$，于是得次行。[两访的逐格点上盖 (6)](connected-current-pair-occupation.md#四个外端的一色换源及危险平方的抵消) · [原格二点的平方行和](anomalous-retarded-contact.md)

在 (1) 的单壳上，Paley–Zygmund 给 $P_*(Y_s\ge c_1)\ge c_1$，再以 Markov 使 $\mathcal E_s\le C_2$ 同时有概率至少 $c_1/2$。此时 $\mu_s/Y_s$ 是 $K_*\cap A_s$ 上的概率测度，给实际核 $G/q(s)$ 的容量下界 $Y_s^2/\mathcal E_s\ge c_2$。任取 $M$ 枚上述互不交壳，正容量事件的总数均值至少 $c_1M/2$，总数至多 $M$。所以在同一份原全连分量上，**以概率至少 $c_3$，至少 $c_3M$ 个壳同时有正常数磁容量**。这些常数与各壳的比率、数量及 $R$ 无关。

在每个壳的每个点按 $\nu_s(z)/[M q(s)]$ 开独立 Poisson 钟，其余点无钟。给定真实全连记录，其总有效率是 $M^{-1}\sum_sY_s$。由 (1)、(6) 及 Cauchy–Schwarz，这份总率均值至少 $c_4$，二阶矩至多 $C_4$。故在 $t=1$ 前，$K_*$ 至少得一枚首钟的概率 $\ge c_5$。任一预先指定的壳成为其首钟所在壳的概率至多 $E_*Y_s/M\le C_5/M$。例如取 $M\asymp\log R$，可直接在齐次原临界格看到首钟总质量分散在许多尺度。与 (2) 配合时，首钟仍须辨别实际丢失的是长外段还是内段。式 (4) 支付两段之和；各壳正容量给的是已连条件簇对增广磁腿的命中。对独立裸磁腿的删域损失下界仍应另行建立。[裸磁腿实际命中与同孔删域损失的双向界](connected-current-bare-probe.md)
