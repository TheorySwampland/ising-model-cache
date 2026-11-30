# 自由圆柱的最低磁权重与成对热迹

取临界满耦合自由圆柱 \(\Gamma_R\times\mathbb Z\)，其中 \(\Gamma_R=[-\lfloor MR\rfloor,\lfloor MR\rfloor]^2\)，\(M>0\) 固定。设 \(m\) 是格点单位的最低奇能量，\(o,\Omega\) 是奇、偶 Walsh 块的正单位 Perron 向量。记

$$
w_x=\langle o,Z_x\Omega\rangle,\qquad
J_R=\sum_{x\in\Gamma_R}w_x^2,\qquad
X_a=b_RR\sum_{x\in\Gamma_R}a(x/R)Z_x .
$$

在原 SQ 尺度，任一内部有正区域、非负、固定的光滑 \(a\) 都满足

$$
1\le J_R\le C_M R^2h_R,\qquad
c_{a,M}\frac{J_R}{R^2h_R}
\ \le\ |\langle o,X_a\Omega\rangle|^2\
\le C_{a,M}\frac{J_R}{R^2h_R}.
\tag{1}
$$

其中 \(h_R\) 是该尺度的原临界二点标度，\(b_R^2R^6h_R\asymp1\)。所以每个固定内块在最低奇态的磁谱权重至少为 \(c/(R^2h_R)\)。四枚分离内块都保留常数份额，等价于 \(J_R\) 与 \(R^2h_R\) 同阶。式 (7) 约束自由圆柱的全奇偶热迹，式 (10) 给两枚局域磁块的四点缺口下界。[SQ 归一化](ordered-packet-supply.md) · [先前的四块最低态公式](lowest-commutator.md)

## 半无限时间盒的磁余量

以下先固定任一有限连通截面，横向及纵向耦合为正。在物理转移 \(T/\lambda_0=e^{-H}\) 的 Walsh 基中写 \(\widehat o(S),\widehat\Omega(S)\)，取相应宇称上系数严格正的约定。取时间从零开始、首层只有半个横向耦合的半圆柱，记其自由态为 \(\langle\cdot\rangle_+\)，下标在这里表示正时间半轴。由转移边界向量为常数函数，

$$
\langle \sigma_S(0)\sigma_z(n)\rangle_+
=\frac{\langle S| e^{-nH}Z_z\Omega\rangle}{\widehat\Omega(\varnothing)},
\qquad
\langle\sigma_{S\setminus\{i\}}(0)\rangle_+
=\frac{\widehat\Omega(S\setminus\{i\})}{\widehat\Omega(\varnothing)}
\quad(i\in S,\ |S|\ {\rm odd}).
$$

在有限自由盒中，\(S\cup\{(z,n)\}\) 源电流的 \(z\) 分量必含至少一个 \(i\in S\)。在它与一份无源电流的并支撑上，对可能的 \(i\) 用并集界并交换 \(i,z\)，得到

$$
\langle \sigma_S(0)\sigma_z(n)\rangle_+
\le\sum_{i\in S}\langle\sigma_{S\setminus\{i\}}(0)\rangle_+
                 \langle\sigma_i(0)\sigma_z(n)\rangle_+ .
$$

先耗尽右时间端，再乘 \(e^{mn}\) 令 \(n\to\infty\)。\(w_z>0\)，可约去。定义自由时间端面振幅 \(\alpha_i=\widehat o(\{i\})/\widehat\Omega(\varnothing)\)。半圆柱二点由完整圆柱二点从上支配，二者的长时最低奇态系数分别是 \(\alpha_i w_z\) 和 \(w_iw_z\)，故

$$
\widehat o(S)\le\sum_{i\in S}\alpha_i\,\widehat\Omega(S\setminus\{i\}),
\qquad 0<\alpha_i\le w_i .
\tag{2}
$$

与 \(\widehat o(S)\) 相乘再求和。固定 \(i\) 后 \(S\ni i\) 的非负和由完整的 \(\langle o,Z_i\Omega\rangle\) 支配，得到

$$
1\le \sum_i \alpha_i w_i\le J_R .
\tag{3}
$$

此界对所有上述截面、耦合成立。\(J_R\) 还有直接的电流含义。给一份电流置源 \((z,-N),(z,N)\)，另加一份独立无源电流，记 \(K_N\) 为并图的源分量。一访交换式给

$$
\Pr((i,0)\in K_N)
=\frac{G_\Gamma((z,-N),(i,0))G_\Gamma((i,0),(z,N))}
        {G_\Gamma((z,-N),(z,N))}
\ \longrightarrow\ w_i^2
$$

于固定截面、\(N\to\infty\)。所以 \(J_R\) 正是长磁桥及其无源增广分量在中层访问点数期望的极限。该分量穿过中层也直接给 \(J_R\ge1\)。按 (1)，要支付最低态磁权重，它需要访问 \(\asymp R^2h_R\) 个点的期望量。回到临界 SQ 尺度，内部磁块的已有估计给 \(Rm\le C_M\)。每点有 \(w_i^2 e^{-Rm}\le G_\Gamma((i,0),(i,R))\le C h_R\)，给出 (1) 中的 \(J_R\) 上界。[奇谱上界](interior-cylinder-scale.md) · [交换引理](https://www.unige.ch/~duminil/publi/2016EMS_proceedings.pdf)

## 把最低态的切片质量送到每个内块

取中心方块 \(I_R=[-\lfloor MR/2\rfloor,\lfloor MR/2\rfloor]^2\)。\(w_x\) 对各坐标的绝对值单调不增。确实，以中心纵轴上 \((0,N)\) 为另一源，把 \(x\) 关于一个坐标面反射向中心，有限自由方盒的大侧反射比较使二点增大。再耗尽时间端，乘 \(e^{mN}\) 令 \(N\to\infty\)，并约去 \(w_0>0\)。故 \(\sum_{I_R}w_y^2\ge c_M J_R\)。以下证明对每个离横面至少 \(\delta R\) 的 \(x\)，

$$
\sum_{I_R} w_y^2\le C_{M,\delta}R^2 w_x^2 .
\tag{4}
$$

取固定小 \(\tau>0\)，\(2\tau<M/2\)。对任意非空 \(B\subset I_R\) 记 \(k=|B|\)，置 \(U=B\times[\lceil\tau R\rceil,\lfloor2\tau R\rfloor]\)。自由立方盒的内点下界及全格 SQ 包络给出

$$
c_{M,\delta,\tau}h_R\le G_\Gamma((x,0),v)\le C_{M,\tau}h_R
\quad (v\in U).
\tag{5}
$$

另对任一 \(w=(z,s)\in U\)，将三维 SQ 包络沿时间求和，再把 \(k\) 个平面点按距离排序，得

$$
\sum_{v\in U}G_\Gamma(v,w)
\le C_M h_R R^{3/2}\sum_{y\in B}(1+|y-z|_\infty)^{-1/2}
\le C_M h_R R^{3/2} k^{3/4}.
\tag{6}
$$

这里用到 \(\sum_{j\in\mathbb Z}(1+\max\{r,|j|\})^{-3/2}\le C(1+r)^{-1/2}\)。有限盒内距离至多 \(C_M R\)，超过 SQ 内包络距离的部分由轴向单调性支付，常数可依赖 \(M\)。[有限图镜面比较](critical-near-contact.md) · [内点二点下界及电流访问不等式 (2)](interior-point-correlation.md)

对从 \((x,0)\) 到 \((0,N)\) 的磁腿，用该访问不等式，权重为 \({\bf1}_{U}\)。先在固定 \(R,U\) 下令 \(N\to\infty\)。对 \(v=(y,j)\)，到晚端的二点乘 \(e^{mN}\) 后趋于 \(e^{mj}w_yw_0\)。分子的两个此类因子与分母的一个因子、左边的 \(w_0\) 正好匹配。由 (5)–(6) 得

$$
w_x\ge c_{M,\delta,\tau}
\frac{\sum_{(y,j)\in U} e^{mj}w_y}{R^{3/2} k^{3/4}} .
$$

分子在原访问式中是 \((\sum_{v\in U}G_\Gamma((x,0),v)e^{mj}w_y)^2\)，分母用 (5) 的上界和 (6) 后只保留一份 \(\sum e^{mj}w_y\)。特别地取 \(B=\{y\in I_R:w_y\ge u\}\)，得到

$$
w_x\ge c u\left(\frac{|B|}{R^2}\right)^{1/4}.
$$

将 \(2u|B|\) 关于 \(u>0\) 积分，用 \(|B|\le C R^2\min\{1,(w_x/u)^4\}\) 即得 (4)。时间段的厚度支付了这里的四次尾界。于是每个内点都满足 \(w_x\ge c\sqrt{J_R}/R\)。在 \(a\) 的内部正下界区至少有 \(cR^2\) 个格点，给 (1) 的源下界。其上界用 Cauchy–Schwarz 和 \(\sum_x a(x/R)^2\le C R^2\) 即得。

在 \(Rm\le1\) 时再取 \(n=\lceil1/m\rceil\)。全格滑动红外界给 \(G_\Gamma((i,0),(i,n))\le C R h_R/n\)。对 \(i\) 求和并保留最低奇态，得 \(J_R/(R^2 h_R)\le C Rm\)。在 \(Rm>1\) 时同一不等式由 (1) 成立。因此有原权重的最低态自动远离放缩零能量，无条件下界为 \(m\ge c/(R^3 h_R)\)。

对自由时间端面的奇本征态系数，若 \(\sum_i\alpha_i^2\le C/(R^2h_R)\)，则 (3) 给 \(J_R\ge cR^2h_R\)，(1) 支付全部固定内块的正份额。现有临界二点上界只给 \(\alpha_i^2\le C h_R\)。

## 一张时间圆的两重覆盖

以下用真空归一化的热迹。\(P(n)=\operatorname{Tr}e^{-nH}\)，\(A(n)=\operatorname{Tr}(F e^{-nH})\)，\(F\) 为整体自旋翻转，\(Z_e=(P+A)/2,\ Z_o=(P-A)/2\)。任取有限连通自由截面及整数 \(n\ge3\)，有

$$
A(2n)\le P(n)A(n)<P(2n).
\tag{7}
$$

\(P(n)\) 是周期时间配分函数除以 \(\lambda_0^n\)，\(A(n)\) 将一道时间接缝的耦合取负。证明右边时令 \(G=\Gamma\times(\mathbb Z/n\mathbb Z)\)，\(b_e\in\{0,1\}\) 指示时间接缝。两个长度 \(n\) 的副本与长度 \(2n\) 的双覆盖有相同的高温展开公因子 \(2^{2|V|}\prod_e\cosh^2\beta_e\)。两边把每条基图边上的已占据副本数固定为 \(f_e=0,1,2\)，其共同无符号边权是 \(\prod_e(\tanh\beta_e)^{f_e}\)。记 \(D=\{f_e=1\}, B=\{f_e=2\}\)。\(D\) 的每点度数为偶。

在未扭转的两张图中，用 \(x_e\in\mathbb F_2\) 表示单边放在哪一副本，\(B\) 中的边两边都占。顶点奇偶条件为 \(\partial x=\partial B\)。第二份接缝取负，故符号为 \((-1)^{\sum_{D} b_e x_e+\sum_{B}b_e}\)。若 \(D\) 有环路的接缝数为奇，在该环路翻换 \(x\)，符号成对相消。此种 \(f\) 对 \(P(n)A(n)\) 的贡献为零。

其余情形在 \(D\) 上可写 \(b_{uv}=h_u+h_v\pmod2\)。在双覆盖中沿单边跨接缝会换张。将每个顶点处的张号再按 \(h_v\) 翻换，单边两端就有相同张号，双边始终在两张各占一次。\(D\) 各点度数为偶，故局域重标号保持顶点偶度约束，给出两侧着色的双射。未扭转有符号和的符号在所有可行着色上恒为 \(\varepsilon_f=(-1)^{\sum_D b_e x_e+\sum_B b_e}\)。于是双覆盖的无符号贡献逐 \(f\) 支配它。

更具体地，在双覆盖实际无源高温奇边律中，给投影 \(f\) 打分。当 \(D\) 含奇接缝环路时计一，否则计 \(1-\varepsilon_f\)。分数在 \(\{0,1,2\}\)，其期望恰为

$$
1-\frac{P(n)A(n)}{P(2n)} .
\tag{8}
$$

还可统一地保留一根纵列。对各向同性矩形，写 \(q=\tanh\beta\)。在上述非负差中只收纵列与其余截面之间横键全部空的记录，双覆盖至多删去 \(8n\) 条边。除去高温公因子的正图偶边和每加一边至多乘 \(1+q\)，因为该边的开与闭之比为 \(q\) 乘原图端点二点。删边后，纵列对双覆盖偶边和、两个长度 \(n\) 的有符号乘积依次贡献 \(1+q^{2n}\)、\(1-q^{2n}\)。余图的有符号乘积由其双覆盖偶边和支配。由此

$$
1-\frac{P(n)A(n)}{P(2n)}
\ge \frac{2q^{2n}}{(1+q^{2n})(1+q)^{8n}}>0 .
$$

对任一有限截面，按单根纵列的实际横向度数调整删边数即得严格性。左边的 \(A(2n)\le P(n)A(n)\) 可从既有[双副本 Walsh 基](parity-gap-order.md)直接取迹。在两类标记都为奇的空间中，\((T/\lambda_0)^{\otimes2}\) 逐项非负，翻第二副本为无符号置换。该置换乘转移 \(n\) 步的迹非负，等于两份偶空间、两份奇空间反对称张量热迹之差，即 \([P(n)A(n)-A(2n)]/2\)。

记 \(\mathrm{Sym}_o(n)=[Z_o(n)^2+Z_o(2n)]/2\) 与 \(\mathrm{Alt}_e(n)=[Z_e(n)^2-Z_e(2n)]/2\)，对应奇空间的对称平方和偶空间的外平方。右侧严格差等于

$$
\mathrm{Sym}_o(n)-\mathrm{Alt}_e(n)
=\tfrac12[P(2n)-P(n)A(n)].
\tag{9}
$$

对完整的玻色 Gaussian Fock 转移，只要相应热迹存在，每个单粒子热因子 \(q\) 在 \(P,A,P(2n)\) 中的贡献为 \((1-q)^{-1},(1+q)^{-1},(1-q^2)^{-1}\)，故 (9) 的差精确为零。单根独立 Ising 时间列则给出 (8) 为 \(2q^2/(1+q^2)\)，\(q=(\tanh\beta_\tau)^n\)，随 \(n\) 指数衰减。严格差自身不足以把全圆柱热迹识别为原磁化场的 Fock 热迹。

## 用两枚局域磁块扣除其余奇谱费用

取 \(d\) 枚固定原归一化磁块，令 \(C_0,C_n\) 分别为等时、隔时 \(n\) 的磁 Gram 矩阵，\(C_0>0\)。将 \(C_0\) 化为单位阵、\(C_n\) 同时化为对角阵，所得切片变量记为 \(X_i\)，对角元记为 \(\rho_i\in[0,1]\)。若 \(C_0\) 有一致的正下界，此变换系数有界。圆柱上 \(E(n)=Z_e(n)-1\) 为非真空偶热迹，磁块的二粒子费用定为

$$
S_{\rm mag}(n)=\sum_{i\le j}\rho_i\rho_j,\qquad N_d=d(d+1)/2 .
$$

取 \(\epsilon\) 为四枚 \(X_i\) 的所有四阶累积量在时间布置 \((0,0,0,0)\) 及 \((0,0,n,n)\) 的最大绝对值。对每个有限盒有

$$
\epsilon\ \ge\
\frac{[S_{\rm mag}(n)-E(n)]_+}{N_d(1+N_d)} .
\tag{10}
$$

确实，以 \(Y_{ij}=(X_iX_j-\delta_{ij})\Omega/\sqrt{1+\delta_{ij}}\) 为列组成矩阵 \(Y\)。\(Y^*Y\) 与单位矩阵逐项相差至多 \(\epsilon\)。\(Y^*e^{-nH}Y\) 与对角元为 \(\rho_i\rho_j\) 的对角矩阵也逐项相差至多 \(\epsilon\)。每列垂直于真空且为偶，故

$$
S_{\rm mag}-N_d\epsilon
\le\operatorname{Tr}(Y^*e^{-nH}Y)
\le(1+N_d\epsilon)E(n).
$$

正缺口时 \(E(n)<S_{\rm mag}\le N_d\)，即得 (10)。由于 \(\rho_i\) 是奇转移在磁块子空间的压缩本征值，极小极大原理给 \(S_{\rm mag}\le\mathrm{Sym}_o(n)\)。再记 \(L_e(n)=[E(n)^2-E(2n)]/2\ge0\)。由 (9)，(10) 的分子取正部前精确等于

$$
S_{\rm mag}-E(n)
=\tfrac12[P(2n)-P(n)A(n)]+L_e(n)
-[\mathrm{Sym}_o(n)-S_{\rm mag}] .
\tag{11}
$$

最后一项是用实际磁腿之外的奇谱作证所付的费用。比如给系统张量上独立时间列会改变 (8) 的分数，而原有局域磁块间的四阶累积量完全相同。固定高温及黑暗通道都能在正的全迹差中出现。

可具体取同一偶形状的两枚互相反射、宽度固定但充分窄的分离内块 \(A,B\)。在小的固定正 \(n/R\) 下，两个对角磁腿大于交叉腿一个常数。近腿下界用 SQ 内增长与镜像误差，交叉的逐点二点至多 \(C_d h_R\)，两者按同一对空间形状及 \(b_R^2R^2\) 求和。因此两种反射宇称的 \(A+B,A-B\) 都有原权重，\(C_0\ge C_n\) 亦一致正定。分别归一后记为 \(X_+,X_-\)。\(Y_{+-}=X_+X_-\Omega\) 属于自旋偶、横向反射奇的空间，故 (10) 的单列版本可把 \(E(n)\) 换作这个子空间的热迹，\(S_{\rm mag}\) 换作 \(\rho_+\rho_-\)，分母换作 2。[任意两枚自由内块的行列式](pair-threshold-temperature.md)

同一切片上两块对易，所以这个偶向量正比于 \((A^2-B^2)\Omega\)。取互为相反数的整数中心，让 \(B\) 正好是 \(A\) 平移 \(d_R\) 后的形状，\(|d_R|\asymp R\)。在无限自由态中，同一源算符生成的向量是 \((1-U_{d_R})A^2\Omega\)。其横向总动量谱含因子 \(|1-e^{ik\cdot d_R}|^2\)，在 \(R|k|<\eta\) 的总质量至多 \(C\eta^2\)，由 SQ 平面四阶矩给 \(\|A^2\Omega\|^2\le C\)。固定有界能窗也保留此界。这个估计作用在全格实际向量上，有限自由截面只使用反射宇称。

取 \(n/R\to t>0\)。若 (10) 或这个反射奇版本有固定正缺口，经有界换基，可回到有限组固定的原磁块。有限子图的 \(-U_4\) 逐点由无限体积临界值支配，先取非负包络，再用 SQ 尖锐切片的平滑传递，便有同一无限体积原磁化场的非高斯子列。这里没有把有限盒最低态或单一动量本征态搬到无限空间。固定宽度比的圆柱自身方差若用于计算，仍须乘回[原方差份额的平方](interior-cylinder-scale.md)。当前能证明的 \(J_R\) 下界和 (8) 的严格性尚未支付 (11) 中的尺度一致净缺口。[自由子图的单向比较](embedded-cylinder-transfer.md) · [切片识别](sharp-time-trace.md) · [无限体积横向动量费用](transverse-momentum.md)

同一磁子空间在高斯反设下还逐阶约束热迹。设沿原 SQ 子列无限体积磁化场趋高斯，进一步取 \(\rho_{i,R}\to r_i\)。则

$$
\begin{aligned}
\liminf_R Z_e(n)&\ge\sum_{\alpha\in\mathbb N_0^d:\,|\alpha|\ {\rm even}}
                        \prod_i r_i^{\alpha_i},\\
\liminf_R Z_o(n)&\ge\sum_{\alpha\in\mathbb N_0^d:\,|\alpha|\ {\rm odd}}
                        \prod_i r_i^{\alpha_i}.
\end{aligned}
$$

确实，子圆柱的固定非负磁块在这两个时间层上的四阶累积量，由上面的尖锐层及单向比较趋零。随机电流的高阶 Wick 误差界用一份 \(-U_4\) 乘余下自旋矩控制每个固定阶误差。按各枚磁块的非负包络求和，余下矩由 SQ 切片矩上界支付。这给出两层圆柱磁变量的全部混合 Wick 矩，也适用于变换系数有界的 \(X_i\)。对有限组固定多重指标，以 \(\prod_i{\rm He}_{\alpha_i}(X_i)/\sqrt{\alpha_i!}\) 乘真空作列。其时间零 Gram 矩阵趋于单位阵，时间 \(n\) 的矩阵趋于对角元 \(\prod_i r_i^{\alpha_i}\) 的对角阵，由正态 Hermite 生成函数直接可得。分别按总次数的宇称取迹，再扩大有限指标集即得上述界。若各 \(r_i<1\)，两串和分别为 \(\big[\prod_i(1-r_i)^{-1}\pm\prod_i(1+r_i)^{-1}\big]/2\)。[逐点高阶 Wick 误差，式 (6.44)](https://arxiv.org/html/1912.07973v4#S6.SS3)

## 中段平稳轨道的边界熵

在[无源层的奇切口转移](stationary-odd-slab.md)上，令 \(K=L_o/\lambda_o\) 为除以自身 Perron 根的矩阵，\(\phi>0\) 为其单位向量，\(\pi=\phi^2\)，\(P(S,T)=K(S,T)\phi(T)/\phi(S)\)。两端取同一实际磁源 \(A\)，其右切口向量 \(v_A\ge0\) 使用[带磁化端点的原权重](magnetic-slab-response.md)。令总时间距为 \(n=2k+\ell+1\)。把前后各 \(k\) 层积分掉，记

$$
u_A=\frac{K^kv_A}{\|K^kv_A\|},\qquad
\pi_A=u_A^2,\qquad g_A=u_A/\phi .
$$

中间 \(\ell\) 层的平稳奇轨道律为 \(Q\)。实际 \(A\to A\) 磁桥在该段的轨道律 \(Q_A\) 相对它的密度为 \(g_A(S)g_A(T)/d_A\)，其中 \(S,T\) 为两端切口，\(d_A=\langle g_A,P^\ell g_A\rangle_\pi\le1\)。给定端点的内部边条件律相同。由于 \(S,T\) 在 \(Q\) 下边缘都为 \(\pi\)，得到

$$
D(Q\Vert Q_A)=D(\pi\Vert\pi_A)+\log d_A
\le D(\pi\Vert\pi_A).
\tag{12}
$$

对两条独立磁桥 \(A\to A,B\to B\) 相加，再按相同的条件律补全两份奇偶图。设平稳双轨道中“每个中段分量带偶数个入口标记”的概率为 \(p_\ell>0\)。相同中段事件在实际双磁桥中的概率 \(p_{\rm mag}\) 满足

$$
p_{\rm mag}\ge
\exp\!\left[-\frac{D(\pi\Vert\pi_A)+D(\pi\Vert\pi_B)+\log2}{p_\ell}\right].
\tag{13}
$$

这是将相对熵压到事件及补事件，使用二项熵至多 \(\log 2\)。中段发生该事件就已接通两个源分量。实际四点缺口因此至少为 \(2C_{AA}(n)C_{BB}(n)p_{\rm mag}\)。\(k/R,\ell/R\) 固定为正时，这两条原临界磁腿在 SQ 上都保有常数下界。若平稳事件有正份额，而两个单切口的反向相对熵有统一上界，就足以支付原磁化响应，也免去了估计整条奇链的谱隙。近临界小盒上测得的平稳概率仍缺无界尺度下界，实际切口的熵也没有得到常数上界。
