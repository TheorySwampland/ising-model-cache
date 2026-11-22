# 跨尺度单臂传递

**结论。** 在自由 FK 态，两个相隔宏观距离的局部单臂若能以固定概率合并，便足以支付[环带单臂](annular-arm.md)的自由侧估计。反之，只保留少数出口再用自由外域作下比较，无法见到涨落量级的簇。两个结论将所需的「自相似」定位为条件连通几何，而非二点纯幂或全场的自相似极限。wired/free 放大仍是单独的问题。

## 宏观合并推出自由侧上界

设 \(\phi\) 是原始的无限体积临界自由 FK 态。令 \(A_x(R)\) 为 \(x\) 在局部盒 \(x+B_R\) 中连到该盒边界的事件，\(a_R=\phi(A_0(R))\)。取 \(y=4Re_1\)，若一组尺度上
\[
\phi(0\leftrightarrow y \mid A_0(R)\cap A_y(R))\ge\delta>0 ,
\tag{1}
\]
则
\[
G_{\rm spin}(4Re_1)
=\phi(0\leftrightarrow y)
\ge\delta\,\phi(A_0(R)\cap A_y(R))
\ge\delta a_R^2 .
\]
第一步用相连必有两条局部臂，第二步用 FK 的 FKG；两条臂不必独立。定点的 MMS 比较给 \(G_{\rm spin}(4Re_1)\lesssim\chi_R/R^3\)，因为对 \(z\in B_R\) 有 \(\|z\|_1\le 3R\)。对均匀根 \(x\in B_R\)，首次走到 \(B_{2R}\) 的外邻层之前必穿出 \(x+B_R\) 的边界。于是
\[
p_R\le a_R\lesssim_\delta \sqrt{\chi_R/R^3}\asymp \sqrt{V_R}/|B_R|.
\]
若 (1) 落在无穷多个 AV 好尺度上，[条件簇质量](annular-arm.md#把未证比较拆成两个检验)便有固定正概率。这只支付自由一臂大小，不支付 \(q_R/p_R\) 的 wired/free 比较。同一判断也可倒过来记作 \(G_{\rm spin}(4Re_1)\gtrsim a_R^2\) 的充分条件，但由这个大小比较本身未必能倒推 (1)，因为 FKG 只给两臂事件概率的下界。与平面结论及 hyperscaling 的联系见 [van Engelenburg 等，式 (1.27) 后](https://arxiv.org/html/2510.23423v2#S1.SS1)。

## 只留少数出口的下比较不能支付簇质量

揭示内域后，在剩余外域中只保留根簇已抵达的边界点集 \(T\) 的 wiring，其余诱导边界块全部放成自由。这是随机簇边界单调性允许的下比较。它不是原始条件律。假设 \(T\) 是该外域边界上的一个确定有限集合；把它的自旋固定为 \(+\)，对应外域中只把 \(T\) wired 到一起。有限外域 \(D\) 的 FK 簇连到 \(T\) 的概率等于此 Ising 磁化：
\[
\phi_D^{T}(z\leftrightarrow T)=E_{D,T+}[\sigma_z].
\]
逐个给 \(T\) 加 pin。已有 \(A\subset T\) 固定 \(+\) 时再加 \(t\) 的增量为
\[
E_{D,(A\cup\{t\})+}\sigma_z-E_{D,A+}\sigma_z
=\frac{\operatorname{Cov}_{D,A+}(\sigma_z,\sigma_t)}{1+E_{D,A+}\sigma_t}
\le G_{\rm spin}(z-t).
\]
分母至少为一。GHS（硬 pin 取正场极限）把分子界于有限外域的零场自由相关，再由 GKS 放大到原无限自由态。若 \(z=t\)，同一界由增量不超过一给出。该推导可沿有限盒耗尽传到无限自由外域。

对固定倍数大小的环带 \(D_R\) 求和，每个 \(t\) 的行和 \(\sum_{z\in D_R}G_{\rm spin}(z-t)\le\chi_{cR}\lesssim\chi_R\)，因 \(t\) 在 \(B_{2R}\) 外邻层。由 Markov 及方差比较，
\[
\phi_D^T\bigl(|C_T\cap D_R|\ge b\sqrt{V_R}\bigr)
\lesssim_b |T|\chi_R/\sqrt{V_R}
\asymp_b |T|\sqrt{\chi_R/R^3}.
\tag{2}
\]
设 \(\ell_R=\sqrt{V_R}/|B_R|\)。因此若只保留 \(|T|=o(1/\ell_R)\) 个出口，这个下比较得到宏观质量的概率趋零；单出口包括在内，因为 \(\chi_R\lesssim R^2\)。这是限制**下比较模型**的上界，不能拿来界原始条件律。能绕过它的尝试必须保留更多根簇出口、利用其它诱导边界块，或取不同的粗粒化记录。

下一步优先查验是否有可闭合的宏观合并估计，或能保留多个真实出口及其连通关系的粗粒化记录，而不是用固定窗口 IIC 或单出口近似替代。

## 保留两组出口时的容量合并下界

在任意有限自由零场铁磁 Ising 外域 \(D\)，取两组根簇出口 \(T,U\)，其非负标记权重分别为 \(f_t,g_u\)。记 \(S_f=\sum_t f_t\sigma_t\)、\(S_g=\sum_u g_u\sigma_u\)，并用该外域的**自由态**定义 \(V_f=\langle S_f^2\rangle_D,V_g=\langle S_g^2\rangle_D,C=\langle S_f S_g\rangle_D\)。则
\[
\phi_D^{\rm free}(T\leftrightarrow U)
\ge\frac{C}{\sqrt{9 V_f V_g+6C^2}}
\ge\frac{1}{\sqrt{15}}\frac{C}{\sqrt{V_f V_g}} .
\tag{3}
\]
假设两组权重非零；\(C=0\) 时右端为零。

证明：设 \(X=\sum_{t,u} f_tg_u\,\mathbf 1_{\{t\leftrightarrow u\}}\)，Edwards–Sokal 给 \(\mathbb E X=C\)。展开 \(X^3\)：三个指定配对若都连通，每个 FK 簇必含偶数个标记（计重数）；由独立公平簇符号，该事件的概率不超过对应六自旋矩。故 \(\mathbb E X^3\le \langle S_f^3 S_g^3\rangle_D\)。由 [Wick 上界](https://arxiv.org/html/1912.07973v4#S6.SS3)（式 (6.44) 左侧，重复标签仍成立），六自旋矩用配对和上界：一个跨组配对有 \(3\cdot3=9\) 种，三个跨组配对有 \(3!=6\) 种，故 \(\mathbb E X^3\le9 V_f V_g C+6C^3\)。对 \(X\) 用 Hölder 得第一不等式，\(C^2\le V_fV_g\) 给第二条。

对于两个已揭示的互不相交内域，只要 \(T,U\) 是真实根簇抵达且可供外域续接的出口，外域里的新增 \(T\)-\(U\) 连通就足以合并两根。含诱导边界划分的条件 FK 态支配自由外域，所以 (3) 是该探索记录给定后的逐点下界；不是把真实分割替换成独立样本。权重可依赖已揭示信息。有限盒亦可耗尽到无限自由外域，条件支配可先对有限边集应用再取极限。

若某两组出口间的**自由外域**两点核统一至少 \(g_*>0\)，对非负权重取最优进一步给
\[
\phi_D^{\rm free}(T\leftrightarrow U)
\ge \frac{g_*}{\sqrt{15}}\sqrt{\operatorname{Cap}_D(T)\operatorname{Cap}_D(U)},\qquad
\operatorname{Cap}_D(T)=\sup_{f\ge0,\,\operatorname{supp}f\subset T,\,f\ne0}
\frac{(\sum f_t)^2}{V_f}.
\]
不必要求点态统一下界才能用 (3)，也可以直接控制加权的 \(C/\sqrt{V_fV_g}\)。后续可尝试证明：在两臂事件上，该比值可以用真实出口选权做到常数量级，其配置有固定正条件概率。应先支付**带孔自由外域**的跨组连接，不能在这里直接使用无孔全空间的两点下界。两臂条件下的真实出口几何和 wired/free 放大均未支付。

### 一组出口直接推出远环带质量

同一个六点上界也能从一组出口 \(T\) 直接估计环带质量，不必先找到第二条臂。现取 \(f\ge0\) 支撑在 \(T\)，\(g\ge0\) 支撑在远环带。在比较用的自由外域 FK 中，对每个簇 \(K\) 记 \(a_K=\sum_K f,b_K=\sum_K g\)，并令
\[
X=\sum_K a_K b_K,\qquad A=\sum_K a_K^2,\qquad M=\sum_{K:a_K>0} b_K.
\]
由 Edwards–Sokal，\(\mathbb E X=C\)、\(\mathbb E A=V_f\)；逐样本有 \(X\le\sqrt A\,M\)。令 \(r=C/\sqrt{V_fV_g}>0\)，则
\[
\mathbb E[X;M<(r/2)\sqrt{V_g}]\le(r/2)\sqrt{V_g}\,\mathbb E\sqrt A\le C/2.
\]
把上节的 \(\mathbb E X^3\le(9+6r^2)V_fV_g C\) 用在 \(M\ge(r/2)\sqrt{V_g}\) 上的 Hölder 不等式，得
\[
\Pr(M\ge(r/2)\sqrt{V_g})\ge
\frac{r}{2^{3/2}\sqrt{9+6r^2}}\ge r/\sqrt{120}.
\]
这是开放路径的递增事件，可由边界单调性转回真实的条件外域。也可保留除根簇出口块以外全部已诱导的 wiring，在这个较弱划分的商图上使用零场自由 Ising，再恢复根簇 wiring；公式中的三个二点量须一起改成该商图中的量。在比较模型中 \(M\) 只计各真实出口能触及的簇，恢复根簇后的总质量至少为 \(M\)。

取 \(g\) 为环带指示函数。若在已条件于单臂的样本里，能以固定正概率找到 \(f\) 使 \(r\) 有正下界、同时比较模型的 \(V_g\gtrsim V_R\)，就直接得到所需的条件环带质量。这比两臂合并更直接；尚缺的是实际边界分割下的这两个量级比较，不是上面的六点估计。

### 只估平均出口响应，不需要估外域环带方差

给定一条已穿出的内域记录 \(\eta\)，在比较外域拆开根块 \(T\)（也可只拆成几个子块），其余 induced wiring 保留。令 \(G\) 为远环带自旋和。记比较测度中的
\[
m_T=\mathbb E_\eta[G\mid \sigma_T\equiv+].
\]
固定根块为 \(+\) 后，FK 边缘恰恢复原根块 wiring。若其它诱导块均保留，则 \(m_T=\mathbb E[Z\mid\eta]\)；若也丢掉了部分非根 wiring，则由单调性 \(m_T\le\mathbb E[Z\mid\eta]\)。

对任意 \(\sigma_T\)-可测函数 \(F\)，铁磁边界单调性与自旋翻转给 \(|\mathbb E_\eta[G\mid\sigma_T]|\le m_T\)。零场下 \(\mathbb E_\eta G=0\)，故
\[
|\mathbb E_\eta GF|\le m_T\,\mathbb E_\eta|F|
 \le \mathbb E[Z\mid\eta]\sqrt{\mathbb E_\eta F^2}.
\tag{4}
\]
特别地，令 \(\rho(\eta)=\sup_{f\ge0}\mathbb E_\eta[GS_f]/\sqrt{V_R\,\mathbb E_\eta S_f^2}\)，其中 \(S_f=\sum_{t\in T} f_t\sigma_t\)、\(f\ne0\)。若在好尺度上 \(\mathbb E[\rho(\eta)\mid H]\ge\delta>0\)，则
\[
 C_R/|B_R|=\mathbb E Z\ge \sqrt{V_R}\,p_R\,\delta
 \quad\Longrightarrow\quad p_R\lesssim_\delta\sqrt{V_R}/|B_R|.
\]
这已支付自由侧，之后用[环带单臂](annular-arm.md)的三阶矩转回条件质量。与上节的逐记录概率判据相比，这里只需一个平均，不必先证明比较外域的 \(V_g\asymp V_R\)，也不必先找到占固定比例的优质记录。由 MR2 亦可得到带 \(\sqrt3/2\) 常数的加权线性版本；(4) 更直接且允许非线性出口探针。若允许任意 \(F\)，归一化上确界就是 \(\|\mathbb E_\eta[G\mid\sigma_T]\|_2/\sqrt{V_R}\)（条件正交投影）。

若仅把根块拆成 \(k\) 个子块，记其代表自旋为 \(\sigma_1,\ldots,\sigma_k\)。逐个加 \(+\) pin 的 GHS 上界给 \(m_T\le\sum_i\mathbb E_\eta[G\sigma_i]\)；用 \(F=\sum_i\sigma_i\) 且 \(\sqrt{\mathbb E_\eta F^2}\le k\)，此部分拆分的 \(\rho\) 介于 \(m_T/(k\sqrt{V_R})\) 和 \(m_T/\sqrt{V_R}\)。这说明可选少数真实粗块，不必完全丢掉根块的内部连通。但只拆成一个块时等价于原条件均值，不能视为已付几何输入。目标仍是有信息量的拆分下证明该平均正下界，且未处理 wired/free 放大。
