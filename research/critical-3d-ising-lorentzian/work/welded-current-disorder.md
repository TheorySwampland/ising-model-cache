# 成对焊图中的原磁桥与真实规范曲面

沿用[无色跳数后的三张带号图](jump-pair-gauge-surface.md)，$L$ 是前两份真实细链均未跳的原键集，$D$ 是后两份的对应焊图。给定两份原端自旋，$L$ 在两个自旋都沿键不变时以 $\kappa=1-e^{-4\beta}$ 独立打开。记 $A=\sigma^1\sigma^2$、$B=\sigma^3\sigma^4$，可见资料为 $\mathcal O=(P=AB,N)$。下述嵌入对原焊图成立，保留同一记录上的 $\mathcal O$。

## 从一张已焊住两磁端的图取出真实双电流

先在有限自由图 $H$ 固定磁端 $i,j$，写 $\mathcal E_{ij}=\{i\leftrightarrow j\text{ 于 }L\}$。有 $P(\mathcal E_{ij})=G(i,j)$，因为给定 $A,L$ 后第一份原自旋的焊图分量号独立公平。在 $\mathcal E_{ij}$ 上作下面的抽样。

* 在 $L$ 内均匀选择 $\partial F=\{i\}\triangle\{j\}$ 的格边子集 $F$。
* 保留 $F$ 全部边，每条 $L\setminus F$ 的边另独立以 $\tanh\beta$ 保留，得到 $K$。

则在 $\mathcal E_{ij}$ 的普通条件律下，$(F,K,A)$ 恰是原来一份 $ij$ 源整数电流与一份独立真空电流的总奇边、完整正支持及其公平分量号。特别，其真正带源分量包含在同一份原焊图的 $ij$ 分量中。$i=j$ 时不加接通条件，所得是双真空。不同边耦合只需分别使用各边自身的保留率。

为证，记 $a_e=A_u A_v$、$E_+(A)=\{e:a_e=+1\}$、$v=e^{4\beta}-1$。[未给跳数时的单对原焊权](jump-pair-gauge-surface.md#三张带号图及其原边解释)给
$$
 P(A,L)\ \propto\ e^{-\beta\sum_e a_e}v^{|L|}2^{c(L)}
                       \mathbf1_{L\subset E_+(A)} .                  \tag{1}
$$
可行 $F$ 总数为 $2^{|L|-|V(H)|+c(L)}$，所以条件选 $F$ 的权恰消去 $2^{c(L)}$。于是给定 $F,A$ 时，$L\setminus F$ 在 $E_+(A)\setminus F$ 上独立以 $v/(2+v)=\tanh(2\beta)$ 打开。积掉 $L$ 还给
$$
 P(A,F\mid\mathcal E_{ij})\ \propto\
   \mathbf1_{\partial F=ij,\;F\subset E_+(A)}
       [\tanh(2\beta)]^{|F|}[\cosh(2\beta)]^{|E_+(A)|}.              \tag{2}
$$
真实两电流中，固定总重数 $m_e$，给单位边分别编号。将标号总图分成两色、令第二色无源的办法数为 $2^{\sum_e m_e-|V(H)|+c(K)}$。由此固定总奇边 $F$、正支持 $K$ 的权正比于
$$
 \mathbf1_{\partial F=ij,\ F\subset K}
       [\sinh(2\beta)]^{|F|}[\cosh(2\beta)-1]^{|K\setminus F|}2^{c(K)} .
$$
再给 $K$ 分量独立公平号，求和 $K$ 恰为 (2)。反向给定 $F,A$，完整并图应以 $1-\operatorname{sech}(2\beta)$ 在 $E_+(A)\setminus F$ 补边；这就是 $\tanh(2\beta)\tanh\beta$。证明也说明给定 $F$ 时，$A$ 的精确律是缩去 $F$ 后耦合 $\frac12\log\cosh(2\beta)$ 的普通铁磁自旋。[总奇边上的正耦合](shared-parity-susceptibility.md)

在 $L,D$ 各自焊通两枚磁端的条件下，两边仍独立，可以分别抽取这些真磁桥。对于严格平方可积记录上真正分离的四枚软磁盘，端点依各自二点偏置，$h$ 为长腿高度，$W$ 是远离端点的一个预定未来体窗，$V_R=|RW\cap\mathbb Z^3|\asymp R^3$。由两份原磁桥的真实共同格点估计，
$$
 P\bigl(|K_{ij}^{\rm src}\cap K_{kl}^{\rm src}\cap RW|\ge cV_Rh^2
            \mid\mathcal E_{ij}^{L},\mathcal E_{kl}^{D}\bigr)\ge c . \tag{3}
$$
这里两枚 $K^{\rm src}$ 都真实嵌在同一次跳数试验的相应焊源分量之内。它们的共同点 $z$ 上有精确的 $A_j B_l=P_z$。以前有正概率的格点交会因而穿过了这次更细的合法报告，且所有根给出同一个可见乘积号。[两访、真实共同格点及源符号](parity-history-bridge-posterior.md#严格平方可积尺度上已有可判路径的正质量)

## 成对无色规范曲面的可见似然

给各原边一个符号 $\tau_e=\pm1$，可取一张指定对偶曲面所穿的键为负。将第 1、2 份原图的耦合换成 $\beta\tau_e$，第 3、4 份保持 $\beta$；记单份带号原 Ising 配分为 $Z_\tau$，原正配分为 $Z$。在每条受扭细链上可只将一个细键于这两份内取负，以维持原端有效耦合的所需符号。将细键之后的这两份自旋一起换号不改变链上任何可见 $P$。故在同一 $\mathcal O$ 记录中，正跳核只将 (1) 的 $x_ux_v$ 通道乘 $\tau_e$，零跳时改作 $x_u=\tau_e x_v$；此处 (1) 的核指[单边四副本展开](jump-pair-gauge-surface.md)。这个带号试验只用于比较原正图的观测分布。

记 $\Phi_\tau(L)=1$ 当且仅当 $\prod_{e\in\gamma}\tau_e=+1$ 对 $L$ 的所有圈成立。对[三图正后验](jump-pair-gauge-surface.md#三张带号图及其原边解释)，扭曲只在 $L$ 上改变 $x$ 的等号。所需磁字仍有 $2^{c(L)}$ 个解恰在 $\Phi_\tau=1$ 时成立，否则没有解。故相应的**未归一**记录配分比是
$$
     R_\tau(\mathcal O)=P(\Phi_\tau(L)=1\mid\mathcal O)\in[0,1],
 \qquad E R_\tau=(Z_\tau/Z)^2,\qquad
 \frac{dP^\tau_{\mathcal O}}{dP_{\mathcal O}}
           =\frac{R_\tau(\mathcal O)}{(Z_\tau/Z)^2}.                 \tag{4}
$$
这里两种记录均共用原 $P$ 跳数的基准系数，$P^\tau$ 是归一化带号试验。任一带号试验出现的记录在原试验也有正概率，因为原图只须保持零焊内同号与其余键的已知宇称。若 $\tau$ 在 $\partial V$ 上作一次顶点换规，同一 $R_\tau(\mathcal O)$ 逐记录保持。因此 (4) 分辨的是规范曲面的边界及所选全局同调扇区。

若 $\Phi_\tau(L)=1$ 且 $i,j$ 在 $L$ 同簇，则任一 $L$ 内 $i$ 至 $j$ 路的边号积相同，记为 $\tau_L(i,j)$。给带号试验的第一副本插入两枚原端磁源，得到直接的电磁关系
$$
 E\big[\Phi_\tau(L)\mathbf1_{\mathcal E_{ij}}\tau_L(i,j)\big]
            =(Z_\tau/Z)^2\,\langle\sigma_i\sigma_j\rangle_\tau .    \tag{5}
$$
更细地，在固定记录下以 $\Phi_\tau(L)\tau_L(i,j)$ 乘入[四个原磁端的路径判号式 (5)](jump-pair-gauge-surface.md#三张带号图及其原边解释)，便是带号四源的未归一条件分子相对普通观测配分的比。移动曲面穿过两份被扭副本的奇数枚源时，磁分子随之改号，(4) 的记录边际严格保持。

若曲面在 $m$ 个彼此不邻接的单位方格上有负通量，则无偏原跳数观察与带号试验的总变差至少 $1-Ce^{-c_\beta m}$。普通四份自旋上，每个指定方格的四个站均取规定四字具有只依 $\beta$ 的正概率下界，即使给定该方格外全部原自旋。四根方格键再全为零跳也有统一正概率。可先给互不邻接的全部方格的共同外部，再用其内部及不同细链的条件独立性。因此除去概率至多 $Ce^{-c_\beta m}$ 的普通记录，至少出现一枚零跳负通量圈。该圈必属于 $L$，(4) 使 $R_\tau$ 严格为零。这也给 $(Z_\tau/Z)^2\le Ce^{-c_\beta m}$；对没有边界的纯换规，(4) 则逐记录等于一。

(3) 给普通试验内真实焊源的正份额，(4)–(5) 给对偶曲面和原磁端的精确相对权。仍需在未指定规范扭曲、只给原 $\mathcal O$ 的情况下，证明相容焊源选择出的路径号有尺度无关的净偏置。

## 普通无色跳数记录仍需同时容纳两种源路径号

用 $f_1,f_2,f_3,f_4$ 的乘积权在一份两焊图试验中选端 $i,j,k,l$，再要求 $\mathcal E^L_{ij},\mathcal E^D_{kl}$，以 $W_0=G(M_1,M_2)G(M_3,M_4)$ 归一，记正概率为 $\widehat P$。在[实际带号图 $J$](jump-pair-gauge-surface.md#三张带号图及其原边解释)中写 $E=\{j\leftrightarrow l\text{ 于 }J\}$、$H=A_j B_l$。由该图的磁源判号，给定键型而 $E$ 未发生时 $H$ 的均值为零，发生时它等于一个确定的带号路径读数。故
$$
 m_X(d\mathcal O)=E[X\mathbf1_{\mathcal O\in d\mathcal O}]
       =W_0\widehat E[H\mathbf1_E\mathbf1_{\mathcal O\in d\mathcal O}],
 \qquad \|m_X\|_1\le U=-\kappa_4(M_1,M_2,M_3,M_4)/2 .             \tag{6}
$$
令 $F$ 为 (3) 中经真实电流筛选后仍有 $cV_R h^2$ 个共同根的事件，它包含于 $E$ 且 $\widehat P(F)\ge c$。其可见记录的密度能在普通四自旋试验上控制。具体取
$$
 Y_{12}(L)=\sum_{i,j} f_1(i)f_2(j)\mathbf1_{\mathcal E^L_{ij}}
        =E[M_1^{(1)}M_2^{(1)}\mid A,L]
$$
及右对相同的 $Y_{34}(D)$。普通样本中 $L,D$ 独立，条件 Jensen 和原磁盘四矩给 $\|Y_{12}Y_{34}\|_2\le C$。因此
$$
   \frac{d(W_0\widehat P_{\mathcal O})}{dP_{\mathcal O}}
       =E[Y_{12}(L)Y_{34}(D)\mid\mathcal O]
       \quad\text{在 }L^2(P_{\mathcal O})\text{ 中一致有界}.        \tag{7}
$$

写 $L_F,L_E,L_0$ 分别为把 $\widehat P$ 限制到 $F,E$ 或不限制后在 (7) 中得到的密度。由 $0\le L_F\le L_E\le L_0$、$\int L_F\,dP_{\mathcal O}\ge c$ 及 (7)，存在普通原记录概率至少 $c_1$ 的资料使 $L_F\ge c_1$ 且 $L_0\le C_1$。在这些 $\mathcal O$ 上，后验中真实富共根事件的概率至少 $c_1/C_1$。若 $U\to0$，(6) 还给
$$
 \int L_E\big|\widehat E[H\mid\mathcal O,E]\big|
                      \,dP_{\mathcal O}\le U .
$$
因而在前述普通记录中，去掉普通概率趋零的一部分，可令接通后 $H=\pm1$ 的两种条件概率都在 $[1/4,3/4]$。任选富共根事件里较常见的号 $\zeta(\mathcal O)$，完整合法记录于是以固定正的后验概率同时允许两类实际磁试验：一类在至少 $cV_Rh^2$ 个真正磁桥共同点上都有 $P_z=\zeta(\mathcal O)$，另一类在 $J$ 上传回相反的源符号。这里包括全部原键无色跳数，前一类的共同点来自完整源加真空整数电流。要得到普通磁化的非高斯性，仍须打破 (6) 在这些合法记录上的符号抵消。

## 扭曲换到另一对原副本后的准确质量

固定同一可见 $\mathcal O$，在[三图的边型展开](jump-pair-gauge-surface.md#三张带号图及其原边解释)中，暂用不带圈相容指标的正权 $\mathfrak w$，即每项仍乘 $2^{c(L)+c(D)+c(J)}$。令 $\zeta$ 是该项的 $J$ 固有边号，$\Phi_\eta(K)$ 表明 $\eta$ 对 $K$ 的每个圈平坦。以下等式是未归一图质量。原图为 $\mathfrak w$ 限制到 $\Phi_\zeta(J)=1$。对任意规范边界 $\tau$，有
$$
 \int \Phi_\zeta(J)\Phi_\tau(L)\,d\mathfrak w
             =\int \Phi_{\zeta\tau}(J)\,d\mathfrak w .              \tag{8}
$$

实际扭第 1、2 副本给左侧，见 (4)。改扭第 2、4 副本，在正跳核中相当于 $a_e$ 改为 $\tau_e a_e$，$x,y$ 不变。零焊也只将 $A$ 的沿边等式乘 $\tau_e$。因而三个图的标量系数不变，右侧的唯一相容条件是 $\zeta\tau$ 对 $J$ 平坦。交换原副本 1 和 4 保持整个 $\mathcal O$、普通耦合和配分，恰把前一带号试验变成后一试验。由此逐记录证明 (8)。

在 $\Phi_\zeta(J)=1$ 里有 $\Phi_{\zeta\tau}(J)=\Phi_\tau(J)$。又 $L\subset J$，故 (8) 等价于
$$
 \int (1-\Phi_\zeta(J))\Phi_{\zeta\tau}(J)\,d\mathfrak w
 =\int\Phi_\zeta(J)\Phi_\tau(L)(1-\Phi_\tau(J))\,d\mathfrak w .    \tag{9}
$$
这给改变规范边界后新获相容的图一个普通物理试验中的准确质量。若仅在某根指定键 $e$ 上取 $\tau_e=-1$，右侧就是原相容图中 $e$ 属于 $J$ 的某圈、同时不属于 $L$ 任何圈的未归一质量。

(8) 两边同时乘指标 $\mathbf1_{u\leftrightarrow v\ {\rm 于}\ D}$ 仍相等，因为它是未被交换、未被扭曲的第 3 副本的两端磁源。对第 1 副本的两个实际磁端，则有
$$
 \int\Phi_\zeta(J)\Phi_\tau(L)
       \mathbf1_{u\leftrightarrow v\,{\rm 于}\,L}\tau_L(u,v)\,d\mathfrak w
 =\int\Phi_{\zeta\tau}(J)
       \mathbf1_{u\leftrightarrow v\,{\rm 于}\,D}\tau_D(u,v)\,d\mathfrak w .
                                                                        \tag{10}
$$
右侧交换后插入第 4 副本的 $P_uP_v A_u A_v y_u y_v$。$y$ 要求右焊接通，在该条右焊路上 $A_u A_v=P_uP_v\tau_D(u,v)$，外端 $P$ 恰好消去。(10) 因而使用源路自己的规范符号。
