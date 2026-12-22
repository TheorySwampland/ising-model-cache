# 用稀疏的真实正自旋钉扎比较磁源压力

设 $R=1/a$，$\chi_R$ 为盒磁化率，$b_R$ 是题面原窗的归一化。取固定非负 Schwartz 源 $f$，强度并入 $f$，定义
$$
 h_x=b_R f(x/R),\quad H=\sum_x h_x\sigma_x,\quad
 K_R(f)=\log E_0 e^H,\quad p_x=\tanh h_x,\quad N_R=R^3 b_R.
$$
使用[已有原态估计][base] $b_R\asymp(R^3\chi_R)^{-1/2}$、$\chi_R\gtrsim R^{4/3}$、$\chi_R\lesssim R^2$、固定倍率磁化率比较和 $G(x)\lesssim (1+|x|)^{-1}$。在每个格点独立取 $\xi_x\sim{\rm Bernoulli}(p_x)$，令 $A=\{x:\xi_x=1\}$。读数是原零场中的一个联合事件的概率，
$$
 Z_A=2^{|A|}P_0(\sigma_x=+1\ \text{对全部 }x\in A).
$$
任何固定 $R$ 下 $A$ 几乎必然有限。若 $f\ne0$，$E_\xi|A|\asymp N_R\asymp\sqrt{R^3/\chi_R}$。

## 单次点选的有限格距误差

对所有充分大实数 $R$，
$$
 \|\log Z_A-K_R(f)\|_{L^2(\xi)}
 \le C_f\left[N_R^{-1/2}+\chi_R^{-1/4}\right]\le C_f R^{-1/4}.
 \tag{1}
$$
相同点选也逼近真实的带源磁响应。对任意固定实 Schwartz 探针 $g$ 与固定复数 $z$，以 $E_{A+}$ 表示上述硬钉扎条件期望，$E_h$ 表示原态按 $e^H$ 倾斜，则
$$
 \left\| E_{A+}e^{zX_R(g)}-E_h e^{zX_R(g)}\right\|_{L^2(\xi)}
 \le C_{f,g,z} R^{-1/4}.
 \tag{2}
$$
常数对 $z$ 的紧集一致。式 (1)–(2) 对单个典型点集给出控制。

逐格平均先给出
$$
 \bar Z=E_\xi Z_A=E_0\prod_x(1+p_x\sigma_x)
        =e^{K_R(f)}/\prod_x\cosh h_x,\qquad
 0\le\sum_x\log\cosh h_x\le C_f/\chi_R . \tag{3}
$$
计算随机点集的真实误差需再引入独立的第二个原态副本 $\tau$。令
$$
 Q=\sum_x p_x\sigma_x\tau_x,\qquad
 V_Q=E_{0,0}Q^2=\sum_{x,y}p_xp_yG(x-y)^2.
$$
将位移以半径 $D\ge1$ 分开。近端用 $\|p\|_\infty\lesssim b_R$、$\sum p_x\lesssim b_R R^3$ 和 $\sum_{|y|\le D}G(y)^2\lesssim D$；远端取出 $C/D$，余下 $\sum p_xp_y G(x-y)\le E_0H^2\le C_f$。取 $D=\sqrt{\chi_R}$，得到
$$
 \sum_x p_x^2\le C_f/\chi_R,\qquad V_Q\le C_f/\sqrt{\chi_R}.
 \tag{4}
$$
由[原 Ising 配对上界][pair]，任一 $2k$ 点矩的平方不超过 $(2k-1)!!$ 乘各配对项的平方之和；重复格点亦适用。因此
$$
 E_{0,0}Q^{2k}\le [(2k-1)!!]^2V_Q^k .
 \tag{5}
$$
这使 $Q$ 在固定指数权下的二阶余量可控。例如对任意固定 $c<\infty$，在充分大 $R$ 有 $\|Q^2e^{c|Q|}\|_{L^2(0,0)}\le C_c V_Q$，可由八阶界和指数级数的 Cauchy–Schwarz 得到。向两个副本同时施加任意固定的非负 Schwartz 磁场 $b_R F(x/R)$ 后，其联合密度关于原双副本有一致 $L^2$ 界，故相应的一阶期望仍至多 $C_{F,c}V_Q$。

为同时证明 (1) 与 (2)，先对任意额外的非负探针 $B=X_R(g_+)$ 写
$$
 T_A= E_0[e^B\prod_{x\in A}(1+\sigma_x)],\qquad
 \bar T=E_\xi T_A=E_0e^{H+B}/\prod_x\cosh h_x .
$$
$\bar T$ 有固定上界。令 $H'=H+B$，$a_x(s)=s/(1+p_xs)$，$v_x=p_x(1-p_x)$。Bernoulli 两副本的精确公式是
$$
 E_\xi(T_A/\bar T)^2
 =E_{H',H'}\prod_x[1+v_x a_x(\sigma_x)a_x(\tau_x)] .
 \tag{6}
$$
所有 $p_x=o(1)$；乘积各因子为正，其对数与 $Q$ 的差逐配置至多 $C\sum p_x^2$，而 $\sum_x v_xa_x(\sigma_x)a_x(\tau_x)$ 与 $Q$ 也有同样误差。利用 (4)–(5) 控制指数的二阶余量可得
$$
 0\le
 \operatorname{Var}_\xi(T_A/\bar T)-
 \sum_x v_x\left(\frac{E_{H'}\sigma_x-p_x}{1-p_x^2}\right)^2
 \le C_{f,g_+}\chi_R^{-1/2}.
 \tag{7}
$$
左侧非负可直接由展开于独立中心变量 $\xi_x-p_x$ 的一阶正交投影看出。各单点系数正是 $E_{H'}a_x(\sigma_x)$。

零场至正磁场的插值和 [Ding–Song–Sun 推论 1.3][dss] 给
$0\le E_{H'}\sigma_x\le\sum_y (h_y+b_Rg_+(y/R))G(x-y)\le C b_R\chi_R$。
最后的估计对 $x$ 一致：用边长 $R$ 的立方体覆盖探针并按 Schwartz 尾求和；任一平移立方体的相关质量至多 $C\chi_R$，由已有 MMS 比较 $G(y)\le C\chi_R/R^3$（$|y|_\infty\ge R$）和近区盒质量即得。故 (7) 中显示的一阶方差至多 $CN_R(b_R\chi_R)^2\le C/N_R$。取 $B=0$ 得所需的原点集方差。$Z_A,\bar Z\ge1$ 来自自旋积展开及 GKS，故取对数是 Lipschitz 操作；结合 (3) 即为 (1)。

对一般复探针 $B=zX_R(g)$，在 $\prod_x[(1+p_x\sigma_x)+(\xi_x-p_x)\sigma_x]$ 中按正交的 Bernoulli 单项式展开。每个系数的模至多是将 $B$ 换成 $|z|X_R(|g|)$ 的相应非负系数：展开指数和剩余正源因子，逐项用零场偶自旋矩非负、奇自旋矩为零。非负包络 $|g|$ 的全部估计只需 Schwartz 衰减及一个光滑正包络，或直接使用其衰减逐格求和。由非空子集平方求和，复 $T_A$ 的方差不超过正包络情形。分子 $T_A$ 和分母 $Z_A$ 的点选平均之比精确为 $E_h e^{zX_R(g)}$，且分母至少为一，得到 (2)。以上乘积及展开可先对有限支撑磁源证明，再截尾；固定 $R$ 时各格场绝对可和，点数的任意固定指数矩有限。

## 一批源与两个晚尺度使用同一批空间坐标

对每个源 $f_j$ 取独立颜色的单位强度 Poisson 点流 $(u,t)\in\mathbb R^3\times\mathbb R_+$。同一颜色在每个 $R$ 均使用原来的点流，只保留 $t\le N_R f_j(u)$ 的点，并将 $Ru$ 舍入到最近格点。记点集为 $A_{j,R}$，单一颜色的重复落点只记录一次。这给两个任意实格距以共同的宏观坐标；阈值不同可能保留不同的点。

半开对称格胞中相应的 Poisson 强度 $\lambda_{R,x}$ 满足
$$
 \sum_x\left|\lambda_{R,x}+\log(1-p_x)\right|
 \le C_f(b_R R+\chi_R^{-1}).
 \tag{8}
$$
确实，对称立方胞上的 Taylor 积分消去一次项，总误差至多 $C_f b_R R$；再用 $-\log(1-\tanh h_x)=h_x+O(h_x^2)$。通过 Poisson 加删点耦合，连续点流与 (1) 的精确 Bernoulli 点集平均相差至多 (8) 枚点。对总源 $\sum_j f_j$，先合并所有颜色，胞强度线性相加，再对总源使用 (8)。增删一枚已钉扎集合外的点时，$Z_{A\cup\{x\}}/Z_A=1+E_{A+}\sigma_x\in[1,2]$，由铁磁单调性成立；因此这种耦合的对数压力误差在 $L^1$ 中仍至多 (8) 乘 $\log 2$。所有源均可有非紧尾。

令 $I_R=K_R(\sum_jf_j)-\sum_jK_R(f_j)$，定义同一点流上的实际格点读数
$$
 J_R=\log\frac{P_0(\sigma=+\text{ 于 }\cup_j A_{j,R})}
                    {\prod_jP_0(\sigma=+\text{ 于 }A_{j,R})}.
$$
不同颜色落在同一格点时，点数重复产生的平均对数修正至多 $C\sum_{x,i<j}\lambda_{i,x}\lambda_{j,x}\le C/\chi_R$。因此即使光滑源重叠，也有
$$
 E_\Pi |(I_R-I_S)-(J_R-J_S)|\le C(R^{-1/4}+S^{-1/4}). \tag{9}
$$
对于单源完整压力，直接以 $\log Z_{A_R}$ 作读数，得到相同的两尺度预算。对任意固定有限个源，二幂尺度的绝对误差期望可求和，同一批点流几乎必然逐尺度逼近实际压力。式 (9) 本身对全部实格距以所示均值界成立。与[格胞消元][cell]不同，这里留下的观测只涉及 $O(N_R)$ 个真实格点的联合正自旋概率，不必计算任一网面上的非线性条件磁化。两个晚尺度的这些联合事件概率之比是否趋同仍待证明。

## 点数阈值及两张几何网格

对上述独立点选再作比例 $\alpha_R\downarrow0$ 的薄化，点概率成为 $\alpha_R p_x$，期望点数为 $o(N_R)$。由 (3) 的同一有限格点恒等式，其有效磁场为 $\operatorname{arctanh}(\alpha_R\tanh h_x)\le\alpha_R h_x$（$\operatorname{arctanh}$ 在正半轴凸且在零为零）。零场配对的次高斯界给
$$
 1\le E_\xi Z_{\rm thin}\le\exp(C_f\alpha_R^2),\qquad
 E_\xi|\log Z_{\rm thin}|\le \exp(C_f\alpha_R^2)-1 .
$$
与此相对，$f\ne0$ 时可在一枚正值内球中以固定倍率盒质量下界得到 $\inf_{R\text{ 大}} E_0H^2>0$，从而 $K_R(f)\ge\log(1+E_0H^2/2)\ge c_f>0$。因此 $N_R$ 是这种独立、同轮廓、全正钉扎保持非零压力所需的点数阶；这个下界不涉及自适应的其它采样设计。

现在固定[分离弱源判据][separated]中的高斯形状、强度与宏观间距，只查询其中有理中心的可数个实验。所有实验可共用一列按中心序号指派的 Poisson 颜色，或在同一概率空间为各实验预置独立点流；两种选择都在所有 $R$ 复用同一组实现。对每个实验的总源点集 $A_R$ 和**完整**读数 $\log Z_{A_R}$，由 (1)、(3)、(8) 及点数增删界，
$$
 \sum_{k\ge1}\sum_{a\in\{2,3\}}
 E_\Pi|\log Z_{A_{a^k}}-K_{a^k}(f)|<\infty .
$$
Tonelli 定理再取可数交，得到概率一的点流集合，同时覆盖全部实验及两张网格。在这个集合的每一份固定实现上，原场全实格距唯一，当且仅当对每个实验，$\log Z_{A_{2^k}}$ 和 $\log Z_{A_{3^k}}$ 各自有极限。充分性是先把收敛传回两张网的真实压力，按[分离源的切线识别][separated]和紧性使两张网的场律各自收敛，再调用[两张不公度网向全部实尺度的升级][flow]。两张网的极限无需事先指定相同。反向由全场收敛及指数矩的一致可积性。这里固定点流、仍对原临界自旋求概率；单次自旋样本不提供这些硬钉扎概率。

## 固定一份原格标记，在所有实尺度同时钉扎

还可以在原始的 $\mathbb Z^3$ 上一次固定 iid 标记 $U_x\sim{\rm Unif}(0,1)$。对每个 $R$ 令 $A_R(f)=\{x:U_x\le\tanh[b_R f(x/R)]\}$。不移动标记，随 $R$ 只改变点选阈值。对任意预定可数族的非负 Schwartz 源 $f,g$，以及任意 $0<\kappa<1/6$，几乎每一份固定标记均满足
$$
 \begin{split}
 \big|\log Z_{A_R(f)}-K_R(f)\big|&=O_{U,f,\kappa}(R^{-\kappa}),\\
 \left|\log E_{A_R(f)+}e^{X_R(g)}
       -[K_R(f+g)-K_R(f)]\right|&=O_{U,f,g,\kappa}(R^{-\kappa})
 \end{split}                                                           \tag{10}
$$
于**全部充分大的实半径**。这给同一份格点标记上任意两晚尺度的净误差，并同时识别真实带场态的正源响应。分离的不同高斯源可以重叠。

具体地，记 $T(A,B)=E_0[e^{\sum B_x\sigma_x}\prod_{x\in A}(1+\sigma_x)]$。$B_x\ge0$ 时，$T$ 对 $A$ 的包含及 $B$ 的逐点增加均单调：增添一枚钉点的比值为 $1+\langle\sigma_x\rangle_{B,A+}\ge1$，外场导数的符号也由同一带场磁化给出。特别地 $T\ge1$。在 $M\le R\le2M$ 取对数步长 $\delta\asymp M^{-\kappa}$，$M=2^j$。任一格段的左端 $r$ 上可用确定的上下场逐点夹住整个格段的场。例如第一源取 $b_r(f-C\delta F)_+(\cdot/r)$ 与 $b_r(f+C\delta F)(\cdot/r)$，其中正快降或足够高次多项式衰减包络 $F$ 同时控制 $f$、伸缩导数及近邻倍率上的取值；用到 $|\partial_{\log R}\log b_R|\le C$。对第二源 $g$ 同样构造包络。下截断可能只有连续性，但 (3)–(7) 只用系数非负、方差与逐格上盖，常数统一。因网共用同一份 $U$，从端点上下场得到的两个 $T$ 确实逐配置夹住该段的 $T(A_R(f),b_R g(\cdot/R))$。上下场对应的实际平滑对数配分函数与 $K_R(f+g)$ 相差 $O_{f,g}(\delta)$，可沿源直线插值，以共同二矩及指数矩界上盖导数；式 (3) 的确定 $\cosh$ 修正为 $O(\chi_r^{-1})$。

每个端点上下两个 $\log T$ 由 (7) 的方差界、$\bar T=O(1)$ 和对数在 $[1,\infty)$ 上的 Lipschitz 性，有均方误差 $O(M^{-1/2})$。用 Chebyshev 在 $O(M^\kappa)$ 个格段上并合，任一端点的误差超出 $M^{-\kappa}$ 的概率至多 $C M^{3\kappa-1/2}$，对二幂 $M$ 可和。Borel–Cantelli 和单调夹逼遂给 $\log T=K_R(f+g)+O(R^{-\kappa})$。取 $g=0$ 及两式相减即证 (10)。因此也可直接在这份冻结标记上以硬钉扎完整读数的全实尺度收敛取代平滑压力的收敛。这里冻结的是每个物理格点的标记，与前文冻结宏观 Poisson 坐标是两种不同耦合。

若要直接读两个远窗的交互，可给每一枚源独立的格点标记颜色，并在总源读数中取各色钉点的并。其单点入选率为 $p^*=1-\prod_j(1-p_j)$，不同格点独立，相应外场 $\operatorname{arctanh}p^*$ 与各源之和的逐点绝对误差求和为 $O(1/\chi_R)$。同一端点夹逼先逐色进行再取并，故总源仍有 (10) 的全实半径误差。还有，在一段 $M\le R\le2M$ 的任何半径出现两色重合的概率，至多为各色上包络的乘积对全格求和，即 $C b_M^2 M^3=O(1/\chi_M)$，其中此处用固定倍率 $2$ 的共同正包络。对二幂段可和，故每个固定有限实验在几乎每份标记上，充分晚后所有实半径都无异色重合。各个 $2^{|A|}$ 从那时起精确相消。于是 (9) 中原态的联合正自旋事件概率比，在这份固定的物理格点标记上也有 $O_{U,f,\kappa}(R^{-\kappa}+S^{-\kappa})$ 的两尺度误差。

## 严格增长下的点选涨落

对非零正源，(7) 在 $B=0$ 时的一阶方差 $s_R^2$ 也有下界 $c/N_R$。取 $f$ 有正下界的一枚固定内球。在较小同心球中，
$$
 E_h\sigma_x=\frac{E_0[\sigma_x\sinh H]}{E_0\cosh H}
 \ \ge\ \frac{E_0(\sigma_x H)}{E_0\cosh H}
 \ \ge\ c_f b_R\chi_R .
$$
第二个不等号利用内球的固定倍率盒质量比较，分母有共同上盖。因 $\chi_R\to\infty$，再减去 $p_x$ 仍保留下界；小球内有 $cR^3$ 个点且 $p_x\gtrsim b_R$，故 $s_R^2\asymp N_R^{-1}$。若 $\chi_R/R^{3/2}\to\infty$（包括[严格增长分支][growth]），(7) 的高阶点选方差为 $o(s_R^2)$。独立的一阶项的单项绝对值至多 $C b_R\chi_R=O(1/N_R)$。对准确 Bernoulli 掩膜应用 Lindeberg 定理及对数的 Taylor 展开，得到
$$
 \frac{\log Z_A-\log\bar Z}{s_R}\Longrightarrow \mathcal N(0,1)
 \quad\text{于点选的随机性。}
$$
这里的主方差使用同一原态在真实平滑磁场下的磁化 $E_h\sigma_x$。这项极限刻画随机空间采样的误差，磁化场本身仍可有非高斯响应。

[base]: ../input/foundation.md
[pair]: https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/compactness-route.md
[dss]: https://arxiv.org/abs/2107.09243
[growth]: uniform-fourth-deficit.md
[cell]: grid-source-pressure.md
[separated]: separated-source-pressure.md
[flow]: https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/normalization-flow.md
