# 平衡复制近场中的原格放大剪切

固定[放大剪切原稿][running]中的三次条件得分、接触单位 $\bar w_*$、系数 $q$ 和径向环形核，记其无迹矩阵核为 $K^0$。下文保持这一个原候选。可以在复制时间远大于剪切半径平方的模型中，构造单个复制副本上的局部剪切，重现原候选与磁场的全部固定阶混合响应。复制自旋在该剪切整个支撑范围内的两点函数已一致接近平衡 voter 两点函数。为保留原剪切，终端模板的振幅随尺度增长，其代价可定量说明。

## 原候选和调节后的模型

采用 $b=\lfloor R^{3/4}\rfloor$、$A_R^2=R^3\chi_R$、$u_R=\chi_R/A_R$。取固定光滑紧支张量测试 $g$、磁源积 $\mathcal F=\prod_i X_\sigma(f_i)$。原稿以加性 $o(1)$ 将原无迹剪切的一次混合插入写成
$$
 {\cal S}_R(K^0,g;\mathcal F)=
 \frac{qR}{\bar w_* b}\frac1{R^3b^3u_R^2}
 \sum_{x,v} g(x/R):K^0(v/b)
    \,\mathbb E[(\sigma_x\sigma_{x+v}-G(v))\mathcal F].                 \tag{1}
$$
式中的冒号为矩阵分量收缩。这个混合插入一致有界。磁源允许重叠。原格输入还包括[立方反射估计][reflection]和[两条跨对估计][cross]。令 $p_R(x,v)$ 为 (1) 中的中心化期望除以 $u_R^2$。它在固定宏观紧集上有界，且对立方群的任意 $O$ 有
$$
 |p_R(x,v)-p_R(x,Ov)|\le C_{f_1,\ldots,f_n}|v|/R .                    \tag{2}
$$
所需范围为 $|v|\le b\log R=o(R)$，可在上述原稿中取此介观上界；反射测试的包络在固定宏观紧集上一致。各常数由磁窗的固定光滑半范数和支撑控制。

从同一个原自旋构形出发，独立运行对称最近邻 voter 过程。记单祖先热半群为 $P_s$，生成元为 $\kappa\Delta_{\rm lat}$，$\kappa>0$ 固定。用第一份终端自旋 $\eta$ 读剪切。用另外 $N_R=\lceil R^{12}\rceil$ 份终端自旋的平均 $\bar\eta$ 读同一个磁场 $X_{\bar\eta}$。复制时间取 $u=m(R)b^2$，其中整数 $m(R)\to\infty$ 将缓慢选取，使 $m(R)\le\log R$。

对一个实光滑偶矩阵核 $L$，支撑于单位球、对称无迹并按立方群协变，定义终端插入
$$
 T_{R,L}(g)=\frac{qR}{\bar w_* b}\frac1{R^3b^3u_R^2}
  \sum_{x,v}g((x+v/2)/R):L(v/b)
          [\eta_x\eta_{x+v}-\mathbb E(\eta_x\eta_{x+v})].             \tag{3}
$$
它对每个中点只读相距至多 $b$ 格的一对自旋。下面构造与测试、磁阶及磁子列无关的 $L=L_{m(R)}$，使
$$
 \mathbb E[T_{R,L_{m(R)}}(g)\prod_iX_{\bar\eta}(f_i)]
          -{\cal S}_R(K^0,g;\mathcal F)\longrightarrow0 .              \tag{4}
$$

## 固定时间比时的真实回传

先固定整数 $m$ 及模板 $L$。给定原自旋，磁源的条件均值是 $X_\sigma(P_u f_i)$，此处 $P_u$ 作用在格点采样上。各副本独立，每个磁源的一份读数绝对值至多 $C_fR^3/A_R$。中心化有界变量的平均给出固定 $p$ 的条件 $L^p$ 误差 $C_{p,f}R^3/(A_R\sqrt{N_R})$。条件均值本身的磁矩由平移、原矩界和 Minkowski 不等式统一控制。式 (3) 的确定性范数为 $O_L(R/(b u_R^2))$，在 $\chi_R\gtrsim R^{4/3}$ 下至多 $C_LR^{23/12}$。用 Hölder 逐腿替换，累计误差趋零。这不需要磁源之间、或磁源与几何支撑之间留缓冲。

暂将 (3) 中的一对祖先改为独立游走，记其在时刻 $u$ 的位移为 $U,V$。实际单副本与独立祖先的条件二次均值之差恰为
$$
 \mathbb E_{\rm walk}\!
 \left[\mathbf1_{\{\tau\le u\}}
       (1-\sigma_{x+U}\sigma_{x+v+V})\right],
$$
其中 $\tau$ 为从 $x,x+v$ 出发的独立祖先的首次相遇时间。中心化后，用两条跨对界与磁积配对，绝对值至多 $C u_R^2\mathbb P_v(\tau\le u)$，另加超多项式小的尾项。具体可先将游走位移截于 $b\log R$，把热平滑磁窗在一个固定稍大的宏观紧集外截去，超出事件的概率在固定 $m$ 下为 $O_M(R^{-M})$，足以支付粗糙的幂次确定性界。在三维，$\mathbb P_v(\tau\le u)\le H(v)\le C/(1+|v|)$，其中 $H$ 是相对游走的最终碰撞概率。对 (3) 求和后真实合流代价至多
$$
 C_L\frac{R}{b^2}+o(1)=o(1).
$$

独立祖先的原格自旋对变成 $x+U,x+v+V$。其新中点相对 (3) 的中点偏移 $(U+V)/2$。给定 $V-U$，变换 $(U,V)\mapsto(-V,-U)$ 保持律，且将中点偏移取反。重新用原格中点和相对位移求和，Taylor 一阶项因此严格消去。注意半格中点也允许，以上变换保持相应的格点陪集。二阶余项用两条跨对界及 $\mathbb E(|U|+|V|)^2\le C u$，在 (3) 的放大下至多 $C_{g,L}(R/b)u/R^2=O_{m,L,g}(b/R)$。留下的相对核是
$$
       \widetilde L_{R,m}(v)=P_{2u}[L(\,\cdot\,/b)](v).
$$
它保持偶性、立方协变及无迹。用原格每一对端点的测试平均替换中点测试，代价同样为 $O_{m,L,g}(b/R)$，因为该核的归一化二阶绝对矩为 $O_{m,L}(b^2)$。端点对换使两项求和相等，于是可以按 (1) 在 $x$ 锚定。

对固定 $m,L$，归一加权格点 $\ell^1$ 范数中有
$$
 b^{-3}\sum_v(1+|v|/b)
 \left|\widetilde L_{R,m}(v)-(e^{2\kappa m\Delta}L)(v/b)\right|
 \longrightarrow0 .                                                   \tag{5}
$$
例如将连续热解在格上采样，用 Taylor 公式比较 $b^2\Delta_{\rm lat}$ 与连续拉普拉斯。截断误差在上述范数为 $O_{m,L}(b^{-2})$，因为固定时间区间内热解的四阶导数具有统一快速衰减。Duhamel 公式与格热核在时间 $O_m(b^2)$ 的一阶矩界传递该误差。这里不须让 (5) 直接抵消剪切的放大。对每个立方轨道，无迹协变核的轨道和为零。故 (2) 给出
$$
 |{\cal S}_R(H_1-H_2,g;\mathcal F)|
 \le C_{g,f_1,\ldots,f_n}
      b^{-3}\sum_v (|v|/b)|H_1(v)-H_2(v)|+o(1)                        \tag{6}
$$
对这里用到的格点核成立，左侧按 (1) 直接使用核在 $v$ 的值。对固定模板，热核在 $|v|> b\log R$ 的尾部可照前处理。于是先比较到连续有效核，再在加权 $L^1$ 中匹配既定的 $K^0$ 即可。

## 固定支撑的模板及其振幅

给定 $m$，$e^{2\kappa m\Delta}C_c^\infty(B_1)$ 在 $L^1((1+|z|)\,dz)$ 中稠密。事实上，湮灭该像的对偶函数 $W$ 至多线性增长。其热延拓 $e^{2\kappa m\Delta}W$ 在 $B_1$ 为零，实解析性使它处处为零。作 Fourier 变换后高斯乘子在任意紧频域上可除，故温和分布 $W$ 本身为零。对矩阵逐分量使用稠密性，再对立方群求协变平均、取对称无迹部分并偶化。这些投影与热半群交换，保持支撑，且保持目标 $K^0$。可选实模板 $L_m$ 使
$$
 \operatorname{supp} L_m\subset B_1,\qquad
 \|e^{2\kappa m\Delta}L_m-K^0\|_{L^1((1+|z|)dz)}\le1/m .              \tag{7}
$$

以固定 $m$ 先取 $R\to\infty$。以上各步与 (6)、(7) 给出 $C_{g,f}/m$ 的极限上界。被比较的磁窗暂为 $P_u f_i$；格上可通过平移原光滑函数作光滑延拓。其固定阶光滑半范数一致，且与 $f_i$ 的相应差为 $O_{m,f}(b^2/R^2)$。截去宏观紧集外的尾部后，用原放大剪切的一致多线性分布界逐腿替换，代价趋零。对 $m$ 作慢对角，令每一固定 $m$ 的离散误差、合流代价及所有尾界先趋零，并控制所用模板的范数为 $R^{o(1)}$。具体可对半径、磁阶及固定导数范数有界的测试类逐个穷尽；在每类中以上界一致。可以同步要求 $m\le\log R$ 和 $m\to\infty$。这给出 (4)，并保证同一终端磁场在所有原磁矩子列仍有原磁矩极限。

振幅的增长是这种有效核逼近的必要代价。只要 $\widehat K^0(\xi)\ne0$（取一个非零分量），(7) 给出对充分大的 $m$
$$
 \|L_m\|_1\ge \tfrac12 |\widehat K^0(\xi)|\,
                             e^{2\kappa m|\xi|^2}.
$$
非零的紧支光滑核在任意远频带都有非零 Fourier 值。因此 $\log\|L_m\|_1/m\to\infty$。在多项式格尺度振幅预算下，这个模板回传只可取 $m=o(\log R)$；慢对角可以满足它。这是对匹配整个既定核的要求。

## 局部结论

由[复制近场的两祖先估计][voter]，$\sup_v|\mathbb E[\eta_x\eta_{x+v}]-H(v)|\le C/\sqrt u$。结合 $H(v)\gtrsim(1+|v|)^{-1}$，在 (3) 的整个支撑上有
$$
 \sup_{|v|\le b}
 \left|\frac{\mathbb E[\eta_x\eta_{x+v}]}{H(v)}-1\right|
 \le C/\sqrt{m(R)}\longrightarrow0 .
$$
这是几何副本的近场两点结论。式 (4) 同时携带原无迹放大剪切的有界混合插入及其尚待确定的原四点方向差，支持半径为 $b/R\to0$。对无散度位移，原剪切与相对平移接触之间的差额，在终端模型仍是同一个差额。并行的[原格缩窗检验](https://github.com/TheorySwampland/ising-model-cache/blob/3b718bc148de09cdbfab53c702a3fa8ed5309aa8/research/critical-3d-ising-stress-renormalization/work/dilated-contact.md)已在所选的一条实际磁子列上给出一对固定分离测试，使这个候选的差额至少为接触绝对值的一半。因此上述终端代表在同一测试上继承这一差额。按分裂半径的磁化率重新定标后得到另一候选，其完整散度的输运另见[磁化率定标](susceptibility-transport.md)。

[running]: https://github.com/TheorySwampland/ising-model-cache/blob/deafe5f7b0b51769aa9e094d157434fba8469ee9/research/critical-3d-ising-stress-renormalization/work/running-shear.md
[reflection]: https://github.com/TheorySwampland/ising-model-cache/blob/deafe5f7b0b51769aa9e094d157434fba8469ee9/research/critical-3d-ising-stress-renormalization/work/reflected-shear.md
[cross]: https://github.com/TheorySwampland/ising-model-cache/blob/deafe5f7b0b51769aa9e094d157434fba8469ee9/research/critical-3d-ising-stress-renormalization/work/two-cross-contact.md
[voter]: voter-transport.md
