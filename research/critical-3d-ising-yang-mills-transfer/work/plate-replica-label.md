# 第三份普通副本能在板内辨认硬约束的层号

取最近邻零场铁磁有限自由图，物理耦合 $\beta>0$。方板 $B$ 边长与 $R$ 可比，另一块板 $A$ 与它不交。以 $\mathcal S$ 表示 $\sigma$ 在两板各自常号，$\tau_1,\tau_2$ 普通自由；以 $\mathcal D$ 表示 $\sigma$ 只在 $A$ 常号，$\tau_1$ 只在 $B$ 常号，$\tau_2$ 仍普通自由。各层本来独立，板号不先固定。记录 $q_i=\sigma\tau_i$，记两种记录律为 $Q_{\mathcal S},Q_{\mathcal D}$。两份施约束前的事件概率之比 $P(\mathcal S)/P(\mathcal D)=e^{J_{\rm even}}$。[原双板的偶相互作用](boundary-field-saturation.md#偶扰动要支付哪两条磁腿)

## 只看一张板的检验

对 $B$ 内一根原键 $e=xy$，写 $q_i(e)=q_i(x)q_i(y)$。从所见两份相对符号直接计算
$$
        D=\{e\subset B:q_1(e)=-1\},\qquad T=\sum_{e\in D}q_2(e).
$$
$T>0$ 判为 $\mathcal S$，否则判为 $\mathcal D$。两种错误率各自至多 $e^{-c_\beta R^2}$。事实上，$\mathcal S$ 中 $D$ 是普通 $\tau_1$ 的反号键，且 $T=\sum_D\tau_2(e)$；$\mathcal D$ 中 $D$ 是 $\sigma$ 的反号键，且 $T=-\sum_D\tau_2(e)$。两种情况下 $D$ 都与 $\tau_2$ 独立。逐个固定 $D$，
$$
 P_{\tau_2}\!\left(\sum_{e\in D}\tau_2(e)\le0\right)
     \le E e^{-\beta\sum_{e\in D}\tau_2(e)}
     =Z_{H-D}/Z_H\le(\cosh\beta)^{-|D|}.
$$
最后一步将所删各键依次放回，每根至少带来 $\cosh\beta$ 的配分增益。在 $B$ 中取 $cR^2$ 根不共端点的匹配边，保留每边的偶子格端，给定这些端以外的有关层自旋。保留端条件独立，每根出现反号的条件概率至少为 $(1-\tanh(6\beta))/2$；$\mathcal D$ 中 $A$ 的约束不碰这些站。于是 $E(\cosh\beta)^{-|D|}\le e^{-c_\beta R^2}$。此证明不使用两板间距或跨板二点的大小。

令 $W(q)$ 为固定报告后将 $B$ 的硬约束移到 $\tau_1$ 的未归一配分比。各报告都有正概率，且 $W=e^{-J_{\rm even}}dQ_{\mathcal D}/dQ_{\mathcal S}$。设 $E=\{T\le0\}$、$\varepsilon=e^{-c_\beta R^2}$，则
$$
 Q_{\mathcal S}(E)\le\varepsilon,\qquad
 \frac{E_{\mathcal S}[W\mathbf1_E]}{E_{\mathcal S}W}\ge1-\varepsilon,
 \qquad
 \frac{E_{\mathcal S}W^2}{(E_{\mathcal S}W)^2}
                 \ge (1-\varepsilon)^2/\varepsilon .                 \tag{1}
$$
新增的一层普通样本使换板均值几乎全部落在同层律的稀有报告上。假如 $A$ 与 $B$ 分属不相连的两块原图，$J_{\rm even}=0$，同一个检验仍以面积指数精度辨认层号。故此效应可以完全来自 $B$ 本地。只保留 $q_1$ 时，三层换板权的条件期望恰回到原二层的换板权。若要使用额外的 $q_i$ 来检验板间几何，保留它们在板上的完整报告须处理 (1) 的费用。

## 四副本能正向传递什么

取四层，标签为 $G=\mathbb F_2^2$。第零层在两个板内各自硬认同，其余普通。对每站作 Walsh 变换 $a_{x\chi}u_{x\chi}=4^{-1}\sum_{i\in G}(-1)^{\chi\cdot i}\sigma_x^i$，其中 $a\ge0$，$u$ 为非零系数的符号。每站或者只有一个 $a=1$，或者四个 $a$ 都为 $1/2$、四符号的积为 $-1$。物理边能是 $4\beta\sum_\chi a_{x\chi}a_{y\chi}u_{x\chi}u_{y\chi}$。给幅度后，对每模的等号边以 $1-e^{-8\beta a_{x\chi}a_{y\chi}}$ 作 ES 查询。给全部报告，剩余符号等权，受每根开模边、混合站的四符号乘积与原板约束限制。

对 $d\ne0$，取 $\chi\cdot d=1$ 的两个模式，沿各自的开键走，允许在两者共存的站换模。若这个联合图没有 $A$ 到 $B$ 的路，就在其触 $B$ 的部分同时翻这两个模式的有效符号。开边约束保留，混合站总是成对翻号，故乘积约束也保留。在 $A$ 完全不改，在 $B$ 恰好把原标签平移 $d$。此为固定报告上的可逆变换。因此在一层双硬加三层普通的原律，
$$
   P(\text{至少一种非零 }d\text{ 的两模联合图不贯穿})
                          \le 3e^{-J_{\rm even}}.                    \tag{2}
$$
这里还乘入原图中板各层的真实事件概率。对每个 $d$，可逆报告的同层未归一权等于其分层未归一权，后者至多为全部分层权。三种 $d$ 都能通行可以只靠两种不同的模各自贯穿；(2) 不能强制指定的单模贯穿。

普通层本身也能产生满秩的连接。为量出这项背景，取 $m=2^j$ 个真实层并记 $W_{x\chi}=m^{-1/2}\sum_i(-1)^{\chi\cdot i}\sigma_x^i$。能量 $\beta\sum_\chi W_{x\chi}W_{y\chi}$ 有同一逐模开边展开。局部标签平移 $d$ 及整体翻号 $\epsilon$ 在模式 $\chi$ 上的作用为 $(-1)^{\epsilon+\chi\cdot d}$。一枚物理键若所有开模的 $(1,\chi)$ 张满 $\mathbb F_2^{j+1}$，则两端的这种改动必须一致。对每个指定键，满秩概率至少为 $1-Cm e^{-c_\beta m}$，容许至多一层含硬板。给定真实自旋，检验不到固定非零 $(\epsilon,d)$ 的概率为
$$
       \exp\!\left[-2\beta\!\!\sum_{\epsilon+\chi\cdot d=1}
                                           (W_{x\chi}W_{y\chi})_+\right].
$$
当 $d\ne0$ 时，去掉正部的和是 $\frac12\sum_{\{i,i+d\}}(\sigma_x^i-(-1)^\epsilon\sigma_x^{i+d})(\sigma_y^i-(-1)^\epsilon\sigma_y^{i+d})$。普通层对互相独立，每对在这份半权下均值 $G_H(x,y)\ge\tanh\beta$，最多一对涉及硬层，且每对一致有界。用有界和的指数集中再对少于 $2m$ 个向量取并即得。$d=0,\epsilon=1$ 的和是全体原层的近邻积，证明相同。

例如让两板各只含一个原站，则硬约束自动成立，$J_{\rm even}=0$。两站相隔 $R$ 时取 $m\ge C_\beta\log R$，沿其间一条长 $O(R)$ 的确定格路，全部格键以趋一概率已满秩。这种模式连通性可以不含任何板间硬约束信息。要用 (2) 阻止 $J_{\rm even}$ 发散，仍需从实际两板和固定四层估计至少一种两模联合图的失败，或扣掉普通层本来的换模连接。

## 对称有限正场下中面可以承受多少真相对色针

回到两份原格。$\sigma$ 在两张镜像板上各受同一固定正场 $a>0$，$\tau$ 独立取普通零场，$P=P(a,a)$ 为两板的相互作用自由能。取镜像固定格面中一块有限区域 $I$，其上确定针强为 $\lambda_x\ge0$。先抽两层各自的真实无色 FK 图和独立针位，要求每枚针所在的两簇同号。记 $p_{\rm cut}$ 为所有由这些等号传递而被迫同号的站，从两层物理开边并图删除后，板间已经不通的概率。这是[两层相对色针 (9)–(11)](plate-overlap-transmission.md#两层实际簇之间的稀疏同号约束)的原试验。以下对任意有限反射对称宿主成立。

写 $C=(G_{0,H}(x,y))_{x,y\in I}$、$\Lambda=\operatorname{diag}(\lambda_x)$、$D=C^{1/2}\Lambda C^{1/2}$，$\|D\|$ 为算子范数。若 $32\|D\|^2<1$，则
$$
       (1-32\|D\|^2)P
                  \le 4\operatorname{tr}(D^2)+2\log(1/p_{\rm cut}).
                                                                    \tag{3}
$$
只须吸收双板诱导的中面均值。下证配对界、熵界及 (3)。

在一般有限铁磁图上施确定非负场 $h$，记 $m_i=E_h\sigma_i$，$C_{ij}=E_0(\sigma_i\sigma_j)$。任意标签列（允许重复）的原磁矩均由均值 $m$、协方差 $C$ 的高斯向量的相应矩上盖。具体地，上盖是所有单点与配对划分的权重和，单点 $i$ 付 $m_i$，一对 $i,j$ 付 $C_{ij}$。重复标签可先将一对相同站配出，其权为 $C_{ii}=1$，其余划分权非负。对于互异标签 $S$，将 $h_i$ 作连到同一幽灵点 $g$ 的铁磁键。$E_h\sigma_S$ 是该零场增广图的源矩，$\lvert S\rvert$ 为奇数时源集另含 $g$。从一个 $i\in S$ 按固定局部边序抽源奇图的前缀，首次碰到 $g$ 或 $S\setminus\{i\}$ 就停止。

前缀未归一权为经过各键的 $\tanh J$ 之积，乘高温偶图配分比 $z_{\widehat H-E}/z_{\widehat H}$，$E$ 是查过的边。该因子后面是余源在删查键图上的矩，由 GKS 上盖为放回全部键后的相同源矩。到达 $g$ 的所有前缀权之和至多为 $G_{\widehat H}(i,g)=m_i$，因为它们是 $i,g$ 两点骨架中在到达 $g$ 前避开其它磁标签的部分。到达实标签 $j$ 的前缀没有走过幽灵键。去掉所有幽灵键后它仍是原物理图中到 $j$ 的合法前缀，且其权不减：先不计已查幽灵键造成的额外删除，再利用 $\log z$ 对不交物理查键与幽灵键的超模性。后者来自不同键的 GKS 能量协方差，$\prod\cosh J$ 的单键因子在交叉比中抵消。限制原查键顺序给物理图，对应的记录至多是全部 $i,j$ 两点骨架，故费用至多 $C_{ij}$。两种停止分别留下 $S\setminus\{i\}$ 或 $S\setminus\{i,j\}$ 的正场矩，按余标签个数归纳即得。该证明在 $\lvert S\rvert$ 为偶且先碰 $g$ 时也适用，此时余源在 $g$ 新增一个奇端。[原源集的首达前缀分解](../../critical-3d-ising-lorentzian/work/plane-block-cluster-projection.md) · [随机电流骨架，命题 4.6](https://arxiv.org/html/2406.15243v2#S4.SS2)

设 $m=E_{a,a}\sigma|_I$，$m_A=E_{a,0}\sigma|_I$。单板正场在**整中面**相对于原零场的密度记 $\rho$。原模型给定中面自旋后两边条件独立且互为反射，故 $E_0\rho^2=e^P$，并有 $D_{\rm KL}(\rho\,d\mu_0\Vert d\mu_0)\le P$。对确定的 $w\ge0$ 支撑在 $I$，零场 Wick 或 GHS 给 $\log E_0 e^{s w^{\mathsf T}\sigma}\le s^2 w^{\mathsf T}Cw/2$。熵变分及对 $s>0$ 优化给 $(w^{\mathsf T}m_A)^2\le2P w^{\mathsf T}Cw$。两板同时施场时，逐站 GHS 将增加的一侧响应上盖为单放该侧时的响应；镜面各站的两份单侧均值相同，故 $0\le m\le2m_A$。特别取 $w=\Lambda C\Lambda m\ge0$、$v=C^{1/2}\Lambda m$，有
$$
       \|v\|^4=(w^{\mathsf T}m)^2
               \le 8P w^{\mathsf T}Cw
               =8P\|Dv\|^2,\qquad
                   \|v\|^2\le8P\|D\|^2 .                            \tag{4}
$$

按相对色针试验重新着色并忘去针表，所得密度 $L\le e^{\sum_x\lambda_x\sigma_x\tau_x}$。对 $E L^2$ 的指数上盖展开：两层独立，$\tau$ 消去奇次项，所有展开系数非负。对 $\sigma$ 用上面的非中心矩界，对 $\tau$ 用零场配对界。由两份独立高斯向量的积分，得到
$$
 E L^2\le
 \frac{\exp[\,2v^{\mathsf T}(I-4D^2)^{-1}v\,]}
      {\det(I-4D^2)^{1/2}} .
$$
这里先对均值为 $m$ 的高斯层积分，另一层写成 $C^{1/2}$ 乘标准高斯。若 $4\|D\|^2\le1/2$，上式对数至多 $4\operatorname{tr}D^2+4\|v\|^2$。重新着色后，几何割事件必使原来的异号磁路失败；原律失败率为 $e^{-P}$。Cauchy–Schwarz 给 $p_{\rm cut}^2\le E L^2\,e^{-P}$，代入 (4) 便是 (3)。

现在令 $|I|\asymp R^2$、$\operatorname{diam}I=O(R)$，均匀取 $\lambda_x=t/R$，$t>0$ 任意固定。对每个 $p_*>1$ 选 $1<p<\min(p_*,2)$。用原临界 $G(z)\le C_p(1+|z|)^{-p}$ 和二维计数，宿主自由域单调性给
$$
 \operatorname{tr}D^2=\sum_{x,y\in I}\lambda_x\lambda_y C_{xy}^2
          \le C_p t^2,\qquad
 \|D\|\le C_p t R^{1-p}\longrightarrow0 .                           \tag{5}
$$
所以每个充分大尺度都可在一张中面买 $\asymp tR$ 枚真实相对色针。沿同一列原壳增长步，若 $p_{\rm cut}\ge\epsilon>0$，则 $P(a,a)$ 有界，[有限正场到原四点的比较 (7)](plate-overlap-transmission.md#用普通自由簇选择阻隔)给 $d_R$ 的正下界。这个付款不需要预先上盖 $\sigma$ 层的硬壁磁化；尚待估的是这些同号簇在实际物理并图形成割的概率。
