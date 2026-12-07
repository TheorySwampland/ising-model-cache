# 原斜层整壁牵引的磁动量校准及零动量三磁读数

取原最近邻零场 Ising 律。先在周期横截面的柱中计算，温度参数为无量纲的 $\beta>0$，特别可取 $\beta_c$。层号是 $x_2+x_3$，层内坐标为 $(z,j)=(x_1,x_2)$，$j$ 周期为 $N$。写 $A,B,C$ 分别为层号 $0,1,-1$ 的自旋。两条上行原键从 $A_{zj}$ 通到 $B_{zj}$ 和 $B_{z,j+1}$，两条下行原键通到 $C_{zj}$ 和 $C_{z,j-1}$。因此在此定向下，完整的原斜面单位轴键牵引是
$$
 D=\beta\sum_{z,j}A_{zj}(B_{z,j+1}-B_{zj}+C_{z,j-1}-C_{zj}).
 \tag{1}
$$
下文把上行部分记为 $U$。以该壁为界，严格坐标切移把 $B$ 和整个上半柱沿 $j$ 重标一格。如果上下准备的读数各自都在整步平移下不变，则该几何的有号读数严格为零。

## 原斜键的条件核

在上行壁把 $e_2,e_3$ 两种原键强度改为 $\beta(1+\delta),\beta(1-\delta)$。这是 $|\delta|\le1$ 的有限铁磁调节，零处导数的得分恰为 $U$。把在 $A$ 及以下的原键、全部下侧磁源先并入以 $A$ 为变量的边缘权 $F(A)$；上方准备可任意。余下的跨层核为
$$
 V_\delta(A,B)=\prod_i
 e^{\beta A_i[(1+\delta) B_{i+1}+(1-\delta)B_i]},
$$
其中 $i+1$ 表示同一 $z$ 行的下一格。对固定 $B$，按此核归一的 $A_i$ 彼此独立，条件均值和总权为
$$
 m_i^\delta=t\bar B_i+\tfrac12\tanh(2\beta\delta)\Delta B_i,
 \qquad \bar B_i=(B_i+B_{i+1})/2,\quad
 \Delta B_i=B_{i+1}-B_i,\quad t=\tanh(2\beta),
$$
$$
 Z_\delta(B)=Z_0(B)\cosh(2\beta\delta)^{\#\{i:B_i\ne B_{i+1}\}}.
 \tag{2}
$$
分别代入相等、相反的两类 $B$ 即得。将 $F$ 写为唯一的多线性 Walsh 多项式 $p$，则 $\sum_A V_\delta(A,B)F(A)=Z_\delta(B)p(m^\delta)$。故原半空间任意准备的整壁导数有完全精确的表示
$$
 Pp(B)=p(t\bar B),\qquad
 Jp(B)=\beta\sum_i\Delta B_i(\partial_i p)(t\bar B),
 \qquad V_0'F=Z_0 Jp .
 \tag{3}
$$
$Z_0'=0$ 已包含于 (2)。若下侧为真三维半空间，即在 $p$ 中使用其实际边缘权。无需独立假设下半空间的原自旋。

写 $p$ 的齐次 $d$ 次系数为有序 $d$ 重核，在重坐标赋零，做每个切向坐标的离散 Fourier 展开。对于某组切向动量 $k_a$，令 $v_a=(1+e^{ik_a})/2$、$q_a=e^{ik_a}-1$。以 $B_j=e^{ikj}$ 约定相位，(3) 两边附在相应 $d$ 重分量上的多项式乘子分别为
$$
 t^d\prod_a v_a,\qquad
 \beta t^{d-1}\sum_a q_a\prod_{b\ne a}v_b .                         \tag{4}
$$
可直接把每个 $B_{i+1}$ 在 Fourier 展开中乘以 $e^{ik}$ 核对；$B_i^2=1$ 导致的降次不影响这个输入频率恒等式。在分母非零处其比为 $2i\beta\coth(2\beta)\sum_a\tan(k_a/2)$；遇 $k_a=\pi$ 使用 (4)。单磁腿上一切动量均有 Cayley 恒等式 $(1+S)Jp=2\beta\coth(2\beta)(S-1)Pp$，其中 $S B_j=B_{j+1}$。原一侧牵引若按 $t/\beta$ 校准，在所有腿均有 $|k_a|\le\epsilon<1$ 的次数 $d$ 固定分量上，与中央整步刚性差的乘子之差除以 $t^d\prod v_a$ 至多 $C_d\epsilon^3$；这是 $2\sum_a\tan(k_a/2)-\sin(\sum_a k_a)$ 的 Taylor 界。若总动量为零且 $d\le2$，(4) 的导数分子恒为零，含单腿到达 $\pi$ 的配置。原半柱的普通体磁源准备一般含多种 Walsh 次数及高的相对动量，低频估计仅适用于所指投影。

## 三个下壁磁因子第一次给出零总动量牵引

固定一行并暂略 $z$。取周期三磁和
$$
 p(A)=\sum_j A_j A_{j+1} A_{j+3},\qquad
 H(B)=-\frac{\beta t^2}{4}\sum_j
         \Delta B_j\,\Delta B_{j+1}\,\Delta B_{j+3}.
 \tag{5}
$$
有逐构形关系 $Jp=H$。对三项的乘积，将 $B_{i+1}=\bar B_i+\Delta B_i/2$ 与 $B_i=\bar B_i-\Delta B_i/2$ 分别代入，端点乘积差等于 $\sum_i\Delta B_i\prod_{b\ne i}\bar B_b+\tfrac14\prod_i\Delta B_i$。对 $j$ 求和后端点差望远镜为零，给出符号与 $1/4$。$p,Pp,H$ 各自均在平移一格后不变。

以下在**未经变形的三维临界律**里，把 (5) 化为全壁 $D$ 的可测有号比较。给定下侧正读数
$$
 W=\exp\!\left[-\beta\sum_{e\in\mathcal E}\sigma_{e^-}\sigma_{e^+}\right].
$$
$\mathcal E$ 取所有碰到本行 $A$ 的非上行原键，以及所有碰到同一行 $C$ 的原键，重合键只取一次。它只用闭下半柱，平移不变，$|\mathcal E|\le10N$。定义 $\langle F\rangle_W=\langle W F\rangle/\langle W\rangle$。则
$$
 \boxed{\quad
 \frac{\langle D\,[W p(A)]\, H(B)\rangle
       -\langle D\, W\,[Pp(B)H(B)]\rangle}{\langle W\rangle}
       =\langle H(B)^2\rangle_W\ \ge c_\beta N .\quad}                \tag{6}
$$
这里未作任何法向长度或横向热力学极限。两项中各自的上下读数都严格具有零总切向动量，因而两项的真实整步切移及其中心差均逐格为零；均匀 Perron 边界或自由边界沿切向同样适用。$D$ 在原律中均值为零，所以用居中的原线性响应亦同。式 (6) 因而在整个原斜壁上定量检出经受这两个下侧准备的单位轴键差与刚性平移动量的差。

证明 (6)。在 $W$ 倾斜下，本行 $A$ 只保留两条到 $B$ 的原键，给定其余自旋时为均值 $t\bar B_i$ 的独立变量。本行 $C$ 均为独立公平自旋，并与其余变量独立。因此 $p(A)-Pp(B)$ 的条件均值为零，$D$ 的其他行部分逐项消去，本行下键部分因 $C$ 均值为零亦消去。对本行上键使用 (3)；也可逐点用
$$
 \mathbb E_W[A_i(p-Pp)\mid B,\text{其余外部}]
        =(1-t^2\bar B_i^2)\partial_i p(t\bar B),\qquad
 \Delta B_i\bar B_i=0 .
$$
这给出 (6) 的等号。给定本行 $B$ 之外的所有自旋后，本行 $B$ 中任意两点并无最近邻原键，故条件独立，且各点条件方差均至少 $v_\beta=\operatorname{sech}^2(6\beta)$。对 (5) 的三差乘积展开并求和，留下的三点型（已把各型的所有平移求和）是
$$
 -(0,1,2)-(0,2,4)+(0,2,3)+(0,1,4).
$$
$N\ge9$ 时连续三点型与其余型互异。将 $B_i$ 换成其条件中心化变量加条件均值，所有最高次系数保留。$N$ 个连续三点单项相互条件正交，每个平方均值至少为 $v_\beta^3$。这证明 (6)，可取 $c_\beta=(\beta t^2/4)^2v_\beta^3$。按 $W$ 归一的两项至少一项绝对值为 $c_\beta N/2$。其原下侧权的归一一致范数上界为 $\exp(20\beta N)$；该检验限定了真实壁算符，未给未经行权准备的分离光滑体磁窗以非零幂下界。

## 有限支撑的原条件读数

给定同一行有限点集 $I$ 及仅依赖 $A_I$ 的多线性 $p$。对 $i\in I$ 令 $h_i$ 为本点四个非上行邻居产生的原场（含 $\beta$），$b_i=\beta(B_i+B_{i+1})$。原律中给定 $A_I$ 以外所有自旋时这些点条件独立。取实际可测局部变量
$$
 W_I=\prod_{i\in I} e^{-h_i A_i}\frac{\cosh(h_i+b_i)}{\cosh b_i},
 \qquad O_I=W_I[p(A_I)-p(t\bar B_I)] .
$$
其条件质量严格为一指的是 $\mathbb E[W_I\mid A_{I^c},B,C,\ldots]=1$；$\|W_I\|_\infty\le e^{8\beta|I|}$。记 $G$ 为任意不读这几个 $A_i$ 的有界外部观测，所有其余上下层点和磁积均可使用。在**原律**中有
$$
 \langle O_I G\rangle=0,\qquad
 \langle D O_I G\rangle=
 \beta\sum_{i\in I}\Big\langle
 G\,\partial_i p(t\bar B_I)\,
 [\Delta B_i+(C_{i-1}-C_i)(1-t^2\bar B_i^2)]
 \Big\rangle .                                                        \tag{7}
$$
证明为上一条件协方差在 $I$ 内逐点计算；$D$ 中锚在 $I$ 以外的每一项都因条件零均值消去。式 (7) 可逐个固定 $I$ 直接在无限格理解为任意包含 $I$ 的有限壁和，外余项精确为零。它给出有限支撑、跨壁的接触读数。式 (6) 的上下独立平移检验则用了长度为 $N$ 的行权。二者的准备和尺度有别；原普通磁窗下的完整 Ward 归一仍须控制 (3) 中真实下半空间边缘的高相对动量和高磁次数。

## 未经重权的整面零动量读数

对原态还有一个只读三层的有界检验。取 $z,j$ 周期分别为 $M\ge3,N\ge9$，记 $V=MN$；法向先取含这三层的自由边界有限柱。给定下侧 $(C,A)$ 的切向平移轨道与上侧 $B$ 的切向平移轨道，允许这两份记录各自丢失原点。可以由它们构造 $|F|\le1$，使所有充分大 $V$ 均有
$$
 \langle D F\rangle\ge c_\beta\sqrt V,\qquad
 \langle F\rangle_{\text{上半刚性切移 }s}
       -\langle F\rangle=0 \quad(s\in\mathbb Z/N).                    \tag{8}
$$
这里的读数均在同一未经添键、删键或重权的原柱律中计算。$F$ 是两侧轨道的**联合**函数，在有限截面可以展开成下、上分别平移不变的读数乘积的有限和；下面直接给一个有界公式，无需估计该展开的项数。常数与柱高无关，亦可取无限柱极限。

对 $s\in\mathbb Z/N$ 写上行跨键能
$$
 E_s=\beta\sum_{zj} A_{zj}(B_{z,j+s}+B_{z,j+s+1}).
$$
以 $D_s$ 记 (1) 中上侧 $B$ 改读 $B_{z,j+s}$ 的值。对所有使 $E_s$ 最大的 $s$ 取 $D_s$ 的算术平均 $\widehat D$。上下各自平移只重排这组相对角标，故 $F=\operatorname{sgn}(\widehat D)$ 仅用上述两份轨道，这已证明 (8) 第二式。真正 $D$ 与 $\widehat D$ 在原测量中不相等的概率满足
$$
 \mathbb P(\widehat D\ne D)\le(N-1)e^{-a_\beta V}.                    \tag{9}
$$

为证 (9)，令 $Z_s$ 为把原跨键改读为 $E_s$ 的配分函数。重标整个上半柱给 $Z_s=Z_0$。将 $E_0,E_s$ 换成算术平均的配分函数记为 $Z_{1/2}$，在本段中依赖于固定的 $s\ne0$。原律中
$$
 \mathbb P(E_s\ge E_0)\le \mathbb E\exp[(E_s-E_0)/2]=Z_{1/2}/Z_0 .
$$
选互不近邻的 $A$ 点集 $I$，取 $z$ 周期环上的独立行即可得 $|I|\ge V/3$。给定其余自旋，以 $h_i$ 记其非跨壁原场，$x_i=\beta(B_i+B_{i+1})$、$y_i=\beta(B_{i+s}+B_{i+s+1})$。分别将这批 $A$ 在 $0,s,1/2$ 三个权中求和；由于 $I$ 无内部最近邻键，前两个结果几何平均与中点结果之比正好是
$$
 \prod_{i\in I}\frac{\sqrt{\cosh(h_i+x_i)\cosh(h_i+y_i)}}
                        {\cosh(h_i+(x_i+y_i)/2)} .
$$
对其余自旋求和并用 Cauchy–Schwarz，得 $Z_0/Z_{1/2}$ 大于等于该乘积的中点期望。$|h_i|\le4\beta$，在 $[-6\beta,6\beta]$ 上 $(\log\cosh)''\ge v_\beta$，故每因子对数至少 $v_\beta(x_i-y_i)^2/8$。取指数的 Jensen 界。中点模型仍为铁磁，任意一个格点的总耦合至多 $6\beta$，故给任意不超四个 $B$ 点指定一组符号，条件概率至少 $b_\beta^4$，其中 $b_\beta=(1+e^{12\beta})^{-1}$。非零 $s$ 对应不同的无序邻对，指定只在两邻对的对称差里翻转一个点即可令 $|x_i-y_i|\ge2\beta$。各 $i$ 无需独立。遂有 $Z_0/Z_{1/2}\ge\exp[a_\beta V]$，可取 $a_\beta=v_\beta\beta^2 b_\beta^4/6$。对错角标求并集即得 (9)。

最后在真正原律中给定 $I$ 外的全部自旋，令 $K_i=B_{i+1}-B_i+C_{i-1}-C_i$。原 $D$ 等于常数加 $\beta\sum_{i\in I}K_i A_i$，这批 $A_i$ 条件独立且方差至少 $v_\beta$。独立条件复制为 $A_i'$。若 $T=\sum K_i^2>0$，则 $Y=\sum K_i(A_i-A_i')$ 的条件二矩至少 $2v_\beta T$，条件四矩至多 $C T^2$（展开并用独立中心化及 $|A_i-A_i'|\le2$）。故由矩插值，$\mathbb E(|Y|\mid I^c)\ge c_\beta\sqrt T$；$T=0$ 时同样成立。两份 $D$ 的三角不等式给 $\mathbb E(|D|\mid I^c)\ge c_\beta\sqrt T$。通过给相关四个 $B,C$ 点指定符号，有限能量给 $\mathbb E T\ge c_\beta |I|$。又 $T\le16|I|$，所以 $\mathbb E\sqrt T\ge c_\beta\sqrt{|I|}$。因 $|D|\le4\beta V$，
$$
 \langle D\operatorname{sgn}\widehat D\rangle
 \ge \mathbb E|D|-8\beta V(N-1)e^{-a_\beta V}
 \ge c'_\beta\sqrt V
$$
在所有充分大截面成立。$D$ 原均值由两轴互换为零，本式直接给原牵引的有号线性响应。读数依赖壁附近三个完整格面，可据此比较真整壁算符与刚性切移；固定个数、距壁有宏观缓冲的普通磁窗尚不能通过此检验替换。
