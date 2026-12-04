# 两张真实自由面接回时的磁化率上盖

取三维最近邻 Ising 精确临界、零场自由态，假设其齐次轴向二点 $q(r)\asymp r^{-3/2}(\log r)^\alpha$，$\alpha>0$ 固定。记 $u_R=\sum_{Q_R}G_c$、$s_R=u_R/R\asymp R^{1/2}(\log R)^\alpha$，$d_R$ 为覆盖下文方板及固定比例邻域的非负光滑体窗的方差归一负四阶。$H(z)$ 为普通自由半空间两枚面自旋的横向二点，$P=[-R,R]^2\cap\mathbb Z^2$，$N=|P|$。有
$$
 \boxed{\quad \frac{1}{N}\sum_{i,j\in P}H(i-j)
               \le C s_R\,d_R^{1/153},\qquad
        H(4R e_1)\le C q(R)\,d_R^{1/153}.\quad}                         \tag{1}
$$
因而全高斯要求自由面磁化率为同尺度全格一层磁化率的 $o(1)$，并且 $H(re_1)=o(q(r))$。若该比沿某列有正下界，原临界磁化场便有非高斯子列。证明只在两张独立真实自由半图之间的同位最近邻键增添非负铁磁耦合，每枚键的最终强度都不超过 $\beta_c$。

## 按剪开后的实际行和设置接缝

写 $H_P=(H(i-j))_{i,j\in P}$，$b_i=(H_P\mathbf1)_i$、$b=N^{-1}\sum_i b_i$、$\rho=b/s_R$、$V=Nb$，$S=\sum_{i\in P}\sigma_i$。由两个面内方向的 MMS、方板覆盖及正性，所有 $b_i\asymp b$，常数独立于 $R$：每个 $P-i$ 都包含一枚半宽 $R$ 面方形的一个象限，而整个差集宽度只有它的固定倍数。全格上盖给 $\rho\le C$。令 $B=\operatorname{diag}(b_i)$、$M=B^{-1/2}H_PB^{-1/2}$。$M\succeq0$，且相似于随机矩阵 $B^{-1}H_P$，故范数为一，各次幂行列和都有统一上盖。

将两张镜像自由半空间摆在相邻两层，范围 $P$ 内施缝键 $x/b_i$，缝外维持剪开。若 $b$ 小于固定常数，则 $\rho\le C/s_R$，可在最后直接吸收。以下可设 $1/b_i\le\beta_c$。对 $0\le x<1$，令 $G_x$ 为真实缝态的面磁矩阵、$F=(S+S')/\sqrt2$，则
$$
             \operatorname{Var}_{G_x}F\le C Ns_R,\qquad
             \operatorname{Var}_{C_x}F=\frac{V}{1-x}.                  \tag{2}
$$
第一项由 GKS 将不完整的实际接缝补到原齐次格。第二项是以剪面协方差 $\operatorname{diag}(H_P,H_P)$ 为初值的高斯正耦合输运。具体令 $A$ 只在两副本的同位站间放 $1/b_i$，$T_x=(I-xG_0A)^{-1}$、$C_x=T_xG_0$；取 $F$ 的常数系数列 $w=(\mathbf1,\mathbf1)/\sqrt2$，便有 $T_x^\top w=w/(1-x)$。这样无需估计空间上可能集中的本征向量。[正铁磁耦合的协方差输运式 (2)](positive-coupling-transport.md#有限图的四阶输运)

以 $D_H$ 表单张真实半空间的负四阶核，置 $U_{ij}=D_H(S,S,\sigma_i,\sigma_j)$、$\widetilde U=B^{-1/2}UB^{-1/2}$。两者逐项非负且半正定。半正定性由任意场下的逐对协方差以零场值为最大得到：固定一对非负源后，沿任意有号场对其协方差取零点二阶导数。对非负源求和便可用在 $U$ 上。对奇数 $n\ge1$ 定义 $Y_n=\operatorname{tr}(M^n\widetilde U)/V$。精确初值为两张独立半图，跨副本的初始四槽为零。将 $T_t^\top A T_t$ 的同副本块展开为 $B^{-1/2}\sum_{n\ {\rm odd}}(n+1)t^nM^n B^{-1/2}$，在实际四阶输运余项中对 $0\le t\le x$ 积分，遂有
$$
 0\le \frac{\operatorname{Var}_{C_x}F-\operatorname{Var}_{G_x}F}{V}
          \le \frac{C}{(1-x)^2}\sum_{n\ {\rm odd}}x^{n+1}Y_n.          \tag{3}
$$
只有正耦合的稳定侧被用于 (3)。可以在有限镜像自由宿主先用其真实 $b_i$，然后固定 $R$、$x$ 作自由耗尽，各有限站矩与耦合都连续传递。[同副本第一次出现时已经有一条面磁腿](antisymmetric-plane-transport.md#稳定区的完整面响应及临界剂量) · [Ding–Song–Sun，推论 1.3](https://arxiv.org/abs/2107.09243)

## 一次面磁腿与较高次卷积的不同费用

取固定放大的同面方板 $P^*\supset P$，使它包含 $P$ 沿面平移至多 $R$ 个格距后的全部支撑。写
$$
 \epsilon=R^{-1}+
 \frac{D_{\mathbb Z^3}(\mathbf1_{P^*},\mathbf1_{P^*},
                       \mathbf1_{P^*},\mathbf1_{P^*})}{(Ns_R)^2}.
$$
单半图的任一正四点均由完整格上的对应量上盖。负四阶在任一固定两正槽下的 Cauchy–Schwarz 及 $\sigma_j^2=1$ 给
$$
 U_{ij}\le 2 b_i b_j,\qquad
 U_{ij}^2\le D_H(S,S,S,\sigma_i)\,2 b_j H(i-j)
             \le C\epsilon\, N s_R^2 b\,H(i-j).                        \tag{4}
$$
第一项是换源后的交叉配对上盖。最后一项先在自由面里平移整个四元组，让指定站 $\sigma_i$ 遍历一个面方形，再用 $P^*$ 盖住前三槽，最后一槽求和；所得单尖端上盖是 $C\epsilon N s_R^2$。这一平移只沿真实自由面。[单尖端及成对尖端的四槽比较](positive-coupling-transport.md#一枚指定位移能否产生同样的磁响应)

由于假设中的对数幂为正，对于 $i,j\in P$、$t_{ij}=(1+|i-j|_\infty)/R$，有 $H(i-j)\le C(s_R/N)t_{ij}^{-3/2}$。把 (4) 中两个界取小，用于
$Y_1=V^{-1}\sum_{i,j}H(i-j)U_{ij}/(b_i b_j)$，按二维壳求和得到
$$
 Y_1\le C\rho^{-1}
 \int_0^{4} t^{-1/2}\min\{1,\sqrt{\epsilon}\,\rho^{-3/2}t^{-3/4}\}\,dt
       \le C\epsilon^{1/3}\rho^{-2}.                                 \tag{5}
$$
格上对角项并入 $0<t\le O(R^{-1})$ 的费用即可；$\epsilon\ge R^{-1}$、$\rho\le C$ 保证分段点 $\epsilon^{2/3}/\rho^2\gtrsim R^{-1}$。分段点大于常数时直接使用积分中的首项。又因 $0\preceq M^3\preceq M$、$\widetilde U\succeq0$，有 $Y_3\le Y_1$。

$M$ 逐项受 $C\rho^{-1}N^{-1}t_{ij}^{-3/2}$ 上盖，该二维截断卷积核去掉 $\rho^{-1}$ 后的 $\ell^{5/4}$ 范数为 $O(N^{-1/5})$。Young 五次卷积给 $M^5(i,j)\le C\rho^{-5}/N$。后续各次幂的列和已由其与随机核的相似性控制，故对所有 $n\ge5$ 同样成立。现在用四点总和 $D_H(S,S,S,S)\le\epsilon(Ns_R)^2$，得到
$$
                         Y_n\le C\epsilon\rho^{-7}\qquad(n\ge5).        \tag{6}
$$
这样只有已经在整片板上摊开的长链需要求一个接近极点的几何级数。

在 (2)–(3) 取 $1-x=c_0\rho$，模型常数 $c_0>0$ 固定得足够小，既使 $x\ge1/2$，也使真实方差小于参照的一半。代入 (5)–(6) 得
$$
              \rho\le C(\epsilon^{1/3}\rho^{-2}+\epsilon\rho^{-8}),
       \qquad \rho\le C(\epsilon^{1/9}+s_R^{-1}).                     \tag{7}
$$
第二式含回最初 $b$ 有界的情形。小于 $\beta_c$ 的逐点真实接缝为参照极点提供了尺度一致的方差上限。$\epsilon$ 的面四点亦可先取相同自由面上 $P^*$ 的四点，再由 GKS 型的四阶耦合比较转到完整格。

最后，完整格尖层的厚化界给 $\epsilon\le C[d_R^{1/17}+R^{-1/4}]$。原证使用的近对角二点包络是 $C(u_R/R^3)t^{-3/2}$，此包络在本页的对数幂分支覆盖所有大半径；横向远点的法向差分上盖及膜厚的变分也逐半径成立。$B_R=\sum_{Q_R}G_c^2\asymp(\log R)^{2\alpha+1}$，原反泡图给 $d_R\gtrsim u_R^2/(R^3 B_R)\gtrsim1/\log R$，遂可在 (7) 中吸收两项格距余量。面内 MMS 还给 $b\ge cN H(4Re_1)$，从而证得 (1)。[尖面四点与原体窗 (1)](soft-to-hard-wall.md#体磁窗和两枚物理面) · [原体窗反泡图 (2)](bubble-four-point-bound.md)

在同一尺度，两条已证方向现为
$$
 \frac{c\,d_R^{-1/4}}{R u_R}
      \ \le\ H(4Re_1)\ \le\ C\frac{u_R}{R^3}\,d_R^{1/153}.
$$
左边用原自由盒出口 $m_R\gtrsim d_R^{-1/8}$ 及真实面到体比较。排除全高斯所需的自由面上盖是 $O((R u_R)^{-1})$，即 $O(R^{-5/2}(\log R)^{-\alpha})$。新上盖给出了真实四点产生的衰减因子，两个两点基准之间仍相差 $R(\log R)^{2\alpha}$。例如 $H(r)\asymp r^{-2}$ 尚可同时满足这些读数。[盒心出口的定量下盖](graded-separator-absorption.md) · [自由半空间与自由盒的逐半径比较](free-wall-exit-clock.md)
