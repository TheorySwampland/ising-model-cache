# 条件自旋残差的原模型符号反例

本文件验证 [停时尺度比较](stopped-scale-response.md) 中实际尝试的点态定号为何失败。反例是最近邻 Ising 的有限自由诱导子图，全部计算使用原始自旋采样律。

## 1. 条件自旋残差没有所需的普适点态符号

在有限自由最近邻图上，固定一个与 \(x\) 不相交的非负远源 \(M\)。写
\[
 H_x=\sum_{z\sim x}F_z,\quad a_x=F_x/H_x,
 \qquad
 B_x=\tanh\!\left(\beta\sum_{z\sim x}\sigma_z\right)
                -a_x\sum_{z\sim x}\sigma_z.
\tag{S1}
\]
单点条件期望与 \(\langle B_xM\rangle=0\) 都是精确的。只要 \(y\ne x\) 且 \(M\) 不含 \(\sigma_x\)，就有
\[
 R_x(y):=\operatorname{Cov}(B_x\sigma_y,M^2)
 =\operatorname{Cov}(\sigma_x\sigma_y,M^2)
   -a_x\sum_{z\sim x}\operatorname{Cov}(\sigma_z\sigma_y,M^2).
\tag{S2}
\]
尝试用普适的 \(R_x(y)\le0\) 把归一化 DSS 核变成超调和函数失败。下面给出原始 Ising 测度下的严格反例，根的度数恰为六。

先取平面 \(3\times3\) 网格，顶点按
\(i=3u+v\leftrightarrow(u,v,0)\)、\(0\le u,v\le2\) 编号，所有距离一的边耦合相同。设
\[
 x=7=(2,1,0),\quad y=3=(1,0,0),
 \qquad M=\sigma_0+\sigma_1.
\]
近点都位于平面 \(u=1/2\) 右侧；两远源位于左侧。再加入三个只连根 \(x\) 的自由叶子
\[
 (3,1,0),\qquad(2,1,1),\qquad(2,1,-1).
\tag{S3}
\]
这是 \(\mathbb Z^3\) 的一个真实最近邻诱导子图。根有完整六邻居，叶子不改变任何旧自旋的边际相关。

以下为任意 \(t=\tanh\beta\in(0,1)\) 的解析计算。对原九点网格，记高温展开多项式
\[
 Z_A(t)=\sum_{E'\subset E:\,\partial E'=A}t^{|E'|}.
\]
每个偶相关为 \(G_A=Z_A/Z_\varnothing\)，重复的源按模二抵消。定义
\[
\begin{array}{ll}
 Z=1+4t^4+4t^6+7t^8,&
 A=1+t+3t^2-2t^3+3t^4+t^5+t^6,\\
 B=1+t+5t^2+9t^4-t^5+9t^6,&
 Q=1+2t^3+t^4+4t^5-2t^6+2t^7.
\end{array}
\tag{S4}
\]
枚举十二条边的奇偶边界，得到
\[
 \begin{split}
 f&:=Z_{70}+Z_{71}=t^2(1+t)^2A,\\
 s_f&:=\sum_{z\in\{4,6,8\}}(Z_{z0}+Z_{z1})=t(1+t)^2B,\\
 c&:=Z_{7301}Z-Z_{73}Z_{01}
      =t^3(1-t^2)^3(1+t^2)^2(1+2t^2+t^4+4t^6),\\
 s_c&:=\sum_{z\in\{4,6,8\}}(Z_{z301}Z-Z_{z3}Z_{01})
      =t^2(1-t^2)^3(1+6t^2+14t^4+22t^6+21t^8+16t^{10}).
 \end{split}
\tag{S5}
\]
由于 \(M^2=2+2\sigma_0\sigma_1\)，九点网格的
\(a_x=f/s_f=tA/B\) 且 \(R_x(y)=2(c s_f-f s_c)/(Z^2s_f)\)。整理 (S5) 得
\[
 R_x(y)
 =\frac{4t^8(1-t^2)^3(1+2t^2+5t^4)Q}{Z^2 B}>0.
\tag{S6}
\]
这里 \(B>0\)，而
\(Q=1+2t^3+t^4+2t^5(2-t)+2t^7>0\)。

加入 (S3) 的三个叶子后，每片叶子的 \(F\) 为 \(tF_x\)，与 \(\sigma_y\) 的平方读出协方差为旧根协方差的 \(t\) 倍。因此新的 \(a_x\) 为 \(a_x/(1+3ta_x)\)，而新残差为旧残差除以 \(1+3ta_x\)。于是六邻居根的精确结果是
\[
 \boxed{\displaystyle
 R_x(y)=\frac{4t^8(1-t^2)^3(1+2t^2+5t^4)Q}
                  {Z^2(B+3t^2A)}>0\quad(0<t<1).}
\tag{S7}
\]
因此也可在这个有限子图上直接取数值未知的 \(\beta=\beta_c(\mathbb Z^3)\)，其残差仍严格为正；不需要数值临界耦合作为输入。

为了使算术可独立复现，取 \(t=1/5\)，原始自旋求和给出
\[
 \begin{gathered}
 F_x=\frac{46026}{614425},\quad H_x=\frac{1381428}{3072125},
 \quad F_y=\frac{179082}{614425},\quad a_x=\frac{12785}{76746},\\
 \operatorname{Cov}(\sigma_x\sigma_y,M^2)=\frac{1234127232}{75503616125},\\
 \sum_{z\sim x}\operatorname{Cov}(\sigma_z\sigma_y,M^2)
       =\frac{37026904896}{377518080625},\\
 R_x(y)=\frac{48710304}{7726134030839}>0.
 \end{gathered}
\tag{S8}
\]
换成 \(y=(1,1,0)\)，保持图、温度、根和远源全部不变，则
\[
 R_x(y)=-\frac{106804512}{7726134030839}<0.
\tag{S9}
\]
所以残差的两个符号在同一个模型与同一远读出中同时出现。

[精确验证程序](../script/verify_response.py) 只用 Python 标准库：以整数权重
\(\prod_{e=ij}(5+\sigma_i\sigma_j)\) 对全部 \(2^{12}\) 个自旋构形求和，使用 `Fraction` 验证 (S8)–(S9)、直接条件期望式以及 \(\langle B_xM\rangle=0\)；另以整数多项式枚举全部 \(2^{12}\) 个边子集，验证 (S6) 的分子恒等式。执行 `uv run python script/verify_response.py` 已通过。

### 补偿三自旋场的正号也在所有温度失败

同一图给出对 [三次项尝试 (S19a)–(S19c)](smooth-readout-response.md)
的更强反例。此处固定 \(y=4=(1,1,0)\)，并把 (S3) 的三个叶子记作
\(i,j,k\)。保持 \(x=7\)、\(M=\sigma_0+\sigma_1\) 和全部耦合不变。
对原九点网格，沿用 (S4) 的 \(Z,A,B\) 以及 (S5) 的 \(f,s_f\)，定义
\[
\begin{split}
 c_4&:=Z_{7401}Z-Z_{74}Z_{01}
       =t^4(1-t^2)^4(1+t^2)^3,\\
 s_{c_4}&:=\sum_{z\in\{4,6,8\}}
       (Z_{z401}Z-Z_{z4}Z_{01})
       =t^3(1-t^2)^3(1+4t^2+8t^4+3t^8).
\end{split}
\tag{S10}
\]
其中重复的顶点仍按模二抵消，故 \(z=4\) 项严格为零。令
\[
 P=2+t+6t^2-4t^3+12t^4+6t^5+20t^6-4t^7+18t^8+t^9+6t^{10}.
\]
所需的整数多项式恒等式为
\[
 (1-t^2)(1+t^2)^3 B
       -A(1+4t^2+8t^4+3t^8)=-2t^4P.
\tag{S11}
\]
代入 \(2(c_4s_f-fs_{c_4})/(Z^2s_f)\)，再用 (S7) 前的叶子约化，得到
\[
 R_x(4)=-\frac{4t^8(1-t^2)^3P}{Z^2(B+3t^2A)}<0,
 \qquad 0<t<1.
\tag{S12}
\]
正号核验不依赖数值：\(Z,B+3t^2A>0\) 是相应配分多项式与
正两点响应之比；\(P>0\) 可把两个负项分别组合成
\(6t^2-4t^3=2t^2(3-2t)>0\) 和
\(20t^6-4t^7=4t^6(5-t)>0\)，余项全正。

定义远源补偿后的局部奇复合场
\[
 F_{ijk}=\langle\sigma_i\sigma_j\sigma_k M\rangle,
 \qquad
 Z_{ijk}=\sigma_i\sigma_j\sigma_k
              -\frac{F_{ijk}}{H_x}\sum_{z\sim x}\sigma_z,
 \qquad \langle Z_{ijk}M\rangle=0.
\]
给定九个旧自旋，三个叶子独立且条件均值均为 \(t\sigma_x\)。因此
\(F_{ijk}=t^3F_x\)，并且
\(\operatorname{Cov}(\sigma_i\sigma_j\sigma_k\sigma_4,M^2)
=t^3\operatorname{Cov}(\sigma_x\sigma_4,M^2)\)。由 (S2)、(S12)，
\[
 \boxed{\displaystyle
 \kappa_4(Z_{ijk},\sigma_4,M,M)
 =\operatorname{Cov}(Z_{ijk}\sigma_4,M^2)
 =t^3R_x(4)
 =-\frac{4t^{11}(1-t^2)^3P}{Z^2(B+3t^2A)}<0.}
\tag{S13}
\]
第一处等号用零场奇对称性及零交叉增益。另一方面，未补偿三次展开中
\(2\sum_{\mathrm{cyc}}G_{i4}F_jF_k>0\)：连通有限图上的两点函数严格正。
因此不能在补偿后保留这个 Wick 三次正项，甚至其零下界也没有普适性。

[精确程序](../script/verify_response.py) 同时枚举九点图的十二条边验证
(S10)–(S11)，并在 \(t=1/5\) 用十二自旋的有理数求和独立验证
\(F_{ijk}=t^3F_x\)、零交叉增益及 (S13) 的 \(t^3R_x(4)\) 等式。
该符号反例适用于每个有限 \(\beta>0\)，故也适用于在此有限图上把参数取为
\(\beta_c(\mathbb Z^3)\)；这不赋予有限图无限体积临界性，也没有建立宏观
固定 \(r/R\) 构形的正方差归一化权重。它只排除逐个局部三次场的这个加强下界。

## 2. 此失败排除了什么

这个反例排除从单点条件期望、GKS/DSS 和最近邻局部结构直接推出 \(R_x(y)\le0\) 的尝试。在 \(t=1/5\) 时，根的单点有限集通量也有 \(6t=6/5>1\)，所以仅加上这一处标量通量不修复符号。

有限子图没有无限体积临界性，(S7) 不排除全空间临界态在宏观尺度上的 Green 加权抵消或其它平均估计。它明确要求下一步控制实际残差的带符号平均；不能把残差逐点丢掉。相应地，DSS 对零交叉增益线性源平方给出的负协方差正性，不能移到 \(B_x\sigma_y\) 上。

[主引理 (N18)](stopped-scale-response.md) 所需的是精确临界无限体积态的 Green 加权下界；本反例既不证明也不否定它。本轮没有证明非高斯标度子列。
