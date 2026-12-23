# 精确分块的四次顶点与硬自旋的接触部分

研究零场、临界、三维最近邻 Ising 无限自由态。先取任意有限个不重复的格点，$X$ 表示它们的真实中心化自旋，$C=\mathbb EXX^{\mathsf T}$。可直接取无限态的有限边际。有限温度的有限能保证 $C>0$。以下代数也适用于关于整体变号对称、协方差正定并具有四阶矩的任意实向量。

## 一次或多次线性分块的精确变换

在实对称矩阵空间上定义三个双线性型。$B,D$ 为两组实二次系数，可有符号。
$$
 H_X(B,D)=2\operatorname{tr}(CB CD),\qquad
 L_X(B,D)=\operatorname{Cov}(X^{\mathsf T}BX,X^{\mathsf T}DX),
 \qquad K_X=H_X-L_X .                                               \tag{1}
$$
$H_X$ 是具有同协方差的高斯向量的二次涨落。$K_X$ 正是负四阶累积量与 $B\otimes D$ 的配对。以 $H_X$ 为内积，将 $K_X$ 表示成自伴算子 $T_X$。恒有 $T_X\le I$，因为 $L_X\ge0$。下面的下界将用到 $T_X$ 的负特征值。

设 $Y=P X+Z$，其中 $P$ 是任意实分块矩阵，$Z$ 为独立中心高斯，$C_Y=PCP^{\mathsf T}+N>0$、$N\ge0$。令 $S:B\mapsto P^{\mathsf T}BP$，视为两个高斯二次空间之间的线性映射。则
$$
            K_Y(B,D)=K_X(SB,SD),\qquad T_Y=S^*T_X S,\qquad
            \|S\|_{H_Y\to H_X}\le1 .                             \tag{2}
$$
第一式是独立高斯增量在四阶累积量中精确消失。为见收缩性，将 $B$ 在 $Y$ 空间写为 $C_Y^{1/2}BC_Y^{1/2}$，其平方 Frobenius 范数乘二即 $H_Y(B,B)$。拉回的矩阵是在两侧乘 $C^{1/2}P^{\mathsf T}C_Y^{-1/2}$ 及其转置，两者算子范数至多一。没有附加噪声时为等距嵌入。分块及独立高斯观察可连续进行任意有限次，拉回映射严格复合。若以均值为变量、将对数磁生成函数作 Legendre 变换，其四阶导数是 $K_X$ 在四条外腿独立乘 $C^{-1}$，因为零场三阶累积量消失。这个版本中的线性延拓就是 $CP^{\mathsf T}C_Y^{-1}$。式 (2) 因而给真实四阶热力学顶点的流，有限域外源只须在零点邻域定义。它不涉及把对数密度截断至四次的近似。[已有的源压相对传递](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-nonlinear-flow.md) · [已有的临界二次反馈及逆步骤](../../critical-3d-ising-spde/work/dynamic-renormalization.md)

对于硬自旋，所有对角 $D$ 都有 $X^{\mathsf T}DX=\operatorname{tr}D$，故 $T_XD=D$。令 $P_0$ 为关于 $H_X$ 投影到全部对角矩阵，则 $T_X$ 在此子空间上恒等，并保持其正交补。对实 $a$，令 $v=a^{\mathsf T}Ca>0$，$B=aa^{\mathsf T}/v$，$d=-\kappa_4(a\cdot X)/v^2$。$H_X(B,B)=2$。写
$$
 u=B/\sqrt2,\quad \eta=\|P_0u\|_{H_X}^2,\quad u_1=(I-P_0)u .
$$
由上述不变分解有
$$
 \frac d2=\eta+\langle u_1,T_Xu_1\rangle_{H_X},\qquad
 \eta=\frac{f^{\mathsf T}(C\circ C)^{-1}f}{v^2},\qquad
 f_x=(Ca)_x^2 .                                                     \tag{3}
$$
确实对角矩阵的 Gram 是 $2(C\circ C)$，而 $H_X(B,\operatorname{diag}w)=2\sum_xf_xw_x/v$。$C\circ C$ 为正定，因此 (3) 包括任意号的最优对角补偿。只投到一枚指定对角矩阵也有同样的二项分解。旧仓已提出对非负电荷的逆泡下界问题；(3) 识别了在精确四次流中要支付的有号余项。[正电荷逆泡问题](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-defect/work/allocation-row-budget.md)

## 在严格增长记录上定量定位抵消

假设 $p_*<3/2$，取 $3/2<a_0<3-p_*$。沿[严格记录 (8)](shell-thermal-response.md)同时有 $\chi_{2R}/\chi_R\ge 2^{a_0}$、$\chi_s\le C(s/R)^{a_0}\chi_R$ 于 $1\le s\le R$。特别地
$$
 J_R=\chi_R^2/R^3\longrightarrow\infty,\qquad
 B_R=\sum_{|x|_\infty\le R}G(x)^2\le C_{a_0} J_R.                 \tag{4}
$$
第一式也直接由所选历史最高点与固定倍率易感率比较得到 $\chi_R\gtrsim R^{a_0}$。第二式是按距离壳的磁平方和，指数 $2a_0-3>0$。固定磁盒 $A$ 和与它分离的另一宏观盒 $U$，两者的 $\ell^1$ 总直径小于 $R$。取 $a$ 为 $A$ 内非零非负固定平滑探针的格点权。采用有限向量 $X$ 时须包含这两盒。实际 $v\asymp R^3\chi_R$，对每个 $x\in U$ 都有 $(Ca)_x\asymp\chi_R$，由 (4) 的增长与 MMS 得到。令 $D_U$ 为 $U$ 的指标对角阵，定义
$$
 t=H_X(B,D_U)/H_X(D_U,D_U),\qquad B_1=B-tD_U .
$$
则 $t\asymp1/\chi_R$，且存在 $e>0$ 只依赖固定几何和记录，使
$$
 H_X(tD_U,tD_U)\ge 2e,\qquad
 K_X(B_1,B_1)=d-H_X(tD_U,tD_U),\qquad
 \|B_1\|_{\rm F}^2\le C/J_R .                                      \tag{5}
$$
第一式的分子 $H_X(B,D_U)^2\asymp\chi_R^2$。分母 $H_X(D_U,D_U)=2\sum_{x,y\in U}G(x-y)^2\asymp R^3 J_R$；上界来自 (4)，下界可留两个固定分离子盒，那里 $G\gtrsim\chi_R/R^3$。由投影及 $T_XD_U=D_U$ 得第二式。最后，$\|B\|_{\rm F}=\sum_x a_x^2/v=O(1/\chi_R)$，$\|tD_U\|_{\rm F}=O(R^{3/2}/\chi_R)$。

因此在全高斯反设下，$d\to0$，有如下明确的必要行为。
* $T_X$ 在垂直于 $D_U$ 的子空间中有一枚高斯归一的二次试验，其负四点型的 Rayleigh 商至多 $-c<0$。联系 (3) 亦可在全部对角的正交补中获得同一性质。
* 在普通对称矩阵 Frobenius 内积下，原 $-K_X=L_X-H_X$ 的最大特征值至少 $c J_R$。见证矩阵 $B_1$ 的所有非对角元均非负，它们是同一磁源的秩一耦合。对角反项只在远处的 $U$ 内支付。此结论同时适用于将算子限制到由这两个明确矩阵张成的二维空间。所需算子范数高于常数、沿所选记录至少为 $R^{2a_0-3}$ 量级。
* 反过来，若能在这些原模型尺度上把该类补偿试验的二次方差超出高斯值的部分统一上盖为 $o(J_R)\|B_1\|_{\rm F}^2$，则 (5) 给出一枚固定磁探针有正常数 Binder 子列。这个条件只限制产生抵消的热方向，避免假定完整四次顶点非负。单凭四点逐项的 Lebowitz 符号没有给出所需的有号比较。

两个相连的自旋已经说明完整非负性为何过强。若其两点为 $0<r<1$，取二次式 $X_1X_2-r(X_1^2+X_2^2)/(1+r^2)$，原方差为 $1-r^2$，匹配高斯方差为 $(1-r^2)^2/(1+r^2)$。临界最近邻格中也会出现微观负方向；(5) 要求它们对一个扩展到宏观且带远盒补偿的试验产生定量抵消。

上述精确流可以传递一个已有的正四次贡献。是否能对最近邻原模型的有号热涨落取得所需上界，仍需真实空间估计。在 $p_*=3/2$ 时 (4) 可损失发散因子，(5) 的固定角估计只在 $B_R/J_R$ 有界的记录上可用。有限商格的谱或一个独立平滑的宏观高斯密度单独均不提供此估计。

## 临界二次插入的配分函数

同一抵消也可在有限强度的实际插入中读取。这个表述用一枚正的局域质量反项使高斯参考可以跨过临界反馈。仍取上面的非负磁源与位于另一盒的对角 $D_U$，令
$$
 z=C^{1/2}a/\sqrt v,\quad J=C^{1/2}D_U C^{1/2},\quad
 M=C^{1/2}B_1C^{1/2}=zz^{\mathsf T}-tJ,\quad
 \eta_U=t\,z^{\mathsf T}Jz=t^2\operatorname{tr}(J^2) .
$$
这里 $\|z\|=1$，$0<\eta_U\le1$，$t\|J\|\le\sqrt{\eta_U}$。对自旋或匹配的高斯 $\phi$，令 $Z(s)$ 表示插入 $\frac{s}{2}[\phi^{\mathsf T}B_1\phi-\operatorname{tr}(C B_1)]$ 的期望指数。自旋项中 $D_U$ 的随机部分恒为零，两种模型各用自己的原态取期望；中心化常数相同。高斯在 $s=1$ 满足
$$
 Z_{\rm G}(1)=
 \frac{e^{-1/2}\exp\{\tfrac12\operatorname{tr}[tJ-\log(I+tJ)]\}}
      {\sqrt{\langle z,tJ(I+tJ)^{-1}z\rangle}}
 \asymp \eta_U^{-1/2}.                                               \tag{6}
$$
这是秩一行列式引理。分母的平方在 $[\eta_U/(1+\sqrt{\eta_U}),\eta_U]$ 内，指数中的迹介于零与 $\eta_U/2$。同一正下界给
$$
 \lambda_{\max}(M)\le1-\frac{\eta_U}{1+\sqrt{\eta_U}} .
$$
确实令 $c=\eta_U/(1+\sqrt{\eta_U})$，则 $\langle z,(I+tJ)^{-1}z\rangle\le1-c$，且 $[(1-c)I+tJ]^{-1}\le (1-c)^{-1}(I+tJ)^{-1}$，由秩一比较得结论。另有 $\operatorname{tr}(M^2)=1-\eta_U$。因此沿严格记录，对于某个固定 $s>1$ 仍有 $Z_{\rm G}(s)\le C$。可取 $1<s<1/(1-c_0)$，其中 $c_0>0$ 是上述谱余量在同一记录上的统一下界。中心化行列式中每一项 $-s\lambda-\log(1-s\lambda)$ 均受 $C_s\lambda^2$ 支付。

原态记 $Y=a\cdot X/\sqrt v$，具有实际自身规范 $\mathbb EY^2=1$。则 $Z_\mu(s)=e^{-s/2}\mathbb E e^{sY^2/2}$，其中 $d=3-\mathbb EY^4$。对所有有限零场铁磁图与非负源，都有统一比较
$$
 Z_\mu(1)\asymp d^{-1/4},\qquad
 \frac{Z_\mu(1)}{Z_{\rm G}(1)}\asymp
                  \left(\frac{\eta_U^2}{d}\right)^{1/4}.            \tag{7}
$$
以 $N(u)=u^2/2-\log\mathbb Ee^{uY}$ 记标量压差。Lee–Yang 乘积给 $N(u)=\sum_j[x_j-\log(1+x_j)]$，$x_j=p_j u^2/2$，$\sum p_j^2=d/3$，$\sup p_j\le\sqrt{d/3}$。由于 $x^2/[2(1+x)]\le x-\log(1+x)\le x^2/2$，
$$
 \frac{d\,u^4}{24(1+\tfrac12\sqrt{d/3}\,u^2)}
       \le N(u)\le\frac{d\,u^4}{24}.
$$
插入独立的一维高斯，$\mathbb E e^{Y^2/2}=(2\pi)^{-1/2}\int e^{-N(u)}du$。取 $u=v'd^{-1/4}$ 后两侧由有限正积分夹住，证明 (7)。任意固定 $s>1$ 则有
$$
 \log Z_\mu(s)\ge c_s/d-C_s.                                      \tag{8}
$$
相同积分在此多出 $\exp[(1-1/s)u^2/2]$，且乘上固定因子。取 $u$ 在 $[c_s' d^{-1/2},2c_s'd^{-1/2}]$，将 $c_s'>0$ 固定得足够小，正二次项就超过 $du^4/24+c_s''/d$。这同时给出 (8) 和实际驱动该下界的磁场窗口。上述有限图估计在固定探针、先作自由耗尽时直接传递。[秩一反馈与 Lee–Yang 系数](../../critical-3d-ising-spde/work/dynamic-renormalization.md)

对严格记录上使用的宏观磁盒，$d\ge c R^{-3}$。这是在正核 $-\kappa_4(a\cdot X,a\cdot X,\cdot,\cdot)$ 中仅留对角项 $2\sum_i a_i^2(Ca)_i^2$ 再除以 $v^2$。可在 $a$ 有下界的内小盒求和，此处 $(Ca)_i\gtrsim\chi_R$。因而 (8) 的辅助磁场在每站的绝对强度至多 $O_s((R^3\chi_R d)^{-1/2})=O_s(\chi_R^{-1/2})\to0$。强反馈引起的是集体变化，单点施场可以趋于零。

在 $\eta_U\ge e>0$ 的分支，沿一列尺度独立上盖 (7) 的真实插入相对参考的对数费用，即给出原 Binder 正下界。若采用该参考仍稳定的固定超临界强度，则全高斯会强迫对数费用至少为 $c_s/d-C_s$。因此一个可用于 Balaban 分块的目标是证明这种特定退火二次插入的分区费用有界，或其超临界代价为 $o(1/d)$。现有的逐磁源小场 Edgeworth 展开只控制有界规范源；(8) 中的规范源长到 $d^{-1/2}$。原秩一中间态的非高斯性本身也不能给这个代价上界。以上公式明确了强度窗口和归一，尚未建立原态的该项稳定性。

## 保持全协方差的软自旋轨道

以下先固定整张有限自由图。取原模型耦合矩阵 $J^{\rm I}$ 对称、对角为零，Ising 权为 $\exp(\tfrac12\sigma^{\mathsf T}J^{\rm I}\sigma)$；$C$ 必须是同一整图的零场协方差。令 $V_4(x)=\sum_i(x_i^2-1)^2$。对每个 $\lambda>0$ 存在唯一对称 $A(\lambda)$，使
$$
 d\mu_\lambda(x)=Z_\lambda^{-1}
    e^{\frac12 x^{\mathsf T}A(\lambda)x-\lambda V_4(x)}dx,qquad
                 \mathbb E_\lambda xx^{\mathsf T}=C.                \tag{9}
$$
它从匹配高斯连续通到原硬 Ising，且有两个有限图端点公式
$$
 \begin{aligned}
 A(\lambda)&=-C^{-1}+8\lambda I-96\lambda^2 C^{\circ3}
                         +O(\lambda^3) &&(\lambda\downarrow0),\\
 A_{ij}(\infty)&=J^{\rm I}_{ij}\quad(i\ne j),\qquad
 A_{ii}(\infty)=1-\sum_{j\ne i}J^{\rm I}_{ij}C_{ij}. &&
 \end{aligned}                                                       \tag{10}
$$
$C^{\circ3}$ 是逐项三次幂。中间的补偿耦合允许有号、长程。图固定时 $C>0$，$\log Z_\lambda(A)-\tfrac12\operatorname{tr}(AC)$ 对全部对称矩阵严格凸，Hessian 是非退化的二次统计量协方差。它亦为强制函数。确实每个单位对称方向 $E$ 均存在 $x$ 使 $x^{\mathsf T}E x>\operatorname{tr}(EC)$：有正特征值时取足够长的相应特征向量，负半定时取零。由单位球紧性，有限组有正测度的小球即可在所有方向提供统一的正余量。对配分积分只留其中一枚小球即得径向线性增长。于是极小点给 (9)，隐函数定理给光滑依赖。

零端在 $-C^{-1}$ 的小负定邻域内作单侧光滑隐函数展开，所有有限阶导数由 Gaussian 多项式矩控制。因 $C_{ii}=1$，$V_4=\sum_i(:x_i^4:+4x_i^2-2)$。先用 $8\lambda I$ 精确消去一阶二次混合。二阶时 $(\sum_i:x_i^4:)^2$ 在二次 Wick 空间中的投影恰为 $96\sum_{ij}C_{ij}^3:x_i x_j:$：在两组四腿之间选择三条配对，数目为 $\binom43^2 3!=96$。补偿二次矩即得 (10) 首式。对单位方差 $Y=a\cdot x/\sqrt v$，同一计算给
$$
             \left.\frac{d}{d\lambda}(3-\mathbb E_\lambda Y^4)
                         \right|_{0}
                   =24\sum_i(Ca)_i^4/v^2 .                          \tag{11}
$$
严格增长记录上，仅取前述分离小盒 $U$，(11) 已为 $\Omega(J_R)$。在有限外盒先耗尽至相应记录的实际二点精度即可保持这一结论。

在硬端置 $s=(2\lambda)^{-1}$，写 $y_i=x_i^2$、$\epsilon_i=\operatorname{sgn}x_i$。给定 $y$ 的符号律为耦合 $A_{ij}\sqrt{y_i y_j}$ 的 Ising 模型。径向权为以一为中心、方差 $s$ 的乘积高斯在正象限内乘
$$
 w_A(y)=\prod_i y_i^{-1/2}e^{A_{ii}y_i/2}\,
               Z_{\rm sign}\big((A_{ij}\sqrt{y_i y_j})_{i<j}\big).
$$
则 $s^{-1}(\mathbb E y_i-1)\to\partial_{y_i}\log w_A(\mathbf1)$，值为 $[-1+A_{ii}+\sum_{j\ne i}A_{ij}\langle\epsilon_i\epsilon_j\rangle_A]/2$；异点协方差趋相应符号二点。对 $A$ 在有界邻域，这些方程和其关于 $A$ 的导数都有关于 $s$ 的单侧光滑展开：在 $\mathbf1$ 的小盒内作 Taylor，外部由径向高斯尾支付，边界 $y_i^{-1/2}$ 可积。$s=0$ 时，异点方程对异点参数的 Jacobian 正定，因为全支撑符号律下不同二自旋 Walsh 单项式模常数线性无关；对对角参数导数为零。对角方程对对角参数导数为 $I/2$。故在 (10) 的显式解附近存在局部分支，由 (9) 唯一性便是原轨道。所有多项式矩都趋到同一有限图的真实 Ising 矩。这里不能只对某宏观边际拟合其协方差后就识别同一个最近邻硬端。

令 $\Pi_\lambda$ 为中心化 $L^2(\mu_\lambda)$ 中到全部中心化二次式的投影。微分 (9) 的约束，$\frac12[x^{\mathsf T} A'(\lambda)x-\mathbb E_\lambda x^{\mathsf T} A'(\lambda)x]=\Pi_\lambda(V_4-\mathbb E_\lambda V_4)$。于是原硬自旋缺口具有同二点轨道表示
$$
     d=\int_0^\infty \operatorname{Cov}_{\mu_\lambda}
         \big(Y^4,(I-\Pi_\lambda)(V_4-\mathbb E_\lambda V_4)\big)
                     \,d\lambda .                                   \tag{12}
$$
先在有界正区间积分，再用两端极限即得。固定图时强端的光滑 $s$ 展开也给被积式 $O(\lambda^{-2})$。初始局部四次顶点的物理系数按 (11) 有关维数。若要将 (11) 变为原态下界，仍须在随 $R$ 缩小的软端窗口证明统一的局部控制，并估计 (12) 其后的有号贡献。逐格固定 $C$ 清除了临界质量漂移，代价是须控制补偿耦合的空间范围；(10) 的有限图误差常数本身不足以交换体积极限和弱耦合极限。

## 从硬端起步的体积一致局域提取

另可在硬端做一次有统一常数的 Balaban 型积分。此处固定真实最近邻耦合 $J=J^{\rm I}$，对角取零，允许任意有限自由立方图。软测度采用 $\exp\{\frac12x^{\mathsf T}Jx-\sum_i(x_i^2-1)^2/(2s)\}$。本段不随 $s$ 强制全协方差固定。令 $\sigma_i=\operatorname{sgn}x_i$。当 $0<s<s_0(\beta_c)$ 时，符号的完整有效作用在指数中有形式
$$
 \begin{split}
  \mathrm{const}&+\sum_{j<k}\left[J_{jk}
       +\frac{s}{4}\{(J^2)_{jk}-3J_{jk}\}+s^2 B_{jk}\right]\sigma_j\sigma_k\\
   &-\frac{3s^2}{16}\sum_i\sum_{j<k<l\,\sim i}
      J_{ij}J_{ik}J_{il}\,\sigma_i\sigma_j\sigma_k\sigma_l
        +\sum_X R_X(\sigma_X).                                      \tag{13}
 \end{split}
$$
$B_{jk}$ 有统一上界且支持于原图距离至多三。可取常数 $m,C>0$，使
$$
       \sup_x\sum_{X\ni x} e^{m\operatorname{diam}(X)}
                        \|R_X\|_\infty\le C s^3                     \tag{14}
$$
在所有有限自由外图统一。第一枚不可吸收到常数与对耦合的校正，因而是系数明确的负号四自旋星项。下面直接推导它。

置 $u_i=|x_i|-1\in[-1,\infty)$、$q_{ij}=J_{ij}\sigma_i\sigma_j$、$h_i=\sum_jq_{ij}$。独立的基本径向律记为 $\rho_s(du)\propto e^{-(2u+u^2)^2/(2s)}du$。固定符号后，除去原符号作用，精确因子是
$$
  \prod_i \mathbb E_{\rho_s}e^{h_i u}
     \;\mathbb E_{\otimes_i\rho_{s,h_i}}\prod_{ij}(1+f_{ij}),\quad
 \rho_{s,h}(du)\propto e^{h u}\rho_s(du),\quad
 f_{ij}=e^{q_{ij}u_i u_j}-1 .                                      \tag{15}
$$
$|h_i|\le6\beta_c$。设 $z=(1+u)^2-1$，其基本密度为 $(1+z)^{-1/2}e^{-z^2/(2s)}$ 于 $z>-1$。在 $|z|<1/2$ Taylor 展开，余区有指数小的尾。对有界 $h$ 一致有
$$
 \log \mathbb E e^{hu}
  =\frac{s}{8}(h^2-3h)+s^2(c_1 h+c_2 h^2-h^3/32)+O(s^3).          \tag{16}
$$
$c_1,c_2$ 为固定数，保留它们只会改变 (13) 的常数与对项。具体而言 $\mathbb E u=-3s/8+O(s^2)$，$\operatorname{Var}u=s/4+O(s^2)$，$\mathbb E u^3=-15s^2/32+O(s^3)$，故三阶累积量为 $-3s^2/16+O(s^3)$。四阶累积量的 $s^2$ 项由 Gaussian 四矩消去。在 $z$ 中展开到五次，奇高斯矩为零，六次绝对矩 $O(s^3)$，给出了完整的有界 $h$ 余项。于是 $\sum_i h_i^2$ 的非平凡项都是两臂之间的对作用，而 $\sum_i h_i^3$ 的三条不同臂给系数 $-6s^2/32$ 的四点星。

为计算第二因子的对数，将相连的非空边集 $E$ 作为聚合物，活度是 $\mathbb E\prod_{e\in E} f_e$，相容性为顶点不交。$|2u+u^2|\ge|u|$；对固定 $A,k$ 有 $\mathbb E_{\rho_{s,h}} |u|^k e^{A u^2}\le C_{A,k}s^{k/2}$，由基本律在 $[-\sqrt s,\sqrt s]$ 的归一化下界和尾界即可。逐边用 $|f_{ij}|\le C|u_iu_j|e^{C(u_i^2+u_j^2)}$，度数至多六，故上述活度由 $(Cs)^{|E|}$ 支配。含规定站的 $n$ 边相连集数至多 $C_0^n$，可用双遍历行走编码。固定 $m>0$ 后缩小 $s_0$，依顶点不交的硬核展开得对数势绝对可和，亦可额外支付 $e^{m|E|}$。活度通过 $h_i$ 还依赖边端的所有最近邻，故势的支撑扩大一层；常数与指数直径范数不变。[Kotecký–Preiss 聚合物定理](https://doi.org/10.1007/BF01211762)

单键需再读一阶。由 (16)，$\mathbb E_{h_i}u_i=s(h_i/4-3/8)+O(s^2)$，$\mathbb E_{h_i}u_i^2=s/4+O(s^2)$。其活度为
$$
 s^2\big[q_{ij}(h_i/4-3/8)(h_j/4-3/8)+q_{ij}^2/32\big]+O(s^3).
$$
$q_{ij}h_i h_j$ 展开后两枚中心自旋各平方一次，只余两根外臂；其余项也至多为对项。两条不同相邻边的活度为 $O(s^3)$，因为两枚外叶各有均值 $O(s)$、共同点二矩 $O(s)$，Taylor 余项的总度数至少六。两枚单键聚合物的乘积为 $O(s^4)$。对总边数至少三的其余对数展开，用上述绝对可和大项在某个固定小 $s_0$ 计数，再提出 $(s/s_0)^3$，得到 (14)。合并 (16) 及单边的显式项即证 (13)。

这里确立的是临界硬自旋周围径向自由度的受控局域步骤。在 (13) 减去完整的符号势校正可精确恢复原符号边际；若只操作配对与首个四自旋星，尚有 (14) 的每站余项。该强端坐标与 (9) 分工不同：前者给体积一致的空间展开，后者给整条精确协方差轨道。将两者合用需要控制在 (9) 中维持 $C$ 的耦合沿空间分块的变化。每站 $O(s^3)$ 的作用上盖不能直接换算成尺度无关的 Binder 下界。

## 软幅度与原线性场的完全识别

给 (13) 的软权减去 (15) 的完整对数校正（常数任取），则符号边际逐构形等于原来的 Ising 律。该校正是指数直径可和的符号相互作用，(13)–(14) 给出其前两阶。给定全部符号的径向律仍为 (15) 中的实际弱耦合径向系统。令 $m_i(\sigma)=\mathbb E(|x_i|\mid\sigma)$。对所有有限体积、所有符号背景、充分小的 $s$ 有
$$
       |m_i-1|\le C\sqrt s,\qquad
       |\operatorname{Cov}(u_i,u_j\mid\sigma)|\le C s e^{-c|i-j|_1}.
                                                                    \tag{17}
$$
为见第二式，可在径向配分函数中加任意逐点复源 $v_i u_i/\sqrt s$，$|v_i|\le v_0$。$v_0$ 取足够小且固定时，各独立站生成函数距一不超过 $1/2$，归一化后的复矩绝对值仍满足 (15) 以下的统一矩界。故相同对数簇界在此多圆盘成立。偏导 $\partial_{v_i}\partial_{v_j}$ 只保留同时触及两站的相连项，其直径至少 $|i-j|_1$；单点项在 $i=j$ 亦有固定上界。Cauchy 估计给 (17)，一次导数给均值界。同样，将远于 $i$ 的符号改变，保留的一次导数项若变化必有支撑延伸到改变处。因此 $m_i$ 有指数衰减的空间依赖，极限可在有限边缘精度下取到。

定义 $z_i=x_i/m_i(\operatorname{sgn}x)$，这是每个符号象限内的正对角线性变量替换，可逆且保号。$\mathbb E(z_i\mid\sigma)=\sigma_i$。由 (17)，对固定非负原磁化探针 $a$，
$$
 \frac{\mathbb E\big[(\sum_i a_i(z_i-\sigma_i))^2\big]}
      {\operatorname{Var}(\sum_i a_i\sigma_i)}
   \le \frac{Cs\|a\|_2^2}{a^{\mathsf T}Ca}
   \le C_a s/\chi_R\to0 .                                         \tag{18}
$$
最后一步取原模型自由耗尽后和标准宏观探针，分母用原方差。任一固定组有号光滑探针的差，以相同参考方差归一时也在 $L^2$ 趋零。先固定 $R$ 耗尽自由盒再取尺度极限，或逐有限探针采取使误差趋零的自由盒列；(14)、(17) 对这些体积一致。于是取任一充分小的**固定正** $s$，此连续标量模型的普通线性磁读数和目标硬自旋有相同的标度子列律。模型含已提取的符号反项及局部幅度校准，不能将裸最近邻标量 $\phi^4$ 的定理直接套到它。已有 SPDE 工作以本地高斯升维得到另一种连续化；这里明确保留四次单站势周围的硬端空间展开。[原辅助场与物理磁化](../../critical-3d-ising-spde/work/lattice-langevin.md)

## 首个补偿耦合的体积一致平方和

完整二点匹配 (9) 在硬端的反问题有一个统一的稳定性输入。一般有限零场 Ising 图最大度和每条耦合绝对值均有固定上界。有 $c>0$ 依赖这两个上界，使对**所有**实的异点对系数成立
$$
   \operatorname{Var}\Big(\sum_{i<j}b_{ij}\sigma_i\sigma_j\Big)
                         \ge c\sum_{i<j} b_{ij}^2 .                  \tag{19}
$$
先将顶点独立标记为一或零，开率取常数 $1/2$。保留所有已标一且其邻点全标零的顶点 $I$。这是独立集，每个互异非邻点同时被保留的概率有统一正下界。给定补集自旋，$I$ 中二态独立，条件方差有统一正下界。两个不同保留站的中心化自旋乘积互相正交，二次单项式的系数仍恰为 $b_{ij}$。条件方差保留这部分，再平均随机集即控制全部非邻点对。对于邻点边，在以原边为顶点的冲突图上使用同一抽法，凡两边共享端点或有原边连接其端点即冲突。此图度数受原度数控制，所得诱导匹配中的每条原边有固定概率入选。给定其它所有自旋，各选中二聚体独立，内部四种符号取值都有共同正概率下界。将 $\sigma_i\sigma_j$ 对模常数和两枚单自旋作正交投影后取余量，其条件平方范数有正下界，因为在四点均匀计数测度下该 Walsh 单项式本已正交。其它原单项式在此二聚体中至多出现一次，故投到该余量的系数恰为 $b_{ij}$。再平均匹配即控制全部邻点对。两部分取半和证明 (19)。同样的独立集证明 $C\ge c'I$，用一阶条件涨落即可。

现取偶周期立方格、边长至少六，$J_{ij}=\beta_c$ 于最近邻。以 $s=(2\lambda)^{-1}$ 从硬端向外移动，也允许在 (9) 中采用下述等价的目标协方差
$$
      C_s=(1+\alpha s)C-\alpha s I,\qquad
      d_0=1-6\beta_c G(e_1),\quad r=d_0/4-3/8,\quad
      \alpha=2(r+6\beta_c/4).                                      \tag{20}
$$
$C_s$ 的对角仍是一。由 (19) 后的单磁下界，对充分小的 $s$，全体有限环面上统一有 $C_s>0$。乘标量并加对角常数保留红外二点的形状。对每个固定环面，(9)–(10) 的存在和硬端隐函数证明逐字适用。记此时所需的异点耦合为 $A_s$，带点为 $s=0$ 处向右导数，$\Delta$ 为六邻和减六倍恒等。存在只依赖耦合上界的 $C_0$，使
$$
 \sum_{z\ne0}|\dot A_{0z}+B_{0z}^{\rm loc}|^2\le C_0,\qquad
       B_{ij}^{\rm loc}=2r J_{ij}+(J^2)_{ij}/4 \quad(i\ne j).       \tag{21}
$$
特别地，这给出保持宏观两点形状所需的所有新增长程耦合的一阶平方预算。

证明先在固定环面取硬端展开。对角 $d_0$ 将 (16) 中均值的一阶系数 $-3/8$ 改为 $r$，方差仍为 $s/4$。因此符号边际在初态的总对耦合导数为 $\dot A_{ij}+B_{ij}^{\rm loc}$；对角耦合的一阶变化在此阶只生成常数。给定符号时的场和条件协方差的一阶式是
$$
 \mathbb E[x\mid\sigma]=\sigma+s P\sigma+O(s^2),\quad
   P=r I+J/4,\qquad
 \operatorname{Cov}(x_i,x_j\mid\sigma)=s\,\mathbf1_{i=j}/4+O(s^2).
$$
可直接在 $y_i=x_i^2$ 的定维高斯径向积分中取导数；不同站的径向协方差从二阶开始。用 $L^{\rm I}_{ij,kl}=\operatorname{Cov}_{\rm I}(\sigma_i\sigma_j,\sigma_k\sigma_l)$ 表示全部无序异点对的真实 Fisher 矩阵。全协方差导数等于符号边际的响应、$PC+CP$ 及 $I/4$ 的和。平移不变性和 $J=\beta_c(\Delta+6I)$ 给，在每个异点对上
$$
 \sum_{k<l}L^{\rm I}_{ij,kl}(\dot A_{kl}+B_{kl}^{\rm loc})
                       =-\tfrac12\beta_c(\Delta G)(i-j).
$$
(20) 的标量选择恰消去了无导数的 $C$ 分量。零动量处 $\widehat\Delta=0$；非零动量的经典格点红外界使 $|\widehat\Delta(k)\widehat G(k)|\le C$ 对体积一致。有限 Fourier 求和得到 $\sum_z |\Delta G(z)|^2\le C$。由 (19)，$\|(L^{\rm I})^{-1}\|_{2\to2}\le c^{-1}$，故异点配对向量的平方和至多 $C$ 乘顶点数。耦合解的唯一性保留所有平移，除以顶点数并处理无序对的因子二即为 (21)。[反射正环面的红外界，式 (5.9)](https://arxiv.org/html/1912.07973v4#S5.SS2)

(21) 只使用硬端原测度的局域性，平方和容许非局部尾。要在一段固定的软尺度区间迭代，需进一步控制补偿耦合的空间尾及各中间测度的稳定性。单独的 $\ell^2$ 上界尚不能作指数直径的聚合物输入。该环面结论也没有把固定展弦比的环面磁化与无限自由态磁化等同。

## 校准轨道的符号检验

全协方差固定并不足以让 (12) 的被积式在所有有限铁磁图恒取正号。一只四叶星可在立方格的一张面内作为原最近邻子图，所有边取同一 $J>0$，探针是五站自旋之和。以下只检验一般单调性，所用温度与三维临界点分开。

记 $q=\tanh J$，在硬端令 $\tau_i=\sigma_0\sigma_i$ 为四个独立均值 $q$ 的符号，$T=\sum_i\tau_i$、$S=(T^2-4)/2$、$V=\mathbb E(1+T)^2=5+8q+12q^2$。沿 (9) 不改变目标 $C$，在 $s=(2\lambda)^{-1}=0$ 向软端求导。由上节径向一阶式，中心漂移对角系数为 $r_0=-1/8-Jq$，叶上为 $r_1=-1/8-Jq/4$。异点校准导数使符号边际的中心化 score 形如 $a(T-\mathbb ET)+b(S-\mathbb ES)$，系数由
$$
 \operatorname{Cov}\big((T,S),(T,S)\big)\binom{a}{b}
 =-\binom{4[(r_0+r_1)q+J(2+3q^2)/4]}{6[2r_1q^2+Jq/2]}
$$
唯一确定。用 $T=2k-4$ 的二项权 $\binom4k(1+q)^k(1-q)^{4-k}/16$ 求和得
$$
 a=\frac{(2q^2+1)(2Jq^2-2J+q)}{4(1-q^2)^2},\qquad
 b=-\frac{q(2Jq^2-2J+q)}{4(1-q^2)^2}.
$$
若 $Y=\sum_i x_i/\sqrt V$，则
$$
 \left.\partial_s\mathbb E Y^4\right|_{0}
 =V^{-2}\left\{4\mathbb E[(1+T)^3(r_0+J+(r_1+J/4)T)]
      +15V/2+\operatorname{Cov}((1+T)^4,aT+bS)\right\}.
$$
前三次漂移与 $sI/4$ 条件径向方差分别给前两项。取 $J=7\log(2)/2$，$q=127/129$，代入上式恰为
$$
              \frac{108402139136\,J-289764441033}{7151532336027}<0.
$$
故稍向软端移动时 Binder 增大；从高斯端沿 $\lambda$ 增大时 (11) 也给严格增大。任何令全部硬图沿整条路径的 Binder 单调增加的论证均漏掉了实际补偿的反向区间。另在三站自由链有 $C_{13}=C_{12}C_{23}>0$ 而 $(C^{-1})_{13}=0$；(10) 给 $A_{13}(\lambda)=-96\lambda^2C_{13}^3+O(\lambda^3)<0$。因此即使硬端只含同号最近邻键，也须对中间补偿的负耦合另作处理。
