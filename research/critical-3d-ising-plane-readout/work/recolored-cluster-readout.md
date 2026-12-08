# 两次 FK 着色区分高斯窗的簇几何

取入口的方差一非负乘积窗 $X=\sum_x a_x\sigma_x$，$Y=\sum_y b_y\sigma_y$ 为分离镜窗，$c=E[XY]$，$d=3-E X^4$。系数含宽度归一。给原临界 Edwards–Sokal 键图 $\omega$ 独立着色两次，得 $\sigma_0,\sigma_1$，下标表示着色号。此对也是从平衡态出发的一步 Swendsen–Wang 自旋链。写 $a_C=\sum_{x\in C}a_x$，$b_C=\sum_{y\in C}b_y$。各窗在每个宽度上只含有限枚原格点，探针独立外加。

## 一次无碰撞读数

定义 $s=\operatorname{Cov}(X_0^2,X_1^2)$，$Q=\sum_C a_C^2$，$A_4=\sum_C a_C^4$。独立着色及 Rademacher 四阶恒等式给
\[
 E Q=1,\qquad s=\operatorname{Var}Q,\qquad 2E A_4=d+3s.             \tag{1}
\]
固定任意 $t>0$，在每个格点独立放均值 $t a_x$ 的泊松标记，重复标在同一点也计数。记 $P_0(t)$ 为每个簇至多一标的概率。沿任意宽列，
\[
 P_0(t)\ge e^{-t^2/2},\qquad
 P_0(t)\longrightarrow e^{-t^2/2}\ \Longleftrightarrow\ d+3s\longrightarrow0. \tag{2}
\]
因此一个固定剂量、只记录有无同簇对的原模型实验，可以辨别无穷小簇是否承载全部窗方差。平均标数是 $t\sum a_x$。

事实上给图后簇标数独立且均值为 $ta_C$。置 $h(u)=\log(1+u)-u+u^2/2$，则 $h'(u)=u^2/(1+u)$。Jensen 给
\[
 \log P_0(t)+t^2/2\ \ge E\sum_C h(ta_C)\ge0 .
\]
若左端趋零，严格单调性给 $\max_C a_C\to0$ 于概率。每个固定整数 $k\ge1$ 有 $E Q^k\le E X^{2k}\le(2k-1)!!$，由条件 Jensen 及原模型高斯支配。因此 $A_4\le Q\max_C a_C^2\le Q^2$ 一致可积，给出正向。反之以 $e^u$ 在负半轴的 Lipschitz 界比较两个指数，用 $h(u)\le u^3/3$ 及 $E\sum a_C^3\le (E Q\,E A_4)^{1/2}$，得到
\[
 0\le P_0(t)-e^{-t^2/2}\le (t^2/2)\sqrt{s}+(t^3/3)\sqrt{E A_4}.
\]
这里 $d\ge0$ 由 Lebowitz 不等式保证。静态高斯窗允许 $s$ 为正；这时无碰撞概率在同剂量下严格高于 (2) 的极限基准，只要 $s$ 沿列有正下界，差也有正下界。

## 全场着色和时间

设 $d+3s\to0$。对任一组固定紧支光滑场窗，沿其原格协方差收敛的子列，给键图的联合着色律依概率弱收敛到该确定协方差的中心高斯律。平衡 Swendsen–Wang 链任意固定有限个不同时刻的这些场也联合收敛到独立的高斯场副本，时间间隔可随宽改变，只需至少一步。

为证，任一固定窗的绝对系数可由有限个同宽原窗的平移之和乘常数控制。这用到原测试函数在某个开盒上一致正，归一与入口相同。对这样的实系数 $f_x$ 写 $f_C=\sum_{x\in C}f_x$，$F=\sum f_x\sigma_x$，$Q_f=\sum f_C^2$。平移不变和有限和的四次幂界给 $E\sum f_C^4\le C_f E A_4$。[四槽转移](finite-window-regression.md)（逐点四阶 Ursell 非正及平移窗的四槽 Hölder 界）给 $|\kappa_4(F)|\le C_f d$，因而由着色恒等式 $3\operatorname{Var}Q_f=\kappa_4(F)+2E\sum f_C^4\le C_f(d+3s)$。逐因子比较 $\prod_C\cos(f_C)$ 与 $e^{-Q_f/2}$，利用 $|\cos u-e^{-u^2/2}|\le C u^4$ 以及两个乘积的绝对值至多一，得到
\[
 \|E[e^{iF}\mid\omega]-e^{-E F^2/2}\|_2\le C_f\sqrt{d+3s}.          \tag{3}
\]
将此用于有限线性组合即可。严格地，对有理测试向量的任一子列可再抽子列同时几乎处处收敛，且各窗条件二阶矩收敛，给条件律逐图紧性。于是其子列极限由连续特征函数唯一确定。

令 $Tg=E[g(\sigma)\mid\omega]$，自旋链转移算子为 $P=T^*T$。两个条件期望皆为收缩，故对 $k\ge1$ 一致有 $\|P^k(g-Eg)\|_2\le\|T(g-Eg)\|_2$。在联合特征函数中依次给最后一个时刻之前的历史取条件期望，前面各因子的模至多一；(3) 给每次解耦的误差 $O_f(\sqrt{d+3s})$。反过来，若相邻时刻的原窗趋于两个独立标准高斯，则由各阶矩统一有界有 $d,s\to0$。若 $s$ 有正下界，在下一时刻只观测 $Z=X_1+\eta N$（独立标准高斯 $N$），则 $\operatorname{Var}(E[X_0^2\mid Z])\ge s^2/[2(1+\eta^2)^2-d]$，直接投影到 $Z^2-E Z^2$ 可得。

## 固定间隙的镜窗

定义 $w_C=a_C b_C$，$K=\sum w_C$，$Z_2=\sum w_C^2$，以及
\[
 U=-\kappa(X,X,Y,Y),\qquad v=\operatorname{Cov}(X_0^2,Y_1^2),
 \qquad w=\operatorname{Cov}(X_0Y_0,X_1Y_1).
\]
$U\ge0$，$v=\operatorname{Cov}(Q_a,Q_b)\ge0$ 是 FK 正关联（非负窗的同簇配对和对开边单调），$w=\operatorname{Var}K\ge0$。条件着色的混合四阶给精确分解
\[
                 2 E Z_2=U+v+2w.                                  \tag{4}
\]
写 $m_{j+1}=E\sum_{C_1,\ldots,C_{j+1}\,\mathrm{distinct}}\prod_i w_{C_i}$（有序）。对 $j\ge1$，
\[
 \frac2j\big(c-m_{j+1}^{1/(j+1)}\big)_+^2\le U+v+2w .             \tag{5}
\]
确实，去掉最大的 $j$ 个 $w_C$ 后记剩余和 $L_j$。逐次选簇，每一步未选质量至少为 $L_j$，故条件有序和至少 $L_j^{j+1}$。最大 $j$ 项和至多 $\sqrt{j Z_2}$，取期望即得。特别地，若 $c\ge\delta>0$、$m_{j+1}\to0$ 且 $d\to0$，则 $U\le C d\to0$，而 $\liminf\max(v,w)\ge 2\delta^2/(3j)$。这在原有两个窗的间隙上成立。$v$ 可由下次着色的带噪 $Y_1$ 的平方读出，$w$ 则用下次两窗带独立固定高斯噪声的乘积读出；其与上次无噪相应二次量的协方差仍分别为 $v,w$，观测量方差有宽度无关的上界。

另一端，若 $U+v+2w\to0$，则在这些窗之间，原图不仅具有任意固定条数的不同过窗簇，而且删除任意 $j$ 条后的最小剩余质量在 $j E Z_2\to0$ 时仍为 $c+o_P(1)$。这是 $E|L_j-c|\le\sqrt{w}+\sqrt{j E Z_2}$。结论对偶然出现 $c\to0$ 的窗同样成立，但推出过窗簇数发散须 $\inf c>0$。

## 带端点的过窗抽样

两窗各自按强度 $\lambda a_x,\mu b_y$ 独立放红、蓝泊松标，对每个同簇红蓝对记录其两端位置 $(x/R,y/R)$。固定任意有限的两侧分箱，计数向量与相互独立泊松变量的联合律之间的总变差至多 $C\sqrt{E Z_2}+C E Z_2$；常数只依赖剂量与箱数。对应箱对 $D,H$ 的均值为
\[
             \lambda\mu\sum_{x/R\in D,\,y/R\in H}a_x b_y G(x,y).  \tag{6}
\]
特别地，$d,v,w\to0$ 时有固定间隙的泊松极限，且所有被抽到的过窗对来自不同簇的概率趋一。即使同一侧存在大簇，式 (4) 仍使该过窗判据适用。

给图后，记簇内红蓝均值 $\alpha=\lambda a_C,\beta=\mu b_C$。若只保留恰有一红一蓝的簇，丢掉非空的多对簇之概率至多 $\sum_C\alpha\beta(\alpha+\beta)/2$，由标数阶乘矩得到。每簇余下一个 Bernoulli 点，参数 $p_C=e^{-\alpha-\beta}\alpha\beta$，条件位置服从两侧归一簇质量的乘积。可逐簇耦合为同位置律、均值 $\alpha\beta$ 的泊松点过程，误差至多 $2p_C^2+|p_C-\alpha\beta|$。对图平均后总误差为 $O(\sqrt{E Z_2}+E Z_2)$，因为 $E\sum a_C^2 b_C\le(E Q_a\,E Z_2)^{1/2}$，交换两侧亦然。给图的泊松均值是随机的。对每个箱，把 $a,b$ 截在对应箱上，得到 $K_{DH}$；对截窗再用 (4)，三项非负给 $\operatorname{Var}K_{DH}\le E\sum(a_{C,D}b_{C,H})^2\le E Z_2$。不同箱对给图后独立，按泊松均值差的绝对值逐箱耦合，即得 (6)。因此若确定的二点测度沿列弱收敛，则在紧支窗上过窗点过程弱收敛到以它乘 $\lambda\mu$ 为强度的泊松点过程（在极限强度的连续性箱上逼近连续测试）。各宽总过窗对数的泊松近似无需另抽子列。

## 固定间隙的一位判别

甚至只记录整个抽样是否没有任何同簇红蓝对。其概率 $P_\emptyset(\lambda,\mu)$ 满足，对任意一档固定的 $\lambda,\mu>0$，
\[
 P_\emptyset(\lambda,\mu)\ge e^{-\lambda\mu c},
 \qquad P_\emptyset(\lambda,\mu)-e^{-\lambda\mu c}\to0
 \quad\Longleftrightarrow\quad U+v+2w\to0.                         \tag{7}
\]
给图后，每簇红标非空时才须蓝标为空，其零对概率为 $E\exp[-\beta\mathbf1_{\{N_r>0\}}]$，$N_r$ 是均值 $\alpha$ 的泊松变量。先对红标、再对键图用 Jensen，得
\[
 \log P_\emptyset+\lambda\mu c
 \ge E\sum_C\beta(\alpha-1+e^{-\alpha})\ge0.
\]
函数 $(u-1+e^{-u})/u$ 在 $u>0$ 严格正且递增。若基准饱和，取任意 $\delta>0$，在 $\max b_C\le H$ 且有 $a_C b_C\ge\delta$ 的图上，上式右侧被积量有只依赖 $\delta,H,\lambda,\mu$ 的正下界。由 $E Q_b=1$，先令宽趋无穷再令 $H\to\infty$，得 $\max w_C\to0$ 于概率。因 $Z_2\le K\max w_C\le Q_a Q_b$ 且后者一致可积，有 $E Z_2\to0$。反向由 (6) 的单箱总变差界直接得到。在 $c\ge\delta>0$ 的宽上，[原窗四端换端下界](record-scale-pairing.md) $U\ge k_\delta d$ 还使这一个比特达到基准即可推出单窗静态高斯化。

(1)–(7) 区分静态高斯切线上可能出现的簇结构。它们不决定三维临界点沿所有宽的 $d$ 下界，亦未证明任何一条指定宽列上的 $s,v,w$ 消失。
