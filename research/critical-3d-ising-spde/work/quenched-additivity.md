# 独立外场响应能否由分区读数相加得到

在固定有限盒取校准外场 \(h_i=\sqrt{w_i}g_i\)，各 \(g_i\) 独立标准正态，\(t=1\)。记 \(S=\operatorname{Var}_hY\)、\(m=\mu_hY\)、\(U=u\cdot g\)、\(\|u\|=1\) 及 \(r=m-U/2\)。在这些外场下 \(\partial_Um=S\)。沿用两频率的有界读数
\[
 \rho=2e^{-3/2},\qquad \Omega=\|\sin(2Z)-\rho\sin Z\|_2,\qquad
 \psi(x)=(\sin(2x)-\rho\sin x)/\Omega,\qquad Z\sim N(0,1).
\]
令 \(q=\mathbb E[\psi(U)r]\)、\(\delta=\mathbb E S-1/2\)。这个 \(q\) 能排除的预测还包括作用于整块微观外场的非线性函数。[本单元的高斯判据](observation-heat.md) · [原始有界投影的测量](../output/quenched-scale.md)

## 任意不交的外场分区

将外场坐标划为不交的块 \(B\)，每块的主坐标权重为 \(A_B=\sum_{i\in B}u_i^2\)。写 \(\eta=\max_B A_B\)。以归一 Hermite 多项式展开 \(\psi=\sum c_nH_n\)，只有 \(n=3,5,\ldots\) 出现，且 \(c_n^2\) 正比于 \((2^n-2)^2/n!\)。任由每块使用全部局部场作任意平方可积函数，则均方根预测误差满足
\[
 \inf_{f_B}\left\|m-\sum_B f_B(g_B)\right\|_2
 \ \ge\ \left(|q|-\sqrt{\mathbb E r^2}\,
              \sqrt{\sum_{n\ge3}c_n^2\eta^{\,n-1}}\right)_+ .                 \tag{1}
\]

证明取块可加函数空间的正交投影 \(P\)。常数及 \(U/2\) 均在该空间。对每个 \(A_B>0\) 置 \(U_B=\sum_{i\in B}u_i g_i\)。Gaussian Mehler 公式给
\[
 \mathbb E[H_n(U)\mid g_B]=A_B^{n/2}H_n(U_B/\sqrt{A_B}).
\]
各块的中心函数互相正交，于是
\(\|P\psi(U)\|_2^2=\sum_n c_n^2\sum_B A_B^n\le\sum_n c_n^2\eta^{n-1}\)。
将 \(q\) 写为 \(\langle Pr,P\psi\rangle+\langle(I-P)r,(I-P)\psi\rangle\)，由 \(\|\psi\|_2=1\) 即得 (1)。构造仅用外场的独立性，块之间的 Ising 自旋可以相关。

若选实际坐标的八个八分体，约定 \(y=0,z=0\) 分到相应正侧，源的两瓣均避开 \(x=0\)。单个对称轨道对最大八分体的贡献份额为 \(2^{-1-\mathbf1_{|y|>0}-\mathbf1_{|z|>0}}\)。这使一份零场校准表就能给出实际空间分区的 \(\eta\)。

## 两枚相距宏观距离的源

两瓣支撑的最小空间距离至少为 \(0.14R\)。分成左、右两块后，反射对称给 \(A_L=A_R=1/2\)。令 \(U=U_L+U_R\)、\(D=U_L-U_R\)，则 \(U,D\) 是独立标准正态。对单瓣的条件投影有显式表达
\[
 p(x)=\frac{e^{-1}\sin(2x)-\rho e^{-1/4}\sin x}{\Omega},\qquad
 \mathbb E[\psi(U)\mid g_L]=p(U_L),\qquad
 \mathbb E[\psi(U)\mid g_R]=p(U_R).
\]
因此
\[
 s^2=1-\sum_n c_n^2\,2^{1-n},\qquad
 \Psi(U,D)=\frac{\psi(U)-p(U_L)-p(U_R)}s,\qquad s=0.94043132\ldots
\]
给出方差一的函数，对任一瓣的全部微观场条件平均都等于零。记 \(Q=\mathbb E[\Psi(U,D)r]\)，则
\[
 \inf_{f_L,f_R}\mathbb E[m-f_L(g_L)-f_R(g_R)]^2\ \ge\ Q^2.                     \tag{2}
\]
这是对两枚指定远瓣的读数。\(Q=0\) 时，(2) 对其它正交方向中的联合响应仍可给零下界。

完整最优误差也有独立于检验函数的四角公式。抽两份独立左场 \(L,L'\) 与两份独立右场 \(T,T'\)，四者互相独立。写
\[
 \Delta_\square m=m(L,T)+m(L',T')-m(L,T')-m(L',T).
\]
则 (2) 左端恰等于 \(\mathbb E(\Delta_\square m)^2/4\)。每个单瓣可加项在四角差里消去。余下的混合部分在任一块上的条件平均为零，所以四角的混合读数两两正交。平方取期望便给四倍混合方差。实际热采样中，可用两组独立链分别测这份四角差，再相乘。常规独立整场抽样提供对角两份制备，直接使用等式还需另外两份交换右瓣后的制备。

固定 \(D\)，\(\Psi\) 是 \(U\) 的奇函数。置
\[
 C_1(D)=-\rho-2e^{-1}\cos D,\qquad C_{1/2}(D)=2\rho e^{-1/4}\cos(D/2).
\]
此时 \(\Omega s\,\Psi=\sin(2U)+C_1\sin U+C_{1/2}\sin(U/2)\)。定义
\[
 k_a(x)=a\int_0^1 e^{-a^2(1-y^2)/2}\cos(ayx)\,dy,\qquad
 K(U,D)=\frac{k_2(U)+C_1(D)k_1(U)+C_{1/2}(D)k_{1/2}(U)}{\Omega s}.
\]
一维高斯分部积分算子给 \(x k_a-k_a'=\sin(ax)\)。因 \(\partial_Ur=S-1/2\)，条件于 \(D\) 作分部积分，得到同一投影的第二种测量
\[
 Q=\mathbb E[K(U,D)(S-1/2)].                                                    \tag{3}
\]
热方差 \(S\) 和磁化 \(m\) 仍是全双瓣磁化的原读数。保留左右两个外场坐标就可评估 (2)–(3)。[双瓣抽样与数值核](quenched-lobe.py)

最低阶的对称混合 Hermite 模式直接插入两枚远磁化。写 \(L_0=\sqrt2U_L,R_0=\sqrt2U_R\)，它们独立标准正态。令
\[
 \Xi=\frac{H_2(L_0)R_0+L_0H_2(R_0)}{\sqrt2}
     =\frac{U(U^2-D^2-2)}{2\sqrt2}.
\]
此 \(\Xi\) 同样方差一、对任一瓣的全部微观场条件平均为零。沿 \(U\) 的 Stein 核恰是 \((U^2-D^2)/(2\sqrt2)=\sqrt2U_LU_R\)。再沿两瓣各作一次普通高斯分部积分得到
\[
 Q_3=\mathbb E[\Xi r]
    =\sqrt2\,\mathbb E[U_LU_R(S-1/2)]
    =\sqrt2\,\mathbb E_g\kappa_{4,h}(Y,Y,Y_L,Y_R).                            \tag{4}
\]
这里 \(Y_j=\sum_{i\in j}a_i\sigma_i\)，方向 \(g\mapsto g+\lambda u{\bf1}_j\) 在 Gibbs 权重中插入 \(\lambda Y_j\)。\(S\) 是对总磁源的二阶对数配分函数导数，再沿两瓣求导即得右端。有限盒的自旋有界，高斯多项式均可积。故 (4) 的有限体积换序成立。用 \(Q_3^2\) 也可给 (2) 左端作下界。

同一计算适用于 \(h_i=\sqrt{t w_i}g_i\)。记 \(r_t=\mu_hY-\sqrt t\,U/(1+t)\)，三次沿外场求导各带一个 \(\sqrt t\)，于是
\[
 \mathbb E[\Xi r_t]=\sqrt2\,t^{3/2}\mathbb E_g\kappa_{4,h}(Y,Y,Y_L,Y_R).
\]
在每个有限盒，此式除以 \(\sqrt2\,t^{3/2}\) 后随 \(t\downarrow0\) 趋于零场的混合连通四点。不同尺度下的余项还需另作估计。对固定 \(t>0\)，\(\|\Xi\|_2=1\) 给 \(\sqrt2\,t^{3/2}|\mathbb E_g\kappa_{4,h}(Y,Y,Y_L,Y_R)|\le\|r_t\|_2\)。在 \(p_*<3/2\) 的严格二点记录上，原先的高斯化判据推出右端趋零。因此该随机场平均混合四点若沿无界记录保持非零幅度，就能排除相应的零场高斯化假设。

两种检验的内积为 \(c=\langle\Psi,\Xi\rangle=c_3\sqrt3/(2s)\)，因为 \(H_3(U)\) 在对称的混合三阶方向上的系数为 \(\sqrt3/2\)。其中 \(c_3=-6e^{-2}/(\sqrt6\,\Omega)\)。将有界方向在 \(\Xi\) 上的投影减去后得到归一内积 \(Q_{>3}=(Q-cQ_3)/\sqrt{1-c^2}\)。其检验函数只含五阶及以上的混合 Hermite 模式。两个正交读数联用，可将 (2) 左端下界提高到 \(Q_3^2+Q_{>3}^2\)。

另令 \(F(v,w)=\mathbb E_g\operatorname{Var}_{h+v a_L+w a_R}Y\)，其中 \(a_j\) 是单瓣的源。普通高斯场平移的密度为 \(\exp[vU_L+wU_R-(v^2+w^2)/4]\)。\(S\) 在全场换号时为偶函数，因此同向、反向两个确定性普通磁偏向给
\[
 F(v,v)-F(v,-v)=2e^{-v^2/2}\mathbb E[(S-1/2)\sinh(vU_L)\sinh(vU_R)] .
\]
除以 \(2v^2\) 后随 \(v\downarrow0\) 趋于 (4) 的 \(Q_3/\sqrt2\)。取 \(v=1\) 可直接读出有限偏向下的真实热方差差。

## 同源形的独立自旋

在 \(\beta=0\) 对每个几何用独立自旋本身的零场方差归一化，此时 \(a_i=b_i/\sqrt{\sum_j b_j^2}\)、\(w_i=1\)、\(u_i=a_i\)、\(m=\sum_i a_i\tanh g_i\)。平均热方差等于 \(\mathbb E\operatorname{sech}^2 Z=0.6057055096\ldots\)。设 \(t_n\) 是 \(\tanh\) 的归一 Hermite 系数。Mehler 公式及 \(\mathbb E[U\psi(U)]=0\) 给
\[
 q_{\mathrm{ind}}=\sum_{n\ge3,\ n\ {\rm odd}}c_n t_n\sum_i a_i^{n+1},\qquad
 |q_{\mathrm{ind}}|\le\|\tanh Z\|_2\sum_i a_i^4 .
\]
对固定平滑双瓣的格点离散，右侧为 \(O(R^{-3})\)。精确的单高斯积分可将 \(U=a_i g_i+\sqrt{1-a_i^2}Z\) 代入 \(\psi\) 并先积分 \(Z\) 得到。独立自旋的 \(m\) 恰为两瓣各自微观场的函数之和，此时远瓣投影 \(Q=0\)。[按不同几何计算对照](quenched-volume.py)

## 对普通高斯外场的阈值估计

令 \(k=(k_2-\rho k_1)/\Omega\)，则 \(\mathbb Ek(U)=0\)、\(q=\mathbb E[k(U)(S-1/2)]\)。一对与盒无关的界为 \(-a\le k(x)\le b\)，其中 \(a=1.18,b=1.71\)。为见此界，在积分变量 \(y\) 下写 \(A=2e^{-2(1-y^2)}, B=\rho e^{-(1-y^2)/2}, c=\cos(yx)\)。被积函数乘以 \(\Omega\) 后为 \(2Ac^2-Bc-A\)，介于 \(-A-B^2/(8A)\) 与 \(A+B\) 之间。积分两端的绝对值除以 \(\Omega\) 分别为 \(1.1756182\ldots,1.7025378\ldots\)。这些常数也可用 \(\int_0^1e^{z y^2}dy=\sum_{j\ge0}z^j/(j!(2j+1))\) 求得。

对普通高斯外场使用非负权 \(T=k(U)+a\)，\(0\le T\le a+b\)、\(\mathbb ET=a\)。在密度 \(T/a\) 下平均热方差相对 \(1/2\) 的偏离为 \(\delta+q/a\)。回到原来的独立高斯场，Cauchy–Schwarz 给
\[
 \mathbb P_g(S>1/2+\epsilon)
 \ \ge\ \frac{[q+a(\delta-\epsilon)]_+^2}
 {(a+b)^2\,\mathbb E_g(S-1/2-\epsilon)^2}.                                   \tag{5}
\]
具体地，\(\mathbb E[T(S-1/2-\epsilon)]=q+a(\delta-\epsilon)\)。去掉非正部分，再用 \(T\le a+b\) 即得。分子保留热方差与主坐标的协方差，适用于 \(\delta\le\epsilon\) 时的部分外场。
