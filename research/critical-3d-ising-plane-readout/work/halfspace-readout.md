# 原格分隔面给定后的 Dirichlet 涨落

沿一列实际整数宽，假设归一临界自旋场的律和矩收敛到一个确定质量 $m>0$ 的高斯自由场，协方差为 $b(-\Delta+m^2)^{-1}$，$b>0$。固定正半空间内、离平面有正距离的有限组实光滑紧支体窗，记原格磁化向量为 $X_R$，镜像为 $Y_R$，中心面自旋的全体信息为 $\mathcal P_R$。用同一场单位作归一。置
\[
 M_R=E[X_R\mid\mathcal P_R],\qquad
 V_R=E[X_RX_R^{\mathsf T}]-E[X_RY_R^{\mathsf T}].
\]
给定 $\mathcal P_R$，$X_R,Y_R$ 独立同律，故 $V_R=E\operatorname{Cov}(X_R\mid\mathcal P_R)$。对每个 $1\le p<\infty$，有
\[
 E\,W_p^p\bigl(\mathcal L(X_R-M_R\mid\mathcal P_R),\ N(0,V_R)\bigr)
 \longrightarrow0 .                                                    \tag{1}
\]
$V_R$ 收敛到半空间 Dirichlet Green 核对这组窗的协方差矩阵。特别地，每项原格条件协方差趋于其确定极限，每项三阶及以上条件累积量趋零，均在每个有限 $L^p$ 中成立。这里给定的是所有微观面自旋，允许窗口带号和条件协方差矩阵退化。

## 从对面薄层逼近条件律

在极限场中记 $X$ 为原体窗向量，$T$ 为其对面迹的条件均值。以 $k$ 作二维切向动量、$t>0$ 作法向坐标，写 $\omega=\sqrt{|k|^2+m^2}$。法向核为 $b e^{-\omega|t-s|}/(2\omega)$。于是窗 $f$ 的 $T$ 分量是面迹对 $\int_0^\infty e^{-\omega t}\widehat f(k,t)\,dt$ 的配对。减去 $T$ 后，$X$ 与全部负半空间和面迹独立，余协方差 $V$ 由全空间核减去镜像核给出。$T$ 可在 $L^2$ 中由负半空间光滑紧支体窗向量 $T_j$ 逼近。具体地，先将上述切向测试在实空间光滑截断，再用支撑在 $(-2\epsilon,-\epsilon)$、积分为一的光滑薄层逼近面迹。质量为正时切向测试是 Schwartz 函数，法向谱核和支配收敛保证两次逼近。取一条对角列即可。

原格取对应负侧体磁化 $T_{j,R}$。条件独立性和反射给
\[
 E|M_R-T_{j,R}|^2=E[X_R\!\cdot Y_R]-2E[X_R\!\cdot T_{j,R}]
                                      +E|T_{j,R}|^2 .
\]
先取场子列极限再令 $j\to\infty$，右边趋零。因此 $M_R$ 与任意有限组原体磁化的联合极限，正是 $T$ 与相应极限磁化的联合律。

取有界 Lipschitz 实函数 $h$，令 $Qh(t)=E h(t+\xi)$，$\xi\sim N(0,V)$，$K_Rh=E[h(X_R)\mid\mathcal P_R]$。原格恒等式为
\[
 E(K_Rh)^2=E[h(X_R)h(Y_R)],\qquad
 E[K_Rh\,Qh(T_{j,R})]=E[h(X_R)Qh(T_{j,R})].
\]
故 $\lim_{j\to\infty}\lim_R E|K_Rh-Qh(T_{j,R})|^2=0$，由极限场两侧给定面迹后独立同律得到。$Qh$ 同为 Lipschitz，上一段遂给 $\|K_Rh-Qh(M_R)\|_2\to0$。对多项式 $h$ 同一证明成立：固定 $j$ 用联合矩收敛，在迭代极限中 $T_{j,R}$ 的各阶矩有界，因为 $T_j$ 为方差有界的高斯量；$M_R$ 的各阶矩由 Jensen 和原窗矩界控制。插值和 Hölder 即可将 $L^2$ 逼近送过固定多项式，并把结果提升到每个有限 $L^p$。中心化后的条件矩趋于 $\xi$ 对应的矩，条件累积量结论随之成立。

应用正弦及余弦测试，原格中心化条件特征函数在各固定频率上依概率趋于 $\xi$ 的特征函数。由任何子列再抽子列，使有理频率及所有偶数阶中心化条件矩同时几乎处处收敛。后者给紧性和任一指定 $p$ 阶矩的一致可积性，此时条件律在 $W_p$ 中几乎处处收敛。再用任一更高阶原窗矩界得到 $W_p^p$ 的均匀可积性，即得 (1)，其中 $V_R\to V$ 故高斯参考律可以换回 $N(0,V_R)$。

## 固定体磁场下的条件响应

对每个有限 $A$，以上收敛还决定给定原面、施加有界磁场 $u\cdot X_R$ 后的非线性响应。设
\[
 L_R(u)=\log E[\exp\{u\cdot(X_R-M_R)\}\mid\mathcal P_R].
\]
对任意预定多重指标 $\alpha$ 和 $p<\infty$，有
\[
 \left\|\sup_{|u|\le A}
 \left|\partial^\alpha\left(L_R(u)-\tfrac12 u^{\mathsf T}V_R u\right)\right|
 \right\|_p\longrightarrow0.                                          \tag{2}
\]
因此在同一面上分别施加相反的固定磁场时，两个条件均值之差在各 $L^p$ 中趋于 $2Vu$；任一固定场下的条件协方差仍趋于 $V$。

为核实指数测试的尾部，正包络和磁矩的 Wick 上界给每个固定 $B$ 以 $\sup_R E\exp(B|X_R|)<\infty$。带号体窗可先拆为两个非负光滑窗的差，再用 Hölder。Jensen 对 $M_R$ 给同样上界，因而 $X_R-M_R$ 的各阶指数矩也一致有界。给定面后的 Laplace 变换及其导数由条件律对 $x^\alpha e^{u\cdot x}$ 的积分给出。在 $|x|\le H$ 上用 (1)，对 $|u|\le A$ 以有限网逼近；在 $|x|>H$ 上用更高指数矩和条件 Jensen，可在任一有限 $L^p$ 中一致截尾。条件 Laplace 变换的分母因中心化及 Jensen 总是至少一。因此取对数、求导后用 Hölder 控制有限乘积即可得到 (2)。若在倾斜后的面边际而非原面边际中计误差，Radon–Nikodym 导数 $E[e^{u\cdot X_R}\mid\mathcal P_R]/E e^{u\cdot X_R}$ 对每个有限阶一致有界，故上述结论依旧成立。

## 固定噪声后的面信息

给仪器读数 $Z_R=X_R+\eta N$ 加独立标准高斯向量噪声，$\eta>0$ 固定。记 $\Sigma=\lim_R E[X_RX_R^{\mathsf T}]$。在同一原宽上，
\[
 I(Z_R;\mathcal P_R\mid M_R)\to0,\qquad
 \lim_{j\to\infty}\limsup_R I(Z_R;\mathcal P_R\mid T_{j,R})=0,
 \qquad
 I(Z_R;\mathcal P_R)\longrightarrow
 \tfrac12\log\frac{\det(\Sigma+\eta^2 I)}{\det(V+\eta^2 I)}.             \tag{3}
\]
中式以负侧的有限厚普通磁窗向量代替微观整面，先选窗再取格极限。

写 $\gamma_\eta=N(0,\eta^2 I)$。任取两律的耦合，保留耦合中的两个中心，分别从其第一、第二中心发出同协方差高斯读数，再遗忘中心。由相对熵的数据处理及等协方差高斯平移的相对熵得
\[
 D(\mu*\gamma_\eta\,\|\,\nu*\gamma_\eta)\le W_2^2(\mu,\nu)/(2\eta^2).
\]
取近最优耦合即可，无需最优输运映射。故给定面后的 $Z_R$ 相对参考律 $N(M_R,V_R+\eta^2 I)$ 的平均相对熵趋零。按 $M_R$ 分解相对熵即得第一式。若改以 $T_{j,R}$ 作参考均值，因为条件均值正是 $M_R$，平均相对熵比上式多出 $E[(M_R-T_{j,R})^{\mathsf T}(V_R+\eta^2 I)^{-1}(M_R-T_{j,R})]/2$。给定原面，正侧读数与负侧的 $T_{j,R}$ 独立，故这项相对熵上盖中式。在原读数的边际上也能使用平滑不等式，因为 $X_R$ 在 $W_2$ 中趋于 $N(0,\Sigma)$。给定面时以 $M_R$ 作中心的二阶矩之平均恰等于 $V_R+\eta^2 I$，无条件时协方差趋于 $\Sigma+\eta^2 I$。由相应的高斯交叉熵减去这两项相对熵，即得条件熵与边际熵的极限，其差给出最后一式。

## 四份原半空间的检验

给定同一原格面，独立抽取四份半空间，标量窗在其中的磁化记作 $X_R^{(i)}$。置 $H_R=\operatorname{Var}(X_R\mid\mathcal P_R)$。精确恒等式为
\[
 \operatorname{Cov}\big((X_R^{(1)}-X_R^{(2)})^2,
                          (X_R^{(3)}-X_R^{(4)})^2\big)
                         =4\operatorname{Var}(H_R).                     \tag{4}
\]
条件独立使左端成为条件均值 $2H_R$ 的方差。式 (1) 给出任意固定份数的联合极限：这些磁化共享面调和均值 $T$，减去该均值后极限是相互独立且独立于 $T$ 的 Dirichlet 高斯量。给定一张面增加半空间份数可估计条件方差，再在原面间估计 (4)；通常全空间的镜像只实现其中一对。

该面方差的波动还有原格定量上界。这里无需假设存在高斯子列。设 $X=X_R$ 是非负系数、均值为零、方差归一的标量磁窗，写 $Y=\theta X$、$M=E[X\mid\mathcal P_R]$。任取负半空间中非负系数的中心化磁窗 $T$，置
\[
 c=E[XY],\quad v=E T^2,\quad b=E[XT],\quad
 \epsilon^2=c-2b+v=E|M-T|^2,\quad D=-\kappa(X,X,T,T)\ge0 .
\]
则
\[
 E|H_R-(1-c)|\le C\big[(\sqrt c+\sqrt v)\epsilon+\sqrt D\big] .       \tag{5}
\]
右边只用普通全空间的二点和一枚混合截断四点。确实，原格条件独立给
\[
 \begin{aligned}
 E|E[X^2\mid\mathcal P_R]-(1-v+T^2)|^2
 &=2(c-v)^2+4(cv-b^2)\\
 &\quad+\kappa(X,X,Y,Y)-2\kappa(X,X,T,T)+\kappa(T,T,T,T).
 \end{aligned}
\]
首、尾两枚四阶累积量由 Lebowitz 不等式非正。又 $b=E[MT]$，故 $|c-v|\le(\sqrt c+\sqrt v)\epsilon$，$cv-b^2=c\epsilon^2-(c-b)^2\le c\epsilon^2$。最后 $E|M^2-T^2|\le(\sqrt c+\sqrt v)\epsilon$。取根并回到 $H_R=E[X^2\mid\mathcal P_R]-M^2$ 即得 (5)。此外 $0\le H_R\le1$ 几乎处处：固定面的自旋给半空间内确定的外场，条件逐点协方差由该半空间的自由无场二点上盖，再用 GKS 放回全空间并按正系数求和。也可先只钉面上的有限多个自旋，把钉值视为无穷场，耗尽有限体积后用条件矩鞅收敛得到整面结论。因此 (5) 的右端也上盖 $\operatorname{Var}(H_R)$。在任意原宽上，四份副本的 (4) 若有正下界，就对每个对面正体窗的均方逼近误差或上述混合四阶缺口给出定量下界。[Ding–Song–Sun，推论 1.3](https://arxiv.org/html/2107.09243v3#S1)

回到 $p_*=3/2$。用[原轴二点的抽宽](shell-readout.md)及其 $B$，若同宽逆对数结论 (该文 (1)) 失败，按 $d\log B(r)/\log B(L)$ 取样时，(1) 的左边以及 (4) 的右边都依概率趋于零，加权均值也趋零。确实，在失败假设下全部场子极限高斯，随机的归一谱极限几乎处处是有限正质量的单一传播子。若某项检验沿一列截止有固定正概率保持远离零，则将原谱与该有界检验一同抽联合极限（也可先限制在质量紧区间），在其支撑中找出一个正质量谱和一列坏的确定性实际宽，使原归一场沿子列收敛到对应的自由场。这与 (1) 或条件二阶矩的收敛矛盾。各阶原窗矩上盖在全宽一致，故上述检验量有界。因而，若 (4) 的加权均值有正上极限，即可推出同一列原宽上整面残差有正常数下界且某一档固定镜像增益 $\gtrsim(\log R)^{-2}$。上述论证尚未给出这个四份检验的正下界。
