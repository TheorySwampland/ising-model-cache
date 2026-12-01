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
若 $G_D(b,d)=0$，首式两边及二访左边均取零。第二式的未归一有序上界以 $G(b,z)G(z,w)G(w,d)/G(b,d)$ 及其交换 $z,w$ 的一项支付，两者都至多 $Cq(s)G(z,w)$。除以 $\lambda_z\lambda_w$ 再对 $\nu_s\otimes\nu_s$ 求和，用壳上平均 $G(z,w)\le Cq(s)$ 即得。第二式对每张 $D$ 都有同一常数。因此先在逐孔 Cauchy–Schwarz 后对所有壳取上确界，最后才用 $E_K\Gamma_{bd}=1-p_0$，有
$$
 \begin{split}
 \sup_{Cr\le s\le cR}\sum_z\nu_s(z)\Gamma_{bz}(K)\Gamma_{zd}(K)
      &\le\sqrt{C_1\Gamma_{bd}(K)},\\
 E_K\sup_{Cr\le s\le cR}\sum_z\nu_s(z)\Gamma_{bz}(K)\Gamma_{zd}(K)
      &\le\sqrt{C_1(1-p_0)},\\
 E_{z\sim\nu_s}[p(b,z;u,v)+p(z,d;u,v)]&\ge1-\sqrt{C_1(1-p_0)} .   \tag{4}
 \end{split}
$$
前两行允许看过 $K$ 后再选壳，或把任意份壳的费用合成一个依赖于 $K$ 的概率混合，只收一次右侧。每壳内的选点律也可依同一 $K$，若它逐点至多 $B\nu_s$，只需把右边乘 $B$。末行使用确定的壳先验，从而两段分别保持原有源电流的归一。下节将三行的平方根界都加强为只带一个对数的界。将 (2) 除以 $G(b,d)G(u,v)\lambda_z$，由 (4) 得
$$
 p_0 E_*\sum_z\nu_s(z){\bf1}_{z\in K_*}/\lambda_z
                    \ge 1-\sqrt{C_1(1-p_0)} .                     \tag{5}
$$
$\lambda_z\asymp q(s)$ 即证 (1) 下盖。混合外端时，先对未条件的端点按其先验求和；$p_0$ 正是全连条件律的取端密度因子，根号用 Jensen。[余图磁腿的一次与两次访问 (3)–(4)](fused-hole-propagation.md#一次多壳标记外侧续腿的系数为一)

## 罕见原分离率只付一次对数

写 $\Phi(t)=t\log(e/t)$，$\Phi(0)=0$。(4) 前两行的上界可分别换为 $C\Phi(\Gamma_{bd}(K))$、$C\Phi(1-p_0)$，(4) 末行及 (5) 中减去的误差同改为 $C\Phi(1-p_0)$。具体地，每一张 $D$、每个上述壳、每个整数 $m\ge1$ 都有
$$
                \Gamma_{bd}E_D Z^m\le C^m m!.                     \tag{5a}
$$
为证，固定 $m$ 个可重复的形式标记。要求它们全在 $bd+0$ 源分量的权，上盖于源簇取正号、余簇独立贴公平符号后所有标记的符号乘积期望：符号平均正好是每个中性分量携偶数标记的指示。乘回 $G_D(b,d)$ 后，换色使该上盖在 $m$ 为偶数时等于 $g_D(z_1,\ldots,z_m)g_D(z_1,\ldots,z_m,b,d)$；在 $m$ 为奇数时等于 $g_D(z_1,\ldots,z_m,b)g_D(z_1,\ldots,z_m,d)$。这里 $g_D$ 是相应自旋矩。用 Wick 上盖两个因子，将每一项的格腿上盖于全图。两配对之并是一条从 $b$ 到 $d$ 的开链和若干长度至少二的偶圈，每个标记恰以度二出现。配对项数为偶 $m$ 时的 $(m-1)!!(m+1)!!$，奇 $m$ 时为 $(m!!)^2$，均至多 $C^m m!$。[原有源分量贴号的精确换色式 (1)](source-strand-occupation.md#一条真实磁腿上的有序访问权)

按 $\nu_s(z_i)/\lambda_{z_i}$ 逐标记求和。在格点概率 $\nu_s$ 上，核 $G(z,w)/q(s)$ 由一次行和给算子范数 $\le C$，由平方行和给 Hilbert–Schmidt 范数 $\le C$。每个长 $l\ge2$ 的圈积分从而至多 $C^l$，用一次平方迹及其余算子范数即可。开链若有标记，第一格腿至多 $Cq(s)$、最后格腿至多 $CG(b,d)$，链上每个内部行和用一次范数就付清。若开链无标记，直接为 $G(b,d)$。因而每份配对积分除以 $G(b,d)$ 后至多 $C^m$，给 (5a)。

由 (3)、(5a)，固定余图中 $\sum\nu_s\Gamma_{bz}\Gamma_{zd}
\le C m\Gamma_{bd}^{1-1/m}$。对 $\Gamma_{bd}>0$ 取 $m=\lceil\log(e/\Gamma_{bd})\rceil$；所得 $C\Phi(\Gamma_{bd})$ 在取壳上确界前已独立于 $s$。最后 $\Phi$ 递增且凹，因此可对 $K$ 及随机外端用 Jensen。此式在任意多壳中都保留同一旧腿的实际剩余磁权。

## 两枚大小可相差任意多倍的壳共用同一个孔

在任意 $D$，$bd+0$ 的真正源分量 $T$ 还有逐点的两访下界
$$
    G_D(b,d)P_D(z,w\in T)\ge G_D(b,z)G_D(z,w)G_D(w,d).             \tag{5b}
$$
先在标记 $z$ 换色，所保留的总电流律成为两股 $bz,zd$ 真有源颜色，乘磁权 $G_D(b,z)G_D(z,d)$。它们在重复的实际端 $z$ 已经接通。将原四端一访下界用于形式槽 $S'=(b,z,z,d)$，要求该全连分量访问 $w$，取被替换槽为 $d$。$U_D(b,z,z,w)=G_D(b,z)G_D(z,w)$ 给右侧。标签或端点重合时同式逐形式槽有效。[原已连分量的一访下界 (1)](connected-current-mass.md)

固定全图 $K$ 后，对任意 $Cr\le s\le t\le cR$ 独立取 $z\sim\nu_s,w\sim\nu_t$，记相应算子为 $\iint_{s,t}$。无论 $t/s$ 多大，$G(z,w)\ge c_6q(t)$，而 $G(b,z)\asymp q(s)$、$G(w,d)\asymp G(b,d)$。故 (5b) 除开三条全图腿并积分，给余图中
$$
 \iint_{s,t}\Gamma_{bz}\Gamma_{zw}\Gamma_{wd}
       \le C\Gamma_{bd} E_D[Z_s Z_t]
       \le C\Psi(\Gamma_{bd}),\qquad
                  \Psi(x)=x[\log(e^2/x)]^2,\quad \Psi(0)=0 .       \tag{5c}
$$
其中 $Z_s,Z_t$ 在同一 $D$ 的同一份 $bd+0$ 源分量上读取。最后一步先用 Cauchy–Schwarz 将二阶积上盖于各自二阶矩的几何均值，再用 (5a) 的 $m$ 阶矩。得到 $Cm^2\Gamma_{bd}^{1-2/m}$，取 $m=\lceil\log(e^2/\Gamma_{bd})\rceil$ 即可。于是 $E_K\sup_{s\le t}\iint_{s,t}\Gamma_{bz}\Gamma_{zw}\Gamma_{wd}\le C\Psi(1-p_0)$，因为 $\Psi$ 在 $[0,1]$ 递增且凹。可先看过整张孔再选两壳；壳内两点虽可用受 $B\nu_s\otimes\nu_t$ 上盖的联合位置律，(5c) 右端仅乘 $B$。

例如仍在同一 $K$ 中，若要改读 $(\int\nu_s\Gamma_{bz})(\int\nu_t\Gamma_{wd})$，相对于 (5c) 至多另付 $\iint_{s,t}(1-\Gamma_{zw})$。确定两壳时，后者的期望恰为 $E_{z,w}p(z,w;u,v)$。同壳或相邻壳的三枚近端可在以 $s$ 为尺度的宽盒中抹平，由三近一远估计控制；任意相距多壳或依孔选取的这一项仍保留原先验与相应的偏置。[三枚局部体端与一枚任意远端 (7)](annular-screening-binder.md#三枚局部体端与一枚任意远端)

还可让同一原孔承载趋于无穷的标记段数。每相邻两壳半径至少相差预定大倍数，如 $16$；首末壳各给近端与远端同样余量。给定 $K$ 后任选 $s_1<\cdots<s_m$，独立取 $z_i\sim\nu_{s_i}$，令 $z_0=b,z_{m+1}=d$，$I_m(K)=E_{\boldsymbol z}\prod_{i=0}^m\Gamma_{z_i z_{i+1}}(K)$。逐孔及取壳序列上确界后分别有
$$
 \begin{split}
 I_m(K)&\le\min\{1,C^m\Gamma_{bd}[\log(e/\Gamma_{bd})]^m\},\\
 E_K\sup_{s_1,\ldots,s_m} I_m(K)
       &\le\min\{1,C^m\sigma[m+\log(e/\sigma)]^m\},\qquad
                            \sigma=1-p_0 .                           \tag{5d}
 \end{split}
$$
实际图上逐段的 $\Gamma$ 都取同一个 $D=H-K$。固定外部标记先积分最内的 $z_1$，(5a) 给至多 $C\Phi(\Gamma_{b z_2})$；$m=1$ 时取 $z_2=d$。与剩余每个 $[0,1]$ 因子的积合并，利用 $L\Phi(t)\le\Phi(Lt)$、$0\le L\le1$，再对外部标记用凹性，得到 $I_m\le C\Phi(I_{m-1})$，余下的半径相继仍满足几何要求。若预期上界 $C^m t[\log(e/t)]^m<1$，前一步的相应上界介于 $t$ 与一之间，所以向 $\Phi$ 再送一次只添 $\log(e/t)$ 因子，证明第一行；其余情形用 $I_m\le1$。函数 $t[m+\log(e/t)]^m$ 在 $[0,1]$ 上递增且凹，故先取所有合格半径序列的上确界再用 Jensen，即得第二行。这允许 $m\to\infty$ 且 $m\log\log(e^e/\sigma)=o(\log(1/\sigma))$ 时，所有规定段的删域磁权同时存活的乘积均值仍趋零。

若各壳预先选定，每段可单独恢复自己的两份真有源颜色。由 $1-\prod_i t_i\le\sum_i(1-t_i)$，
$$
 \sum_{i=0}^{m}E_{\boldsymbol z}p(z_i,z_{i+1};u,v)
       \ge 1-C^m\sigma[m+\log(e/\sigma)]^m .                       \tag{5e}
$$
这给任意合格半径串上的原接通率，仍留待定位承担损失的实际段。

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
