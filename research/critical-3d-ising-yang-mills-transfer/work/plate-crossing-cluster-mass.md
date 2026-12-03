# 双板穿越可以避开哪些大磁簇

在[两板有限正场试验 (4)](plate-overlap-transmission.md#保留原体耦合的有限正场)中，$\sigma$ 仅在两板受固定正场，$\tau$ 是独立的普通零场。分别抽两层真实 Edwards–Sokal 图，$\sigma$ 层场端簇记为 $g$，固定正色。取两图所有**物理**开键的并，再只保留 $\sigma=+,\tau=-$ 的站；两端激活币独立抽取。给定两份自旋，这恰是逐合格边以 $1-e^{-4J_e}$ 开键的物理试验。记两板交互为 $P$，其穿越失败率为 $e^{-P}$。

对两层分别取预定非负概率权 $\nu_i$，可支撑在整个中间体积、中面或别处，记 $v_i=\sum_{x,y}\nu_i(x)G_0(x,y)\nu_i(y)$，其中 $G_0$ 是未加场宿主的原二点。给 $\sigma$ 层一枚非场端簇、$\tau$ 层任一原自由簇 $C$，称它在本层为大簇，若 $\nu_i(C)>\epsilon\sqrt{v_i}$。从**实际已着色的穿越图**中删去这些大簇的全体站，留下所有其余的物理开键和原激活币。记这时失败的概率为 $q_\epsilon$。有绝对 $c_0,c_1>0$ 使
$$
 q_\epsilon\le e^{-c_0P}+2\epsilon^{-2}e^{-c_1\epsilon\sqrt P}.
                                                                    \tag{1}
$$
$\sigma$ 的场端簇仍可供路，虚拟场端不能用于在两处物理站之间跳跃。$\nu_\sigma$ 和 $\nu_\tau$ 无须相同，也不经逐站重叠取平方。若原四点趋零且壳增长，$P\ge c/d_R-O(1)$。因此在平方泡慢变的端点，实际的异号穿越也必须能以趋一概率绕开所有上述大簇，式 (5) 进一步允许任意 $\epsilon\sqrt P\to\infty$。相反，若在一列壳增长尺度上，凡是实际异号穿越都必经过某一层固定磁质量的大簇的事件有正下界（$\sigma$ 层仍只计非场端簇），则 $P$ 沿该列有界，原非高斯子列成立。

## 在原图上给两层分别定号

在每层独立放强度为 $n_i\nu_i$ 的 Poisson 针。在已抽两图上只作如下重着色。$\tau$ 层被针击中的簇改取正，$\sigma$ 层被针击中的**非场端簇**改取负，其余沿用原来的颜色。这两种变化都会缩小实际 $(+,-)$ 穿越图。忘去针表后的输出律相对原图色联合律有密度 $L=L_\sigma L_\tau$，两个因子独立。若 $X_i=\sum_x\nu_i(x)\sigma^i_x$，$S=\nu_\sigma(g)$，则逐报告有
$$
                  L_\tau\le e^{n_\tau X_\tau},\qquad
                  L_\sigma\le e^{-n_\sigma(X_\sigma-S)} .              \tag{2}
$$
确实，固定针表，每个被指定的原公平簇付一因子二并要求相应颜色。将每簇的二放大为每次击中的二，再取 Poisson 平均就得到 (2)。$\sigma$ 层场端簇上的针不作指定，在指数中正好去掉该簇的质量。

零场 $\log E e^{tX_\tau}\le t^2 v_\tau/2$。正场下 $X_\sigma-E X_\sigma$ 对所有实 $t$ 同样满足这一上盖，参数为 $v_\sigma$。沿确定的线性场积分，Ding–Song–Sun 的任意外场截断二点比较给出所需的一致方差界。另一方面 $S=E[X_\sigma\mid\omega_\sigma]$。给同一张图再独立着色得 $X_\sigma'$，由条件 Jensen 及 Cauchy–Schwarz，
$$
 E e^{t(X_\sigma-S)}\le E e^{t(X_\sigma-X_\sigma')}
 \le \left(E e^{2t(X_\sigma-E X_\sigma)}
             E e^{-2t(X_\sigma'-E X_\sigma')}\right)^{1/2}
 \le e^{2t^2v_\sigma}.
$$
因此 $E L^2\le \exp(8n_\sigma^2v_\sigma+2n_\tau^2v_\tau)$。原物理失败事件对忘去针表后的完整边色报告可测，故重着色后的失败率至多为
$$
          \exp\!\left(4 n_\sigma^2v_\sigma+n_\tau^2v_\tau-P/2\right).
                                                                    \tag{3}
$$
这里直接利用两板的实际压力支付本来很罕见的原失败事件。[任意外场的截断二点比较](https://arxiv.org/abs/2107.09243)

给两张无色图后，任一应付费的大簇没有被针击中的概率为 $e^{-n_i\nu_i(C)}$。$\tau$ 层有 $E\sum_C\nu_\tau(C)^2=v_\tau$。$\sigma$ 层的非场端簇有
$$
 E\sum_{C\ne g}\nu_\sigma(C)^2
   =E\operatorname{Var}(X_\sigma\mid\omega_\sigma)
   \le \operatorname{Var}(X_\sigma)\le v_\sigma .
$$
故两层各自的大簇数期望至多 $\epsilon^{-2}$。在全部大簇被击中时，每条重着色后成功的路径在原图上也是一条避开大簇的已着色成功路径。代 $n_i=\sqrt{P/v_i}/8$ 至 (3) 并求并，即证 (1)。当 $\nu_i$ 均为宽体窗的均匀权时 $v_i\asymp\chi_R/R^3$，所取针数由单层磁方差及真实压力定标。整个推论对不同层之间任意多次交替都成立。

## 同一条穿越在多处的质量

给每层预定有限族概率权 $\nu_{ij}$ 及非负数 $t_{ij}$，取该层的针强度测度为 $\lambda_i=\sum_j t_{ij}\nu_{ij}/\sqrt{v_{ij}}$，$v_{ij}=\nu_{ij}^{\mathsf T}G_0\nu_{ij}$。式 (3) 中的 $n_i^2v_i$ 原样换成 $\lambda_i^{\mathsf T}G_0\lambda_i$。因此只要
$$
  8\lambda_\sigma^{\mathsf T}G_0\lambda_\sigma
         +2\lambda_\tau^{\mathsf T}G_0\lambda_\tau \le P/2 ,
$$
沿同一条原穿越便可同时禁止各个 $\nu_{ij}$ 下所有质量超过 $\epsilon_{ij}\sqrt{v_{ij}}$ 的簇，失败概率至多为
$$
           e^{-P/4}+\sum_{i,j}\epsilon_{ij}^{-2}
                                      e^{-t_{ij}\epsilon_{ij}} .       \tag{4}
$$
可按实际的零场磁能处理不同窗口间的交叉项。在中央放 $m$ 枚不相交的立方，其边长为 $r$、彼此距离与 $r$ 之比可能增长时，(4) 尤其允许分别限制多处的局部磁质量，条件是相同的确定二点能量预算。现有原格几何仍允许一条路依靠许多低磁质量簇，以及有场层的真实场端簇接续穿过。

## 直接指定大簇可去掉对数损失

对单个尺度还有更强的结论。设 $P>0$，任意 $\epsilon>0$ 时，
$$
              q_\epsilon\le e^{-P/2}
                      +2\exp[-\epsilon^2P/(32\log2)].                  \tag{5}
$$
因此 $\epsilon_R\sqrt{P_R}\to\infty$ 的任意慢速都足够。其证明直接在同一份真实物理图上选色。

给定两张无色图、全部小簇的颜色和激活币，删大簇以后的失败事件 $E_\epsilon$ 已经确定。若它发生，将 $m_\sigma$ 枚大非鬼 $\sigma$ 簇全赋负，$m_\tau$ 枚大 $\tau$ 簇全赋正，原事件也失败。设 $m=m_\sigma+m_\tau$，原各大簇条件色独立公平，故
$$
                 e^{-P}\ge E[2^{-m}\mathbf1_{E_\epsilon}].
$$
记 $Y_i=X_i-E(X_i\mid\omega_i)$。其条件方差是各自由标签质量平方之和，至少为 $m_i\epsilon^2v_i$。上节的条件重着色给 $E e^{tY_i}\le e^{2t^2 v_i}$。对一个标准高斯积分并用条件 Jensen，有 $E\exp[m_i\epsilon^2/16]\le E\exp[Y_i^2/(16v_i)]\le\sqrt2$。两图独立，故 $E e^{m\epsilon^2/16}\le2$。在 $m\le P/(2\log2)$ 使用真实赋色概率，余下用此指数矩，即得 (5)。实际路径可以往返换层，质量在一枚真实簇上只支付一次。

也可在同一份新试验内把这一删法和[按簇交集施相对色针 (1)–(5)](plate-cluster-cut.md#不付平方泡的真实同号方程)结合。只在两端标签质量都低于上述阈值且 $\sigma$ 端非鬼时保留相对色针。大标签单独定号，小标签之间施原相对色等号。两组变量不交，给几何的相对熵相加。删去一部分候选针只减少相对针的逐图重复边与简单圈上盖。在所需有向内磁历史的端点尺度上，总相对熵因而至多
$$
        2(\log 2)\epsilon^{-2}+C(c^2/\rho+c^4),                       \tag{6}
$$
其中 $c/\chi_R$ 是满强度，$\rho$ 是归一 $\tau$ 簇质量的满强度门槛。若 $\epsilon\sqrt P\to\infty$ 且 $\rho P\to\infty$，相对熵为 $o(P)$。按失败事件压缩熵即知，改变簇色后的真实图仍须以趋一概率穿越。在这份试验中，大簇已排除，中间窗内较小但质量达到 $\rho\sqrt V$ 的 $\tau$ 簇与非鬼小 $\sigma$ 簇的所有交集又已按满强度施针。相对认同可能改变小簇原色，所以 (6) 陈述的是有这套认同的实际试验；(5) 则直接陈述原先已经着色的图。若同一份无色几何经这两种处理后以固定概率已不容穿越，便可在平方端点取得非高斯子列。
