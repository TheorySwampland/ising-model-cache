# 真实独立随机磁场的强度微分与远程副本响应

2026-11-30，作者推导。取严格的三维二点记录。在任一固定无序强度 \(t>0\)，原单层的格点热协方差之迹随 iid 外场变化，其方差有严格正下极限。这一结论无需假设原磁化高斯化。无序强度导数中由三份真实自旋承担的项也有正下界，而且能限制到相距 \(\delta_t R\) 的格点，在 \(c_t\chi_R\) 的原 Langevin 时滞上保留。小强度时还有定量的正平均迹差，以及两个分离体窗之间正的四副本协方差。前稿在 \(D_R\to0\) 假设下得到的完整外场预测给出了这些量的另一种计算。以下原强度导数中的正负项都保留。[未植入外场的预测 (3)](observation-heat.md) · [高斯化假设下的局部热浴返回面积](random-field-response.md)

记 \(Y=a\cdot\sigma\)，\(\mu Y^2=1\)，\(F_i=(Ga)_i,\ w_i=a_i/F_i,\ X_i=\sqrt{w_i}\sigma_i,\ p_i=\sqrt{a_iF_i}\)，限于 \(a_i>0\) 的 \(n\) 个格点。令 \(K=\mu XX^\mathsf T\)，\(Kp=p,\ |p|=1,\ \|K\|=1\)。严格记录提供 \(B=\sup_R\operatorname{Tr}K^2<\infty\)、按递减特征值排列的 Hilbert–Schmidt 谱尾一致趋零，以及 \(w_*=\max_iw_i\le C/\chi_R\)。记 \(L(z)=\log\mu e^{z\cdot X}\)，\(m(z)=\nabla L(z)\)，\(H(z)=\nabla^2L(z)\)，\(\mathcal T(z)=\nabla^3L(z)\)。任意真实外场有 \(0\le H_{ij}\le K_{ij}\)，\(0\preceq H\preceq I\)，故中心化单位方向读数一致具有次高斯矩。下文的高斯 \(g\) 始终独立于原自旋，\(z=\sqrt t\,g\)，实际场为 \(h_i=\sqrt{tw_i}\,g_i\)；\(\mathbb E_g\) 取其原 iid 概率。[严格记录的校准与平方泡界](vertical-response.md) · [谱尾紧性](layer-refresh.md) · [任意实场的物理协方差界](https://arxiv.org/abs/2107.09243)

## 无序强度的精确导数

设 \(Q(t)=\mathbb E_g|m|^2,\ V(t)=\mathbb E_g[p^\mathsf THp]\)，\(C_t=K(I+tK)^{-1}\)。硬自旋给 \(|X|^2=\operatorname{Tr}K\)，因而 \(\Delta L=\operatorname{Tr}K-|m|^2\)。沿标准布朗外场求生成元，得到
\[
 \begin{aligned}
 Q'&=\mathbb E_g\operatorname{Tr}H^2-2\,\mathbb E_g(m^\mathsf THm),\\
 V'&=-\mathbb E_g|Hp|^2-\mathbb E_g[m\cdot\mathcal T(p,p,\cdot)],\\
 -2t V'&=\operatorname{Cov}_g\big(|m|^2,(p\cdot g)^2-1\big).
 \end{aligned}                                                        \tag{1}
\]
例如 \(\Delta m/2=-Hm\) 且 \(\Delta H/2=-H^2-\mathcal T[m]\)。最后一式对 \(g\) 沿 \(p\) 作两次分部积分。压力的无序平均也满足 \(\partial_t\mathbb E_g[L(\sqrt t\,g)-t\operatorname{Tr}K/2]=-Q/2\)。

在同一份 \(h\) 中独立抽取真实自旋副本，\(R_{ab}=X^a\cdot X^b\)。第一式可以直接测为
\[
 Q'=\mathbb E_g\langle R_{12}^2-4R_{12}R_{13}+3R_{12}R_{34}\rangle_h ,
 \qquad
 \mathbb E_g m^\mathsf THm
      =\mathbb E_g\langle R_{12}R_{13}-R_{12}R_{34}\rangle_h\ge0.       \tag{2}
\]
两式只需展开热协方差，并按副本独立性取条件均值。前三份副本的乘积同第四份副本的扣除有固定符号；前两项 \(\mathbb E_g\operatorname{Tr}H^2,\ 2\mathbb E_g m^\mathsf THm\) 在 \(Q'\) 中相减。

另有精确的 Kalman 比较。将均值预测误差展开平方并用 \(\mathbb E_g[m g^\mathsf T]=\sqrt t\,\mathbb E_g H\)，再代入逐样本的 \(\operatorname{Tr}(K-H)=|m|^2\)，得
\[
 \mathbb E_g|m-\sqrt t\, C_tg|^2+
       \operatorname{Tr}\big[(I+2t C_t)(\mathbb E_g H-C_t)\big]
          =t^2\operatorname{Tr}(K C_t^2)\ge \frac{t^2}{(1+t)^2}.       \tag{3}
\]
第一项非负，第二项可直接由分方向的磁化率测量。与高斯预测相容时，无界秩的迹必须承担右边；已有返回面积计算给出这种情形下的空间分布。

原主磁化方差的首个真实超额曲率也可精确识别。记 \(U_{ij}=-\kappa_\mu(Y,Y,X_i,X_j)\)，则
\[
  V(0)=1,\qquad V'(0)=-1,\qquad
  V''(0)-\left.\frac{d^2}{dt^2}\frac1{1+t}\right|_{0}
       =\operatorname{Tr}(KU),\qquad
  \max\{D_R,\,2\sum_i a_i^2\}\le \operatorname{Tr}(KU)
                    \le\sqrt{2B D_R}.                                  \tag{4}
\]
在零场 \(m,\mathcal T\) 均为零，\(\Delta H/2=-K^2\)。对 (1) 的第二式再取热生成元，第一项给 \(2p^\mathsf TK^3p=2\)，第二项给 \(\operatorname{Tr}(KU)\)。零场矩阵 \(U\succeq0\) 逐项非负，\(U_{ii}=2p_i^2,\ p^\mathsf TUp=D_R,\ \operatorname{Tr}U^2\le2D_R\)。用 \(K\succeq pp^\mathsf T\) 得第一个下界，只计迹中的格点对角得第二个下界。这里是先对固定探针取零强度导数。[原四点矩阵及重复根式 (1)](localization-bracket.md)

## 小而固定的正强度

存在只依赖谱界的 \(t_0>0\)，使 \(0<t\le t_0\) 时
\[
 \begin{aligned}
 \mathbb E_g\operatorname{Tr}(H-C_t)&=t^2\operatorname{Tr}K^3+O_B(t^3)
                                      \ \ge\ t^2/2,\\
 \operatorname{Var}_g(\operatorname{Tr}H)&\ge c t^2,\qquad
     \mathbb E_g(m^\mathsf THm)\ge c t .
 \end{aligned}                                                         \tag{5}
\]
先证方差界。Gaussian Poincaré 与 \(m\) 的奇性给 \(Q(t)\le tB\)。由中心化次高斯性和 Cauchy–Schwarz，\(\|\mathcal T(p,p,\cdot)\|\le C\)。故 \(|V'(t)|\le1+C\sqrt{tB}\)，从而 \(\mathbb E_g|Hp|^2\ge V(t)^2=1-O_B(t)\)（此处的下界意为至少 \(1-C_B t\)）。代回 (1)，取 \(t_0\) 足够小，得到 \(-2t V'\ge t\)。由于 \(\operatorname{Var}((p\cdot g)^2-1)=2\)，Cauchy 给第二行第一个结论。另由
\[
      \operatorname{Var}_g |m|^2
         \le4t\,\mathbb E_g|Hm|^2\le4t\,\mathbb E_g m^\mathsf THm       \tag{6}
\]
即得第三个结论。

同一导数给出实际外场均值的纯三次读数。对实对称的 \(A_0\)，令 \(J_{p,A_0}=(p\cdot g)(g^\mathsf T A_0g-\operatorname{Tr}A_0)-2p^\mathsf T A_0g\)，其方差为 \(2\operatorname{Tr}A_0^2+4|A_0p|^2\)。三次高斯分部积分给
\[
 \mathbb E_g[(p\cdot m)J_{p,I}]=2t^{3/2}V'(t),\qquad
 -\lim_{t\downarrow0}t^{-3/2}\mathbb E_g[(p\cdot m)J_{p,K}]
                      =\operatorname{Tr}(KU).
\]
在 (5) 的固定强度，第一项至多为 \(-t^{3/2}\)。由于三次读数正交于任何线性预测，原磁化均值距最优线性无序预测的均方误差至少为 \(t^3/[2(n+2)]\)。这里 \(J_{p,I}\) 有方差 \(2(n+2)\)。具有有界方差的 \(J_{p,K}\) 在零强度读到的系数则受 (4) 上盖。

给出均值展开的体积一致误差。记白噪声上的似然和向量加权密度为
\[
 A=\mu:e^{\sqrt t g\cdot X}:,\qquad
 N=\mu[X:e^{\sqrt t g\cdot X}:],\qquad m=N/A ,
\]
其中冒号表示扣除 \(t|X|^2/2\) 的指数。在每个预定有限 \(q\) 阶的高斯 \(L^q\) 中，当 \(t\) 足够小时，一致有
\[
 A=1+\tfrac t2(g^\mathsf T K g-\operatorname{Tr}K)+O_{B,q}(t^2),
 \quad
 N=\sqrt t Kg+t^{3/2}N_3(g)+O_{B,q}(t^{5/2}).
\]
\(N_3\) 位于三次 Hermite 空间。事实上次数 \(k\) 系数在强度 \(t\) 的平方范数分别为 \(t^k\,\mu^{\otimes2}(I^k)/k!\) 与 \(t^k\,\mu^{\otimes2}(I^{k+1})/k!\)，\(I=X\cdot X'\)。正源 Wick 矩比较使 \(\mu^{\otimes2}e^{vI}\) 在固定 \(v<1\) 上一致有界。各阶高斯超可积性再付 \((q-1)^{k/2}\)，取小的固定 \(t_0(q)\) 后余项为几何尾。向量情形逐分量应用后在平方和上用 Minkowski。[原副本指数矩 (2)](vertical-response.md)

负似然矩同样一致可控。在白噪声布朗时间 \(s\) 下，\(\log A_t=\int_0^t m_s\cdot dB_s-\frac12\int_0^t|m_s|^2ds\)。范数 \(|m(\sqrt s\,g)|\) 是 \(\sqrt s\)-Lipschitz 且二阶矩至多 \(sB\)，故 \(\mathbb E_g e^{c|m|^2/s}\le C_B\)。Jensen 给 \(\mathbb E\exp[c\int_0^t |m_s|^2ds/t^2]\le C_B\)。对指数局部鞅用 Cauchy，即得 \(\mathbb E A_t^{-q}\le C_{q,B}\) 于充分小的 \(t\)。于是展开 \(N/A\) 得
\[
  m=\sqrt t Kg+t^{3/2}
    \left[N_3(g)-\tfrac12 Kg(g^\mathsf T K g-\operatorname{Tr}K)\right]
                 +O_{B,q}(t^{5/2}).
\]
三次 Hermite 项正交于 \(Kg\)，而
\(\mathbb E[|Kg|^2(g^\mathsf T K g-\operatorname{Tr}K)]=2\operatorname{Tr}K^3\)。因此 \(Q(t)=t\operatorname{Tr}K^2-2t^2\operatorname{Tr}K^3+O_B(t^3)\)，由硬自旋迹给 (5) 第一式。

对纵向标量本身，(4) 的正超额可以在一段显式的非零强度看到。令 \(N_j=\mu[Y^j:e^{\sqrt t g\cdot X}:]\)。在 \(V(t)=\mathbb E_g[N_2/A-(N_1/A)^2]\) 中使同一展开保留至 \(t^2\)，余项为 \(O_B(t^3)\)。具体地 \(j=0,2\) 的密度只含偶次，可截至四次；\(N_1\) 只含奇次，截至三次。系数的平方范数此时多因子 \(Y^j(Y')^j\)，用原磁化一致矩及稍大强度的重叠指数矩即可作相同尾估计。对各项用上述负似然矩。系数由固定模型上的 (4) 识别，故
\[
 V(t)-(1+t)^{-1}
    =\tfrac12t^2\operatorname{Tr}(KU)+O_B(t^3)
    \ \ge\ c t^2\sum_i a_i^2
       \qquad(0<t\le c_B\textstyle\sum_i a_i^2).
\]
这个与 \(D_R\) 无关的正标量差只保证在趋零强度窗内。它与 (5) 在固定强度测量的迹差使用不同的空间权重。

这还给真正分离的四副本读数。取两块相距 \(cR\) 的定比例正平台，令 \(D_1,D_2\) 为它们的坐标投影。在同一 iid 场的两份独立自旋上测一区重叠，再用另外两份测另一区。先条件于外场取均值，得到 \(m^\mathsf T D_jm\)。上述 \(L^4\) 展开给
\[
 \operatorname{Cov}_g(m^\mathsf T D_1m,m^\mathsf T D_2m)
       =2t^2\|D_1 K^2D_2\|_{\rm HS}^2+O_B(t^3)\ge c_\varphi t^2.      \tag{7}
\]
最后需减小固定 \(t_0\)。在两个平台及一个辅助正平台上，\(w_i\asymp1/\chi_R\)，原严格记录的跨窗 \(G(i,j)\ge c_\varphi\chi_R/R^3\)。因此 \(K_{ij}\ge c_\varphi R^{-3}\)，借辅助平台求和给 \((K^2)_{ij}\ge c'_\varphi R^{-3}\)，对两个窗的 \(R^6\) 量级点对求平方即得。该信号独立于原四点下界，测量的是共享外场、热抽样各自独立的四份自旋。

## 每个固定正强度的实际涨落

在上述严格记录的整列上，任意给定 \(t>0\) 均有
\[
 \liminf_R\operatorname{Var}_g |m(\sqrt t\,g)|^2>0,\qquad
 \liminf_R\mathbb E_g(m^\mathsf THm)>0 .                              \tag{8}
\]
正数可依赖 \(t\) 和严格记录的谱尾控制。这里无需 \(D_R\to0\)。证明使用谱尾紧性，单有 \(B<\infty\) 的界不代替这一步。

在 \(K\) 的递减特征坐标中取首方向 \(p\)，把各阵列的 \(g\) 放在同一可数列独立高斯上，向量则用零补齐于 \(\ell^2\)。对任何固定强度，密度 \(A\) 在 \(L^1\)、\(N\) 在 \(L^1(\ell^2)\) 相对紧。给出推导。以 \(P=P_k\) 投影至前 \(k\) 个特征坐标。小强度时，截去高输入坐标就是对 \(Pg\) 作条件期望。向量密度的该误差平方和及高输出坐标误差平方和分别为
\[
 \mu^{\otimes2}\!\left[I(e^{tI}-e^{tI_P})\right],\qquad
 \mu^{\otimes2}\!\left[(I-I_P)e^{tI}\right],\qquad I_P=PX\cdot PX'.
\]
标量输入误差用第一式且去掉前因子 \(I\)。\(\mu^{\otimes2}(I-I_P)^2=\sum_{j>k}\lambda_j(K)^2\)。原双副本指数矩与投影版指数矩一致有界于固定小强度，后者也可用逐阶张量正交投影证明。故上述误差在先取 \(R\) 上极限再取 \(k\to\infty\) 时趋零。

任意强度的输入和输出截断可沿用似然的 OU 解析延拓。具体地，任选更大强度 \(T\)，\(A_T,N_T\) 的 \(L^{1+\epsilon_T}\) 范数一致有界。标量情形是原强观测估计；向量情形写 \(N_T=A_Tm_T\)，在植入律用同稿的 \(|m_T|\) 尾界与 Hölder。对 \(t=T e^{-2s}\)，两种加权密度均等于在强度 \(T\) 的密度上施加标准白噪声 OU 半群 \(\mathsf S_s\)。输入条件期望及输出坐标投影与它交换。对向量用任意逐点范数至多一的对偶测试取内积。半群在 \(L^{1+\epsilon}(\ell^2)\) 上也有维数一致的全纯扇形界。可将向量函数 \(F(g)\) 等距到常数倍的标量函数 \(\xi\cdot F(g)\)，用另一组独立标准高斯 \(\xi\)，再对 \(g\) 使用标量界并对 \(\xi\) 积分。于是弱强度的截断误差趋零由全纯紧性传给任意固定强度。具体对任一 \(k_R\to\infty\) 先以该投影及最优对偶测试构造标量全纯函数，弱强度实区间使其极限恒零，再回到固定 \(t\)；对角选择即得所述 \(k\) 尾的二重极限。[均值和似然矩、OU 延拓 (1)–(3)](strong-observation.md)

在固定的 \(k\) 个输入及输出上，从稍大强度施加一个正时间 OU 平滑，所得族在 \(L^1\) 相对紧。其 Mehler 高斯核及一阶导数在有界输入集上的对偶 \(L^{(1+\epsilon)/\epsilon}\) 范数有界，给局部等度连续，统一 \(L^{1+\epsilon}\) 支付外部尾。由截断即得完整 \(A,N\) 的紧性。对任何固定 \(t\)，前述指数局部鞅证明仍给 \(\mathbb E_g A_t^{-\epsilon'_t}\le C_{t,B}\)，只需将 \(\epsilon'_t>0\) 取小。因此沿进一步子列 \(m=N/A\) 依概率强收敛于 \(\ell^2\)，由 \(|m|\) 的一致高斯浓缩而在各固定有限阶取矩收敛。

这个极限不能为零。植入布朗观测下，记 \(V^*=\operatorname{Var}(Y\mid O_t)\)。真实滤波等距给 \(\partial_t\mathbb E_{\rm pl}V^*=-\mathbb E_{\rm pl}|Hp|^2\ge-\mathbb E_{\rm pl} V^*\)，故 \(\mathbb E_{\rm pl}V^*\ge e^{-t}\)。由 \(0\le V^*\le1\) 和植入密度的 \(1+\epsilon_t\) 阶矩，白噪声下的 \(V(t)\) 亦有严格正的统一下界。Gaussian 分部积分随后给 \(\mathbb E_g(p\cdot m)^2\ge t V(t)^2>c_{t,B}\)。[原单层滤波等距](localization-bracket.md)

若 (8) 第一式失效，就能沿进一步子列使极限向量的范数几乎处处等于一常数 \(a\)。有限阵列的 \(g\mapsto m(\sqrt t\,g)\) 是凸函数 \(L(\sqrt t\,g)/\sqrt t\) 的梯度，且统一 \(\sqrt t\)-Lipschitz。对典型 \(g\)，极限向量在全部 Cameron–Martin 平移上仍是这种梯度，并有常模 \(a\)。具体地，高斯平移的绝对连续性与原概率收敛使一个共同子列在每个有限有理平移处几乎必然收敛。Lipschitz 性将平移映射连续延至 \(\ell^2\)。将有限阵列梯度沿线段积分并通过上述稠密集，可以取极限得到势 \(f_g(h)\)，满足
\[
  0\le f_g(b)-f_g(a')-\langle m_g(a'),b-a'\rangle
                          \le \sqrt t\,|b-a'|^2/2 .
\]
因此 \(f_g\) 凸且有 Lipschitz 梯度 \(m_g\)。

在 Hilbert 空间上，具有 Lipschitz 梯度且梯度常模的凸函数是仿射的。事实上，从 \(x\) 沿负梯度流走时长 \(s\)，函数值下降 \(a^2s\)，路长为 \(as\)。全局 \(a\)-Lipschitz 界迫使位移等于路长且沿直线，终点为 \(x-s\nabla f_g(x)\)。在任意 \(y\) 用凸支撑超平面，于该终点测试后令 \(s\to\infty\)，得 \(\langle\nabla f_g(y),\nabla f_g(x)\rangle\ge a^2\)。等模给两个梯度相等。因此极限向量在所有有限坐标平移下不变，只能是高斯尾可测的确定向量。奇性再使它等于零，与正的纵向二阶矩矛盾。这证明 (8) 第一式，第二式跟随 (6)。

## 时间和空间分开的三副本项

给定同一 iid 场 \(h\)，冻结两份独立的真实原自旋 \(X^2,X^3\)，运行第三份该场的原平稳格点 Langevin 扩散。设 \(s>1\) 为其固定站点行系数，\(\widetilde C_i(z)=\sqrt{w_i}\,z_i/s\)，写
\[
  \Gamma_{ij}^h(v)=\operatorname{Cov}_{\rho_h}
                             (\widetilde C_i(z_0),\widetilde C_j(z_v)).
\]
两份冻结自旋分别按完整系数作为第一个与第二个时刻的磁源。条件于 \(h\) 再平均这两份自旋，跨时协方差恰为 \(m^\mathsf T\Gamma^h(v)m\)。其两端作用在同一单层的实际扩散。对这个场的一切有限盒都有
\[
 0\le m^\mathsf T[\Gamma^h(0)-\Gamma^h(v)]m
       \le v s^{-2}\sum_i w_i m_i^2,\qquad
 0\le\Gamma_{ij}^h(v)\le H_{ij}+\delta_{ij}w_i/s^2 .                  \tag{9}
\]
第一式是线性读数的谱界和常梯度 Dirichlet 能量。第二式来自共噪声传播的非负 Jacobian，其期望给时滞协方差的负导数，长时极限为零。零时值用给定自旋的独立站点高斯读数得到。[真实局域传播及协方差表示](langevin-response.md)

对每个固定 \(t>0\)，存在 \(b_t,\delta_t,\eta_t>0\)，使严格记录上
\[
 \liminf_R\inf_{0\le v\le b_t\chi_R}
  \mathbb E_g\sum_{|i-j|_\infty\ge\delta_t R}
             m_i m_j\,\Gamma_{ij}^h(v)\ \ge\ \eta_t .                 \tag{10}
\]
事实上 (8) 给出完整零时项下界，辅助独立高斯只增加非负量。由 \(Q(t)\le tB,\ w_*\le C/\chi_R\)，(9) 对该时窗的误差可取任意小的固定量。在半径 \(l\) 的近对角，即使对每项取绝对值，(9)、\(0\le H_{ij}\le K_{ij}\) 和对称矩阵的行和上界仍给总费用至多 \(C tB(\chi_l+1)/\chi_R\)。严格记录的内半径包络指数 \(p'<3/2\) 给 \(\chi_{\delta R}/\chi_R\le C\delta^{3-p'}\)，取小 \(\delta_t\) 即得 (10)。有符号的远对求和保留了负的参与项。每个固定 \(R\) 的动力学可先在充分大自由盒中采用各自平衡协方差，再耗尽盒。真实外场和磁源的支撑有限，固定时刻的局部扩散由同一噪声的局域极限给出。

若再有 \(D_R\to0\)，原有完整阵列定理使 \(\mathbb E_g m^\mathsf THm=t\operatorname{Tr}C_t^3+o(1)\)。这个数至少为 \(t/(1+t)^3+o(1)\)，与 (10) 相容。式 (2) 中的两份热协方差平方和与三副本项必须以原符号合并。逐键温差加权的同键面积已被 \(C\chi_R/R^3\) 上盖，而 (10) 在相距宏观距离的两个站点上仍有常数量级。当前的正信号在共同无序的多副本补偿中，单层纵向响应相对 \(1/(1+t)\) 的尺度一致偏离仍待证明。[单键热预算 (2)](thermal-control.md) · [原外场纵向标准](observation-heat.md)

另有一个只用宏观磁化的强度判据。记 \(q_p(t)=\mathbb E_g(p\cdot m)^2\)，则逐尺度精确有
\[
 q_p'(t)=\mathbb E_g|Hp|^2-
                  2\mathbb E_g[(p\cdot m)(p^\mathsf THm)] .
\]
若在严格记录上 \(D_R\to0\)，在每个指定的 \(t>0\)，将一致高阶矩下的完整外场比较代入右侧得
\[
 q_p'(t)-\frac{1-t}{(1+t)^3}\longrightarrow0,\qquad
 V'(t)+\frac1{(1+t)^2}\longrightarrow0 .
\]
第二式用 (1) 的纯白噪声平方读数求导，免去对极限交换导数。因此在任一固定 \(t>1\) 上，若能由真实独立场证明纵向无序磁化平方仍有非负斜率至 \(o(1)\)，便足以排除这串尺度的高斯化。一般点态的 \(m^\mathsf THm\ge0\) 没有决定该纵向导数的符号。
