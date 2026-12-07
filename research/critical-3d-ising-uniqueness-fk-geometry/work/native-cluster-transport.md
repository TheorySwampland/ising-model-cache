# 同一原 FK 样本中连续观察尺度的大簇名录

取原三维临界无限体积自由 FK 配置。$\psi\ge0$ 是原固定径向非增光滑紧支窗，$b_R=b(1/R)$、$u_R(C)=b_R\sum_{x\in C}\psi(x/R)$、$Q_R=\sum_Cu_R(C)^2$、$\mathbb EQ_R=1$。记 $\mathcal A_{R,\delta}=\{C:u_R(C)\ge\delta\}$；保留每个完整原簇的格点和键。下面沿观察尺度改变权重，原配置与簇标签始终相同。

## 整段实尺度的重簇预测

给定 $0<\varepsilon<1$ 与任意整数 $n\ge1$。存在 $c_\psi>0$ 及 $c_{n,\varepsilon},C_{n,\varepsilon}>0$，使对充分大实 $R$、$0<\ell\le\min(1,c_\psi\varepsilon)$ 和 $0<\delta\le1$，以至少
$$
 1-C_{n,\varepsilon}\exp[-c_{n,\varepsilon}\delta^2/\ell^{2n}]
 \tag{1}
$$
的原 FK 概率，同时对**所有** $0\le t\le\ell$ 都有
$$
 \mathcal A_{R,(1+\varepsilon)\delta}
 \ \subseteq\ \mathcal A_{Re^t,\delta}
 \ \subseteq\ \mathcal A_{R,(1-\varepsilon)\delta}.
$$
第一个包含是确定性的。在固定相对缓冲下，质量门槛可随尺度间距以任意固定幂趋零：如 $\delta\ge\ell^\gamma$，任取 $n>\gamma$ 即给超出任意幂的漏报概率界。只有初始质量处在缓冲带的原簇可能改变名录。阈值处允许有原子。

固定基准 $R$，写 $U_C(t)=b_R\sum_{x\in C}\psi(e^{-t}x/R)$，使 $u_{Re^t}(C)=(b_{Re^t}/b_R)U_C(t)$。$U_C$ 随 $t$ 递增，对所有 $s\le1$ 有 $|U_C^{(n)}(s)|\le C_n M_C$，其中 $M_C=b_R\sum_{x\in C}H(x/R)$，$H$ 为在固定扩大窗取一的非负紧支光滑包络。这来自各阶径向导数 $( -x\cdot\nabla)^n\psi$ 的统一界和缩小窗的嵌套性。单窗矩比较和独立着色给
$$
 \mathbb E\sum_C M_C^{2p}\le(2p-1)!!\,(\mathbb E\sum_C M_C^2)^p\le (2p-1)!!\,C^p,
 \qquad \mathbb P(\sup_C M_C>z)\le C'e^{-c z^2}.
$$
取节点 $0,-L\ell,\ldots,-(n-1)L\ell$，用 $n-1$ 次 Lagrange 多项式外推 $U_C(t)$。在 $0\le t\le\ell$，插值系数的绝对值之和至多 $1+C_n/L$：将自变量除以 $L\ell$，有限个基多项式在 $0$ 处取 $(1,0,\ldots,0)$，在 $[0,1/L]$ 导数有界。由节点处单调性及导数余项，
$$
 U_C(t)\le(1+C_n/L)u_R(C)+C_{n,L}\ell^n M_C
 \quad(0\le t\le\ell).
$$
选 $L$ 使 $(1+C_n/L)(1-\varepsilon)\le1-\varepsilon/2$；$b_{Re^t}\le b_R$，故右包含失效必有某个 $M_C\ge c_{n,\varepsilon}\delta/\ell^n$，得到 (1)。左包含用 $U_C(t)\ge U_C(0)$ 与 $b_{Re^t}/b_R\ge e^{-C_\psi t}$。后一界是对原未归一化窗方差求导并用 Cauchy–Schwarz：径向一阶导数源方差由同尺度扩大窗方差的固定倍数控制。

对任意紧支带符号探针 $f$，在同一标签上还能用初始窗的有限个测试积分预测未来整段质量。令 $\mathcal Df(x)=-x\cdot\nabla f(x)$、$m_R(C,f)=b_R\sum_{x\in C}f(x/R)$。在每个原配置中，
$$
 \sup_{0\le t\le\ell}\sum_C\left|m_{Re^t}(C,f)
  -\frac{b_{Re^t}}{b_R}\sum_{j=0}^{n-1}\frac{t^j}{j!}\,m_R(C,\mathcal D^jf)\right|^2
 \le C_{f,n}\ell^{2n}\sum_C M_C^2 .
 \tag{2}
$$
扩大 $H$ 覆盖 $f$ 的支撑后逐簇 Taylor 即可，须保留精确的共同归一化比。右边去掉 $\ell^{2n}$ 有统一各阶矩。

## 任意删除原簇后的平方质量下尾

令 $Z_{R,J}=Q_R-\sum_{i\le J}u_{R,(i)}^2$，为删去不超过 $J$ 枚任意原簇后所能留下的最小平方质量。充分小固定 $t_0$、$2/R\le t\le t_0$ 下写 $r=\lfloor tR\rfloor$、$h_t=\chi_r/\chi_R$。有
$$
 \mathbb P(Z_{R,J}<c h_t)
 \le C\exp[-c\,t^{-3}h_t/(J+1)].
 \tag{3}
$$
特别地，对任意固定 $p>0$，
$$
 \mathbb E (Z_{R,J}+R^{-2})^{-p}\le C_p(J+1)^{2p},\qquad
 \mathbb P(Z_{R,J}<R^{-2})\le C e^{-cR/(J+1)}.
 \tag{4}
$$
$J=0$ 时无需 $R^{-2}$，因为每个原配置已满足 $Q_R\ge b_R^2\sum_x\psi(x/R)^2\ge c/\chi_R\ge cR^{-2}$。$J>0$ 时紧窗在有限格距有正概率完全落入至多 $J$ 枚簇，用 (4) 时要保留添项。极限记录的 $Z_J$ 有 $\mathbb E Z_J^{-p}\le C_p(J+1)^{2p}$。

在 $\psi$ 的固定正平顶内排入 $N\asymp t^{-3}$ 个不交 $r$ 方块，记 $a_{CB}$ 为其中簇窗质量、$v=b_R^2r^3\chi_r$。每盒 $\mathbb E\sum_C a_{CB}^2\asymp v$，且 $\mathbb E\sum_C a_{CB}^4\le C v^2$，见[微块质量估计](cluster-mass-tail.md)。取充分大的固定 $L$，定义
$$
 w(C)=\sum_B a_{CB}\min(a_{CB},L\sqrt v),\qquad W=\sum_C w(C).
$$
$w$ 对合簇超可加且 $w(C)\le L\sqrt v\,u_R(C)$。截顶损失期望每盒至多 $C v/L^2$，因此 $\mathbb EW\ge cNv\asymp h_t$，$\mathbb E\sum_Cw(C)^2\le C v$。由[超可加簇权的指数矩删域式](deterministic-fk-dust.md)，对 $s\ge0$ 有
$$
 \log\mathbb E e^{-s(W-\mathbb EW)}
 \le\mathbb E\sum_C(e^{-sw(C)}-1+sw(C))
 \le s^2\mathbb E\sum_Cw(C)^2/2 .
$$
优化 $s$ 得 $\mathbb P(W<cNv)\le e^{-cN^2v}$。任意 $J$ 枚原簇从 $W$ 中移去至多 $L\sqrt{v J Q_R}$，而其余簇的 $W$ 不大于相应的实际全窗平方质量。$Q_R$ 有统一小正指数矩，故再舍去 $Q_R>cN^2v/(J+1)$ 的概率即可得 (3)。滑动红外给 $h_t\ge ct^2$。对 $C R^{-2}\le x\ll1$ 取 $t=A\sqrt x$，对 $x\asymp R^{-2}$ 取 $t=A/R$，固定足够大 $A$，得到 $\mathbb P(Z_{R,J}<x)\le C\exp[-c/((J+1)\sqrt x)]$（在最底层用 (4) 的第二式）。分层积分证明 (4) 第一式，Portmanteau/Fatou 给出所称切线结论。

## 给每个原样本自身归一化的不放回抽簇

给定全部键，每步按未取簇的 $u_R(C)^2$ 除以**这个样本的实际剩余平方质量**抽取一个簇，不放回，最多 $K$ 步；耗尽后补空记号。存在同一份辅助随机性的耦合，在整个 $[R,Re^\ell]$ 的每个时刻都具有该时刻的准确条件律，并满足
$$
 \mathbb P(\text{某时刻的有序 }K\text{ 簇标签与初始名单不同})
 \le C K^2\ell+C e^{-cR/K},\quad 0\le\ell\le1,\quad K\ge1 .
 \tag{5}
$$
$K=1$ 时可去掉末项。这里同时抽取同一原配置的真实完整簇，和按自由余域的确定均值重新归一化的 Palm 链是两个不同协议。对于任意固定 $k>1$、$K$ 和充分大 $R$，还可在 $[R,kR]$ 上让整个 $K$ 名单始终有效且不变，其概率至少 $[c_k/(K+1)^2]^K/2$。

构造时，在每个抽取层 $j$ 和每个原簇 $C$ 上独立放二维单位 Poisson 点，坐标记作 $(a,z)$。在时刻 $t$，让 $a\le U_C(t)^2$ 的点参与竞争；排除之前层已取簇，取剩余点的最小 $z$ 所属簇。对每个固定时刻，最小优先级的指数竞争给正确条件律，不同层的点池独立。固定起点时刻与其前缀 $I$，记 $D_I(t)=\sum_{C\notin I}U_C(t)^2$。只要前缀保持不动，初始最小优先级所对应的点在全时段仍为最小的概率为 $D_I(0)/D_I(\ell)$，因为允许的矩形随 $t$ 嵌套，起点指数最小值独立于获选标签；新增矩形内点独立。递归地，对每一层用**初始前缀**计算这个保持概率，再对首次失效作并集界。

在 $Z_{R,K-1}\ge R^{-2}$ 上，每个长度 $j<K$ 的初始前缀都有 $D_I(0)\ge Z_{R,j}$。Cauchy–Schwarz 给
$$
 0\le\partial_t\log D_I(t)\le C (\sum_C M_C^2)^{1/2}/\sqrt{Z_{R,j}} .
$$
用 $1-D_I(0)/D_I(\ell)\le\log[D_I(\ell)/D_I(0)]$，由 (4) 和 Hölder，各层失效的平均上界至多 $C(j+1)\ell$。求和并用 (4) 支付一次坏几何概率，得 (5)。对固定比例 $k$，以统一至少 $1/2$ 的概率同时有 $Z_{R,K-1}\ge c/(K+1)^2$ 及 $Q_{kR}\le C$，由 (3) 和 Markov 得到（$R\ge C'(K+1)$）。在该事件上每一初始前缀的保持比均至少为 $c(b_{kR}/b_R)^2/(K+1)^2$。各层初始最小值和新增点在给定初始标签时仍满足上述竞争式，故保持全部点的概率至少是这些比的乘积。固定比例的归一化比有正下界，完成证明。

仅需预测整段重簇时，可去掉 (5) 的 $K^2\ell$ 损失。在 $R$ 仅执行一次上述抽样，保留得到的原簇名单 $\mathcal L_{R,K}$。对 $0<\ell\le c_\psi\varepsilon$ 有
$$
 \mathbb P\left(\bigcup_{0\le t\le\ell}\mathcal A_{Re^t,\delta}
                       \not\subseteq\mathcal L_{R,K}\right)
 \le C_\varepsilon\delta^{-2}e^{-c_\varepsilon\delta\sqrt K}
       +C_{n,\varepsilon}e^{-c_{n,\varepsilon}\delta^2/\ell^{2n}} .
 \tag{6}
$$
给定几何，质量 $\ge(1-\varepsilon)\delta$ 的某簇连续 $K$ 次未入选的概率至多 $\exp[-K(1-\varepsilon)^2\delta^2/Q_R]$，其候选数至多 $Q_R/[(1-\varepsilon)^2\delta^2]$。用 $Q_R$ 的指数尾在 $Q_R\asymp1+\delta\sqrt K$ 处分开积分，再用 (1)，即得 (6)。这给出实际几何中原尺度抽到的一个有限名单，可配合 (2) 预测随后连续多个观察窗；固定倍比长期迭代的累积漂移仍待控制。
