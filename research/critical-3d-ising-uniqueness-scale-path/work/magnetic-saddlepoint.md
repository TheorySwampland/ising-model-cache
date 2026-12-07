# 高磁化的密度、尾概率与鞍点前因子

取一条连续自相似的原场切线，$p(1)=A<\infty$，设 $\kappa=3-\Delta$、$q=3/\kappa\in(1,2)$。取非负线性无关的实紧支光滑窗 $g_1,\ldots,g_d$，也可取一组两两不交的锐盒指标。令 $Y=(X(g_j))_j$，$p_Y$ 为原零场联合密度，$\Lambda(\theta)=\log E e^{\theta\cdot Y}$。固定 $h\in(0,\infty)^d$，置 $\theta=t h$、$m=\nabla\Lambda(\theta)$、$H=\nabla^2\Lambda(\theta)$。当 $t\to\infty$，
$$
 p_Y(m)\sim\frac{e^{\Lambda(\theta)-\theta\cdot m}}
                    {(2\pi)^{d/2}\sqrt{\det H}},\qquad
 \Pr(Y_j>m_j\ \forall j)\sim\frac{p_Y(m)}{\prod_j\theta_j}.          \tag{1}
$$
在该超阈事件下，各 $\theta_j(Y_j-m_j)$ 联合趋于独立的单位指数律。真正的强实磁场倾斜下，$H^{-1/2}(Y-m)$ 的密度及其任意固定阶偏导数在全空间一致收敛到标准高斯密度及其对应导数。以上结论均在 $h$ 遍历正象限内紧集时一致。

## 三段复频率

写 $F(z)=E e^{z\cdot Y}$，$\Psi(z)=A\int(\sum_j z_jg_j(x))^q dx$，取右半平面上的幂，全部源为零的点贡献为零。由[实际磁场体积压力公式](bulk-magnetic-profile.md)，$t^{-q}\Lambda(th)\to\Psi(h)$。在 $\operatorname{Re}z_j>0$ 的整个多半平面，$F$ 无零点。先在原有限自由盒上取[多变量铁磁 Lee–Yang 定理（定理 8.1）](https://arxiv.org/pdf/0809.3087#page=22)，在没有施源的格点加趋零的公共正实场。Hurwitz 先除去此正场，再用固定格距热力学极限及原格场子列取极限；各步的实正点函数不为零，局部一致性由固定有限源的指数矩给出。多变量的 Hurwitz 结论亦可沿穿过疑似零点的复直线使用一元版本。取在正实点为实数的全纯对数。则
$$
            t^{-q}\log F(tz)\longrightarrow\Psi(z)                    \tag{2}
$$
在内紧集局部一致，各阶全纯导数也收敛。确实其实部由 $t^{-q}\Lambda(t\operatorname{Re}z)$ 局部一致上盖，实正基点处对数收敛。沿有限个相交小球用 Borel–Carathéodory（或对正调和函数用 Harnack 再控制共轭部分），给对数族在内紧集的正规性。各聚点由整个实正开集上的值唯一确定。$\nabla^2\Psi(h)$ 严格正定，因其二次型是 $Aq(q-1)\int(h\cdot g)^{q-2}(v\cdot g)^2$，在 $g=0$ 处记零，而窗线性无关。故 $H/t^{q-2}\to\nabla^2\Psi(h)$。

对倾斜特征函数 $F(\theta+i\xi)/F(\theta)$，有以下三项控制。
* 当 $|\xi|\le\epsilon t$ 时，(2) 的二阶下界和一致三阶 Cauchy 界使模至多 $\exp[-c t^{q-2}|\xi|^2]$。取中心化相位，再令 $\xi=H^{-1/2}s$，每个固定 $s$ 的极限为 $e^{-|s|^2/2}$，因为归一后三阶项为 $O(t^{-q/2}|s|^3)$。
* 当 $\epsilon t\le |\xi|\le Kt$ 时，模至多 $e^{-c_{\epsilon,K} t^q}$。对 $a>0$、$v\ne0$ 有 $\operatorname{Re}(a+iv)^q<a^q$，由对正 $v$ 求导为 $-q\operatorname{Im}(a+iv)^{q-1}<0$ 及共轭对称可见。线性无关使非零合成虚源在正测度集不为零。于是 $\operatorname{Re}\Psi(h+i\xi/t)<\Psi(h)$，紧性与 (2) 给统一间隙。
* 存在固定 $K$ 使 $|\xi|\ge Kt$ 时 $|F(th+i\xi)|\le C e^{-c|\xi|^q}$。在纯虚轴上，[强 Fourier 衰减 (1)–(2)](magnetic-fourier-order.md)对合成方向一致。光滑窗用单位系数球紧性给共同的同号小立方及同一上包络；锐盒取最大分量所在盒。固定小 $\delta>0$，使 $|\xi+u|\xi|h|\ge|\xi|/2$ 于 $|u|\le\delta$。在 $|w|<2\delta$ 考虑 $F(i\xi+w|\xi|h)$。虚直径 $w\in i[-\delta,\delta]$ 上有刚述的衰减，整盘则有 $\exp(C|\xi|^q)$ 的上界，由自旋翻转和有限压正包络而得。挖去该线段后，从正实轴 $w\downarrow0$ 看去，缝的调和测度趋一（线段中点是正则边界点）。两常数定理即给所需结论，因 $0\le t/|\xi|\le1/K$。分母 $F(th)\ge1$。

在 $s$ 坐标下，第一段由可积高斯支配，后两段的全部固定阶加权积分都趋零；Jacobian 及频率幂只引入 $t$ 的多项式。这证明倾斜密度及各阶导数的局部极限定理。对密度撤去实倾斜在 $m$ 处即得 (1) 第一式。求正交象限概率时换元 $Y_j=m_j+w_j/\theta_j$、$w_j>0$，被积式除以 (1) 所示前因子后趋于 $\exp(-\sum w_j)$，同一函数的常数倍给支配，因为归一的倾斜密度一致有界，且 $\|H^{-1/2}\|/t=O(t^{-q/2})$。保留 $w$ 的有界测试即得超出量的联合律。

对于不交锐盒，$\Psi(h)=A\sum |Q_j|h_j^q$。因此任给严格正的 $y$，(1) 允许**事先指定** $m=Ty$，用精确鞍点 $\nabla\Lambda(\theta)=Ty$。确实取 $t=T^{1/(q-1)}$，在正解 $h_0$（$\nabla\Psi(h_0)=y$）的小闭球极小化 $t^{-q}\Lambda(th)-h\cdot y$。严格凸的极限在球面有正间隙，故存在内点极小值 $h_T\to h_0$，其梯度给精确方程。较一般的窗同样适用于 $y\in\nabla\Psi((0,\infty)^d)$；同时反转全部符号由零场对称处理。

## 单窗的首个密度修正与尺度最大值

在一维写 $h=1$、$A_f=A\int g^q$，$m=\Lambda'(t)$、$H=\Lambda''(t)$。还可得到
$$
 p_Y(m)\sqrt{2\pi H}\, e^{tm-\Lambda(t)}
 =1+\frac{(q-2)(1-2q)}{24 A_f q(q-1)}\,t^{-q}+o(t^{-q}).             \tag{3}
$$
对 $|s|\le\log t$ 将中心化倾斜特征函数的对数展开到四阶。由 (2) 其标准化 $k$ 阶累积量为 $O(t^{-(k-2)q/2})$，解析 Taylor 余项到四阶后为 $O(t^{-3q/2}|s|^5)$。在高斯积分中奇三阶项消失，四阶项及三阶项的平方分别给 $\Lambda^{(4)}/(8H^2)$ 与 $-5(\Lambda^{(3)})^2/(24H^3)$。其余项经积分为 $o(t^{-q})$，截去的频率由前三段上盖。代入 (2) 的导数即得 (3)。鞍点位置与指数里的 $\Lambda,m,H$ 保留真值，此系数不要求磁压有已知的次项展开。

令 $Z_j$ 为在同一构形上读取同一正窗的 $b$ 进归一化磁化，$M_n=\max_{j<n}Z_j$。以 $n\Pr(Y>u_n)=1$ 定义高分位点，令 $t_n$ 为 $\Lambda'(t_n)=u_n$ 的解。对固定 $s\in\mathbb R$，同一换元从 $w=s$ 积分就给 $\Pr(Y>u_n+s/t_n)/\Pr(Y>u_n)\to e^{-s}$。将此量送入[真实几何尺度的稀有超阈计数](scale-extreme.md)，得
$$
       \Pr\{ t_n(M_n-u_n)\le s\}\longrightarrow \exp(-e^{-s}).
$$
与只知对数阶的最大值相比，这里确定了加性涨落尺度及分布。上述高阈值结论先针对已选定的切线。沿实现它的原格距，固定实强度时锐盒有[奇偶格局部极限](block-fourier.md)，此后可取强度趋于无穷，或选择足够慢的原格对角列；任意速率的格距与强磁联合极限尚待控制。
