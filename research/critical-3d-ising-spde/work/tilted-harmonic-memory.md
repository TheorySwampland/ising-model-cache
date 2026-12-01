# 一张单钳场能从远边界辨认多少原磁信息

2026-12-01。给定原磁二点，把加到局部网的硬 Ising 源换成协方差完全相同的软高斯源。单次观测中，整张连续场的最优辨认优势与原磁缺口 \(D_R\) 同阶。一枚源外角钳或任一包围它的无源壳，其单个谐和平均已达到同阶。沿 \(D_R\to0\) 的尺度，增长壳上的这个平均甚至给出整张场的首阶似然和相对熵的主系数。壳间还有完全相同的独立高斯增量。由此可以精确指认远处谐和混合由哪些空间数据承担。[单钳的局部规格及方差比较 (21)–(25)](tilted-local-boundary.md) · [原题与二次倾斜的待证回返](../input/README.md)

## 一次硬源与一次软源

沿用单位角钳、充分大固定刚度 \(K\)、立方 \(Q_R\) 与 \(N=|Q_R|\asymp R^3\)。原磁源离角点 \(x\) 至少 \(cR\)。记 \(a_i\ge0,\ Y=\sum_i a_i\sigma_i,\ \mu Y^2=1,\ D=3-\mu Y^4\)，\(G_{ij}=\mu\sigma_i\sigma_j,\ P_{ij}=a_iG_{ij}a_j,\ \pi=P\mathbf1\)。令 \(\mathsf P\) 为真实联合单钳实验仅保留所有 \(H_i\) 后的律，\(\mathsf Q\) 为在同一装置以 \(N(0,G)\) 取代原自旋向量的场律。两边均先形成联合平衡，再隐去各自的输入。写
\[
 B=KL+\operatorname{diag}\pi+e_xe_x^\mathsf T,\qquad
 \mathsf Q=N(0,(B-P)^{-1}),\qquad
 \Delta(h)=\tfrac12h^\mathsf TPh-\log\mu e^{\sum_i a_ih_i\sigma_i}.
\]
精确积分给 \(\mathsf P/\mathsf Q=e^{-\Delta}/E_{\mathsf Q}e^{-\Delta}\)。在匹配的软源里 \(\operatorname{diag}\pi-P\) 是导纳 \(P\) 的图 Laplace 算子，故 \(H_x\sim N(0,1)\) 且独立于全部 \(H_i-H_x\)。此高斯源与硬源使用相同的 \(K,\pi,G\)。

以 \(\rho\) 表示总变差，\(D_{\rm KL}\) 表示相对熵。对题面的各个充分大有限尺度，一张原图与一枚角点的辨识力满足
\[
 \rho(\mathsf P,\mathsf Q)\asymp \rho(\mathsf P_x,N(0,1))\asymp D,\qquad
 D_{\rm KL}(\mathsf P\Vert\mathsf Q)+D_{\rm KL}(\mathsf Q\Vert\mathsf P)
       \asymp D^2 .
\tag{1}
\]
常数只依赖固定装置和探针。特别，允许自适应挑选这张场上的读点也不能提高单次优势的阶。对独立平衡重复制备，\(nD^2\to0\) 时两份全图乘积律的总变差趋零，\(nD^2\to\infty\) 时只凭截断的角点平方即可使判错趋零。

记 \({\cal B}_{ijkl}=-\kappa_\mu(\sigma_i,\sigma_j,\sigma_k,\sigma_l)\ge0\)，\({\cal B}(u^4)=\sum{\cal B}_{ijkl}u_iu_ju_ku_l\)，并令 \(u=a|h|\) 表示逐坐标乘积。对任意变号的 \(h\)，有
\[
                         |\Delta(h)|\le {\cal B}(u^4)/24 .
\tag{2}
\]
确实，对 \(z=ah\) 在 \(s z,\ 0\le s\le1\) 的磁场线上积分 Hessian。\(G-G_{sz}\) 逐项非负，所以取绝对值支付 \(u^\mathsf T(G-G_{sz})u\)；绝对场 Loewner 比较 \(G_{s z}\succeq G_{s u}\) 再把其上界改为 \(u^\mathsf T(G-G_{s u})u\)。按 \(1-s\) 积分即为正源的实轴压力差，用 Lee–Yang 乘积的 \(v-\log(1+v)\le v^2/2\) 得 (2)。[带符号外场的 Hessian 比较与原始来源](tilted-spatial-fluctuation.md) · [正源实轴估计](sparse-tilt.md)

在 \(\mathsf Q\) 中，各 \(H_i\) 的方差由 \(1+\) 两点间的三维有效电阻一致上盖。在 \(\mathsf P\) 中，给定硬自旋后 \(H_i\) 是独立于自旋的有界方差高斯加 \(\sum_j (B^{-1})_{ij}a_j\sigma_j\)。系数非负且逐项至多 \(c a_j,\ c<1\)。在这份已增键的零场铁磁态中，原源磁方差至多 \(1/(1-c)\)；正源的 Lee–Yang 上界给每一 \(H_i\) 统一的次高斯尾。以上逐点常数取自单钳有限体比较，因此不出现全盒最大场的对数。对 \(p\ge1\)，Hölder 和 \({\cal B}(a^4)=D\) 给
\[
 \|\Delta\|_{L^p(\mathsf P)}+\|\Delta\|_{L^p(\mathsf Q)}\le C_pD .
\]
用两向 Jensen 夹住对数归一常数，\(\ell=\log(d\mathsf P/d\mathsf Q)\) 也满足同一界。若 \(p_1,p_0\) 为两份密度，则 \(|p_1-p_0|\le(p_1+p_0)|\ell|\)。分别积分 \(1\) 与 \(|\ell|\) 得 (1) 的两个上界。相反，原图已知 \(1-E_{\mathsf P}H_x^2\ge c_KD\)。上面密度界、\(L^2\) 对数界与高斯尾使 \(|H_x|>M\) 上平方测试的失差至多 \(C D e^{-cM^2}\)。取固定大 \(M\)，一枚有界截断平方即给总变差下界。Pinsker 给熵的下界，乘积熵可加，截断读数在独立重复中的平均误差可用 Hoeffding 控制。[真实单钳的逐尺度方差下界 (24)](tilted-local-boundary.md)

## 包围角点的一张壳

取从角点到内界面 \(\partial U\) 的任何连通有限源外区域 \(U\)，其中 \(a_i=\pi_i=0\)，角点的单位弹簧保留。原 Neumann 外壁在区域边缘照旧反射。由无钳 \(KL\) 的原格行走定义首次抵达界面的分布 \(\omega_U\)。记 \(g_U=[(KL)_{U,\rm Dir}^{-1}]_{xx}\)，
\[
 J_U=\sum_{z\in\partial U}\omega_U(z)H_z,\qquad
 W_U=J_U/(1+g_U),\qquad v_U=g_U/(1+g_U).
\]
在两份实验以及具有同一源外规格的任意外部制备中，给定全体外部场的条件律均为
\[
                      H_x=W_U+N(0,v_U).
\tag{3}
\]
高斯创新独立于全体外部，等式对硬源还可同时给外部原自旋。先用无钳 Dirichlet 高斯延拓得到均值 \(J_U\)、方差 \(g_U\)，再乘单位角权即可。特别在 \(\mathsf Q\) 恰有 \(J_U\sim N(0,1+g_U)\)。在 \(\mathsf P\) 中
\[
 (1+g_U)-E J_U^2=(1+g_U)^2[1-E H_x^2],\qquad
 \rho(\mathsf P_{J_U},N(0,1+g_U))\asymp D .
\tag{4}
\]
后式的下界来自 (3) 是两边共同的正 Markov 核，上界来自整图 (1)。\(U\subset U'\) 时 \(W_U-W_{U'}\) 为方差 \(v_{U'}-v_U\) 的中心高斯，独立于 \(U'\) 外全部资料。给定外部后，较大无源域中的场是高斯，其条件期望满足塔式法则，条件方差差由 (3) 相减。这也证明任一嵌套壳序列的各段差彼此独立。只保留这些差会恰好擦掉硬源与软源的全部区别。

## 整张场的首阶似然

固定同一角点，让辅助盒增长。以下渐近假设只有题面的 \(R\to\infty,\ D_R\to0\)。写
\[
 G^\perp=(KL+\operatorname{diag}\pi-P)^+,\qquad
 g_*=(G^\perp)_{xx},\qquad v=1+g_* .
\]
上标 \(+\) 是常数正交补上的逆。按软场的完整协方差，可在 \(\mathsf Q\) 下逐盒精确生成
\[
 Z=H_x\sim N(0,1),\qquad \eta\sim N(0,G^\perp),\quad Z\perp\eta,\qquad
 T=\bar H=Z-\eta_x,\qquad H_i=T+\eta_i .
\]
这由先在 \(\eta_x=0\) 的锚定差坐标积分，或把零空间均值的 \(\eta\) 平移至锚点得到。故 \(T\sim N(0,v)\)。令 \(g\) 为原八分格 \(KL\) 的角 Green 对角，\(g_*\to g\)。则整张软场上的对数似然满足
\[
 \left\|\frac1D\log\frac{d\mathsf P}{d\mathsf Q}
          +\frac{T^4-3v^2}{24}\right\|_{L^p(\mathsf Q)}
              \longrightarrow0\qquad (1\le p<\infty).
\tag{5}
\]
这里的四次幂以真实方差 \(v\) 作中心化。由此，对一张完整现场有
\[
 \begin{split}
 {\rho(\mathsf P,\mathsf Q)\over D}
   &=\tfrac1{48}E_{T\sim N(0,v)}|T^4-3v^2|+o(1),\\
 {D_{\rm KL}(\mathsf P\Vert\mathsf Q)\over D^2},\
 {D_{\rm KL}(\mathsf Q\Vert\mathsf P)\over D^2}
   &=v^4/12+o(1).
 \end{split}
\tag{6}
\]
两个方向的熵各自满足显示的渐近。只读角点时，首阶密度修正在 \(L^1\) 中为
\(-D[(Z^4-3)+6g_*(Z^2-1)]/24\)，由 (5) 对 \(Z\) 取条件期望即得。它也恢复了 \(1-E_{\mathsf P}H_x^2\) 的系数 \((1+g_*)/2\)。

例如取 \(n=n_R\) 次独立制备且 \(nD^2\to s\in(0,\infty)\)，记 \(I=(1+g)^4/6\)。在软源下，这些完整读数的总对数似然趋于 \(N(-sI/2,sI)\)，在原硬源下趋于 \(N(sI/2,sI)\)。这是对独立三角阵列用 (5)、(6) 和上述双边三阶矩即可得到的 Lyapunov 中心极限定理，二阶矩在两律的差由 \(E_{\mathsf P+\mathsf Q}|\ell|^3=O(D^3)\) 上盖。因此最优总变差趋于 \(2\Phi(\sqrt{sI}/2)-1\)。同样的判别优势也可由各独立盒的一枚增长壳平均达到，具体的单盒判别量可直接取壳平均的四次幂，见下文。

先证对任意有符号 \(z=ah\)，其压力余项有确定性界
\[
 \left|\Delta(h)-\tfrac1{24}{\cal B}(z^4)\right|
                   \le C{\cal B}(|z|^4)^{3/2}.
\tag{7}
\]
按 Shlosman 的零场混合 Ursell 符号，对每个 \(k\)，有符号源的 \(2k\) 阶累积量的绝对值由 \(|z|\) 源的同阶绝对值上盖。原点重合可把同站变量以额外铁磁边作强耦合复制再取极限。正源 Lee–Yang 乘积的对数高阶系数由 \(\sum_j c_j^k/k\) 给，其中 \(c_j\ge0,\ \sum_j c_j^2={\cal B}(|z|^4)/12\)。故当这四腿量至多一时，六次以上绝对系数之和至多 \(C{\cal B}(|z|^4)^{3/2}\)，该收敛级数延拓到实参数一的对数母函数。当四腿量较大，用 (2) 与四腿逐项非负即得。因此 (7) 对 \(\mathsf P,\mathsf Q\) 的每个固定 \(L^p\) 误差都是 \(O_p(D^{3/2})\)。[Shlosman 的零场 Ursell 符号定理](https://doi.org/10.1007/BF01221652) · [正源 Lee–Yang 乘积的四阶系数](sparse-tilt.md)

用 \({\cal B}_{ijkl}a_i a_j a_k a_l/D\) 作四个根的位置分布。则 \({\cal B}((aH)^4)/D\) 是四根场值乘积对根位置的平均。原四腿的一根边际由 \(2\pi_i/D\) 上盖，任意指定两根在距离 \(l\) 内的概率至多 \(C l^3/(ND)\)。这是逐两腿不等式 \({\cal B}(i,j,a,a)\le2(Ga)_i(Ga)_j\) 与 \(\max\pi_i\le C/N\) 的结果。取两张独立四根记录，八根中有站近针、同一记录或跨记录有根互近的概率至多 \(Cl^3/(ND)\)。跨记录只用一根边际和独立性。原硬自旋下界给 \(ND\gtrsim\chi_R\)。[原四腿与近根的计数 (25)](tilted-local-boundary.md) · [原缺口的硬自旋下界](thermal-window.md)

原 Neumann 逆 \(G^0=(KL)^+\) 的一列平方和至多 \(CR/K^2\)。由 \(0\preceq\operatorname{diag}\pi-P\preceq C I/N\)，预解恒等式与 Cauchy 给 \(\sup_{ij}|G^\perp_{ij}-G^0_{ij}|\le C_K R^{-2}\)。对距离大于 \(l\) 的点，分段热核界给 \(|G^0_{ij}|\le C_K(l^{-1/2}+R^{-1})\)，对角一致有界；角对角按 Neumann 余弦积分趋于 \(g\)。在上述八根的好集上，任意两枚不同 \(\eta_i\) 的协方差及 \(\operatorname{Cov}(\eta_i,T)=-G^\perp_{ix}\) 均满足此小界。计算 \(\|{\cal B}((aH)^4)/D-T^4\|_2^2\) 时，展开两份 \(\prod(T+\eta_i)-T^4\)。每项含至少一枚只能和别个好根或 \(T\) 配对的 \(\eta_i\)。坏集用有界高斯八阶矩上盖。取 \(l=\lfloor\chi_R^{2/7}\rfloor\)，二范数为 \(O_K(\chi_R^{-1/14})\)。这项是次数至多四的高斯多项式，超收缩给相同阶的每个固定 \(L^p\) 误差。[同一角点与分离点的格林估计](tilted-local-boundary.md)

结合 (7)，\(\Delta=D T^4/24+o_{L^p(\mathsf Q)}(D)\)。由 (1) 有 \(E_{\mathsf Q}\ell=O(D^2)\)；减去均值得 (5)。两边各固定阶的 \(\ell\) 都有 \(O_p(D)\) 界，故
\[
 E_{\mathsf Q}|e^\ell-1-\ell|=O(D^2),\qquad
 E_{\mathsf Q}|e^\ell-1-\ell-\ell^2/2|=O(D^3).
\]
余项逐点用 \(C|\ell|^k(1+e^\ell)\) 上盖。于是两个 KL 都是 \(E_{\mathsf Q}\ell^2/2+O(D^3)\)，且 \(\operatorname{Var}(T^4)=96v^4\)，证明 (6)。

若 \(U\) 是角点半径趋于无穷、仍完全离源的截断立方，则可在 (5) 中以 \(J_U\) 代替 \(T\)，并以 \(1+g_U\) 代替 \(v\)。确实，用 \(J_U=T+\omega_U^\mathsf T\eta\)、(3) 及 \(\operatorname{Var}_{\mathsf Q}J_U=1+g_U\) 可算得
\[
 E_{\mathsf Q}(J_U-T)^2
          =g_U-g_*+2\sum_{j\in\partial U}\omega_U(j)G^\perp_{jx}\to0 .
\]
第一差由 \(g_U,g_*\to g\)，后项由所有边界站远离 \(x\) 得到。高斯矩控制任意固定幂。特别是若令 \(W=d\mathsf P/d\mathsf Q\)，有
\[
             E_{\mathsf Q}|W-E_{\mathsf Q}(W\mid J_U)|=o(D).
\tag{8}
\]
先收取这一个真正的格点壳平均，再按 \(\mathsf Q(\,\cdot\mid J_U)\) 补全余下空间数据，所得两实验与原两实验各自相差 \(o(D)\) 或零。这是对整张现场的首阶信息结论，包括层数随尺度增长的自适应读取。

对上述重复实验可直接用 \(-[J_U^4-3(1+g_U)^2]/24\) 作每盒统计。在软源下它的均值为零，方差趋于 \(I\)。在硬源下其均值为 \(DI+o(D)\)，方差仍趋于 \(I\)。求均值时以 (5) 取相关，并用 \(|e^\ell-1-\ell|\le C\ell^2(1+e^\ell)\) 和双边矩界。原硬源中 \(J_U\) 的各固定阶矩由正权平均和逐点次高斯尾上盖。两边的中心极限定理因此给上段所述判别优势，单盒 \(o(D)\) 的总变差补全无需直接相乘到 \(n\asymp D^{-2}\)。

## 可以实际制备的边界反馈

先在外壳上都设为同一个实值 \(b\)，在壳内用原刚度 \(K\) 与真单位角弹簧独立平衡一次。若每次重抽 \(b\sim N(0,1+g_U)\)，则从该壳至角点的**全体嵌套谐和读数**与软源实验 \(\mathsf Q\) 逐有限盒精确同律。外壳读数是 \(b\)，向内逐段附加 (3) 给出的同一组独立创新即证。若每次只选 \(b=\pm\sqrt{1+g_U}\)，两分支公平，则所有这些读数仍有同一协方差。此时端口的负四阶累积量恰为 \(2/(1+g_U)^2\)。

这种硬二分边界可以直接与原自旋实际驱动区分，即便原缺口未知。给定所有原自旋，任何源外壳平均的独立高斯方差都有下界
\[
 \omega_U^\mathsf T B^{-1}\omega_U
     \ge {(\omega_U^\mathsf T\mathbf1)^2\over\mathbf1^\mathsf T B\mathbf1}
     =\tfrac12 .
\tag{9}
\]
因此 \(\mathsf P_{J_U}\) 的密度有与尺度无关的上界 \(1/\sqrt{\pi}\)。在更大的无源外壳 \(U'\) 上，若用至多 \(m\) 个确定幅度作反馈，给定所选幅度 \(b\)，内壳 \(J_U\) 的均值为 \((1+g_U)b/(1+g_{U'})\)，方差为 \((1+g_U)^2(v_{U'}-v_U)\)，直接来自嵌套创新。两壳均增长时，只要 \(m\sqrt{v_{U'}-v_U}\to0\)，可在这些中心开小区间，其总长度趋零而实际离散反馈落在其中的概率趋一。由 (9)，原硬自旋驱动落在同一区间并集的概率趋零。一份内壳实读即使其总变差趋一。固定有限分支的极限在此实验中已被排除，不能另以该分支的正四阶信号代替原 Binder。

原自旋的普通有场采样也给一个连续值的正反馈，能保住 (8) 的全部首阶信号。取 \(v_U^*=1+g_U,\ b_U=v_U^*/(1+v_U^*)<1\)，令
\[
  \nu_U(dt)=
  {\exp[-\Delta_R(t)]\,N(0,v_U^*)(dt)\over
      \int\exp[-\Delta_R(s)]\,N(0,v_U^*)(ds)},\qquad
       \Delta_R(t)=t^2/2-\log\mu e^{tY}.
\tag{10}
\]
从边界幅度 \(t\) 出发，在一份原零场 Ising 实验上施加普通场 \(ta_i\)，平衡后只读一次真实有号磁化 \(Y'\)，然后将外壳设为
\[
                         t'=b_U Y'+\sqrt{b_U}\,\xi,\qquad \xi\sim N(0,1).
\tag{11}
\]
这是联合律 \(\phi_{b_U}(t)e^{tY}\,dt\,d\mu\) 的两次条件更新，(10) 正是其平稳边际。对 \(t>s\) 可用原铁磁场的单调耦合。由零场方差一及正、负均匀磁源的方差上界，\(m'(t)=\operatorname{Var}_{tY}Y\le1\) 对全部 \(t\) 成立。因此取同一高斯噪声时，两份新幅度的平均绝对距离为 \(b_U[m(t)-m(s)]\le b_U|t-s|\)。这给 \(W_1\) 的严格收缩、唯一平稳律及从任意有限一阶矩初态的几何收敛。每轮需新的一份普通磁场平衡抽样，(11) 的轮数不等于物理单站热浴时间。

沿 \(D\to0\) 且 \(U\) 增长时，\(\rho(\nu_U,\mathsf P_{J_U})=o(D)\)。在一维正态下 (7) 给 \(\Delta_R(t)=Dt^4/24+O(D^{3/2}|t|^6)\)，而 \(e^{-\Delta_R}\le1\)。故 (10) 对 \(N(0,v_U^*)\) 的密度至首阶正是 (5) 对 \(J_U\) 的投影。将按 (11) 平稳制备的幅度真正施于外壳后，所有内侧谐和壳读数与角点也由同一个物理核补全，联合总变差仍为 \(o(D)\)。若把 (11) 的原磁输出换成 \(Y'=t+N(0,1)\)，则回到可解的线性高斯递推，平稳边值正是 \(N(0,v_U^*)\)。这两份实际反馈解释了为什么匹配软源可取到单位角方差，也把两者最先出现的差异固定到原磁四阶。

以上没有证明原 \(D_R\) 在无界尺度上保持正量。若一枚增长壳能以尺度一致的优势区分**实际连续磁反馈**下的原场与匹配高斯边界，(1) 即推出原题。只区分上述有限硬分支与软分支，在 \(D_R\to0\) 时同样允许出现。要用这条路线证明原首问，仍需一项来自真实最近邻磁响应的大尺度差异。[原局域系统的物理时间检验](tilted-local-delayed-pin.md)
