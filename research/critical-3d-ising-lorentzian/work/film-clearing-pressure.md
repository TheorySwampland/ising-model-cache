# 清除原无源分量时的薄膜压强

令 $B=\Gamma\times C_n$，其中 $\Gamma$ 是有限自由方格截面，$\widetilde B=\Gamma\times C_{2n}$ 为时间二重覆盖，取零场正耦合。对底图任一诱导余图 $D$，记 $\widetilde D$ 为其原像，$m_x(D)=G_{\widetilde D}(x^+,x^-)$，$x^\pm$ 为同一底点的两份提升，不在 $D$ 的点取零值。将记号置为
$$
                   \Phi(D)= Z_{\widetilde D}/Z_D^2,\qquad
                   d(B)=-\log\Phi(B)\ge\log P_\Gamma(n).
$$
$P_\Gamma(n)=\operatorname{Tr}e^{-nH_\Gamma}$ 按原最大转移本征值归一。各图的 $Z$ 都去掉独立自旋数。从真实双真空热迹关系有 $0<\Phi(D)\le1$、$\Phi(\varnothing)=1$。[奇时间分量与反足源，式 (1)、(3)](film-pressure-bound.md)

## 在同一普通双真空中按时钟揭示

在 $D$ 的两个独立无源电流并图中记 $C_x$ 为 $x$ 的完整分量。直接有
$$
               E_D^{00}\Phi(D-C_x)=\Phi(D)[1+m_x(D)].             \tag{1}
$$
事实上按 $C_x$ 的时间接缝总电流奇偶分开。给定该完整分量的内部记录，余图为独立的两真空；余图中所有分量的接缝奇偶都为零的概率恰是 $\Phi(D-C_x)$。若 $C_x$ 自身为偶，其贡献为 $\Phi(D)$；若为奇，(3) 的单根情形给 $\Phi(D)m_x(D)$。这也包括 $\widetilde D$ 本已断成两张的情况。

在 $B$ 一次抽两份普通无源电流，每个顶点置独立的单位速率 Poisson 时钟。一个尚未揭示的点 $x$ 首次被敲响时，揭示并删除其完整 $C_x$。所得 $D_s$ 的跳跃律就是 (1) 的逐余图律；给定过去揭示的分量及其时间，剩余各点在此前都没有响过，其钟的未来仍独立，剩余两份电流仍是余图上的真正无源电流。将 (1) 除以 $\Phi(D)$ 后用 $\log y\le y-1$，
$$
  d(B)\le \int_0^\infty E\sum_{x\in D_s} m_x(D_s)\,ds .           \tag{2}
$$
这是对 $\log\Phi(D_s)$ 的有限图生成元积分。先积到截止时间，再用有限图上的有界性和几乎必定有限时清空取极限。右侧由 $E|D_s|\le |B|e^{-s}$ 保证有限，因为仍未清除的每个点自身尚未响钟。可任取确定的各点非负有限速率，将积分项相应乘各自速率。仅在同一整道接缝的顶点置钟也足够，此时最后的两份提升图虽可非空，却已互相断开，末态 $\Phi=1$。更一般可依已揭图选择下一个点，直至余图无奇圈；在一步期望的对数增量上盖 $\log(1+m_x(D))$ 即得离散版。

式 (2) 的过程还给同一余图的真正磁协方差以准确漂移。在删点行列补零的约定下，
$$
        \frac{d}{ds} E G_{D_s}(u,v)
                =-E\sum_{x\in D_s}G_{D_s}(u,x)G_{D_s}(x,v).
$$
因而给同一个固定底图子集 $U$ 时钟时，其压缩正算子满足 $E G_{D_s,UU}\preceq G_{B,UU}(I+sG_{B,UU})^{-1}$。可由矩阵 Jensen 和对逆矩阵的微分直接证明，正定性先在有限时刻利用原图尚无钟的正概率；右边的一次积分又由相应的对数行列式控制。式 (2) 中出现的磁腿在**余图的两份提升之间**，这个底图压缩界尚未给它同样的上盖。[普通清除的协方差漂移 (2)](volume-mask-prediction.md)

## 连续接合两张膜的真实磁场

从两个互不相连的 $B$ 和一个 $\widetilde B$ 分别出发，在每对同底点的两自旋之间加入强度 $\lambda\ge0$ 的铁磁耦合，记配分为 $Z_{\rm b}(\lambda),Z_{\rm c}(\lambda)$。相应的局部两自旋乘积均值记作 $m_{\rm b}(x,\lambda),m_{\rm c}(x,\lambda)$。则
$$
      d(B)=\int_0^\infty\sum_{x\in B}
                    [m_{\rm c}(x,\lambda)-m_{\rm b}(x,\lambda)]d\lambda,
         \qquad m_{\rm c}(x,\lambda)\ge m_{\rm b}(x,\lambda).       \tag{3}
$$
在 $\lambda\to\infty$ 两图都只保留每对层自旋相等的配置，权重相同。有限图配分之比故趋一；求对数导数得积分。对正号，将两枚自旋的乘积记作 $\tau_x$。$Z_{\rm b}(\lambda)$ 的原重叠律相对于 $\lambda=0$ 增加了普通场 $\exp(\lambda\sum_x\tau_x)$，其 FKG 格条件保留。到 $Z_{\rm c}(\lambda)$ 的相对密度仍是负重叠域中没有奇对换 FK 圈的概率，是 $\tau$ 的递增函数。与 $\tau_x$ 作正关联即得。(3) 也可只在一道完整时间层的配对点加 $\lambda$；令其相等同样抹去两图之间的对换。[二覆盖重叠律 (6)](film-pressure-bound.md)

给底图两份 $\lambda=0$ 的普通无源电流，仍以 $C$ 记各总分量、$w(C)$ 记时间奇偶。如果钟或耦合只放在 $U\subset B$ 上，令 $a_C=|C\cap U|$。在 $\lambda$ 下两图的相对配分更精确为
$$
   \frac{Z_{\rm c}(\lambda)}{Z_{\rm b}(\lambda)}
     =\frac{E^{00}\prod_C\big[\cosh(\lambda a_C)
                 {\bf1}_{w(C)=0}+\sinh(\lambda a_C){\bf1}_{w(C)=1}\big]}
                         {E^{00}\prod_C\cosh(\lambda a_C)} .         \tag{4}
$$
对各新增键展开 $\cosh\lambda(1+\tanh\lambda\,\sigma_{x^+}\sigma_{x^-})$。真实 $\widetilde B$ 上选中的底点在各分量要满足反足标记的源奇偶；两独立 $B$ 上同一条件换成每分量偶数个。求和各点的两种选择即得 (4)。当 $U$ 为整道接缝，每个奇分量 $a_C\ge1$。界限 $\lambda\to\infty$ 可同有限图上的直接接合比较。

## 无限展开中的反对称易感率有可积的尺度平均

在普通 $\mathbb Z^3$ 上取两层自旋，相同的正原耦合 $\beta_c$ 并加入同位层间键 $\lambda$。取零场自由极限。置
$$
       \phi_x=(\sigma_x^{(1)}-\sigma_x^{(2)})/\sqrt2,\qquad
             K_\lambda(x)=\langle\phi_0\phi_x\rangle .
$$
这个量非负，因为在 $\tau_0=\tau_x=-1$ 的记录上，它给负域内 $2\beta_c$ 铁磁两点的两倍，其余条件值为零。其易感率对每个 $\lambda>0$ 满足
$$
                    \chi_-(\lambda)=\sum_x K_\lambda(x)
                                              \le 1/(2\lambda).    \tag{5}
$$
在任一有限图先独立取两层的零场相同自旋分布 $\nu$，再加全部层间键。对实向量 $h$，有
$$
 \int d\nu(s)d\nu(s')\,e^{-\lambda\|s-s'-h\|_2^2/2}
 \ \le\ \int d\nu(s)d\nu(s')\,e^{-\lambda\|s-s'\|_2^2/2}.
$$
对 Gaussian 核 Fourier 反演后，其权是非负的 $|\widehat\nu|^2$ 乘 Gaussian，平移只增加模为一的相位。展开 $h$ 得加入层间键后的 $\langle e^{\lambda h\cdot(s-s')}\rangle_\lambda\le e^{\lambda\|h\|^2/2}$。这给任意线性方向的 $\phi$ 的方差上界 $\|h\|^2/(2\lambda)$。送自由外图到无穷，再对大盒常函数除以其体积；由非负性取极限得 (5)。大 $\lambda$ 的积分还可用 $\chi_-(\lambda)\le C e^{-c\lambda}$：给定其它所有真实自旋，单点重叠为负的条件概率至多 $C_{\beta_c}e^{-2\lambda}$，因为邻边量固定有界。按负域的一条自避空间路依次取条件概率，再作路径计数即可。当两点不在负域同一分量时其 $\phi$ 相关为零。

记 $n_j=2^j$。对一切整数 $J\ge1$，
$$
      \sum_{j=1}^J n_j^3\int_0^\infty
          \sum_{l\ge0} K_\lambda((2l+1)n_j e_3)\,d\lambda
                                                  \le C(1+J).       \tag{6}
$$
给出无需假定 $\phi$ 本身满足轴向 MMS 的证明。将轴向二点写为原时间磁谱的 $\int e^{-tE}\,d\mu_\lambda(E)$，总质量至多二。三维底格的坐标及面对角反射仍是正转移：层间键是每个底空间格点上的正权，坐标面及对角面都将此点权映成相同点权，切口上的权取正平方根分配。因而 $\phi$ 的原联合能动量谱亦满足 $\sinh(E/2)\ge\max_i|\sin(k_i/2)|$。可以直接把对角证明用于这枚局部时间零函数；它不要求整个四维几何对称。[本单元原格正转移的联合谱锥](local-transfer-cone.md)

在每个正整数 $r=2^j$，取整数 $t\in[r,2r)$ 的各个互不相交时间窗，再在横向取 Fejér 的格权 $\prod_{i=1}^2(1-|x_i|/r)_+$。它逐点非负且至多一，其离散 Fourier 乘子非负，并在 $|k|_\infty\le c_0/r$ 处至少 $c r^2$。硬锥得该窗的磁响应至少 $c r^3\mu_\lambda([0,c_1/r])$。因此
$$
        \sum_{\substack{r=1,2,4,\ldots\\r\le N}}
                      r^3\mu_\lambda([0,c_1/r])\le C\chi_-(\lambda).
$$
用总质量亦可将左侧上盖为 $C N^3$。对任一整数 $m\ge1$，按 $r\asymp m2^j$ 选择这串二幂尺度；对单一 $E\le c_1$ 有 $\sum_{j\le J}(m2^j)^3e^{-m2^jE}$ 至多为 $C\min((m2^J)^3,E^{-3})$，而上述低频各项能以同阶支付该上界。对于 $E>c_1$，所需和一致有界，可由 $\mu_\lambda((c_1,\infty))\le K_\lambda(0)\le\chi_-(\lambda)$ 支付。故
$$
       \sum_{j=1}^J 2^{3j} K_\lambda(m2^j e_3)
                \le C m^{-3}\min((m2^J)^3,\chi_-(\lambda)),
$$
常数可放大以吸收总质量二。对 $\lambda\in(0,1)$ 用 (5) 积分，至多 $C m^{-3}[1+J+\log m]$；有界余区和大 $\lambda$ 由 (5) 及指数尾支付。求和所有正奇 $m$ 证明 (6)。所以一列无界二幂尺度上的整个反对称奇时间像积分按 $n^3$ 归一后有界。

若能在全部尺度（或足以覆盖此平均的尺度）将 (3) 的积分上盖为 $C|B|\int_0^\infty\sum_l K_\lambda((2l+1)n e_3)d\lambda$，对临界全尺度高斯且纯 Riesz 的候选，(6) 给所需的一列每宏观面积热压强上界。有限膜的**局部重叠磁化差**与无限展开的**反对称线性磁腿**目前还缺这项比较。式 (2) 使用普通无源清除而没有加层间键；(3) 则用真实双层铁磁参数。两式均在原有限图精确成立。
