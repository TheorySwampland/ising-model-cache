# 用归一化窗消去二点接触质量

记 $R=1/a$、$h=\psi$、$b_R=V(1/R)^{-1/2}$，$G(z)=\langle\sigma_0\sigma_z\rangle$。$f,g$ 为实紧支光滑探针。按同一位移合并平移，并对 $z$ 与 $-z$ 取平均，定义
\[
 A_R^{fg}(z)=\frac{1}{2R^3}\sum_x f(x/R)\{g((x+z)/R)+g((x-z)/R)\},\qquad
 c_R=\frac{A_R^{fg}(0)}{A_R^{hh}(0)},\quad L_R(z)=A_R^{fg}(z)-c_RA_R^{hh}(z).
\]
设 $v_R=b_R^2R^3\asymp1/\chi_R$。固定窗的方差等于一，故相对协方差有精确公式
\[
 C_R(f,g):=\mathbb E X_{1/R}(f)X_{1/R}(g)=c_R+v_R\sum_z G(z)L_R(z). \tag{1}
\]
$c_R$ 仅含确定性求积，极限为 $\int fg/\int h^2$。位移零处 $L_R(0)=0$；中心差分 Taylor 界给 $|L_R(z)|\le C_{f,g,h}|z/R|^2$。特别地，(1) 的求和去掉 $|z|_\infty\le\varepsilon R$ 时，全部实格距上的误差为
\[
 C_{f,g,h}\varepsilon^2\frac{\chi_{\varepsilon R}}{\chi_R}\le C_{f,g,h}\varepsilon^2,\qquad 0<\varepsilon\le1 .\tag{2}
\]
这使可能随格距移动的短距二点质量，在所有相对协方差比较中留下一个已知的标量项。

## 对数尺度上的积分误差

令点表示对 $\log R$ 求导，固定格点指标 $x,z$。把 $f$ 换成 $-(x/R)\cdot\nabla f(x/R)$ 对应的测试函数 $\mathcal Df(y)=-y\cdot\nabla f(y)$，即可写成
\[
 \dot A_R^{fg}=-3A_R^{fg}+A_R^{\mathcal Df,g}+A_R^{f,\mathcal Dg} .
\]
$c_R,\dot c_R$ 一致有界，$\dot L_R(0)=0$，故相同二次界控制 $\dot L_R$。又 $\dot v_R/v_R=3-2\mathbb E[X_{1/R}(h)X_{1/R}(\mathcal Dh)]$ 一致有界。先对完整恒等式 (1) 求导，随后把导数中的求和限制在 $|z|_\infty>\varepsilon_RR$。从 $R_0$ 到任意 $T\ge R_0$，所得积分与 $C_T-C_{R_0}$ 的差至多
\[
 C\int_{R_0}^T\varepsilon_R^2\frac{dR}{R}. \tag{3}
\]
计算中保留 $\dot c_R$，或者直接用已知的端点差 $c_T-c_{R_0}$。此处未对移动截断求导。取 $\varepsilon_R=(1+\log R)^{-p}$、$p>1/2$，则 (3) 与[所有高阶的立方碰撞误差 (5)](separated-scale-response.md)同时有一致趋零的积分尾。于是即使出现接触切线，检验全实格距矩的 Cauchy 性也只需处理相应的分离构型积分及已知的求积项。

## 在固定开集上识别整个场律

另有一个无需积分的判据。对每个偶数 $m\ge2$，预先指定一个非空的分离构型开集 $O_m\subset\operatorname{Conf}_m(\mathbb R^3)$，可取为 $m$ 个两两分离小球的笛卡儿积，并取其中的可数稠密集。若归一化格点连通核
\[
 (b_R R^3)^m U_m(\lfloor R y_1\rfloor,\ldots,\lfloor R y_m\rfloor)
\]
在每个这样的稠密集上逐点随 $R\to\infty$ 有极限，则原场全实格距唯一；条件也为必要。可分别将同一判据用于二次幂和三次幂网格，再用既有的双网格升级。

事实上，每条律收敛子列都有分离点核的局部一致收敛。两个切线的阶 $m$ 连通核在稠密集匹配便在 $O_m$ 匹配，其实解析性与三维分离构型空间的连通性使二者处处匹配。对 $m=2$，固定 $\varepsilon$ 时，用连续截断去掉小位移并由紧集格点收敛作 Riemann 求和。(1)–(2) 识别每对光滑探针的完整协方差。对 $m\ge4$，同法将归一化格点连通和截至分离构型，删去部分的绝对值在取极限后至多 $C_m\varepsilon^3$，令 $\varepsilon\downarrow0$。零场奇阶为零，矩–累积量恒等式、共同矩界及矩确定性给出全场律一致。反向来自同一分离点收敛定理。二点步骤还可以直接把共同分离核代入窗归一化，唯一求出接触系数。

本判据保留原临界模型的共同方差归一化。各阶固定分离开集上的振幅仍须由格点控制；仅有解析性未给出这种控制。[紧性、分离点解析性与格点局部一致收敛](../input/foundation.md)
