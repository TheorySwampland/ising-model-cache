# 有限自由盒中的 FK 重复命中记录

[碰撞记录](fk-collision.md)在原格距 $a=1/R$ 上，以物理强度 $rM_a p(u)\,du$ 独立抽样，并且只保留同一 FK 簇中至少两个观测点组成的组。$r>0$ 固定，$p$ 取固定正高斯概率密度，$M_a=b_RR^3$。本节把这个记录整体移入一个可选大小的自由盒。对同一格距上的有序改键，控制全部 FK 碰撞记录只需一项二点方差损失。

## 有序改键的总变差

令 $w_x=M_a\int_{x/R+[0,1/R)^3}p(u)\,du$，$M_w=\sum_xw_x\sigma_x$。两个零场自由铁磁 Ising 模型定义在共同格点上，若 $J^-\le J^+$，以同一组 Poisson 位置抽样。用单调 FK 耦合使两份簇划分嵌套。对每一对位置，其连通指示的差非负。两份删去单点后的记录不同，必有至少一对位置的连通指示改变。Poisson 的二阶阶乘矩给出
$$
 d_{\rm TV}(\mathcal P_+,\mathcal P_-)
 \ \le\ \mathbb E\,\#\{\text{连通指示改变的无序位置对}\}
 \ =\ \frac{r^2}{2}\big[\operatorname{Var}_+(M_w)-\operatorname{Var}_-(M_w)\big].       \tag{1}
$$
每个模型允许两个观测落在同一格点，二者在那里总是连通。对有限截断先作计算，再增加截断范围；总强度在每个固定格距有限。若只对一部分位置读出记录，右边使用相应的截断权重。标准 FK 单调耦合及原仓的自旋重着色证明见[有序耦合](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/near-critical-normalization.md)。式 (1) 直接比较尚未着色的完整位置划分。

## 统一去掉远处的体相

给定物理半径 $L\ge 8$，取格点立方体 $\Lambda=\{x:|x|_\infty<\lfloor LR\rfloor\}$。在 $\Lambda$ 内作临界自由边界 FK 抽样，只读取其内的位置，仍用无限原态的 $b_R$。分别记无限原态与有限盒的记录为 $\mathcal P_R,\mathcal P_{R,L}^{\rm f}$。对全部 $R\ge1$，
$$
 \boxed{\displaystyle d_{\rm TV}(\mathcal P_R,\mathcal P_{R,L}^{\rm f})
       \le C r^2\big(L^{-1}+e^{-cL^2}\big).}                        \tag{2}
$$
这个界允许先固定一块宏观盒，在任意两个格距上作比较，最后送 $L\to\infty$。

只保留落在中央 $|x|_\infty\le LR/4$ 的样点，去掉其它点后重新删去单点。如果这改变了完整记录，必有一对原来连通的点，其中至少一端属于尾部。该事件概率至多
$r^2\operatorname{Cov}(M_{w_{\rm tail}},M_w)$。格胞上的高斯估计给出 $w_x\le Cb_R p_0(x/R)$，且尾权至多 $C e^{-cL^2} b_R p_1(x/R)$，其中 $p_0,p_1$ 是两个较宽的固定高斯。共同 Schwartz 方差界和正性把尾部代价控制在 $C r^2 e^{-cL^2}$。有限自由盒同样成立，因为其二点函数不超过原自由态。

中央部分的权重记作 $v\ge0$。原态给定 $\Lambda$ 外部时，内部有真实边界磁场；Ding–Song–Sun 的任意场协方差界及总方差公式给出
$$
 0\le \operatorname{Var}_\infty M_v-\operatorname{Var}^{\rm f}_\Lambda M_v
 \le \operatorname{Var}_\infty\big(\mathbb E[M_v\mid\sigma_{\Lambda^c}]\big).
$$
[六个面反射得到的估计 (18)](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/reflected-current-screen.md#critical-state-passage)将右边控制在 $2\sum_\theta\mathbb E_\infty[M_v\,\theta M_v]$。这里使用的是原临界自由态的已证估计。每个像与中央支集相距至少 $cLR$。MMS 及滑动红外界给出
$$
 \sup_{|z|_\infty\ge cLR}G(z)
 \le C\frac{\chi_{\lfloor cLR\rfloor}}{(LR)^3}
 \le \frac C L\,\frac{\chi_R}{R^3}.
$$
又 $(\sum v_x)^2\le M_a^2\asymp R^3/\chi_R$。合并得到中央方差损失至多 $C/L$。将有限盒视为切断出边后的独立分量，(1) 支付中央记录的总变差，合并两端尾部即得 (2)。同一估计容许在盒外改变任意最近邻键至 $[0,\beta_c]$ 内，只要盒内键维持临界、仍取自由态：对中央连接，该模型夹在自由盒和原无限态之间；对尾部，原二点函数给出共同上界。

## 跨起点留下的任务

将 (2) 分别应用于 $R,S$，任一有界记录函数的期望差，至多为共同物理盒内的期望差加 $C_r/L$ 乘函数上界。对[碰撞记录](fk-collision.md)中的全场读出，可先截断其大小，由一致二阶矩支付截断，或在耦合下用 Cauchy–Schwarz 直接支付 $O_{r,f}(L^{-1/2})$ 的期望误差（小磁源）。因此可以针对固定 $L$ 比较两份有限自由盒的真实 FK 连接统计，后送 $L\to\infty$。这已控制无限外部和罕见的大记录。固定盒中相隔正物理距离的簇连接如何随格距收敛，仍须用临界模型的内部估计。

## 返回原场的有限盒公式

对任意固定 $f\in C_c^\infty(\mathbb R^3;\mathbb R)$ 与 $t\in\mathbb R$，下面的公式直接估计原格点场。把 $L$ 取到使测试支集位于中央四分之一立方体。在 $\Lambda$ 的自由 FK 配置上，定义
$$
 v_C(f)=b_R\sum_{x\in C}f(x/R),\qquad v_C(p)=b_R\sum_{x\in C}p(x/R).
$$
按 $v_C(p)$ 降序编号（同质量时取固定可测次序）。对任意 $K\ge1$，令
$$
 B_{R,L,K}(t,f)=\mathbb E_{\Lambda}^{\rm f}\!
 \left[\prod_{j\le K}\cos(t v_j(f))
           \exp\left(-\frac{t^2}{2}\sum_{j>K}v_j(f)^2\right)\right] ,
$$
簇不足 $K$ 个时空缺质量置零。则对每个实格距 $1/R\le1$ 都有
$$
 \boxed{\displaystyle
 \left|\mathbb E e^{it X_{1/R}(f)}-B_{R,L,K}(t,f)\right|
 \le C_{f,t}\big(L^{-1}+(K+1)^{-1}\big).}                       \tag{3}
$$
无需将 $t$ 限制在原点附近。$B$ 中保持原 $b_R$，故 (3) 已包括从中间模型回到原场的误差。

事实上对权重 $b_R|f(x/R)|$ 同样成立上节的中央方差损失界 $C_f/L$：其总重不超过 $C_f M_a$。可以直接对簇的余弦乘积使用这项损失，以保留它的一次幂。取两份有序 FK 簇划分。在一个粗簇内将细簇依次合并，记两个待合并组的有符号 $f$ 质量为 $u,v$。其条件特征函数之差满足
$$
 |\cos(t(u+v))-\cos(tu)\cos(tv)|
       =|\sin(tu)\sin(tv)|\le t^2 |u||v|.
$$
其余簇的余弦因子绝对值至多一。每对原细簇只在第一次合并时计入，故所有合并的代价至多 $t^2\sum_C\sum_{i<j}w_{C,i}w_{C,j}$，其中 $w_{C,i}$ 是细簇在权 $b_R|f(\cdot/R)|$ 下的非负质量。取平均后恰等于 $t^2/2$ 乘以上述正包络的方差损失。这证明 (3) 的第一项，对有符号 $f$ 保持 $L^{-1}$ 速率。计算可先在有限有序 FK 图上作，有界源支集和自由耗尽给出无限原态与有限自由盒的结论。第二项可在有限盒直接证明。条件于 FK，每簇独立着色，条件特征函数是所有 $\cos(t v_j(f))$ 的乘积。记 $Q=\sum_j v_j(p)^2$。由 $p>0$ 及紧支集，$|v_j(f)|\le\|f/p\|_\infty v_j(p)$。降序排列给出 $v_{K+1}(p)^2\le Q/(K+1)$。利用 $|\cos y-e^{-y^2/2}|\le C y^4$，尾部逐项替换的总代价至多 $C_{f,t}Q^2/(K+1)$。条件 Jensen 给出 $\mathbb E Q^2\le\mathbb E_{\Lambda}X_{1/R}(p1_{\Lambda/R})^4\le C_p$，最后用正源配对和原无限态方差上界。全部量都是确切原格点和，无格胞积分误差。

在联合投影上取 $f=\sum_i s_i f_i$ 即可使用 (3)。给定精度时两条路径可取同一个 $L,K$，而两个起始格距任意。按 $L,K$ 再送极限，若这些有限盒表达式在跨格距时相差趋零（或其上极限可随 $L,K$ 消失），则全场唯一性及原矩接口随之成立。对两端作出的删减是有误差界的，剩余的 $B_{R,L,K}$ 仍取决于格距和盒内的真实临界 FK 律。
