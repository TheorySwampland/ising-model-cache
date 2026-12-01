# 薄膜热压强的普通自由面对面上界

令 $B=\Gamma\times C_n$ 为自由横截面、正时间周期的临界零场膜，$C=\Gamma\times C_{2n}$ 为时间二重覆盖，$n\ge3$，$D_0=2\log Z_B-\log Z_C$。任取一道时间切片 $S$，打开该面后取内部自由条 $L=\Gamma\times\{1,\ldots,n-1\}$。以下矩阵由**零场、两端全自由**的普通两点给出，$x,y\in\Gamma$：
$$
       h_{xy}=\beta_c^2\langle\sigma_{x,1}\sigma_{y,n-1}\rangle_L .       \tag{1}
$$
设 $G$ 为底膜 $B$ 的零场自旋协方差，$g_u=\langle\sigma_{u^+}\sigma_{u^-}\rangle_C$。在任一底点集 $U$ 上赋正的确定观测精度 $t_u$，令 $T=\operatorname{diag}(t_u:u\in U)$。则有限原图有
$$
 D_0\le\sum_{u\in U}t_u g_u+2\operatorname{Tr}\!\left[h\{G_{SS}-G_{SU}(T^{-1}+G_{UU})^{-1}G_{US}\}\right].                        \tag{2}
$$
两项依次来自反足两点和利用全部真实报告线性预测切片后留下的误差。所取 $U$ 也可包含打开后条内的点。证明只在零场 $G$ 上作矩阵运算，任意符号观测场的效应由一个逐场自由条估计吸收。

## 打开普通膜和二覆盖

先在任意共同确定外场 $Y$ 中进行比较。将完整一周转移按端层自旋 $s,t\in\{\pm1\}^{\Gamma}$ 写作 $K_Y(s,t)>0$，端层原横向作用及其外场各付一半。条内的共同场可不关于时间反射对称。在两张图上用同一组 $Y$ 有
$$
 Z_B(Y)=\sum_s K_Y(s,s),\qquad Z_C(\widetilde Y)=\sum_{s,t}K_Y(s,t)K_Y(t,s).
$$
其中 $\pi_Y(s)=K_Y(s,s)/Z_B(Y)$ 正是底膜的切片分布。对 $F_Y=\log K_Y$ 及两份独立 $s,t\sim\pi_Y$，Jensen 不等式给
$$
 D(Y)=-\log E\exp\{F_Y(s,t)+F_Y(t,s)-F_Y(s,s)-F_Y(t,t)\}
 \le 2\{E F_Y(s,s)-E F_Y(s,t)\}.                                  \tag{3}
$$
两端各自的原作用在花括号中抵消。剩余部分可把 $s,t$ 延拓至 $[-1,1]^\Gamma$，是自由条在第一、末一内层分别额外施加 $\beta_c s_x,\beta_c t_y$ 后的对数配分。FKG 及任意实外场的两点比较给出
$$
              0\le \partial_{s_x}\partial_{t_y} F_Y\le h_{xy}.      \tag{4}
$$
$h$ 还是半正定的。以对称的一步正转移 $T_0$ 和自由端向量 $b(s)=\exp[\beta_c\sum_{\{u,v\}\subset\Gamma:u\sim v}s_us_v/2]$ 表示自由条，则 (1) 的分子是横向向量 $\sigma_x b,\sigma_y b$ 中间插入 $T_0^{n-2}$ 的矩阵元，分母是相应的正配分。这里 $\sigma_x$ 表自旋的对角乘法。$T_0$ 是正对角矩阵夹持单点正时间键矩阵的张量积，故其整数幂半正定。[任意实外场的两点比较，定理 1.1](https://arxiv.org/html/2107.09243v3#S1)

为在 (3) 使用 (4)，需要处理 $s_x-t_x$ 在不同点可异号。有限铁磁测度的边际 $\pi_Y$ 保持 FKG 格条件。对任意顶点顺序，依次用独立均匀变量生成条件自旋，可选得整张映射 $s=s(V)$ 在每个输入坐标上都递增。这是因为在已定历史下其余自旋服从有外场的铁磁测度，下一位为正的概率随历史坐标递增。令两份样本从完全独立逐一改成共享 $V_1,\ldots,V_j$。每一步的期望增量，给定其余输入后，是对两枚独立均匀数 $v,v'$ 的以下矩形差取一半期望：
$$
 F_Y(a(v),b(v))+F_Y(a(v'),b(v'))-F_Y(a(v),b(v'))-F_Y(a(v'),b(v)).
$$
此处后续两串私有输入各自固定，$a,b$ 都随当前数递增。故每个矩形差都介于零和将 $F_Y$ 换成 $s^\top h t$ 得到的同一差之间，沿两端向量所定线段对 (4) 积分即可。把共享增量相加，对于 $s^\top h t$ 两端的期望差恰为 $\operatorname{Tr}(h A_S(Y))$，$A_S(Y)=\operatorname{Cov}_{\pi_Y}(s)$。于是
$$
                         D(Y)\le 2\operatorname{Tr}(h A_S(Y)).       \tag{5}
$$

## 用实际底膜报告控制切片协方差

从零场底膜抽取真实配置 $\sigma$。对 $0\le a\le1$ 在 $u\in U$ 独立报告 $Y_u(a)=a t_u\sigma_u+W_u(a t_u)$，其余点取零场。给定报告 $Y(a)$ 的条件分布恰为外场 $Y(a)$ 下的单底膜。共同外场的 Itô 恒等式给
$$
 D_0-E D(Y(1))
 =\int_0^1\sum_{u\in U}t_u E\{c_C(u,a)-(m_B(u,a)-m_C(u,a))^2\}\,da
 \le\sum_{u\in U}t_u g_u.                                           \tag{6}
$$
$c_C$ 是覆盖两个提升之间的**截断**两点，$m_C$ 取其共同的单点均值；其逐场上界 $g_u$ 仍由任意场两点比较给出。另一方面，$E A_S(Y(1))$ 是真实底膜的均方最优预测误差矩阵，以归一化报告 $T^{-1}Y(1)=\sigma_U+\text{独立噪声}$ 作线性预测即得
$$
 E A_S(Y(1))\preceq G_{SS}-G_{SU}(T^{-1}+G_{UU})^{-1}G_{US}.
$$
由 $h\succeq0$ 可在迹内比较，结合 (5)、(6) 得 (2)。若 $U=B$ 且 $t_u=t$，对各 $S$ 平均还得
$$
 D_0\le t\sum_{u\in B}g_u+\frac{2}{n}\operatorname{Tr}[(I_n\otimes h)G(I+tG)^{-1}].                              \tag{7}
$$
这里 $G$ 是普通有限周期膜的完整时空矩阵。两组报告在覆盖上逐提升完全相同，最优预测以单底膜的真实分布为准。[共同场的原 Itô 恒等式](film-spin-observation.md#用相同随机外场作连续的真实报告)

## 一个局部自由面对面必要条件

仅取 $U=S$ 且各点同精度 $t$。因 $G_{SS}(I+tG_{SS})^{-1}\preceq t^{-1}I$，优化正数 $t$ 得
$$
              D_0^2\le 8\Big(\sum_{u\in S}g_u\Big)\operatorname{Tr}h .       \tag{8}
$$
设原无限体积轴向磁腿 $q(r)=r^{-p}\ell(r)$，$1<p<3/2$，并在同一尺度取 $n=\lfloor t_*R\rfloor$、$\Gamma=Q_{\lfloor MR\rfloor}^{(2)}$，$t_*>0$ 固定。零场反足二点逐点有 $g_u\le Cq(n)$。以
$$
 h_n^\infty=\beta_c^2\langle\sigma_{0,1}\sigma_{0,n-1}\rangle_{\mathbb Z^2\times[1,n-1]}^{\mathrm{free}}
$$
记无限横截面开条的自由面对面轴向腿，$\operatorname{Tr}h\le|\Gamma|h_n^\infty$ 由 GKS 域单调性得到。于是对任何 $\Gamma$ 有
$$
                   D_0\le C|\Gamma|\sqrt{q(n)h_n^\infty}.           \tag{9}
$$
若同一无限自由磁化 Riesz 切向高斯，则已有 $\liminf_R D_0\ge c_{t_*}M^2\log M$。先固定充分大的 $M$，由 (8) 得 $\liminf_R n^4 q(n)\operatorname{Tr}h/|\Gamma|\ge c_{t_*}(\log M)^2$。之后令 $M$ 任意大，得到普通自由条上**一个固定位置**的必要条件
$$
                 n^4q(n)h_n^\infty\longrightarrow\infty             \tag{10}
$$
沿该切向成立。相反，若沿候选切向这个量有一个有界子列，就排除了该高斯切向。仍缺 (10) 左端在某个所需子列的尺度无关上界。仅由 GKS 与体二点得到的 $h_n^\infty\le\beta_c^2 q(n-2)$ 尚留 $n^4 q(n)^2$ 的因子。[反足两点的周期展开](film-pressure-bound.md) · [有限磁热迹的超面积下界](finite-magnetic-entropy.md)

## 一道接缝上的真实后验纯度

若只在 $S$ 施场，可另以 $K=e^{-nH_\Gamma}$ 取原真空归一的一周转移，所有配分比保持不变。以 $S_x$ 表切片的对角自旋，定义
$$
 \rho_Y=\frac{e^{Y\cdot S/2}K e^{Y\cdot S/2}}{\operatorname{Tr}(K e^{Y\cdot S})},\qquad D(Y)=-\log\operatorname{Tr}\rho_Y^2 .                         \tag{11}
$$
$\rho_Y(s,s)$ 是实际底膜的切片后验；两个提升的联合权正比于 $|\rho_Y(s,t)|^2$。这还给原连续报告在任意时刻后的加权积分。令 $Y_x(a)=a s_x+W_x(a)$，$v_s=K^{1/2}|s\rangle/\sqrt{K_{ss}}$，$R_a=E[|v_s\rangle\langle v_s|\mid Y_{\le a}]$。$R_a$ 和 $\rho_{Y(a)}$ 的非零谱相同，通过交换两矩阵因子的顺序得到。$R_a$ 是有限维 Hilbert–Schmidt 鞅，在创新 Brownian 运动下其第 $x$ 个系数为 $B_x=E[(s_x-m_B(x))|v_s\rangle\langle v_s|\mid Y_{\le a}]$。单底膜条件测度给出
$$
 \operatorname{Tr}(B_x^2)=\operatorname{Tr}(\rho_{Y(a)}^2)\{c_C(x,a)+(m_B(x,a)-m_C(x,a))^2\}.
$$
对 $\operatorname{Tr}R_a^2$ 取 Itô 漂移，且无限观测后 $R_\infty$ 是秩一纯态，故
$$
 1-E\operatorname{Tr}\rho_{Y(t)}^2
 =\int_t^\infty\sum_{x\in S}E\Big[\operatorname{Tr}(\rho_{Y(a)}^2)\{c_C(x,a)+(m_B(x,a)-m_C(x,a))^2\}\Big]da .                   \tag{12}
$$
这里双覆盖截断二点所乘的随机权重是后验纯度。若 $U$ 为一道完整接缝或全部底点，还可直接对 $V_a=\exp[-D(Y(a))/2]$ 用 Itô 公式。其随机对数微分的乘法形式为 $dV_a/V_a=(m_C-m_B)\cdot dW_a^{\rm innov}+\tfrac12\sum_{u\in U}c_C(u,a)da$。由 $D(Y)\ge0$、$c_C\ge0$，$V_a\exp[-\tfrac12\int_0^a\sum_u c_C(u,b)db]$ 是有界鞅，而同一真实记录全部钉住 $U$ 后 $V_\infty=1$。故有另一项无权路径恒等式
$$
       e^{-D_0/2}=E_B\exp\!\left[-\tfrac12\int_0^\infty\sum_{u\in U}c_C(u,a)\,da\right].                            \tag{13}
$$
路径期望取单底膜生成的全部报告。等式 (12)、(13) 都在同一个有限原膜上成立，(2) 将其中难以单独估计的覆盖误差改由普通自由条与单底膜协方差控制。
