# 暖磁易感率减半时，一枚普通磁根的远处磁功

取三维最近邻 Ising 的 $\beta<c=\beta_c$，记 $\chi=\sum_yG_\beta(0,y)$、$a=\lceil\xi_{\rm ax}(\beta)\rceil$、$B=\sum_yG_\beta(0,y)^2$。定义 $h_\chi>0$ 为匀场截断易感率首次降至 $\chi/2$ 的实际场强。正场解析性、GHS、零场无序性和大场极限保证存在。按 $G_\beta(0,y)/\chi$ 抽远端 $Y$，在 $0Y$ 电流加一份独立真空中读原点的完整有源分量 $K$，两端相同照常取双真空原点分量。这是无外场原图的取样。对非负场向量 $f$，$\Phi_K(f)$ 是同温全格和删去 $K$ 的自由余图之间的对数磁压增量之差。写 $N_r(K)=\{z:\operatorname{dist}_\infty(z,K)\le r\}$。

假定原临界场全部子列高斯。固定 $0<\epsilon<1$，取 $r=\lfloor a^{1-\epsilon}\rfloor$、$L=\lceil C a\log(2+B)\rceil$，其中 $C$ 为充分大的固定数。实场只开在有限集合 $D_K=Q_L\setminus N_r(K)$，则所有 $\beta\uparrow c$ 都有
$$
 E\!\left[{\bf1}_{\{r<|Y|_\infty\le L\}}
       \big(1-e^{-2\Phi_K(h_\chi{\bf1}_{D_K})}\big)\right]
           =\tfrac12+o(1).                                           \tag{1}
$$
两次测量均使用同一份 $K$ 选出的施场地址。若只在 $\Phi_K$ 的正权热积分中保留两枚场端互距也超过 $r$ 的项，(1) 仍成立。于是四枚真实磁端 $0,Y,z,w$ 可以同时相隔 $a^{1-\epsilon}$，全在 $Q_L$，且两枚场端还离整根这么远。在 $q_c(n)\asymp n^{-3/2}(\log n)^\alpha$、$\alpha>0$ 的支上，亦可取 $r=\lfloor a/(\log a)^{10(1+\alpha)}\rfloor$，同时 $L=O(a\log\log a)$。保住的是在实际暖场强所测的半数损失；这个场的临界方差规范仍可发散。[暖半值场与原四窗 (1)–(3)](warm-magnetic-field-scale.md)

## 从完整均匀场撤去近场与远尾

零场删根公式给
$$
 \frac{\chi_{\beta,h}}{\chi}=E e^{-2\Phi_K(h{\bf1})},
 \qquad \Pr(x\in K)=G_\beta(0,x),\qquad E|K|=\chi .                 \tag{2}
$$
第二式是对一访换源的远端按普通磁权求和。特别把所有被删站本身的均匀场也撤掉，只损至多 $2h^2\chi^2$ 的保留率：逐站场导数是两图的磁化差，非负且至多 $m_\beta(h)\le h\chi$。更一般，在给定 $K$ 时撤去地带 $N_r(K)$，对数磁功至多损 $h^2\chi |N_r(K)|$。这个费用可以在任何不超过 $h$ 的非负背景中使用。[原磁图与余图的逐根磁功](film-surface-field.md) · [一访与普通磁端抽样](../../critical-3d-ising-lorentzian/work/ghost-crossover-scale.md#自由端点的加权共同访问)

对远处另有一侧估计。以 $\Delta_K G$ 表完整和删域零场两点之差，缺点处作零延拓。对 $0\le f\le h$，
$$
 0\le \partial_{f_z}\Phi_K(f)\le h\sum_w \Delta_KG(z,w),
 \qquad
 \Delta_KG(z,w)\le\sum_{x\in K}G_\beta(z,x)G_\beta(x,w).            \tag{3}
$$
对 $z\notin K$，在隔开 $K$ 的图恢复其出边，用逐键热响应的两根表示。将第一根在实场中的指数保留率上盖为一，第二根的磁化由 $h$ 乘其余图的零场行和上盖；所得正权恰是恢复同一批键的零场两点热导。$z\in K$ 直接用全格磁行和。右式是在先前删域中每次只删一站的协方差分解；条件于该站的两种号时，条件连通磁腿不超过删站图的自由磁腿。[任意正场上盖零场热导](field-current-sampling.md#任意正场下全部带标分量的命中只用一枚普通本色根定价) · [单站的方差损 (5)](warm-field-magnetic-mass.md)

由 (2)–(3)，从匀场中撤去 $Q_L$ 以外的一切场，平均磁功差至多为
$$
 h^2\chi\sum_{z\notin Q_L}(G_\beta*G_\beta)(z)
          \le C_1 h^2\chi^3 e^{-c_1 L/a}.                            \tag{4}
$$
最后用两枚独立 $G_\beta/\chi$ 端点中至少一枚走出 $Q_{L/2}$。轴向正转移与 MMS 给这种普通端点统一指数尾，先在 $a$ 处用内球质量支付裸腿振幅。GHS 给 $h_\chi\le H_{1/2}(\beta)$，其中后者使磁化割线减半。Aizenman–Fernández 的真实场不等式已给 $H_{1/2}^2\chi^3\le C B^3$，所以 (4) 随所选 $L$ 趋零。三维的 $B\to\infty$ 来自原临界平方泡发散和温度单调性。[零场泡与真实半值实场 (1)](../../critical-3d-ising-lorentzian/work/ghost-crossover-scale.md) · [普通端点的实际磁长度 (1)](../../critical-3d-ising-free-tangent/work/near-critical-length-amplitude.md)

## 普通暖根的邻域体积

仅用连通性已有 $|N_r(K)|\le C(r^3+r^2|K|)$，由一条遍历生成树的格路每隔 $r$ 步盖一盒即可。在剩余的临界两点 $q_c(s)=s^{-3/2+o(1)}$ 上，可进一步取得
$$
 E|N_r(K)|\le C_N r^3\,[1+\chi/k_0(r)+\chi r^{-N}],\qquad
               k_0(r)\ge r^{3/2-o(1)} .                              \tag{5}
$$
这个估计对所有充分近临界的无序温度、任何大 $r$ 同时成立；所选 $k_0$ 只需临界两点和固定的 $N$。为证，在 $x+Q_r$ 将原温度局部减到 $\beta e^{-v}$，两份电流一同改变，外部仍为 $\beta$。若 $x\in K$ 且该盒中根站少于 $k$，原未归一磁权至多是局部降温后同一报告的 $e^{Cvk}$ 倍。逐键的正奇、正偶、零状态给这个界，删根后外域的归一因子在减键时只增加。对后者去掉薄根要求，一访后得到 $G_{\rm mix}(0,x)G_{\rm mix}(x,y)$。对 $y$ 求和，第二腿的总量由 $\chi$ 支付，正好约去原取端分母。

在 $|x|_\infty>2r$ 的第一腿，从 $x$ 起在冷盒内迭代同一枚真实 Simon–Lieb 见证，半宽 $L_v$ 取 $\beta_c e^{-v}$ 的锐长度；实际局部温度更低。做 $\lfloor c_2 r/(1+L_v)\rfloor$ 步后的正位移核与 $x$ 无关，总质量至多 $C e^{-c_3r/(1+L_v)}$。最后一腿回到同温全格。对所有这样的 $x$ 求和只再花一次 $\chi$，所以薄锚的期望数至多是 $C\chi\exp[Cvk-c_3 r/(1+L_v)]$。按原薄根的锐长选择，可使 $vk_0=O(1)$、此指数因子至多 $C_N r^{-N}$。将空间分成边长 $r$ 的格胞，原点附近只需固定数目。每枚走到的其它胞如有一个厚锚，其固定倍扩大盒至少收 $k_0$ 个实际根站，各扩大盒重叠有界；其余被访胞各需一枚薄锚。这给 (5)。在正对数幂支同一选择给 $k_0(r)\ge c_N r^{3/2}(\log r)^{-3\alpha-5/2}$。[原两温薄根估计及锐长度选择 (1)–(2)、(5)](magnetic-root-encounter.md)

原长度比较和 $u_s=s^{3/2+o(1)}$ 给 $\chi=a^{3/2+o(1)}$，$B\le C B_a=a^{o(1)}$。例如按 $u_S\asymp\chi$ 选 $S$，历史横层量为 $S^{o(1)}$，长度的上下两界给 $a=S^{1+o(1)}$。从而 $h_\chi^2\chi\,E|N_r(K)|\le (C B^3/\chi^2) E|N_r(K)|=o(1)$ 于 $r=a^{1-\epsilon}$。$\Pr(|Y|\le r)\le u_r/\chi=o(1)$，远端 $|Y|>L$ 的概率亦趋零。将 (2) 在 $h=h_\chi$ 的确切半值分别扣去这些费用和 (4)，即得 (1)。在正对数幂支，同一长度比较给 $\chi\gtrsim a^{3/2}(\log a)^{-\alpha/2}$ 及 $B\lesssim(\log a)^{2\alpha+1}$；代入 (5) 的显式 $k_0$ 即得所述多对数半径。[均匀温度的两向长度界 (1)–(3)](../../critical-3d-ising-free-tangent/work/near-critical-length-amplitude.md)

## 两枚留下的场端也可分开

固定 $K$，在 $D_K$ 施相同磁场。将图从隔离 $K$ 恢复到全格，逐键积分，分别展两次磁场导数，所得 $\Phi_K$ 对两个真实场端 $(z,w)$ 有非负贡献。其每对上盖是 $h_\chi^2\Delta_KG(z,w)/2$，两端次序若分开标记则合计同一对称式。这来自两枚有源根的指数保留率都不超过一；此处场端全在 $K$ 外，隔离、删除 $K$ 的磁功相同。[两实磁端的正权展开 (1)–(3)](collective-wall-pin.md)

用 (3)，对 $|z-w|_\infty\le r$ 的部分在期望中至多为
$$
 C h_\chi^2 E|K|\, r^3 B \ \le\ C r^3 B^4/\chi^2=o(1).              \tag{6}
$$
确实每个固定位移的两腿内积至多为 $B$，共有 $O(r^3)$ 个位移。上列两种 $r$ 均可用。去掉这批正项引起 $1-e^{-2\Phi_K}$ 的期望改动至多为其两倍，故 (1) 仍是实际的半数。这个四端读数已经在每个真实暖温度的普通根及其真实删域之间建立。将它送至固定宏观窗的临界四点还要支付场剂量和各端所在尺度；独立估到 $h_\chi\sqrt{a^3u_a}=O(1)$ 的一列即可闭合。

## 在绝大多数原磁根上保住发散的远端磁功

还可要求余磁易感率精确为 $\theta\chi$。令 $h_\theta$ 为到达该值的最小正场。取 $r=a^{1-\epsilon}$ 时，可选 $\theta=a^{-\iota}$，其中 $0<\iota<3\epsilon/8$；以下长度均取整。这时取 $L=C a\log(2+B+\theta^{-1})$。在 $r<|Y|_\infty\le L$ 的报告上，令 $P_K^{\rm sep}$ 为 (1) 的实际远域磁功只留 $|z-w|_\infty>r$ 的正项，剂量改为 $h_\theta$；其余报告置零。则
$$
 E e^{-2P_K^{\rm sep}}=(1+o(1))\theta,\qquad
 \Pr\!\left(P_K^{\rm sep}\le t\log(1/\theta)\right)
             \le(1+o(1))\theta^{\,1-2t}\quad(0<t<1/2).               \tag{7}
$$
对数磁功的增长现在发生在概率趋于一的**普通零场两源根**上；四个磁端依然两两分开。此式容许测试原根的一项低尾。例如只要在所选 $\epsilon,\iota,t$ 下，某温列上该低尾至少为 $a^{-o(1)}$，即可排除全高斯。

在 $0<h\le h_\theta$，GHS 给 $m_\beta(h)/h\ge\chi_{\beta,h}\ge\theta\chi$。于是 $\tanh(h)B/m_\beta(h)\le B/(\theta\chi)=o(1)$。Aizenman–Fernández 的实微分不等式在整段给 $-\partial_h\chi_{\beta,h}\ge c_2 h\chi_{\beta,h}^4/B^3$，在端点前积分 $\partial_h(\chi_{\beta,h}^{-3})$ 得
$$
                        h_\theta^2\chi^3\le C B^3\theta^{-3}.         \tag{8}
$$
其余所需小场条件亦一致，因为 $h_\theta\le1/(\theta\chi)\to0$。这里不要求把两个固定分位的场强用常数倍相互比较。[实微分不等式的适用条件及同一积分](../../critical-3d-ising-lorentzian/work/ghost-crossover-scale.md#实场响应的两侧)

将 (8) 代 (4)–(6)。撤去根邻域的平均费用至多 $a^{3\iota-3\epsilon/2+o(1)}=o(\theta)$；两场端过近的费用至多 $a^{3\iota-3\epsilon+o(1)}=o(\theta)$。外尾由 $CB^3\theta^{-3}e^{-c_1 L/a}$ 支付，$C$ 可预先取大。$|Y|_\infty\le r$ 的概率至多 $a^{-3\epsilon/2+o(1)}$，普通远尾也小于 $o(\theta)$。因此把 (2) 的真值 $\theta$ 改为所留指数期望时，总误差是相对小量。Markov 不等式给 (7) 第二项。

在正对数幂支，对任一固定 $k>0$ 亦可改取 $\theta=(\log a)^{-k}$、$r=a/(\log a)^{10(1+\alpha+k)}$，$L=O(a\log\log a)$。由 (5) 的显式 $k_0$ 和 $\chi\gtrsim a^{3/2}(\log a)^{-\alpha/2}$，近域平均费用至多常数乘
$$
 \theta^{-3}\left[(r/a)^3(\log a)^{7\alpha+3}
           +(r/a)^{3/2}(\log a)^{(19\alpha+11)/2}\right]=o(\theta).
$$
(6) 至多 $C\theta^{-3}(r/a)^3(\log a)^{9\alpha+4}$；近端和外尾也同前小于 $\theta$，所以 (7) 保持。这一取法迫出的是近宏观实端上的 $\log\log a$ 级磁功。它给共同选取远端或控制删一枚原根的费用留下空间；其归一化所用的实际场仍是 $h_\theta$。
