# 轴线易感率发散时，比热的尺度严格小于重叠的尺度

写 $G_\beta(x)=\langle\sigma_0\sigma_x\rangle_{\beta,0}$，取三维最近邻无限体积自由态。假设临界轴向二点满足 $\sum_{j\ge1}G_{\beta_c}(j e_1)=\infty$。令 $F,H$ 为任意关于自旋整体反演为偶的固定局部函数，$Q_R=[-R,R]^3\cap\mathbb Z^3$。则有
$$
 \frac{\sum_{x\in Q_R}|\operatorname{Cov}_{\beta}(F,\tau_x H)|}
      {B_{\beta,R}}\ \longrightarrow 0,\qquad
                 B_{\beta,R}=\sum_{x\in Q_R}G_\beta(x)^2 . \tag{1}
$$
可在任意 $\beta\le\beta_c$ 趋于 $\beta_c$、$R\to\infty$ 的联合极限中使用，亦可固定 $\beta=\beta_c$，或在冷侧直接取 $R=\infty$。当 $F,H$ 为键能时，分子各项非负。在冷侧对三个正坐标方向的键能求和，得到比热的协方差和是 $o(\sum_xG_\beta(x)^2)$。后者恰为两份独立原自旋的重叠易感率。式 (1) 不指定温差与窗宽的关系。[原两电流避让与温度导数](native-ray-recurrence.md)

## 在二点平方的端点权下平移磁腿

对每个固定位移 $v$ 及 $\beta_c/2\le\beta<\beta_c$，有
$$
 \sum_{x\in\mathbb Z^3}|G_\beta(x+v)-G_\beta(x)|^2
 =\int_{[-\pi,\pi]^3}|e^{ik\cdot v}-1|^2
          \widehat G_\beta(k)^2\,\frac{dk}{(2\pi)^3}\le C_v. \tag{2}
$$
亚临界二点可和，故可用 Plancherel。原格红外界给 $0\le\widehat G_\beta(k)\le C|k|^{-2}$，被积函数在原点附近至多 $C_v|k|^{-2}$，三维可积。固定 $v$ 后令温度趋临界，Fatou 给临界时相同的格点差分平方上界。[格点红外界，式 (5.9)](https://arxiv.org/html/1912.07973v4#S5.SS2)

将 $x\in Q_R$ 按 $G_\beta(x)^2/B_{\beta,R}$ 抽取。联合极限中 $B_{\beta,R}\to\infty$，因为每个先固定的盒子内二点趋于临界值，而临界平方和发散。因此 $x$ 以趋一概率离开每个固定盒，并由 (2) 得
$$
 \max_{v\in V}\left|G_\beta(x+v)/G_\beta(x)-1\right|
                   \longrightarrow 0\quad\text{依概率} \tag{3}
$$
对每个先固定的有限集 $V$ 成立。改按 $G_\beta(x+u)G_\beta(x+v)$ 取权时仍成立，归一常数除以 $B_{\beta,R}$ 趋一。这由 (2) 和 Cauchy–Schwarz 直接给出，亦可用固定短路的 GKS 比较上盖密度。无需把一个未知的冷侧远端二点同临界二点逐点相比。[临界平方和](marginal-shell-scale.md)

取固定不同近端 $a,c$ 与远端 $x+u,x+v$。在第一条真实磁腿的奇路径上逐层选点，另一条磁腿单独加一份真空作查询。临界轴线和发散时，径向分块的命中证明对任意容差只使用有限个格点及如下两项输入。块内的有限二点接近临界值，远端二点经这些格点平移后的比接近一。第一项由固定盒内收敛提供，第二项对上述任一端点权由 (3) 提供。为明确极限次序，先在临界态选定 $k$ 个块及其间隔，使块间一访、两访比的误差至多 $\eta$。令 $V$ 包含所有块内可能的选点所需的远端位移。在 (3) 的好点上，原条件二阶矩给零命中概率至多 $C/k+C\eta+o(1)$，其中 $o(1)$ 对所有红色选路一致。红远端越过所有块也有趋一概率。最后先令 $\eta$ 趋零，再增大 $k$。单色骨架与独立增广磁腿的命中概率记为 $h$ 时，真正两有源并图的避让率 $1-p$ 至多为 $\sqrt{1-h}$。故两种交叉配对的**真实避让率**在相应 $G_\beta(x+u')G_\beta(x+v')$ 端点权下均趋零。[分块的一访、两访及单侧比较](native-ray-recurrence.md)

## 任意两枚局部偶观测

取 $F=\sigma_a\sigma_c$、$\tau_xH=\sigma_{x+u}\sigma_{x+v}$。键能的协方差恰为两种交叉配对各自的二点积乘其两份真实电流避让率之和。由上一节即得 (1)。少量重合端点的总费用有界。[两种分离配对的热响应](thermal-current-survival.md)

为处理一般的偶函数，在各局部窗口内选固定有限连通格图，将所有偶自旋单项式写成内部若干键能 $E_e=\sigma_i\sigma_j$ 的积。固定 $\eta_0>0$ 后，利用 $E_e=(e^{\eta_0E_e}-\cosh\eta_0)/\sinh\eta_0$，这种函数是有限多个 $\exp(\sum_e\lambda_e E_e)$ 的线性组合，各 $\lambda_e$ 可只取 $0,\eta_0$。在两个不相交窗口上取其中两项 $U,V$。正的比值满足
$$
 \log\frac{E_\beta[UV]}{E_\beta U\,E_\beta V}
    =\int_0^1\int_0^1\sum_{e,f}\lambda_e\lambda'_f
       \operatorname{Cov}_{\beta+s\lambda+t\lambda'}(E_e,E_f)\,ds\,dt .
$$
右侧每个有缺陷键强度的协方差至多是对应未扰动原协方差的固定倍数。确实，对两个交叉配对的避让分子，把两份整数电流每条边按零、正偶、奇合并，权分别为 $1,\cosh J_e-1,\sinh J_e$。避让及源约束都只读这三种状态。只有固定数目的键改变，且强度在紧区间 $[\beta_c/2,\beta_c+\eta_0]$ 中，分子各项及无源分母的权比上下有界，常数与 $x,R,\beta$ 无关。有限盒先证明，固定观测后取自由耗尽即可。另外 $U,V$ 及其倒数有固定界，从对数比的界可还原到协方差本身。按有限个窗口基函数展开并用三角不等式，(1) 对所有所述偶函数成立。固定窗口大小时也对两函数的单位球一致。[已有偶单项式的两腿上界](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit/work/local-vector-contact.md)

例如在固定体窗中逐格点任取一致有界、支撑于固定邻域的偶函数 $F_x$。在同一联合极限，
$$
 \frac1{R^3 B_{\beta,R}}\operatorname{Var}_{\beta}
       \sum_{x/R\in D}\big(\tau_x F_x-E_\beta F_x\big)\ \longrightarrow0 .
$$
对每个可能的局部基函数对先用 (1)，再用固定平移的 MMS 壳上盖 $B_{\beta,CR}\le C_D B_{\beta,R}$。而对原重叠 $\sigma_x^1\sigma_x^2$，正体积小盒上该归一化的方差在其原量级有正下界，由小盒自交点对数及同一倍数比较给出。因此沿这一分支，任何按重叠规范求和的有界局部热观测都无法充当原两副本的平方尺度涨落。原单份磁化的高阶宏观缺口仍需独立的下界。
