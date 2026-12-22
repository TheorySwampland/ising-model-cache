# 平稳尺度分布中的连通四点函数

采用[对数尺度选择](logarithmic-selection.md)中的固定光滑窗、原格距经验分布极限 $\Pi$ 及 $T=\mathcal R_2$。以下定理同时适用于切线集上的任意 $T$ 不变概率。它对这样的概率几乎处处成立。将定理用于典型非高斯切线，仍需该概率对非高斯场律赋予正权重。

## 归一化缺口的双向速率

令
\[
 V_\mu(r)=\mathbb E_\mu X(\psi_r)^2,\qquad
 K_\mu(r)=-\kappa_{4,\mu}(X(\psi_r)),\qquad
 D(\mu)=K_\mu(1),\quad d_\mu=\lim_{r\to0,\infty}\frac{\log(V_\mu(r)/r^3)}{\log r}.
\]
这里 $V_\mu(1)=1$，$d_\mu$ 的存在性与两端相同由[原有双向遍历推导](logarithmic-selection.md)给出。对 $\Pi$ 几乎每条非高斯切线，在 $r\downarrow0$ 与 $r\uparrow\infty$ 均有
\[
 \boxed{\quad \frac{\log (K_\mu(r)/V_\mu(r)^2)}{|\log r|}\longrightarrow0,
 \qquad
 \frac{\log K_\mu(r)}{\log r}\longrightarrow 6+2d_\mu .\quad}
 \tag{1}
\]
该比值可以趋于零，(1) 排除了沿此典型切线某个子尺度列的固定幂损失。$0<d_\mu<2$，因为两端极值的平稳扇区各自只含归一化白噪声或 Coulomb 高斯场。

**证明。** 四阶负连通测度 $-U_4$ 非负。已有[接触收缩定理](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/contact-moment-decomposition.md)给出其全空间局部可积密度，且离碰撞实解析。由[修正后的四阶判据](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/gaussian-detection-repair.md)，非高斯律恰有 $-U_4\ne0$。若 $D=0$，正性与 $\psi$ 在一个球内等于一迫使连通密度在包含分离构型的一片开集上为零；分离构型空间连通，实解析延拓遂使其处处为零。故 $D>0$ 精确检测非高斯性，这个扇区在归一化 dilation 下双向不变。

$\psi_r(x)=\psi(x/r)$，径向非增使 $K_\mu(r)$ 单调不减。归一化 dilation 与光滑窗二点上界给出
\[
 D(T\mu)=\frac{K_\mu(2)}{V_\mu(2)^2}\ge 2^{-10}D(\mu),
 \qquad V_\mu(2)=8A_\mu(2)\le32 .
 \tag{2}
\]
$0<D\le 3$，可取 $F=-\log(D/3)\ge0$。若非高斯扇区的 $\Pi$ 权重为正，就在其上条件化。$F$ 有限，$H=F\circ T-F$ 的正部有界。对截断 $F_b=\min(F,b)$，不变性给出 $\int_B(F_b\circ T-F_b)=0$ 对每个不变事件 $B$ 成立。截断差的正部受 $H^+$ 控制，负部逐点随 $b$ 单调增加到 $H^-$；由此 $H\in L^1$ 且 $\mathbb E[H\mid\mathcal I_T]=0$。对 $T,T^{-1}$ 分别用遍历定理，并将和望远镜展开，得
\[
 \frac{F(T^n\mu)}n\to0,\qquad \frac{F(T^{-n}\mu)}n\to0 .
\]
这一步允许 $\int|\log D|\,d\Pi=\infty$。回代便得 dyadic 两端的 (1)；$K_\mu(r)$、$V_\mu(r)$ 单调，相邻 dyadic 半径夹逼延至所有实数 $r$。

## 哪些外端支撑连通质量

对这样的切线写 $C_\mu(z)$ 为无接触协方差的径向密度，$M_\mu(s)=\int_{|z|\le s} C_\mu(z)dz=s^{d_\mu+o(1)}$ 在两端成立。给四个有标号的点以概率测度
\[
 d\mathcal P_{\mu,r}=K_\mu(r)^{-1}\prod_{i=1}^4\psi(x_i/r)\,[-u_{4,\mu}(x_1,x_2,x_3,x_4)]\prod_i dx_i .
\]
它保留原 Ising 负四阶连通权重。对 $t\le r$ 及任一固定对（例如 $1,2$），用[有源电流四点上界](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/euclidean-tangent-field.md)的交叉配对 $-u_4\le2 C_{13}C_{24}$。先对 $x_3,x_4$ 积分，再对 $x_1$ 的窗及 $x_2$ 的 $t$ 球积分，得到
\[
 \mathcal P_{\mu,r}\{\min_{i<j}|x_i-x_j|\le t\}
 \le\frac{C_\psi r^3 t^3 M_\mu(C_\psi r)^2}{K_\mu(r)}.
 \tag{3}
\]
因此取任意 $0<\delta<1$，无穷端令 $t=r^{1-\delta}$，零端令 $t=r^{1+\delta}$。式 (1) 使该概率在两端均至多 $\exp[-(3\delta+o(1))|\log r|]$。支撑直径本来至多 $C_\psi r$，故全部六个外端距离与 $r$ 的对数比同时依概率趋于一。这个估计尚容许外端距离是 $r$ 的趋零比例。

另可固定位置形状，以尺度密度换取固定分离。取四个非零非负光滑函数 $f_i$，各自支撑在两两分离的球中。定义 $B(\mu)=-U_{4,\mu}(f_1,\ldots,f_4)$。前述解析性与正性使 $B>0$ 在每条非高斯切线上成立，且它在切线集上有界。对平稳非高斯扇区与任意 $\alpha>0$，$B(T^{\pm n}\mu)<e^{-\alpha n}$ 的时刻几乎处处有自然密度零：对每个定值 $h>0$，尾部被 $\mathbf1_{B<h}(T^{\pm n}\mu)$ 压住，取遍历平均再令 $h\downarrow0$ 即得。在 dyadic 时刻的密度一意义下，
\[
 \frac{\log[-U_{4,\mu}((f_1)_r,\ldots,(f_4)_r)]}{\log r}\longrightarrow 6+2d_\mu
\]
在两端均成立。这与 (1) 的逐尺度结论所采用的窗不同。

## 同一正源的高阶连通矩

对 $m\ge2$，以 $v=\mathbb EY^2$，$q=-\kappa_4(Y)$ 记一个正源 $Y$ 的方差与四阶缺口。有限自由图上，Lee–Yang 乘积的逆零点平方 $b_i$ 满足 $\sum b_i=v/2$、$\sum b_i^2=q/12$，且 $(-1)^{m-1}\kappa_{2m}(Y)=((2m)!/m)\sum b_i^m$。依 $b_i/\sum b_j$ 加权，对 $b_i^{m-1}$ 用 Jensen 得
\[
 \sum b_i^m\ge\frac{(q/12)^{m-1}}{(v/2)^{m-2}} .
\]
上界 $\sum b_i^m\le(v/2)^m$ 也立即成立。将这两个矩不等式先传到无限体积、再传到场切线，正源 $Y=X(\psi_r)$ 的连通矩于是满足
\[
 c_m\big(K_\mu(r)/V_\mu(r)^2\big)^{m-1}
 \le \frac{(-1)^{m-1}\kappa_{2m}(X(\psi_r))}{V_\mu(r)^m}
 \le C_m .
\]
所用 Lee–Yang 乘积及极限传递见[已修正稿 §§2、5](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/gaussian-detection-repair.md)。结合 (1) 得同一切线上全部偶阶正源连通矩的两端指数 $m(3+d_\mu)$。交错符号与下界属于同一非负源，不能据此给不同源的任意高阶混合连通矩下界。

## 原格距上一个四阶数控制整段尺度的高斯误差

给定一个有界空间窗 $A\supset\operatorname{supp}\psi$ 和常数 $B\ge\|\psi\|_\infty$，写 $D_j=3-\mathbb E X_{2^{-j}}(\psi)^4$。对本窗内**所有**满足 $|f|\le B$ 的实光滑测试（允许随格距选择），以及 $1\le\lambda\le2$ 的全部实相位，定义
\[
 e_j=\sup_{\lambda,f}\left|\mathbb E e^{iX_{2^{-j}/\lambda}(f)}
 -\exp[-\mathbb E X_{2^{-j}/\lambda}(f)^2/2]\right|.
\]
指数中的二阶量取在同一实际格距。存在只依赖 $A,B,\psi$ 的有限整数 $k$ 和常数 $C$，使每个 $j\ge0$ 都满足
\[
 \frac{2-e^{1/2}}{24}D_j\ \le\ e_j\ \le\ C D_{j+k}.
 \tag{4}
\]
这也给出对数经验均值的双边比较，上界的端点误差至多 $3Ck/N$。例如沿某个前缀列 $N\to\infty$，使均值 $N^{-1}\sum_{j<N}D_j\to0$，则在密度一的尺度段上，各相位与上述全类有界源的特征函数都趋近各自同协方差高斯值。对于容差 $\eta>0$，误差超过容差的尺度段比例至多 $C(\sum_{j<N}D_j+3k)/(N\eta)$。若进一步有全格距协方差唯一性，紧性给出该高斯场律在对数密度一意义下的收敛。

证明先记 $\mathsf W_{2m}-\mathsf S_{2m}$ 为 Wick 矩与真实矩之差。它是非负测度，此处对真实有限格距同样成立。若 $|g|\le h$ 且 $h\ge0$，其在 $g^{\otimes 2m}$ 的绝对值至多在 $h^{\otimes 2m}$ 的取值。由[修正的 Lee–Yang 各阶上界 (3.2)](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/gaussian-detection-repair.md)，将特征函数级数从 $2m=4$ 起按绝对值求和，得
\[
 \left|\mathbb E e^{iX(g)}-e^{-\mathbb E X(g)^2/2}\right|
 \le\frac{-\kappa_4(X(h))}{24}\exp[\mathbb E X(h)^2/2].
\]
选 $k$ 使 $\psi_{2^k}$ 在所有 $\lambda A$ 上等于一。由精确尺度流与径向窗方差的单调性，$X_{2^{-j}/\lambda}(f)$ 等律于 $X_{2^{-j}}(g)$，其中 $g=f_\lambda/\sqrt{V_{\mu_j}(\lambda)}$ 且 $|g|\le h=B\psi_{2^k}$。此包络方差在所有 $j$ 上有共同上界（固定尺度比），其四阶缺口为 $B^4 V_{\mu_j}(2^k)^2 D_{j+k}$。这就证明上界。反向取 $f=\psi,\lambda=1$。特征函数与高斯之差的四次项绝对值是 $D_j/24$。将同一矩不等式从 $2m=6$ 起求和可得其余项绝对值至多 $D_j(e^{1/2}-1)/24$，故得下界。

先前[有限簇与删域推导](palm-deletion.md)将 $D_j$ 表成原成对抽簇律下 $3\Delta(C)-u_C^2$ 的期望，并给出小质量区的误差。由 (4)，原格距上该带符号期望的对数平均，控制整段尺度上所有上述特征响应向同协方差高斯形状的偏离。这保持原归一化；不同格距的协方差本身仍需比较。

## 与原格距唯一性的关系

对一个确定的原格距经验极限 $\Pi$，$\int D\,d\Pi$ 就是该前缀序列上原光滑窗四阶缺口的极限平均，因为 $D$ 连续。正的极限平均使非高斯分支具有正权重，(1)–(3) 遂作用于一批实际原模型切线。该正性尚缺估计；即使仅发现一条非高斯子列，该子列也可占对数密度零。缩放已取出的切线时，以上结论控制其自身两端。在原格点尺度上排除高斯经验极限、选出单一四阶振幅，再控制不同正源的联合响应，仍是独立的缺口。
