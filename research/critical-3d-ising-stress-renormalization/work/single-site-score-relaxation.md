# 单点磁得分的五次改进与全部体白涨落的消去

从[三次单点得分](cubic-score.md)取 $P_x=H_{P,x}(\sigma_x-m_x)$，$H_P=1+cs_x^2>0$，$m_x=\tanh(\beta_c s_x)$，$w_P=H_P(1-m_x^2)$，原律为无限体积临界自由态。写 $\partial_x$ 为原自旋多重线性函数在本站两种符号下的半差，它不读本站。一个有限程奇单点得分写为 $U_x=H_x(\sigma_x-m_x)$，$H_x$ 不读 $x$。其真实平均摘腿荷为 $q(U)=\mathbb E[H_0(1-m_0^2)]$，体涨落形式为 $\Gamma(U,V)=\sum_y\mathbb E U_0V_y$。有限程和条件中心化使此和只有有限项。

[三次刚性](cubic-score-rigidity.md)给单位荷三次得分以统一正的最小体方差。升到**五次**已经能严格降低此最小值，升到**七次**还能再次严格降低。通过反复作用同一个局部生成元，可以取得 $q(U_n)=1$、真实一次 Wick 总系数 $\lambda(U_n)=0$、$\Gamma(U_n)\to0$ 的有限次单点条件中心多项式。将次数随网格足够慢地提高后，所得同一原格局部力在每条实际磁子列保留全部平移接触，其普通方差为 $o(R^5\chi_b/b^5)$。四次力在该单位中的整项非退化白涨落可由带符号磁响应趋零的局部改进消去。

## 增加两次的严格改进

对给定单位荷 $U$，设 $g_x=\partial_x\sum_y U_y$，只对真正读取 $x$ 的有限多个锚求导。真实单点 DLR 给任意局部偶 $a$（不读 $x$）的恒等式
$$
  q(Pa)=\mathbb E[w_P a],\qquad
  \Gamma(U,Pa)=\mathbb E[w_P a g_0].
$$
把 $c_U=\mathbb E[w_P g_0]/\mathbb Ew_P$ 从 $g_0$ 中减去，并令 $V_x=P_x(g_x-c_U)$。此槽零荷，并有
$$
  \Gamma(U,V)=\mathbb E[w_P(g_0-c_U)^2]>0.                             \tag{1}
$$
严格性如下。若 $g$ 恒为常数 $s$，正概率的局部符号型给每个足够大周期格上的逐构形等式 $\sum_x U_x=sM$，$M=\sum_x\sigma_x$（奇性消去常数项）。在该环面原律对 $M$ 取协方差，每体积即 $q_{\rm per}(U)=s\chi_{\rm per}$。左侧在穷尽后趋于一，右侧中 $\chi_{\rm per}\to\infty$，因为每个固定盒的正二点和收敛到原无限态且 $\chi_l\to\infty$。临界唯一性使周期局部矩与原自由态相同。这排除所有 $s$。按真实体方差的 Schwarz 有 $\Gamma(V,V)>0$；取 $U'=U-\Gamma(U,V)V/\Gamma(V,V)$ 便精确降低 $\Gamma(U,V)^2/\Gamma(V,V)$。$g_x$ 的总磁次数至多 $\deg U-1$，所以 $\deg U'\le \deg U+2$。取三次类的最优立方标量作起点即得五次，随后给七次并再次比前一只五次槽严格降低。后一比较针对已构造的五次槽。给定固定半径的最优者也可作相同的一步改进。整个步骤只需有限个原临界矩；立方对称、奇性和单点摘腿均保留。

## 一只可逆原格生成元及其磁谱

在大周期格 $\Lambda$ 上置
$$
    A f=\sum_{x\in\Lambda} H_{P,x}(I-\mathbb E_x) f
       =\sum_{x\in\Lambda} P_x\partial_x f,qquad M=\sum_x\sigma_x .
$$
$A$ 在原 Gibbs 普通内积下为非负自伴算子，$\mathbb E_x$ 对除 $x$ 外自旋作条件化。一个局部多项式经一次 $A$ 至多升两次，读取多一层。对任意一元实多项式 $p$，从
$$
 U_x(p)=P_x\partial_x[p(A)M]
$$
得到单点条件中心的标量。虽然写了全格的 $M$，只有距 $x$ 至多 $\deg p$ 的初始磁根可在求导后留下；最终读取半径至多 $2\deg p+1$，磁次数至多 $2\deg p+3$，与环面大小无关。按相同有限展开即可直接放在无限原态。

设 $\nu_\Lambda$ 为 $A$ 在 $M$ 上的谱测度乘 $\lambda/|\Lambda|$。谱定理和单点 DLR 逐格给
$$
 q_{\Lambda}(U(p))=\int p\,d\nu_\Lambda,qquad
 |\Lambda|^{-1}\operatorname{Var}_\Lambda\sum_x U_x(p)
                 =\int\lambda p^2\,d\nu_\Lambda ,
$$
因为 $\sum U_x(p)=A p(A)M$ 且 $\langle M,A f\rangle=\sum_x\mathbb E[w_{P,x}\partial_x f]$。固定 $p$ 取环面穷尽，两量都是有限程局部矩，收敛至原态的 $q,\Gamma$。各 $\nu_\Lambda$ 还有共同的小正指数矩：对单根 $\sigma_0$ 展开 $A^k\sigma_0$，在第 $j$ 次最多有 $2j+1$ 个非零求导指标，每次乘固定 $P_x$ 在 Walsh 系数绝对和至多花固定常数。故系数和上盖 $C^k k!$，再对所有根求一次导数的绝对和至多多花 $2k+1$。按 $\langle M,A^{k+1}M\rangle/|\Lambda|$ 用平移和上一恒等式计量，便得 $\int\lambda^k d\nu_\Lambda\le C_0 C_1^k k!$，包括周期同点约平方。局部矩收敛与指数矩确定性给唯一极限 $\nu$，总量为 $\mathbb E w_P>0$，上述两个谱公式在其上成立。

## 零频附近的原格下界

对 $t>0$ 定义 $f_t(\lambda)=t\lambda/(1+t\lambda)$。在周期格上用间隔两层的边长 $l$ 立方占据固定比例体积，只保留这些立方内的单点更新，得 $0\le A'\le A$。逆算子的次序给 $f_t(A)\ge f_t(A')$。给定块外后，各块条件独立，$A'$ 是各块在真实边界下的独立热浴生成元之和。给定任一边界，单块不可约；对固定 $l$，有限多个符号型使单块谱隙的最小值 $a_l>0$。在块上给定边界减去均值的磁化 $M_D-\mathbb E_\eta M_D$ 属于该块的非常数子空间，不同块的这些子空间正交且各自在 $A'$ 下不变。于是
$$
 \int {t\over1+t\lambda}\,d\nu_\Lambda
  =|\Lambda|^{-1}\langle M,f_t(A)M\rangle
  \ge {t a_l\over1+t a_l}\,|\Lambda|^{-1}
                                      \sum_D\mathbb E\operatorname{Var}_\eta M_D .
$$
先取环面穷尽，右侧每块条件方差的期望按固定 $l$ 的局部边界函数收敛。[真实边界磁方差下尾](conditional-block-moment.md)给 $\mathbb E\operatorname{Var}_\eta M_D\ge c l^3\chi_l$。再令 $t\to\infty$、$l\to\infty$，得到
$$
                 \lim_{t\to\infty}\int(\lambda+t^{-1})^{-1}d\nu=\infty . \tag{2}
$$
这一证明也容许 $\nu$ 在零点有原子。环面只用于计算固定局部函数，(2) 用原临界态的实际条件磁方差支付。

令 $p$ 逼近 $(\lambda+t^{-1})^{-1}$。对每个固定 $t$，多项式在 $L^2((1+\lambda)d\nu)$ 稠密：任何正交函数乘该测度的 Fourier–Laplace 变换在零点邻域解析，全部导数为零使此有限有号测度为零。于是可同时逼近 $\int p\,d\nu$ 与 $\int\lambda p^2 d\nu$。目标函数的后者不大于前者，故归一到 $q=1$ 后其方差可任意接近不超过 $[\int(\lambda+t^{-1})^{-1}d\nu]^{-1}$ 的值。(2) 证明存在 $\Gamma(U(p_n))\to0$ 的多项式链。也可逐个 $n$ 用 $\deg p\le n$ 的 Hankel 矩阵在 $q=1$ 下直接最小化；所得极小值单减至零。所有输入矩均由 $A^j$ 的有限运算给出。

## 精确调回 Wick 一次荷与完整磁接触

对任意局部奇多项式 $U$，其真实一次 Wick 系数总和严格为
$$
 \lambda(U)=\sum_z\mathbb E[\partial_z U]=\Gamma(U,E),\qquad
 E_x={\sigma_x-m_x\over1-m_x^2}.
$$
第一式由原累积量 Wick 展开直接得到：每个原多重线性单项使其一根留下，系数为其余根的原矩；第二式逐点单根条件摘腿。故 $|\lambda(U)|^2\le\Gamma(U)\Gamma(E)$。固定选 $P,D$ 中的线性组合 $V_0$ 使 $q(V_0)=0,\lambda(V_0)=1$，其存在性由[两荷行列式](scalar-mixing.md)给出。对上节每个归一 $U(p_n)$ 减 $\lambda(U(p_n))V_0$，即得 $U_n$，严格有 $q(U_n)=1,\lambda(U_n)=0$，且 $\Gamma(U_n)^{1/2}\le[1+\sqrt{\Gamma(E)\Gamma(V_0)}]\Gamma(U(p_n))^{1/2}\to0$。

取[齐次四次力](quartic-translation-force.md)的同一光滑环核和已定标半径 $b=\lfloor R^{27/29}\rfloor$，$d_{b,x,i}=\sum_v k_{b,i}(v)\sigma_{x+v}$，$V_b=\mathbb E d_{b,0,1}^2\asymp\chi_b/b^5$。对每个固定 $n$，从足够细的网格起平滑腿与 $U_n$ 的读取星分离。定义 $J_{R,n}(h)=R\sum h_i(x/R)U_{n,x}d_{b,x,i}$。[三次稿的原条件替换](cubic-score.md)只用 $q=1$、$w=(1-m^2)H$ 有界且固定程，其块冻结证明对每个 $U_n$ 适用，常数可依 $n$；故给任意位移和全部固定磁窗的标量平移 Ward，含重叠窗。[介观白极限稿](mesoscopic-score-white-limit.md)的指定条件根证明给 $\operatorname{Var} J_{R,n}(h)/(R^5V_b)\to\Gamma(U_n)\int |h|^2$。这些固定阶、固定支撑估计的常数只依力槽与测试的有限阶半范数，二阶涨落用磁切线紧性与聚类，所有子列极限的系数相同。按阶段慢取 $n=n(R)\to\infty$，使 $2\deg p_n+1=o(b)$，使每个固定磁阶通过原格误差界，并使归一方差趋零。可先对标准紧支盒的一组稠密测试及共同半范数误差估计取对角；二阶涨落估计中的局部权平移误差由 $\|h\|_{C^1}$ 控制，主项是 $\int|h|^2$。该同一选择保留任意固定紧支光滑测试。于是
$$
 \mathbb E[J_{R,n(R)}(h)P(X_R)]
   =\mathbb E[(\mathcal L_hP)(X_R)]+o(1),\qquad
             \operatorname{Var} J_{R,n(R)}(h)=o(R^5V_b).
$$
两式均用原磁场方差规范。直接从原齐次四次力减去这只局部力，所得改进对所有这些实验的有号混合响应趋零，并在 $R^{5/2}\sqrt{V_b}$ 单位吸收原四次力的完整白涨落。改进允许较高自旋次数，当前方差估计只在所标普通涨落单位给出。把余下的有号平移响应写成同一局部对称应力的散度，仍需应变区传输。
