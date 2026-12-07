# 实外场选取的六阶响应与 Lee–Yang 零点

取原模型的临界无限自由态，以单元原窗 $\psi$ 置
$M_R(f)=\sum_{x\in\mathbb Z^3}f(x/R)\sigma_x$、
$V_R=\operatorname{Var}M_R(\psi)$、$K_R=-\kappa_4(M_R(\psi))$、
$D_R=K_R/V_R^2$。固定 $p>3$，取一个处处严格正的可和包络
$g(u)=(1+|u|^2)^{-p/2}$。定义实际六阶量和实际复外场响应
\[
 d_R=\frac{\kappa_6(M_R(g))}{K_R^{3/2}},\qquad
 A_R(f)=\frac{-\kappa_4(M_R(f))}{K_R},\qquad
 Z_R(z;f)=
 e^{-z^2\operatorname{Var}M_R(f)/(2\sqrt{K_R})}\,
 \mathbb E_c\exp\{zM_R(f)/K_R^{1/4}\}.                                    \tag{1}
\]
$K_R^{-1/4} M_R(f)=D_R^{-1/4}Y_R(f)$，其中 $Y_R(f)=M_R(f)/\sqrt{V_R}$。因此 (1) 在近高斯尺度使用随原场缺口增长的探测参数。[固定参数的首项修正](fourth-correction.md)对应的格点外场比 (1) 小 $D_R^{1/4}$ 倍。

## 一个正外场样本控制全部有符号局部源

无条件有 $c_p\sqrt{D_R}\le d_R\le C_p$。设 $t\ne0$ 为单个固定实数，则
\[
 c_{p,t}d_R\le \log Z_R(t;g)+t^4 A_R(g)/24\le C_t d_R.                       \tag{2}
\]
对任意实际尺度列，以下三个条件等价。

1. $d_R\to0$。
2. (2) 的实外场样本趋于零。
3. 对每个固定紧集 $B\subset\mathbb R^3$、每个振幅上界 $L$ 和复参数盘 $|z|\le T$，全部支撑在 $B$ 且 $\|f\|_\infty\le L$ 的实光滑源一致满足
\[
                 Z_R(z;f)-\exp\{-z^4 A_R(f)/24\}\longrightarrow0.               \tag{3}
\]
当 $d_R$ 充分小时，(3) 的误差至多 $C_{B,L,T}d_R$，同样控制从零延拓的对数差。联合源 $\sum_j t_j f_j$ 的实线性组合亦在这个一致性内。沿选好[四点形状](fourth-correction.md) $\Theta_R\rightharpoonup\Theta$ 的子列，每个固定 $f$ 的极限是 $\exp[-z^4\Theta(f^{\otimes4})/24]$。在 (3) 的逆向只须假设每个固定非负紧支光滑 $f$ 在一个固定 $t\ne0$ 处的点态渐近。

**统一窗界。** 以固定边长的宏观小立方 $Q_j$ 覆盖空间，记 $N(f)=\sum_j\sup_{Q_j}|f|$。小立方可由一个原窗的整数平移和统一常数上盖。平移不变性、二槽 Cauchy–Schwarz 和[四槽 Hölder](window-holder.md) 分别给
\[
 \operatorname{Var}M_R(f)\le C N(f)^2V_R,\qquad
 |\kappa_4(M_R(f))|\le C N(f)^4 K_R .
\]
$N(g)<\infty$，且 $g\ge c\psi$；对其方差和负四阶还各有反向界。固定 $R$ 时 $M_R(g)$ 有界，截断 $g$ 再放大支撑可按绝对收敛传到真实无限体积随机变量。

**正源的零点。** 对 $h\ge0$、$N(h)<\infty$，记 $c_i$ 为 $M_R(h)/K_R^{1/4}$ 关于复外场的正虚零点之逆平方，含重数。Lee–Yang 乘积在补偿方差后给
\[
 Z_R(z;h)=\prod_i(1+c_i z^2)e^{-c_i z^2},\quad
 \sum_i c_i^2=A_R(h)/12,\quad
 \sum_i c_i^3=\frac{\kappa_6(M_R(h))}{240K_R^{3/2}} .                       \tag{4}
\]
可先作格点源截断及有限图极限，或直接用正源的 Lee–Yang 零点定理及整函数分解。固定 $R$ 时该加权磁化有界，矩母函数指数型、偶对称、零点纯虚，按正负零点配对的乘积无额外二次高斯项；取二阶系数得 $\sum c_i=\operatorname{Var}M_R(h)/(2\sqrt{K_R})$。[原窗乘积的无限体积传递](stationary-fourth.md) 同样可用于此处。由 $\sum c_i^3\le(\sum c_i^2)^{3/2}$ 和 $(\sum c_i^2)^2\le(\sum c_i)(\sum c_i^3)$ 得 $d_R$ 的两界。对 $x\ge0$，
\[
 \frac{x^3}{3(1+x)}\le \log(1+x)-x+x^2/2
       =\int_0^x\frac{u^2}{1+u}\,du\le x^3/3.
\]
逐项取 $x=t^2c_i$ 且 $\max c_i\le\sqrt{A_R(h)/12}$，证明 (2)，并给出相同的任一非负紧支源版本，其右侧换成该源自身六阶量。

**带符号源与逆向。** 零场标号六点核 $U_6\ge0$ 包括重复点，可直接由[逐标记符号定理及有限图穷尽](overlap-order.md)取得。给定 $B,L$，选非负紧支 $h\ge|f|$，有 $0\le h+sf\le C_{B,L}g$ 对一切 $s\in[-1,1]$ 成立。由六点正性和 (4)，每个 $h+sf$ 的 $\sum c_i^3\le C_{B,L}d_R$，故 $\max c_i\le(C_{B,L}d_R)^{1/3}$。对 $m\ge3$，(1) 中未补偿变量 $M_R(h+sf)/K_R^{1/4}$ 的 $2m$ 阶累积量除以 $(2m)!$ 后绝对值是 $\sum c_i^m/m\le (C_{B,L}d_R)^{m/3}/m$。这是关于 $s$ 的 $2m$ 次以内多项式的绝对值；最高项就是 $f$ 自身的累积量系数。Chebyshev 首项界代价至多 $2^{2m-1}$，与 $|z|^{2m}$ 相乘后在每个固定复盘上对 $m\ge3$ 求和，得到 $O_{B,L,T}(d_R)$。先在零附近等同矩母函数的对数，再由解析延拓证 (3)。

反向取 $0\le g_L\le g$ 为光滑紧支截断，$N(g-g_L)\to0$。六槽标号型对非负 $f_i$ 服从
\[
         U_6(f_1,\ldots,f_6)\le C K_R^{3/2}\prod_i N(f_i),                    \tag{5}
\]
此处槽位代入格点函数 $f_i(\cdot/R)$。分别归一到 $N(f_i)=1$，以六点正性把左边界在 $\kappa_6(M_R(\sum_i f_i))/6!$ 下，再用 (4) 与统一四阶窗界即可。(5) 控制截断的六阶尾部，结合 (2) 的紧支源版本得 $d_R\to0$。

## 所有实格距的六阶传递

设 $S=qR$，$q\ge1$。对全部充分大实数 $R$，
\[
       c_p q^{-15} d_R\le d_S\le C_p q^{6p-9/2}d_R,\qquad
       |\partial_{\log R}^{\,l}d_R|\le C_{p,l}d_R\quad(l\ge1).               \tag{6}
\]
确实 $g(x/S)\le q^p g(x/R)$ 给六阶分子上界 $q^{6p}$。大原窗的正球内能装入至少 $c q^3$ 个互不交支撑的整数平移小原窗，保留逐个平移窗的自身四阶项，用四点正性得 $K_S\ge c q^3 K_R$；有界 $q$ 用径向原窗嵌套。这证明右侧。为得左侧，在 $|b|\le S$ 内以间隔 $\asymp R$ 的整数平移 $b$ 放置 $\asymp q^3$ 个 $g((x-b)/R)$。当 $|x|\le2S$ 时其和因 $p>3$ 一致有界；当 $|x|>2S$ 时其和至多 $Cq^3(|x|/R)^{-p}\le Cg(x/S)$。故全域均被 $Cg(x/S)$ 支配，每个平移的自身六阶项都可保留，得六阶分子至少为 $c_pq^3$ 倍。结合 $K_S\le Cq^{12}K_R$ 得左界。每个固定阶有 $|\partial_{\log R}^{\,l}g(x/R)|\le C_{p,l}g(x/R)$；六点正性与商微分、原四阶的导数界即证末式。

例如 $d_{R_j}\to0$ 时，$R_j\le S\le R_j L_j$ 且 $L_j^{6p-9/2}d_{R_j}\to0$ 的所有真实格距上一致有 (3)，向小尺度则允许 $(R_j/S)^{15} d_{R_j}\to0$。若 $R_j\uparrow\infty$ 且相邻间隙满足 $(R_{j+1}/R_j)^{6p-9/2}d_{R_j}\to0$，则全实尺度均有 (3)，且 $D_R\to0$。可任取 $p>3$；当按单独选定的 $p$ 检测趋零时，定性条件彼此等价，均由紧支测试源刻画。

## 无四次纯化时的高阶零点谱

为直接描述每个非纯化子列，把 (4) 的 $g$ 源逆平方按 $c_{1,R}\ge c_{2,R}\ge\cdots$ 排列并补零。从任意序列可取共同子列使 $A_R(g)\to a>0$，$c_{i,R}\to c_i$ 对每个 $i$ 成立。置 $s=a/12-\sum_i c_i^2\ge0$。实际磁场变换在全复平面上局部一致趋于
\[
              e^{-s z^4/2}\prod_{i\ge1}(1+c_i z^2)e^{-c_i z^2}.              \tag{7}
\]
在紧复盘上取 $n$ 足够大使 $|z^2 c_{n+1,R}|\le1/2$，此由有序序列的均匀平方和界得出。尾部对数与 $-z^4\sum_{i>n}c_{i,R}^2/2$ 相差至多 $C_T c_{n+1,R}\sum_{i>n}c_{i,R}^2$，且 $\sup_R c_{n+1,R}\le C/\sqrt n$。对头部取有限乘积，先过子列极限再令 $n\to\infty$，包括头部零点。非零 $c_i$ 由极限函数虚轴零点及重数唯一决定，$s$ 由四次系数确定。

若 $d_R\ge\varepsilon>0$，由 $\sum c_i^3\le c_{1,R}\sum c_i^2$ 及 $A_R(g)\asymp1$ 得 $c_{1,R}\ge c_p\varepsilon$。首个 Lee–Yang 零点在 (1) 的放大单位中有正下界与有限上界，且所有 $m\ge3$ 都有
\[
 \,\frac{(-1)^{m-1}\kappa_{2m}(M_R(g))}{(2m)!K_R^{m/2}}
       =\frac1m\sum_i c_{i,R}^m\ge(c_p\varepsilon)^m/m .
\]
若 $d_R\to0$，则 $c_{1,R}\to0$，反向也由同一不等式成立。纯四次极限正好等于这个实际正包络的首零点在放大单位中趋于无穷。(6) 约束这两类行为在相邻格距间变化的速度。哪一类在原模型无条件发生，或者 (7) 与四点形状在全尺度是否唯一，尚无选择证明。

同一原包络还给出无需选子列的全阶比较。令 $\xi_R$ 为 $\mathbb E_c e^{wM_R(g)}$ 的第一个正虚零点的模，$b_{i,R}$ 为其全部正虚零点之逆平方。因 $b_{i,R}=\sqrt{K_R}c_{i,R}$，对任意整数 $m\ge2$，
\[
 1\le\frac{\|(b_{i,S})\|_{\ell^m}}{\|(b_{i,R})\|_{\ell^m}}\le q^{2p},
 \qquad
 1\le\frac{\xi_R}{\xi_S}\le q^p .                                            \tag{8}
\]
对正权重源，零点 $m$ 次幂和是原标号 $(-1)^{m-1}U_{2m}$ 积分的固定正倍数。逐点 $g_R\le g_S\le q^p g_R$，所以每个 $2m$ 阶积分夹在 $1$ 与 $q^{2mp}$ 倍之间。取 $m$ 次根得首式，令 $m\to\infty$ 给原磁场首零点结论。相同证明给原紧支径向非增窗的首零点随 $R$ 单调不增。正可和包络才使用 (8) 的双侧常数一比较。用 (6) 证明中的整数平移包装，还能得与 $m$ 无关的下界 $\|(b_{i,S})\|_{\ell^m}\ge c_p q^{3/m}\|(b_{i,R})\|_{\ell^m}$。故对 (1) 放大单位的全部源谱，
\[
 c_p q^{3/m-6}\|(c_{i,R})\|_{\ell^m}
 \le \|(c_{i,S})\|_{\ell^m}
 \le C_p q^{2p-3/2}\|(c_{i,R})\|_{\ell^m}\qquad(2\le m\le\infty).
\]
这些比较也同时控制首零点内的完整补偿特征函数。写
$P_R(t)=-\log\mathbb E_c e^{itM_R(g)}-t^2\operatorname{Var}M_R(g)/2$，
则对 $q^p|t|<\xi_R$ 有 $P_R(t)\le P_S(t)\le P_R(q^p t)$。此处展开项 $t^{2m}\sum_i b_{i,R}^m/m$ 从 $m=2$ 起均非负，且 (8) 保证三个实对数都在相应首零点以内。

## 原零场磁化的精细尾概率

设 $D_R\to0$，$\Phi$ 为标准正态分布函数。对每个固定 $x>0$，原归一化紧窗在临界放大参数满足
\[
 \frac{\mathbb P_c\{Y_R(\psi)\ge xD_R^{-1/4}\}}{1-\Phi(xD_R^{-1/4})}
       =Z_R(x;\psi)[1+O_x(D_R^{1/4})],\quad
 e^{-x^4/24}\le Z_R(x;\psi)
 \le\exp\!\left[-\frac{x^4}{24(1+x^2/\sqrt{12})}\right]<1.                    \tag{9}
\]
在此前的所有中偏差尺度，若 $u_R\to\infty$、$u_R D_R^{1/4}\to0$，则
\[
       \frac{\mathbb P_c\{Y_R(\psi)\ge u_R\}}{1-\Phi(u_R)}
                =1+O(u_R^{-1}+u_R^4D_R).                                      \tag{10}
\]
(9) 两个显式常数来自 $v^2/[2(1+v)]\le v-\log(1+v)\le v^2/2$ 及 $\sum c_i^2=1/12$。两处均取真实零场分布。特别地，原窗尾概率在 $D_R^{-1/4}$ 处开始同标准正态尾部有一致的严格相对缺口。

对 (1) 的正包络 $g$，置 $X=M_R(g)/K_R^{1/4}$、$T=\operatorname{Var}X\asymp D_R^{-1/2}$。同一估计给
\[
 \frac{\mathbb P_c(X\ge xT)}{1-\Phi(x\sqrt T)}
          = Z_R(x;g)[1+O_{p,x}(T^{-1/2})].
                                                                                \tag{11}
\]
因此在任一 $D_R\to0$ 的原序列上，(3) 还等价于一个零场尾部样本的饱和：
$e^{x^4 A_R(g)/24}\mathbb P_c(X\ge xT)/(1-\Phi(x\sqrt T))\to1$。在 (3) 已成立时，对每个带符号紧支源 $f$ 也有 (11) 的 $1+o(1)$ 版本，条件是其自身 $T=\operatorname{Var}M_R(f)/\sqrt{K_R}\to\infty$，这时 $Z_R(x;f)=\exp[-x^4 A_R(f)/24]+o(1)$。

**倾斜律的区间估计。** 先对 $\psi,g$ 证明。写 $X=M_R(f)/K_R^{1/4}$、$T=\operatorname{Var}X$ 和 $Z(z)=Z_R(z;f)$。零点乘积给全复平面上的 $|Z(z)|\le\exp(C|z|^4)$，因为 $|1+w|^2\le e^{2\operatorname{Re}w+|w|^2}$ 且 $\sum c_i^2\le C$。对固定 $x>0$，$Z(x)\ge e^{-C x^4}$ 且 $m=Z'(x)/Z(x)$ 一致有界。以 $e^{xX}/\mathbb E e^{xX}$ 倾斜后，$(X-xT-m)/\sqrt T$ 的特征函数精确为
\[
                   e^{-s^2/2} e^{-ims/\sqrt T}
                         Z(x+is/\sqrt T)/Z(x).
\]
任取固定 $a>0$。当 $|s|\le a\sqrt T$，紧盘上的一致导数界以及 $m$ 的选择使该式与 $e^{-s^2/2}$ 之差至多 $C_{a,x}e^{-s^2/2}s^2/T$。当 $a\sqrt T\le|s|\le b T$，$b>0$ 选取充分小，$|x+is/\sqrt T|^4\le C_{a,x}s^4/T^2\le C_{a,x} b^2 s^2$。故该段特征函数绝对值至多 $C_x e^{-s^2/4}$。使用[Esseen 平滑不等式，附录 A.6](https://www.weizmann.ac.il/math/sarigo/sites/math.sarigo/files/uploads/transferoperatorcourse-bonn.pdf#page=45)，在 $bT$ 截断，其积分误差是上述特征函数差除以 $|s|$ 的积分，至多 $C_x/T$；截断误差至多 $C/(bT)$。因此**所有区间** $I$ 同时满足
\[
 \big|\mathbb P_x\{X-xT\in I\}-\mathbb P\{N(m,T)\in I\}\big|\le C_x/T,          \tag{12}
\]
端点含否均可。特别地，对固定有界区间 $I$，倾斜概率是 $|I|/\sqrt{2\pi T}+O_{I,x}(T^{-1})$。此处频段足够长，区间误差比主项小一个 $T^{1/2}$ 因子，不需假设磁化有密度。

对 $y\mapsto e^{-xy}\mathbf1_{y\ge0}$ 用 (12) 或有界变差积分，倾斜期望与 $N(m,T)$ 对此函数的期望相差 $O_x(T^{-1})$。后者等于 $(x\sqrt{2\pi T})^{-1}[1+O_x(T^{-1})]$，用 $m=O_x(1)$ 展开高斯密度并对 $y\ge0$ 积分即得。还原倾斜乘以 $e^{-x^2T/2}Z(x)$，再用正态尾等价，给 (9)、(11)。(10) 取 $X=u_RY_R(\psi)$、$T=u_R^2$、$x=1$。对应补偿函数是 $Z_R(z u_R D_R^{1/4};\psi)$，其全复上界常数一致，且在 $z=1$ 的对数绝对值至多 $C u_R^4D_R$，故同一论证成立。

最后，对满足 (3) 的带符号源，$Z_R$ 在每个给定复盘上最终一致有界，$Z_R(x)$ 一致远离零，$m$ 一致有界。Esseen 截断改在 $H\sqrt T$，其中 $H>a$ 任意固定。小频段的积分仍是 $O_{a,x}(T^{-1})$；从 $a\sqrt T$ 至 $H\sqrt T$ 用此固定盘上的界乘 $e^{-s^2/2}$，积分指数小。截断误差至多 $C/(H\sqrt T)$，常数 $C$ 与 $H$ 无关。先令 $R\to\infty$ 再令 $H\to\infty$，得到 (12) 的 $o(T^{-1/2})$ 形式，足以保留 (11) 的精确前因子。
