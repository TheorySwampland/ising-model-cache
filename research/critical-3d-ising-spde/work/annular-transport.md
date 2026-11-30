# 用中间壳的逐点输运测量硬边界自由能

2026-11-30，作者推导。在原三维最近邻格点上取内壁 \(A=\partial[-R,R]^3\)、外壁 \(B=\partial[-3R,3R]^3\)，两者之间放任意普通实场 \(h\)，可以取各点独立的 \(N(0,\tau/\chi_R)\)。令 \(Z_{ab}\) 为把两壁分别钉为 \(a,b\in\{-1,1\}\) 的配分函数，记
\[
 D(h)=\log[Z_{++}Z_{--}/(Z_{+-}Z_{-+})]\ge0.
\]
非负性来自给有序边界的铁磁格条件，先收缩各壁再对内部自旋求和即可。以下始终只需一层原模型。在与两壁相距至少 \(cR\) 的中间分隔壳 \(S\) 逐点钉一枚实际自旋，得到一个非负的随机和 \(K\)。它满足 \(\mathbb E[K\mid h]=D(h)\)、\({\rm Var}(K\mid h)\le C_\beta D(h)\)。每个加数用当前受钉环域的两条原格点 Langevin 响应计算，一条从内壁到该点，另一条从外壁到该点。给普通 iid 场和一次完整扫序取得 \(K\) 的固定概率上盖，便能以正幂给原 Binder 缺口下界。[单壳原问题及严格记录的概率幂关系 (9)](field-screening-length.md)

## 一次真实自旋钉扎的补偿

已钉的中间壳自旋固定为本次扫序所得的同一组符号。对尚未揭示的 \(i\in S\)，保持其它现场及边界原样，仅将 \(h_i\) 暂置零，定义四个真实腔体场
\[
  \lambda_{ab}=\operatorname{artanh}\langle\sigma_i\rangle_{ab,h_i=0}.
\]
满条件的局部场绝对值至多 \(6\beta\)，故 \(|\lambda_{ab}|\le6\beta\)，对任意其余实场、盒子和已钉符号均成立。铁磁单调性使 \(\lambda\) 沿两个壁符号都递增。在单位方形上以 \(u=0,1\) 表示内壁的负、正角点，\(v=0,1\) 表示外壁的负、正角点。用 \(\lambda(u,v)\) 表示四个 \(\lambda_{ab}\) 的双线性插值，写 \(f(x)=\log(2\cosh x)\)。本次扫序选择 \(\eta_i=\pm1\) 的均值及加数为
\[
 m_i=\int_{[0,1]^2} f'(h_i+\lambda(u,v))\,du\,dv,\qquad
 k_i=\int_{[0,1]^2} f''(h_i+\lambda(u,v))\,\partial_u\lambda\,\partial_v\lambda\,du\,dv .
                                                                    \tag{1}
\]
这是一枚在原 \(S\) 上实际固定的自旋。若要用普通 Gibbs 刷新产生此符号，先独立均匀抽 \(u,v\)，用 \(++\) 规格暂将该点普通现场改成 \(h_i+\lambda(u,v)-\lambda_{++}\)，从其平衡单点边际读出自旋后固定这个值。其均值恰为该处的 \(f'\)，现场改变量至多 \(12\beta\)。每个 \(\lambda_{ab}\) 只涉及相应真实条件 Gibbs 态。方形积分仅用四个边角数据。

设当前自由能为 \(D_{\rm old}\)，额外将 \(i\) 固定为 \(\pm\) 后的值为 \(D^\pm\)。以下是精确的单步恒等式，
\[
 D_{\rm old}=\mathbb E[D^{\eta_i}\mid{\rm past}]+k_i,\qquad
      {\rm Var}(D^{\eta_i}\mid{\rm past})\le C_\beta k_i.             \tag{2}
\]
证明时记 \(\Delta_\square g=g_{++}+g_{--}-g_{+-}-g_{-+}\)。对每一边界的配分函数在 \(h_i\) 上作单点消元，可写成 \(c_{ab}e^{\eta(h_i+\lambda_{ab})}\) 的两项和。于是 \(D^\pm=\Delta_\square\log c\pm\Delta_\square\lambda\)，而 \(D_{\rm old}=\Delta_\square\log c+\Delta_\square f(h_i+\lambda)\)。对 \(f(h_i+\lambda(u,v))\) 积分其混合二阶导数。由于 \(\partial_{uv}\lambda=\Delta_\square\lambda\) 是常数，得到 (2) 的第一项。

令 \(l_A\) 为固定外壁各符号时两种内壁的 \(\lambda\) 差的算术平均，\(l_B\) 交换两壁。两者都在 \([0,12\beta]\) 内。由于 \(\partial_u\lambda\) 只依赖 \(v\)，\(\partial_v\lambda\) 只依赖 \(u\)，两者乘积在方形上的积分恰为 \(l_A l_B\)。所以
\[
 e^{-12\beta}\operatorname{sech}^2 h_i\,l_A l_B
       \le k_i\le e^{12\beta}\operatorname{sech}^2 h_i\,l_A l_B.       \tag{3}
\]
还满足 \(1-m_i^2\le C_\beta\operatorname{sech}^2 h_i\)，由每个条件 Bernoulli 的正负概率与零邻场的对应概率相差至多常数倍得到。又 \(|\Delta_\square\lambda|\le2\min(l_A,l_B)\)，故 \((1-m_i^2)(\Delta_\square\lambda)^2\le C_\beta k_i\)，证明第二项。即使两个单壁响应差异很大，付费的是它们的乘积。

## 完整扫序与有限概率判据

令 \(i_1,\ldots,i_N\) 为中间壳的全部点，可以按以前的符号和外场选择下一点。扫完后中间壳已经固定，最近邻 Markov 性使两壁配分函数因子分开，末端 \(D=0\)。取 \(K=\sum_{n=1}^N k_{i_n}\)。对每一固定 \(h\) 有
\[
 \mathbb E_h K=D(h),\qquad {\rm Var}_h K\le C_\beta D(h),\qquad
 \mathbb E_h e^{-(r+C_\beta r^2)K}\le e^{-rD(h)}
              \quad(0<r\le r_\beta).                                 \tag{4}
\]
这里的平均只取扫序随机性。事实上减去条件均值的各步 \(D\) 增量组成鞅，总和是 \(K-D(h)\)。(2) 及鞅正交性给前两项。各增量绝对值至多 \(48\beta\)。条件展开指数给 \(\mathbb E(e^{-r\Delta M}\mid{\rm past})\le\exp(C_\beta r^2 k_i)\)，迭代即得最后一项。

记 \(D_R\) 为原题的 Binder 缺口。在独立普通高斯场和相应严格记录上，本单元已有 \(\mathbb E_h^{\rm dis} e^{-D(h)}\le C D_R^\kappa\)。取 \(0<r\le\min(r_\beta,1)\)，对该场再取平均，由凹性及 (4)，任意 \(x\ge0\) 满足
\[
   \Pr_{\rm dis,sweep}\{K\le x\}
       \le C_r\,e^{(r+C_\beta r^2)x}D_R^{\kappa r}.                  \tag{5}
\]
因此一次扫序只读中间壳上一列非负的双壁响应就能给原非高斯检验。如果 \(D(h)\) 依无序概率发散，则在无序和一次扫序的联合概率中 \(K/D(h)\to1\)，由 (4) 的方差界得出。若 \(D(h)\) 以固定概率有界，条件 Markov 不等式也使 \(K\) 以固定概率有界。在高斯化的严格记录上，(5) 还给 \(K\ge c\log(1/D_R)\)，失败概率至多 \(C D_R^\delta\)，其中 \(c,\delta>0\) 固定。[真实 iid 场的上界 (9)](field-screening-length.md)

## 只用穿孔格图的上界

对预定顺序，删去已钉集合 \(S_{<n}\) 及与其相连的边。记 \(\theta_A^{(n)}(i_n)\) 为所得普通零场自由环域内只固定内壁正号时的磁化，外壁格点删去。以 \(\theta_B^{(n)}\) 表示只保留另一侧正壁的情形。有限图上有确定上界
\[
    D(h)\le C_\beta\sum_{n=1}^N
     \operatorname{sech}^2(h_{i_n})\,
       \theta_A^{(n)}(i_n)\theta_B^{(n)}(i_n).                       \tag{6}
\]
重新排列再取下确界也成立。证明中把每个既有钉点和不变的一面硬壁替换成它在邻位造成的共同普通场，同时删去这些固定点。内壁反号造成的点磁化差由 Ding–Song–Sun 定理 1.1 上盖于去掉全部共同场后的磁化差，此时恰为 \(2\theta_A^{(n)}(i_n)\)。点 \(i_n\) 测腔体时它自己的普通场已取零，故 \(\operatorname{artanh}\) 在这一实际磁化范围内的 Lipschitz 常数至多 \(\cosh^2(6\beta)\)。同理处理外壁，代入 (3) 后甚至逐条扫序有此上盖。[Ding–Song–Sun，定理 1.1](https://arxiv.org/abs/2107.09243)

例如按独立连续均匀优先级排序再平均，在轮到点 \(i\) 的优先级 \(p\) 处，其余每个壳点独立以概率 \(p\) 删去。因此 (6) 也可写成对 \(p\in[0,1]\) 及相应穿孔图的平均，其中两壁磁化共享同一孔洞图。对原实验中的随机硬钉可先删除已有硬钉，其余自旋按相同程序处理。普通 iid 高斯场在这张壳上的最大绝对值只有 \(O_{\Pr}(\sqrt{\tau\log(2+R)/\chi_R})\)，故 (6) 中 \(\operatorname{sech}^2 h_i=1+o_{\Pr}(1)\) 一致成立。它在 (3) 的真实腔体场中还会改变两侧传播。若丢弃所有此前孔洞，GKS 和边界比较只给 \(C R^2[m^+(cR)]^2\)。同时每步代价至多 \(C[m^+(cR)]^2\)，故即便从 (5) 的对数下界中删去任意 \(o(\log(1/D_R)/[m^+(cR)]^2)\) 个站点的全部代价，该下界仍保留固定比例。保留孔洞的 (6) 及保留真实场的 (3) 是两项较细的待估量。[原有分隔边层的恢复费用](wired-exterior.md)

## 在真实 Langevin 时钟中计算双壁响应

每一步 \(l_A\) 由两种外壁符号的内壁差平均而成。将硬壁删除为其在邻位施加的普通向量场 \(\alpha_j=\beta\,\#\{A\text{ 壁点与 }j\text{ 相邻}\}\)，取其倍数 \(z\in[-1,1]\)。对固定外壁符号，保留所有已钉自旋、其它现场及 \(h_i=0\)，在所得真实 Gibbs 律记磁化为 \(m_i(z)\)。有
\[
 \lambda_{+,b}-\lambda_{-,b}
   =\int_{-1}^1\frac{1}{1-m_i(z)^2}
       \int_0^\infty
       \mathbb E_{\rho_z}\!\left[
        v_i\,\ell_i\cdot\nabla e^{-tA_z}\overline C_{\alpha}\right]dt\,dz.        \tag{7}
\]
这里 \(A_z\) 是该场下原格点 Langevin 正生成元，\(C_\alpha\) 为原格点行的磁化读数，横线表示中心化，\(v_i\ell_i=\nabla T\sigma_i\)。条件高斯混合可取 \(Z\mid\sigma\sim N(Q\sigma,I)\)，在后验自旋中保留外场，故 \({\rm Cov}_{\rho_z}(T\sigma_i,C_\alpha)={\rm Cov}_{\mu_z}(\sigma_i,\alpha\cdot\sigma)\)。对 \(\operatorname{artanh} m_i(z)\) 作普通场微分，再用可逆 Poisson 梯度的半群积分即得 (7)。积分各年龄非负。界 \(1-m_i(z)^2\ge\operatorname{sech}^2(6\beta)\) 对所有场和此前记录成立，因为 \(i\) 与壁相隔 \(cR\)，它的满条件局部场仍至多 \(6\beta\)。以外壁邻场替换 \(\alpha\) 给另一条腿。于是 (1) 中的两个偏导都可由真正的平衡扩散读取。给定相同扫序历史，它们可在各自指定的实际场中独立运行。[原格点扩散及读数](lattice-langevin.md) · [正一形式传播](response-intersection.md)

固定辅助耦合 \(s>1\)。对每个固定 \(M\) 可统一于所有现场、此前记录和顺序，将 (7) 中的年龄截到
\[
   c_{s,M} R^2/\log(2+R)\ \le t\le\
     C_{s,M} R^3\exp(C_\beta R^2)\log(2+R).
                                                                    \tag{8}
\]
在至多 \(C R^2\) 个加数中把每个 \(\partial_u\lambda,\partial_v\lambda\) 改用截后响应，总代价为 \(O_{s,M}(R^{-M})\)。普通探针读数与原抽符号的概率保持 (1) 的定义。

对短年龄，壁场的格点行范数为 \(O_s(R)\)，与 \(v_i\ell_i\) 的行距离至少 \(cR\)，截图删点只能增加距离。对一形式半群用截断行距离的指数共轭，单年龄积分核至多 \(C_sR\exp[-c_s R^2/(R+t)]\)，统一于所有现场。取左端常数足够小后，可把每腿积分误差压到 \(R^{-M-3}\)。对长年龄，完整尾积分是 \({\rm Cov}_{\rho_z}(T\sigma_i,e^{-tA_z}\overline C_\alpha)\)。有限自由图上自旋热浴的逆隙至多 \(C R^3e^{C_\beta R^2}\)，由原立方体的字典序规范路径得到，删去部分顶点不会增加截边数，路径比较中普通实场精确抵消。原连续型的谱隙比较在固定 \(s\) 及任意现场下一致，故连续时钟的逆隙也有同阶上界。由于 \(\|\overline C_\alpha\|_2\le C_sR^2\)，(8) 的右端使每腿误差为 \(O_s(R^{-M-3})\)。未截与截后的壁响应各自至多 \(12\beta\)，故产品替换及所有步求和给所称总误差。[行距离估计 (5)](temporal-contact.md) · [规范路径与条件隙](physical-refresh.md) · [连续隙比较 (5)](lattice-langevin.md)

## 连续增加对中间壳的观测精度

另可用一个辅助的观测时间，将硬钉逐渐施加。在全部 \(i\in S\) 上令 \(H_i(0)=h_i\)，其余现场不变，运行
\[
 dH_i=dW_i+\tfrac14(m_i^{++}+m_i^{--}+m_i^{+-}+m_i^{-+})\,dt .
\]
四个磁化均取该时刻共同的普通场。写 \(I_i\) 为真实磁化沿两种外壁条件取平均的内壁差，\(O_i\) 为外壁差。则
\[
 dD(H)=\sum_{i\in S}\partial_iD\,dW_i-\sum_{i\in S}I_i O_i\,dt,\qquad
          (\partial_iD)^2\le4 I_i O_i .                              \tag{9}
\]
确实 \(\partial_i D\) 为四角磁化的带符号和，\(\partial_{ii}D\) 为四角 \(1-m_i^2\) 的同一带符号和。代入 Itô 公式后，漂移中四磁化的公共平均恰好消掉，余下的两个单壁差的乘积带负号。四角的单调性给梯度平方界。

固定有限环域时，所有坐标最终趋于正或负无穷。对 \(|H_i|>6\beta+1\)，其漂移沿外向至少为 \(\tanh 1\)；在其余位置漂移绝对值至多一。每次回到这段紧区间，都有一个统一正的条件概率在下一固定时间离开扩大后的区间并再也不返回。这由一次布朗增量越过扩大区间及恒正漂移布朗运动的返达概率给出，对其余路径一致。故每坐标最终留在一个端上并趋于相应无穷。有限个中间点在四种边界下均被固定为相同符号的概率遂趋一，固定中间壳后的配分函数比因子化给 \(D(H_t)\to0\)。固定图上 \(D\) 由硬壁邻键总强度的常数倍一致上盖。对 (9) 先停时再取极限，得到与 (4) 平行的 \(\mathbb E\int_0^\infty\sum I_iO_i\,dt=D(h)\)，该积分的方差至多 \(4D(h)\)。这里的观测时间用于选取普通场，每一条壁到点的物理恢复仍由 (7) 的原 Langevin 时钟给出。

式 (5)–(8) 将所需的尺度一致概率下界化为可在一次有限穿孔扫序、仅用长龄真实磁腿检验的量。现有估计尚未证明 (3) 的真实乘积和或 (6) 的穿孔上盖在无界三维尺度上以正概率有界。原非高斯子列问题仍待解决。
