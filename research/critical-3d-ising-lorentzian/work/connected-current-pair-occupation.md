# 已接通四端分量的两次真实访问

沿用[稀有四端分量及额外磁腿](connected-current-response.md)的 $U=-\kappa_4/2$、$\delta=U(F^4)$、长腿高度 $h$ 及体源规范。在 $U(S)\ge c\delta$ 的四个平滑外端 $S$ 上，$K_*$ 是两份真有源颜色在四端接通条件下的同一完整分量。下述两访上界保留同一格点重复两次的对角。特别，对任意固定紧体窗 $B$，
$$
               E_*\left[\frac{|K_*\cap RB|}{R^3h}\right]^2\le C_B .
                                                                         \tag{1}
$$
这里左侧是随机归一体积的平方的期望。在正则 $q(R)=R^{-p}\ell(R)$、$1<p<3/2$ 的向后尺度记录上，原格磁核的局部能量也有统一上盖，见 (8)。未假设已接通分量的归一占据具有正下界。

## 先以场的六阶导数保留一枚真标记

在有限自由图用任意两点 $k,l$ 作源加真空，$T$ 为完整源分量，$\Delta_T(i,j)=g(i,j)-g_{H-T}(i,j)$。对实际格点 $w$ 有
$$
 \begin{split}
 g(k,l)E_{kl,0}[{\bf1}_{w\in T}\Delta_T(i,j)
                        +\Delta_T(i,w)\Delta_T(w,j)]
     =g(k,w)U(l,w,i,j)+g(l,w)U(k,w,i,j).                             \tag{2}
 \end{split}
$$
在带源孔的[精确六阶式 (5)](connected-current-response.md#两种实际带源分量的揭示次序)中将四个被微分的槽取 $i,j,w,w$。同站自旋平方为一，故 $U(i,j,w,w)=g(i,w)g(w,j)$，孔内同式按删点补零。又 $\partial_{h_w}^2\log Z=1-(\partial_{h_w}\log Z)^2$，其余四槽微分给 $\kappa_6(k,l,i,j,w,w)/4=\sum_{a\in\{k,l,i,j\}}g(a,w)U(w,\{k,l,i,j\}\setminus a)$。用 $g(k,l)E\Delta_T(x,y)=U(k,l,x,y)$ 消去两项即得 (2)。

固定四个外端 $S=\{1,2,3,4\}$。对其三个配对 $ij\mid kl$，写 $L_{ij\mid kl}(z,w)$ 为原 $ij,kl$ 两源分离，且 $z$ 在 $ij$ 分量、$w$ 在 $kl$ 分量的未归一质量。写 $g_{ij}=g(i,j)$、
$$
  P_{ij\mid kl}(z,w)=g_{iz}g_{zj}g_{kw}g_{wl},\quad
  H_{ij}=g_{iz}g_{jw}+g_{iw}g_{jz},\qquad U_{ij,zw}=U(i,j,z,w).
$$
先揭 $kl$ 分量 $T$，在余图的一访给 $L=g_{kl}E[{\bf1}_{w\in T} g_{H-T}(i,z)g_{H-T}(z,j)]$。以全图减它并用 (2) 为两项付价，得到
$$
 \begin{split}
 0\le P_{ij\mid kl}(z,w)-L_{ij\mid kl}(z,w)
 \le{}& g_{zj}[g_{kw}U(l,w,i,z)+g_{lw}U(k,w,i,z)]\\
      &+g_{iz}[g_{kw}U(l,w,j,z)+g_{lw}U(k,w,j,z)].                    \tag{3}
 \end{split}
$$
同一对局部点 $z,w$ 在这项上盖里始终属于一项四阶亏损；另外两条格腿各接一个外端。

## 四个外端的一色换源及危险平方的抵消

对 $S,0$ 两色总图的每个分量贴独立公平符号。把任一偶槽组 $E$ 在两色间切换，带符号积的未归一期望等于 $g(E)g(S\mathbin\triangle E)$。$g(E)$ 是原偶自旋矩。反向切换总可行，因第二原色的全部源恰是 $E$。四源同簇的未归一质量是 $U_S=U(1,2,3,4)$，此时总图的条件律与任一 $ij,kl$ 配对的物理接通条件律相同。原四源分离的三个可能配对也各有其实际 $ij,kl$ 未归一分离质量。

对每个配对取 $E=\{i,j,z,w\}$ 并求三项和，减去 $E=\{z,w\}$ 的一项。不论在一对中取哪半边，符号积相同，因为四个外标记在每个分量中均为偶数。四源同簇时，要么 $z,w$ 同在 $K_*$，要么它们同在一枚余图中性分量。四源分离时，两个标记在同一分量的项消去，落在两枚不同带源分量的两个方向各留下系数二。因此
$$
 \begin{split}
 &U_S\{P_*(z,w\in K_*)+E_*g_{H-K_*}(z,w)^2\}
 +\sum_{ij\mid kl}[L_{ij\mid kl}(z,w)+L_{ij\mid kl}(w,z)]\\
 &\hspace{20mm}=\tfrac12\left[\sum_{ij\mid kl}g(ijzw)g(klzw)
                                     -g_{zw}g(Szw)\right].            \tag{4}
 \end{split}
$$
$g(ijzw),g(Szw)$ 仍按形式槽取矩。重复 $z=w$ 时所有换色条件和符号计数照样成立。[全部源放一色后的匹配及符号换源](source-strand-occupation.md)

为说明抵消，将 (4) 右侧减去全部 $P_{ij\mid kl}(z,w)+P_{ij\mid kl}(w,z)$。代入 $g(ijzw)=g_{ij}g_{zw}+H_{ij}-2U_{ij,zw}$ 和六矩的二、四、六阶累积量展开，所得差准确是
$$
 \begin{split}
 U_Sg_{zw}^2
 &+g_{zw}\sum_{i\in S}[g_{iz}U(S\setminus i,w)+g_{iw}U(S\setminus i,z)]\\
 &-\sum_{\{i,j\}\subset S} H_{ij}U_{S\setminus\{i,j\},zw}
 +2\sum_{ij\mid kl}U_{ij,zw}U_{kl,zw}
 -\tfrac12g_{zw}\kappa_6(S,z,w).                                    \tag{5}
 \end{split}
$$
纯 Wick 的 $H_{ij}H_{kl}$ 求和时，每项指定哪两枚外腿走 $z$、另两枚走 $w$，恰出现两次。$g_{ij}g_{zw}U_{kl,zw}$ 的项则与六矩中的相应 $4+2$ 分块抵消。

把 (4) 左侧的 $U_S E_*g_{H-K_*}(z,w)^2$ 移到 (5)。新出现的 $U_S(g_{zw}^2-E_*g_{H-K_*}(z,w)^2)$ 至多 $2g_{zw}U_S E_*[g_{zw}-g_{H-K_*}(z,w)]\le g_{zw}\kappa_6(S,z,w)/2$，后一界是[六源分量换序 (4) 与准确系数 (5)](connected-current-response.md#两种实际带源分量的揭示次序)。从而 (5) 的最后一项把这笔平方全额扣清。又 $2U_{ij,zw}\le H_{ij}$，由两种交叉配对的接通率至多一。因此 (5) 的负 $H U$ 和正 $U U$ 的总和也可舍。其余 $P-L$ 逐项用 (3)。特别有一个统一常数使
$$
 \begin{split}
 U_S P_*(z,w\in K_*)\le{}&
  g_{zw}\sum_{i\in S}[g_{iz}U(S\setminus i,w)+g_{iw}U(S\setminus i,z)]\\
 &+C\sum_{\{i,j\}\subset S} H_{ij}U(S\setminus\{i,j\},z,w).
 \end{split}                                                        \tag{6}
$$
这里每个外端在一项中只出现一次，可分别按其平滑磁形状积分。有限自由图先完成所有等式；(6) 右端只用原相关函数，按固定尺度耗尽即可。

## 归一占据在格距处的磁能

对紧窗内的 $z$，平滑磁端有 $g_{iz}\le C\sqrt h$、$U(S\setminus i,z)\le C\sqrt h\,\delta$，后式是同时平移三枚光滑源和真尖端得到的[逐位置预算](connected-current-response.md#一枚实际条件格点的质量)。另一方面，$z,w$ 均在固定窗中独立平均时，$E_{z,w}U(A_i,A_j,z,w)\le C h\delta$，由宽体源的正四阶上盖。对 (6) 在窗中求和、除以 $R^6h^2U_S$，第一行由 $g/h$ 的一次行和支付，第二行由后一个四点界支付，得到 (1)。

再设 $q(R)=R^{-p}\ell(R)$、$1<p<3/2$。取一列二进 $R$，其宽体归一缺口满足
$$
            \delta_s\le (R/s)^\eta\delta_R
          \quad(1\le s\le R,\ s\text{ 为二幂}),                     \tag{7}
$$
$\eta>0$ 可预先固定得任意小。只要 $\limsup_R\delta_R^{1/\log R}=1$，$R^\eta\delta_R$ 的前缀最大记录就给这样的无界子列。原模型在此分支已有[逆对数下界](annular-screening-binder.md)；(7) 此处只需其子幂结论。在这些记录上可全取同一宽源，或在 (1) 的相对幅度条件成立时指定分离源。

设 $\mu_{*,R}=(R^3h)^{-1}\sum_{z\in K_*}\delta_{z/R}$。在任意预定固定紧窗 $B$ 有
$$
 E_*\iint_{B^2}\frac{G(Rx,Ry)}{h}\,d\mu_{*,R}(x)d\mu_{*,R}(y)
                            \le C_B .                                 \tag{8}
$$
更具体地，取 $p<a<3/2$、$2a+\eta/2<3$。在 $|Rx-Ry|_\infty<\epsilon R$ 的部分，(8) 左边至多 $C_B(\epsilon+R^{-1})^{3-2a-\eta/2}$。第一行的贡献在乘 $G/h$ 后由 $(G/h)^2$ 的近对角行和支付。对于第二行在 $s\le1+|z-w|<2s$ 作小盒分割，邻近盒对至多 $C(R/s)^3$ 组；$G(z,w)/h\le C(R/s)^a$。每组将其两枚格点权归一成小盒概率。四槽 Hölder 给其 $U(A_i,A_j,z,w)$ 的两小窗平均至多 $C q(s)\sqrt{\delta_s\delta_R}$，因为每个小窗自己的四槽按格点概率的缺口至多 $C q(s)^2\delta_s$。两小窗的宏观格胞质量各为 $O((s/R)^3)$。故除完规范后这一壳至多 $C(s/R)^{3-2a}\sqrt{\delta_s/\delta_R}$。在 (7) 下从 $s=1$ 几何求和即得。若取 $s=1$，同点也已被 (6) 包含；无需另给零距的核赋连续值。特别，若在这样的同一条件簇中还有某窗的归一质量以正概率大于常数，则在同一批原格记录中可得到有正概率的、用全格磁核度量的正常数放缩容量。此处给出的是二访与能量的上限；已接通稀事件里归一质量的正下界仍需证明。
