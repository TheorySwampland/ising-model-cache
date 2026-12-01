# 两个原二色主类的一维距离降到单格以下

在[两枚邻近负站的登记图](nearby-pair-magnetic-registration.md)中保留原点集 $A=\{t_1=l_1+l_2\}$、$D=\{t_1=l_3+l_4\}$（均限负站）、真实原磁核 $h=q(R)=R^{-p}\ell(R)$、$1<p<3/2$。记 $V=R^3$。四顶模共同高尾 $B_L$ 只在一份报告中取样，均先让 $R\to\infty$、再让 $L\to\infty$。任取支撑于预定小内部体窗的非零非负光滑函数 $f$；两类取同一 $f$。固定
$$
                              1\le a<3-p.
$$
以条件概率趋一，单位球面上除一份比例趋零的方向以外，都有
$$
 \sum_{u\in A,v\in D} f(u/R) f(v/R)
   \mathbf1_{|\theta\cdot(u-v)-b|\le C R^{1-a}}
                     \ge c_f (LVh)^2 R^{-a}
                 \quad\text{对每个 }|b|\le c_f R.                   \tag{1}
$$
所有方向使用同一幅格图，两端不移动。取 $b=0$、$a>1$ 时，同一真实主号的 $K_2$ 可在原一维投影差趋零的格对判读。垂直于该方向的另外两维由原先可任意缩小的固定体窗直径限制；(1) 没有将它们的实际格距压成 $R^\gamma$。

## 共同方向上的投影能量

分别以每站 $f(u/R)/(LVh)$ 给两枚原类放测度 $\mu_A,\mu_D$，位置为 $u/R$。在高尾条件概率中，两者对任何固定连续测试都趋于同一确定测度 $m_f(x)dx$，其中
$m_f=f\psi^2/(2\lambda_1)$。对紧窗中的有限组测试同时成立，所用主标签不变；由正性及总质量紧性扩展到连续测试。[二色主量的同图识别 (6)](registered-magnetic-anchor.md#负站的二色荷有两个确定的主类)

取 $1<d<(3-p)/a$，用非负光滑球核将每个格点在宏观半径 $\epsilon_R=R^{-a}/10$ 内摊开，记 $\bar\mu_A,\bar\mu_D$。对两类同时，除条件概率趋零的例外，
$$
      I_d(\bar\mu)=\iint |x-y|^{-d}d\bar\mu(x)d\bar\mu(y)\le C_f.
                                                                    \tag{2}
$$
确实选 $p<P<3-d$。由原格各球质量上盖，$R^{-1}\le t\le1$ 时 $\mu(B_t(x))\le C_f t^{3-P}[1+L^{-1}\log(2/t)]$，这在各个确定格点、各半径同时成立。对异格点，平滑前后点距有定常数比较；逐倍增球求和使用 $3-P>d$。同格自项至多 $C\epsilon_R^{-d}\sum_u \mu(\{u/R\})^2\le C_f R^{ad}/(LVh)$，由 $ad<3-p$ 而趋零。原球界的坏率可预先取 $e^{-c_0L}$，使其除以高尾概率后仍可忽略。[真实二色标签的全格球上盖 (6)–(7)](nearby-pair-magnetic-registration.md#每一条读取坐标只作一次小仿射移动)

对方向 $\theta$ 用 $g_{J,\theta}$ 表 $x\mapsto\theta\cdot x$ 下 $\bar\mu_J$ 的一维密度，$g_{f,\theta}$ 表 $m_f(x)dx$ 的投影。它们的 Fourier 变换分别为相应三维变换在直线 $t\theta$ 上的限制。球面极坐标、Plancherel 以及 Riesz 核的 Fourier 公式给
$$
 \int_{S^2}\int_{|t|>K}|\widehat{\bar\mu_J}(t\theta)|^2dt\,d\theta
 \le C K^{1-d} I_d(\bar\mu_J).                                     \tag{3}
$$
具体地，极坐标将左边化为常数乘 $\int_{|\xi|>K}|\widehat{\bar\mu_J}(\xi)|^2|\xi|^{-2}d\xi$，而能量相当于以 $|\xi|^{d-3}$ 为权。低频 $|t|\le K$ 中，紧支撑有限质量使 Fourier 变换关于 $\xi$ 一致等度连续；先用有限个频率的连续测试传递，再细化网格。对 $m_f$ 同样有 (3)。故两限后在条件概率中
$$
       \sum_{J=A,D}\int_{S^2}
                  \|g_{J,\theta}-g_{f,\theta}\|_2^2d\theta\to0 .    \tag{4}
$$
这一结论保留所定的随格距收缩的分辨率 $\epsilon_R$。

## 一整段位移的真实格对

由 (4)，除比例随两限趋零的方向集，两个投影的 $L^2$ 误差都小。$m_f$ 在某个内球上有正下界，因此所有 $\theta$ 上，$g_{f,\theta}$ 都在以该球中心投影为中心的一段固定长度区间上有共同正下界；其 $L^2$ 范数也一致有界。对所有 $|t|\le c_f$ 用 Cauchy–Schwarz，有
$$
               \int g_{A,\theta}(x)g_{D,\theta}(x+t)dx\ge c_f .
$$
两份位于 $u/R,v/R$ 的平滑点投影的内积至多 $C\epsilon_R^{-1}$，且仅在 $|\theta\cdot(u-v)-Rt|\le2R\epsilon_R$ 时可能非零（位移符号可反过来）。代入即为 (1)。例如由观测窗内 $D$ 的总加权质量 $O(LVh)$，(1) 还迫使许多实际中心参与；可以直接取一枚计数成功的原二色格对使用原三字符判号。任意预定的有限窗族也可先共同限在相应的好图、好方向上。
