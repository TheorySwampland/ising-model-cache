# 同一扩散环境中的精确四阶恢复力与补偿

2026-11-30，作者推导。对[原最近邻 Ising 的局域 Langevin 表示](lattice-langevin.md)，下面把物理 Binder 缺口精确写成三个可测量的量。四条传播线处于同一环境，局部四阶系数按其真实解加权。两个不同符号的局部系数区间，各自都在体探针内产生至少 \(c\chi_R^2/R^3\) 的量。因此在该比值发散的三维临界尺度上，即使已经把四条线放在同一背景中，取有利符号的一部分仍会高估物理缺口。精确剩余项是变形矩阵的四次迹和二阶传输误差的方差。

## 消掉一次变分的运送

对有限自由盒 \(\Lambda\) 的连续平衡态写 \(\rho(dz)\propto e^{-U(z)}dz\)，其中
\[
 U(z)=|z|^2/2-\sum_i\log(2\cosh(\ell_i\cdot z)),\quad
 A=-\Delta+\nabla U\cdot\nabla,\quad C=c_a\cdot z .
\]
源 \(a\ge0\) 为题面的固定体探针系数，\(c_a\) 为格点行提升。取零场中心函数 \(u=A^{-1}C\)，定义
\[
 g=\nabla u,\qquad H=Dg,\qquad
 B_2=2 c_a\cdot g-U''[g,g]-\operatorname{tr}(H^2),\qquad
 k(x)=-(\tanh)'''(x)=6\operatorname{sech}^4x-4\operatorname{sech}^2x .
\]
矩阵 \(H\) 对称，\(B_2\) 随平衡构型变化。由梯度缠结，\(g\) 也是全时间积分的真实一形式传播，\(g=(A I+U'')^{-1}c_a\)。可逆型给有限盒谱隙，梯度传播逐坐标保正，故各 \(\ell_i\cdot g\ge0\)。以下每个期望均取这一份 \(\rho\)。

有精确恒等式
\[
\boxed{\quad
 -\kappa_4(a\cdot\sigma)
  = \mathbb E_\rho\sum_i k(\ell_i\cdot z)(\ell_i\cdot g)^4
       +6\,\mathbb E_\rho\operatorname{tr}(H^4)
       -3\,\operatorname{Var}_\rho(B_2).
 \quad}                                                               \tag{1}
\]
其中 \(\mathbb E B_2=\operatorname{Var}_\rho C=\operatorname{Var}_\mu(a\cdot\sigma)+|c_a|^2\)。公式的四阶左侧已经去掉独立高斯，它对有重根的探针也精确成立。协方差的一形式表示已有广泛使用；这里通过下述变量替换直接求四阶量，保留同一环境的非线性传播和方差修正。[Witten 一形式与协方差表示](https://link.springer.com/article/10.1007/s00220-019-03553-x)

证明。先取紧支撑光滑向量场 \(v\)。对足够小的实 \(t\) 作双射 \(z\mapsto z+t v(z)\)，有
\[
 \mathbb E e^{t C}=\mathbb E e^{S(t,z)},\qquad
 S=t C(z+t v)-U(z+t v)+U(z)+\log\det(I+tDv).
\]
在 \(t=0\) 的一、二、四阶导数分别为
\[
 C-\delta_\rho v,\qquad
 2c_a\cdot v-U''[v,v]-\operatorname{tr}((Dv)^2),\qquad
 -U^{(4)}[v,v,v,v]-6\operatorname{tr}((Dv)^4),
\]
其中 \(\delta_\rho v=\nabla U\cdot v-\operatorname{div}v\)。对 \(v=g\) 有 \(\delta_\rho g=Au=C\)，所以一次导数逐构型消失。若 \(S(0)=S'(0)=0\)，则 \(\left.(\log\mathbb E e^{S})''''\right|_0=\mathbb ES''''(0)+3\operatorname{Var}(S''(0))\)，二阶导数给 \(\mathbb ES''(0)\)。代入 \(U^{(4)}=\sum_i k(\ell_i\cdot z)\ell_i^{\otimes4}\) 得 (1)。

说明取 \(v=g\) 的合法性。固定有限盒时 \(U\) 在无穷远为 \(|z|^2/2+O_\Lambda(1+|z|)\)，其非线性漂移和各正阶导数有界。谱隙给弱解 \(u\)，椭圆正则性使它光滑。以 \(V=1+|z|^2\) 作屏障，足够大的球外 \(AV\ge |C|\)。取 \(M\ge1\) 使球上 \(|u|\le MV\)，在弱方程中用 \((\pm u-MV)_+\) 测试，非正的右边迫使其梯度为零，遂有全空间的二次增长界。对以 \(z\) 为中心、半径 \((1+|z|)^{-1}\) 的球作内部椭圆估计，重标度后的低阶系数及固定阶导数有统一界，故 \(g,Dg\) 有多项式增长。现在将 \(g\) 乘以逐渐增大的光滑截断，分别在每个截断上求到四阶。所得各期望仅含 \(v,Dv\)、\(U\) 的前四阶导数及 \(C\) 的多项式，由高斯尾支配，可以去除截断。无须断言 \(z+t g(z)\) 在某一共同的非零 \(t\) 上全局可逆。自旋—连续读数的累积量恒等式来自[静态提升式 (2)](lattice-langevin.md)。

## 正负两段都由真实磁腿支付

在任意固定的非空有界区间 \(I\) 上记 \(v_i=\operatorname{sech}^2(\ell_i\cdot z)\)、\(T_I(x)=\int_0^x\operatorname{sech}^2(t)\mathbf1_I(t)\,dt\)。分部积分给
\[
 \mathbb E[v_i\mathbf1_{\{\ell_i\cdot z\in I\}}\,(\ell_i\cdot g)]
      =\operatorname{Cov}_\rho(C,T_I(\ell_i\cdot z))
      \ge c_{s,I}(G_\Lambda a)_i.                                    \tag{2}
\]
最后一步沿用[区间命中估计式 (2a) 的单点证明](response-intersection.md)。给定自旋，\(\ell_i\cdot z\) 有有界均值、固定上下界的正态方差；高斯平滑的 \(T_I\) 在可能的均值区间导数有固定正下界。该平滑函数扣除一小倍 \(\sigma_i\) 仍随自旋递增，故与 \(a\cdot\sigma\) 的协方差由 FKG 从下控制；条件高斯噪声的协方差亦非负。固定 \(s\)，常数对任意盒及格点一致。

分别取一个 \(I_+\) 使 \(k\ge c_0>0\)，一个 \(I_-\) 使 \(k\le-c_0\)；二者均为固定正长区间。Hölder 不等式及 \(0\le v_i\le1\) 给
\[
 \mathbb E[\mathbf1_{\{\ell_i\cdot z\in I_\pm\}}(\ell_i\cdot g)^4]
        \ge c_{s,I_\pm}^{\,4}(G_\Lambda a)_i^4 .                     \tag{3}
\]
这使用的是一次真实 Poisson 解的四次乘积。给定同一个 \(z\) 时，四条整段条件传播的相依性已经留在该乘积的外层期望中。

取 \(\varphi\) 正平台内的一个定比例体盒 \(Q_R\)，在其中 \((Ga)_i\ge c_\varphi\sqrt{\chi_R/R^3}\)，由平台内对二点求和及固定比例磁化率比较得到。在每个固定 \(R\) 的充分大自由盒中可保留该界的一半。记
\[
 P_\Lambda=\mathbb E\sum_i k_+(\ell_i\cdot z)(\ell_i\cdot g)^4+
               6\mathbb E\operatorname{tr}(H^4),\qquad
 N_\Lambda=\mathbb E\sum_i k_-(\ell_i\cdot z)(\ell_i\cdot g)^4+
               3\operatorname{Var}(B_2),
\]
其中 \(k_+=\max(k,0),\ k_-=\max(-k,0)\)。两个量各自为非负数。在这类盒中
\[
 \min(P_\Lambda,N_\Lambda)\ge c_{\varphi,s}\,\frac{\chi_R^2}{R^3},
 \qquad P_\Lambda-N_\Lambda=-\kappa_{4,\Lambda}(Y_R).                 \tag{4}
\]
第一式甚至只用 \(Q_R\) 中两个局部系数区间各自的贡献。第二式完全保留所有格点。若取 \(\chi_R/R^{3/2}\) 趋于无穷的尺度，先作盒穷竭，则 \(N_\Lambda/P_\Lambda\) 的偏离一至多为 \(C D_R R^3/\chi_R^2\) 的上极限，而 \(0\le D_R\le2\)。在严格的 \(p_*<3/2\) 增长记录上可直接如此选择；相邻单元的[强端点排除](../../critical-3d-ising-lorentzian/work/stopped-shell-contact.md)还给出这种尺度的无条件存在性。推导不要求两项在无限体积分别有有限极限。原物理幅度是它们在有限盒中的差取极限。

## 同一枚真实自旋的校准

在一枚无边自旋上取 \(a=1,\ c_a=1/s\)。完全原生的边际为 \(\rho_s(z)=e^{-(z^2+s^2)/2}\cosh(sz)/\sqrt{2\pi}\)。一维 Poisson 解的梯度为
\[
       g_s(z)=\rho_s(z)^{-1}\int_z^\infty (y/s)\rho_s(y)\,dy .
\]
对 \(p=sz\) 在固定紧区间，分子在 \(s\to\infty\) 时一致趋于 \(1/2\)，因 \(\rho_s\) 是以 \(\pm s\) 为均值的等权高斯混合。于是任一固定区间 \(I_\pm\) 在 (3) 对应的**带系数**绝对贡献等于
\[
 (1+o(1))\frac{(2\pi)^{3/2}}{16}\,
  s^3 e^{3s^2/2}\int_{I_\pm}|k(p)|\operatorname{sech}^3(p)\,dp .
\]
不论 \(s\) 多大，(1) 的物理左侧都恰为 2。也可用显式的 \(g_s\) 及 \(g_s'=(z-s\tanh(sz))g_s-z/s\) 校准四项。以 \(s=2\) 为例，在 \([0,14]\) 用 12000 个等距中点并利用对称性，式 (4) 的两个局部正负绝对量分别为 \(4677.8960\) 与 \(1120.4581\)，变形迹项为 \(1287.0510\)，方差项为 \(4842.4889\)，带符号总和为 \(2.0000000\)。该单点计算说明辅助场参数本身即可大幅改变正负项。在真实临界三维模型上，(4) 给的是固定 \(s\)、由长程磁化率增长造成的补偿。若能控制完整的 \(P_\Lambda-N_\Lambda\) 而保住一个统一正量，就足以得到非高斯子列；两个窗口各自的强局部响应均已支付，净差的统一下界仍未取得。
