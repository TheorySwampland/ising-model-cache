# 一条真实磁骨架首抵平面后，其前方可见的增广占据

假设 $G(x)\asymp(1+|x|)^{-1}$。从一张内部切面的负侧出发，按一枚预定的正光滑体源 $V$ 给另一侧的远端加权，抽一份原有源电流和一份独立原真空。记 $K$ 为它们的标记分量。逐边揭示第一色的有序奇骨架，直到它第一次抵达该面，尖端记为 $z$。若 $z$ 位于预定的宏观有界圆盘，则**给定任何可行的完整首抵前缀**，在 $z$ 前方距离和半径均为 $\epsilon R$ 量级的一枚小球 $B_z$ 内仍有
$$
      P\big\{|K\cap B_z|\ge c_\epsilon R^2\mid\text{首抵前缀}\big\}
                         \ge c_\epsilon>0 . \tag{1}
$$
这是原磁腿自动选出的内部点，允许真实前缀此前在负半空间任意游走。$V$ 的支持在正侧，与切面至少相距 $dR$；其总格点权为一，各点权至多 $C/R^3$，形状和 $d$ 固定。结论使用足够小且先固定的 $\epsilon>0$。右侧概率是在看完前缀后对同一次试验的其余部分取的。量纲 $R^2$ 在此正是增广磁腿的占据尺度。

## 把真实前缀与真空的两张图放回同一试验

固定前缀 $\alpha$，$A$ 为它的全部顶点（包括 $z$），$I$ 为此前检查的键。每枚 $I$ 键至少有一个端点在 $A$。置 $D=H-I$，$H$ 为原图。已走过的奇键将 $A$ 连成一片。条件于该前缀，未检查的第一色是 $D$ 上从 $z$ 到 $V$ 的原电流，未来端点 $b$ 的条件权正比于 $V(b)G_D(z,b)$。第二色仍为 **$H$ 上**的一份独立真空。这个不对称不能通过假设整份单电流随增键随机单调来处理。[有序前缀的精确权](first-backbone-meeting.md)

对任意预定探测集 $M$，有如下可用的单向比较：
$$
 P\{K\cap M\ne\varnothing\mid\alpha\}
       \ \ge\ P^{zV,\varnothing}_{D,D}\{K_D\cap M\ne\varnothing\}.
                                                               \tag{2}
$$
若 $A\cap M\ne\varnothing$，左侧为一。否则先固定 $b$。在残余有源图 $D$ 和任一逐步恢复的真空图 $J$ 上，从 $M$ 揭示与它相接的**全部**两色分量，顶点并为 $C$。在它们仍未碰 $A$ 的事件上，$b$ 也在外面，因为第一色自身连接 $b,z$。固定 $C$ 的内部电流，跨界键必须全为零。对于 $D\to H$ 恢复的每枚蓝键，由于该键触 $A$，它不可能在 $C$ 的内部；若它从 $C$ 跨出，则零重数的权为一。因此蓝图耦合的全部依赖均在无源比 $Z_{J-C}/Z_J$ 中。每恢复一枚键，该比值不增，由 GKS 对其对数求导即得。红图一直固定，端点条件权也固定。所以 $P^{zb,\varnothing}_{D,H}(A\not\longleftrightarrow M)\le P^{zb,\varnothing}_{D,D}(A\not\longleftrightarrow M)$。将 $A$ 以实际已走过的前缀连起，并在小图中只要求 $z\in A$ 能到 $M$，就得到 (2)。固定有限图证明后按给定有限前缀作自由耗尽。这是对触前缀的那些键的比较；同一方法的无源分量定价见已有的双电流单调性证明。[Duminil-Copin、Lis、Qian，引理 3.2](https://arxiv.org/html/2107.12880#S3.SS2)

## 从干净的前半空间支付磁腿

先取 $r=\epsilon R$。令 $B_z$ 以 $z+2r e_3$ 为心、半径 $r/4$，可改变固定的内部比例。所有已检查键均在旧半空间或其边缘一格；$B_z$ 与 $V$ 都在完全保留的前半空间内。由自由盒内部二点下界和全格 Coulomb 上界，对 $x\in B_z$、$w\in\operatorname{supp}V$ 有
$$
     c_\epsilon/R\le G_D(x,w)\le C/R,\qquad
       \sup_u\sum_w V(w)G_D(u,w)\le C/R . \tag{3}
$$
第一式用一个位于前半空间的固定长宽比自由长方体，或有限串有内部余量的自由盒连接这两个窗口。两窗保持宏观分离。第二式由全格 $1/(1+|x|)$ 上盖及体源格权直接求和。[自由内盒下界和中间访问式 (2)](interior-point-correlation.md)

记 $f(x)=G_D(z,x)$、$g(x)=G_D(x,V)$、$F=G_D(z,V)>0$。以 $V$ 的权在上述中间访问式中连接 $z,x$。分子至少为 $(c_\epsilon F/R)^2$。分母至多为 $C F/R^2$，因为 $G_D(w',x)\le C/R$，而在 $V$ 上求 $G_D(w,w')$ 的加权行和也至多为 $C/R$。因此
$$
                       f(x)\ge c_\epsilon F,\qquad x\in B_z . \tag{4}
$$
此处无需知道尖端到远端的余图磁腿 $F$ 自己相当于表面还是体二点。对同图续腿加真空的标记簇 $K_D$ 置 $N=|K_D\cap B_z|$。一访与两访问公式给
$$
 EN=F^{-1}\sum_{x\in B_z}f(x)g(x)\ge c_\epsilon R^2,\qquad
 EN^2\le 2F^{-1}\sum_{x,y\in B_z}f(x)G_D(x,y)g(y)
                      \le C_\epsilon R^2 EN . \tag{5}
$$
最后一步用 (3)、$\sup_x\sum_{y\in B_z}G_D(x,y)\le C r^2$。故同图试验有正常数概率取得 $c_\epsilon R^2$ 的占据。[原有限图的两访上盖，附录 A.2](https://arxiv.org/html/1912.07973v4#A1.SS2)

将 (2) 中的 $M$ 独立取为 $B_z$ 中按 $1-e^{-1/R^2}$ 入选的点集，(5) 使 $E[1-\exp(-|K\cap B_z|/R^2)\mid\alpha]\ge c'_\epsilon>0$。因 $1-e^{-u}\le\mathbf1_{u>\eta}+\eta$，取 $\eta=c'_\epsilon/2$ 就是 (1)。该结论指计到的点在原标记簇中；连接它们到 $z$ 的路径可以暂时离开球。

## 原方差记录上的结论

固定 $\epsilon>0$ 时，(1) 实际在本单元的**全部 SQ 记录**成立，阈值按该尺度自己的占据单位改为 $c_\epsilon R^3h_R$，其中 $h_R=G(16Re_1)$。这里无需 Coulomb 幂律或高斯反设。在前方有宏观余量的两个固定小窗间，自由内盒给 $c_\epsilon h_R\le G_D(x,w)\le C_\epsilon h_R$。SQ 全格行和 $\chi_{C R}\le C R^3h_R$，且 $V$ 每站至多 $C/R^3$，所以 $\sup_i G_D(i,V)\le C h_R$。用这些量逐项替代 (3) 中的 $R^{-1}$，(4) 的相对常数下界原样成立。于是在 (5) 中得到 $EN\ge c_\epsilon R^3h_R$、$EN^2\le C_\epsilon R^3h_R\,EN$。相同的逐探测集比较与独立稀标传给全图真空。这里的球半径是先固定的宏观比例；不同 $\epsilon$ 的常数不作一致断言。[SQ 内外尺度的原预算](ordered-packet-supply.md) · [任意固定内窗的真实自由二点](interior-point-correlation.md)

## 半径缩小时的费用

只用双侧 Coulomb 界，还能给 $1\ll r\le\epsilon_0 R$ 一个统一的幂次版本：存在固定的 $C,B>0$，使
$$
 P\!\left\{|K\cap B_z|\ge C^{-1}r^2(r/R)^B\mid\alpha\right\}
                               \ge C^{-1}(r/R)^B . \tag{6}
$$
为证它，先由 (3)–(4) 在距 $z$ 固定比例 $R$ 的一个前方小球上初始化 $f\ge cF,\ g\ge c/R$。向 $z$ 的前法向依次放置半径、中心高度都相差固定倍数的自由小球，直至半径为 $r/4$。相邻两球各自有至切面的尺度余量。设上一球以质量一的均匀权 $V'$ 表示，半径 $\ell$。它至下一球每个 $x$ 的二点介于 $c/\ell$ 与 $C/\ell$ 之间，且 $\sup_u G_D(u,V')\le C/\ell$。照 (4) 得 $f(x)\ge c f(V')$；将左端源换成 $V$ 给 $g(x)\ge c g(V')$。共走 $O(1+\log(R/r))$ 次，所以 $f(x)\ge c(r/R)^a F,\ g(x)\ge c(r/R)^a/R$，某个 $a>0$ 与前缀、$r,R$ 均无关。$g(x)\le C/R$ 仍成立。代入 (5)，得 $EN\ge c r^2(r/R)^{1+2a}$，$EN^2\le C r^2(R/r)^a EN$。Paley–Zygmund 后，同图试验的成功率至少为 $c(r/R)^{1+3a}$。以 $[c r^2(r/R)^{1+2a}]^{-1}$ 作 (2) 的每点时钟强度，同上将 Laplace 下界换成真实占据下界。增大 $B$ 即得 (6)。

在 Newton 支的一条无权红骨架首抵内部平面时，上述估计直接适用；磁端和依占据选出的格点还分别有更强的小尾。现在的下界允许在某些首抵记录上，附近归一占据仍趋零，因为 (1) 只给条件成功概率一个正常数。与正容量布朗割点或四源原接通相连，需要控制足够多的内部穿越，或使相应小质量概率趋零。[布朗磁桥共同割点](brownian-magnetic-cutpoint.md) · [原四端与格点探测](brownian-support-transfer.md)
