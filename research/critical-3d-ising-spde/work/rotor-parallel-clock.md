# 并行临界桥在原 Glauber 时钟上的全谱与四点

2026-11-30，作者推导。令 $A=-L_r$ 为原连续单翻生成元的正算子，$P_\epsilon$ 为临界桥的双边层并行转移，$B_\epsilon=I-P_\epsilon$。以下使用同一个零场 Ising 平衡态、同一单站平均翻率和同一物理时间。对任一有限立方自由子图、任一许可步长，$B_\epsilon$ 的每级本征值与 $\epsilon A/(1+\epsilon A)$ 的对应本征值在体积无关的常数内。在真正的确定滞后 $t=n\epsilon$，任一磁化或磁化平方的均方增量相对于连续过程有 $O(\epsilon+1/n)$ 的误差。在足够小的步长上，这直接将宏观半衰附近的原双时及四时连通四点交给并行链测量。[原中点翻率及硬条件磁力](rotor-critical-bridge.md) · [原 Gibbs 场的局部并行更新和时面定理](rotor-parallel-update.md)

## 隐边条件生成元的未观测部分

沿用两套边 $b$ 的联合平衡律 $\nu(dq,db)$。记 $Vf(q,b)=f(q)$ 为 $L^2(\mu)\to L^2(\nu)$ 的等距嵌入，$V^*$ 给旧 $q$ 条件平均。给定 $b$，$q_i$ 是独立二值变量。以 $D_i$ 表示扣除第 $i$ 个条件坐标平均的正交投影，$\alpha_i(b)=c_i(+,b)+c_i(-,b)$。两态可逆性给
$$
 H_i=\alpha_iD_i=c_i(q_i,b)(I-F_i),\quad H=\sum_i H_i,\quad
 V^* H V=A,\qquad P_\epsilon=V^*\prod_i(I-\epsilon H_i)V.                \tag{1}
$$
$F_i$ 翻转站点 $i$，$2\le\alpha_i\le2\cosh(6K)$，$\epsilon\le[2\cosh(6K)]^{-1}$。各 $H_i$ 在每个条件纤维两两交换。条件正交分解的非平凡站点集为 $S$ 时，$H$ 的本征值为 $\sum_{i\in S}\alpha_i$，全步系数为 $\prod_{i\in S}(1-\epsilon\alpha_i)$。因而 $0\preceq P_\epsilon\preceq I$，并且
$$
 V^*\frac{\epsilon H}{I+\epsilon H}V\preceq B_\epsilon
              \preceq \epsilon A,\qquad B_\epsilon\preceq I.              \tag{2}
$$
下界用 $\prod(1-x_i)\le e^{-\sum x_i}\le(1+\sum x_i)^{-1}$，上界用并集上界。

记 $C_1f=(I-VV^*)HVf$。有一项保持所有空间频率的局部估计
$$
       \|C_1f\|^2=E_\mu\operatorname{Var}_{b\mid q}
           \left(\sum_i c_i(q_i,b)[f(q)-f(q^i)]\right)
             \le C_\beta\langle f,Af\rangle .                             \tag{3}
$$
给 $q$ 后不同原边的潜变量独立，只有相同或最近邻两站的系数可以相关。令 $a=e^{2\beta}$、$u_i=|\{j\sim i:q_iq_j=-1\}|$、$r_i=e^{-\beta q_i\sum_{j\sim i}q_j}$。以 $\Sigma(q)$ 表示这些系数的条件协方差，双边层的单边积分给
$$
 2\Sigma_{ii}=(2a-1)^{u_i}-r_i^2,\qquad
 2\Sigma_{ij}=r_i r_j(e^{2\beta q_iq_j}-1)\quad (i\sim j).              \tag{4}
$$
确实一层的乘积率为 $\prod_{e\ni i}e^{-K b_e q_i}$。其二次边矩在同向边是一，反向边是 $\cosh(2K)=2a-1$。相邻率乘积只共享同一条边，其联合矩比独立边矩多因子 $e^{2\beta q_iq_j}$。取两层均值使协方差除以二。故 (3) 可用矩阵 $2\operatorname{diag}(r)^{-1/2}\Sigma(q)\operatorname{diag}(r)^{-1/2}$ 的最大绝对行和，因 $\langle f,Af\rangle=\frac12 E\sum r_i|f(q)-f(q^i)|^2$。

度数至多六时可统一取
$$
                  C_\beta=\frac{(2a-1)^6}{a^3}+(5-6/a)a^3 .             \tag{5}
$$
给一枚中心补足缺少的反向邻居可提高 $r_i$ 及对角率方差除以 $r_i$ 的上界。对补足后的六邻星写 $r_u=a^{u-3}$。对角项 $a^3(2-a^{-1})^u-a^{u-3}$ 从 $u=0$ 至六递增，因为单步增量之符号由 $a^{5-u}(2-a^{-1})^u-1\ge0$ 决定。原同向邻居的 $r_j\le a^2$，反向邻居的 $r_j\le a^3$。相应非对角行和至多 $(a-1)\sqrt{r_u}[(6-u)a+u\sqrt a]$，这随 $u$ 也不减。取全反向星，即得 (5)。完整棋盘环境的体内行和达到此数。

## 有质量的单步比较

将 $H$ 按 $V L^2(\mu)$ 与其正交补分块，右下块记为 $H_\perp$。质量 $s>0$ 的 Schur 补为 $s+A_s$，其中 $A_s=A-C_1^*(s+H_\perp)^{-1}C_1$。它有逐方向界
$$
          \frac{s}{s+C_\beta}A\preceq A_s\preceq A.                      \tag{6}
$$
对任意 $u\perp \operatorname{Ran}V$，写 $a_f=\langle f,Af\rangle$、$x=\langle HVf,u\rangle$。正性及 (3) 分别给 $|x|^2\le a_f\langle u,H u\rangle$ 和 $|x|^2\le C_\beta a_f\|u\|^2$。在 $a_f+2\operatorname{Re}x+\langle u,Hu\rangle+s\|u\|^2$ 中配平方再取 $u$ 的下确界，得到 (6)。零能方向直接成立。$\beta=0$ 时 $C_\beta=0$，两空间间的块为零。

取 $s=1/\epsilon$。由 $V^*(s+H)^{-1}V=(s+A_s)^{-1}$ 与 (2)，
$$
 \boxed{\quad \frac{\epsilon A}{1+C_\beta\epsilon+\epsilon A}
                \preceq B_\epsilon\preceq \epsilon A,
                         \qquad 0\preceq B_\epsilon\preceq I.\quad}        \tag{7}
$$
特别按升序写正生成元的本征值 $\lambda_j$ 和单步亏损本征值 $b_j$，包括重数和零模。任意体积、任何 $j$ 均有
$$
 \frac{\epsilon\lambda_j}{1+C_\beta\epsilon+\epsilon\lambda_j}
               \le b_j\le\min(1,\epsilon\lambda_j).                       \tag{8}
$$
对于 $\epsilon\lambda_j\ll1$ 的松弛时间，$-\log(1-b_j)/\epsilon$ 因此以相对 $O(\epsilon+\epsilon\lambda_j)$ 逼近原频率。高频的单步亏损有界这一截断无法省略。即使取 $\beta=0$，度为 $m$ 的 Walsh 乘积也有 $\lambda=2m$、$b=1-(1-2\epsilon)^m$。这些结论对自由穿孔及任何边界度数降低的图仍成立。这里利用条件率噪声的有限范围获得 (7)；局部投影乘积的其他谱控制可见 [Anshu、Arad 与 Vidick 的 detectability lemma](https://arxiv.org/abs/1602.01210)。

在常数的正交补上对 (7) 取逆，还得到真平衡积分自相关的逐方向界
$$
 0\preceq \epsilon B_\epsilon^{-1}-A^{-1}
       \preceq \epsilon I+C_\beta\epsilon A^{-1}.                         \tag{9}
$$
离散积分在此含零时整项。若采用梯形积分的零时半权，左右端均再减 $\epsilon I/2$。

## 真实整数时差的相对误差

对每个 $n\ge1$ 置 $t=n\epsilon$、$D_t=tA/(1+tA)$、$G_n=nB_\epsilon/(1+nB_\epsilon)$。应用递增算子函数 $x/(1+x)$ 于 (7)，得
$$
 \frac{tA}{1+C_\beta\epsilon+(n+1)\epsilon A}
       \preceq G_n\preceq D_t,
 \qquad \frac1{1+\delta}D_t\preceq G_n,
       \qquad \delta=\max\{C_\beta\epsilon,1/n\}.                        \tag{10}
$$
这已给按几何步数采样与原指数采样的单向误差。对确定步数则记 $E_t(f)=\langle f,(I-e^{-tA})f\rangle$。存在绝对常数 $C$，当 $\delta\le1$ 时，
$$
 \left|\langle f,(P_\epsilon^n-e^{-tA})g\rangle\right|
         \le C\delta\sqrt{E_t(f)E_t(g)} .                                 \tag{11}
$$
任一许可步长和所有 $n\ge1$ 另有 $\langle f,(I-P_\epsilon^n)f\rangle\asymp_\beta E_t(f)$，常数与 $n$、图及测试方向无关。其证明直接对标量使用 $1-(1-b)^n\asymp nb/(1+nb)$、$1-e^{-x}\asymp x/(1+x)$ 与 (10)。

给出 (11) 在不交换算子上的步骤。取 $[0,1]$ 上的光滑函数 $\Phi(y)=1-\exp[-y/(1-y)]$，端点 $\Phi(1)=1$，并光滑紧支延拓到实线。傅里叶变换有 $\int |s\widehat\Phi(s)|\,ds<\infty$。由 (10)，$0\preceq D_t-G_n\preceq\delta D_t$。在 $e^{isD_t}-e^{isG_n}$ 的 Duhamel 公式中，左端酉传播与 $D_t$ 交换，右端酉传播在 $D_t^{1/2}$ 范数中的算子界为 $\sqrt{1+\delta}$，因为它与 $G_n$ 交换。故相应双线性误差至多 $|s|\delta\sqrt{1+\delta}\sqrt{\langle f,D_tf\rangle\langle g,D_tg\rangle}$。积分给 $e^{-nB_\epsilon}$ 与 $e^{-tA}$ 的对比。在 $0\le b\le1$ 还逐点有 $0\le e^{-nb}-(1-b)^n\le (C/n)\,nb/(1+nb)$。对 $b\le1/2$ 将其上盖为 $Cnb^2e^{-nb}$，对 $b>1/2$ 直接用 $e^{-n/2}$。由 $G_n\preceq D_t\preceq I-e^{-tA}$ 即得 (11)。

## 原半衰时间上的磁增量与连通四点

令 $Y=\sum_i a_i q_i$ 为题设方差一的原磁源。记 $M=Y^2-1$。两条平稳链上直接可测
$$
 \mathcal K(t)=E[Y(0)^2Y(t)^2]-1-2E[Y(0)Y(t)]^2 .
$$
其零时值恰为 $-D_R$。用并行步数 $n$ 估算原时滞 $t=n\epsilon$，真正的连通四点满足
$$
 |\mathcal K_{\|}(n)-\mathcal K_r(t)|
             \le C\delta\,[E_t(M)+E_t(Y)] .                             \tag{12}
$$
第一项直接用 (11)，另一项用两个磁自相关绝对值均至多一。原零场 Wick 上界给 $\|M\|_2^2=2-D_R\le2$。同一估计可将四条磁腿分置在四个不同的真实时刻。每个非零时间间隔写成 $n_j\epsilon$，误差至多 $C\sum_j\max(C_\beta\epsilon,1/n_j)$，常数只依赖固定探针。将相邻半群逐一替换，每处两端各是过去或未来至多三份磁读数的条件乘积，其 $L^2(\mu)$ 范数由平稳 Hölder 和原磁化的固定阶 Wick 界一致控制。两点乘积也作相同替换，重合时刻先合并插入。因此可在原宏观时间直接比较完整连通量，免去时间积分或孤立谱峰的假设。

在原严格记录或一般具有 $D_R\gtrsim\chi_R/R^3$ 的尺度，可取 $\epsilon_R=o(\chi_R/R^3)$。在所有趋于无穷的物理间隙、特别在原半衰时间附近，(12) 和四时式的绝对误差为 $o(D_R)$。物理时刻需取最近格点时，原半群在 $t>0$ 的算子导数范数至多 $1/(et)$，故取整另付 $O(\epsilon_R/t)$。这些是两种真实平衡过程在相同时间的系统误差，采样标准误可独立计算。[原归一磁源的全尺度静态下界](thermal-window.md)

对于空间支撑两两相距至少 $L$ 的四条腿，固定步长还可直接检验等时原累积量。若 $n=\max_j n_j-\min_j n_j\ge1$ 是各报告步数的跨度，则
$$
 |\kappa_{\|}(Y_1(n_1),Y_2(n_2),Y_3(n_3),Y_4(n_4))
                         -\kappa_\mu(Y_1,Y_2,Y_3,Y_4)|
       \le C e^{-c L^2/n}.                                                \tag{12a}
$$
这里只需四个磁源的绝对权包络在原态有统一方差界。给 $b$ 后各站新旧对独立且边际相同，故支撑不交的任意圆柱函数 $U,V'$ 有 $\langle U,(I-P_\epsilon)V'\rangle=0$。一步转移将函数支撑增大至多一格，所以实际距离 $l$ 处对所有 $j\le l$ 都有 $\langle U,P_\epsilon^j V'\rangle=\langle U,V'\rangle$。在 $k$ 步中用 $P_\epsilon^k=E\mathrm T_{|S_{2k}|/2}(2P_\epsilon-I)$，其中 $S$ 为简单对称游走。把次数 $>m$ 的多项式改成 $I$，得到支撑只增长 $m$、$L^2$ 范数至多一、误差算子范数至多 $4e^{-(m+1)^2/k}$ 的真实半群近似。它在距离至少 $m$ 的双圆柱配对上仍严格为等时，因为各多项式在一处取一。[作用于真实时间核的 Chebyshev 延时](low-frequency-response.md)

先把四个读数截到 $[-K,K]$，对每个非零时间间隔使用这个 $m=\lfloor L/4\rfloor$ 的近似。逐个替换的误差至多 $C K^4e^{-cL^2/n}$。替换后的四时配对严格等于等时配对。确实，按最晚时刻逆推，早时读数组合的支撑至多扩展其已经历的多项式次数之和；在最新读数向前一步并入时，两侧扩展的次数结合仍不超过 $3m<L$。故可在其配对中去掉该多项式，再重复至同一时刻。两点乘积按同法处理。各单时读数的李–杨或 Wick 矩界给 $P(|Y_j|>K)\le C e^{-cK^2}$，用平稳 Hölder 时跨时截断误差也受这个量的固定幂上盖。取 $K=1+L/\sqrt n$，多项式因子可吸入较小的指数，即得 (12a)。若原来 $n\le L$，直接使用各间隙的真实整数步数、无须截断，四时与等时原量逐有限盒完全相同。这样预先分开的四磁源可在互不相同的扩散以下时刻同时受检。

更具体地，设 $t_r(v)=\inf\{t:E_t(Y)\ge v\}$。在原半衰附近若离散网格上的 (11) 相对误差不超过 $\eta<1/2$，则并行半衰的物理时长介于 $t_r(1/[2(1+\eta)])$ 与 $t_r(1/[2(1-\eta)])+\epsilon$ 之间。也可用并行实测曲线反向为原半衰括区间。由于 $E_t(Y)\le t\langle Y,AY\rangle\le Ct S_R$、$S_R=\sum_i a_i^2\asymp\chi_R^{-1}$，两种半衰附近都有 $n\gtrsim\chi_R/\epsilon$。故 (11) 的 $1/n$ 项在这些位置自动下降。把水平精度转为没有任何谱分布前提的同水平时间比，还可能遇到相关曲线接近半高的平台。每份有限记录可直接用曲线量出上述括区间。

单步也有能核验该四点估计的等式。写 $v_i(b)=\operatorname{Var}(q_i\mid b)$。原线性源满足 $B_\epsilon Y=\epsilon A Y$，故两种正算子的第一及第二标量谱矩完全按步长匹配。对平方磁源则有严格的正修正
$$
 \langle M,(\epsilon A-B_\epsilon)M\rangle
   =4\epsilon^2\sum_{i<j}a_i^2a_j^2
               E_\nu[\alpha_i\alpha_j v_i(b)v_j(b)] .                    \tag{13}
$$
给 $b$ 后 $M$ 只有零、一、二阶独立坐标分量。二阶分量 $2a_i a_j[q_i-E(q_i|b)][q_j-E(q_j|b)]$ 的单步亏损相比两枚边际亏损之和少 $\epsilon^2\alpha_i\alpha_j$，即得 (13)。对宏观光滑磁源它在固定正常数之间乘 $\epsilon^2 S_R^2$。该正修正属于一步平方读数；宏观确定滞后的原截断四点由 (12) 校准，其符号和量级仍由实际连续过程决定。

## 同一宏观时长的正响应

写 $A_\epsilon=B_\epsilon/\epsilon$、$A_0=A$。以率 $1/\epsilon$ 对并行步作 Poisson 计时，在独立均值 $1/z$ 的指数时刻观察，则步数 $N$ 的概率为 $z\epsilon(1+z\epsilon)^{-k-1}$，$k=0,1,\ldots$。对中心读数 $f$，实际两时协方差为 $z\langle f,(z+A_\epsilon)^{-1}f\rangle$。其对步长的导数处处非负。在每个条件纤维有
$$
 -\partial_\epsilon A_\epsilon
  =V^*\int_0^1 2s\sum_{i<j}H_iH_j
               \prod_{k\ne i,j}(I-s\epsilon H_k)\,ds\,V\succeq0.          \tag{14}
$$
对 $[I-\prod(I-\epsilon H_i)]/\epsilon$ 先写成一阶导数在 $s\in[0,1]$ 的平均，再微分即得。若 $g=(z+A_\epsilon)^{-1}f$，协方差的导数就是 $z\langle g,(-\partial_\epsilon A_\epsilon)g\rangle$。在 $0<s<1$ 时其余各条件因子都严格正，因此导数消失当且仅当 $g$ 是 $q$ 的仿射函数。每个 $b$ 的条件样本对所有 $q$ 有正概率，总阶数至多一的条件坐标空间均为 $\operatorname{span}\{1,q_i\}$。故对每个非零中心偶读数，特别对 $M$，在每个真实 $z>0$ 上导数都**严格为正**。在边长至少二的三维自由立方体且 $\beta>0$，任一非零线性磁源也有严格正导数。否则奇 $g$ 必为线性，且 $A_\epsilon g=Ag=2\sum_i d_i q_i r_i$。每个 $d_i\ne0$ 的站有至少三邻，其所有邻居乘积再按度数奇偶带上中心的最高次单项式在 $q_i r_i$ 中系数非零。不同中心的闭星相交至多两站，所以这个单项式只能来自该站。这与 $f=zg+Ag$ 线性矛盾。对于平衡两时 $Y^2$ 的普通四点，这给原宏观时长上的严格方向；连通化还需减去磁二点的平方。

还可以给同一个宏观时长的正向效应一条带规模的精确等式。设
$$
 \begin{split}
 W&=8\sum_{i<j}a_i a_j q_iq_j E[c_i c_j\mid q],\qquad
 K_M=\langle M,W\rangle
    =4\sum_{i<j}a_i^2 a_j^2 E[\alpha_i\alpha_j v_i v_j],\\
 f_z&=(z+A)M=zM+4Y\sum_i a_i q_i r_i-4\sum_i a_i^2 r_i .
 \end{split}                                                            \tag{15}
$$
这些读数只需原硬构形与最近邻率。不同非邻站的 $E[c_i c_j\mid q]=r_i r_j$，真邻站另加 (4) 的条件协方差。平方多项式的三坐标混合差恒为零，故 $(A-A_\epsilon)M=\epsilon W$ 精确成立。分别在并行几何步数 $N$ 和原连续指数时刻 $T$ 观察同一个 $f_z$，两者的**实际方差配对**相差
$$
 \begin{split}
 &E_{\|}[f_z(q_0)f_z(q_N)]-E_r[f_z(q_0)f_z(q_T)]\\
 &\hspace{12mm}=z\epsilon K_M
       +z\epsilon^2\langle W,(z+A_\epsilon)^{-1}W\rangle
       \ \ge\ c_\beta z\epsilon S_R^2 .                                 \tag{16}
 \end{split}
$$
在并行预解式中代入 $f_z=(z+A_\epsilon)M+\epsilon W$，展开再减原值 $z\langle M,(z+A)M\rangle$ 即证。下界用 (13) 中的有界正条件方差及 $\max_i a_i^2=o(S_R)$。特别 $z$ 可以取真实原磁化半衰时间的倒数。在所有 $\epsilon\le z$ 上两边之差还至多 $C_\beta z\epsilon S_R^2$。事实上 $W$ 与 $4(\sum a_i q_i r_i)^2$ 的差仅有对角和最近邻，绝对值至多 $C S_R$。单站 $q_i r_i$ 给其它自旋后的条件均值严格为零。四重乘积里若某一因子既不重复、又与其余各站均不相邻，该项的均值为零。没有这种孤点的四元组都能分成两对，每对距离至多三。各近对的绝对权和至多 $C S_R$，故 $\|W\|_2\le C S_R$。于是 (16) 的第二项上盖于 $C\epsilon^2 S_R^2$。这给无需求取大图本征向量的宏观正响应及其实际量级。原零时 Binder 是否沿无界尺度有固定正下界仍取决于原模型的磁四点。
