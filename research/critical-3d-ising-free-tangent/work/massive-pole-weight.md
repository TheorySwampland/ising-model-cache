# 单粒子留数、不可约磁腿与温度微分

在三维零场最近邻原 Ising 无限自由态取 $0<\beta<\beta_c$。记 $v=\chi(\beta)$、$m=1/\xi_{\exp}(\beta)$，其中 $\xi_{\exp}$ 取格轴方向。对 $H_n=\sum_{u\in\mathbb Z^2}G_\beta(u,n)$，令 $A=\lim_{n\to\infty}e^{mn}H_n$。以下将这枚单粒子留数与真实温度的双电流分离比直接相连。只在每个固定温度先令距离趋于无穷。

## 长通路在一层占据多少点

固定 $\beta$，Campanino–Ioffe–Velenik 的 Ornstein–Zernike 渐近及严格正曲率给 $0<A<\infty$。具体地，设 $\tau_\beta$ 是指数关联率范数，$\Psi_\beta(e_3)$ 是按欧氏距离的轴向 OZ 振幅，$Q_\beta$ 是 $u\mapsto\tau_\beta(u,1)$ 在 $0\in\mathbb R^2$ 处的 Hessian；则 $A=2\pi\Psi_\beta(e_3)/\sqrt{\det Q_\beta}$。取 $u/\sqrt n$ 的高斯黎曼和即可。固定的小方向锥内用曲率的二次下界控制尾部，锥外用严格正的线性指数差。正转移表示 $H_n=\int e^{-|n|E}\,d\rho(E)$ 于是给 $\inf\operatorname{supp}\rho=m$、$\rho(\{m\})=A$。[原论文定理 A、B](https://arxiv.org/html/math/0111274) · [磁转移的谱归一](massive-momentum-window.md)

按 $G_\beta(x)/H_N$ 选第 $N$ 层的端点 $x$，抽取一份 $0,x$ 有源电流和一份无源电流。设 $C$ 是并图中连接两端的分量，$M_j=|C\cap\{y_3=j\}|$。换源给该分量经过 $y$ 的概率为 $G_\beta(y)G_\beta(x-y)/G_\beta(x)$，故

$$
 \mathbb E M_j=\frac{H_jH_{N-j}}{H_N}
    \longrightarrow A\qquad(j,N-j\to\infty).                       \tag{1}
$$

特别地 $A\ge1$，因为每条最近邻连接均经过中间层。另有 $A\le v\tanh(m/2)$，因为极点在 $v$ 中贡献 $A\coth(m/2)$。

不可约通路也给出 $A$ 的正比值。沿 CIV 的方向 $t=me_3$，记 $r(z)$ 为其 Ruelle 算子在额外法向倾斜 $ze_3$ 时的主特征值，$r(0)=1$。$u_\beta=(\log r)'(0)>0$ 是 Perron 平稳态中一枚内部不可约段的平均法向前进高度。用原文 (3.11)–(3.16) 的端段 $\mu,\eta$、位移 $V$、正权 $q_\beta$、边界函数 $g_{\mu,\eta}^t$ 及主谱投影 $P_\eta$，设

$$
 B_\beta=\sum_{\mu,\eta}q_\beta(\mu)q_\beta(\eta)
     e^{t\cdot(V(\mu)+V(\eta))}
              (P_\eta g_{\mu,\eta}^t)(\underline\emptyset).
 \qquad A_\beta=\frac{B_\beta}{u_\beta}.                           \tag{2}
$$

为见此，给原两点加正权 $\exp((m+z)x_3)$，$z\uparrow0$。在 (3.11) 的前向锥内求和，指数小余项在 $z=0$ 有界。锥外的原两点有严格指数差。对不可约段和，法向中心漂移在锥的严格内部，端段有指数矩，偏离该锥的段和由指数倾斜的大偏差界求和。于是奇部与原文 (3.15) 的算子几何级数相同。主谱投影项乘 $(-z)$ 后收敛至 (2) 的右侧，其余谱有隙且端段和可积。直接将同一正权用于 $H_n$，极点系数为 $A_\beta$。内部高度的解释由正主特征函数的 Doob 归一后对 $r$ 微分得出。这里使用带历史的 Ising 不可约线；即使端投影和与平均步高分别依赖所选锥分解，(2) 的比值由 (1) 固定。[原随机线与端谱投影，(3.11)–(3.23)](https://arxiv.org/html/math/0111274#S3) · [Ising 单粒子质量壳](https://arxiv.org/html/math/0304348#S5)

## 在真实温度比较正指数源

对 $0\le t<m_\beta$ 置 $K_\beta(t)=\sum_x e^{t x_3}G_\beta(x)$、$c(t)=4+2\cosh t$。独立取 $X,Y$，其律为 $e^{t x_3}G_\beta(x)/K_\beta(t)$，近邻步 $e$ 的权为 $e^{t e_3\cdot e}/c(t)$。按两对源 $(-X,0)$ 和 $(e,e+Y)$ 抽两份整数电流，$S$ 表示两根在完整并图内分离，写 $b_\beta(t)=\Pr_{\beta,t}(S)$。真实换源及热微分给

$$
 -\partial_\beta[K_\beta(t)^{-1}]=c(t)b_\beta(t),\qquad
 \lim_{t\uparrow m_\beta}\frac{K_\beta(t)^{-1}}{m_\beta-t}
                         =A_\beta^{-1}.                             \tag{3}
$$

第一式可从有限盒的正热微分按端点求和；在所用亚临界紧温区，正权乘积由稍低于质量阈值的收敛级数支配。第二式由 $e^{mn}H_n\to A$ 的 Abel 极限得到。两根磁腿的外端向相反法向倾斜，普通融合分离率为 $b_\beta(0)=v'/(6v^2)>0$。[原双电流的热微分](massive-kinetic-clock.md)

质量 $m_\beta$ 单调且在每个紧亚临界温区 Lipschitz。为证取 $\beta_2>\beta_1$ 与 $t<m_2=m_{\beta_2}$。在两温度间积 (3) 并令 $t\uparrow m_2$ 得 $K_{\beta_1}(m_2)^{-1}\le c(m_2)(\beta_2-\beta_1)$。当 $m_1>m_2$，正谱给 $H_n(\beta_1)\le H_0(\beta_1)e^{-m_1|n|}$，故 $K_{\beta_1}(m_2)\le C H_0(\beta_1)/(m_1-m_2)$，所用常数在每个紧温区有界。当两质量相等时 Lipschitz 估计直接成立。

在 $m_\beta$ 可微的温度，定义极点处的分离率

$$
 b^\circ_\beta=\lim_{h\downarrow0}\frac1h
     \lim_{t\uparrow m_{\beta+h}}
          \int_\beta^{\beta+h} b_\alpha(t)\,d\alpha
        =\frac{-m'_\beta}{c(m_\beta)A_\beta}\in[0,1].              \tag{4}
$$

内极限由 (3) 的温度积分精确给出 $K_\beta(m_{\beta+h})^{-1}/c(m_{\beta+h})$，两端质量相等时取零。再用 (3) 的第二式得到 (4)。式中取实际分离概率的温度平均，避开关于等温度无限磁腿的可微性或条件测度唯一性的要求。

## 两份单粒子权重的收支

写 $\lambda_\beta=2(\cosh m_\beta-1)$，$s_\beta=\int2\sinh E\,d\rho(E)$ 为原一步振子强度，近临界一致夹在两个正常数间。极点在振子强度及易感率中的份额分别为

$$
 Z_\beta=\frac{2\sinh(m_\beta)A_\beta}{s_\beta},\qquad
 Y_\beta=\frac{s_\beta Z_\beta}{v\lambda_\beta}
         =\frac{A_\beta\coth(m_\beta/2)}v .
$$

两者都在 $(0,1]$。由 (4) 及 $m_{\beta_c-}=0$，

$$
 \lambda_\beta=\int_\beta^{\beta_c}
          c(m_\alpha)s_\alpha Z_\alpha b^\circ_\alpha\,d\alpha,
 \qquad
 -\frac{d\log\lambda_\beta}{d\log v}
    =\frac{c(m_\beta)}6\,Y_\beta\frac{b^\circ_\beta}{b_\beta(0)}
    \quad\text{a.e.}                                               \tag{5}
$$

第一式在每个紧温区先用绝对连续性积分，再趋于 $\beta_c$。第二式用零倾斜的真温度作时间改变。对 $\pi$ 与 $\mu$ 的移动窗，$\lambda_\beta=o(s_\beta/v)$ 在 $p_*>1$ 时成立，故 $Z_\beta$ 始终计入振子低能侧。[原谱与动量窗](massive-momentum-window.md)

设临界慢幂为 $p_*$，取 $1<q<p_*\le3/2$，$a_q=(2-q)/(3-q)$、$d_q=(3-2q)/(3-q)$。沿用原两点与同温泡图已有估计：

$$
 v^{-1-a_q}\lesssim_q\lambda_\beta
       \lesssim_q v^{-2/(3-q)}(\log v)^C,\qquad
 \frac1{6v}\le\beta_c-\beta\lesssim_q v^{-q/(3-q)},\qquad
 b_\beta(0)\gtrsim_q v^{-d_q}.                                    \tag{6}
$$

第一式的左端用锐长度内的点态下界给 $\xi_{\exp}\lesssim_q v^{(1+a_q)/2}$。右端在 $K\xi_{\exp}\log(2+\xi_{\exp})$ 切分临界幂上盖与亚临界指数衰减。最后一式用 $\chi'\gtrsim v^2/\sum_xG_\beta(x)^2$ 和 $\sum_xG_\beta(x)^2\lesssim_q v^{d_q}$。[近临界长度、温度和泡图的推导](ym-propagator.md#温度带的两个边缘)

积分 (5) 的第二式，(6) 迫使其右侧在每个大截止前的 $d\log v$ 平均至少为 $2/(3-p_*)-o(1)$。采用[洛伦兹单元的条件定理](../../critical-3d-ising-lorentzian/work/strict-record-volume-bound.md)时，全高斯反设下 $p_*\ge6/5$，所以需要至少 $10/9-o(1)$。其中 $Y_\beta\le1$，且 $c(m_\beta)/6\to1$。若能对带标记与无标记两种分离率的比值给出对数平均上界 $10/9-\epsilon$，或把乘 $Y_\beta$ 的平均控制到该阈值以下，即足以推进到非高斯子列。若能独立证明 $Y_\beta b^\circ_\beta\lesssim v^{-\delta}$，则 (5)–(6) 迫使 $\delta\le(3-2p_*)/(3-p_*)$；任何固定正幂的这类上界都排除端点 $p_*=3/2$。

## 每次质量减半中的实际留数

从 $v$ 开始，取首个 $v_1>v$ 使 $\lambda(v_1)=\lambda(v)/2$。式 (5) 的第一式保证在这个区间的某个可微温度 $w\in[v,v_1]$ 有

$$
 Z(w)b^\circ(w)\gtrsim
     \frac{\lambda(v)}{\beta_c-\beta(v)}
        \gtrsim_q v^{-(5-3q)/(3-q)}.                               \tag{7}
$$

这里和下文把易感率参数 $w$ 代入所有实际温度观测。即使最低 OZ 态的两个端权随温度恶化，该乘积在每个质量减半区间都要达到这个下界。

在端点 $p_*=3/2$，(6) 夹出 $\lambda(v)=v^{-4/3+o(1)}$、$\beta_c-\beta(v)=v^{-1+o(1)}$，因而 $v_1=v^{1+o(1)}$。由 $Y\le1$ 又有 $Z(w)\le w^{-1/3+o(1)}$。在同一个由 (7) 选出的温度遂有

$$
 w=v^{1+o(1)},\quad Z(w)=w^{-1/3+o(1)},\quad
 Y(w)\ge w^{-o(1)},\quad b^\circ(w)\ge w^{-o(1)},\quad
 \frac{B(w)}{u(w)}=A(w)=w^{1/3+o(1)} .                            \tag{8}
$$

这里可直接用已夹出的全尺度指数代入 (7) 的第一项，故不必为每个 $q$ 独立选温度。由 (1)，最后一项是长磁源分量在中间切片的实际平均占点数。在该分支，移动动量窗的总质量为 $w^{-1/4+o(1)}$，而最低极点振子份额处处至多 $w^{-1/3+o(1)}$；即使在 (8) 的温度，它本身也只占该动量读数的一小部分。[移动窗的双侧幂界](massive-momentum-window.md#原格在窗内实际保留的谱质量)

三维尚缺对 $b^\circ/b(0)$ 或 $Y b^\circ$ 的原模型上界。二维近临界 OZ 在关联长度尺度利用 RSW 建立统一再生；三维固定温度的锥更新给 (2)，其混合长度与端权不具备该二维结论的统一控制。(5) 与 (8) 保留了原磁腿的分离事件，使剩余估计可以直接检验两个向外倾斜的端点如何改变相邻根的避交概率。[二维近临界定理及其 RSW 输入](https://arxiv.org/html/2510.13648#S1)

## 比较中单个相遇标记的精确抵消

在同一 $(\beta,t)$ 的倾斜试验中，分别给两份源电流各加一份独立真空电流，记所得独立根簇为 $C_-,C_+$，根分别在 $0,e$。由 (1) 的单点换源，对尚未选择的源端求和并平移，得到

$$
 \Pr(y\in C_-\mid e)=e^{-t y_3}G_\beta(y),\qquad
 \Pr(y\in C_+\mid e)=e^{t(y_3-e\cdot e_3)}G_\beta(y-e).
$$

于是每个位置和标记键的共同访问强度都精确满足

$$
 c(t)\Pr(e=e',\,y\in C_-\cap C_+)
                         =G_\beta(y)G_\beta(y-e').                  \tag{9}
$$

右侧与倾斜参数无关。令 $J=|C_-\cap C_+|$、$M_\beta=\sum_{e,y}G_\beta(y)G_\beta(y-e)$。按 $J$ 加权，再在交集中均匀标一点。此时 $(e,y)$ 的律恰为 (9) 右侧除以 $M_\beta$。固定这个标记后，对每根的两份电流再次换源，保留它们的并图。新的四份独立有源电流可取为两条 $0,y$ 和 $e,y$ 的固定端磁腿，加上两条从 $y$ 出发、相对 $y$ 的外端各按 $e^{\mp t x_3}G_\beta(x)/K_\beta(t)$ 取样的续腿。因两条原根腿的并图都含 $y$，仍可从这四份流按原配对读取 $J$。这把所有关于倾斜的变化放在标记以后的两条续腿中。

记 $U_\beta(t)$ 为上述标记律下 $1/J$ 的平均，$d_\beta(t)=\Pr(J>0)-\Pr_{\beta,t}(S^c)\ge0$。非负性使用随机电流部分单调性；它比较概率。由 $\Pr(J>0)=M_\beta U_\beta(t)/c(t)$ 得

$$
 c(t)b_\beta(t)-6b_\beta(0)
  = c(t)-6-M_\beta[U_\beta(t)-U_\beta(0)]
                 +c(t)d_\beta(t)-6d_\beta(0).                      \tag{10}
$$

对 (10) 可作 (4) 的温度平均。每个固定亚临界温度，式中零倾斜各项及 $M_\beta$ 可由绝对可和或亚临界耗尽连续传递；也可只对两个未知差的组合作极限。显式的格步费用 $(c(m)-6)/b_\beta(0)$ 由 (6) 趋零。故要从 (5) 的 $10/9$ 降到门槛以下，可以直接估计带标记试验中相遇点数倒数的变化，以及由独立真空补全引入的非负概率差的变化。单点相遇强度在两个试验中的份额已由 (9) 完全消去。[随机电流部分单调性，式 (3.13)](https://arxiv.org/html/1912.07973v4#S3.SS2)
