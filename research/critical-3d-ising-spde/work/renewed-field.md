# 两个真实刷新率的等效升温

2026-11-30，作者推导。在原临界热浴中对一个有限点集施加独立空间高斯磁场，以速率 \(\lambda\) 将整份场重新抽取。自旋一直按照当时实际外场逐点更新。取有界、只读邻居和当前外场的可逆时钟后，在 \(\lambda\) 与 \(2\lambda\) 两种稳态中分别关场，所得磁化函数的瞬时斜率对弱外场方差的响应之差，直接测到原模型的温度导数。误差与指定读数的零场 Dirichlet 能量有关，在标准磁化平方和四阶 Hermite 读数上均可对外盒一致控制。以 \(\lambda_R=R^3\) 进行实验，两率的非线性与线性响应比在全部充分大尺度以相对误差 \(O(R^{-1/2}+\chi_R^{-1})\) 识别 \(D_R\)。此外，原键能的关场热流在固定大刷新率有严格正的每点响应量级。静态独立点场的一阶隐藏效应则恰为零。[题面与归一化](../input/problem.md) · [纯温度热流测量](thermal-window.md)

## 刷新的场与最近邻自旋

先用有限自由盒，\(\mu=\mu_{\beta,0}\)，\(E=\sum_{\{i,j\}:i\sim j}\sigma_i\sigma_j\) 每键计一次，\(u_i=\beta\sum_{j\sim i}\sigma_j,\ m_i=\tanh u_i,\ c_x(u)=(1-x\tanh u)/2\)。对固定受场集 \(I\)，在独立的速率 \(\lambda>0\) Poisson 时刻重新抽取整组标准高斯 \(g=(g_i)_{i\in I}\)，两次刷新之间保持 \(v_i=\sqrt t\,g_i\)，支撑外 \(v_i=0\)。下面的弱强度式也适用于每点各有一只速率 \(\lambda\) 的独立刷新钟，因为对坐标 \(g_i\) 的任一中心函数，环境生成元仍给本征值 \(-\lambda\)。场的演化不读取自旋。

取 \(b_i=b(u_i)>0,\ d_i=d(u_i)\)，均有界且 \(\sup|d_i|<1\)。在固定场 \(v\) 中用翻转率

\[
 r_i(v)=b_i c_{\sigma_i}(u_i)(1-\sigma_i q_i)(1+d_i q_i),
                 \qquad q_i=\tanh v_i.                                  \tag{1}
\]

这是以 \(b_i(1+m_iq_i)(1+d_iq_i)\) 为时钟速度的真实 \(c_{\sigma_i}(u_i+v_i)\) 单点热浴，时钟在翻转更新点时不变，且对全部实场有固定正上下界。每份外场的自旋不变律因此是普通 Ising Gibbs 律。有限盒联合过程有唯一稳态，\(g\) 的边际始终是产品高斯。可在任意有界场的正概率重抽后，让有限次预定尝试以正概率更新所有自旋，从而取得有限盒的再生。记自旋稳态边际为 \(\rho_{\lambda,t}\)。

写 \(L_i f=b_i(m_i-\sigma_i)\partial_i f\)，\(\partial_i f=[f(\sigma^{i,+})-f(\sigma^{i,-})]/2\)，\(H=-\sum_i L_i\)，\(\mathcal E(f,h)=\langle f,Hh\rangle_\mu\)。标记算子取

\[
 A_i=(d_i-\sigma_i)L_i,\qquad B_i=-\sigma_i d_i L_i.
\]

(1) 的持场生成元精确为 \(-H+\sum_{i\in I}(q_iA_i+q_i^2B_i)\)。在更新后关掉整份场时，纯生成元为 \(-H\)。由真实刷新稳态起步，读数 \(\rho_{\lambda,t}Hf\) 是关场后 \(f\) 期望初始时间导数的相反数。

## 在任一刷新率保留物理传播

取弱方差右导数 \(\Sigma_\lambda(f)=\left.\partial_t\rho_{\lambda,t}Hf\right|_{t=0+}\)。定义前无需将自旋置于每个新场的平衡律。原零场真热浴 \(P_s=e^{-sH}\) 给

\[
 \boxed{\quad
 \Sigma_\lambda(f)=
   \sum_{i\in I}\big[\mu B_i f+
                 \mu A_i(\lambda+H)^{-1}A_i f\big],\qquad
 (\lambda+H)^{-1}=\int_0^\infty e^{-\lambda s}P_s\,ds .
 \quad}                                                                  \tag{2}
\]

设 \(\mathbb E_t\) 为联合稳态期望。平稳性用于 \(f\) 给 \(\rho_{\lambda,t}Hf=\sum_i\mathbb E_t[q_i A_i f+q_i^2B_i f]\)。再用于 \(q_i k(\sigma)\)，环境部分恰为 \(-\lambda q_i k\)，所以

\[
 \mathbb E_t[q_i(\lambda+H)k]
 =\sum_j\mathbb E_t[q_iq_j A_j k+q_iq_j^2 B_jk].
\]

取 \(k=(\lambda+H)^{-1}A_i f\)，除以 \(t\) 后令 \(t\downarrow0\)。在每个固定图上稳态趋于 \(\mu\otimes\gamma\)：自旋空间有限，环境边际固定，极限点的平稳方程由有界生成元和局部一致的零场极限得到，零场独立过程稳态唯一。由于 \(|q_i|/\sqrt t\le|g_i|\)，高斯矩一致可积，只剩 \(j=i\) 的项。直接的 \(q_i^2B_i f/t\) 给 \(\mu B_i f\)。这证明 (2) 并给出右导数，不需要对无限过去逐项微分。

两种有用的局部恒等式为

\[
 \mu A_i h=\langle H\sigma_i,h\rangle_\mu,\qquad
 A_i^2=-b_i(m_i+d_i)A_i.                                               \tag{3}
\]

第一式可只在给定邻居时平均，得到 \(b_i(1-m_i^2)\partial_i h\)，也等于该点与 \(\sigma_i\) 的 Dirichlet 配对。第二式来自 \(A_i h=b_i[1+d_i m_i-(m_i+d_i)\sigma_i]\partial_i h\)。由 (3)，当 \(\lambda\downarrow0\) 时，第二项趋于 \(\mu[\sigma_i A_i f]\)，与 \(\mu B_i f\) 相抵消，故 \(\Sigma_{0+}(f)=0\)。这也正是固定一份 iid 点磁场、先在该场达到平衡，再对场平均所得的零方差一阶斜率，因为 \(\sigma_i^2=1\)。准静态极限在此为固定有限图的陈述。另一端 \(\Sigma_{\infty}(f)=\sum_i\mu B_i f\)。

## 两个有限速率消去直接偏移

选 \(b_i(m_i+d_i)=u_i\)。有两种具体取法。若 \(b(u)=u/\tanh u\)（零处取一）、\(d=0\)，则 \(B_i=0\)，无限快刷新下 \(\mathbb E_g L_g=-H\) 对任意方差 \(t\) 准确成立。由于 \(|u|\le6\beta\)，时钟一致有界。若要直接接回临界四点，取

\[
 b(u)=\cosh^2u,\qquad d(u)=u\operatorname{sech}^2u-\tanh u .
                                                                         \tag{4}
\]

\(|d(u)|\le|\tanh u|<1\)，此时 \(\Sigma_\infty(f)\) 可由两个有限速率的差精确消去。单个固定有限图上，(1) 的无限快平均也可在任一固定时窗中用有界 Poisson 尝试实现。若相邻受场尝试之间均发生刷新，整段记录恰使用独立的新场。固定图和时长下失败概率随 \(\lambda\to\infty\) 趋零。固定图稳态的极限也由平稳方程得到。公式 (2) 的两率比较无需实际运行无限速率过程。

若 \(f\) 只读 \(I\) 中的自旋，则 \(\sum_i \mu A_i^2f=-\beta\mathcal E(E,f)\)。确实，\(\partial_i E=\sum_{j\sim i}\sigma_j\) 且对 \(i\) 外自旋条件平均有 \(\mu[u_i A_i f]=\mu[u_i b_i(1-m_i^2)\partial_i f]\)。再用 (3) 得

\[
 \boxed{\quad
 \left|2\lambda[\Sigma_\lambda(f)-\Sigma_{2\lambda}(f)]
                 +\beta\,\mathcal E(E,f)\right|
       \le \frac{C_\beta}{\lambda}
                    \sqrt{|I|\,\mathcal E(f,f)} .
 \quad}                                                                  \tag{5}
\]

为估计余项，在每一根把 \(\lambda(\lambda+H)^{-1}\) 减去恒等算子。按 (3) 移到第一侧后，误差至多 \(\|H^2\sigma_i\|_2\|A_i f\|_2/\lambda\)。第一因子一致有界，因为 \(H\sigma_i=b_i(\sigma_i-m_i)\) 只读该点及邻居，所有时钟有界。又 \(\sum_i\|A_i f\|_2^2\le C_\beta\mathcal E(f,f)\)，由有限能量及 \(\mathcal E(f,f)=\sum_i\mu[b_i(1-m_i^2)(\partial_i f)^2]\) 直接得到。两频相减、Cauchy–Schwarz 给 (5)。更一般地，任意中心读数 \(F\) 在固定有限图可设 \(f=H^{-1}F\)、\(I=\Lambda\)。此时 \(\mathcal E(E,f)=\operatorname{Cov}_\mu(E,F)=\partial_\beta\mu F\)（固定 \(F\)），右侧保留其积分自相关 \(\langle F,H^{-1}F\rangle_\mu\)。用 \(F=Hf\) 读取关场漂移免去了这个逆生成元。

这给出一个不依赖高斯化的实测。用 \(b=u/\tanh u,\ d=0\) 并取 \(f=E,\ I=\Lambda\)。对三维立方自由盒，\(\mathcal E(E,E)\asymp|\Lambda|\)：上界用有界度，下界在内点用邻居同号事件的有限能量。单频版的同一证明给

\[
  |\lambda\Sigma_\lambda(E)+\beta\mathcal E(E,E)|
        \le C_\beta|\Lambda|/\lambda .
                                                                         \tag{6}
\]

故所有充分大的固定 \(\lambda\) 同时有 \(-\Sigma_\lambda(E)/|\Lambda|\ge c_\beta/\lambda\)。关场后真实键能向上的初始速率，对噪声方差有正的一阶响应。准静态及无限快时该响应均为零。这个严格符号来自有限保持时间，常数与外盒无关。

## 原临界磁化的两率读数

取 (4)，临界无限自由态的 \(Y=M_R(\varphi)/\sqrt{V_R}\)、\(\chi_R=\sum_{|x|_\infty\le R}G_c(x)\)，在包围磁源的固定倍立方 \(I\) 内更新场。令 \(f_2=Y^2-1,\ f_4=Y^4-6Y^2+3\)，并写
\(T_{j,R}=2\lambda_R[\Sigma_{\lambda_R}(f_j)-\Sigma_{2\lambda_R}(f_j)]\)。这些斜率定义为先在有限自由外盒取零方差导数，再于固定 \(R,\lambda_R\) 耗尽。式 (2) 的温度谱自旋都是局域有界函数。对任一固定物理时长，有限传播的 Poisson 尝试构造使相应局域半群相关收敛，再由 \(e^{-\lambda_R s}\) 控制时间积分，所以两率读数有该模型极限。此处初始弱场导数的定义没有交换无穷体积、无限过去与小场三个极限。

纯临界有限差分及正探针矩界给 \(\mathcal E(f_j,f_j)\le C_\varphi/\chi_R\)。相同 \(b=\cosh^2 u\) 已有精确初时热流
\(\mathcal E(E,f_2)=12[1+O_\varphi(R^{-2}+\chi_R^{-1})]\)，\(\mathcal E(E,f_4)=-24D_R[1+O_\varphi(R^{-2}+\chi_R^{-1})]\)。代入 (5) 后，若
\(\lambda_R^{-1}\sqrt{R^3/\chi_R}=o(D_R)\)，则

\[
                 -T_{4,R}/(2T_{2,R})=D_R[1+o(1)].
                                                                         \tag{7}
\]

可采取完全不用四点数据的 \(\lambda_R=R^3\)。由 \(\chi_R\ge cR^{4/3}\)、\(D_R\ge c\chi_R/R^3\)，(5) 的相对误差至多 \(C R^{9/2}/(\lambda_R\chi_R^{3/2})\le C R^{-1/2}\)。因此在所有充分大尺度，(7) 的相对误差为 \(O_\varphi(R^{-1/2}+\chi_R^{-1})\)。仪器只需比较两种有限刷新率下、原单位场方差在零处的关场漂移斜率。式 (6) 已给出真正能量的尺度一致二点热响应，(7) 所需的四阶固定下界仍待证明。[纯温度斜率与硬自旋下界，式 (4)](thermal-window.md)

## 三段不同的真实外场记录

再给一个只用磁化读数和外场历史的实验。取 (1) 中 \(b=1,d=0\)，从独立于外场的纯零场平衡自旋启动，观察至 \(T\)。设 \(a_i\ge0,\ Y=\sum_i a_i\sigma_i,\ A=\sum_i a_i,\ a_*=\max a_i\)，先用 \(\mu Y^2\le1\) 的有限图。在一次真正的全场 Poisson 刷新之后，标为 \(l\) 的这段持场具有 \(v_i=\epsilon\sqrt{w_i}g_{l,i}\)。取 \(w_i>0\) 使 \(p_i=a_i/\sqrt{w_i}\) 的平方和为一，令 \(Z_l=p\cdot g_l\)。例如可直接取 \(w_i=\sum_j a_j^2\) 于探针支撑，或使用满足这项归一化的真实势校准。各段 \(Z_l\) 是独立标准高斯，初段也抽新场。置

\[
 K_{\lambda,T}=6\lim_{\epsilon\to0}\epsilon^{-3}
   \mathbb E\!\left[
     Y_T\sum_{l_1<l_2<l_3}Z_{l_1}Z_{l_2}Z_{l_3}\right].
\]

每个乘积只使用实际出现的三段不同外场。用 \(S_T(z)\) 记改用确定场 \(v_i=za_i\) 持续整个 \([0,T]\) 后，从同一纯态起步的末时磁化期望。则

\[
          |K_{\lambda,T}-S_T'''(0)|
             \le 2a_*^2+C A^4 T^2/\lambda .                            \tag{8}
\]

用每点速率二的独立尝试实现 (1)，每次以 \(r_i(v)/2\) 翻转。给定尝试时间及更新点，第 \(j\) 次的转移核对该次 \(\tanh v_i\) 为仿射。故对确定的共同偏向作三次微分只剩三次不同尝试和单次尝试的三阶项，同次二阶项精确为零。单次三阶等于其一次导数乘 \(-2a_i^2\)。每次尝试的正场有不减的末时磁化响应：输出正号概率关于 \(v_i\)、邻居和当前自旋都不减，最后一项用统一尝试率二即可验得。随后各次更新可用同一均匀标记保持偏序。故单次三阶项的绝对值总和至多 \(2a_*^2 S'_T(0)\le2a_*^2\)。后一界用平稳性对普通外场阶跃求导，\(S'_T(0)=\langle Y,(I-P_T)Y\rangle_\mu\le1\)。

对三段 Gaussian 场各作一次分部积分，方向 \(p_i\sqrt{w_i}=a_i\)。在 \(\epsilon=0\) 所留下的是三次不同尝试且各属不同持场时段的系数。给定尝试次序，三个单次导数的算子范数至多是 \(C a_i a_j a_k\)，末时 \(|Y|\le A\)。按尝试 Poisson 过程的三阶阶乘矩求和，三次不同尝试但仍有两次位于同一持场段的总误差至多

\[
 C A^4\int_{0<x<y<z<T}
       [e^{-\lambda(y-x)}+e^{-\lambda(z-y)}]\,dx\,dy\,dz
 \le C A^4 T^2/\lambda .
\]

在固定图、固定 \(T,\lambda\) 上，尝试数和刷新数均有各阶有限矩，速率的固定阶实场导数有界，可逐项微分和取 \(\epsilon\to0\)。这证明 (8)。固定图随后取 \(T\to\infty\)，有 \(S_T'''(0)\to\kappa_{4,\mu}(Y)\)。在原点附近，有限维解析生成元有孤立的零本征值，余谱在负半平面内与零分离，对半群的余谱部分及其前三个参数导数均有指数衰减乘固定次多项式。

因此先在每个固定 \(R\) 选足够大的自由外盒，使同一无限临界分母下的原始四阶缺口误差至多 \(R^{-3}\)，再选足够长的 \(T_R\) 使确定场的瞬变误差至多 \(R^{-3}\)，最后取 \(\lambda_R\ge R^3(1+A^4)(1+T_R)^2\)。所得真实三段读数等于 \(-D_R+O(a_*^2+R^{-3})\)。选盒和时长均为逐尺度有限选择，此结论没有给尺度一致的混合时间或三段之间的宏观间隔。式 (5)–(7) 的两率关场读数具有独立于外盒混合时间的显式误差。

## 固定强度的关场能流

对于能量可完全保留场强。令 \(I=\Lambda\) 是整张有限三维自由立方盒，使用同一只全场 Poisson 刷新钟。取 \(b(u)=u/\tanh u,\ d=0\)。写 \(k(t)=\mathbb E\tanh^2(\sqrt t Z)\)。存在只依 \(\beta\) 的正常数 \(c,C,\lambda_0\)，所有充分大的盒、任意 \(t>0,\lambda\ge\lambda_0\) 都有

\[
 \boxed{\qquad c\frac{k(t)}{\lambda}\ \le\
         \frac{-\rho_{\lambda,t}H E}{|\Lambda|}
         \ \le\ C\frac{k(t)}{\lambda}. \qquad}                          \tag{9}
\]

这是在稳态瞬间撤去整份磁场后，每点真实键能向上变化的速率。\(k(t)\asymp\min(t,1)\)。结论允许 \(t=1\)，且无须掌握自旋混合时间。

对全场刷新，平稳时间零距上一重抽的年龄 \(a\) 服从参数 \(\lambda\) 的指数律。到达速率与状态无关，故该重抽时的自旋 \(X\) 边际为 \(\rho_{\lambda,t}\)。新 \(g\) 及之后的 Poisson 间隔长度均独立于 \(X\)。等价地，联合稳态有显式表示 \(\gamma(dg)\int_0^\infty\lambda e^{-\lambda a}\rho_{\lambda,t}P_a^g\,da\)。因此对只读自旋的任意有界 \(\psi\)，

\[
     |\mathbb E_t[q_i\psi]|\le C_\beta k(t)\|\psi\|_\infty/\lambda .
                                                                         \tag{10}
\]

确实，保持 \(X,a\) 和其它全部场坐标，将这段内的第 \(i\) 枚场独立置零。置零后的期望乘 \(q_i\) 为零。两套真实更新可共用 Poisson 尝试及均匀标记，首次分歧前只有 \(i\) 的尝试会产生差异，其速率至多 \(C_\beta |q_i|\)。于是在给定数据下付 \(C_\beta a|q_i|\|\psi\|_\infty\)，乘 \(|q_i|\) 后平均即得 (10)。同法对 \(i\ne j\) 有 \(|\mathbb E_t[q_iq_j\psi]|\le C_\beta k(t)\|\psi\|_\infty/\lambda\)，因为 \(|q_j|\le1\)。对角项则对固定支撑 \(K\) 的 \(\psi\) 满足 \(|\mathbb E_t[q_i^2\psi]-k(t)\rho_{\lambda,t}\psi|\le C_\beta |K| k(t)\|\psi\|_\infty/\lambda\)：直接与该段开始的 \(\psi(X)\) 比较，只有 \(K\) 内的第一次尝试才可能改变它，且候选尝试与新场独立。

在 (2) 前的精确平稳方程中令 \(k=A_iE\)，并保留全部 \(q_i\)，得到

\[
 \lambda\,\rho_{\lambda,t}HE=
   -\sum_i\mathbb E_t[q_i H A_iE]
     +\sum_{i,j}\mathbb E_t[q_iq_j A_jA_iE]
   =-k(t)\sum_i\rho_{\lambda,t}[u_i A_iE]
                   +O_\beta(|\Lambda| k(t)/\lambda).                  \tag{11}
\]

因为 \(A_iE=b_i(1-\sigma_i m_i)u_i/\beta\) 只读固定邻域，\(H A_iE\) 一致有界，每行只有固定个非零的 \(A_j A_iE\)。最后一步使用 (3)、(10) 和对角比较。主项中的 \(u_i A_iE=b_i(1-\sigma_i m_i)u_i^2/\beta\) 逐构形非负。内点的 \(\rho_{\lambda,t}u_i^2\) 有与盒、\(\lambda,t\) 无关的正下界。在此前一个单位时间内，要求该点的六个邻居各恰有一次候选尝试，其余尝试随意。在对应尝试时分别要求该邻居的 \(g_j\ge0\)。给定尝试、刷新时刻，这六个读数来自不同空间坐标，独立且关于零对称。单次输出正号的条件概率有统一正下界，无论此前自旋和其它邻居如何，可预先要求均匀标记保证输出正号。初始自旋与初段场的相关不影响该强制事件。于是六邻居终态同时为正有固定正概率。占盒正份额的内点给出 (9) 下界，上界用有界局部函数即得。严格正的热流读出更新的持续时间，对四阶磁化的尺度一致结论仍需 (7) 的独立下界。

若只在内区 \(I\) 施加场且各点方差为 \(t_i\)，相同论证可将 (11) 主项改为 \(-\sum_{i\in I}k(t_i)\rho[u_iA_i E]\)，误差改为 \(C_\beta\sum_{i\in I}k(t_i)/\lambda\)。去掉第 \(i\) 枚场所用的耦合只付 \(k(t_i)\)，其它坐标的 \(|q_j|\le1\) 不变。固定局域下界同样适用于零方差的邻居，单次强制更新时其外场本来即为零。因此只要各受场点至少有一枚邻居，就有 \(-\rho HE\asymp_\beta \lambda^{-1}\sum_{i\in I}k(t_i)\)。例如 \(t_i\asymp t/\chi_R\) 的宏观体区在固定 \(t>0\) 下贡献 \(R^3t/(\lambda\chi_R)\) 量级的真实回升。

## 有限强度下的整个自旋边际

在固定有限图上，取整图同一方差 \(t\)，继续用 \(b=u/\tanh u,d=0\)。一段指数保持时间给自旋状态的精确转移算子

\[
 T_\lambda=\mathbb E_g(I-L_g/\lambda)^{-1},\qquad
       \rho_{\lambda,t} T_\lambda=\rho_{\lambda,t}.
\]

这是上一章年龄表示在自旋边际上的积分。记 \(n=|\Lambda|\)，\(\Pi f=\mu f\)，\(B=\int_0^\infty(P_s-\Pi)\,ds\)，\(t_B=\|B\|_{\infty\to\infty}\) 为有限的原零场积分混合量。对 \(\lambda\ge C_\beta n\)，\(\|L_g\|_{\infty\to\infty}\le C_\beta' n\) 一致于 \(g,t\)，故有

\[
 \lambda(T_\lambda-I)=-H+\lambda^{-1}D+O_\beta(n^3/\lambda^2),
 \qquad D=\mathbb E_g L_g^2=H^2+k(t)\sum_i A_i^2
\]

于算子上确界范数。对固定自旋读数 \(F\) 用 \(HB F=F-\mu F\)，先得 \(\|\rho_{\lambda,t}-\mu\|_{\rm TV}\le C_\beta n^2t_B/\lambda\)。再用一次此界，把 \(\rho_{\lambda,t}D B F\) 中的边际换为 \(\mu\)，得到关于整份边际的弱升温

\[
 \left\|\rho_{\lambda,t}-
       \mu_{\beta-\beta k(t)/\lambda,0}\right\|_{\rm TV}
 \le \frac{C_\beta}{\lambda^2}
       (n^4t_B^2+n^3t_B+n^2).                                         \tag{12}
\]

具体地，\(\mu D B F=-k(t)\sum_i\mu[u_i A_i B F]=-\beta k(t)\operatorname{Cov}_\mu(E,F)\)。原 Gibbs 温度平移对任意 \(|F|\le1\) 的二阶 Taylor 余项至多 \(C_\beta n^2/\lambda^2\)，因 \(|E|\le3n\)。这一估计只用 \(|q_i|\le1\)，对场强一致。外盒增长时 \(t_B\) 可以很大。

因此可保留例如 \(t=1\) 的真实外场，只在撤场后一刻用 \(H_*\) 表示的纯临界 \(b_i^*=\cosh^2u_i\) 时钟读取 \(H_*f_2,H_*f_4\)。在固定有限图，(12) 给 \(\lim_{\lambda\to\infty}\lambda\rho_{\lambda,1}H_*f_j=-\beta k(1)\mathcal E_*(E,f_j)\)，因为 \(\mu H_*f_j=0\)。对固定 \(R\) 先取足够大的自由外盒，再对该盒取有限而足够大的 \(\lambda\)，两读数的比同 (7) 回到精确临界四阶缺口。这个逐尺度结论使用真实有限噪声强度。式 (5) 则在零方差的两率响应上提供不含 \(t_B\) 的显式时钟选择。

## 无校准的单位热浴首次在三次更新中返回

最后改用完全标准的单位速率重抽，外场仍以共同 Poisson 时刻刷新。记 \(h_i=\sum_{j\sim i}\sigma_j\)、\(M_i(g_i)=\tanh(\beta h_i+\sqrt t\,g_i)\)、\(\bar M_i=\mathbb E M_i(g_i)\)，

\[
 L_g=\bar L+\sum_i C_i,\qquad
 \bar L_i=(\bar M_i-\sigma_i)\partial_i,\qquad
 C_i=(M_i(g_i)-\bar M_i)\partial_i .
\]

设 \(F\) 为支撑固定的局部自旋读数。\(C_iF\) 不含 \(\sigma_i\)，所以 \(C_i^2=0\)。对 \(i\ne j\) 有 \(\mathbb E_g C_i C_j=0\)，即使邻居间的差分会作用到系数上。因而 \(\mathbb E_g L_g^2=\bar L^2\)：固定有限图的平均转移展开中，直到 \(1/\lambda\) 的稳态修正严格为零。在局部读数上可以识别下一个系数和真正的返回路线。

在稳态随机选择一个时刻，保持该时刻的全自旋，比较点 \(i\) 的实际单位热浴更新漂移与同点换成一枚新独立外场后的更新漂移。期望之差为 \(U_i(F)=\mathbb E_t[C_i F]\)。按本实验的物理时钟，局部更新的总尝试率就是一。由刷新年龄表示，对 \(P_a^g C_i F\) 展开至 \(a^2\)，所得

\[
 U_i(F)=\lambda^{-2}\,\rho_{\lambda,t}
            \sum_{j\sim i}\mathbb E_g[C_i\bar L_j C_i F]
                +O_{\beta,F}(\lambda^{-3}).                            \tag{13}
\]

常数只用 \(F\) 的有限支撑、振幅和有界格点度数。零阶及一阶期望分别因 \(\mathbb E C_i=0,\ C_i^2=0\) 消失。二阶中任一只出现一次的中心场坐标亦可先平均，唯一可能反复出现的三枚同点算子满足 \(C_i^3=0\)。于是 \(\mathbb E L_g^2 C_i F=\mathbb E[C_i\bar L C_iF]\)。因 \(C_iF\) 不依赖 \(\sigma_i\)，只有邻点 \(j\) 的系数依赖 \(\sigma_i\) 才能给非零返回。带积分余项由 \(\|L_g^3 C_i F\|_\infty\le C_{\beta,F}\) 和 Markov 收缩给出。这一局域界对外盒一致。

可取使 (13) 严格为正的单枚读数。令所有受测点及邻居均有同一固定 \(t>0\)，令 \(X_a=\tanh(\beta a+\sqrt t Z)\)，\(K_{a,b}=\operatorname{Cov}(X_a,X_b)\)，\(a,b\) 是可能的邻居和。则
\(c_\beta k(t)\le K_{a,b}\le C_\beta k(t)\)。证明可用两份独立 \(Z,Z'\) 的差乘积表示协方差。对 \(|a|\le6\)，\(\tanh(\beta a+x)-\tanh(\beta a+y)\) 与 \(\tanh x-\tanh y\) 同号，绝对值之比介于 \(e^{-12\beta}\) 与 \(e^{12\beta}\)，这是沿变量积分 \(\operatorname{sech}^2\) 的平移比界。因此可取 \(c_\beta=e^{-24\beta},C_\beta=e^{24\beta}\)。

先取 \(F_i^+=\sigma_i e^{D h_i}\)，令 \(e^{2D}>2C_\beta/c_\beta\)。在点 \(i\) 当前邻居和 \(a=h_i\) 处，把 \(\sigma_j\) 分别置为正负所得的邻居和为 \(a_\pm\)，\(a_+=a_-+2\)。从 (13) 精确算出每一项为

\[
 \mathbb E_g[C_i\bar L_j C_i F_i^+]
  =(\partial_i\bar M_j)\,
         [K_{a,a_+}e^{D a_+}-K_{a,a_-}e^{D a_-}]/2 .
\]

方括号逐构形至少为 \(c'_\beta k(t)\)，且 \(\partial_i\bar M_j>0\) 在有限种邻居和中有正的最小值，只依 \(\beta,t\)。对此读数和它的全反演像取平均，得到偶读数 \(F_i=\sigma_i\sinh(Dh_i)\)。联合场–自旋反演保留平稳律与上述正界。因此在任一有完整邻居的内点，包括相同外场实验的所有内点，同时有

\[
 \boxed{\qquad
 \frac{c_{\beta,t}}{\lambda^2}\le U_i(F_i)
       \le\frac{C_{\beta,t}}{\lambda^2},\qquad
          \lambda\ge\lambda_{\beta,t}<\infty .
 \qquad}                                                               \tag{14}
\]

这是真正单位时钟在固定强度（可取 \(t=1\)）的平稳热响应。直接用条件更新概率，也可在时间零分别允许两协议运行一小段，根据 \(F_i\) 在点 \(i\) 翻转的实际有符号增量求斜率，测得同一 \(U_i(F_i)\)。式 (9) 的 \(1/\lambda\) 来自单点重复，式 (14) 的 \(1/\lambda^2\) 则需要经过最近邻才回到受测点。两种局部热读数均可在宏观磁化高斯化时存在。

## 单位时钟的混合磁化读数

实际时钟从头到尾也可以保持为一。取 \(I_R\) 为探针内一个固定正比例体窗，\(|I_R|\asymp R^3\)。以 \(\dot U_i(F)\) 表示上一节局部漂移差在 \(t=0+\) 的方差右导数。在每个固定有限图写 \(H\) 为标准零场单位热浴的正生成元，\(V_i=(1-m_i^2)\partial_i\)。直接的弱场式为

\[
 \dot U_i(F)=\mu V_i(\lambda+H)^{-1}V_iF,\qquad
 \left|\lambda^2\dot U_i(F)-\mu V_i(-H)V_iF\right|
              \le C_\beta\lambda^{-1}\|V_iF\|_{L^2(\mu)} .             \tag{15}
\]

证明首式时，将 \(C_iF\) 展开为 \(\sqrt t\,g_iV_iF\) 加 \(t(g_i^2-1)\tanh''u_i\,\partial_i F/2\) 与 \(O(t^{3/2}|g_i|^3+t^{3/2}\mathbb E|g_i|^3)\|\partial_i F\|_\infty\)。在固定有限图，第二项除以 \(t\) 后于乘积零场极限均值为零。对 \(g_i k(\sigma)\) 用联合平稳方程，取 \(k=(\lambda+H)^{-1}V_iF\)，如 (2) 的证明得到首式。因 \(\mu V_i f=\langle H\sigma_i,f\rangle_\mu\)，在 resolvent 中展开两次时可把三个 \(H\) 全部移向第一侧。零阶项含 \(V_i^2=0\)，余项用 \(\|H^3\sigma_i\|_2\le C_\beta\) 及收缩性，得第二式。这一误差并不随 \(F\) 的支撑点数增加。

对固定多项式 \(f\)，写 \(Y^{[i]}\) 为 \(Y\) 去掉点 \(i\) 和它所有邻居的项，规定

\[
 F_i[f]=\sigma_i\cosh^2u_i\,h_i\, f(Y^{[i]}),
 \qquad S_{\lambda,R}(f)=\frac{\lambda^2}{|I_R|}
                         \sum_{i\in I_R}\dot U_i(F_i[f]).
\]

\(F_i[f]\) 是所读函数，各点尝试率仍为一。此时 \(V_i F_i[f]=h_i f(Y^{[i]})\)。同 (13) 的三次更新计算，在有限图的每个内点逐构形恰为

\[
 V_i(-H)V_i F_i[f]=K_i f(Y^{[i]}),\qquad
 K_i=(1-m_i^2)\sum_{j\sim i}\partial_i m_j .
\]

确实所删去的最近邻都不再进入 \(Y^{[i]}\)，对其中任一 \(j\) 的差分只读取 \(h_i\)。\(K_i\) 只读第二邻域，且 \(0<c_\beta\le K_i\le C_\beta\)。自由耗尽到精确临界后，\(\mu_c K_i=K_\beta\) 由平移不变性与 \(i\) 无关。局部函数自平均给

\[
 |S_{\lambda,R}(f)-K_\beta\mu_c f(Y)|
       \le C_{f,\varphi}\,[\lambda^{-1}+a_*+\sqrt{\chi_R/R^3}].        \tag{16}
\]

其中 \(\|V_i F_i\|_2\) 由纯磁化矩一致上盖，删去固定七个格点在 \(L^2\) 的多项式误差至多 \(C_f a_*\)。对 \(|I_R|^{-1}\sum_i K_i\) 的方差，用两枚固定邻域函数的协方差界即可得到 \(C\chi_R/R^3\)，因为可分别选有限正线性自旋和使其加减相应局域函数均递增，应用 FKG 再按位移求和。最后用 Cauchy–Schwarz 控制它与 \(f(Y)\) 的相关。外盒取极限的次序同 (7)，(15) 给足一致误差。

取 \(\lambda=R,\ f(y)=y^4-3y^2\)，分母取常数读数 \(f=1\)，则对所有大 \(R\)

\[
 \frac{S_{R,R}(f)}{S_{R,R}(1)}
             =-D_R+O_\varphi(R^{-1/2}).                                \tag{17}
\]

在已有 \(D_R\ge cR^{-2/5}[\log(2+R)]^{-7/5}\) 的无界原尺度上，(17) 为严格负，等于 \(-(1+o(1))D_R\)。这个比值只使用单位时钟下的点更新数据、普通刷新场与一个末时磁化。局部正系数支付了分母，分子的尺度一致符号幅度仍待独立证明。[同一固定探针上的原电流下界](spatial-field-screen.md)
