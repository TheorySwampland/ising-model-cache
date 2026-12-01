# 从一次真实并行翻号测滤波压力

取有限三维自由诱导图，全部现存边的耦合 \(J=0.221654626\)，无外场。原磁化记 \(T_0=\sum_i q_i\)，\(V_0=E_\mu T_0^2\)，\(Y=T_0/\sqrt{V_0}\)。\(M\) 专指一次并行门的总翻号数。取 \(k=\operatorname{arcosh}(e^J)\)，按 \(q\) 在每条原边独立抽两份隐符号 \(b^1,b^2\)，各份的边权为 \(\exp[(k/2)b_{ij}(q_i+q_j)]\)。给两份边后，各站独立翻号，概率为 \(\epsilon(e^{-2h_i(b^1)q_i}+e^{-2h_i(b^2)q_i})/2\)，\(h_i=(k/2)\sum_{e\ni i}b_e\)。程序取 \(\epsilon=2^{-24}\lfloor 2^{24}e^{-\Delta k}\rfloor\)，\(\Delta\) 为图上实际最大度。[局域并行门，式 (1)–(10)](rotor-parallel-update.md) · [结果与复现](../output/parallel-filter-probe.md)

## 原门的总翻号谱与正振幅

令 \(p_U=Z_U Z_{U^c}/Z\)，则 \(\Pr(U\subset\mathcal F)=\epsilon^{|U|}p_U\)。对 \(\psi=\sqrt\mu\) 用正交 Walsh 变换，令 \(\nu_k=\sum_{|K|=k}|\widehat\psi(K)|^2\)。原门的完整分布系数为
\[
 E z^M=\sum_k\nu_k[1+\epsilon(z-1)]^{n-k}[1-\epsilon(z-1)]^k.            \tag{1}
\]
这是 \(\langle\psi,\prod_i(I+\epsilon(z-1)F_i)\psi\rangle\) 的对角演算。对 \(\gamma=\tanh(2s)\)，取 \(z_\pm=1\pm\gamma/\epsilon\)。因此
\[
 A_s=-\tfrac n2\log(1-\gamma^2)+\tfrac12\log[E z_+^M E z_-^M].
\]
当 \(\gamma\le\epsilon\) 时两份重权都非负。局部独立边可以直接制备整段正、反桥的充分条件另为 \(s<\operatorname{atanh}(e^{-\Delta k})\)。在给定门的 \(\epsilon\) 窗外，(1) 仍给精确多项式，负端需要带符号平均。为标记它的抽样成本，保存 \(E z_-^M/E|z_-|^M\) 及两侧权重的 \((EW)^2/EW^2\)。[翻号分布](../output/parallel-filter-probe.flip.csv) · [两种重权的成本](../output/parallel-filter-probe.pressure.csv)

设 \(a=\tanh s\)，\(t=e^{-J}\)，\(e(x)\) 为原构形异号边数。去掉正常数，负振幅为
\[
 g_{-a}(x)=\prod_i(I-aF_i)t^{e(x)}.
\]
若某参数处全部振幅为正，则所有更小非负参数也为正，因为反向一步是正核 \(e^{u\sum F_i}\)。全态蝶形先给出端点括号，低端所有构形严格为正，高端仅两张互反棋盘为负。在高端其余振幅的最小正值大于两张棋盘负幅绝对值之和。向低端乘 \(\prod_i(I+\tanh u\,F_i)\) 时，对一个非棋盘站态保留自己的单位权正项，两份负项的系数均至多一。因此首次触零只会发生在棋盘上。再算单个棋盘的普通有限多项式 \(g_{-a}(q_{\rm 棋})=\sum_x(-a)^{d_H(q_{\rm 棋},x)}t^{e(x)}\) 夹紧根。正半群还保证在这个括号内至多有一个同时保持逐项非负的零点。[全态符号括号及精化后的根](../output/parallel-filter-probe.graph.csv)

## 磁压、方差与门的两阶接触

用 \(h_{\pm s}=e^{\pm s\sum_iF_i}\psi\) 的真平方归一得两个端点，记 \(V_\pm=E_{\mu_{\pm s}}Y^2\)。正端点的正场原像是两份半温铁磁图与观测层之间的竖铁磁耦合 \(K_s=-\frac12\log\tanh s\)。这个耦合随 \(s\) 减少；由 GKS，正源方差随 \(s\) 单调不增。因此在首次触零括号的上端算出的 \(V_+\) 下界，对整个正振幅段成立。

负端的全场高斯上盖用有限矩检验。对总和 \(T\)，设 \(B=\max|T|\)，实际端点二阶矩为 \(m_2\)。逐项检验 \(E T^{2j}\le (2j-1)!!\,m_2^j\) 至 \((2j+1)m_2\ge B^2\) 的某阶。余下各阶由 \(E T^{2j+2}\le B^2 E T^{2j}\) 归纳。两端均对称，于是 \(E e^{xT}\le e^{x^2m_2/2}\) 对所有实 \(x\) 成立。所有入表非零参数的负端均通过这项检验。实际可用的标量分源方差是 \(v=2/(1/V_++1/V_-)\)。前五张图还在几何对称轨道上用双精度选取空间分源，将每站两侧系数量化为 \(1\pm d_i/256\)，再对这两枚真实源重新作全矩检验。每个通过的选择均独立给 \(d\ge3[v-1-\log v]/A_s\)（\(v<1\)）。[亲和判据 (2)–(4)](rotor-bridge-pressure.md)

近零的符号可由同一个门的两阶读数确定。令 \(U=Y^2,\ c=n/V_0,\ f_j=E(M)_j/\epsilon^j,\ u_j=E[U(M)_j]/\epsilon^j\)，\((M)_j\) 为降阶乘。独立站点误码的可靠度为 \(\sqrt{1-\gamma^2}\)，故准确有
\[
 V(\gamma)=\gamma^2 c+(1-\gamma^2)
 \frac{E[U(1+\gamma/\epsilon)^M]}{E[(1+\gamma/\epsilon)^M]} .
\]
置 \(C_1=u_1-f_1,\ C_2=(u_2-f_2)/2-f_1 C_1+c-1\)，则
\[
 v=1-(C_1^2-C_2)\gamma^2+O(\gamma^4),\qquad
 A_s=\tfrac12(n+f_2-f_1^2)\gamma^2+O(\gamma^4).
\]
对每个 \(U'\) 含一或两站，\(f_j\) 的贡献是 \(j!p_{U'}\)，\(u_j\) 的贡献是 \(j!p_{U'}(|U'|+E_{-{U'}}T_{-{U'}}^2)/V_0\)，由翻号条件使所选旧符号独立公平。这些是与远处普通原边仍耦合的原图量。在零处，有限图的原铁磁正磁化满足二阶以上限阶高斯矩的严格余量。例如原 Lee–Yang 乘积各因子 \((1+c_jx^2)\) 与其指数上盖的正级数比较，从四阶起即有严格系数差，因至少有一个 \(c_j>0\)。上述有限检验因而在充分小的邻域继续成立。表中 \(C_1^2-C_2>0\) 的盒在任意充分小非零参数都能触发标量 (2)。[两阶接触及其符号证书](../output/parallel-filter-probe.curvature.csv)

另测六个磁场 \(x=1,2,3,4,6,8\)。对每个 \(x\) 在 \(h_++h_-=2\) 下选定 \(h_+\in2^{-12}\mathbb Z\cap[0,2]\)，计算 \(U_s(x)=A_s+[P_+(xh_+)+P_-(xh_-)]/2\)。由亲和磁压上界及原态 Lee–Yang 下界，若 \((3/d_0)\log(1+d_0x^2/6)>U_s(x)\)，则 \(d>d_0\)。程序对 \(d_0\) 作有理二分，只记录已由上侧误差证实的下端。模拟中直接保存翻号数和旧磁化的联合直方图，按 \((1\pm\gamma/\epsilon)^M\) 加权，并解析积分每站的独立误码，就可独立估计 \(P_\pm(x)\)。这里有真正的有限磁场资料，所获下界与只用方差的 (2) 分列。[端点磁压](../output/parallel-filter-probe.field.csv) · [真实抽门校准](../output/parallel-filter-probe.gate.csv)

## 接触四点与源根捕获

取一枚中心和三枚不同邻点构成星 \(S\)。桥中同刻四腿各除以 \(\cosh(2s)\)，其负四点较原值改变 \(\gamma^2 A+\gamma^4 B\)，其中
\[
 A=\sum_{e\ {\rm 星边}}p_e\tanh J\,[G(k,l)-G_{-e}(k,l)],
 \qquad B=-p_S\tanh^3 J .
\]
\(k,l\) 是余下两片叶子。小图同时用 \(h_s h_{-s}\) 的全态边际与删边式计算，检验两者相交；完整 \(3^3\) 报告原九点切片的删边求和。星的四站在单步内一起翻转的概率为 \(\epsilon^4p_S\)。相邻二点的条件联合翻转也直接枚举了触及它们的单份隐边赋值，两份边的独立性给 \(E d_i d_j=(E Y_iY_j+E Y_i E Y_j)/2\)，这里 \(Y_i=e^{-2h_iq_i}\)。给定起始态的协方差有同号、异号两种数值。[桥的接触系数](rotor-bridge-contact.md) · [星的测量](../output/parallel-filter-probe.contact.csv) · [逐边门校准](../output/parallel-filter-probe.conditional.csv)

\(2^3\) 与 \(2\times2\times3\) 的随机电流源根无需抽样。对所有点集 \(B\)，写 \(Z_B=2^{-|B|}\sum_{\sigma_B}\exp(J\sum_{E(B)}\sigma_i\sigma_j)\)，\(v_B=E_B T_B^2/V_0\)。聚合一份任意有序根对的有源电流和一份无源电流，并保留孤立根。令 \(K_C\) 为它们在自由 \(C\) 内并支撑连通、两根都在 \(C\) 的总权，含均匀源的归一。按根分量分解，准确有
\[
 Z_B^2 v_B=\sum_{\emptyset\ne C\subset B} K_C Z_{B\setminus C}^2,\qquad
 \pi_C=\Pr(\text{源根}=C)=K_C Z_{\Lambda\setminus C}^2/Z_\Lambda^2 .
\]
由小到大相减求出每枚正 \(\pi_C\)。独立取得这份根后，一次门捕到整根的条件概率 \(b_C=\epsilon^{|C|}p_C\)。代码检验 \(\sum\pi_C=1\) 和 \(2\sum\pi_C(1-v_{-C})=d\)，同时给 \(E_\pi b_C\)、\(E_\pi b_C^{-1}\) 及逆概率估计量的二阶矩。后者的真实单次读数是 \(2(1-T_{-C}^2/V_0)\mathbf1_{\{C\subset\mathcal F\}}/b_C\)，因此二阶矩需要补图原四阶矩。[原双电流删根式](source-geometry.md) · [按根大小的完整分解](../output/parallel-filter-probe.root.csv)

## 数值证书

除门校准列以外，各结果均作全态求和。前五图按原边能量分别作整数 Walsh 变换，再按 \(|K|\) 对平方分组。跨能级的 Gram 点积即使用 binary64 加速也逐个精确，因为 Parseval 与 Cauchy–Schwarz 将每个点积绝对项和上界为 \(2^{2n}<2^{53}\)。将所得整数多项式在 224 位 Arb 中以 \(t=e^{-J}\) 求值。滤波取 \(a=p/2^{30}\)，初振幅以 \(\lfloor 2^{48}t^{e(x)}\rfloor\) 起步，逐站使用乘 \(a\) 后向下取整的有符号整数蝶形。以最低位为单位，末端逐坐标误差至多 \((1+a)^n+\sum_{j<n}(1+a)^j\)。各磁化桶的平方和用 15 位分肢作精确整数求和，再以桶内 \(\ell^2\) 误差向外扩展。表中闭区间的浮点端点也向外舍入。

完整 \(3^3\) 按整体翻号折半到 \(2^{26}\) 个态，蝶形全构形遍历，其中最后一位翻号等于其它 26 位全翻。振幅用 52 位定点，平方按三项整数组件归档。在这一半立方的 Walsh 谱，大小为 \(k\) 的字符对应全立方的偶字符 \(k+(k\bmod2)\)。谱计算采用 40 位初始定点，归一平方谱的总变差范数（\(\ell^1\)）至多偏移 \(4\,2^{-40}\sqrt{2^{27}/Z_{\rm raw}}\)，其中 \(Z_{\rm raw}=\sum_x t^{2e(x)}\)。将这一误差乘 \(\binom nm\epsilon^m(1+\epsilon)^{n-m}\)，逐项包住 (1) 的 \(M=m\) 概率，\(M=n\) 用全翻对称精确设为 \(\epsilon^n\)。由这一独立标量谱重建的 \(A_s\) 与两端正负振幅范数的区间相交。临界原矩及棋盘多项式用同单元已有的完整能量、磁化简并度，另对 \(Z_{\rm raw}\) 用原九点片传递交叉检验。[小图及校准程序](parallel-filter-probe.py) · [完整立方整数核心](parallel-filter-probe-cube.cpp) · [立方证书解析](parallel-filter-probe-cube.py) · [原立方简并度](../output/bridge-pressure-probe.dos3.csv)
