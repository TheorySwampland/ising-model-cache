# 有噪键读数的热响应与原 Binder 缺陷

设 \(\mu\) 是三维最近邻零场临界 Ising 的无限体积自由态，\(B_e=\sigma_i\sigma_j\)。从这一个态取整个 \(\sigma\)，再独立取 \(n_e=\pm1\)，\(E n_e=r\)，得到 \(y_e=n_e B_e\)。下文的 \(\nu_y=\mathcal L(\sigma\mid y)\) 一律条件在实际报告上。有限体积时它有耦合 \(J_e(y)=\beta_c+y_e\operatorname{arctanh}r\)。弱观测下，全格全部逐键报告所得的随机后验磁化场在 Binder 缺陷趋零的高斯化子列上收敛到同一个确定高斯场律。若只保留分块精确计数，结论延伸到更大的 Harris 强度。对任意固定可靠度，还能用每条边附近的报告改变其真实后验温度，检验归一磁化平方及标量扩散路径。[原仪器及后验](radial-bond-information.md) · [站点模长实现](scalar-radial-energy.md)

取指数 \(p'<3/2\) 的严格记录，写 \(N=R^3,\ \chi=\chi_R=R^3h_R,\ J_R=\chi^2/N\)，
\[
 d=D_R=3-\mu Y_R^4,\qquad
 \alpha=\frac{3-2p'}{2(3-p')}>0,\qquad \mu Y_R^2=1.
\]
令 \(\mathcal B\) 为任意固定倍数 \(R\) 盒中的最近邻边。纯态的关键输入为
\[
 cN\le \operatorname{Var}_\mu\sum_{e\in\mathcal B}B_e
             \le C\chi^2 d^\alpha,\qquad
 \|G_Q\|_{\rm HS}\le C\chi,\qquad J_R^{-1}\le C d^\alpha.             \tag{1}
\]
其中 \(G_Q\) 为相应固定扩大窗口的二点矩阵。方差上界是已有的纯热导估计，HS 界来自同一记录的平方核和。GKS 给所有键对协方差非负，有限能量给每条键的方差统一正下界，从而得到左端及最后一式。磁读数 \(F\) 可取 \(Y_R^2\) 或 \(X_R(f)X_R(g)\)，包括相隔正宏观距离的窗口。固定探针的一切固定阶矩由原态的 Wick 上界控制。后验保留全局翻转对称，所以乘积期望就是这两个磁读数在该后验中的连通协方差。[纯键能量的 (6) 及平方核估计](dynamic-wick-square.md)

## 保留每一条弱报告后的条件场

在确定边集 \(\mathcal A\subset\mathcal B\) 上观测全部原始 \(y_e\)，允许不同边的可靠度 \(0\le r_e\le r_F=\sqrt{t/(2-t)},\ t=\tanh\beta_c\)。设 \(P=\prod_{j=1}^{2m}X_R(f_j)\) 为任意固定偶阶磁化单项式，正源 \(Y=\sum a_i\sigma_i\) 的系数逐站盖住各 \(X_R(f_j)\) 系数的绝对值，取固定光滑包络可使其全部固定阶矩一致有界。记 \(r_{\max}=\sup_{e\in\mathcal A}r_e\)。存在仅依赖阶数、固定探针和纯态常数的界
\[
 \begin{split}
 \operatorname{Var}_{y_{\mathcal A}}E[P\mid y_{\mathcal A}]
 &\le C_m\sum_{e\in\mathcal A}r_e^2\,
                          \operatorname{Cov}_\mu(Y^{4m},B_e)\\
 &\le C_{m,f}\,r_{\max}^2\chi_R D_R^{\alpha/2}.                     \tag{1a}
 \end{split}
\]
若 \(r_{\max}^2\chi_R D_R^{\alpha/2}\to0\)，所有这些随机条件矩都在均方中趋于各自的纯态矩。例如 \(r_R\asymp\chi_R^{-1/2}\) 时，窗口中 \(O(R^3)\) 个原始二元读数可以全部保留。此强度的总仪器量 \(R^3 r_R^2\asymp R^3/\chi_R\) 发散。下文的外部估计把结论推广到全格齐次观测。若原磁化场在所取子列趋于确定的中心高斯律，则其真实后验场的随机概率律在概率中弱收敛到同一高斯律，任意固定个数的条件独立后验副本联合收敛到独立的这种高斯场。

证明使用每个有限零场铁磁 Ising 态都满足的平方界。对任意非负磁源 \(Y\)、任意正耦合边 \(e\) 和 \(m\ge1\)，有
\[
 \operatorname{Cov}(Y^{2m},B_e)^2
       \le C_m\operatorname{Cov}(Y^{4m},B_e),\qquad C_1=3.          \tag{1b}
\]
在 Edwards–Sokal 图中写 \(w_C=\sum_{i\in C}a_i\)，\(W_j=E_\epsilon(\sum_C w_C\epsilon_C)^j\)，其中 \(\epsilon_C\) 是独立公平簇颜色。一次开边可能合并质量为 \(a,b\) 的两个簇。若其余簇的质量平方和为 \(S\)，则
\[
 \Delta W_2=2ab,\qquad
 \Delta W_4=4ab(a^2+b^2+3S),\qquad
 \Delta(W_2^2)=4ab(a^2+b^2+ab+S).
\]
故 \(W_4-\tfrac23 W_2^2\) 对所有开边递增。一般阶数写 \(u=a^2+b^2+S\)，其余公平颜色和记为 \(Z\)。合并带来的新单项式恰是 \(a,b\) 均取奇数幂的项，系数非负。由 Rademacher 的配对矩界，
\[
 \Delta W_{2m}\le C_m ab\,u^{m-1},\qquad
 W_{2m}^{\rm after}+W_{2m}^{\rm before}\le C_m u^m .
\]
另一方面，\(\Delta W_{4m}\) 中的 \(a^{4m-1}b,\ ab^{4m-1},\ ab E Z^{4m-2}\) 给 \(\Delta W_{4m}\ge c_m ab\,u^{2m-1}\)，因为 \(E Z^{4m-2}\ge S^{2m-1}\)。所以 \(W_{4m}-c'_m W_{2m}^2\) 对开边递增，\(W_{2m}\) 自身也递增。

记该边 FK 参数 \(p=1-e^{-2J_e}>0\)，实际开率 \(s=E\omega_e\le p\)。FK 的开、闭边条件律可单调耦合，分别记耦合上的量为 \(W^+,W^-\)。对于非负递增的 \(W=W_{2m}\)，
\[
 \operatorname{Cov}(W^2,\omega_e)
   =s(1-s)E[(W^+)^2-(W^-)^2]
   \ge \frac{\operatorname{Cov}(W,\omega_e)^2}{s(1-s)} .
\]
而 \(\operatorname{Cov}_{\rm FK}(W_j,\omega_e)
    =\tfrac p2\operatorname{Cov}_\sigma(Y^j,B_e)\)，这是先给定自旋或先给定键的同一个联合协方差。将两式代入上面的开边增量比较，利用 \(s(1-s)\le p\) 即得 (1b)。\(m=1\) 时给出的系数精确为 \(3s(1-s)/p\le3\)。

先取 \(r_e\le t\)，依次揭示 \(\mathcal A\) 的各报告。在一条尚未揭示的 \(e\) 之前，记 \(b=\nu_{\rm pre}B_e,\ c(P,e)=\operatorname{Cov}_{\nu_{\rm pre}}(P,B_e)\)。一次真实 BSC 更新使 \(E[P\mid\text{已有报告}]\) 的条件方差增量精确为 \(r_e^2c(P,e)^2/(1-r_e^2b^2)\)。全部预后验仍铁磁。GKS 因而给 \(|c(P,e)|\le c(Y^{2m},e)\)，可将 (1b) 用在每一份真实预后验上。此前的任一报告 \(y_b\) 对 \(E[Y^{4m}\mid\cdot]\) 与 \(E[B_e\mid\cdot]\) 造成的鞅增量具有相同符号，因其都正比于同一二元输入的预测增量，系数由 GKS 非负。全协方差公式遂给 \(E\,c(Y^{4m},e)\le\operatorname{Cov}_\mu(Y^{4m},B_e)\)。把各步平方增量相加便是 (1a) 第一行。纯态 GKS、Cauchy–Schwarz 及 (1) 给第二行。[逐键预测增量及铁磁后验的已有均值比较](thermal-control.md)

对 \(t<r_e\le r_F\) 的真报告也成立。给定其它全部仪器，若 \(q=P(B_e=+1\mid\text{其它报告})\)，设 \(\lambda_{\rm BSC}(q),\lambda_{\rm FK}(q)\) 为本仪器相对于完全揭示 \(B_e\) 的解释方差比例。由二元更新可得
\[
 \frac{\lambda_{\rm BSC}(q)}{\lambda_{\rm FK}(q)}
  = \frac{4r_e^2 q(1-pq)}{p[1-r_e^2(2q-1)^2]},
  \qquad p=1-e^{-2\beta_c},\qquad 0<q<1 .
\]
上式由 \(r_e\le r_F\) 至多为一，且至多为 \(C_\beta r_e^2\)。因此可用一个较易分析的物理观测支配实际仪器的解释方差。独立概率 \(\ell_e=\min(1,C_\beta r_e^2)\) 激活对该真实 FK 边的一次读取，接收者也知道是否激活。这个实验的比例恰为 \(\ell_e\lambda_{\rm FK}(q)\)。逐边替换时每一步都条件在其余所有仪器上，故整个实验对每个 \(P\) 的解释方差递增。新实验中，FK 闭边去掉该耦合，开边将端点等同，全部预后验仍铁磁。若读取一条未查询的原边，单位激活概率的条件方差增量为 \(p\,c(P,e)^2/[4q(1-pq)]\)，其中 \(q\ge1/2\)。乘上 \(\ell_e\)，再用前一段的同号鞅比较和 (1b)，仍得 (1a) 中的 \(C_m r_e^2\) 预算。硬等同可收缩其端点，或由有限正耦合取极限。实际出现的负键不参与铁磁比较。[原二元仪器的判据及逐边替换 (5)–(7)](radial-bond-information.md)

固定倍窗口还可利用原纯磁平方的更强热导估计。将 \(Y\) 选为盖住全部测试的正平台包络，则
\[
 \sum_{e\in\mathcal B}\operatorname{Cov}_\mu(Y^{4m},B_e)
       \le C_{m,f,\mathcal B}\chi_R \sqrt{D_R}\,
                          [1+\log^+(1/D_R)]^{2m-1}.                  \tag{1d}
\]
已有的纯 (6a) 给 \(\operatorname{Cov}_\mu(Y^2,\sum B_e)\le C\chi_R\sqrt{D_R}\)。在纯 FK 态令 \(U=\min(W_{4m},M^{2m})\)，\(M\ge1\)。一次合并若使 \(U\) 增长，合并前 \(W_2\le M\)（因为 \(W_{4m}\ge W_2^{2m}\)），而合并后 \(W_2\le2M\)。由上述矩增量，\(C_mM^{2m-1}W_2-U\) 对所有开边递增。FK 关联把 \(\operatorname{Cov}(U,\sum\omega_e)\) 上盖成 \(C_mM^{2m-1}\operatorname{Cov}(W_2,\sum\omega_e)\)。由条件 Jensen 和纯 Wick 界，\(E e^{cW_2}\le\mu e^{cY^2}\le C\)，且 \(W_{4m}\le C_m W_2^{2m}\)。因此截去部分的 \(L^2\) 范数至多 \(C_m e^{-c_mM}\)。给定自旋后开边相互独立，故 \(\operatorname{Var}\sum\omega_e\le C[N+\operatorname{Var}_\mu\sum B_e]\le C\chi_R^2\)。取 \(M=C_m[1+\log^+(1/D_R)]\)，再用前述物理热导与 FK 协方差相差常数 \(2/p\) 的恒等式，给出 (1d)。[原磁平方的热导 (6a)](dynamic-wick-square.md)

### 同时公开无限远处的所有报告

令 \(Q=Q_{LR}\)，\(L\) 至少为紧支撑测试半径的两倍，\(\mathcal I\) 为两端都在 \(Q\) 内的边。盒外乃至跨边上的可靠度可任意指定在 \([0,r_F]\) 内，甚至可直接揭示所有外部 FK 边。对整张无限格的全部报告有
\[
 \operatorname{Var}_y(\nu_y P)
 \ \le\ C_{m,f}\frac{[\log(2+L)]^{2m-1}}{L}
       + C_{m,f}L^3\,\chi_R D_R^{\alpha/2}
                                 \sup_{e\in\mathcal I}r_e^2.           \tag{1c}
\]
特别只要对每个固定 \(L\) 都有第二项趋零，取记录极限以后再令 \(L\to\infty\)，就得到全格的确定后验极限。此处可以直接取得 \(r_e=r_R\) 齐次于整个无限格。令 \(z=r_R^2\chi_R D_R^{\alpha/2}\)，选 \(L\asymp z^{-1/4}\) 给全格预测方差上界 \(C_{m,f}z^{1/4}[1+\log(1/z)]^{2m-1}\)（\(0<z\le1/2\)）。使用 (1d) 的固定 \(L\) 版本，条件又可放宽到 \(r_R^2\chi_R\sqrt{D_R}[1+\log^+(1/D_R)]^{2m-1}\to0\)。例如 \(r_R^2\chi_R D_R^{1/2-\delta}\to0\) 对任一固定 \(0<\delta<1/2\) 即够所有固定阶同时集中。

先将各仪器作上述逐边比较，再揭示 \(\mathcal I^c\) 的比较仪器报告，记作 \(\mathcal Y_{\rm out}\)。在任意有限组这样的报告上，铁磁后验从下支配将 \(Q\) 完全切出的纯自由盒对每个自旋单项式的期望，这是逐键 GKS。取有限报告和外盒的极限即可用于全部外部报告。记 \(\mu_Q^0\) 为上述自由盒态。对带号的 \(P\)，展开各项并用正包络，可得
\[
 \left|E[P\mid\mathcal Y_{\rm out}]-\mu_Q^0 P\right|
 \le E[Y^{2m}\mid\mathcal Y_{\rm out}]-\mu_Q^0Y^{2m}.
\]
右侧非负，平均恰为 \(\mu Y^{2m}-\mu_Q^0Y^{2m}\)。纯态六面镜像估计给 \(0\le\mu Y^2-\mu_Q^0Y^2\le C_f/L\)。具体地，两个源点到各镜像点的距离均为 \(O(LR)\) 且下界为 \(cLR\)，滑动红外界与轴向单调性给镜像二点至多 \(C\chi_R/(LR^3)\)，再对两枚归一源求和。[自由盒镜像的原电流证明 (39)–(54)](https://arxiv.org/html/2011.02814#S3) · [原三维的归一化截取](thermal-window.md)

在 FK 的体积单调耦合中，无限态在源支撑上诱导的簇划分比自由盒划分粗。沿逐个合并的路径，前述矩增量给
\[
 0\le W_{2m}^{\infty}-W_{2m}^{Q}
       \le C_m(W_2^{\infty}-W_2^Q)(W_2^{\infty})^{m-1}.
\]
在 \(W_2^\infty\le K\log(2+L)\) 上，以 \(E(W_2^\infty-W_2^Q)\le C_f/L\) 控制右端。在补集上使用 \(0\le W_2^\infty-W_2^Q\le W_2^\infty\) 与其统一指数尾并取足够大 \(K\)。故 \(\mu Y^{2m}-\mu_Q^0Y^{2m}\le C_{m,f}[\log(2+L)]^{m-1}/L\)。外部预测的非负上界 \(V=E[Y^{2m}\mid\mathcal Y_{\rm out}]-\mu_Q^0Y^{2m}\) 满足 \(\|V\|_q\le C_{m,f}q^m\) 对 \(q\ge1\) 成立，由条件 Jensen 及纯 Wick 界得到。以 \(q\) 随阈值选取，便有 \(\Pr(V>v)\le C_m e^{-c_m v^{1/m}}\)。在 \(v=K_m[\log(2+L)]^m\) 截断，得到 \(EV^2\le C_{m,f}[\log(2+L)]^{2m-1}/L\)。

现在再依次揭示内部边。之前揭示的外部边数无论有多少，(1a) 证明中的 \(E\,c(Y^{4m},e)\le\operatorname{Cov}_\mu(Y^{4m},B_e)\) 仍成立。对外部先取有限集并作 \(L^2\) 鞅极限即可。故全部内部条件平方增量仍由 (1a) 的第一行支付。以 \(O(L^3)\) 个格距 \(R\) 盒覆盖 \(\mathcal I\)，将每条边分给一盒。平移不变性、GKS 和 (1) 给各盒键和的标准差至多 \(C\chi_R D_R^{\alpha/2}\)。用三角不等式后取与 \(Y^{4m}\) 的协方差，就得 (1c) 的 \(L^3\) 内部项。若在每个固定 \(L\) 改用 (1d)，可用更强的缺陷因子，常数此时依赖 \(L\)。

奇阶条件矩由共同翻号精确为零。有限多个固定紧支撑测试的各阶条件矩由 (1a)、(1c) 集中。任意原切线的每个线性探针都由纯 Wick 界继承次高斯矩控制，所以有限维律由矩确定，这一步亦适用于非高斯切线。由 \(E\,\nu_y=\mu\)，原场的紧性也给随机条件律的紧包含性。例如对每个 \(\epsilon>0\) 选原场紧集使其外部平均质量小于 \(\epsilon^2\)，则条件质量超过 \(\epsilon\) 的概率至多 \(\epsilon\)。取可数分离测试的对角子列和矩确定性，任何随机概率律的极限都等于所取原切线的确定律。这也给多个真实后验副本的联合结论。特别在 \(r_R=o(\chi_R^{-1/2})\) 时，任意原切线均有这个全格后验传递，无须 Binder 衰减假设。式 (1a)、(1c) 控制真实磁化平方与跨窗连通协方差在不同报告之间的波动。

在既有高可靠度解码所覆盖的另一端，若原场趋于 \(\Phi\)，全格随机后验场律与原场联合趋于 \((\tfrac12\delta_\Phi+\tfrac12\delta_{-\Phi},\Phi)\)。确实，已有解码使每个有界连续偶柱函数的后验均值与真实读数之差趋零，奇柱函数的后验均值则由翻号对称精确为零。随机测度的紧性与上段相同。故在高斯化子列上，任意多个真实后验副本的联合极限为 \((\epsilon_1\Phi,\ldots,\epsilon_k\Phi)\)，\(\epsilon_j\) 为额外独立公平符号。高可靠度的跨窗连通协方差收敛到随机乘积 \(\Phi(f)\Phi(g)\)，弱观测下 (1c) 给其收敛到确定的 \(E[\Phi(f)\Phi(g)]\)。方差一磁化平方对应的两种极限分别为 \(\chi_1^2\) 及常数一。这个推论只使用已有高可靠度恢复界和本节的弱强度估计。[高可靠度全偶场恢复 (7)–(8)](radial-energy-decoder.md)

## 精确区块计数在 Harris 尺度上的信息

将区域中的一组边分为 \(K\) 个互不相交的窗口，每窗边数 \(m_j\asymp N/K\)。令 \(C_j\) 为该窗 \(y_e=+1\) 的数目，\(k_j\) 为 \(B_e=+1\) 的数目。若 \(0\le r<1\)，则
\[
 E\big\|\mathcal L(\sigma\mid C_1,\ldots,C_K)-\mu\big\|_{\rm TV}
 \le \frac{C r}{\sqrt{1-r^2}}
        \left(K\sqrt{J_R}\,d^{\alpha/2}
                        +\frac{K^{3/2}}{\sqrt N}\right).              \tag{2}
\]
左端针对整个自旋构形。保留全部计数的奇偶性及其任意联合事件都适用。特别在 \(r_R\le A/\sqrt{J_R}\) 时，固定个数窗口的误差为 \(O_A(d^{\alpha/2}+\chi^{-1})\)。亦可让 \(K\) 增大，只需 \(K d^{\alpha/2}+K^{3/2}/\chi\to0\)。对上述无界磁读数，截断或 Cauchy–Schwarz 给 \(E|E[\nu_y F\mid C]-\mu F|\le C_F\) 乘以 (2) 右端的平方根。

确实，给定整个 \(\sigma\)，第 \(j\) 个输出为 \(k_j\) 枚成功率 \((1+r)/2\) 与 \(m_j-k_j\) 枚成功率 \((1-r)/2\) 的独立币之和，各窗独立。将一枚币的类型翻转，所得两个计数律的 TV 等于 \(r\|\mathcal L(S+1)-\mathcal L(S)\|_{\rm TV}\)，\(S\) 为其余币之和。至少半数余币具有同一成功率 \(p\)。抽出这部分二项和，利用卷积收缩和二项律的单峰性，平移 TV 至多为其最大原子，后者至多 \(C/\sqrt{m_j(1-r^2)}\)。对 \(m_j\le2\) 调大常数即足够。令每窗的参照类型数为离 \(\mu k_j\) 最近的整数。沿类型数逐一比较，以得到的确定乘积律 \(\pi\) 作参照，积上 TV 小于单窗 TV 之和。由 GKS，
\[
 \sum_j \operatorname{Var} k_j
     \le \tfrac14\operatorname{Var}_\mu\sum_{e\in\mathcal B}B_e .
\]
平均 \(|k_j-k'_j|\)，使用 Cauchy–Schwarz 与 (1)，即得 (2) 右端对 \(\|\mathcal L(\sigma,C)-\mu\otimes\pi\|_{\rm TV}\) 的界。将 \(\pi\) 换成真实计数边缘至多再花因子二。这个估计没有将整数观测替换成正态近似。式 (2) 只给全仪器后验在区块计数上的条件期望。精确的边位置和跨块回路仍属于全仪器数据。

全格原始报告在此强度的缺口可直接量化。在 \(r_R^2\asymp1/J_R\) 处，(1d) 对二次磁源使用的无对数因子成为 \(\sqrt{D_R}/h_R\)。原硬自旋的 \(D_R\ge c_\varphi h_R\) 及 \(h_R\to0\) 使这个因子发散。故 (1d) 本身只能到达较弱的逐键强度。若要证明所有未经处理的原始报告在 Harris 尺度仍不改变高斯切线，还需把单边已揭示环境中的热导平方进一步压低，或者证明相反的下界。[硬自旋的 Binder 下界](thermal-window.md)

## 实际后验中的局域温度反馈

让每条边按其附近半径 \(\ell\) 内的全部原始报告选择实数 \(a_e(y)\)，每条边可用不同规则。假设
\[
        e\in\mathcal B,\qquad |a_e(y)|\le A/\chi,                    \tag{3}
\]
其余边的改动为零。固定读数 \(y\) 后，把实际后验重加权为
\[
 \nu_y^\theta(d\sigma)=
       \frac{\exp(\theta H)\nu_y(d\sigma)}{\nu_y e^{\theta H}},
 \qquad H=\sum_e a_e(y)B_e(\sigma),\quad |\theta|\le1 .
\]
有限体积的边耦合正是 \(J_e(y)+\theta a_e(y)\)。在无限体积上直接用这个有限支撑的密度定义。对一切 \(0\le r\le1\)，有
\[
 \begin{split}
 E_y|\operatorname{Cov}_{\nu_y}(F,H)|
        &\le C_{F,\ell} A d^{\alpha/2},\\
 E_y\sup_{|\theta|\le1}|\nu_y^\theta F-\nu_y F|
 + E_y\sup_{|\theta|\le1}\|\nu_y^\theta-\nu_y\|_{\rm TV}
        &\le C_{F,\ell} A d^{\alpha/2}\qquad(0\le A\le a_0).        \tag{4}
 \end{split}
\]
导数一式允许任意 \(A\)。第二式中的常数 \(a_0>0\) 取决于窗口、严格记录常数及固定半径 \(\ell\)。允许在看完全部 \(y\) 后再选脉冲幅度 \(\theta\)。所有 \(y\) 上的后验自身可以强烈涨落，(4) 控制同一份完整报告上真实温度改变造成的差。各式也适用 \(r>\tanh\beta_c\) 出现负键时。

先看一个逐边可核的 Nishimori 恒等式。若 \(a_e(y)=s_e+t_e y_e\) 且 \(s_e,t_e\) 确定，则
\[
 H=\sum_e s_e B_e(\sigma)+\sum_e t_e n_e,\qquad
 \operatorname{Var}H
   =\operatorname{Var}_\mu\sum_e s_eB_e
                           +(1-r^2)\sum_e t_e^2 .                    \tag{5}
\]
纯模型与仪器误差恰好独立，即使两种脉冲作用在同一条边。总方差公式给 \(E_y\operatorname{Var}_{\nu_y}H\le\operatorname{Var}H\)。与 \(E_y\nu_y F^2=\mu F^2\) 一起给出 (4) 的导数界。以下把它推广到任意有界局域规则。

### 用纯键协方差控制有符号局域函数

设 \(T,U\) 是两个有限物理边集，\(P(B_T),V(B_U)\) 为任意实函数，允许两集合重叠。铁磁零场纯态满足
\[
 |\operatorname{Cov}_\mu(P,V)|
 \le c_\beta^{|T|+|U|+2}\|P\|_\infty\|V\|_\infty
       \sum_{e\in T,\,b\in U}\operatorname{Cov}_\mu(B_e,B_b).        \tag{6}
\]
证明时将每条物理边以两条耦合 \(\beta_c/2\) 的平行边替换。这个多重图上的 Edwards–Sokal 构造有原自旋边缘。给定 \(\sigma\)，每种颜色的边指示量独立，成功率为 \(p(1+B_e)/2,\ p=1-e^{-\beta_c}\)。把 \(P\) 的多线性 Walsh 多项式取值在 \(2\omega_e^1/p-1\) 得 \(\widetilde P\)，把 \(V\) 同样取在第二种颜色得 \(\widetilde V\)。条件期望分别为 \(P,V\)，且给定整个 \(\sigma\) 条件独立。每个坐标的振幅至多 \(c_\beta^{|T|+1}\|P\|_\infty\)，例如直接逐项估计 Walsh 系数即可。若 \(P\) 最初仅定义在物理可行键型上，先对立方体的其余型作同一上界的任意延拓。[Edwards–Sokal 原构造](https://doi.org/10.1103/PhysRevD.38.2009)

对关联的 Bernoulli 场及任意坐标振幅 \(s_i,t_j\)，有
\[
 |\operatorname{Cov}(\widetilde P,\widetilde V)|
      \le \sum_{ij}s_i t_j\operatorname{Cov}(\omega_i,\omega_j).
\]
确实，\(\sum s_i\omega_i\pm\widetilde P\) 与 \(\sum t_j\omega_j\pm\widetilde V\) 均递增，对两组同号及异号取平均。多重图 FK 边满足 FKG。两种颜色间的协方差恰为 \(p^2\operatorname{Cov}_\mu(B_e,B_b)/4\)，在 \(b=e\) 时仍成立。这给出 (6)。

在实际种植联合律中先固定所有 \(n\)。此时 \(H\) 是固定半径的有界原键函数之和，每个求和项的幅度至多 \(A/\chi\)。由 (6)、扩大的窗口中每条边被覆盖有界次，以及 (1)，
\[
 \operatorname{Var}_\mu(H\mid n)\le C_\ell A^2d^\alpha .
\]
另一方面，\(m(n)=E_\mu[H\mid n]\) 改一枚独立误差只变 \(C_\ell A/\chi\)，只涉及 \(O(N)\) 枚币。独立坐标方差界给 \(\operatorname{Var}m(n)\le C_\ell A^2/J_R\)。于是
\[
   Z=H-E H,\qquad E Z^2\le C_\ell A^2d^\alpha .                     \tag{7}
\]
右端对实际后验中的方差与导数仍成立，证明与 (5) 相同。把每个求和项的最后一枚物理键 \(B_e\) 换为一，(7) 同样控制原始报告的任意局域非线性摘要。

### 有限正负脉冲的指数矩

定 \(v_0\ge 6\)。对足够小且固定的 \(A\le a_0(\ell,v_0)\)，有
\[
                       E e^{v_0|Z|}\le C_{\ell,v_0}.                 \tag{8}
\]
下面的证明也适用于每个站点局部升温与降温并存的脉冲。固定 \(n\)，在上述平行 FK 网络的一种颜色上多线性延拓 \(H\) 的各求和项，加起来记作 \(U\)。有 \(E[U\mid\sigma]=H\)，且 \(U\) 的第 \(b\) 坐标振幅有确定上界 \(q_b\le C_\ell A/\chi\)，仅 \(O(N)\) 项非零。记 \(L=\sum_b q_b\omega_b\)。对 \(v\ge0\)，分别将 FK 边律 \(\phi\) 乘上 \(e^{-vL}, e^{vU},1,e^{vL}\) 并归一。第一及最后的律可同时夹住中间两律。确实，FK 本身的条件开边比单调递增，\(e^{vU}\) 对单边条件比的因子介于 \(e^{-v q_b}, e^{v q_b}\) 之间。用共同的单边热浴币耦合四条链保持这种夹序，再取平衡即可。中间两构形即便互不可比，其 \(U\) 值之差仍至多为上下夹构形的 \(L\) 值差。因此
\[
 \left|\frac{d}{dv}\log\phi e^{vU}-\phi U\right|
       \le E_{vL}L-E_{-vL}L
       =\int_{-v}^{v}\operatorname{Var}_{sL}L\,ds .                  \tag{9}
\]
对 \(-U\) 同理。

线性倾斜 \(sL\) 后是另一个铁磁 FK 网络，其边耦合由
\[
  J_b(s)=\tfrac12\log\{1+(e^{2J_b(0)}-1)e^{s q_b}\}
\]
给出，\(|J_b(s)-J_b(0)|\le |s|q_b/2\)。平行边的耦合可相加。给定自旋后剩余开边独立，所以 \(\operatorname{Var}_{sL}L\) 至多为 \(C\sum q_b^2\) 加 \(C\|q\|_\infty^2\sum_{e,f}\operatorname{Cov}_{J(s)}(B_e,B_f)\)，边集为固定扩大窗口。Lebowitz 上界将后一个和界成 \(C\|G_{J(s),Q}\|_{\rm HS}^2\)。将每条改变的耦合统一向上增大 \(C_\ell v_0 A/\chi\) 支配这个二点矩阵。在纯耦合上进行这种局域非负加热，其对称邻接增量矩阵记作 \(K\)。压缩到 \(Q\) 后，Lebowitz 给 \(\dot G_t\le G_t K G_t\) 逐元成立。与 Riccati 解比较得 \(G_1\le G_Q(I-KG_Q)^{-1}\)，只要局部 Neumann 级数收敛。由有界度及 (1)，\(\|K G_Q\|_{\rm op}\le C_\ell v_0A\le1/2\)，故新 HS 范数至多 \(2\|G_Q\|_{\rm HS}\)。这些估计在自由有限盒先证，用原无限态的 \(G\) 支配自由有限盒的纯二点矩阵，再取自由极限即可。因此 \(\operatorname{Var}_{sL}L\le C_\ell A^2\) 对 \(|s|\le v_0\) 一致。[物理耦合的 Riccati 恒等式 (3)](interaction-interpolation.md)

两次积分 (9)，再用给定 \(\sigma\) 的 Jensen 得 \(\mu e^{v(H-m(n))}\le \exp(C_\ell v^2 A^2)\) 对正负 \(v\) 均成立。独立误差的有界差分给 \(E e^{v(m(n)-EH)}\le\exp(C_\ell v^2 A^2/J_R)\)。先固定 \(n\) 再平均便得 (8)。

最后，在每个实际后验里，
\[
 \nu_y^\theta F-\nu_y F
  =\frac{\nu_y[(e^{\theta Z}-1)(F-\nu_y F)]}{\nu_y e^{\theta Z}},
 \qquad (\nu_y e^{\theta Z})^{-1}\le\nu_y e^{|Z|}.
\]
利用 \(|e^{\theta Z}-1|\le |Z|(1+e^{|Z|})\)，在种植联合律上对 \(|Z|\) 用 \(L^2\)，对 \(|F|+\nu_y|F|,\ 1+e^{|Z|},\ \nu_y e^{|Z|}\) 各用 \(L^6\)。结合 (7)、(8) 与纯态磁矩即得 (4) 第二式。单位有界 \(F\) 的同一个逐报告上界给 TV，其中检验事件亦可随 \(y,\theta\) 选择。

另有一类允许看全格的反馈。设 \(\Gamma\) 是全体闭回路的报告乘积。逐回路相消给 \(\Gamma(y)=\Gamma(n)\)，从而 \(\sigma\) 与整份 \(\Gamma\) 独立。若 \(a_e\) 完全由 \(\Gamma\) 选择，可任意全局依赖，只需 (3)。固定几乎每个回路记录后，纯自旋的律仍为 \(\mu\)。以上确定脉冲的证明给 (4) 的条件版本，外层平均仅取给定 \(\Gamma\) 后其余报告的条件律。此处中心改作 \(\mu\sum a_e(\Gamma)B_e\)，它在固定 \(y\) 的重加权分子分母中相消。对既依赖附近原始边又依赖任意远处回路的规则，(7) 中独立币的方差步骤须另行控制。

## 标量随机量子化的真实路径

固定 \(r_0<1\)，让 \(r\le r_0\)。对 \(J_e(y)\) 和 \(J_e(y)+\theta a_e(y)\) 共用同一个严格最近邻标量构造，分别从各自真实平衡 \(\rho_y,\rho_y^\theta\) 运行加性噪声梯度扩散。若 \(\mathsf P_y^{[0,T]},\mathsf P_y^{\theta,[0,T]}\) 为所得路径律，则
\[
 E_y\sup_{|\theta|\le1}
 \|\mathsf P_y^{\theta,[0,T]}-\mathsf P_y^{[0,T]}\|_{\rm TV}
 \le C_{r_0,\ell}A\{d^{\alpha/2}+\sqrt{T/J_R}\}.                   \tag{10}
\]
在有限自由盒上，证明给整个实际路径的总变差界，纯热方差取该盒自身的数值。固定记录后耗尽自由盒，局部纯能量的方差趋于 (1) 的无限态数值。对无限态的给定报告，可直接以有限支撑的单站势之比倾斜它的条件标量平衡，并在任意有限时空投影上使用路径界。若预备平衡后即撤去脉冲，两个实验在时刻零后共用同一真实生成元，则路径项只余 \(C_{r_0,\ell}A d^{\alpha/2}\)，任意 \(T\) 均成立。[标量平衡、后验径向势与光滑热读数 (3)–(8)](scalar-radial-energy.md)

为证初值界，在固定 \(\sigma,y\) 后沿 \(\theta\) 微分条件模长律的对数，得 \(\sum_e a_e(y)(Q_e-B_e)\)。这里 \(\partial_{J_e}\log w_i=Q_e-\tanh J_e\)，而符号权的对应导数为 \(B_e-\tanh J_e\)。不同负责站点的中心读数在固定整个 \(\sigma\) 后两两正交，同站边数及读数一致有界。于是条件径向 Fisher 信息至多 \(C_{r_0}\sum_e a_e^2\le C_{r_0}A^2/J_R\)，对每个 \(\sigma,y,\theta\) 成立。沿路径积分平方根密度的 \(L^2\) 长度给条件 TV 至多 \(C_{r_0}A/\sqrt{J_R}\)。把这个界与 (4) 的硬符号 TV 相加，再用 (1)，给出整个标量平衡的初值界。

两组连续势有完全相同的边项，差异只在单站 \(\log w_i\)。由于热读数及空间导数在固定紧耦合区间一致有界，两个实际漂移之差的平方范数逐构形至多 \(C_{r_0}\sum_e a_e^2\)。共用同一初始律时，噪声 \(\sqrt2\,dW\) 的 Girsanov 熵至多 \(C_{r_0}TA^2/J_R\)。先分出初值 TV，再用 Pinsker 即得 (10)。这里 \(T\) 是扩散的真实时钟。特别在 \(d\to0\) 及 \(T=o(J_R)\) 时，持续施加 (3) 的温度反馈在整个受测路径上也趋于不可分辨。

同一个近邻扩散还有一个全格弱观测的路径极限。对磁源系数 \(a_i(f)=f(i/R)/\sqrt{V_R}\)，取标量构造中一枚固定的光滑奇磁端口 \(H_i(x_i)\)，其条件均值校准为 \(\sigma_i\)，记 \(A_R(f,x)=\sum_i a_i(f)H_i(x_i)\)。给定整个硬自旋构形后，不同站点的端口误差正交，同站端口及梯度一致有界。由 \(\sum_i a_i(f)^2\le C_f/\chi_R\) 得对每个实际后验平衡
\[
 E_{\rho_y}|A_R(f)-X_R(f)|^2\le C_{r_0,f}/\chi_R,\qquad
             |\nabla A_R(f)|^2\le C_{r_0,f}/\chi_R .                 \tag{11}
\]
将实际可逆平稳过程记为 \(x(t)\)。在长度 \(T\) 的区间取前向 Itô 鞅 \(M\)，以及反向平稳路径上同一函数的 Itô 鞅 \(\widehat M\)。两次 Itô 式相减使漂移积分抵消，得到 \(2(A_R(x(t))-A_R(x(0)))=M_t-\widehat M_T+\widehat M_{T-t}\)。两条鞅的二次变差都至多 \(C_{r_0,f}T/\chi_R\)，Doob 因而给
\[
 E_{\rho_y}\sup_{0\le t\le T}
      |A_R(f,x(t))-A_R(f,x(0))|^2\le C_{r_0,f}T/\chi_R.             \tag{12}
\]
此处先在有限平衡盒用平稳性反转，再取自由耗尽或直接使用无限平稳可逆扩散的局域鞅。[真实标量磁端口和站点间正交](radial-energy-decoder.md)

若 \(T_R=o(\chi_R)\)，在 (1c) 所得全格弱报告条件和给定的纯高斯化子列上，任意有限组光滑端口 \(A_R(f,x(tT_R))\) 的随机条件路径律在概率中弱收敛于 \(C([0,1])\) 的确定律。按该极限律先取一份纯高斯场，再令路径在这份抽样上保持常值。独立初始化并在给定同一报告后独立运行的若干实际后验扩散，联合趋于独立的这种常值高斯路径。对硬符号磁化，在任意固定时间组以及 \(L^2([0,1],dt)\) 路径拓扑仍成立，这是对 (11) 用平稳性再与 (12) 合并所得。在已有高可靠度区间，初值的极限则由同一份轨道 \(\{\Phi,-\Phi\}\) 指定，(11)–(12) 同样将其传到这些实际时间窗。

在任意严格记录上，若某个固定宏观磁平方或跨窗二点读数的实际后验，以概率至少 \(p>0\) 在一次 (3) 的脉冲后变化至少 \(\delta>0\)，则 (4) 强迫 \(D_R\ge c_{F,\ell}(p\delta/A)^{2/\alpha}\)。用 (2) 或 (10) 的归一化读数也得到相应的定量逆命题。要据此证明原三维临界场非高斯，仍需在无穷多个记录上证明其中一个响应有统一正下界。高可靠度恢复偶磁场所使用的全局解码本身并不给出这个热响应下界。
