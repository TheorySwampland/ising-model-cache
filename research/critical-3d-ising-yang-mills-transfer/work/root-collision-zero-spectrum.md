# 一枚真实碰撞根还能碰到多少独立伙伴

在有限零场铁磁图上仍取非负 $f$，$M=M_f$，$V=E M^2$，$d=-\kappa_4(M)/V^2>0$。$\pm i y_j$ 是 $\mathcal Z(t)=E e^{tM}$ 的成对零点；写 $p_j=2/(Vy_j^2)$，$\rho=\max_j p_j$。则 $\sum p_j=1,\ \sum p_j^2=d/3$，尤其 $d/3\le\rho\le\sqrt{d/3}$。本页将原场的首零点份额传给普通磁根的**确切格点碰撞**。这些比较对固定图各自成立，两极限无需交换。

## 真孔损失及冻结本色后的相遇倾向

按 $f_af_bG(a,b)/V$ 取端，记 $S$ 为单份有源色的完整本色根、$K$ 为补一份独立真空后的完整分量，令 $L_K=1-G_{H-K}(f,f)/V$。对一枚已冻结的 $S$，写 $b(S)=\Pr(S'\cap S\ne\varnothing\mid S)$、$A_S=\Pr(K'\cap S\ne\varnothing\mid S)$，撇号表示独立抽样。存在绝对正数 $c,C$ 使
$$
 E[e^{cL_K/\rho}-1]+E[e^{cA_S/\rho}-1]\le C d/\rho,\qquad
 E[b(S)^j]\le E[A_S^j]\le j! C^j d\,\rho^{j-1}\quad(j\ge1).        \tag{1}
$$
保留右端的小因子 $d/\rho$ 后，这对已经发生碰撞的原根也有内容。若两枚独立本色根真实相交，则
$$
 \Pr\{\max(A_S,A_{S'})>v\rho\mid S\cap S'\ne\varnothing\}
                               \le C e^{-c v}\quad(v\ge1).           \tag{2}
$$
特别在首零点不集中的 $\rho=o(\sqrt d)$ 分支，已撞的一对普通磁根仍通常只以 $O(\rho)$ 概率被新取的一条增广腿打中。若 $\rho\asymp d$，这个尺度已与普通样本的平均碰撞率同阶。

取 $w^2 V=1/\rho$，所以每个 $x_j=w^2/y_j^2\le1/2$。由删域的有号 Ursell 增键单调性及非负源，$\log\mathcal Z_{H-K}(iw)-\log\mathcal Z_H(iw)\ge w^2(V-G_{H-K}(f,f))/2$。确实，$-\log\mathcal Z(iw)$ 的每个偶阶系数非负，删域后均只会减小；删掉站的源也撤去。各删图的级数均收敛，因为系数逐项受全图支配，所取 $w$ 严格小于全图首零点。有限图的带源分量删除恒等式可先乘两份整配分再作解析延拓，代 $iw$ 得
$$
 E e^{L_K/\rho}\le
 E\!\left[\left(\frac{\mathcal Z_{H-K}(iw)}{\mathcal Z_H(iw)}\right)^2\right]
 =\frac{(\log\mathcal Z_H)''(iw)}{V}
 =\sum_j p_j\frac{1+x_j}{(1-x_j)^2}\le 1+C d/\rho .                \tag{3}
$$
式中期望对比值的平方取平均。末式用 $\sum p_j x_j=d/(6\rho)$。这些有限图核也可直接从虚场下的带根分量公式得到。[Camia–Jiang–Newman 的定理 1 及引理 1](https://arxiv.org/html/2611.09151v1) · [原磁零点处的删孔表示 (6)](../../critical-3d-ising-lorentzian/work/dominant-magnetic-zero.md#实际带源分量的两端在磁零点处独立)

记 $\pi(S)$ 为同一已知 $S$ 的另一份 $ff$ 原源电流在两份源图的并图中与第一根同通的条件概率。先固定第一份源色**全部**整数。在新真空中揭它与该固定色的合并源分量 $K$。将新真空换为独立 $ff$ 源而仍与原根分离的质量，恰等于平均 $G_{H-K}(f,f)/V$，因每份记录外部的第二色只在余域承载两端。再对仅给定 $S$ 的其余第一色平均，就有 $\pi(S)=E[L_K\mid S]$。另一方面，条件在 $S$ 的两种避免概率由同一余域根分别付一次或两次两孔配分比，条件 Jensen 给 $A_S\le 1-(1-\pi(S))^2\le2\pi(S)$。由 $b(S)\le A_S$、(3) 及 Jensen 得 (1)。在 (2) 的分子对第一根 $S$ 条件化，权至多为 $E[A_S\mathbf1_{\{A_S>v\rho\}}]\le C d e^{-cv}$，用 (1) 的指数尾积分。两根的相交率至少 $d/3$，故 (2) 成立。[单侧增广的条件配分比](bubble-four-point-bound.md#去掉共点偏置) · [原本色碰撞 (1)](magnetic-root-collision-count.md)

## 首零点分散时的真实碰撞数

令 $S_1,\ldots,S_m$ 为独立普通零场本色根；若两根真有公共格点，就在其标签间记一条接触边。设 $p=\Pr(S_1\cap S_2\ne\varnothing)\in[d/3,d/2]$，$Z$ 为边数，$\mu=\binom m2 p$。有
$$
 \Pr(\text{有标签同时接两条边})\le C m^3 d\rho,\qquad
 \|{\cal L}(Z)-{\rm Pois}(\mu)\|_{\rm TV}
       \le C\min(1,\mu^{-1})m^3(d^2+d\rho).                          \tag{4}
$$
两条不共享标签的碰撞指示独立。共享一个标签时二者的联合均值为 $E b(S)^2\le C d\rho$。第一式由并界；第二式可直接用局部依赖的 Chen–Stein 不等式。具体地，对每条边指标 $i$ 设邻域为所有共端边及它自己，去掉这一邻域后的计数 $Z_i$ 与指标独立。在 Poisson 方程 $\mu g(k+1)-k g(k)=\mathbf1_E(k)-\Pr({\rm Pois}(\mu)\in E)$ 中取 $\|\Delta g\|_\infty\le\min(1,\mu^{-1})$ 的标准解，分别以 $g(Z_i+1)$ 替换 $g(Z+1)$ 及在 $i$ 已发生时的 $g(Z)$。前者的价至多是所有相邻指标的边际均值乘积之和，后者至多是不同相邻指标的联合均值之和，正给 (4)。$m<2$ 时两项均零。[Arratia、Goldstein 与 Gordon 的定理 1](https://doi.org/10.1214/aop/1176991491)

若 $d\to0$ 且 $\rho=o(\sqrt d)$，在 $m\asymp d^{-1/2}$ 的相遇尺度，真实碰撞数与具有其真实均值的 Poisson 律总变差趋零，所有已撞对以趋一概率没有共同标签。还可取 $m=\lfloor d^{-1/2}L\rfloor$，其中 $L\to\infty$、$L^3\rho/\sqrt d\to0$。此时原格上出现趋于无穷对标签不重的真碰撞，而共享标签碰撞的概率趋零。反过来，在 $m\asymp d^{-1/2}$ 读到有根碰上两枚不同伙伴的正常数概率，就迫使 $\rho\gtrsim\sqrt d$，首个磁零点承担固定比例的四阶平方和，可以使用已有的原删孔实场检验。[承担四阶份额的首磁零点](../../critical-3d-ising-lorentzian/work/dominant-magnetic-zero.md)

另一个出口是[已碰撞磁根的实际回返 (6)、(9)](magnetic-root-pair-return.md#从真碰撞中抽一条远磁腿)。在该文的磁距和阈值假设下，(2) 给整个碰撞律的 $E[A_S\mid{\rm 撞}]\le C\rho$。若在这一对报告中以有正下界的条件概率能选出 $n\ge m_0/h_R$ 个标站，从同一根再抽一条真实远磁腿，其回访前驱数 $\le L$ 的条件概率至多 $C\sqrt{(L+1)\rho/m_0}$；同标抽两条真实腿的双低尾至多 $C(L+1)\rho/m_0$。选标和次序可以依赖整次实际碰撞。原模型是否按这两种零点分布中的任一种供应所需的宏距接触，仍开放。

在三维剩余边际应用以上有限图式时，先固定磁窗、根数及一切标记阈值，再作自由耗尽。有限窗磁特征函数在紧复盘上一致收敛，非退化极限仍有成对零点；Hurwitz 及零点附近的小圆周保证首零点随耗尽收敛。两点加真空根从固定端点逃到半径 $l$ 的概率由该边界上的一访和至多 $C_{a,b}l^2q(cl)^2=o(1)$，故可先在固定半径内揭根再撤截断。实际两个根共有格点的事件及所有只靠本色根测的 $b,A_S$ 的有限阶矩都可如此通过，后一项可等价地独立多抽若干测试根。[两端的完整根与自由耗尽](../../critical-3d-ising-lorentzian/work/dominant-magnetic-zero.md#实际带源分量的两端在磁零点处独立)
