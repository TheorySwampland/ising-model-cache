# 两份独立噪声下的重叠观测与低次读取

2026-11-30，作者推导。对两份原自由临界自旋的逐点重叠添加独立布朗观测。用一份共同外噪声和两份独立热信号可以下界两个有序热读数的无序协方差。所得估计只涉及**平均**条件响应向量，允许全阵列相对纯白的似然平方矩发散。对真正的原模型，任意全秩二次数据统计在去掉确定平移后都近于同一份独立噪声统计。任意全阵列三次多项式与宏观重叠的归一化相关也至多为 \(C(\sqrt t+t^{3/2})\)。尚待控制的是能依尺度改变次数的完整资料估计器。

## 平均条件响应的平方

取独立的原模型样本 \(\sigma,\tau\)，写 \(O_i=\sigma_i\tau_i,\ Y_\sigma=\sum a_i\sigma_i,\ a_i\ge0,\ EY_\sigma^2=1,\ F_i=\sum a_j G_{ij}\)。重叠律记为 \(\nu\)。以 \(A(O),A(-O)\) 分别表示给定重叠后 \((Y_\sigma+Y_\tau)^2/2,\ (Y_\sigma-Y_\tau)^2/2\) 的条件期望，置 \(f=A-1,\ k=1-A(-O)=-f(-O)\)。它们都递增，且
\[
    \langle f,k\rangle_\nu=D_R/2,\qquad
     \langle f,O_i\rangle_\nu=\langle k,O_i\rangle_\nu=F_i^2.
\]
这里均已居中。原四阶 Wick 界与条件 Jensen 给 \(\|f\|_2,\|k\|_2\le C\)。重叠律及其任意逐点实场倾斜都满足 FKG。[互补域上的条件方差及其零场配对](overlap-relaxation.md)

令 \(J\) 上盖观测窗内的 \(\sup_i\sum_jG_{ij}^2\)，严格记录可取 \(J\asymp\chi_R^2/R^3\)。取 \(\eta=\sqrt{t/J}\)，标准化终点为 \(Z=N+\eta O\)，\(N\) 为独立单位白噪声。记 \(Tf(z)=E[f(O)\mid Z=z],\ K=T^*T\)，内积使用各自的真实边际。对居中递增的 \(u\)，令 \(v(O)=-u(-O)\)，记 \(a_i(z)=\operatorname{Cov}(u,O_i\mid Z=z)\)。则
\[
    \boxed{\quad
     \Big(\eta^2\sum_i [E_Z a_i(Z)]^2\Big)^2
                 \le 4\|u\|_2^2\,\langle u,v\rangle_\nu .\quad}        \tag{1}
\]
后验相对 \(\nu\) 的密度正比于 \(e^{\eta z\cdot O}\)。所以 \(Tu,Tv\) 均递增，\(\partial_i Tu=\eta a_i\)，且 \(\langle u,v\rangle_\nu\ge\operatorname{Cov}_Z(Tu,Tv)\)。给定 \(N\)，再对两函数 \(Tu(N+\eta O),Tv(N+\eta O)\) 用一次原重叠的 FKG，得
\[
 \operatorname{Cov}_Z(Tu,Tv)\ge\operatorname{Cov}_N(U(N),V(N)),\qquad
 U(n)=E_O Tu(n+\eta O),\quad V(n)=-U(-n).
\]
右侧把两份热信号独立抽取，共享的是布朗噪声。把两份布朗噪声的相关降为 \(0\le r\le1\)，记相应协方差为 \(c(r)\)。由于 \(U,V\) 递增，高斯插值的一阶导数为非负梯度内积的期望，故 \(c(1)\ge c(r)\)。第一 Hermite 层的系数向量相同，等于 \(\eta E_Z a(Z)\)，其平方长度记为 \(b\)。从第二层起的总带符号贡献绝对值至多为 \(r^2\|u\|_2^2\)，由混沌正交性、Cauchy–Schwarz 和两次条件 Jensen 得到。于是 \(c(r)\ge rb-r^2\|u\|_2^2\)，取 \(r=b/(2\|u\|_2^2)\) 得 (1)。若 \(u=0\) 可直接处理。

该界可在资料与热样本交替后重复使用。\(K\) 是保序、自伴的正压缩，且与整体翻转交换。后验 FKG 及给定 \(O\) 后独立噪声的 FKG 先后给
\[
                     0\le \langle Ku,Kv\rangle_\nu
                        \le\langle Tu,Tv\rangle_Z\le\langle u,v\rangle_\nu .
\]
对确切的一次观测有 \(E_Z a_i(Z)=\langle(I-K)u,O_i\rangle_\nu\)。例如取 \(u=K^j f\)，任意 \(\|d\|_2=1\) 及 \(B_d=J^{-1/2}\sum_i d_i O_i\)，(1) 给
\[
   |\langle (I-K)K^j f,B_d\rangle_\nu|
          \le C D_R^{1/4}/\sqrt t,\qquad j=0,1,\ldots .              \tag{2}
\]
这里不需要控制观测密度。从 \(d_i=F_i^2/\|\,(F_l^2)_l\,\|_2\) 开始，原配对 \(\langle f,B_d\rangle=\|\,(F_l^2)_l\,\|_2/\sqrt J\) 在严格记录上有正下界。若 \(D_R\to0\)，则任何固定步数都不能清除该配对。将这些估计用于宏观重叠的完整重构见[重叠资料的重构判据](overlap-reconstruction.md)。

## 二次统计中的全部格点对

以下无需假定 \(D_R\) 的大小。写 \(Q_{ij}=G_{ij}^2=\nu O_iO_j,\ \|Q\|_{\rm op}\le J\)。任意实对称矩阵 \(M\) 均满足
\[
      \operatorname{Var}_\nu(O^{\mathsf T}M O)
                        \le C J^2\|M\|_{\rm HS}^2 .                    \tag{3}
\]
事实上令 \(a=G_{ij}G_{kl},\ b=G_{ik}G_{jl},\ c=G_{il}G_{jk}\)。GKS 与四点 Lebowitz 给 \(a\le S=\mu(\sigma_i\sigma_j\sigma_k\sigma_l)\le a+b+c\)。故两个重叠乘积的协方差 \(S^2-a^2\) 非负，至多为 \(2a(b+c)+2b^2+2c^2\)。涉及 \(b^2,c^2\) 的两对指标核，在 \(\ell^2\) 格点对上的算子范数至多为 \(J^2\)。对 \(ab\) 以 \(G_{ij}\) 作正 Schur 权，其带权行和为
\[
  \sum_{k,l}G_{kl}^2G_{ik}G_{jl}=(GQG)_{ij}
       \le\|G_{i,\cdot}\|_2\|Q\|_{\rm op}\|G_{\cdot,j}\|_2\le J^2.
\]
\(ac\) 同理，对 \(M\) 的系数先取绝对值即得 (3)。可限在原连通观测窗，或按正权支撑分开。

对任意 \(P(z)=c_0+b\cdot z+z^{\mathsf T}Mz\)，在同一噪声和真实信号上有
\[
 \|P(Z)-P(N)-\eta^2\operatorname{tr}(MQ)\|_2
                  \le C(\sqrt t+t)\sqrt{\operatorname{Var}_N P(N)} .  \tag{4}
\]
一次输入项 \(\eta b\cdot O\) 的方差至多为 \(t\|b\|^2\)，混合项 \(2\eta N\cdot MO\) 的方差至多为 \(4t\|M\|_{\rm HS}^2\)，纯输入二次项的中心化方差由 (3) 上盖。因 \(\operatorname{Var}_N P=\|b\|^2+2\|M\|_{\rm HS}^2\)，三角不等式给 (4)。迹平移可以很大，它与实际热样本无关。这也容许同时读固定数枚全秩统计，并在固定精度下对其作非线性后处理。

对一枚任意全秩二次统计，即使允许任意精度和 Borel 后处理，仍有
\[
 \left\|\mathcal L(O,P(Z))-
     \nu\otimes\mathcal L\big(P(N)+\eta^2\operatorname{tr}(MQ)\big)
                     \right\|_{\rm TV}\le C(\sqrt t+t)^{1/2}.          \tag{4a}
\]
固定 \(O\) 后，将 \(N\) 上的两枚标量多项式作比较。Kosov 对对数凹输入的定理给总变差上界 \(C(\|P_1-P_0\|_{L^2(N)}/\sqrt{\operatorname{Var}P_0})^{1/2}\)，常数与维数无关，其中 \(P_0=P(N)+\eta^2\operatorname{tr}(MQ)\)。对 \(O\) 平均并用 (4) 即得。常数统计可直接处理。这里的高斯输入只是独立读出噪声，原自旋的场律没有对数凹假设。[Kosov，定理 3.5](https://arxiv.org/abs/1812.02411)

## 三次估计器的累积量预算

令 \(B=Y_\sigma Y_\tau\) 或 \(B=\chi_R^{-1}\sum_l\psi(l/R) O_l\)，其中 \(\psi\) 是有界的固定窗函数。二者都在翻转单份热样本时变号，即使 \(B\) 还使用了重叠之外的信息，以下协方差恒等式仍然成立。对完整阵列上任意次数至多为三的多项式 \(P\)，
\[
 \boxed{\quad |\operatorname{Cov}(B,P(Z))|
               \le C_\psi(\sqrt t+t^{3/2})
                              \sqrt{\operatorname{Var}_{Z}P(Z)} .\quad} \tag{5}
\]
没有对多项式的秩、系数符号或空间分布作限制。对总次数至多四的估计器也适用，因为与 \(B\) 的协方差只读数据反演下的奇部分，此部分的次数至多三、方差不增加。设 \(\kappa(B,O^{\otimes k})\) 为带 \(B\) 的联合累积量张量。对任意有限次数的 \(P\)，矩与累积量的关系以及高斯分部积分分别给
\[
 \operatorname{Cov}(B,P(Z))=
     \sum_{k=1}^{\deg P}\frac{\eta^k}{k!}
        \langle \kappa(B,O^{\otimes k}),E\nabla^kP(Z)\rangle,\qquad
 \sum_{k\ge1}\frac{\|E\nabla^kP(Z)\|_{\rm HS}^2}{k!}
                      \le\operatorname{Var}_Z P(Z).                    \tag{6}
\]
第一式可对指数生成函数求系数，独立噪声对带 \(B\) 的累积量没有贡献。第二式是 \(E_O P(N+\eta O)\) 在独立高斯 \(N\) 各层上的等距与条件 Jensen。

对第一种 \(B\)，一阶张量为 \(F_i^2\)。令 \(a=F_iG_{jk},\ b=F_jG_{ik},\ c=F_kG_{ij},\ S=\mu(Y_\sigma\sigma_i\sigma_j\sigma_k)\)。独立两份物理自旋给
\[
                \kappa(B,O_i,O_j,O_k)=S^2-a^2-b^2-c^2.
\]
GKS 和四点 Lebowitz 给 \(\max(a,b,c)\le S\le a+b+c\)，于是绝对值至多为 \(2(ab+bc+ca)\)。严格记录上设 \(n\asymp R^3,\ \rho=\chi_R/n\)，有 \(F_i^2\le C\rho,\ n\rho^2\asymp J\)。例如 \(ab\) 的平方和至多为 \(C\rho^2\sum_k(\sum_iG_{ik}^2)^2\le C J^3\)。对第二种 \(B\)，先把 \(Y_\sigma,Y_\tau\) 都换成在 \(l\) 的各自自旋，再按 \(\chi_R^{-1}\psi(l/R)\) 求和。每个 \(F_iF_j\) 的位置由 \(\chi_R^{-1}\sum_l|\psi(l/R)|G_{li}G_{lj}\le C_\psi J/\chi_R\le C_\psi'\rho\) 支付。因此两种 \(B\) 的一阶张量平方和至多为 \(C J\)，三阶至多为 \(CJ^3\)，二阶由翻转为零。代入 (6) 即得 (5)。

## 一个空间块内允许任意阶

仍取 (5) 的两种宏观读数 \(B\)，写 \(u=t/J\)。将阵列任意分成不交的格点集 \(S\)，每个 \(p_S\) 可以是该块全部资料的任意平方可积可测函数。存在绝对小常数 \(a_0>0\)，只要每块的原单层协方差满足
\[
                       u\|G_S\|_{\rm HS}\le a_0 ,
\]
就有
\[
 \begin{split}
  |\operatorname{Cov}(B,\textstyle\sum_S p_S(Z_S))|^2
                   &\le C_\psi t\,\operatorname{Var}(\textstyle\sum_S p_S(Z_S)),\\
  \operatorname{Var}(E[B\mid Z_S])&\le C_\psi t |S|/n .              \tag{7}
\end{split}
\]
块内的点数、配置几何、精度和处理次数均可随尺度改变。以下证明仅在单块上换律，全阵列各高阶真空项不进入上界。

记 \(M_C=\mu\prod_{i\in C}\sigma_i\)，\(H_{S,u}^B(x)=E[B\exp(\sqrt u\,x\cdot O_S-u|S|/2)]\)，\(H_{S,u}=H_{S,u}^1\)，底测度 \(\gamma_S\) 为标准白高斯。对任意 \(C\subset S\)，
\[
 |E[B O_C]|^2\le C_\psi\rho^2 |C|^3\sum_{i\in C} M_{C\setminus i}^4,
                   \qquad O_C=\prod_{i\in C}O_i.                      \tag{8}
\]
偶数 \(C\) 时左端为零。奇数时使用单层 Wick 首腿不等式 \(\mu(\sigma_l\sigma_C)\le\sum_{i\in C}G_{li}M_{C\setminus i}\)，保留其余自旋的实际矩。对 \(Y_\sigma Y_\tau\)，先与正源求和，再对上述和的四次方用 Hölder 及 \(F_i^4\le C\rho^2\)。对宏观线性重叠，在 \(l\) 上加权以前先将该和平方，以 Cauchy–Schwarz 和 \(\chi_R^{-1}\sum_l|\psi_l|G_{li}^2\le C_\psi\rho\) 得到 \(|E[BO_C]|\le C_\psi\rho |C|\sum_{i\in C}M_{C\setminus i}^2\)，再平方即可。首腿不等式允许 \(l\) 与 \(C\) 中一点重复，此时该对角项已含全部所需矩。[原零场的 Wick 递推](saturation-pressure.md)

在独立的两份重叠上对高斯读数积分，精确得到
\[
 \|H_{S,u}^B\|_2^2=(\cosh u)^{|S|}
            \sum_{C\subset S}(\tanh u)^{|C|}(E[B O_C])^2 .
\]
代入 (8)，取出被标记的一点。对 \(u\) 充分小，\((k+1)^3(\tanh u)^k\le C(\tanh(2u))^k\)。因而上式至多为 \(C_\psi\rho^2 |S|u\, \|H_{S,2u}\|_2^2\)。未标记密度在参数 \(v\) 的平方范数为 \(E e^{v\sum_S O_i O_i'}\)，其正系数展开使用 \(M_C^4\)。逐项以 \(M_C^2\) 上盖，再用两份原自旋的 Wick 行列式，得
\[
           \|H_{S,v}\|_2^2
                 \le\det(I-v^2G_S^2)^{-1/2}.
\]
对 \(0\le v\le12u\)，局部块假设使该式一致有界。正向 OU 超收缩从 \(3u\) 降到 \(u\) 给 \(\|H_{S,u}^B\|_4^2\le C_\psi\rho^2 |S|u\)。反向 OU 从 \(12u\) 降到 \(2u\) 给 \(E_\gamma H_{S,2u}^{-2}\le C\)。具体地，Mehler 系数平方为 \(1/6\)，将指数 \(1/2\) 送到 \(-2\)。在 \(12u\) 处似然均值一、二阶矩有界，故其 \(1/2\) 阶准范数有正下界。[弱点似然的负矩换律](dipole-noise.md)

用两份独立白噪声 \(x,y\)，给定同一个 \(O\) 分别加上信号，它们的联合密度为 \(w(x,y)=H_{S,2u}((x+y)/\sqrt2)\)。以 \(H=H_{S,u}^B,\ p=p_S\) 记，\(\operatorname{Cov}(B,p(Z_S))=\frac12 E_{\gamma^2}[(H(x)-H(y))(p(x)-p(y))]\)，因为 \(E_\gamma H=0\)。用权 \(w\) 作 Cauchy–Schwarz。一因子 \(E_{\gamma^2}[(p(x)-p(y))^2w]/2\) 正是 \(E_O\operatorname{Var}_N[p(Z_S)\mid O]\)。另一因子由上述 \(L^4\) 界和 \(w^{-1}\) 的 \(L^2\) 界上盖。得到
\[
 |\operatorname{Cov}(B,p_S(Z_S))|^2
       \le C_\psi\rho^2 |S|u\,
                  E_O\operatorname{Var}_N[p_S(Z_S)\mid O].            \tag{9}
\]
给定全部 \(O\)，不交各块的读数独立，故右端条件方差之和不超过 \(\operatorname{Var}(\sum p_S)\)。求和再用 \(n\rho^2\asymp J\) 即得 (7)。其中第二式可对单块直接取 \(p=E[B\mid Z_S]\)。若各块函数都递增，给定 \(O\) 的独立坐标 FKG 也允许块相互重叠，此时第一式右端再乘 \(\sum_S|S|/n\)。

严格空间包络 \(G_{ij}\le C\rho[R/(1+|i-j|)]^p,\ p<3/2\) 给边长 \(\ell\) 的立方块 \(\|G_S\|_{\rm HS}\le C\chi_R(\ell/R)^{3-p}\)。因此 \(\ell/R\le c(\rho/t)^{1/(3-p)}\) 的全部不交块都可用于 (7)。在 \(p=1,\ \chi_R\asymp R^2\) 的标定中，此式给 \(\ell\asymp\sqrt{R/t}\)。这是对块尺寸的量纲示例，原记录可直接使用 (7) 的协方差条件。任何在 \(t_R\downarrow0\) 时确能恢复有非零方差 \(B\) 的估计器，都必须利用这些块之间的非加性相互作用。

## 两个任意局部读数之间的相关

设两块 \(S,T\) 在给定同一 \(O\) 后用独立噪声读取，允许 \(S=T\)。若 \(u(\|G_S\|_{\rm HS}+\|G_T\|_{\rm HS})\le c_0\)，则任意两个平方可积的块函数 \(p_S,p_T\) 满足以下最大相关界。奇偶是对各自整个数据符号反演而言，
\[
 \frac{|\operatorname{Cov}(p_S(Z_S),p_T(Z_T))|}
      {\sqrt{\operatorname{Var}(p_S)\operatorname{Var}(p_T)}}\le
 \begin{cases}
 C u\|Q_{ST}\|_{\rm HS}, &\text{两者都奇},\\
 C u^2\|G_{ST}\|_{\rm HS}^2, &\text{两者都偶},\\
 0, &\text{异奇偶}.
 \end{cases}                                                          \tag{10}
\]
其中 \(G_{ST}=(G_{ij})_{i\in S,j\in T}\)，\(Q_{ij}=G_{ij}^2\)。分母为零时协方差为零。

取 \(A\subset S,\ B'\subset T\)。把两份索引视为两列有标签的位置，即使两块重合。写 \(M_{AB'}=\mu(\sigma_A\sigma_{B'})\)。若两列都为奇数点，则
\[
 M_{AB'}\le\sum_{i\in A,j\in B'}G_{ij}M_{A\setminus i,B'\setminus j}.
\]
若两列均为偶数点，同一右端上盖 \(M_{AB'}-M_A M_{B'}\)。确实，在源为 \(A\triangle B',\varnothing\) 的两电流之和中，含奇数枚 \(A\) 标签的分量也含奇数枚 \(B'\) 标签。奇数情形必有这样的分量，偶数情形缺失其事件的权正是 \(M_A M_{B'}\)，由交换引理可见。在所需事件上选择跨列的一对标签并作交换，给出两式。若标签在同一物理点，直接用 \(G_{ii}=1\)。偶数式的每个余项还有两列奇数标签，可再用一次奇数式。[随机电流交换引理](https://doi.org/10.1007/s00220-019-03633-y)

在两块独立白底上取其联合似然减两个边际似然的乘积，取奇奇或偶偶部分。平方范数具有与 (8) 后相同的双子集展开，每一项的系数是 \((M_{AB'}^2-M_A^2M_{B'}^2)^2\)。奇奇时此项为 \(M_{AB'}^4\)。用上述跨列界的四次方，取出一对 \(i,j\)，代价至多为 \((|A||B'|)^3 G_{ij}^4\) 乘剩余矩四次方，再对跨对求和。偶偶时先用 \(M_{AB'}+M_A M_{B'}\le2\)，对截断差用两次跨列界，平方后取出两对，其权为 \(G_{ij}^2G_{kl}^2\) 乘剩余原矩平方及个数的固定幂。依照 (8) 后的方法把这些多项式个数因子吸入参数 \(2u\)，两个平方范数遂分别至多为
\[
                       C u^2 \sum_{S,T}G_{ij}^4,\qquad
                       C u^4\Big(\sum_{S,T}G_{ij}^2\Big)^2 .
\]
余下的正系数和仍由两份原自旋的行列式控制。两块有重合时，行列式使用包含两套格点标签的协方差。它的 Hilbert–Schmidt 范数至多为 \(\|G_S\|_{\rm HS}+\|G_T\|_{\rm HS}\)，因为 \(\|G_{ST}\|_{\rm HS}^2\le\|G_S\|_{\rm HS}\|G_T\|_{\rm HS}\) 由正半定 Gram 分解和迹 Cauchy–Schwarz 给出。先在 \(3u\) 处取平方范数，再作 OU 超收缩给 \(u\) 处的四阶范数。两边际似然的逆矩同 (9)。所以相对两个真实边际的乘积，奇奇、偶偶密度差的 \(L^2\) 范数至多为 (10) 的相应右端。与中心化的块函数乘积作 Cauchy–Schwarz 即得所称界。

例如在 \(O(R)\) 的体窗内用等格立方铺成不交块，各块体积 \(m\le\min(J^2,J/t)\)，取足够小的 \(t\)。这些块上的任意平方可积函数总和 \(P=\sum_S p_S(Z_S)\) 满足针对**任何**隐藏自旋读数的界
\[
           \operatorname{Var}_{\sigma,\tau}(E[P\mid\sigma,\tau])
                                      \le C t\,\operatorname{Var}(P). \tag{11}
\]
为证，设 \(g_S(O)=E_N p_S(N+\sqrt u O_S)\)。式 (10) 在两块相同或不同时均上盖 \(g_S,g_T\) 的协方差，先把每个函数拆为奇偶部分。因 \(\|G_S\|_{\rm HS}^2\le mJ\)，局部假设成立。奇部分的块系数矩阵 \((\|Q_{ST}\|_{\rm HS})_{ST}\) 行和为 \(O(J)\)。邻近的固定数个格用 \(\|Q_{ST}\|_{\rm HS}\le C\sqrt m\)，这是三维普通红外界 \(G(x)\le C/(1+|x|)\) 的四次方可和性。远格若中心距为 \(r\)，单项至多为 \(C m\rho^2(R/r)^{2p}\)，用 \(2p<3\) 作空间壳求和得 \(C n\rho^2\le C'J\)。偶部分的块系数矩阵 \((\|G_{ST}\|_{\rm HS}^2)_{ST}\) 行和至多为 \(mJ\)。故 \(\operatorname{Var}(\sum g_S)\le C(t+u^2mJ)\sum_S\operatorname{Var}p_S\le C't\sum_S\operatorname{Var}p_S\)。取 (10) 的同块界也得 \(\operatorname{Var}g_S\le C't\operatorname{Var}p_S\)。给定 \(O\) 各块噪声独立，\(\operatorname{Var}P\ge\sum_S(\operatorname{Var}p_S-\operatorname{Var}g_S)\)，即有 (11)。两两的相关界是在未给定其余资料时成立，若再条件于其它块，须重新控制对应的热态。

## 从有限次数到完整资料的限制

即使沿 \(D_R\to0\) 的假设列，直接将 (6) 第一式各阶的张量绝对值作 Cauchy–Schwarz，也不能得到可求和的一致级数。取正的宏观重叠 \(B=\sum w_i O_i,\ w_i=a_i/F_i\)，则 \(\sqrt J\|w\|_2\) 有一致正上下界。两份原磁化场若趋于独立的高斯切线，此重叠趋于 \(\sum_l\lambda_l Z_l Z_l'\)，其中 \(Z_l,Z_l'\) 独立标准高斯，\(\lambda_l\) 为加权零场协方差的特征值且 \(\lambda_1=1\)。可先投到有限空间方向，两个独立副本内积的平方尾由严格记录的 Hilbert–Schmidt 紧性支付。原重叠在零附近有一致实指数矩，故各固定阶矩亦收敛。[空间投影与重叠尾](layer-refresh.md) · [严格记录的重叠矩界](saturation-pressure.md)

极限对数矩母函数为 \(-\frac12\sum_l\log(1-\lambda_l^2z^2)\)。于是每个固定 \(k\) 阶序下 \(\lim_R\kappa_{2k}(B)=(2k-1)!\sum_l\lambda_l^{2k}\)。把 \(\kappa(B,O^{\otimes (2k-1)})\) 收缩到单位方向 \(w/\|w\|_2\)，仅这一宏观方向就给归一化 Hilbert–Schmidt 范数的下极限至少 \((2k-1)!c^{2k}\)，归一化因子是 \(J^{-(2k-1)/2}\)。因此 \(\sum_j (t/J)^j\|\kappa(B,O^{\otimes j})\|_{\rm HS}^2/j!\) 在先逐阶取极限后对任意 \(t>0\) 都发散。

同一枚观测投影在任何固定 \(t>0\) 下相对白高斯或同协方差高斯的似然也无一致的 \(1+\epsilon\) 阶矩。其子列极限为 \(N_0+c\sqrt t\sum_l\lambda_l Z_lZ_l'\)，其中 \(c>0\)，\(N_0\) 独立。该变量在某个有限实参数上的指数矩已发散，而相对于有界方差高斯的一致 \(L^{1+\epsilon}\) 密度界会由 Hölder 和下半连续给所有实参数处的有限指数矩。与此同时，单投影与其独立白噪声在 \(t\downarrow0\) 的总变差至多为 \(C\sqrt t\,E|B|\)，直接对一维高斯平移取混合即可。宏观重尾因此要求先处理该模或保留有符号抵消。完整阵列中跨越许多大块的非线性估计，是否仍能保留原标签的固定未解释方差，尚无结论。
