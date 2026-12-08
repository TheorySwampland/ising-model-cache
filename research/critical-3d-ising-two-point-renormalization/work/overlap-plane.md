# 重叠磁化跨越一个平面时需要多宽的平面读数

取两份独立的临界最近邻零场三维 Ising 自旋 $\sigma,\tau$，固定平面 $\Pi=\{x_3=0\}$。在平面两侧各放一枚非负非零光滑窗 $f_\pm(x/R)$，两窗直径为 $O(R)$，各自与平面相距至少 $cR$，窗心距原点为 $O(R)$。令
$$
 Y_\pm=\sum_x f_\pm(x/R)\sigma_x\tau_x,\quad Y=Y_++Y_-,\quad T_R=E Y_+Y_- .
$$
用平面上的双自旋 $Z=\sum_{u,v\in\Pi} a_{uv}\sigma_u\tau_v$ 读出 $Y$。对 $1\le w\le R$ 取实际格宽，令 $P_{R,w}^+$ 为 $(EYZ)^2/[(E Z^2)T_R]$ 关于非零、有限支撑、$a_{uv}\ge0$、$|u-v|_\infty\le w$ 的上确界。分母中的 $T_R$ 是原两窗的真实跨面协方差。以下 $q(r)=G(\lfloor r\rfloor e_1)$，有界小半径取 $q(0)=1$。使用仓内[平面删键定理 (1)](../../critical-3d-ising-uniqueness-source-flow/work/separator-scale-rigidity.md)及滑动红外上盖，有
$$
 P_{R,w}^+\le C\left[\frac{R q(R)}{w q(w)}\right]^2,
       \qquad c\le P_{R,R}^+\le C .                                   \tag{1}
$$
若 $p_*=3/2$，每个固定 $0\le\alpha\le1$ 的原模型读数须满足
$$
       P_{R,\max(1,\lfloor R^\alpha\rfloor)}^+
                      = R^{-(1-\alpha)+o(1)}.                         \tag{2}
$$
因此如果沿某列半径读到了至少 $cR^{-\beta}$ 的投影比例，便有 $p_*\le 1+(\alpha+\beta)/2$；在 $\alpha+\beta<1$ 时这给出严格指数。对真实两侧幂界 $q(r)\asymp r^{-p}$、$1<p<3/2$，有更精确的全宽度比较 $P_{R,w}^+\asymp (w/R)^{2p-2}$。

## 一枚平面磁化乘积已经足够的宽度

记 $H_r=\sum_{Q_r}G$。删键定理给 $q(r)\asymp H_r/r^3$、$J_r=\sum_{k\le r}(1+k)q(k)\asymp H_r/r\asymp r^2q(r)$，滑动红外给 $H_s/H_r\le C(s/r)^2$ 对 $s\ge r$ 成立。于是 $q(s)\le C(r/s)q(r)$，也可在固定倍率间作双侧比较。对所有方向用 MMS。由两窗的距离和体积立刻有 $T_R\asymp R^6 q(R)^2$。

把平面按边长 $w$ 的格方块 $B$ 划分（小整数按至少一站处理）。将 $u\in B$ 的全部权重加成 $M_B$，对应的 $v$ 总在该块的固定倍数扩大区内。$E Z^2$ 展开每一项均非负，只取第一下标属于同一块的配对得 $E Z^2\ge c q(w)^2\sum_B M_B^2$。写 $r_B=R+\mathrm{dist}(B,0)$，两窗均远离平面，故每个块对 $EYZ$ 的贡献至多为 $C R^3 M_B q(r_B)^2$。平面按距离求和及 $q(s)\le C(R/s)q(R)$ 给
$$
 \sum_B q(r_B)^4\le C (R/w)^2 q(R)^4.
$$
Cauchy–Schwarz 后除以 $T_R$ 得 (1) 上界。在 $w=R$ 时取平面内一块边长 $R/3$ 的方块 $S$，$Z=(\sum_S\sigma)(\sum_S\tau)$。其与 $Y$ 的协方差至少 $cR^7q(R)^2$，其方差至多 $C[R^2 J_R]^2\le C R^8 q(R)^2$。因此同一枚真正的平面磁化乘积就给 (1) 的下界。

## 窄带费用与端点

在靠近原点、边长与 $R$ 同阶的平面方块中，安排 $N\asymp (R/w)^2$ 个互不交小方块 $S_i$，每块边长约 $w/3$（$w$ 有界时可取单站），中心间隔约 $w$。取
$$
 Z=\sum_i\left(|S_i|^{-1}\sum_{u\in S_i}\sigma_u\right)
          \left(|S_i|^{-1}\sum_{v\in S_i}\tau_v\right).
$$
此时 $EYZ\ge c N R^3q(R)^2$。同块或相邻块之间一个副本的平均相关至多 $C J_w/w^2\le Cq(w)$。远块以中心距离 $kw$ 按壳估计，两副本独立，给
$$
 EZ^2\le C N\left[q(w)^2+
             \sum_{1\le k\le C R/w} k\, q(\max(1,\lfloor ckw\rfloor))^2\right].        \tag{3}
$$
在两侧幂分支 $p>1$，括号至多 $C q(w)^2$，故与 (1) 上界匹配。若只知 $p_*=3/2$，删键与折叠给 $q(r)\gtrsim r^{-3/2}$，由下指数知 $q(r)=r^{-3/2+o(1)}$。任意固定 $0<\eta<1/4$ 可将 (3) 中的 $q(l)$ 全部上盖为 $C_\eta(1+l)^{-3/2+\eta}$，括号至多 $C_\eta w^{-3+2\eta}$。下盖分子、先固定 $\alpha$ 再送 $\eta\downarrow0$，得到 (2) 下界；上界由 (1) 直接代入。一般用 $q(w)\gtrsim w^{-3/2}$ 代入 (1)，并沿读到正响应的序列解出 $q(R)$，即得前述定量严格指数判据。

对有符号系数，仍有一个不依赖正权分块的上盖。平面单副本协方差矩阵在 $\ell^2$ 上二次型至少为 $cI$：固定其余自旋后，同一奇偶子格的站条件独立，局部方差有统一正下界，分别取两种奇偶所得下界的平均。两副本的张量积及任一有限主块因而至少为 $c^2 I$。带宽 $w$ 的每个 $u$ 至多搭配 $Cw^2$ 个 $v$，故 $\sum_{uv}|E[Y\sigma_u\tau_v]|^2\le C R^6 w^2 R^2q(R)^4$。于是允许任意符号时，投影比例仍至多为 $C R^2w^2q(R)^2$。在端点，哪怕允许最优有符号线性预测，$w\le R^{1/2-\eta}$ 也捕获不到固定比例；(2) 的全宽度结论使用了 $a_{uv}\ge0$。

这些界解释了把单自旋的平面删键直接用于重叠二点时遇到的损失。端点分支的同站平面观测只有 $R^{-1+o(1)}$ 的比例，分离的两枚平面站却能恢复整个跨面量级。同站或窄带的物理下界若要排除端点，必须超过 (2) 的速度。
