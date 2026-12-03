# 从原临界态到非高斯子列的证明图

## 命题

在三维最近邻零场 Ising 的临界无限体积自由态下，固定一个非负、在单位立方上等于一的 $\varphi\in C_c^\infty(\mathbb R^3)$。令 $M_R(g)=\sum_xg(x/R)\sigma_x$，$\Psi_R(g)=M_R(g)/\sqrt{\operatorname{Var}M_R(\varphi)}$。目标是存在 $R_j\to\infty$，使 $\Psi_{R_j}$ 在 $\mathcal S'(\mathbb R^3)$ 中依分布收敛到一个非高斯随机场。当前选择的充分读数是沿同一列尺度有 $-\kappa_4(\Psi_{R_j}(\varphi))\ge c>0$。

## Yang–Mills 原构造的粗图

贯穿原图的是同一族 Wilson 测度。每一步精确积分掉细尺度自由度，同时把得到的密度写回下一步可以接收的形式。负责控制密度的轨道也负责传递原格可观测量。下表按 Humanise YM 的表述，保留该专著注明的构造假设。[主定理](../../../../TopicRef/pure-yang-mills--manuscript--hairer/manuscript/HumanizeYM_v3/main-theorem.tex) · [证明导读](../../../../TopicRef/pure-yang-mills--manuscript--hairer/manuscript/HumanizeYM_v3/reading-guide.tex) · [构造假设](../../../../TopicRef/pure-yang-mills--manuscript--hairer/manuscript/HumanizeYM_v3/chapters/19-assembly.tex)

| 角色 | 输入、输出及其用途 |
| --- | --- |
| 启动 | 短距离弱耦合和 Wilson 作用的具体形式给出细端的主作用、小场余项和大场能量代价。它们要满足单步定理的输入界。[第 4 章](../../../../TopicRef/pure-yang-mills--manuscript--hairer/manuscript/HumanizeYM_v3/chapters/04-blocking.tex) · [第 9 章的 Wilson 初值](../../../../TopicRef/pure-yang-mills--manuscript--hairer/manuscript/HumanizeYM_v3/chapters/09-renormalization.tex) |
| 单步 | 用二次型控制涨落，积分小场，保留大场代价，把生成的局部项配回主作用。输出是同类密度及更新的耦合和余项。原稿在此使用固定森林的局部展开、反射图册与有限周期估计。[第 5–9 章入口](../../../../TopicRef/pure-yang-mills--manuscript--hairer/manuscript/HumanizeYM_v3/reading-guide.tex) |
| 共同轨道 | 在单步界下共同选择各尺度的参数，调节裸耦合使有限步轨道到达给定粗端，再比较不同截断下的同一尺度。跨截断比较还用到扩大参数域上的假设。[第 10 章](../../../../TopicRef/pure-yang-mills--manuscript--hairer/manuscript/HumanizeYM_v3/chapters/10-common-trajectory.tex) |
| 插入与极限 | 在这条轨道上联合传递多枚原格插入及其合并项，从归一关联读出连续场。带标记森林的局部性和重启后的积分有各自的假设。先取固定物理体积的截断极限，再取体积子列。[第 11 章](../../../../TopicRef/pure-yang-mills--manuscript--hairer/manuscript/HumanizeYM_v3/chapters/11-marked-insertions.tex) · [原稿进度](../../../../TopicRef/pure-yang-mills--manuscript--hairer/manuscript/HumanizeYM_v3/PROGRESS.md) |

## 迁移到 Ising 的粗图

以 Yang–Mills 构造的分工及其启动方式为初值。原格模型须先给出足以启动多尺度归纳的控制。精确积分一个尺度后，所得有效作用既能进入下一步，也能传递同一原磁化的插入。在一条共同的尺度子列上，传递的精度须足以分辨相互作用留下的磁响应。原场的紧性和矩收敛把这个响应带到极限。Ising 已有能精确传递块磁化的构造，也已有把原场四点下界传到场极限的推导，这为两端按上述分工接合提供了依据。两端之间的归纳尚待建立。

第一处差额是启动。YM 由短距离弱耦合得到可以反复使用的初始界。Ising 在精确临界点能提供怎样的控制，取决于后续归纳实际需要的强度。终点只要求一条子列，给尺度安排留下了余量。例如，一段尺度上累计的误差若小于能被原磁源读出的相互作用，就允许其中有单步损失。采用这样的安排会改变单步所需的界，也会改变原模型须在启动时交付什么。

~~~mermaid
flowchart LR
    A[原临界自由态] --> B[原模型供给启动归纳的控制]
    B --> C[一次积分并恢复归纳界]
    C --> D[选择共同尺度并累计损失]
    C --> E[传递原磁插入及合并项]
    D --> F[同列上可分辨的非高斯磁响应]
    E --> F
    A --> G[原场紧性和矩收敛]
    G --> H[非高斯标度子列]
    F --> H
~~~

| 节点 | 依赖和所需结论 | 现有余量与开放差额 |
| --- | --- | --- |
| 原态进入归纳 | 精确 $\beta_c$ 的最近邻测度给出足以支撑后续归纳与磁插入的初始控制。 | 启动角色在 Ising 中只有部分对应。一种实现保留块边界及总磁化，将作用写成任意强的近邻块相互作用 $\Phi$ 和远端余项 $W$，原作用可取 $W_0=0$。若以它启动，仍缺 $\Phi$ 中磁响应的控制。其他实现应按同一启动角色及下游所需的强度来衡量。[原分块 SF1–SF2](../critical-3d-ising-conformal-limit-phase-2-session-5/work/surface-fiber-renormalization.md) |
| 一次积分后维持归纳 | 从已进入归纳的块律，精确积分一层，同时重新估计近邻块作用和余项。 | 已有分块容许 $\lVert W'\rVert_a\le\frac12\lVert W\rVert_a$，近邻块作用可很强，所保留的边界状态数随尺度增长。这个界在 $W_0=0$ 时也成立，因而磁四点的信息必须在近邻作用或它与带源项的关系中取得。需控制的是影响下游读数的组合，其余自由度可继续保留。[局部项吸收与远端收缩](../critical-3d-ising-conformal-limit-phase-2-session-5/work/local-core-absorption.md) |
| 共同尺度 | 由初始界和单步估计选出一条可迭代的尺度列，累计误差受控。零场作用、两点归一和四个磁源共用这条轨道，温度固定为 $\beta_c$。 | 旧稿已能让两点和四点在某些共同尺度上分别满足增长界。要由同一原态支付连续分块的损失，并保留足够多的三维增益。[共同尺度与磁链](../critical-3d-ising-free-tangent/work/coherent-cell-quartic.md) |
| 原磁插入与相互作用的读出 | 将同一归纳用于原磁源，连同插入合并时产生的项一起传递。共同尺度上的估计须把一个固定原磁观测与高斯值区分开。当前可用的充分读数是归一负四阶累积量。 | 块总磁化可以精确保留。在高斯反设下，旧稿另有每个固定扰动阶的控制。若用子块混合四点实现这个角色，需要让它们在原态中的合计超过传递误差。若使用加键模型或有限强度外场，相应误差还包含回到原态的代价。[固定阶带源计算](../critical-3d-ising-free-tangent/work/coherent-cell-quartic.md) · [现有比较的边界](../critical-3d-ising-free-tangent/work/joint-record-amputation.md) |
| 场子列 | 原态四点增益与原场紧性、矩收敛一起推出目标。 | 若在单位方差的立方磁化上先得到正下界，$\varphi$ 在该方块上等于一，负四点核逐项非负，方差由覆盖其支撑的固定数目立方控制，所以下界传给固定光滑窗。再抽取收敛子列，四阶累积量随矩传到极限。这一末端已有原稿可用。[原场紧性与混合矩](../critical-3d-ising-conformal-limit-phase-2-session-3/work/field-interface.md) |

## 保留块边界的一种局部实现

取边长 $R=Lr$ 的原立方，划成 $m=L^3$ 个子块。记 $v_s=\operatorname{Var}S_s$，$X_i=S_i/\sqrt{v_r}$ 为单位方差子块磁化，$Y=S_R/\sqrt{v_R}$，$A=v_R/(m v_r)$。在保留边界与磁化的分块前后，四个磁源可作用在同一个原态上。由累积量的多线性，

$$
-\kappa_4(Y)=\frac{1}{(mA)^2}\sum_{i,j,k,l=1}^{m}\big[-\kappa(X_i,X_j,X_k,X_l)\big].
$$

只取四个指标全相同的项，仅得 $d_r/(mA^2)$，其中 $d_r=-\kappa_4(X_1)$。因此一份能继承的局部作用和一个非零的子块四点，还需要对**不同子块的混合项**给出量级。旧稿提出的比较量为 $d_r\sum_i\operatorname{Cov}(Y,X_i)^4$，在其立方分割中量级为 $d_r A^2/m$。两点函数给出了这个比较量的系数，开放的是它能以多大的比例进入左侧的真实四点。[原模型的子胞估计](../critical-3d-ising-free-tangent/work/sparse-block-dose.md)

四维可用来衡量这项实现可能提供的余量。若实际方差比给出 $A\asymp L^2$，则 $A^2/m$ 在三维为 $L$ 量级，在四维为常数量级。三维实际方差的增长率、该比较量中能由原态读出的份额，以及这份余量能支付多少尺度上的传递损失，都待确定。这个算式给出了比较各节点得失的一项依据。[不同维数的子胞计数](../critical-3d-ising-free-tangent/output/ym-transfer.md) · [四维临界 Ising 的高斯极限](https://annals.math.princeton.edu/2021/194-1/p03)

## 调整记录

* 2026-12-03，建图。把第五单元已有的远端收缩及精确磁化保留接到了启动与单步。由此把第一处差额定位为强近邻块作用中的磁响应控制。这个选取同时影响启动和最终四点增益，两处放在同一次分块中研究。全图开放。
* 2026-12-03，修正粗图的启动节点。上一版把保留边界和总磁化的一种分块写在了所有证明都要经过的位置。现将该节点改为原模型对多尺度归纳的初始控制，把边界分块所得的界记在它能支撑的位置。子列目标容许在多个尺度之间分配损失，启动和读出所需的强度须随这种分配一起调整。
