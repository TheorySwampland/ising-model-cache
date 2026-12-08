# 任意温度路径和任意远端点的双端 IIC

取零场最近邻自由 FK–Ising 律。任取 $\beta_j\to\beta_c$ 及 $|y_j|_\infty\to\infty$，三维中有
$$
    \phi_{\beta_j}(\omega_K\in\cdot\mid0\leftrightarrow y_j)
                  \longrightarrow \nu_K\quad\text{于全变差},                     \tag{1}
$$
其中 $K$ 为任意固定物理键窗，$\nu$ 为 Panis 临界远点条件律。端点可以在亚临界相关长度以外任意远处，方向也可以变化。同一份已条件的样本在两个端点处的微观窗联合趋于两份独立的 IIC 边际。对每个固定 $u$ 还得到两点函数的相对平移估计
$$
              \frac{G_{\beta_j}(y_j-u)}{G_{\beta_j}(y_j)}\longrightarrow1.       \tag{2}
$$
亚临界侧的局部条件律及外部键混合亦由 [Panis 定理 2.5、命题 2.6 和式 (3.8)](https://arxiv.org/html/2406.15243v2#S3.SS1) 给出，对远端点无需相关长度上界。这里的锥体换源给出覆盖有序侧的同一证明，并保留全空间分划。(2) 在推导中由原条件律读出。原始分母在深亚临界距离上可以非常小。

## 从终端方向选取一块临界质量

[接线盒补偿换源](all-radii-wired-iic.md)中，用于缓冲的点只须满足 $m_j(u)\ge m_j(0)$。此处令 $m_j(x)=G_{\beta_j}(y_j-x)$。经格点对称及取子列，可以固定一个坐标系使每个 $y=(y_1,y_2,y_3)$ 的三坐标非负且 $y_1=|y|_\infty\to\infty$。取同一锥体中的中间点
$$
 \mathcal C=\{u\in\mathbb Z^3:\ u_i\ge0,\quad u_1\ge u_2+u_3\}.
$$
对每个固定 $u\in\mathcal C$，当 $y_1$ 充分大时，在所有温度都有 $G_\beta(y-u)\ge G_\beta(y)$。[Messager–Miracle-Solé 反射不等式，式 (5.2)–(5.3)](https://arxiv.org/pdf/1912.07973)

具体地，偶对称把目标横坐标写为 $b_i=|y_i-u_i|$，$i=2,3$。若 $b_i\le y_i$，将该坐标向零移动不会减小两点值。若 $b_i>y_i$，增量 $w_i=b_i-y_i$ 不超过 $u_i$，此时原横坐标小于固定的 $u_i$。设当前第一坐标为 $a$、当前该横坐标为 $b$。把 $(a,b)$ 换成 $(a-w_i,b+w_i)$ 是关于整格对角平面 $x_1-x_i=a-b-w_i$ 的反射。对充分大的 $y_1$，原点与新点在这平面的同侧，故 MMS 给新点的两点值至少为旧点值。最多两次操作花去的第一坐标步数不超过 $u_2+u_3$；最后将剩余的 $u_1-\sum w_i$ 步向零移，即达所需值。只用了轴向与对角反射，未要求离轴的两点函数已具有径向渐近式。

写 $G=G_{\beta_c}$。有 $\sum_{u\in\mathcal C\cap B_r}G(u)\ge c\chi_r$ 于充分大 $r$。确实，对大二进尺度 $s$，在锥中取 $s/8\le u_1<s/4$、$0\le u_2,u_3\le s/32$ 的整点。共有 $\asymp s^3$ 个，且 $|u|_1\le s/2$；其两点值均至少为 $G(\lfloor s/2\rfloor e_1)$，而 $B_s\setminus B_{s/2}$ 中各点均不超过这一值。各二进块可取为互不相交。求和并用一次固定倍率的 $\chi$ 比较即得。锥中减去一个固定内盒仍保留发散质量。

## 根流的补偿权重

所有换流先在有限自由盒进行，对固定 $\beta_j,y_j$ 先作盒耗尽。涉及 $G_\beta$ 的几何不等式只在这一步后使用。有限图中的局部 FK 条件律传到全空间条件律，可用自由盒单调耗尽及连接的有限开路见证；逐项传有限个两点表达式后再送 $j\to\infty$。以下记号省略盒下标。

在源分别为 $0y,\varnothing$ 的两份流之和中，写 $I_u$ 为 $u$ 在根分量中。取 $H_i=(B_{r_i}\setminus B_l)\cap\mathcal C$、$a_i=\sum_{u\in H_i}G(u)$。在[有限缓冲估计 (2)–(4)](ghost-root-selection.md)中，对每个 $u$ 使用
$$
             J_u=\frac{m_j(0)}{m_j(u)} I_u .
$$
准确有 $E J_u=G_{\beta_j}(u)$。链图上界给
$$
 E J_u J_v\le G_{\beta_j}(u-v)
    \left[G_{\beta_j}(u)\frac{m_j(0)}{m_j(u)}
         +G_{\beta_j}(v)\frac{m_j(0)}{m_j(v)}\right].
$$
对选定的有限多个锥中点，两个分数最终均不超过一。设 $W=k^{-1}\sum_i a_i^{-1}\sum_{H_i}J_u$。固定 $l$ 后递增选择 $r_i$，仍有 $\limsup_j E(W-1)^2\le C/k+\epsilon$。对角项用 $2\chi(2r_i)/a_i\le C$。对 $i<j'$ 的第一项，为每个固定 $u\in H_i$ 在 $H_{j'}$ 中求和 $G(v-u)/a_{j'}$，随 $r_{j'}\to\infty$ 趋一，因为临界远端固定平移比 $G(v-u)/G(v)\to1$。第二项 $a_{j'}^{-1}\sum_{H_{j'}}G(v)G(v-u)\to0$。因此每个有限缓冲阶段都能选出下一半径。此处用的是**临界**平移比，在三维亦由[有序侧格点梯度估计 (1)](simultaneous-ordered-endpoint.md) 取 $\beta=\beta_c$ 得到；各离临界的平移比未作为输入。

在 $K$ 外换源，$J_u$ 的主项正是 $G_{\beta_j}(u)$ 乘 $0u$ 流的局部读数。相对误差至多
$$
             2\sum_{z\in K_0}G_{\beta_j}(u-z)\,m_j(z)/m_j(u),
$$
$K_0$ 为该窗的端点。GKS 或 FK 正关联给 $m_j(0)\ge G_{\beta_j}(z)m_j(z)$，所以对固定 $K_0$ 这些比在锥中有一致上界 $\max_{z\in K_0}1/G_{\beta_j}(z)$。先取温度极限，每个固定 $u$ 的局部有限源流都趋于相应临界流，再把 $l$ 取大，此相对误差即可任意小。方差、换源及临界有限源到远源的误差都对局部事件一致；独立 FK 补边即给 (1)。有限格点对称不导致不同极限，因为 $\nu$ 继承原模型的立方对称。

对一条从 $0$ 到 $u$ 的固定物理格路 $P$，令 $B_P=\prod_{e\in P}(2\omega_e/p_\beta-1)$，$p_\beta=1-e^{-2\beta}$。给定 FK 键，$\mathbb E(\sigma_0\sigma_y\mid\omega)=\mathbf1_{0\leftrightarrow y}$；给定全体自旋，$\mathbb E(B_P\mid\sigma)=\sigma_0\sigma_u$。故条件局部均值 $\phi_\beta(B_P\mid0\leftrightarrow y)$ 正好为 (2) 的比。沿临界远点同一均值趋一；(1) 及 $p_{\beta_j}\to p_c>0$ 给 (2)。这种双向读数也说明固定点集的奇自旋远端振幅，沿任意这些温度和端点趋近路径都取[相同 IIC 系数](ghost-root-selection.md)。

## 两个端点及完整的远处几何

固定 $K$，在 (1) 中还可保留距原点至少 $N_j\to\infty$ 的全体物理键、这些远处顶点在全图的分划，以及 $y_j$ 所在的远处块（在远端顶点集中加入 $y_j$）。其与根窗的联合律，在全变差下渐近分解为该远处记录自身的律乘 $\nu_K$。

为见此，按[交换内外流的有限图估计 (2)–(3)](supercritical-exterior-mixing.md)依次选定 $n<s<l<r_1<\cdots<r_k=M<N$。在已换源图上，交换外部测试的失败概率至多为
$$
 \phi_{\beta_j}(B_M\leftrightarrow B_N^c)/G_{\beta_j}(u)
   +\phi_{\beta_j}(B_n\leftrightarrow B_{s-1}^c)
   +\sum_{z\in\partial B_s}G_{\beta_j}(u-z)m_j(z)/m_j(u).
$$
均为上节相同的 $J_u$ 主权。前两项在温度极限中以普通临界有限环带事件支付；先选 $s$，在 $M$ 固定后再选 $N$。末项在 $s$ 固定时可用 GKS 将比值上盖于仅依赖 $s$ 的常数，再选 $l$ 大以克服它。$|y_j|$ 与所测试的外部半径最终都大于这一固定 $N$。对所有外部柱测试统一比较乘内窗测试前后的两个换源式，所余为固定 $u$ 的局部源期望与 $\nu_K$ 的误差，故得到纯外部键版本。最后用 $\nu$ 的唯一无限簇及单端性和 (1) 将远顶点在全图的分划改用删去 $B_N$ 后的分划；其全体同时出错的事件正由上述引文末节的两支环带事件上盖。取另一端的固定键窗作远处读数，再按平移及 (1) 识别它的边际，给两个独立 IIC 的结论。这里选定的是远点或它的完整块。对自由单臂只要求某个未指定的外层点可达，仍需控制该条件改变的样本权重。

## 超临界构造对维数的依赖

单就 [Panis 公开问题 2 的局部律等式 (1.26)](https://arxiv.org/html/2406.15243v2#S1.SS4.SSS1)，[环带平均的证明](rooted-limit-selection.md)也在每个固定 $d\ge3$ 成立。说明其输入以界定这一延伸。有限图链估计不依赖维数。在 $\mathbb Z^d$ 上临界自由 FK 无无限簇、临界磁化率发散，且有序侧存在唯一的正密度无限簇，其遍历密度给相同的远源平均。对临界缓冲球，$G(x)\to0$ 由红外界可知，MMS 给 $\chi(2r)\le C_d\chi(r)$，因 $B_{2r}\setminus B_r$ 的每点值至多 $G(re_1)$，而 $B_{\lfloor r/d\rfloor}$ 中每点值至少为 $G(re_1)$。固定半径平移所需的临界质量比较可以直接沿 $\chi(r+d_0)/\chi(r)\to1$ 的任意大半径选取，其中 $d_0$ 为此步已固定的内半径；这种选择只用 $\chi(r)\le |B_r|$。故环带平均证明的 (4)–(5) 仍成立。最后一步的临界远端局部极限正是 Panis 在每个 $d\ge3$ 的定理 1.1。局部律等式本身无需另证高维 FK 根簇的端数。[临界磁化的连续性](https://arxiv.org/abs/1311.1937)
