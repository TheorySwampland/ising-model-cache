# 用两个加权格点选簇的递推

固定本单元的原模型、实尺度 $R=1/a$ 及共同归一化 $b=b(1/R)$。取非负光滑紧支包络 $h$，对待测有限源线性组合 $g$ 有 $|g|\le Bh$。写 $m_C(g)=b\sum_{x\in C}g(x/R)$ 和 $u_C=m_C(h)$。以下估计在每次删去已发现簇得到的诱导域 $D$ 上也成立。$D$ 总取自由边界，删除后沿用原 $b$。记
$$
 H_D=\mathbb E_D\sum_C u_C^2,\qquad
 Q=\sum_Cu_C^2,\qquad
 \phi_D(s;g)=\mathbb E_D e^{is X(g)} .
$$
$H_D\le H_0:=H_{\mathbb Z^3}$，且 $H_0$ 有共同尺度上界。紧支检验足以识别切线。对联合尺度，可将精确的归一化比吸收到 $g$ 并选同一包络，见[标记簇推导](marked-remainder.md)。

## 精确的选簇核

当 $H_D>0$，按概率 $b^2h(x/R)h(y/R)G_D(x,y)/H_D$ 抽取有序格点对，允许 $x=y$。在自由 FK 律下条件于 $x\leftrightarrow y$，取含 $x$ 的簇 $C$。记此簇的分布为 $P_D$。对任意有界可测簇函数 $L$，
$$
 H_D P_D[L(C)]=\mathbb E_D\sum_C u_C^2 L(C).
 \tag{1}
$$
同一原模型上的平方质量偏置已用于[局部簇标记的 IIC 识别](https://github.com/TheorySwampland/ising-model-cache/blob/4420b49c6f7c14967434b02254c5b3f5a324e0a8/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/cluster-iic-scalar-identification.md)。式 (1) 给出确定归一化的概率核；以下把核迭代于真实余域。给定 $x,y,C$，余域服从 $D\setminus C$ 上的自由 FK 律。固定该完整簇强制割边关闭，条件事件 $x\leftrightarrow y$ 已由簇记录决定。可如[标记簇推导](marked-remainder.md)在自由有限图分解权重，再对指定有限簇的柱事件穷尽。删域由自由全空间律支配，在临界点所有簇几乎处处有限。由当前域独立按上述核取一个簇，再转移到 $D\setminus C$，如此得到一条马尔可夫链。若 $H_D=0$，取吸收态并令后续带权项为零。

在固定 $D$ 上对 FK 颜色乘积 $\prod_C\cos(s m_C(g))$ 求导并用 (1)，得
$$
 -\partial_s\phi_D(s;g)=s H_D P_D\!\left[
 v_C^2\,\operatorname{sinc}(s m_C(g))\,\phi_{D\setminus C}(s;g)\right],
 \qquad v_C=m_C(g)/u_C .
 \tag{2}
$$
$P_D$ 只取 $u_C>0$ 的簇，且 $|v_C|\le B$。$\operatorname{sinc}(z)=\sin(z)/z$ 连续延拓至零。紧支使每个格距的颜色乘积只有有限个相关因子。这里的补域是重新取自由律。以此方式抽取两次簇与在一个既有样本上连续按其随机剩余总质量抽簇具有不同的转移概率。

积分 (2) 并重复代入。在 $0\le s\le S$ 区间，每一步线性积分算子的绝对值受 $B^2H_0\int_0^s u\,du$ 控制。保留常数项以及深度 $1,\dots,J$ 的积分项，余项统一至多
$$
 \frac{(B^2 H_0 S^2/2)^{J+1}}{(J+1)!}.
 \tag{3}
$$
这是嵌套有序积分的体积界，末端特征函数的绝对值至多一。深度 $j$ 的积分是同一链前 $j$ 个 $(H_D,v_C,m_C(g))$ 的有界函数的期望。因此每个固定精度仅需有限次选簇，所有支撑外的簇、整域随机条件协方差及其标签均已积分掉。

## 小质量簇的删域损失

写 $\Delta_D(C)=H_D-H_{D\setminus C}\ge0$。给定 $\delta>0$，
$$
 H_D P_D[\mathbf1_{\{u_C\le\delta\}}\Delta_D(C)]
 \le \sqrt{3}\,\delta H_D^{3/2}.
 \tag{4}
$$
此式对直径没有条件。证明时取 $w(u)=u\min(u,\delta)$，$W=\sum_C w(u_C)$。因 $w(u)/u$ 单调递增，$w$ 超可加，$W$ 在每次开边合簇时递增。FK 正关联给出 $\operatorname{Cov}_D(W,Q)\ge0$。逐簇揭示的补域独立性给出
$$
 \mathbb E_D\sum_C w(u_C)\Delta_D(C)
 =\mathbb E_D\sum_C w(u_C)u_C^2-\operatorname{Cov}_D(W,Q)
 \le\delta\,\mathbb E_D\sum_Cu_C^3.
$$
按顶点展开成指定簇记录即可应用独立性，亦可在 (1) 中取有界权 $w(u)/u^2$。左边控制 (4) 的左边。两次 Cauchy–Schwarz 得
$\mathbb E_D\sum u_C^3\le(H_D\,\mathbb E_D\sum u_C^4)^{1/2}$；同簇四元组属于偶簇分拆，故 $\mathbb E_D\sum u_C^4\le\mathbb E_D X(h)^4\le3H_D^2$。这证明 (4)。

对任意嵌套诱导域 $D'\subset D$，完整场特征响应同时满足
$$
 |\phi_D(s;g)-\phi_{D'}(s;g)|
 \le \tfrac12 s^2 B^2(H_D-H_{D'}).
 \tag{5}
$$
用自由 FK 的单调耦合，将 $D'$ 的开边作为 $D$ 开边的子集。先将新顶点作为孤立簇加入，再按大配置合并各小簇。增加一孤立点的余弦代价至多 $s^2 B^2u^2/2$。把簇 $A,B'$ 合并的余弦乘积差为 $-\sin(s m_A(g))\sin(s m_{B'}(g))$ 乘以其余余弦，故代价至多 $s^2 B^2 u_Au_{B'}$。二者均至多条件包络方差增量乘 $s^2B^2/2$。各步求和后取期望即得 (5)；紧支允许只计算有限多个带权点上两分拆的合并。

把 (4)、(5) 代回 (2)。对 $u_C\le\delta$ 的转移，回填 **整个** 簇，再用 $|\operatorname{sinc}(z)-1|\le z^2/6$。定义确定的域系数
$$
 A_{D,\delta}(g)=\mathbb E_D\sum_{u_C\le\delta}m_C(g)^2 .
$$
于是对 $s\ge0$，
$$
 \partial_s\phi_D+s A_{D,\delta}(g)\phi_D
 = -s H_D P_D[\mathbf1_{\{u_C>\delta\}}v_C^2
       \operatorname{sinc}(s m_C(g))\phi_{D\setminus C}]
       +e_D(s),\qquad
 |e_D(s)|\le s^3 B^4\left(\tfrac{\sqrt3}{2}\delta H_D^{3/2}
                         +\tfrac16 \delta^2 H_D\right).
 \tag{6}
$$
式中 $\phi_D=\phi_D(s;g)$。将 $e_D$ 置零，初值仍为一，用因子 $\exp[-(s^2-u^2)A_{D,\delta}/2]$ 构造积分递推。域间转移只涉及 $u_C>\delta$ 的完整簇，转移使用原 $P_D$ 的限制（保留其总质量）。对 $0\le s\le S$，忽略 $e_D$ 的误差统一至多
$$
 \frac{S^4 B^4}{4}\left(\tfrac{\sqrt3}{2}\delta H_0^{3/2}
                   +\tfrac16\delta^2 H_0\right)
       \exp(B^2H_0 S^2/2).
$$
这是对各次有序积分应用 (3) 后求和所得。若以有限深度展开检验，可直接将 (6) 在真实 $\phi$ 上迭代；余下深层真实特征函数给 (3)，各深度的已积误差给上述上界。$A_{D,\delta}$ 可由 $K_D(g,g)-H_D P_D[\mathbf1_{\{u_C>\delta\}}v_C^2]$ 计算，$K_D(g,g)=\mathbb E_D X(g)^2$。这里的控制使用平方质量选簇，适用于窗质量小但几何直径大的簇。独立位置标记的采样权在小质量处是一阶，两种选簇估计各有适用范围。

## 第四矩与待选数据

取 $g=h$，令 $F_n(D)=\mathbb E_D X(h)^{2n}$，$F_0=1$。任意偶次矩有精确递推
$$
 F_n(D)=H_D\sum_{k=1}^n {2n-1\choose 2k-1}
       P_D[u_C^{2k-2}F_{n-k}(D\setminus C)].
$$
在偶簇分拆中标出第一个自旋，选出同簇的其余 $2k-1$ 个自旋，再求和；该簇的两份质量用于 (1)。特别地
$$
 3H_D^2-F_2(D)
 =H_D P_D[3\Delta_D(C)-u_C^2],\qquad
 H_D P_D[\Delta_D(C)]
 =\mathbb E_D\sum_Cu_C^4-\operatorname{Var}_D Q.
$$
后一式由 (4) 证明中的恒等式取 $w(u)=u^2$ 得到。结合完整四阶负累积量，平均删域损失介于第四簇质量的 $1/3$ 与 $1$ 倍之间（左边含 $H_D$）。原 Wick 缺口仍取二项带符号差。

这一恒等式也给出整条选簇链的质量预算。设 $D_0=\mathbb Z^3$、$D_{j+1}=D_j\setminus C_j$，按完整核 $P_{D_j}$ 逐步选簇，吸收后记 $u_{C_j}=0$。由 $P_D[u_C^2]\le3P_D[\Delta_D(C)]$，取条件期望并对 $j$ 望远镜求和，
$$
 \mathbb E\sum_{j\ge0}u_{C_j}^2\le3H_0,\qquad
 \mathbb E\#\{j:u_{C_j}>\delta\}\le3H_0/\delta^2.
$$
总步数可以随格距增长。这两个界对整条链共同成立，使用的是每步完整概率核。

对固定 $\delta,J$，需比较的是真实域方差、每个访问域的 $A_{D,\delta}$，以及有限步抽到的大质量簇方向与质量。更弱地，只须比较 (6) 的有界积分项。若在任意给定有限源的这些积分上能得出两条几何网格各自的 Cauchy 估计，(3)、(6) 使两网格场律各自唯一，再由既有全尺度接口升级。深度一已经含有原协方差的尺度选择。现有估计压低了小质量簇对域的影响，仍需证明大质量簇在原临界律下与删域协方差的跨尺度稳定性。

参见[既有四阶 FK 分解](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/fk-fourth-defect.md)、[双副本活跃簇删除时的边界补偿](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/ginibre-cluster-deletion.md)和[原尺度场的有限簇近似](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/block-mechanism.md)。
