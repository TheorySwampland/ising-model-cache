# 原翻转率、半温边界分布与磁化标记

2026-11-30，作者推导。无漂移旋子给定硬符号后的瞬时磁化恢复力，正比于该点的硬符号乘以可逆翻转率 \(r_i=\exp[-\beta q_i\sum_{j\sim i}q_j]\)。这给出两种可用正概率测量的磁化标记。一次来自真实平衡旋子的割边干预，另一次来自半温图上的二元边界。完整的第二种资料在磁化平方标记下具有 \(1/\sqrt{3-D_R}\) 的 Hellinger 亲和度。即使隐去一批分散的格点，它仍以可计算的误差读取原四阶量。

## 同时翻一组硬自旋

先在有限连通自由图取普通玻尔兹曼规范 \(Z\)（对自旋求和），\(q^A\) 表示翻转集合 \(A\)。在圆旋子中记 \(B_e=1+\tanh\beta\,H_{i,e}H_{j,e}\)，\(c_i=c_0/\prod_{e\ni i}B_e\)，\(X_i=(\pi/2)\sin(2\pi w_i)\)。逐站使用端口的零阶、一次配矩，得到
\[
 \begin{split}
 {\cal R}_A(w)&=(\cosh\beta)^{-|\partial A|}
       \prod_{i\in A}(c_i/c_0)\prod_{e\subset A} B_e^2,\\
 E[{\cal R}_A\mid q]&=\prod_{ij\in\partial A}e^{-\beta q_iq_j}
       =:r_A(q)=\sqrt{\mu(q^A)/\mu(q)},\\
 E[{\cal R}_A\prod_{i\in A}X_i\mid q]&=r_A(q)\prod_{i\in A}q_i .
 \end{split} \tag{1}
\]
这里 \(\partial A\) 是跨越 \(A\) 的边。第一行的乘积正好留下 \(\prod_{\partial A}B_e^{-1}\) 和显式常数。原密度中的割边全部消去，内部与外部仍各有原作用。取 \(A=\{i\}\) 即得上述 \(HX_i=4\pi^2 c_i X_i\) 的硬条件均值，常数为 \(4\pi^2c_0(\cosh\beta)^{\deg i}\)。每颗星的实际 \(c_i\) 能从两套驱动的同站交叉变差读取。[旋子平衡律及端口配矩](rotor-spin-diffusion.md)

令 \(p_A=E_\mu r_A=Z_A Z_{A^c}/Z\)。沿每条割边插入 \(e^{\beta q_iq_j}\) 并使用零场 GKS，得
\[
       e^{-\beta|\partial A|}\le p_A\le(\cosh\beta)^{-|\partial A|}.
\]
取题面 \(Y=a\cdot q\)，暂按本图方差一归一，写 \(v_B=\mu_B Y_B^2\)、\(\ell(A)=1-v_{A^c}\)。正源下 \(0\le v_A\le\ell(A)\)，由断开割边时的方差及 GKS 得到。若 \(C\) 是按同源抽得的有源、无源双电流的真根，则
\[
       \frac{D_R}{2}
          =E_C\left[v_C-\frac{\operatorname{Cov}_\mu(Y^2,r_C)}{p_C}\right].
 \tag{2}
\]
括号里的两项均非负，因为 \(\mu(r_CY^2)/p_C=v_C+v_{C^c}\)。前式使用 \(E_C\ell(C)=D_R/2\)。这说明把整根旋子观察改成割边测量时，同时保留下来的根内自由磁方差也必须支付。[同源真根删域公式](source-geometry.md)

## 用真实有源奇图抽样

在计数测度上的 \(\ell^2\) 写 \(\psi(q)=\sqrt{\mu(q)}\)，\(w(S)=\widehat\psi(S)\) 取酉 Walsh 变换。它是 \(\sum_{\partial B=S}\tau^{|B|}\) 乘与 \(S\) 无关的正常数，\(\tau=\tanh(\beta/2)\)。于是 \(\nu_0(S)=w(S)^2\) 是偶集合上的概率分布。该平方根 Gibbs 态的半温展开及奇偶基变换已有原始文献。以下只需有限格上的实数变换及正抽样。[Nayak、Schulman、Vazirani，定理 2.1](https://www.math.uwaterloo.ca/~anayak/papers/NayakSV08.pdf)

对有限磁化多项式 \(P(q)=\sum_A p_A' q_A\)，\(p'_A\ge0\)，定义 \(\nu_P(S)=|\widehat{P\psi}(S)|^2/\mu(P^2)\)。有一个适用于 \(Y\) 及 \(Y^2\) 的同一抽样法。先按 \(p'_A p'_B\,\mu(q_{A\triangle B})/\mu(P^2)\) 抽标记 \((A,B)\)。从耦合 \(\beta\) 的真实 \(A\triangle B\) 源电流取奇边图 \(\eta\)，其权正比于 \((\tanh\beta)^{|\eta|}\)。给定 \(\eta\)，各边独立取 \(E_e\in\{0,1\}\)，在 \(\eta\) 内概率 \(1/2\)，其余边概率 \(\tau^2/(1+\tau^2)\)。输出
\[
                            S=A\triangle\partial E .                    \tag{3}
\]
确实，展开两份半温权得到边集合 \(E,E'\)，满足 \(\partial E=S\triangle A,\ \partial E'=S\triangle B\)。给定 \(\eta=E\triangle E'\)，每条奇边有两个等权选择，余边的两权为 \(1,\tau^2\)，合并后的奇边权 \(2\tau/(1+\tau^2)=\tanh\beta\)。这也证明了标记抽取的归一。若给出整个原电流的整数重数，先将每个单位独立公平地分配至两种颜色，再取一种颜色的奇边即可得到相同律。特别地，给定单个真实电流的支撑，\(\partial E\) 在每个连通分量上均匀分布于总偶的位阵列。

所有这些振幅非负，故完整报告 \(\nu_P,\nu_Q\) 的亲和度正好是 \(\mu(PQ)/\sqrt{\mu(P^2)\mu(Q^2)}\)。取 \(Q=1\) 得
\[
        {\cal H}(\nu_0,\nu_{Y^2})=(3-D_R)^{-1/2},\qquad
        {\cal H}(\nu_0,\nu_Y)=0 .                                      \tag{4}
\]
奇、偶标记的奇偶支撑互斥。另有一枚逐报告的非负磁化平方读数
\[
 U(S)=\sum_{ij}a_i a_j\,\frac{w(S\triangle\{i\}\triangle\{j\})}{w(S)},
       \qquad E_{\nu_0}U=1,\qquad \operatorname{Var}_{\nu_0}U=2-D_R .
\]
同样可用单个集合的字符 \((-1)^{|S\cap A|}\)。它在 \(\nu_0,\nu_Y\) 下的均值分别为 \(p_A,\ p_A(v_{A^c}-v_A)\)，由 Walsh 反演对 \(q\mapsto q^A\) 配对得到。其相对差对真根 \(C\) 平均落在 \([D_R/2,D_R]\)，但均值本身可随割边数指数变小。式 (4) 采用完整报告。

## 准确漏点与分散失读

隐藏格点集 \(D\)，只给 \(W=\Lambda\setminus D\) 的位，记相应亲和度为 \({\cal H}_W\)。若只漏一枚 \(x\)，每一奇偶类中的缺位都已由其余位唯一决定。因此 (4) 的平方标记仍给原值。对奇标记，两律完成同一报告时恰差这枚位，故
\[
            {\cal H}_{\Lambda\setminus x}(\nu_0,\nu_Y)
                       =\sum_S w(S)\widehat{Y\psi}(S\triangle\{x\})
                       =F_x,\qquad F_x=\mu(q_xY).
 \tag{5}
\]
再于该点读取通常的 \(q_x\)，该位在两种制备都是独立公平位，因为每个已固定的外报告只有一个允许的互补基方向，(5) 仍准确。这里的 \(q_x\) 与其余格的互补报告来自同一制备。

设 \(B_D=\sum_{i<j\in D}G(i,j)\)、\(L_D=\sum_{i\in D}F_i\)。对所有 \(D\)，有
\[
 \begin{split}
 0&\le \sqrt{3-D_R}\,{\cal H}_W(\nu_0,\nu_{Y^2})-1
                   \le e^{B_D}-1+e^{B_D} L_D^2,\\
 \max_{i\in D}F_i&\le{\cal H}_W(\nu_0,\nu_Y)\le e^{B_D} L_D .
 \end{split} \tag{6}
\]
在每一已知外报告上，两份非负振幅向量的欧氏范数乘积至多为全部坐标的交叉乘积和。重新按隐坐标的差 \(T\subset D\) 分组，得到总上界 \(\sum_{T\subset D}\mu(Pq_T)/\|P\|_2\)。若 \(P=Y\)，每个 Wick 配对把它接到一个隐点，余点配对；所有互不相交的普通边权产品总和至多为 \(\prod_{i<j}(1+G_{ij})\le e^{B_D}\)。若 \(P=Y^2\)，两磁源可彼此配对或各接隐点，去掉空 \(T\) 就得到第一行。下界是投影的 Hellinger 单调性和 (4)、(5)。这一证明也给 \(L^1\) 读数误差：记 \(m=E(U\mid S_W)\)、\(u=(E(U^2\mid S_W))^{1/2}\)。第一行上界正是 \(E(u-m)\) 的上界，故 \(E|U-m|\le[E(u-m)E(u+m)]^{1/2}\)。

在严格二点记录的一个固定宏观正平台内，\(h=\chi_R/R^3,\ F_i\asymp\sqrt h\)。可在其中均匀散布 \(k\le cR^3\) 个隐点，使 \(B_D\le C k^2 h\)，由分壳和严格二点包络得到；也可对均匀不放回取点求平均后选一组。若 \(k\sqrt h\to0\)，上述整个平方标记只损失 \(O(k^2h)\) 的亲和精度，同时仍可令奇标记的两律几乎完全区分。

反向，一个仍未测的普通磁源 \(V\) 给 \({\cal H}_W(\nu_0,\nu_Y)\ge E|E(Y\mid q_D)|\)，即使同时公开 \(D\) 上的全部原自旋。为证，可在两态的内积中插入 \(\operatorname{sgn}E(Y\mid q_D)\)；它与被测的全部投影交换，逐结果用 Cauchy–Schwarz。取 \(k\asymp1/h\) 个上述均匀点，\(V=(k\sqrt h)^{-1}\sum_{i\in D}q_i\) 满足 \(\mu(YV)\ge c\)、\(\mu V^2\le C\)，且 Wick 给 \(\mu V^4\le C\)。把 \(V\) 截到固定高度后作有界测试，得 \({\cal H}_W\ge c'>0\)。这样一组占比趋零的失读已经能持续隐藏奇标记的一部分。两个规模之间的完整误判率以及 (4) 在原临界尺度上超过 \(1/\sqrt3\) 的固定幅度均待确定。场的结论总是先用自由盒穷竭原固定测试，再沿同一记录取极限。
