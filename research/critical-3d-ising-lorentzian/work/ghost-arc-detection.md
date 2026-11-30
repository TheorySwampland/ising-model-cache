# 局部正磁场探测穿球磁腿与真实共同质量

设原三维最近邻模型的临界 Coulomb 振幅 $A_c>0$。写 $G(x)\asymp(1+|x|)^{-1}$，磁源共用题面的方差规范。每对端点在两个分离的固定光滑体窗中按其临界二点权抽取。$K$ 是一份真正有源电流加一份独立真空电流后的完整源分量，$\Gamma$ 是有源电流按固定次序取出的原生骨架。

有两个不同尺度的实场探测。其一，在宏观球内施每点 $R^{-5/6}$ 的正场，会一致压低每份穿入内球的零场源分量记录的权重，连只有 $O(R)$ 个穿越点的记录也一样。将它和独立占据时钟合用，得到式 (5) 的真实穿球检验。其二，只在独立抽出的一张增广磁腿上施每点 $R^{-3/4}$ 的正场，以固定正概率使另一对分离磁源的真实截断二点损失固定比例。第二项的依据是对任意 $r\to\infty$、$r=o(R)$ 的介观分辨率，一个真实共同格点附近的两份总磁簇各有 $r^2$ 量级的下界，共同格点数有 $r$ 量级的下界，还可控制两张体积电荷一直到格距的 Newton 能量尾。[此前的宏观共同点 Palm 律及固定半径比结论](macroscopic-root-switch.md) · [Brownian 桥占据的识别](current-occupation-limit.md)

## 真实正场给完整记录的似然

先把图取为有限自由图 $H$，用 $P_H(\mathbf h)=\log E_{H,0}\exp(\sum_x h_x\sigma_x)$ 记有限磁压强增量，$\mathbf h\ge0$。删点时删图外的场系数取零。令

$$
 D_K(\mathbf h)=P_H(\mathbf h)-P_{H-K}(\mathbf h),\qquad
 T_K(\mathbf h)=e^{-2D_K(\mathbf h)} .
$$

对两枚非负磁源 $A,B$，设 $C_0(A,B)=E_0(AB)$，$C^T_{\mathbf h}(A,B)=E_{\mathbf h}(AB)-E_{\mathbf h}A\,E_{\mathbf h}B$。则

$$
       \frac{C^T_{\mathbf h}(A,B)}{C_0(A,B)}
       = E_{Q_0^{AB}}T_K(\mathbf h),\qquad 0<T_K\le1 .                    \tag{1}
$$

同一等式可逐记录乘以任意非负的 $K$、端点和分量内部两色电流权。正场一侧只保留源分量与 ghost 不通的记录。在这种记录上，分量内部两色权及所有离开该分量的零电流均与零场相同。外部两份配分函数分别改为有场的 $Z_{H-K}(\mathbf h)$，全分母则改为 $Z_H(\mathbf h)^2$。两侧相除得 (1)，GKS 沿 $s\mathbf h$ 积分给 $D_K\ge0$。实际上

$$
 D_K(\mathbf h)\ \ge\
 \sum_{z\in K}h_z\int_0^1 m_{H,s\mathbf h}(z)\,ds .                       \tag{2}
$$

余图中 $z\notin K$ 的每个磁化也由全图磁化从上控制。所有式子先固定 $R$ 和各场的有限支撑，随后自由耗尽，原总簇的有限盒记录可由已有的反射包含估计传递。[正场截断二点的双电流表示，§3](https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf) · [零场原分量的删点配分式](two-current-occupation.md)

在一份真正通向 ghost 的单源骨架中，首次抵达 $y$ 后立即走向 ghost 的概率含 $\tanh(h_y)/m_D(y)$，$D$ 是这份前缀自己的余图。若指定最后的物理端点为 $b$，则每份前缀另乘余图中最终停在 $b$ 的权，不能把此前的单源终止概率当作原 $ab$ 桥上独立附加的时钟。具体地，在固定有限图上取 $h_y=\epsilon f_y$、$f_b>0$。按实际正场骨架的链式分解，最后一步为 $b\to g_b$ 的每条记录的未归一权除以 $\epsilon f_b$ 后，随 $\epsilon\downarrow0$ 趋于对应的原零场 $\rho_0(\Gamma_{a\to b})$。因为先检查 ghost 边，前缀只在终点首次抵达 $b$；该步的配分比趋一，前面所有物理步的配分比趋零场值。求和再归一即为原 $ab$ 骨架律。独立的偶 ghost 边可另外抽取，它们的零电流概率为 $\operatorname{sech}h_y$，在两份原电流上只给按顶点数计的乘积。[单源终止的准确分母与次序](field-magnetic-low-frequency.md)

若 $\mathbf h$ 只是在固定光滑体窗中加有界的宏观磁源，即 $h_z=b_R f(z/R)$，正 Coulomb 分支的 GFF 极限和一致指数矩使 $C^T_{\mathbf h}(A,B)/C_0(A,B)\to1$。由 (1)，$E_{Q_0}(1-T_K)\to0$。因此连完整的、归一化后的正场避开 ghost 的带色记录律与原 $Q_0$ 的全变差也趋零。这类场本身不足以删去有固定零场概率的穿球记录。[高斯极限中的真实正场中心化磁化](centered-ghost-window.md)

## 能压低每条穿球记录的场强

固定三个同心宏观球 $B_0\Subset B_1\Subset B_2$。外部磁源避开 $\overline B_2$，在 $RB_2$ 施均匀正场 $h_R=R^{-5/6}$，其余为零。若一条真实连通源分量进入 $RB_0$，从外向内的最近邻路径在 $RB_1$ 内至少有 $cR$ 个不同顶点，且这些点均与 $RB_2$ 外部相距 $c'R$。有

$$
    \sup_{K\cap RB_0\ne\varnothing} T_K(h_R{\bf1}_{RB_2})
                      \longrightarrow0 .                                  \tag{3}
$$

这是对每份可能记录的一致上界。证明中，任取 $s=s_R\downarrow0$ 满足 $sR^{5/2}\to\infty$。对距球边界至少 $c'R$ 的所有 $x$，真实局部场满足

$$
   \inf_x m_{s{\bf1}_{RB_2}}(x)/s^{1/5}\longrightarrow\infty .           \tag{4}
$$

先固定任意 $L>1$，取一个非负、非零、至多为一的光滑小块，格半宽 $\ell=\lfloor Ls^{-2/5}\rfloor=o(R)$。在该块施强度 $s$，其 $R^{-5/2}$ Coulomb 规范在此处用 $\ell^{-5/2}$ 替代。有限强度 $\ell^{5/2}s\le L^{5/2}$ 的 GFF 倾斜使块内加权平均磁化至少 $c s\ell^2$；常数 $c$ 独立于先固定的 $L$。这个平均是物理自旋的正加权平均，故至少一个块内点达到这一数值。平移整块使该点位于指定 $x$，所有场仍被 $s{\bf1}_{RB_2}$ 上盖。GKS 后先令 $R\to\infty$ 再令 $L\to\infty$，即得 (4)。取 $s=h_R/2$，(2) 给穿球记录的压强代价至少为 $c R h_R^{6/5}$ 乘一个趋于无穷的因子。由于 $R h_R^{6/5}=1$，得到 (3)。也可对 $h_R=R^{-5/6}/j$ 的各个固定 $j$ 逐级慢对角，从而选一个 $o(R^{-5/6})$ 的场仍有 (3)。这里球内的场强以格点单位趋零，归一化磁化所见的外场会随 $R$ 增大。[正 Coulomb 分支有限块的 GFF 实倾斜，式 (9)](ghost-crossover-scale.md)

为从总响应中区别低占据的记录，取 $W\ge0$ 为固定光滑包络，在 $\overline B_2$ 上至少为一，令 $L_K=R^{-2}\sum_{z\in K}W(z/R)$。定义

$$
  S_R(\lambda)=E_{Q_0}[e^{-\lambda L_K}(1-T_K(h_R{\bf1}_{RB_2}))].
$$

它可由两次**真实无源电流**试验的剩余两点差读出，再除以 $C_0(A,B)$。两次都依独立时钟，以 $1-\exp[-\lambda W(z/R)/R^2]$ 的概率标记点，清除全部触及标记的无源并图分量。第一次用零场双真空。第二次用所给正场的双真空，同时清除 ghost 的完整分量。各自在剩余域计算零场两点，删去端点的贡献取零。为验证，先固定标记集及所有被清除分量的带色记录，剩余电流的两源配分与双真空配分相除；反向展开真实源分量正好是避开所有时钟的记录。正场的额外因子即 (1)。[逐格独立时钟与余图磁两点](current-occupation-limit.md)

因而对每个固定 $\lambda,\epsilon>0$ 有

$$
 \limsup_R Q_0\{K\cap RB_0\ne\varnothing,\ L_K\le\epsilon\}
            \ \le\ e^{\lambda\epsilon}\limsup_R S_R(\lambda).             \tag{5}
$$

$\Gamma\subset K$，同一上界也适用于真正单色骨架的穿球。零场第一次试验的极限已是 Brownian Green 桥的占据 Laplace 泛函。若能证明 $\lim_{\lambda\to\infty}\limsup_R S_R(\lambda)=0$，则先令 $\epsilon\downarrow0$ 再让 $\lambda$ 增大即可排除这种不可见的穿越。困难集中于第二次试验，所需的是已用时钟清除的外部两点仍能抵抗球内的 $R^{-5/6}$ 场。固定宏观强度的 GFF 倾斜不能传递到这份场。$S_R$ 还可能收到所有物理点均在探测球外的 $K$ 的权，因为删掉这些点也会改变球内磁压强；(5) 只用它作上界。

## 真实共同点的介观质量及格距能量尾

取两张独立增广磁簇 $K_1,K_2$，各自的两磁源窗及中间小立方窗 $U$ 两两分离。稍大的 $U'\Supset\overline U$ 也远离四源。在 $J=|K_1\cap K_2\cap RU|$ 上按共同点计数取 Palm 律，即以 $J/EJ$ 倾斜再均匀取一个真实共同点 $w$。Coulomb 两侧界给 $EJ\asymp R$、$EJ^2\le C R^2$。对 $r\to\infty$、$r=o(R)$，置 $S_i=K_i\cap Q_r(w)$。对每个 $\eta>0$，以 Palm 概率至少 $1-\eta-o(1)$ 同时有

$$
 \begin{split}
 |S_1|,\ |S_2|&\ge c_\eta r^2,\qquad |S_1\cap S_2|\ge c_\eta r,\\
 \frac r{|S_i|^2}
 \sum_{\substack{x,y\in S_i\\ |x-y|_\infty\le u}}G(x-y)
 &\le C_\eta\left(\frac{1+u}{r}\right)^{1/2},
                    \qquad 1\le u\le 2r,\quad i=1,2 .                    \tag{6}
 \end{split}
$$

证明质量下尾时先固定 $w$ 和各端点。在 $w\in K_1\cap K_2$ 的条件下，原格移根把两张总图的律改为两对独立的 $wa,wb$ 和 $wc,wd$ 源，仍读同一无色根分量。先比较两份独立的单根源加真空 $wa+\varnothing,wc+\varnothing$。在离根半径 $l\le r$ 的二幂环，单份的准确一访、两访上界分别给占据均值 $\asymp l^2$、二矩 $O(l^4)$。两份交集的相应量为 $\asymp l$、$O(l^2)$。后一上界从
$G(x-y)^2[G(x-w)+G(y-w)]^2$ 求和得出，因为远源腿在根的 $o(R)$ 邻域内只差固定倍数。对于半径 $l'\ge M l$ 的两环，联合两访除以各自的一访乘积至多 $1+C/M+C r/R$。先访问内点的次序用 $|G(x+e)-G(x)|\le C(1+|x|)^{-2}$ 及 Coulomb 下界给远近腿的相对误差，反向次序多付 $Cl/l'$。两份独立时将两项相乘，误差仍同阶。[一访、两访及切换，附录 A.2](https://arxiv.org/html/1912.07973v4#A1.SS2) · [Coulomb 近远比与加性梯度](native-ray-recurrence.md)

在 $r$ 下放 $k$ 个先固定、彼此半径比至少 $2M$ 的环，分别除以其真实均值，并将 $k$ 项平均。对单份或两份交集，这个平均的均值为一，方差至多 $C/k+C/M+Cr/R$。先取 $k,M$ 足够大。用非负指数测试把这一小下尾传到两真源的完整根簇。具体地，在每个格点按 $1-e^{-\lambda W_z}$ 独立落标，$W_z$ 取上述归一环权。对确定标记集，增加共享根的另一份源只能提高命中概率；两组交集用推论 A.2 的 (A.5)，单组用同一推论证明中的一次换源比较。因此加源后指数期望不增。取固定大 $\lambda$，小方差保证原指数期望足够小。若实际总质量小于 $c_\eta r^2$ 或实际交数小于 $c_\eta r$，上述加权平均亦小，因最小环半径与 $r$ 之比为只依赖 $\eta$ 的固定常数。以三个下尾的并集界得 (6) 首行。[真实两源和单腿的命中次序](macroscopic-root-switch.md) · [推论 A.2，式 (A.5)](https://arxiv.org/html/1912.07973v4#A1.SS1)

为证第二行，以边长 $r$ 的不交格盒 $Q$ 覆盖 $RU$，将其固定倍扩大为 $Q^+$，使 $w\in Q$ 时 $Q_r(w)\subset Q^+ \subset RU'$，只看与 $RU$ 相交的盒。写 $n_Q=|K_1\cap Q|$、$E_Q(u)=\sum_{x,y\in K_1\cap Q^+, |x-y|\le u}G(x-y)$。原未倾斜的两访上盖为 $(C/R)G(x-y)$，在这个窗中一致，扩大盒的覆盖重数有界。于是

$$
 E\sum_Q n_Q^2\le C R^2 r^2,\qquad
 E\sum_Q E_Q(u)\le C R^2(1+u).
$$

若 $E_Q(u)>L r^3[(1+u)/r]^{1/2}$ 就称该盒在 $u$ 处超限。Markov 给超限盒的预期个数至多 $C R^2[(1+u)/r]^{1/2}/(Lr^2)$。将其与 $E\sum n_Q^2$ 用 Cauchy–Schwarz 合并，超限盒所含 $K_1$ 的预期质量至多 $C R^2[(1+u)/r]^{1/4}/\sqrt L$。第二图独立，每点命中率至多 $C/R$，再除以 $EJ\asymp R$ 就是共同点 Palm 概率预算。将 $u=1,2,4,\ldots$ 加到 $O(r)$，几何级数有界；取大 $L$，并交换两张图，得到所有格距同时成立的上界。结合首行的实际质量下界给 (6)。特别是均匀单位体积电荷在原格上就有 $O_\eta(1/r)$ Newton 能量，支撑集的离散 Newton 容量至少 $c_\eta r$。这些是整张源分量在小盒内的顶点，可由盒外的边相连。

实际共同格点集 $I=S_1\cap S_2$ 自身也有容量下界。在上述 Palm 概率意义下，$\operatorname{Cap}^{\rm lat}_1(I)\ge c_\eta r/\log(2+r)$，核为 $(1+|x-y|_\infty)^{-1}$。对于每个固定 $0<s<1$，均匀单位电荷 $\pi_I$ 还满足

$$
 r^s\sum_{|x-y|\le u}\frac{\pi_I(x)\pi_I(y)}{(1+|x-y|)^s}
 \le C_{\eta,s}[(1+u)/r]^{(1-s)/2},\qquad 1\le u\le 2r .                \tag{6a}
$$

确实，令 $n_Q^I$ 为盒中共同点数，独立两图给未经倾斜的二访上界 $C R^{-2}G(x-y)^2$，故 $E\sum_Q(n_Q^I)^2\le C Rr$。所有扩大盒的共同点原始 $s$ 能量之和，在距离 $u$ 内的期望至多 $C_s R(1+u)^{1-s}$，取 $s=1$ 则为 $C R\log(2+u)$。对 $s<1$ 以 $L r^{2-s}[(1+u)/r]^{(1-s)/2}$ 作超限阈值，用同一 Cauchy–Schwarz 并除以 $EJ$，Palm 费用至多 $C_s[(1+u)/r]^{(1-s)/4}/\sqrt L$。逐个二幂求和后用 $|I|\ge c_\eta r$ 得 (6a)。在 $s=1$ 只在 $u=2r$ 取阈值 $L r\log(2+r)$，同样得到所述离散 Newton 容量。此处的对数来自三维共同点二访核与 Newton 核乘积的临界壳和。

## 只在一张实磁簇上施场

冻结 $K_1$ 后，只在 $K_1\cap RU'$ 的格点上施正场 $s_R=R^{-3/4}$，记为 $\mathbf h(K_1)$。令 $C_0(C,D)$ 为第二对原分离磁源在零场的两点。则存在 $\delta>0$ 使

$$
 \mathbb P_{K_1}\left\{
   \frac{C^T_{\mathbf h(K_1)}(C,D)}{C_0(C,D)}\le1-\delta
             \right\}\ \ge\delta                                         \tag{7}
$$

于充分大的 $R$ 成立。取 $r=\lfloor\sqrt R\rfloor$，令 $J_{\rm good}$ 为满足 (6) 的共同点数，使用一次固定的小 $\eta$。Palm 定义给 $EJ_{\rm good}\ge cR$，且 $EJ_{\rm good}^2\le EJ^2\le CR^2$。故以固定正概率至少有 $cR$ 个好共点。在每个这样的 $w$ 面前，$S_1\subset K_1\cap RU'$ 有 $\sum_{z\in S_1}G(w,z)\ge cr$，而 $V_{S_1}=\operatorname{Var}_0(\sum_{z\in S_1}\sigma_z)\le Cr^3$。最后一项也直接由未除 $|S_1|^2$ 的好盒能量界 $E_Q(2r)\le C r^3$ 给出；可在好点定义中保留这一证明已经支付的上界。

在 $s_R/2\le s\le s_R$，先只在 $S_1$ 施强度 $s$。以零场展开分子，每个奇阶场项连同 $\sigma_w$ 是偶数个自旋的期望，GKS 保证其非负，故 $E_0[\sigma_w e^{s\sum_{S_1}\sigma_z}]\ge s\sum_{S_1}G(w,z)$。分母由 GHS 上盖为 $\exp(s^2 V_{S_1}/2)\le C$。扩大到 $K_1\cap RU'$ 后，该点磁化仍至少 $c s r$。在 (2) 取 $K=K_2$，对 $cR$ 个好共点积分得

$$
    D_{K_2}(\mathbf h(K_1))\ge c R\,s_R^2 r\ge c'>0 .
$$

此事件在两图乘积律下有固定正概率。(1) 先给对红图平均的相对截断二点损失以正常数下界，该损失在 $[0,1]$，遂得 (7)。这份非零读数需要对第一图实际抽样后再选场的位置，施场点数有限。它证明的是两条**独立增广磁腿**在真实格距的共同质量可被一枚趋零的正场读出。要从它排除不可见的单色绕行，仍须支付式 (5) 的屏蔽差，或证明同样的介观占据与电荷能量出现于必须贯穿两端的原生路径。[割点电荷与原路径所需的进一步传递](brownian-magnetic-cutpoint.md)
