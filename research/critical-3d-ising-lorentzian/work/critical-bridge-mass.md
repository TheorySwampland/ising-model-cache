# 原临界磁腿至少需要多少条桥

在固定自由盒 $\Gamma=Q_{MR}$ 使用[分离时间层的红磁腿](separated-retarded-bound.md)，$C=\langle M_A M_B\rangle_\Gamma$，$m_i$ 是第 $i$ 枚切片源的系数和，$h=h_R$ 为原 SQ 二点标度。取一份真实 $AB$ 电流和一份独立无源电流，记 $P$ 为两色并图中 $ab$ 路上的桥。令 $B_R=\sum_x e^{-|x|^2/(4R^2)}G(x)^2$。每个充分大的原 SQ 半径上，

$$
E_\Gamma|P|\ge c_M\,R^3h/B_R. \tag{1}
$$

这里数的是整份源分量中去掉一条就会断开两端的不同格键。结论关于期望。它比从源端点的欧氏距离推得一条路径需要很多步多加了“有桥”的要求；一条长路径本身可以处处有绕路。

## 以同一个内点重复插入

在任意内点 $z\in Q_{R/8}$ 用有限图局部响应不等式，令其中末两枚标记均为 $z$，再按 $A,B$ 两枚正源加权。以 $F_i(z)=\langle M_i\sigma_z\rangle_\Gamma$，$T_e=\langle M_A M_B;\sigma_u\sigma_v\rangle_\Gamma$，得到

$$
2F_A(z)F_B(z)\le
\sum_{a,b}f_A(a)f_B(b)G_\Gamma(a,b)[G_\Gamma(a,z)^2+G_\Gamma(b,z)^2]
+\beta_c\sum_{e=\{u,v\}}[G_\Gamma(z,u)^2+G_\Gamma(z,v)^2]T_e . \tag{2}
$$

第一项至多 $C_1 C h^2$，左侧至少 $c C h$。这些界来自切片与中间区的宏观间距、两条真实磁腿以及 $C\asymp m_A m_B h$。$h\to0$，故最后一项必须支付 $c C h$。在 $O(R^3)$ 个这样的 $z$ 上求和，每条键的平方核费用不超过 $C_M B_R$。用[精确桥导数](magnetic-current-bridge.md)替换 $T_e/C$ 即得 (1)。局部响应不等式在有限自由图上允许不同端点且保留切口两个方向。[有限图重构式 (1)](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-2/msg/native-response-scope-review.md) · [Björnberg，首次进入分解](https://arxiv.org/abs/1205.3385)

## 高度有界时，把桥强制留在远离两层的内区

设 $R^{3/2}h$ 在无界 SQ 子列上有界。这给全格 $G(x)\le C(1+|x|)^{-3/2}$，并有 $h\asymp R^{-3/2}$。可先取充分大的固定 $K$，再取很小的固定 $\epsilon>0$，最后用 $\Gamma=Q_{(K+2)R}$。从 $Q_{KR}$ 去掉两张红源层各自厚度 $2\epsilon R$ 的邻域，剩下部分记为 $V$。此时 (1) 对至少一端在 $V$ 的桥仍成立。

具体地，(2) 的左侧下界只须在原 $Q_{2R}$ 内支付，常数与 $K$ 无关。$|u|_\infty>KR-O(1)$ 时 $G(z,u)^2\le C(1+|u|)^{-3}$；Lebowitz 给 $T_e\le C m_A m_B(1+|u|)^{-3}$。因此外区对 (2) 的费用至多 $C m_A m_B(KR)^{-3}\le C K^{-3} C h$。先付去这项。两条薄层中的 $O_K(\epsilon R^3+R^2)$ 条键离中心区至少固定比例，平方核为 $O(h^2)$；由于 $3/2$ 次核在二维圆盘上可积，两种切片源势在全图都至多 $C_2 m_i h$，故 $T_e/C\le C_3 h$。所以薄层相对于 $C h$ 的费用为 $O_K((\epsilon+1/R)R^3h^2)$。选好 $\epsilon$、再取大 $R$，剩余中间和仍须支付 $c C h$。对 $z$ 求和即得断言。

## 一次试验命中至少一条桥

在这个固定内区 $V$ 用实际二点树或 $3/2$ 次树生成 $W$，根盒取能包含 $Q_{KR}$ 的固定倍半径二幂盒。记 $M=|P\cap F(W)|$。在上述高度有界子列，

$$
\mathbb P_\Gamma^{AB,\varnothing}(M>0)
\ \ge\ \frac{c}{B_R^2[1+\log B_R]^2}. \tag{3}
$$

对固定 $3/2$ 次树，以下证明先给 $c/[B_R S_R(1+\log B_R)^2]$，其中 $S_R=1+\sum_{|x|\le C_KR}(1+|x|)^{-3/2}G(x)$。在高度有界分支，$G(x)\asymp(1+|x|)^{-3/2}$ 对所有距离成立。下界是将已得上界代入临界点态定理：$\chi_{4n}+n\sum_{k\le4n}(k+2)G(ke_1)\le Cn^{3/2}$，于是轴向二点至少 $c n^{-3/2}$，再用 MMS。故 $S_R\asymp B_R\asymp\log(2+R)$，两种树均有 (3)。[Duminil-Copin–Panis，定理 1.3](https://arxiv.org/html/2404.05700v2#S1.Thmtheorem3)

为看清被重复计数的是什么，令 $E^\#$ 为以 $M/EM$ 加权。标记其中一条被命中的桥 $e$，去掉它的所有电流单位。剩余图中有两条分开的源分量，各接到 $e$ 的一个端点；把其中带 $b$ 的整个分量两色互换，就得到[热响应的两种分离配对](thermal-current-survival.md)。这是逐记录的可逆变换。放回 $e$ 的边权和为 $\sinh\beta_c\cosh\beta_c$，所有其他桥都在这两个分量内。可用按入选端点数计一次或两次的标记律上盖正矩，变换概率归一化至多损失因子二。在后一律下，给定基点 $v$ 入选，其他叶的条件入选率由确定性核 $k_v$ 上盖。因此

$$
 E^\# M\le 1+C H_R[1+\log_+(1/\tau_R)]^2.
$$

这里用分离热记录的确定性电势均值界，$H_R=B_R$（实际树）或 $S_R$（固定树）；每个被命中的额外桥最多向分量在 $W$ 的顶点重复收费六次。该界的占据矩只用 $F_i$ 在 $V$ 的上下界，扩大至上述内区仍适用。[电势与条件占据矩式 (3)–(5)](thermal-current-survival.md)

内区桥质量下界给 $\tau_R=\sum_{F(V)}T_e/(|F(V)| C h)\ge c/B_R$，$EM\ge c/B_R$，因为两种树的叶概率均 $\asymp h$、$R^3h^2\asymp1$。最后用 $\mathbb P(M>0)=EM\,E^\#(1/M)\ge EM/E^\#M$。这次仅依靠真正的双电流桥支付了四区相遇下界；已得量级仍随尺度下降。
