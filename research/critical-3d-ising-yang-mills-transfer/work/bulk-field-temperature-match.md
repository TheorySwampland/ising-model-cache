# 无序温度的磁场减半与一枚热键

在三维最近邻单位 Ising 中写 $c=\beta_c$，$v=\chi(\beta,0)$、$\beta(v)=\chi(\cdot,0)^{-1}(v)$，$B_\gamma=\sum_zG_{\gamma,0}(z)^2$。$H_{1/2}(\beta)$ 是 $m_\beta(H)/(Hv)$ 首次降至 $1/2$ 的真实匀场。记 $\mathcal E_\gamma(h)=\partial_\gamma p_\gamma(h)=3\langle\sigma_0\sigma_{e_1}\rangle_{\gamma,h}$，$\Delta\mathcal E_\gamma(h)=\mathcal E_\gamma(h)-\mathcal E_\gamma(0)$。温度导数始终保持无量纲场不变。$\ell_\beta$ 为原无序态九成磁量的立方半径，$M_\beta=\sqrt{\ell_\beta^3u_{\ell_\beta}}$，其中 $u_r=\sum_{Q_r}G_{c,0}$。固定倍改变半径只花固定常数。一列上 $H_{1/2}M_\beta$ 有界就给原场非高斯子列。[真实无序磁场与临界磁量分位 (1)](warm-magnetic-field-scale.md)

## 只支付真实易感率上升一程的热宽

对所有充分大的 $v$ 有
$$
 H_{1/2}(\beta(v))\le
 \frac {C}{\sqrt v}\int_{\beta(v/4)}^{\beta(v)}\sqrt{B_\gamma}\,d\gamma
 \le \frac{C\sqrt{B_{\beta(v)}}}{\sqrt v}
                  [\beta(v)-\beta(v/4)].                              \tag{1}
$$
旧上盖为 $C B_{\beta(v)}^{3/2}/v^{3/2}$。式 (1) 将其中一整份 $B_{\beta(v)}$ 换成真实宽度 $v[\beta(v)-\beta(v/4)]$，可取这两种上盖的小者。[旧场上下界与 Aizenman–Fernández 的使用范围 (1)](../../critical-3d-ising-lorentzian/work/ghost-crossover-scale.md#实场响应的两侧)

令 $S_w(h)=m_{\beta(w)}(h)/h$。一枚普通相邻热键的两种分离配对给 $P_w(h)=\partial_w S_w(h)\in[0,1]$，且 $P_w(h)$ 随 $h$ 非增。在 $H=H_{1/2}(\beta(v))$ 有 $S_v(H)=v/2$。从首次有 $S_{w_0}(H)=v/4$ 的 $w_0\ge v/4$ 起积分，故一组长度至少 $c_0 v$ 的 $w\in[v/4,v]$ 同时有 $S_w(H)\ge v/4$、$P_w(H)\ge1/8$。在这组真实温度及 $H/16\le h\le H/8$，GHS 给
$$
 \chi(\gamma,h)\ge
  \frac{m_\gamma(H)-m_\gamma(h)}{H-h}\ge v/8,\qquad
 \partial_\gamma m_\gamma(h)=h\chi'_\gamma P_w(h)
                  \ge h\chi'_\gamma/8,\quad \gamma=\beta(w).          \tag{2}
$$
以 $\chi'_\gamma=\partial_\gamma\chi(\gamma,0)$ 记零场热斜率。[真实单键的热保留率 (1)–(2)](field-work-flow.md)

Aizenman–Fernández 的抽键不等式保留真实一次热项。在任意允许的键密度 $0\le p\le c_1$ 下，它给
$$
 -\partial_h\chi(\gamma,h)\ge
 T_{\gamma,h}\left[
 p\gamma\,\partial_\gamma m_\gamma(h)
 -C p^2\gamma^2\,\frac{m_\gamma(h)^2}{h}B_\gamma\right],
 \qquad T_{\gamma,h}\ge\chi(\gamma,h)^2 .
$$
原一次项来自稀释集合中的一枚热标，二次项来自两枚不同热标。在上述温带 $m_\gamma(h)\le hv$、$\chi'_\gamma\le6v^2$ 且 $B_\gamma\ge1$。取 $p$ 为 $\chi'_\gamma/(v^2B_\gamma)$ 的充分小固定倍数，由 (2) 得 $-\partial_h\chi(\gamma,h)\ge c_2 h(\chi'_\gamma)^2/B_\gamma$。对规定剂量区间积分，左端至多 $v$，故 $H\chi'_\gamma\le C\sqrt{v B_\gamma}$。再用 $dw=\chi'_\gamma d\gamma$ 在上述长度至少 $c_0v$ 的集合积分，即得 (1)。所有场都在同一张真实均匀暖图中。[抽键一次、二次项 (5.41)–(5.51)](https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf#page=46) · [保留热导数与可选保护距离的推导 (5)–(6)](field-work-flow.md#等磁化线上去掉内泡)

(1) 可保留该推导中的真实外泡。以 $\Gamma_{\gamma,h}(l)$ 表删去场端分量后、按余图磁行和平方偏置的远腿和，即所引文 (5)。在 (2) 的同一组温度上可将 $B_\gamma$ 换为
$$
 \mathcal B_\gamma(H)=
 \left[\frac1{H^2}\int_{H/16}^{H/8}
 \frac{h\,dh}{\inf_{l\ge0}\max\{(1+l)^3\chi'_\gamma/v^2,\,
                                  \Gamma_{\gamma,h}(l)\}}\right]^{-1}
                                                                        \tag{3}
$$
至多改一个固定乘数。理由是在各 $h$、各整数 $l$ 可把相邻两热标排开 $l$ 格，允许的密度上限为 $c_1/(1+l)^3$。在该范围优化 $p$ 再沿 $h$ 积分即得 (3)，也可与裸 $B_\gamma$ 取小。在正对数幂、$v\asymp u_{\ell_\beta}$ 且 $B_\gamma\asymp B_{\beta(v)}\asymp (u_{\ell_\beta}^2/\ell_\beta^3)\log\ell_\beta$ 的这段热历程，用整泡的 (1) 右端乘 $M_\beta$ 至少为 $c\sqrt{\log\ell_\beta}$，因为 $v[\beta(v)-\beta(v/4)]\ge1/2$。单用整泡不能判定这条历程的半值场在分位单位下有界。

## 从临界等温线向无序侧传回一笔固定比例

固定待测磁化 $0<x<1$。$h_\gamma(x)$ 为均匀磁化等于 $x$ 的逆场，$I_\gamma(x)=\int_0^x h_\gamma(y)\,dy$ 为真实固定磁化自由能。以 $r=1/\chi(\gamma,0)$ 参数化无序轴，写 $\gamma(r)=\beta(1/r)$，$Y(r)=2I_{\gamma(r)}(x)/x^2$，$Y(0)=2I_c(x)/x^2$。定义可由一枚正场键与同温零场热斜率读取的
$$
 \rho_\gamma(h)=\frac{2\Delta\mathcal E_\gamma(h)}
                       {h^2\chi'_\gamma}\in[0,1].
$$
取值范围来自 $\partial_h\mathcal E_\gamma(h)=h\chi'_\gamma P_{\chi(\gamma,0)}(h)$。从 Legendre 变换直接得到
$$
 \frac{dY}{dr}=
 \frac{2\,\Delta\mathcal E_{\gamma(r)}(h_{\gamma(r)}(x))}
      {x^2r^2\chi'_{\gamma(r)}},\qquad
 h_{\gamma(r)}(x)\ge xY(r),\qquad
 Y(0)\ge h_c(x/2)/x .                                                  \tag{4}
$$
第二式用逆等温线凸性，第三式只需在 $[x/2,x]$ 上用单调性。零场与定磁化压强都按每站取值，故被积能量恰为同一枚近邻键乘三。可先在紧无序温度区间求导，临界端用正实场的唯一性和临界自由压强的连续性取极限。

给定目标 $r_1=1/v$。选定 $0<r_0<r_1$ 满足 $Y(0)\ge2r_0$。若在整段 $r_0\le u\le r_1$ 有
$$
   4\int_{r_0}^{u}\rho_{\gamma(s)}(2xs)\,ds
                     \ge 2u-Y(0),                                    \tag{5}
$$
则在原目标温度有真正的减半，
$$
          H_{1/2}(\beta(v))\le 2x/v .                                 \tag{6}
$$
确实将 (4) 右侧的实际场先降至 $xY(r)$，所得右侧随 $Y$ 非减。在比较曲线 $2r$ 上其值等于 $4\rho_{\gamma(r)}(2xr)$。函数 $Y(0)+4\int_{r_0}^u\rho_{\gamma(s)}(2xs)\,ds$ 由 (5) 处处在 $2u$ 以上，由一维微分比较又在 $Y(u)$ 以下。右侧在紧正 $r$ 段对 $Y$ 局部 Lipschitz，等号也允许。因此 $h_{\beta(v)}(x)\ge2x/v$，在确切场 $2x/v$ 有 $m_{\beta(v)}(2x/v)\le x$。若 $Y(0)\ge2r_1$，无需温段已由 (4) 得 (6)。

例如 $r_0=h_c(x/2)/(4x)$ 只需临界单边等温线的一点，且 $Y(0)\ge4r_0$。整段都保住 $\rho_{\gamma(s)}(2xs)\ge1/2$ 就足够，(5) 还允许此前的盈余支付部分较低的热响应。取 $x=T v/M_\beta$、$T$ 先固定，一条实际温列满足 (5) 就由 (6) 返回临界原场。反之，在这枚规定剂量没有减半时，必有 $u\in(r_0,r_1]$ 使 $\int_{r_0}^{u}[1-\rho_{\gamma(s)}(2xs)]\,ds>(u-r_0)/2$。读数沿零场逆易感率取权，允许差额出现在更靠近临界的温度。旧的单侧等温线或总热容弦分别只控制 (4) 的起点或一项零场热价。[在真实逆等温线上消去线性热质量 (8)–(9)](field-work-flow.md#等磁化线上去掉内泡) · [任意温度弦的纯零场压强界 (4)–(6)](thermal-magnetic-block-cost.md)

在与目标易感率相邻的一段，还有相反方向的检验。取 $v_0=\theta v$，$0<\theta<1$ 固定。在所有 $\gamma\in[\beta(v_0),\beta(v)]$ 只施处方场 $x/\chi_\gamma$，设
$$
 \mathcal L=
 1-\frac{2\int_{\beta(v_0)}^{\beta(v)}
         \Delta\mathcal E_\gamma(x/\chi_\gamma)\,d\gamma}
        {x^2(1/v_0-1/v)}\in[0,1].
$$
在最终一枚实际场，有
$$
 1-\frac{m_{\beta(v)}(x/v_0)}{(x/v_0)v}
                  \ \ge\ \theta(1-\theta)\mathcal L .                 \tag{7}
$$
写 $f(w,h)=w-S_w(h)$，它随 $w,h$ 皆非减，前者因 $P_w(h)\le1$。设 $P(w)=x^2/(2w)-[p_{\beta(w)}(x/w)-p_{\beta(w)}(0)]$。据 GHS 有 $0\le 2P(w)/x^2\le f(w,x/w)/w^2$。沿指定曲线求导并积分，$\mathcal L(1/v_0-1/v)$ 恰为 $2[P(v)-P(v_0)]/x^2+2\int_{v_0}^v f(w,x/w)dw/w^3$。每个 $f$ 至多为 $f(v,x/v_0)$，合计至多 $f(v,x/v_0)/v_0^2$，即 (7)。所以在同一相邻温段，键能响应的正份额缺失已强迫真割线损失正份额。若全高斯，取 $a=\lceil\xi_{\rm ax}(\beta)\rceil$、$x=T v/\sqrt{a^3u_a}$，则已知的全温场割线 (3) 迫使该段的 $\mathcal L\to0$，而使 (5) 失效的缺口仍可在更大的真实易感率上出现。要从 (7) 的一个较小固定份额回到原场，磁量分位须覆盖这个精度：可用上述指数长度，或用相应提高的固定分位。九成分位本身足以用于本文中真正降到一半的 (1)、(6) 及 (8)。

在全高斯假设下还能指明 (5) 必须在哪里失效。写 $a(w)=\lceil\xi_{\rm ax}(\beta(w))\rceil$、$U(w)=\sqrt{a(w)^3u_{a(w)}}/w$。剩余端点有 $u_a=a^{3/2+o(1)}$、$a(w)=w^{2/3+o(1)}$，故 $U(w)=w^{1/2+o(1)}$。长度的下界来自一个固定倍 $a(w)$ 立方已包住九成暖磁量；上界由真实锐长度的 Simon–Lieb 指数迭代给出。对每个充分大的 $v$，取 $x=T/U(v)$、$T>0$ 固定、$r_0=h_c(x/2)/(4x)$。存在真正的 $w_*=w_*(v)$ 满足
$$
 v<w_*\le\frac{4x}{h_c(x/2)}=v^{1+o(1)},\qquad
 \int_{w_*}^{4w_*}
     [1-\rho_{\beta(w)}(2x/w)]\,\frac{dw}{w^2}
                          \ge\frac{1}{4w_*}.                         \tag{7a}
$$
在目标温度 $\beta(v)$，场 $2x/v$ 乘当温 $\sqrt{a(v)^3u_{a(v)}}$ 恰为 $2T$，已证的真割线趋于线性。故 $h_{\beta(v)}(x)<2x/v$、$Y(1/v)<2/v$。而 $Y(r)\ge Y(0)\ge4r_0$，所以 $r_0<1/v$。从 $r_0$ 起 $Y(r)-2r$ 首次到零的 $r_*=1/w_*$ 严格小于 $1/v$。此前实际逆场至少 $2xr$，(4) 给 $2r_*\ge Y(0)+4\int_{r_0}^{r_*}\rho_{\gamma(s)}(2xs)\,ds$。所以这段上的 $1-\rho$ 积分至少 $r_*/2$。去掉 $s<r_*/4$ 至多损失 $r_*/4$，其余部分都在 (7a) 的温带内。上端所用的 $h_c(x/2)=x^{3+o(1)}$ 来自同一剩余端点的临界等温线。[两条坐标轴与锐长度的端点](../../critical-3d-ising-lorentzian/work/critical-field-alternative.md)

在 (7a) 上用 (7)，将 $x$ 换为 $2x$、$v_0=w_*$、$v'=4w_*$。此时 $\mathcal L\ge1/3$，故终温 $\beta(v')$ 在场 $h=2x/w_*$ 的真割线至少损失 $1/16$。用这同一温度、同一场、$b=a(v')$，取固定大倍 $Cb$ 使磁窗捕获损失所需的零场磁量，再用暖四阶的两个上盖，得到
$$
      8T\frac{U(4w_*)}{U(v)}
          =h\sqrt{b^3u_b}\ \ge\ c_1 d_{Cb}^{-1/4}.                  \tag{7b}
$$
只需判定一个温度端点时还有直接比较。令 $w^\dagger=x/h_c(x/2)$，在 $h=h_c(x/2)$ 有 $m_{\beta(w^\dagger)}(h)\le m_c(h)=w^\dagger h/2$，所以 $xU(w^\dagger)$ 的一列有界上盖已足够。(7a)–(7b) 把固定比例的磁损落实到一段实际单键热损，其起点满足 $v<w_*\le4w^\dagger$。若要给两实际温段的间隔也定价，对任意固定 $p>1/2$ 取无界纪录 $v$，使 $U(w)\le2U(v)(w/v)^p$ 对全部 $w\ge v$ 成立；这样的 $v$ 可在相继远去的尾部对 $U(w)/w^p$ 取一半上确界。于是 $w_*/v\ge c_{p,T}d_{Cb}^{-1/(4p)}\to\infty$，而 $w_*/v\le4x/[vh_c(x/2)]$。这里是针对指数长度和匀场归一所选的纪录，(7a)–(7b) 本身适用于每个大 $v$。[固定磁损份额与真实指数长度](warm-magnetic-field-scale.md#只读两个实场的磁两点)

## 一项纯零场自由盒的减半证书

取横宽 $L=K\ell_\beta$ 的真自由立方，$K$ 充分大且固定，$N$ 为站数，$V$ 是其总自旋 $S$ 的零场方差，$v_Q=V/N$。对暖零场普通 FK 的各真簇记体量 $n_i$。若沿一列温度，以趋一概率可挑一组整簇 $J$ 满足
$$
      \sum_{i\in J}n_i\le C_0 V/M_\beta,\qquad
      \sum_{i\notin J}n_i^2\le V/8 ,
                                                                        \tag{8}
$$
则 $H_{1/2}(\beta)\le T/M_\beta$，$T$ 可取任一充分大的固定 $T\ge32C_0$。

对距各面至少 $2\ell_\beta+2$ 的 $x$，将 $y\in x+Q_{\ell_\beta}$ 的两点从全格限到真盒。六面反射的像点落在六个互不相交的小盒，均在 $x+Q_{\ell_\beta}$ 外，总损失不超过 $0.1v$。取 $K$ 使深站比例足够大，即有 $v_Q\ge3v/4$。把全格铺满这些自由盒再逐边恢复，绝对亏损 $v-m_\beta(H)/H$ 逐键非减。这是同一热键的有场分离权至多为零场分离权，逐条恢复亦适用于不均匀的中间图。故全格绝对亏损至少为 $v_Q-E_{Q,H}S/(NH)$。[自由盒六面镜像](../../critical-3d-ising-lorentzian/work/free-cylinder-variance.md) · [逐键热响应的删分量表示](field-work-flow.md#从一对相邻磁根读取场费用)

设 $H=T/M_\beta$。给定同一零场 FK 后，符号配分 $\mathcal Z=\prod_i\cosh(Hn_i)$。在 (8) 的事件上 $\log\mathcal Z\le H^2 V(C_0/T+1/16)$。坏事件上的增压至多 $C_T H^2V\sqrt{\Pr({\rm 坏})}$：条件 Jensen 用 $\cosh(HS)-1$ 的二矩控制 $\mathcal Z-1$，零场 $S/\sqrt V$ 的 GHS 次高斯上盖给 $\|\cosh(HS)-1\|_2\le C_T H^2V$。这里 $H^2V\le C_{T,K}$，因 $v_Q\le v\le C u_{\ell_\beta}$。整个估计在 $V/M_\beta^2$ 很小时仍是相对估计。于是 $2\log E\mathcal Z/(H^2V)\le1/4+o(1)$。真盒的 GHS 割线满足 $E_{Q,H}S/(HV)\le2\log E\mathcal Z/(H^2V)$。将该损失送回全格，得到至少 $(3/4)(3/4-o(1))v>v/2$，证 (8)。这项实测所需的是承担平方体量的一批普通未着色簇的总体量。它允许其余热历程、正场 FK 开边和临界等温线各有独立的振幅。
