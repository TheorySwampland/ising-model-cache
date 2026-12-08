# 正层间耦合与原生有源簇的占据律

考虑两份相同的三维最近邻高温零场 Ising 模型，同位置自旋间加无量纲铁磁耦合 $v$。记单层二点为 $G(x)=G(0,x)$，磁化率为 $\chi$，双层同层磁化率为 $X_{11}(v)=\sum_bG^{11}_v(0,b)$。以 $H=-u_4\ge0$ 记单层负截断四点，并定义
$$
 L=\sum_{b,k,y} G(k,y)H(0,b,k,y),\quad s=L/\chi^3,\quad
 T=G^{*3}(0),\quad
 J=1+\chi^{-3}\left(\sum_x G(x)^{3/4}\right)^2\sum_xG(x)^{3/2}.
$$
令 $D=\sum_{b,k,y}H(0,b,k,y)$、$\epsilon=\chi^{-1}+s+TD/\chi^5$。以 $G(0,b)/\chi$ 抽端点 $b$，再取源为 $0b,\varnothing$ 的单层双流原点簇，记其体积为 $N$。当 $\epsilon\to0$ 时，$N/\chi$ 依分布趋于均值为一的指数律。式 (15) 同时控制任意有界非负位置剖面对该簇占据的拉普拉斯变换，并保留磁端点。正则对数分支 $G_c(ne_1)\asymp n^{-3/2}(1+\log n)^a$ 上，$g/z^2\to0$ 足以保证该结论。证明分别估计两层实耦合时的源簇删除自由能，以及由有序垂直边连接的水平流分量的总质量。

这里 $0<s\le2$，上界来自 $H(0,b,k,y)\le2G(0,k)G(b,y)$。对任意 $0<u\le1/2$ 定义实耦合响应亏损
$$
 R(u)=\frac1{1-u^2}-\frac{X_{11}(u/\chi)}\chi.
$$
一致于近临界高温态，有
$$
 R(u)\ge c u^2 s\min\!\left\{1,\frac1u\sqrt{\frac{s\chi}{J(1+T)}}\right\}.       \tag{1}
$$
零耦合二阶导数的归一亏损是 $s$。式 (1) 在真实正耦合处保留该亏损的一部分；证明只对两个有标分量上的跨层键加限制，两个分量外的跨层键全部进入配分函数。[零耦合曲率 (13)](thermal-deletion.md) · [双层可和区域的比较 (3)](occupation-law.md)

## 单条跨层键承载的四点

在有限自由盒 $V$ 将双层二点写作矩阵 $\mathcal G_v$，$K$ 交换两个副本。热微分的精确余项是非负矩阵 $S_v$，其中
$$
 \partial_v\mathcal G_v=\mathcal G_vK\mathcal G_v-S_v,\qquad
 (S_v)_{ij}=\sum_kH_v(i,j,k_1,k_2).
$$
$H_v$ 为双层负截断四点。令 $\mathcal U_v=\sum_{n\ge0}v^n\mathcal G_0(K\mathcal G_0)^n$。在 $v\chi<1$ 由逐项比较 $\mathcal U_v\ge\mathcal G_v$，从而 $\partial_v(\mathcal U_v-\mathcal G_v)\ge S_v$。零场负四点随耦合逐项递增，故对 $0<w\le v/2$ 有
$$
 (\mathcal U_v-\mathcal G_v)_{a_1b_1}
 \ge (v/2)\sum_k H_w(a_1,b_1,k_1,k_2).                                  \tag{2}
$$
同一不等式允许 $k$ 或 $b$ 与 $a$ 重合。[零场 Ursell 单调性及其勘误见该处](thermal-deletion.md)

下文将单层有源双流的测度写为未归一化权，除以零源流配分函数的平方。对每个 $a,b,k,y$ 取相互独立的两组双流。在第一层，源分别是 $ab,ky$，要求 $a,b,k,y$ 在同一分量 $C_1$；在第二层，源分别是 $\varnothing,ky$，取 $k$ 所在分量 $C_2$。两层合并后的测度再乘 $2$，记为 $d\mu_{abky}$。换源公式给它的质量为 $G_V(k,y)H_V(a,b,k,y)$。下标中的重复源按对称差处理，分量事件保留每个标号。即使 $k=y$，$C_2$ 也是带标记 $k$ 的分量。

设 $M_V(w)=\langle \exp(w\sum_i\sigma_i^1\sigma_i^2)\rangle_{V,0}^{\otimes2}$。写 $M_{-C_1,-C_2}$ 表示两层分别删去所指分量后，在剩余同位置对上加耦合所得的相同归一化配分函数。则逐端点有
$$
 H_w(a_1,b_1,k_1,k_2)\ge
 w\sum_y\int\left[\frac{M_{-C_1,-C_2}(w)}{M_V(w)}\right]^2d\mu_{abky}.             \tag{3}
$$
在双层四点的流分子中取源 $a_1b_1,k_1k_2$。只计有标分量中恰一条垂直边有正流的情形，要求此边位于 $y$，第二条流在其上的重数为一，第一条为零。去掉该边，额外要求第一层四个标号属于同一分量，第二层的 $k,y$ 相连。去边后的层内源和分量恰如上述；反过来加回该边就满足负截断四点的连接事件。固定两个分量、其上的内部流后，水平出界边全部为空；两条流在余图上均无源，可在余图加回任意垂直流后重新求和。与两独立平面未耦合时相除，余图产生 $M_{-C_1,-C_2}^2$；整图的流归一化再除以 $M_V^2$。每个配置的有标分量只有一个跨层位置 $y$，各项互不重叠。这证明 (3)，包括重复标号的情形。

对所有分量和 $w\chi\le1/2$，有
$$
 0\le\log\frac{M_V(w)}{M_{-C_1,-C_2}(w)}
      \le Cw^2(1+T)(|C_1|+|C_2|).                                      \tag{4}
$$
将两层缺失的站点各自先作为孤立物理自旋补回。对 $C_1\cup C_2$ 中每个位置，即使另一层的该点仍有水平键，积分孤立自旋也只产生 $\cosh w$。逐条恢复两层中与相应 $C_i$ 相接的水平键。对任一水平键，$\partial_{J_e}\log M$ 等于双层中的该边二点减去其 $w=0$ 值。在两层当前水平图不同的情况下，比较式仍以 $\mathcal G_0=\operatorname{diag}(G_1,G_2)$ 为初值。除去零阶后，同层修正遂逐项由 $\sum_{m\ge1}w^{2m}G^{*(2m+1)}$ 上盖。其上确界至多 $w^2T/(1-w^2\chi^2)$，因为全格 $G$ 正定且每行和为 $\chi$。每层恢复的边数至多 $6|C_i|$，每条强度至多 $\beta_c$，即得 (4)。

## 带四点权的分量体积

固定 $a=0$。在任意自由盒用全格 $G,\chi,J$，一致地有
$$
 \sum_{b,k,y}\int (|C_1|+|C_2|)\,d\mu_{abky}\le C\chi^4 J.             \tag{5}
$$
第二层用单点换源 $G_V(k,y)\Pr_{ky,\varnothing}(t\in C_2)=G_V(k,t)G_V(t,y)$。以 $H_V(a,b,k,y)\le2G(a,k)G(b,y)$ 上盖后，四条二点形成一棵树，对 $b,k,y,t$ 的和至多 $2\chi^4$。

第一层记 $F=G_V(a,b)G_V(k,y)\Pr_{ab,ky}(a,b,k,y,t\text{ 全连通})$。对 $p\in\{a,b,k,y\}$，把第一条流的源改成 $p,t$，第二条流的源相应为其余三个标号与 $t$。所有需要换源的点在同一分量，换源引理在此事件上保权。丢去全连接限制后得到
$$
 F\le G_V(p,t)\left\langle\sigma_t\prod_{q\in\{a,b,k,y\}\setminus\{p\}}\sigma_q\right\rangle_V,
$$
其中标号按四个带位置的槽读取，只移去选定的槽。分别取 $p=a,k$，对余下四点用 Wick 上界。乘上第二层的 $G_V(k,y)$ 后，两种上界各有两项为连接树，所有树的总和贡献至多 $4\chi^4$。具体地，$p=a$ 的两棵树除 $at,ky$ 外还含 $bk,ty$ 或 $by,tk$；$p=k$ 的两棵树除 $kt,ky$ 外还含 $ay,bt$ 或 $at,by$。剩下的两项分别为
$$
 A=G(a,t)G(b,t)G(k,y)^2,\qquad B=G(k,t)G(y,t)G(a,b)G(k,y).
$$
两种上界取小后，除上述四棵树外至多再加 $\sqrt{AB}$。固定 $t$，Cauchy–Schwarz 给
$$
 \sum_{k,y}[G(k,t)G(y,t)]^{1/2}G(k,y)^{3/2}
       \le\chi\sum_d G(d)^{3/2}.
$$
其余 $\sum_{b,t}[G(a,t)G(b,t)G(a,b)]^{1/2}$ 由 Young 上盖为 $(\sum_xG(x)^{3/4})^2$。乘回 $d\mu$ 中的常数 $2$，这就得到 (5)。

设 $L_V=\sum_{b,k,y}\int d\mu_{abky}$。以集体测度除以 $L_V$ 归一，对 (3)–(5) 使用 Jensen 不等式，得到
$$
 \sum_{b,k}H_w(a_1,b_1,k_1,k_2)\ge w L_V
       \exp[-Cw^2(1+T)\chi^4J/L_V].                                    \tag{6}
$$
自由盒耗尽时 $L_V\uparrow L$，由单层 GKS、负四点耦合单调和非负求和得到。式 (2) 的同层行和极限为 $\chi/(1-v^2\chi^2)-X_{11}(v)$，因为相应的全格可和卷积级数逐项支配，且每项具有热力学极限。取 $v=u/\chi$ 及 $w=c\chi^{-1}\min\{u,\sqrt{s\chi/[(1+T)J]}\}$，(2)、(6) 即给 (1)。

## 正则对数分支

若 $G_c(ne_1)\asymp n^{-3/2}(1+\log n)^a$，$a\ge0$，写 $r$ 为高温指数相关长度，$u_r=\sum_{Q_r}G_c(0,x)$，$z=\chi/u_r$。取 $\rho^{3/2}(1+\log\rho)^a\asymp\chi$。[三角图估计](occupation-law.md)给 $T/\chi\le C(1+\log r)^{2a}$、$\sum G^{3/2}\le C\chi^{3/2}\rho^{-3/2}$。指数加权磁质量 $\sum_x e^{c|x|/r}G(x)\le C\chi$ 和 Hölder 给 $\sum G^{3/4}\le C\chi^{3/4}r^{3/4}$。因 $\log\rho\asymp\log r$，$z\le C$，有 $J\lesssim 1+(r/\rho)^{3/2}\lesssim1/z$。于是对固定 $0<u\le1/2$，
$$
 R(u)\ge c_u\,s\min\{1,\sqrt{sz}\,(1+\log r)^{-a}\}.                   \tag{7}
$$
凡实际热态满足 $J(1+T)/\chi$ 一致有界，(1) 给 $R(u)\ge c_u s^{3/2}$。在这类温度列上，零耦合曲率的固定亏损会在每个固定 $0<u\le1/2$ 上保留下来。式 (1)–(7) 尚未为 $s$ 在趋临界列上建立常数下界。[磁质量分位与长度比较](length-comparison.md)

## 弱分支上的实际删簇自由能

现在只抽单层原生源簇 $C$：按 $G(0,b)/\chi$ 抽 $b$，再抽源为 $0b,\varnothing$ 的双流，取原点分量，记 $N=|C|$，流平均为 $\mathbb E_*$。在两层同时删去 $C$，定义 $\Delta_C(v)=\log[M(v)/M_{-C,-C}(v)]$。固定 $0<u<1$，$v=u/\chi$，有
$$
 0\le\mathbb E_*\Delta_C(v)
 \le \chi\log\cosh v+\frac{v^2L}{2\chi}
                 +\frac{v^4TD}{2\chi(1-u^2)},\qquad D=\sum_{b,i,j} H(0,b,i,j).        \tag{8}
$$
这里实际原生簇的平均配分损失依赖四点。特别地，写 $g=D/(\chi^2r^3)$。在前节的正则对数分支，
$$
 \mathbb E_*\Delta_C(u/\chi)\le C_u[\chi^{-1}+s+g/z^2]
                    \le C_u[\chi^{-1}+\sqrt g/z+g/z^2].                \tag{9}
$$
因此 $g/z^2\to0$ 时，对任意固定 $0<u<1$，实际删除因子 $e^{-\Delta_C(u/\chi)}\to1$ 于 $L^1(\mathbb P_*)$。

证明仍先取有限自由盒。把 $C$ 中两层站点均在水平方向孤立化，保留垂直键；记所得图的双层二点为 $\mathcal G_t^C$。写 $D_t=\mathcal G_t-\mathcal G_t^C\ge0$，$P_t=(I-t\mathcal G_0K)^{-1}$。两张图用同一个垂直耦合 $t$ 插值；精确热微分和负四点随水平键递增给
$$
 D'_t\le \mathcal G_t KD_t +D_t K\mathcal G_t^C
       \le \mathcal U_t KD_t+D_tK\mathcal U_t.
$$
这里的序均为逐项序。由于两层在全图有相同零耦合核，$\mathcal G_0K=K\mathcal G_0$，$P'_t=\mathcal U_t K P_t=P_t K\mathcal U_t$。右侧线性比较方程的解给 $D_t\le P_tD_0P_t$。垂直对角位置的迹 $\sum_i (D_t)_{i_1 i_2}$ 正是全图与孤立化图的归一化配分对数差的导数。$D_0$ 的两个对角块相等，记为 $d_C$；它逐项不大于 $\delta_CG=G_V-G_{V\setminus C}$，后者在删去端点处将删后核置零。展开 $P_tD_0P_t$，利用迹的循环性，奇次 $t^{2m-1}$ 项等于 $2m\operatorname{Tr}(G_V^{2m-1}d_C)$，偶次项为零。积分到 $v$，再取走孤立垂直对，得到对每个 $C$ 的估计
$$
 \Delta_C(v)\le |C|\log\cosh v+
          \sum_{m\ge1} v^{2m}\operatorname{Tr}(G_V^{2m-1}\delta_CG).   \tag{10}
$$
$\Delta_C(v)$ 在这一步指有限盒的配分对数差。$m=1$ 时用原生簇精确删除式 $2G_V(0,b)\mathbb E_{0b,0}\delta_CG(i,j)=H_V(0,b,i,j)$，得到权重为 $G_V(0,b)$、对 $b$ 求和后的上界 $L/2$。$m\ge2$ 时，卷积核逐项至多 $T\chi^{2m-4}$；原生簇同一删除式给总权重上界 $D/2$。孤立顶点项用 $\sum_bG(0,b)\mathbb E_{0b,0}N=\chi^2$。固定 $\beta$ 时，任意固定有限 $C$ 的配分比有自由盒极限，例如可写成去掉其中有限多条水平、垂直键的局部重加权平均之比。单层有源簇紧性允许先限制 $b,C$ 在固定盒内，由非负性取极限后再解除限制。除以 $\chi$ 得 (8)。正则分支满足 $T/\chi\lesssim (1+\log r)^{2a}$ 及 $r^3/\chi^2\asymp z^{-2}(1+\log r)^{-2a}$；结合已有 $s\lesssim\sqrt g/z$ 得 (9)。[原生簇删除式](current-deletion.md) · [曲率质量的上界 (12)](thermal-deletion.md)

在任意高温下令 $X_{12}(v)=\sum_bG^{12}_v(0,b)$。[双层分解 (2)](occupation-law.md)和 (8) 给可测的负号组合
$$
 0\le\mathbb E_*e^{-uN/\chi}-\frac{X_{11}(v)-X_{12}(v)}{\chi}
           \le\mathbb E_*\Delta_C(v).                                  \tag{11}
$$
正号组合和卷积上界则给 $\mathbb E_*e^{uN/\chi-\Delta_C(v)}\le (1-u)^{-1}$。于是在 $g/z^2\to0$ 的正则列，$N/\chi$ 的任一弱极限 $Y$ 均满足
$$
              \mathbb E e^{uY}\le \frac1{1-u}\qquad(0<u<1).             \tag{12}
$$
事实上，先将 $e^{uN/\chi}$ 截断于有限 $M$；去掉删簇因子最多付出 $M\mathbb E_*\Delta_C$，再沿弱收敛子列取极限、放开 $M$。弱紧性来自 $\mathbb E_*N=\chi$。已知二、三标记估计给这类弱极限 $\mathbb EY=1,\ \mathbb EY^2=2$：无穷远截尾分别由一致二阶、三阶矩控制。对任意 $t>1$ 在 (12) 取 $u=1-1/t$ 得 $\Pr(Y\ge t)\le t e^{1-t}$。下面的式 (15) 进一步确定 $Y$ 为指数律。预极限高阶矩的收敛可在 $T/\chi$ 有界时由指数矩推出。

有限温度亦可把同一估计写成尾界。令 $\epsilon=\mathbb E_*\Delta_C(u/\chi)$，对 $t,h>0$ 分开相应配置上 $\Delta_C\le h$ 与 $\Delta_C>h$，则
$$
 \Pr_*(N\ge t\chi)\le(1-u)^{-1}e^{-ut+h}+\epsilon/h .                 \tag{13}
$$
例如取 $h=ut/2$，在弱分支上定量控制任意阈值的尾，并由 (9) 直接估计例外项。

## 正剂量的双层核和原生簇的完整拉普拉斯律

下面给出与 (8) 合用的另一侧估计。定义 $P(a,b)=G(a,b)/\chi$，取任意格点剖面 $0\le f(x)\le u<1$，以 $F=\operatorname{diag}(f)$ 表示乘法算子。两层在位置 $x$ 的实际耦合取为 $f(x)/\chi$。记 $\mathcal G_f$ 为实际双层二点核，$\mathcal U_f$ 为将单层 $G$ 用上述垂直边连接的卷积级数，即第 $n$ 项在对应奇偶层的块中为 $\chi (PF)^nP$。令
$$
                         \epsilon=\chi^{-1}+s+TD/\chi^5.
$$
对 $q=1,2$ 有一致的逐端点行和估计
$$
 0\le (\mathcal U_f-\mathcal G_f)_{a_1b_q},\qquad
 \frac1\chi\sum_b(\mathcal U_f-\mathcal G_f)_{a_1b_q}\le C_u\epsilon.  \tag{14}
$$
因此对任意同样的剖面，原生双流簇的整个占据测度和末端点满足
$$
 \sum_b\left| P(a,b)\mathbb E_{ab,0}\exp\!\left[-\chi^{-1}\sum_{x\in C}f(x)\right]
         -\big[(I+PF)^{-1}P\big]_{ab}\right|\le C_u\epsilon.           \tag{15}
$$
取常数 $f(x)=u$ 即有
$$
 \left|\mathbb E_* e^{-uN/\chi}-\frac1{1+u}\right|\le C_u\epsilon,
 \qquad 0\le R(u)\le C_u\epsilon.                                      \tag{16}
$$
当 $\epsilon\to0$ 时，$N/\chi$ 依分布趋于均值为一的指数律。确实 $\mathbb E_*N=\chi$ 给紧性，而 (16) 对整个 $0<u<1$ 给极限拉普拉斯变换，唯一性确定分布。正则对数分支只要 $g/z^2\to0$ 就有 $\epsilon\to0$。配合端点的空间缩放，可进一步识别整个随机占据测度的极限。[占据测度的标度极限](endpoint-process.md)[共同访问与匹配 (4)](length-comparison.md)

### 保留有序垂直边

先在有限自由盒、均匀垂直耦合 $v=u/\chi$ 下证明 (14)。固定从 $a_1$ 到 $b_q$ 的流源，另一份流无源。只计源簇中有 $n$ 条垂直边出现正流，删去这些边后剩下的水平分量按从 $a_1$ 到 $b_q$ 的顺序形成简单路径。规定每条相应垂直边在有源流中的重数为一，在无源流中为零。根和末端确定路径的顺序，$q=1$ 时取偶数 $n$，$q=2$ 时取奇数 $n$。$n=0$ 时可允许 $a=b$；其他情形下同层的两个不同水平分量不能共用一个物理站点。不同 $n$、不同有序桥位置的配置互不重叠。

写 $x_0=a,\ x_{n+1}=b$，$x_1,\dots,x_n$ 为依次跨层的位置。第 $j$ 个水平段（$0\le j\le n$）所在层的当前图 $X_j$ 已删去同层中所有更早的水平分量。在这个图上以下述未归一化核依次抽取其有标水平分量 $C_j$，若端点已删则核为零：
$$
                G_{X_j}(x_j,x_{j+1})\,d\mathbb P^{X_j}_{x_jx_{j+1},\varnothing}(C_j).
$$
记这些核的顺序乘积为 $d\pi_n$，并对 $x_1,\ldots,x_{n+1}$ 求和，以 $\int d\pi_n$ 统一表示。设 $U_1,U_2$ 为各层全部已抽分量的并，$M_{\rm rem}=M_{-U_1,-U_2}(v)$。上述受限配置对该层行和的贡献恰为
$$
                       v^n\int (M_{\rm rem}/M_V)^2\,d\pi_n .            \tag{17}
$$
为核对归一化，可固定每一水平分量及其上的两条内部流：无水平流出界，余图两流均无源。第 $j$ 步的未归一化核是内部两流权重乘以 $(Z_{X_j\setminus C_j}/Z_{X_j})^2$，其中 $Z$ 为单层无源流和。两层分别相乘时该比望远镜消去。加回指定的 $n$ 条垂直边得 $v^n$；两层余图中的两条无源流可任意跨层，配分倍数正是 $M_{\rm rem}^2$；最后整图归一化除以 $M_V^2$。反过来，(17) 中的每个配置都有规定的简单分量路径，即使一段的两个端点重合，其所在物理点仍作为标号保留。这也排除了同一条竖边被计为两步的情形。

### 删去前段的误差

把 (17) 中的配分比临时置为一。若所有段都用原图，质量为 $\sum_b(G_V^{n+1})_{ab}$。从末段往前依次将当前图的二点核换为原图核；每一步产生的差均非负。对第 $j$ 段，按更早的同层段 $l<j$ 的时间顺序分解
$$
 G_V(x_j,x_{j+1})-G_{X_j}(x_j,x_{j+1})
       =\sum_{\substack{l<j\\ j-l\text{ 偶}}}\delta_{C_l}^{X_l}G(x_j,x_{j+1}).
$$
已删除端点的核取零。固定 $l,j$，先把 $l$ 与 $j$ 间的段从后向前用全图二点上盖。此时第 $l$ 步的流平均可以用精确式
$$
 2G_{X_l}(x_l,x_{l+1})\mathbb E^{X_l}_{x_lx_{l+1},\varnothing}
                       \delta_{C_l}^{X_l}G(x_j,x_{j+1})
       =H_{X_l}(x_l,x_{l+1},x_j,x_{j+1})
       \le H(x_l,x_{l+1},x_j,x_{j+1}).
$$
若第 $l$ 段自己的端点已删，相应项直接为零。最后对其前的各段也用全图上盖。中间正好剩 $p=j-l-1$ 个核，$p$ 是正奇数；对中间位置求和得 $G^{*p}(x_{l+1},x_j)$。对其余外段求和只产生相应次幂的 $\chi$。除以全格总质量单位 $\chi^{n+1}$，损失至多
$$
 \frac1{2\chi^{p+2}}\sum_{b',c',d'}H(0,b',c',d')G^{*p}(b',c')
 \le\begin{cases}s/2,&p=1,\\ TD/(2\chi^5),&p\ge3.\end{cases}           \tag{18}
$$
后者使用 $G^{*p}\le T\chi^{p-3}$。此估计直接用每段所在余图中的四点；它未要求不同原图源簇的相交概率很小。相关段对少于 $(n+1)^2$ 个。

还需估计 (17) 的配分比。对两层不同删除集 $U_1,U_2$ 重作 (10) 的矩阵比较，$D_0$ 这次有两个不同对角块。每块在 $t^{2m-1}$ 的跨层对角迹贡献 $m\operatorname{Tr}(G_V^{2m-1}d_i)$，积分后的系数为 $1/2$。用各段的核损失望远镜分解对应层的总损失；补回孤立站点产生至多 $(\sum_j|C_j|)\log\cosh v$。由此
$$
 \log(M_V/M_{\rm rem})\le\sum_{j=0}^n\left[|C_j|\log\cosh v+
   \tfrac12\sum_{m\ge1}v^{2m}\operatorname{Tr}(G_V^{2m-1}\delta_{C_j}^{X_j}G)\right].
$$
对每个 $j$ 先将之后的段逐一用 $G$ 上盖，再对 $C_j$ 用 (8) 的单点换源及四点删除计算，$H_{X_j}\le H$；最后将之前的段也用 $G$ 上盖。由平移不变性，在 $\chi^{n+1}$ 质量单位下，每段产生的上界不超过 (8) 的右端，至多 $C_u\epsilon$。结合 $1-e^{-2h}\le2h$、(18)，(17) 除以 $\chi$ 后，比对应卷积项 $v^n\sum_b(G_V^{n+1})_{ab}/\chi$ 至多低 $C_u u^n(n+1)^2\epsilon$。对每种奇偶性求和，$\sum u^n(n+1)^2<\infty$。有限盒耗尽后，每个卷积项受可和的全格卷积级数支配，得到均匀剖面下的 (14)。

### 任意垂直剖面

在有限图逐条改变垂直边 $e$，令 $K_e$ 为只交换这对端点的对称矩阵（其余元素取零）。精确导数为
$$
 \partial_e(\mathcal U-\mathcal G)=\mathcal U K_e\mathcal U-\mathcal G K_e\mathcal G+H_e\ge0
$$
逐项成立，因 Lebowitz 比较给 $\mathcal U\ge\mathcal G\ge0$，$H_e\ge0$。于是每个剖面的差额均由同一 $u$ 的均匀差额上盖。对于固定 $C$，$\partial_e\Delta_C\ge0$ 也由 GKS 得到：共存端点比较全图与删图二点，任何已删端点则只有全图项。因此 (8) 同时上盖这些剖面的实际平均删除损失。双层分解对各站点独立的实强度一样成立：在[分量分解 (2) 的多项式证明](occupation-law.md)中逐站取不同的 $\tanh v_x$ 即可。应用减号式，把 $e^{-\Delta_C}$ 移掉的每行绝对费用至多 $\chi\mathbb E_*\Delta_C$。由 (14)，实际两层块之差又与卷积两块之差相距至多 $2C_u\chi\epsilon$；后者正是 $\chi(I+PF)^{-1}P$ 的核。取自由盒极限便给 (15)。

若沿列还有 $T/\chi\le K$，原生簇已有的[指数矩 (1)](occupation-law.md)在 $N/\chi$ 单位一致有界。因此在 $\epsilon\to0$ 时，任意固定 $n$ 都有 $\mathbb E_*(N/\chi)^n\to n!$。还可在原格上保留每个标记的独立测试：取 $0\le h_j\le1$、$|\psi|\le1$，以 $\langle h_j,C\rangle=\chi^{-1}\sum_{x\in C}h_j(x)$ 记标记权重。在 $n+1$ 步 $P$ 磁链上记各步落点为 $Z_1,\dots,Z_{n+1}$，有
$$
 \left|\mathbb E_*\left[\psi(b)\prod_{j=1}^n\langle h_j,C\rangle\right]
 -\sum_{\pi\in S_n}\mathbb E\!\left[\psi(Z_{n+1})\prod_{j=1}^n h_{\pi(j)}(Z_j)\right]\right|
 \le C_{n,K}\epsilon^{1/(n+1)}.                                       \tag{19}
$$
取 $f=\tau\sum_{j\in I}h_j$ 遍历子集 $I\subseteq\{1,\dots,n\}$，在 (15) 对 $\psi$ 积分后作带交错符号的差分，再除以 $\tau^n$。左侧的测试因子成为 $\prod_j(1-e^{-\tau\langle h_j,C\rangle})/\tau^n$；与所需乘积相差至多 $C_n\tau(N/\chi)^{n+1}$。右侧卷积级数中低于 $n$ 的项抵消，$n$ 阶留下所有次序各一次；对 $n\tau\le1/2$，较高阶的总余项为 $O_n(\tau)$。连同 $O_n(\epsilon/\tau^n)$ 的响应误差，取 $\tau$ 为 $\epsilon^{1/(n+1)}$ 的固定小倍数即得 (19)；$\epsilon$ 大时直接用一致矩界。式 (19) 对所列乘积测试一致，更一般的多标记测试仍需另外控制。
