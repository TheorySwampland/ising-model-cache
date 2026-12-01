# 单实数最近邻扩散与原自旋热浴的低谱时钟

2026-11-30，作者推导。对每站一个实数的精确符号表示，原速率一自旋热浴与标量 Langevin 扩散的所有小特征值按重数在体积一致的常数倍之内。对每个原磁化光滑读数，两种平稳运动在相同物理时差的均方增量可比。任意硬符号函数也有统一的全时间比较，扩散时差 \(T\) 对应热浴时差 \(T+\sqrt T\)。即使两个光滑端口的交叉损失在时间零处的各阶导数都消失，超过一个固定时间后，其交叉损失与原热浴磁化损失也同阶。证明允许任意固定的合法端口宽度、有界度和有界原键，包括有符号的键。常数依赖这些界和固定端口函数。所有时钟取原速率，不改变扩散漂移或布朗运动强度。[单实数边势、符号边际与相套端口](scalar-spin-diffusion.md)

## 幅度层的严格局部性

用 \(\eta_i=\operatorname{sgn}x_i,\ a_i=|x_i|\)，以 \(\nu\) 记半高斯。简记 \(f_{ie}(a_i)\) 为已复合半高斯分布函数的径向端口，\(d_{ij}=\tanh(J_{ij})\eta_i\eta_j\)。每站互异端口的任意子集乘积都有 \(\nu\)-均值一。固定全部符号后，任意站集 \(S\) 上的幅度边际相对 \(\nu^{\otimes S}\) 的密度精确为

\[
 \prod_{e=ij:\,e\cap S\ne\varnothing}
  \frac{1+d_{ij}f_{ie}^{S} f_{je}^{S}}{1+d_{ij}},\qquad
 f_{ie}^{S}=
 \begin{cases} f_{ie}(a_i),&i\in S,\\1,&i\notin S.\end{cases}           \tag{1}
\]

确实，对每个被积掉的站点把所有入射边因子展开，互异端口矩使其与把这些端口同时置一完全相同。不同无邻边的两组幅度在该条件律下独立。固定一部分幅度后再揭示某一站，对一组新站边际的改变也只经与这组站直接相邻的边发生。

写 \(S_0f(x)=f(\eta)\)，这是 \(L^2(\mu)\) 到 \(L^2(\rho)\) 的等距嵌入，\(P=S_0^*\) 即给定真符号取均值。以 \(D\) 为原标量扩散的非负生成元，\(H\) 为原热浴的非负生成元，其 Dirichlet 型记为 \(\mathcal E_D,\mathcal E_H\)。有体积和符号一致的幅度层 Poincaré 界

\[
             \|G-S_0PG\|_2^2\le A\,\mathcal E_D(G).                    \tag{2}
\]

一种证明还给条件对数 Sobolev 界。将图用至多 \(\Delta+1\) 种颜色正常着色，分颜色依次生成服从 (1) 的幅度。给定早先颜色，同色的待生站条件独立。其单站密度相对 \(\nu\) 为 \(\prod_{j\sim i}(1+b_j f_{ij})/(1+b_j)\)。其中已生邻点取 \(b_j=d_{ij}f_{ji}(a_j)\)，未生邻点取 \(b_j=d_{ij}\)。这个密度及其倒数一致有界，在固定尾区 \(a_i\ge M\) 还恰为一。由一个新的独立半高斯通过单调分位映射即可生成该站。尾区中分位映射为恒等映射。在 \([0,M]\) 上，实际 Lebesgue 密度有一致正下界，分布函数对各个先前邻点的导数也一致有界，因此逆函数微分给自身噪声和邻点方向的统一 Lipschitz 常数。每个输入和输出最多由固定条、长度至多 \(\Delta+1\) 的路径关联。整张三角映射的 Jacobian 行、列绝对和有统一上界，故它从独立半高斯乘积到真条件幅度律在欧氏距离下统一 Lipschitz。将乘积高斯不等式经绝对值映射和该映射传递，给出 (2) 以及
\(\operatorname{Ent}_{\rho(\cdot\mid\eta)}(G^2)\le 2A E[|\nabla G|^2\mid\eta]\)。

若另取很小的 \(\epsilon\)，可直接用 Dobrushin。改变一个 \(b_j\) 时，其归一因子之差为 \((b_j'-b_j)(f_{ij}-1)/[(1+b_j)(1+b_j')]\)。由 \(E_\nu|f_{ij}-1|\le2\epsilon\)，单邻点总变差影响至多 \(C\epsilon\)，选 \(\Delta C\epsilon<1\) 后即得条件热浴隙，再用单站半高斯的有界密度比。颜色构造可保留任意固定的原参数。[Dobrushin 条件下的谱隙](https://arxiv.org/abs/math/0611635)

## 从扩散读回原热浴

有以下两个体积一致的反向型估计，

\[
 \mathcal E_H(PG)\le B\mathcal E_D(G),\qquad
 \mathcal E_H\!\left(\sqrt{P(G^2)}\right)\le B\mathcal E_D(G).          \tag{3}
\]

固定 \(\eta_{\ne i}\)，令 \(W_i\) 是 \(i\) 的闭邻域。由 (1)，\(W_i\) 外的全部幅度与 \(\eta_i\) 条件独立，两种符号可先抽相同的外部。给定外部后，只在 \(W_i\) 里分别按两个符号条件律抽样。在 \(i\) 不固定符号、其余保留既定符号时，这个至多 \(\Delta+1\) 格的条件分布，相对于一个整高斯和其余半高斯乘积的密度及倒数有一致上界。因此其方差由 \(C E\sum_{j\in W_i}|\partial_j G|^2\) 上盖。

具体地，令 \(p=\mu(\eta_i=+\mid\eta_{\ne i})\)。两份局部样本可在给定共同外部后条件独立，记读数为 \(G_+,G_-\)。Jensen 或 \(L^2\) 三角不等式分别用于 (3) 的两个函数。对应的热浴条件方差均至多为 \(p(1-p)E(G_+-G_-)^2\)。给定外部，这又至多为符号未定的局部方差，由二元全方差分解即知。积分外部，再用每站至多属于 \(\Delta+1\) 个闭邻域，得 (3)。这一证明不对不可微的符号函数直接取导。

## 保持整份边际的局部平滑核

原端口在零附近全为零。取固定 \(d>0\)，使 \(|x_i|\le d\) 时该格所有入射边因子都为一。取光滑奇函数 \(r(x)=\sin\phi(x)\)，满足 \(r(x)=\operatorname{sgn}x\) 于 \(|x|\ge d\)，且 \(0\le r(x)\operatorname{sgn}x\le1\)。\(\phi\) 可取在两边为常数 \(\pm\pi/2\)。给定 \(x\)，独立报告均值为 \(r(x_i)\) 的符号 \(\zeta_i\)，置 \(Tf(x)=E[f(\zeta)\mid x]\)。

给定所有幅度，核心 \(\{|x_i|<d\}\) 内的站点在条件 Ising 图中是孤点。其真符号独立公平，又与其它符号独立。报告只在这些点通过对称二元通道，故给定幅度后仍保持整张符号律，特别有 \(\zeta\sim\mu\)。这份附加读数只依赖原连续坐标。三角映射、孤点和报告都不改变实际运行的扩散。

写 \(K=PT\)，令 \(\kappa=\nu([0,d])\)。条件于幅度与非核心符号，核心上的报告转移是各个 \(\gamma_i I+(1-\gamma_i)E_i\) 的乘积，其中 \(\gamma_i=r(x_i)\operatorname{sgn}x_i\)，\(E_i\) 刷新公平符号。乘积因子为可交换的正自伴收缩。因此在原自旋空间 \(0\preceq K\preceq I\)，并由 \(I-\prod K_i\preceq\sum(I-K_i)\) 给出

\[
 \langle f,(I-K)f\rangle\le C\kappa\,\mathcal E_H(f),\qquad
 \|Tf-S_0f\|_2^2\le2\langle f,(I-K)f\rangle,\qquad
 \mathcal E_D(Tf)\le C_1\mathcal E_H(f).                               \tag{4}
\]

第一式中，条件于真符号时每站核心概率由 (1) 上盖于 \(C\kappa\)。单位热浴的每项条件方差为 \(p_i(1-p_i)(\Delta_i f)^2\)，其中 \(\Delta_i f=f(\eta_{-i},+)-f(\eta_{-i},-)\)。有界度及有界原键给 \(p_i(1-p_i)\ge c>0\)。第二式是给定 \(x\) 的 Jensen 不等式。对于第三式，\(\partial_i Tf=\frac12 r'(x_i)E[\Delta_i f(\zeta)\mid x]\)。对各格平方积分，使用 \(\zeta\sim\mu\) 即得。\(T\) 保持 \(L^2\) 范数收缩、常数及源的空间支撑，\(P\) 对局部函数至多把支撑扩张一格。缩小 \(d\) 会降低 (4) 第一项费用，同时可能增大 \(C_1\)。

## 慢频段、积分时钟与熵时钟

记 \(P^D_\lambda,P^H_\lambda\) 为两生成元在 \([0,\lambda]\) 的谱投影。由 (2)–(4)，对任意 \(L>0\) 有

\[
 \begin{split}
 \|P^D_\lambda g-S_0P^H_L P P^D_\lambda g\|_2
        &\le \sqrt{A\lambda+B\lambda/L}\,\|g\|_2,\\
 \|(I-P^D_L)S_0P^H_\lambda f\|_2
        &\le (\sqrt{C\kappa\lambda}+\sqrt{C_1\lambda/L})\|f\|_2 .
 \end{split}                                                           \tag{5}
\]

第一行的幅度误差和硬自旋高频误差正交。第二行先经 \(T\) 光滑延拓再截高频。故频率趋零时，两种慢空间均可在另一系统中辨认，精度 \(\delta\) 需要 \(L\gtrsim\lambda/\delta^2\) 及 \(\lambda\ll\delta^2\)。对任意同一原自旋输入 \(f\)，用谱投影范数的对偶表述，(5) 还给出
\[
 \begin{aligned}
 \|P^D_\lambda S_0 f\|&\le \|P^H_L f\|+\sqrt{B\lambda/L}\,\|f\|,\\
 \|P^H_\lambda f\|&\le \|P^D_L S_0 f\|+(\sqrt{C\kappa\lambda}+\sqrt{C_1\lambda/L})\|f\| .
 \end{aligned}
\]
两边的平方均是该实际读数的带内自相关谱质量。

将有限盒的特征值从零起按重数排序。当扩散的第 \(j\) 个特征值 \(\lambda_j^D\) 满足 \(A\lambda_j^D<1\) 时，极小极大原理给
\[
 \lambda_j^H\le\frac{B\lambda_j^D}{1-A\lambda_j^D}.
\]
事实上 \(P\) 在整个此低空间保持至少 \(1-A\lambda_j^D\) 的平方范数。同理当 \(C\kappa\lambda_j^H<1\) 时，由 \(\langle S_0 f,Tf\rangle=\langle f,Kf\rangle\) 及 (4) 得
\[
 \lambda_j^D\le\frac{C_1\lambda_j^H}{(1-C\kappa\lambda_j^H)^2}.         \tag{6}
\]
第一式在上述阈值下也说明相应维数未超过硬自旋空间的维数。有限维连续盒的势是高斯势的光滑有界扰动，具有离散谱。于是谱隙以至全部趋零特征值的时间尺度均在两边传递。

对中心化 \(f\) 记 \(R_D(z)=\langle S_0f,(z+D)^{-1}S_0f\rangle\)、\(R_H(z,c)=\langle f,(z+cH)^{-1}f\rangle\)。对 \(z>0\) 有
\[
 \big[\sqrt{R_H(z,C_1)}-C\sqrt\kappa\,\|f\|_2\big]_+
       \le\sqrt{R_D(z)}\le\sqrt{R_H(z,1/B)} .                          \tag{7}
\]
在逆算子变分式中，用 \(P\) 压回得上端，限制到 \(Tg\) 得下端的 \(\|(z+C_1H)^{-1/2}Kf\|\)。因 \(0\preceq I-K\preceq C\kappa H\) 且 \(I-K\preceq I\)，有 \(\|(z+C_1H)^{-1/2}(I-K)f\|\le C\sqrt\kappa\|f\|\)，遂得 (7)。有限盒可令 \(z\downarrow0\)。这比较了指定读数的积分自相关，而不只是最慢特征值。若 \(\xi\) 满足 \(P\xi=0\)，(2) 和变分式还给 \(\langle\xi,(z+D)^{-1}\xi\rangle\le A\|\xi\|^2\)。

同一组核也比较 Gross 对数 Sobolev 常数。以 \(\operatorname{Ent}(g^2)\le 2\mathcal E(g)/\alpha\) 为约定，有
\[
              \alpha_D^{-1}\le C(1+\alpha_H^{-1}),\qquad
              \alpha_H^{-1}\le C(1+\alpha_D^{-1}).                      \tag{8}
\]
第一式对真符号作熵分解，条件幅度使用颜色映射所得对数 Sobolev 界，条件二阶矩平方根使用 (3)。反向由 \(\zeta\sim\mu\) 对 \(x\) 作熵分解。其条件报告独立，二元项对任意参数 \(p\) 满足 \(\operatorname{Ent}_p(a^2,b^2)\le (a-b)^2\)，可由 \(\log x\le x-1\) 及 \(p(1-p)(a+b)^2\le pa^2+(1-p)b^2\) 验证。张量化后条件熵至多 \(C\mathcal E_H(f)\)。令 \(p=(1+r)/2\)，有 \(p'^2/[p(1-p)]\le\|\phi'\|_\infty^2\)。对 \(\sqrt{E[f(\zeta)^2\mid x]}\) 逐格微分，用 \((a+b)^2/[pa^2+(1-p)b^2]\le[p(1-p)]^{-1}\) 及 \(L^2\) 三角不等式，即得其扩散能量至多为 \(C\mathcal E_H(f)\)。密度为零处可先在平方根内加正常数再趋零。这证明 (8)。

## 真实固定时差的两个读数

令 \(\mathcal L_A(F,T)=\langle F,(I-e^{-TA})F\rangle\)，即实际平稳均方增量的一半。独立取速率 \(z\) 的指数滞后时，这一量变为
\[
 D_A(F,z)=\langle F,A(A+z)^{-1}F\rangle
       =\inf_g\{\|F-g\|^2+z^{-1}\mathcal E_A(g)\}.
\]
将 (3) 及 (4) 分别代入这个变分式，有
\[
 D_H(f,Bz)\le D_D(S_0f,z)
       \le 2D_H\!\left(f,\frac{2z}{C_1+C_2 z}\right).                   \tag{9}
\]
其中 \(C_2\) 可取为 (4) 第二个平方误差系数的两倍。用 \(x/(1+x)\le1-e^{-x}\le2x/(1+x)\)，及频率作固定倍变化只改变 \(D_H\) 的固定倍数，便得
\[
 c\mathcal L_H(f,T)\le\mathcal L_D(S_0f,T)
                     \le C\mathcal L_H(f,T),\qquad T\ge1 .             \tag{10}
\]
这里 \(f\) 是任意硬自旋函数。硬符号的超短时钟不同，独立标准 OU 的单格符号损失就有 \(\sqrt T\) 量级。

取 \(Y=\sum_i c_i\eta_i\)，\(Y_b=\sum_i c_i H_b(x_i)\)，\(v_c=\sum_i c_i^2\)。容许任意实系数。其 \(P Y_b=Y\)，且 \(\xi_b=Y_b-S_0Y\) 满足 \(\|\xi_b\|^2\le Cv_c\)。另有 \(\mathcal E_H(Y)\asymp v_c\)，\(\|HY\|^2\le C v_c\)。后一式因 \(H\eta_i=\eta_i-E(\eta_i\mid\eta_{\ne i})\) 只读闭邻域，且与任一不读第 \(i\) 点的函数正交。谱 Cauchy–Schwarz 给 \(D_H(Y,z)\ge\mathcal E_H(Y)^2/(\|HY\|^2+z\mathcal E_H(Y))\)，故
\(\mathcal L_H(Y,T)\ge c\min(T,1)v_c\)。对一般 \(G\) 用 (3) 在 (9) 左侧得到 \(D_D(G,z)\ge D_H(PG,Bz)\)。结合 (10)、\(\mathcal E_D(Y_b)\le Cv_c\) 及幅度误差，便有
\[
       c\mathcal L_H(Y,T)\le\mathcal L_D(Y_b,T)
                    \le C\mathcal L_H(Y,T)\qquad(T>0).                 \tag{11}
\]
这将同一个真实时差用于两套运动。对方差归一的临界磁化，\(v_c\asymp1/\chi_R\)，谱 Cauchy–Schwarz 还给原热浴积分时钟至少 \(c\chi_R\)。由 (7) 及其后的隐藏幅度估计，标量扩散磁化的积分时钟与原热浴同阶。把同一扩散上的硬磁化换成任一光滑端口，它的积分协方差平方根至多改变 \(C/\sqrt{\chi_R}\)，对应相对误差 \(O(1/\chi_R)\)。

再用两个不同的端口 \(b,d\) 读同一磁源，设
\[
 L_{bd}(T)=E_\rho[Y_bY_d]-\langle Y_b,e^{-TD}Y_d\rangle_\rho .
\]
左边的零滞后项恰为 \(E_\mu Y^2\)。对于任一 \(P\xi=0\)，(2) 给 \(|\langle \xi,g\rangle|\le\sqrt A\|\xi\|\mathcal E_D(g)^{1/2}\)。用谱演算得到
\[
 \|P^D_\lambda\xi\|\le\sqrt{A\lambda}\,\|\xi\|,\qquad
 \|e^{-TD}\xi\|\le C T^{-1/2}\|\xi\| .
\]
展开两枚 \(\xi\) 并分配半群，利用 \(\mathcal E_D(e^{-TD}S_0Y)\le C\mathcal L_D(S_0Y,T)/T\)，得
\[
 |L_{bd}(T)-\mathcal L_D(S_0Y,T)|
 \le C\left[\sqrt{\frac{v_c\mathcal L_D(S_0Y,T)}T}+\frac{v_c}{T}\right].
                                                                         \tag{12}
\]
当 \(T\ge1\)，(10) 给 \(\mathcal L_D(S_0Y,T)\ge c v_c\)。因此 (12) 的相对误差至多 \(C/\sqrt T+C/T\)。超过一个只依赖固定端口及相互作用界的 \(T_0\) 后，交叉损失为正且与原热浴同一时差的损失可比。这个有限时结论也适用于导数支撑互相分离的相套端口，并允许域、尺度、磁源同时变化。

## 四点慢频带的分辨精度

给固定数目的磁化腿分配互异端口，写多项式 \(G\) 为这些腿的乘积或有限和，\(F\) 为相同硬自旋多项式。原互异端口矩给 \(PG=F\)。对归一化的固定非负光滑磁源及其有界线性组合，
\[
 \|G-S_0F\|_2\le C/\sqrt{\chi_R},\qquad
 \|P^D_\lambda(G-S_0F)\|_2\le C\sqrt{\lambda/\chi_R}.                  \tag{13}
\]
为证，每枚软腿与硬腿之差的全体固定 \(L^{2k}\) 范数至多 \(C_k\sqrt{v_c}\)。给定符号，将误差的 \(2k\) 次方按站点展开，只要一处误差端口恰出现一次，该处径向因子 \(f_b-1\) 就在每个边展开项中积分为零，即使其它站有重复标号。其余项每个站至少出现两次，故其绝对总和至多 \(C_k v_c^k\)。原磁化具有一致固定阶矩，逐因子替换即得第一式，第二式由 \(P(G-S_0F)=0\) 得出。两个归一化多项式的带内配对也因此至多改变 \(C\sqrt{\lambda/\chi_R}\)。

特别地，取一个三次扣除量与一个线性磁化，固定频率上限 \(\lambda\le C(\log R)^2/R^2\)。在 \(\chi_R/R^{3/2}\to\infty\) 的严格记录上，(13) 的误差为 \(o(D_R)\)，因为原硬自旋给 \(D_R\ge c\chi_R/R^3\)。因此以这一精度观察标量扩散内的四腿低频配对时，各种光滑端口与硬符号可以互换。要再把指定的有符号谱配对从扩散传到热浴，(5) 给出了扩张频带的代价。两套生成元的有符号交叉谱与同一客观滞后的四点函数仍须分别计算。[原热浴的四点频带](low-frequency-response.md) · [硬自旋的全尺度下界](thermal-window.md)

若把有界竖键作为额外一类端口，以上比较对每一份固定竖键同时成立，常数只读取预定的幅度上界及新的有界度。对真实重叠标签 \(h_i=s q_i^*+\sqrt{s}g_i\)，在 \(s\log N\to0\) 的窗内，\(\max_i|h_i|\le h_*\) 对任何固定正 \(h_*\) 以趋一概率成立。因而也可按真实标签条件化，在每层每站只有一个标量的规范中使用相同的低谱分辨界。这个传递保留条件热浴的慢频带，仍需在原动力中估计相应非线性系数以判定非高斯子列。[真实后验时钟与跨层响应](overlap-posterior-clock.md)

## 全部硬符号读数的短时换算

对每个 \(T>0\)、任意原自旋函数和任意有限盒，实际两时读数满足
\[
 c\mathcal L_H(f,T+\sqrt T)\ \le\
   \mathcal L_D(S_0f,T)\ \le C\mathcal L_H(f,T+\sqrt T).               \tag{14}
\]
例如 \(f\) 可取整个构形的任意事件指标，此时 (14) 比较两次真实观测结果不一致的概率。小时间的平方根来自扩散从宽 \(\sqrt T\) 的中性层穿过符号界面。

先令 \(T=r^2\)，其中 \(r\) 小于所有端口的共同中性半径，并取足够小。将 (4) 的平滑报告缩放到 \([-r,r]\)，其误差平方至多为 \(Cr\mathcal E_H(f)\)。第 \(i\) 格的导数平方可在给定其余坐标后积分。其条件密度相对标准高斯至多为 \(C\)。报告导数至多 \(C/r\)，支撑宽 \(2r\)，而其余报告的条件期望不读 \(x_i\)。所以 \(\mathcal E_D(T_r f)\le C r^{-1}\mathcal E_H(f)\)。将这两式代入 (9) 的变分证明，得 \(D_D(S_0f,1/T)\le C D_H(f,1/r)\)。

反向固定一种颜色 \(A\)，记录集合 \(M=\{i\in A:|x_i|<r\}\) 及全部不在 \(M\) 内的实坐标。给定记录，\(M\) 内的实数独立且服从 \((-r,r)\) 上的截短高斯，符号独立公平。截短高斯乘积的 Poincaré 常数至多 \(C r^2\)，可由均匀区间比较及张量化得到。记 \(V_A\) 为在这份记录后 \(S_0f\) 的平均条件方差。对任意 \(g\) 先减去它的条件均值，以三角不等式得
\[
 \sqrt{V_A}\le\|S_0 f-g\|+C r\sqrt{\mathcal E_D(g)},\qquad
            V_A\le C D_D(S_0 f,1/T).                                   \tag{15}
\]

令 \(K_A\) 是给定原符号先抽真实幅度，再独立重采 \(M\) 内公平符号所得的转移，\(V_A=\langle f,(I-K_A)f\rangle\)。给定全部原符号，(1) 使同一颜色的入核事件独立，其概率分别是
\[
 q_r\prod_{j\sim i}(1+\tanh J_{ij}\,\eta_i\eta_j)^{-1},\qquad
                            q_r=\nu([0,r])\asymp r .
\]
乘积指 \(i\) 的全部入射边。令 \(h_i=I-E_i\)，其中 \(E_i\) 为原自旋第 \(i\) 格条件期望。一次实际热浴的翻号概率为 \(e^{-\eta_i B_i}/(2\cosh B_i)\)，\(B_i=\sum_{j\sim i}J_{ij}\eta_j\)。因此在给定其它颜色后，\(K_A\) 精确为 \(\prod_{i\in A}(I-a_i h_i)\)，其中
\[
        a_i=q_r\cosh B_i\prod_{e\ni i}\cosh J_e,qquad
                           q_r\le a_i\le C q_r<1 .
\]
各 \(a_i\) 只读取其它颜色，且同色的热浴投影可交换。写 \(M_A=\prod_{i\in A}(I-q_r h_i)\)，即有 \(\langle f,(I-M_A)f\rangle\le V_A\)。

为将各颜色合成原连续时间热浴，令 \(p=q_r\)，依颜色顺序将所有单格算子 \(I-ph_i\) 各作用一次，记终态函数 \(g\)，第 \(j\) 步前的函数记为 \(g_{j-1}\)。以 \(D_j=\|h_jg_{j-1}\|\) 表示更新前的残差，此处按更新顺序编号。因 \(h_j\) 是正交投影，
\[
          (2p-p^2)\sum_j D_j^2=\|f\|^2-\|g\|^2 .
\]
更新 \(i\) 时其残差成为 \((1-p)D_i\)。以后与 \(i\) 不相邻的更新与 \(h_i\) 可交换，所以不会增大此范数。每个相邻更新至多增加 \(p D_j\)。于是 \(\|h_i g\|\le (1-p)D_i+p\sum_{j>i,\,j\sim i}D_j\)，平方后求和给
\[
           p\mathcal E_H(g)\le C_\Delta(\|f\|^2-\|g\|^2).
\]
再令 \(E=\sum_A\langle f,(I-M_A)f\rangle\)。各颜色是正自伴收缩，至多 \(\Delta+1\) 种。扫到任一颜色前，当前函数与 \(f\) 的距离至多为此前各 \(\|(I-M_A)f\|\) 之和，故 \(\|f-g\|^2\le C_\Delta E\)。每个颜色的平方范数损失是 \(\|(I-M_A^2)^{1/2}g_{\rm prev}\|^2\)。将 \(g_{\rm prev}\) 写成 \(f\) 加误差，并用 \(I-M_A^2\preceq2(I-M_A)\)，也得 \(\|f\|^2-\|g\|^2\le C_\Delta E\)。用这份 \(g\) 作原热浴的试探，(15) 遂给
\[
 D_H(f,1/p)\le \|f-g\|^2+p\mathcal E_H(g)
                  \le C_\Delta E\le C D_D(S_0 f,1/T).
\]
结合上界及指数时差与确定时差的标量双向不等式，即证充分小 \(T\) 的 (14)。剩下的有界时间区间用 (9) 换常数，\(T\ge1\) 已由 (10) 处理。这个证明只在小中性区中使用孤点条件律，实际扩散全程照常运行。

独立模型中，取 \(n\) 个自旋的奇偶乘积。其热浴自相关为 \(e^{-nT}\)，而实际标量扩散的硬符号自相关为
\[
 \left[1-\frac{2}{\pi}\arccos(e^{-T})\right]^n .
\]
后一式来自单对相关系数为 \(e^{-T}\) 的标准高斯，两份符号相异的角度占比为 \(\arccos(e^{-T})/\pi\)。当 \(n\) 大时，衰减到固定比例所需的扩散时间为 \(\asymp n^{-2}\)，原热浴时间为 \(\asymp n^{-1}\)。由此可见 (14) 的短时平方根也控制随体积加速的实际读数。
