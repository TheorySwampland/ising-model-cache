# 有限自由立方体的首个 Lee–Yang 零点

在题面的三维最近邻高温模型中，沿用 $r,\chi,D,g,z,A,h_0,H_1$，记 $D_6=m_\beta^{(5)}(0)$、$\mathcal B=1+\sum_xG_\beta(x)^2$。对 $K\ge1$，令 $n=\lceil Kr\rceil$、$I=Q_n$、$\Lambda=Q_{3n}$。以 $\alpha_1(\Lambda)$ 表示自由边界立方体在**全盒均匀场**下首个正虚零点的纵坐标，场为 Gibbs 指数中的无量纲场。对每个固定且充分大的 $K$ 有
$$
 \frac{c_K}{(A z^2)^{1/4}}\le \frac{\alpha_1(\Lambda)}{h_0}
 \le C_K\frac{\sqrt{\mathcal B}}{z^2(u_r/r^{3/2})}.                 \tag{1}
$$
在 $p_*=3/2$ 分支，固定宽度比自由盒内已有 $\alpha_1(\Lambda)=t^{3/2+o(1)}$。若 $G_c(ne_1)\asymp n^{-3/2}(\log n)^a$、$a\ge0$，式 (1) 右端至多 $C_K(\log r)^{3a+1/2}$。

另有一个直接对照同温真实磁化首次转折的上界。取 $K=C_0[1+\log_+(1/g)]$，$C_0$ 是充分大的绝对常数，则
$$
 \alpha_1(\Lambda)\le C\sqrt{20D/D_6}\le C' H_1.                    \tag{2}
$$
因此在给定的温度列上，$H_1/h_0$ 一致有界，当且仅当存在**一个固定的有限** $K$ 使 $\alpha_1(Q_{3\lceil Kr\rceil})/h_0$ 在同列一致有界。该 $K$ 可依赖该列的振幅下界。式 (2) 本身允许宽度比随温度增大。

## 定宽自由盒的四点下界

记 $S_J=\sum_{x\in J}\sigma_x$，$V_J=\kappa_2(S_J)$、$U_J=-\kappa_4(S_J)$、$T_J=\kappa_6(S_J)$。有限自由盒内对 $S_J$ 施场的 Lee–Yang 配对乘积给
$$
 V_J=2\sum b_j,\qquad U_J=12\sum b_j^2,\qquad T_J=240\sum b_j^3,
 \qquad b_j=\alpha_j^{-2}.
$$
和遍及上半虚轴全部零点，计重数和周期重复。因 $\max b_j=\alpha_1^{-2}$，全盒 $J=\Lambda$ 满足
$$
 (12/U_\Lambda)^{1/4}\le\alpha_1(\Lambda),\qquad
 \alpha_1(\Lambda)^2\le
 \min\{6V_\Lambda/U_\Lambda,\ 20U_\Lambda/T_\Lambda\}.              \tag{3}
$$
符号修正后的四点 Ursell 核非负且随增键单调，故 $U_\Lambda\le|\Lambda|D$；另有 $V_\Lambda\le|\Lambda|\chi$。用 $r^3Dh_0^4=Az^2$ 即得 (1) 下界。[零点乘积、Ursell 符号及其来源](https://github.com/TheorySwampland/research-atlas-cache/blob/9afd293ac2dfe6829ce45114c19ac8ed98e45f70/problem/0013-three-dimensional-ising-limit/attempt/20261205-thermal-variance-window/cubic-response.md)

下述量在 $\Lambda$ 的自由边界态中计算。令 $F_x=\sum_{y\in I}G_\Lambda(x,y)$。同温六面镜像界和指数加权和分别给
$$
 0\le G_\beta(x-y)-G_\Lambda(x,y)\le\sum_{i=1}^6 G_\beta(x-y^{(i)}),
 \qquad \sum_w e^{c|w|_\infty/r}G_\beta(w)\le C\chi .
$$
对 $x,y\in I$，每个像点都与 $x$ 相距至少 $n$。在 $y$ 上求和时每种反射均为单射，故每个 $x\in I$ 的镜像费用至多 $C\chi e^{-cK}$。对 $x\in J=Q_{\lfloor n/2\rfloor}$，全格中 $I$ 外的磁腿同样至多 $C\chi e^{-cK}$。取 $K$ 充分大，得到 $F_x\ge c\chi$ 于 $J$，各处有 $F_x\le\chi$，故 $V_I\asymp n^3\chi$。[Camia–Jiang–Newman 式 (58)，紧随其后的说明覆盖所有温度](https://arxiv.org/pdf/2011.02814#page=11) · [高温指数加权和](https://github.com/TheorySwampland/research-atlas-cache/blob/9afd293ac2dfe6829ce45114c19ac8ed98e45f70/problem/0013-three-dimensional-ising-limit/attempt/20261205-thermal-variance-window/thermal-four-point.md)

在同一有限自由图上应用原随机流首碰换源不等式，取端窗 $1_I$、相遇站权 $1_J$。两套独立有源总分量的共同站数 $N$ 满足
$$
 EN=\sum_{x\in J}F_x^4/V_I^2\asymp\chi^2/n^3,\qquad
 EN^2\le\frac{4\chi^4}{V_I^2}\sum_{x,y\in J}G_\Lambda(x,y)^2
       \le C\chi^2\mathcal B/n^3 .
$$
原不等式 $U_I/V_I^2\ge(EN)^2/(4EN^2)$ 因而给 $U_I\ge c n^3\chi^4/\mathcal B$。由四点核非负，$U_\Lambda\ge U_I$。代入 (3) 得 $\alpha_1(\Lambda)^2\le C\mathcal B/\chi^3$，即 (1) 上界。端点分支中 $g,z$ 有共同上界且 $h_0=t^{3/2+o(1)}$、$\mathcal B=t^{o(1)}$、$\chi=t^{-1+o(1)}$。正则对数分支用 $\mathcal B\lesssim(\log r)^{2a+1}$、$u_r/r^{3/2}\asymp(\log r)^a$ 及 $z\gtrsim(\log r)^{-3a/2}$ 即得所述对数幂。[有限图首碰估计 (12)–(13)](https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-yang-mills-transfer/work/marked-arm-recoloring.md) · [本单元的磁化率比估计](first-turn.md)

## 将六阶响应保留在自由盒内

此段允许 $K$ 随温度改变，用上标 $\infty$、$\Lambda$ 区分 $I$ 上的观测律。全格六点 Ursell 核非负，其每根总和为 $D_6$，直径超过 $n/2$ 的尾和至多 $C e^{-cK}r^6\chi^3$。对 $I$ 内处于 $Q_{\lfloor n/2\rfloor}$ 的根保留近项，再用 $D_6\ge(10/3)D^2/\chi\ge c g^2r^6\chi^3$，得到
$$
 T_I^\infty\ge c|I|D_6\qquad
 \text{当 }K\ge C_0[1+\log_+(1/g)] .
$$
这些全格输入见[六点积分 (3)、(5)](https://github.com/TheorySwampland/research-atlas-cache/blob/9afd293ac2dfe6829ce45114c19ac8ed98e45f70/problem/0013-three-dimensional-ising-limit/attempt/20261205-thermal-variance-window/cubic-response.md)。

逐根求和六面镜像界给 $0\le V_I^\infty-V_I^\Lambda\le C|I|\chi e^{-cK}$。在嵌套自由 FK 图上耦合着色，先独立给各小簇上色，再让每个大簇按内部小簇在 $I$ 的质量比例选取一个代表色。条件于两张键图和小簇颜色，大簇磁化和的条件期望就是小簇磁化和，故
$$
 E(S_I^\infty-S_I^\Lambda)^2=V_I^\infty-V_I^\Lambda .
$$
可先在两张有限嵌套图上实施，再耗尽外图。令 $V_*=|I|\chi$。配对矩界给两侧 $E|S_I|^{2j}\le(2j-1)!! V_*^j$。因而对 $j=2,4,6$，用幂差分解及 Cauchy–Schwarz 得两态 $j$ 阶矩之差至多 $C_j V_*^{j/2}e^{-cK/2}$，最末一步只用到十阶矩。代入中心对称律的 $\kappa_6=E S^6-15(E S^4)(E S^2)+30(E S^2)^3$，得到
$$
 |T_I^\infty-T_I^\Lambda|\le C V_*^3 e^{-cK/2}.
$$
与 $|I|D_6$ 相比，此项至多占 $C K^6 e^{-cK/2}/g^2$。上调 $C_0$ 使比例足够小，便有 $T_\Lambda^\Lambda\ge T_I^\Lambda\ge c|I|D_6$，第一步只用六点核非负。再用 $U_\Lambda^\Lambda\le|\Lambda|D$ 和 (3)，得 $\alpha_1(\Lambda)^2\le C D/D_6$。[嵌套 FK 簇的磁化耦合 (5)](https://github.com/TheorySwampland/research-atlas-cache/blob/9afd293ac2dfe6829ce45114c19ac8ed98e45f70/problem/0013-three-dimensional-ising-limit/attempt/20261205-thermal-variance-window/ATTEMPT.md)

式 (2) 余下的一步使用同温实场界 $H_1\ge c\sqrt{20D/D_6}$。若 $H_1/h_0$ 沿一列有界，原首次下降判据给该列 $A\ge c>0$。因 $z\le C$，有 $g\ge c'>0$，于是上一段可在固定 $K$ 内完成，(2) 给 $\alpha_1/h_0$ 有界。反向，任一固定 $K$ 的自由盒若有 $\alpha_1\le C h_0$，(3) 的首项与 $U_\Lambda\le |\Lambda|D$ 强制 $A z^2\ge c_K>0$；用 $z\le C$ 及原首次下降判据返回 $H_1/h_0$。当前 (1) 的上盖尚容许零点相对 $h_0$ 发生慢变漂移。若能将一列此类零点压到固定倍数，就可从实际高温自由盒经全格 $D$ 返回精确临界分离四点。[首次下降及六阶响应](first-turn.md) · [返回临界的空间比较](https://github.com/TheorySwampland/research-atlas-cache/blob/9afd293ac2dfe6829ce45114c19ac8ed98e45f70/problem/0013-three-dimensional-ising-limit/attempt/20261205-thermal-variance-window/thermal-four-point.md)

## 首次转折附近的体相零点密度

令 $\mathfrak n_\beta$ 是每站的正虚场零点计数测度，按重数计入所有正周期重复。写 $H=H_1$、$M=3\chi D_6/(10D^2)$、$s=\sqrt{20D/D_6}=h_b/\sqrt M$。在同一个温度有
$$
 c H^2 D_f(H)\ \le\ \mathfrak n_\beta([H/4,8H])\ \le\ C H^2 D_f(H),
 \qquad
 \mathfrak n_\beta([H/4,8H])\ge c\,\frac{H^2\chi}{M}
 \ge c'\frac{D^3}{D_6^2}
 \ge\frac{c''}{r^3[1+\log_+(1/g)]^3}.                            \tag{4}
$$
这里将零点定位在实际首次转折的固定倍数区间内。正则对数分支由 $g\gtrsim z^2/\log r$ 和上一节引用的 $z$ 下界，可将最后一项写成 $c/[r^3(1+\log\log r)^3]$。这是体相单位体积密度；式 (2) 单独给指定有限自由盒内的首零上界。

先说明计数测度及极限。用自由立方体 $L$ 耗尽全格，在全盒均匀场下置 $\mathfrak n_L=|L|^{-1}\sum_{j:\alpha_j>0}\delta_{\alpha_j}$。因配分函数是 $e^{|L|h}$ 乘以 $e^{-2h}$ 的 $|L|$ 次多项式，每个半开周期 $(k\pi,(k+1)\pi]$ 恰有单位质量。零场配分函数非零，周期端点均不是零点。在 $[0,\infty)$ 上这些测度有局部弱收敛子列。对每个实 $h>0$，Lee–Yang 对数导数给
$$
 2\int\frac{d\mathfrak n_L(y)}{h^2+y^2}
 =\frac{\langle S_L\rangle_h}{|L|h}\longrightarrow f(h).
$$
按周期求和使无穷远尾一致可忽略。因此每个子列极限都有同一个变换；在变量 $y^2$ 上由 Stieltjes 变换唯一性，得到唯一的 $\mathfrak n_\beta$。由于 $f(0+)=\chi<\infty$，原点没有原子。以下也可使用原稿已给的有限盒概率与固定温度的导数极限。[热力学极限与零点乘积](https://github.com/TheorySwampland/research-atlas-cache/blob/9afd293ac2dfe6829ce45114c19ac8ed98e45f70/problem/0013-three-dimensional-ising-limit/attempt/20261205-thermal-variance-window/cubic-response.md)

写 $t=h^2/y^2$、$d(t)=3t/[(1+t)(1+4t)]$。由两次 Stieltjes 变换作差，
$$
 D_f(h)=2\int y^{-2} d(t)\,d\mathfrak n_\beta(y).
$$
把右端积分权归一为概率 $W_h$。在 $h=H$ 有 $D_f(2H)=D_f(H)$ 且 $D_f(H/2)<D_f(H)$，第二个不等式用到了**首次**转折。于是
$$
 E_{W_H}\left[\frac{d(t/4)+d(4t)}{d(t)}\right]
 =\frac{D_f(H/2)+D_f(2H)}{D_f(H)}<2 .
$$
括号等于 $(1+4t)/(4+t)+4(1+t)/(1+16t)$。对 $t<1/64$ 或 $t>16$ 它至少为 3，在其余地方非负。因此至少三分之一的 $W_H$ 落在 $1/64\le t\le16$，对应 $H/4\le y\le8H$。每个零点的积分系数 $2y^{-2}d(t)=6H^{-2}t^2/[(1+t)(1+4t)]$ 在此区间介于 $c H^{-2}$ 和 $C H^{-2}$。这就证明 (4) 中的双边比较。即使零点计数在区间端点有原子，含端点的两项比较仍成立。

最后在首次下降处控制差分的绝对大小。由 $H\ge c_0s$，可写 $H=2^j h'$、$j\ge0$，取 $\min(c_0,1/2)s\le h'\le s$。先前二幂格点处 $Q>1$，故 $D_f(H)\ge D_f(h')$。以有限盒线性权 $\mu$ 和四阶权 $\nu$ 计算原差分，盒中 $h_b,M,s$ 趋于同温全格值；在 $h'$ 有 $E_\mu t\gtrsim1/M$、$E_\nu t\le 1+o(1)$。由 Markov 不等式，$\nu(t\le4)$ 至少占固定份额，而 $d(t)/t$ 在该区间有正下界。故
$$
 D_f(h')/\chi=\lim_{L}E_{\mu_L}d(t)\ge c/M .
$$
代回上一步即得密度的首个下界。再用 $H^2\ge c s^2$ 及[六阶积分上界 (3)](https://github.com/TheorySwampland/research-atlas-cache/blob/9afd293ac2dfe6829ce45114c19ac8ed98e45f70/problem/0013-three-dimensional-ising-limit/attempt/20261205-thermal-variance-window/cubic-response.md)即可完成 (4)。从每个相关体积中这些零点的位置和密度，仍需证明它们沿一列温度在 $h_0$ 的固定倍数以内出现，才能得到题面振幅。

等价地，沿一列温度有 $A\ge a>0$，当且仅当存在固定 $0<c_1<C_1$、$c_2>0$ 使
$$
          r^3\mathfrak n_\beta([c_1h_0,C_1h_0])\ge c_2
$$
在该列尾部成立。正向用 $H\asymp_a h_0$、$g\gtrsim_a1$ 代入 (4)。反向用 $D\ge12\int_{[c_1 h_0,C_1 h_0]}y^{-4}d\mathfrak n_\beta(y)$（也可由零场 Stieltjes 展开取得全积分等号），得到 $Az^2=r^3Dh_0^4\ge12c_2/C_1^4$，再用 $z\le C$。因此目标需要在每个相关体积的单位中保留正的计数密度。
