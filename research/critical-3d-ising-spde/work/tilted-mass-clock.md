# 磁腿质量网的真实频带与有向磁响应

2026-12-01，作者推导。取原自旋、均匀站点白噪声和率一真实热浴，保持 \(K_R=k/R\)，\(k\) 为足够大的固定数。三维原二点满足过去易感率包络 \(\chi_r/\chi_R\le C(r/R)^\zeta,\ \zeta>1\) 的记录上，所有充分高的空间余弦模在各自的物理时间窗内，整份路径都逼近独立的标准 Ornstein–Uhlenbeck 轨迹。相对熵误差对格点的总数一致，且可同时保留初时完整自旋、加权均值和全部低模。此结论无需假设原磁化高斯化。相反，若 Binder 缺口趋零，一个固定非主低模已可被迫携带比自身裸弛豫时间更长的实际磁响应。静态校准与原临界 Hubbard 制备直接使用已有结果。[校准质量、横模迹与 Hubbard 比较](tilted-local-mass-match.md) · [平质量的零模动力式](tilted-local-zero-mode.md)

## 两种平均与真实磁化

记 \(\Lambda\) 为自由边界高斯网，\(N=|\Lambda|\asymp R^3\)，其格 Laplace 为 \(L\)。原自旋取题定临界自由态，磁源 \(X_i=a_i\sigma_i,\ Y=\sum_iX_i,\ \mu Y^2=1\)，\(\pi_i=\mu(X_iY)\)，\(B=K_R L+\operatorname{diag}\pi\)，\(d=3-\mu Y^4,\ \epsilon=(d/3)^{1/4}\)。在校准联合平衡态 \(\Pi\) 中，场方程为 \(dH=(-BH+X)\,du+\sqrt2\,dW\)，自旋以原近邻耦合和 \(a_iH_i\) 的条件热浴运行。给定自旋，\(BH-X\) 是协方差 \(B\) 的中心高斯。令 \(t=\pi^{\mathsf T}H,\ s=N^{-1}\sum H_i,\ F=t-Y\)。给定自旋和横场 \(H-t{\bf1}\)，\(F\) 为标准正态。若 \({\cal H}\) 是全局域时钟的非负生成元，则
\[
     ds=-F\,du/N+\sqrt{2/N}\,dW_0,\qquad
               N{\cal H}s=F,\qquad {\cal E}(t)=\|\pi\|_2^2\asymp1/N .
 \tag{1}
\]
加权 \(t\) 与 \(Y\) 的差给出普通空间平均 \(s\) 的漂移。实际磁化的有向响应在所有 \(u\ge0\) 满足
\[
 0\le C(u):=\operatorname{Cov}_\Pi(F(0),Y(u))\le1+C_k/\sqrt k,\qquad
 \int_0^\infty C(u)\,du=N\operatorname{Cov}_\Pi(s,Y).                \tag{2}
\]
符号直接用原动力。由可逆性 \(C(u)=N{\cal E}(s,e^{-u{\cal H}}Y)=\sum_i E_\Pi\partial_{H_i}e^{-u{\cal H}}Y\)。场线性漂移的非对角元非负，自旋热浴对所有邻居和本站场递增，共用白噪声和更新均匀数保持 \((H,\sigma)\) 的逐坐标顺序，故每项非负。面积从 (1) 积分得出。可先在自由外盒应用，再耗尽。全格的中心化读数没有零频原子，理由同平质量稿的有限支撑换律。

对上界，\(0\le\langle F,e^{-u{\cal H}}s\rangle=N{\cal E}(s,e^{-u{\cal H}}s)\le1\)，\(F\) 的自相关亦非负。对 \(l={\bf1}/N,\ C_\pi=B^{-1}-{\bf1}{\bf1}^{\mathsf T}\)，质量稿的核界给 \(l^{\mathsf T}C_\pi l\le C/k\)。给自旋后 \(s-t\) 的条件均值为 \(l^{\mathsf T}C_\pi X\)，其平方上盖为 \(2(l^{\mathsf T}C_\pi l)D_\pi(X)\)，其中 \(D_\pi(X)=X^{\mathsf T}C_\pi X/2\)。质量稿的指数矩给 \(E_\Pi D_\pi\le C_k\)。因此 \(\|s-t\|_2\le C_k/\sqrt k\)，在 \(Y=s-F+(t-s)\) 中即得 (2)。若 \(d\to0\)，按已知加权均值的总变差结论与 Hubbard 端实轴估计，\(\operatorname{Var}_\Pi Y\asymp\epsilon^{-2}\)。上界也可直接用自旋边际相对 Hubbard 的 \(e^{D_\pi}\) 一致二次矩。因此面积等于 \(N\operatorname{Var}_\Pi Y[1+O_k(\epsilon)]\)，固定比例须留至 \(c_k N/\epsilon^2\) 以后。平质量稿的可逆极大估计用 \({\cal E}(t)\) 代入，亦给加权均值在 \(o(N/\epsilon^2)\) 内进入固定中心带的平稳概率趋零。[原 Hubbard 实轴包络与中心质量](path-entropy.md)

## 所有高模在自己的真实时间上

以 \(v_\ell\) 为 \(\Lambda\) 上无权 Neumann Laplace 的实正交余弦，\(\ell=0\) 对应常数。对于 \(\ell\ne0\) 置
\[
       \gamma_\ell=K_R\lambda_\ell(L),\qquad
       \theta_\ell=N\gamma_\ell\asymp k|\ell|^2,\qquad
       V_\ell(u)=\sqrt{\gamma_\ell}\,v_\ell^{\mathsf T}H(u).
\]
保留初时全部自旋、\(t(0)\) 和全部 \(0<|\ell|\le m\) 的 \(V_\ell(0)\)，记为 \({\cal I}_m\)。同时观察
\[
     {\cal P}_{m,T}=\big\{\,V_\ell(u/\gamma_\ell):
                       |u|\le T,\ |\ell|>m\,\big\}.
\]
各条记录都在同一份真实平稳路径上。以 \({\cal O}_{m,T}\) 表示相同数量、各在 \([-T,T]\) 运行的独立平稳标准 OU（漂移 \(-x\)，噪声 \(\sqrt2\)）。取 \(\delta=\min\{(\zeta-1)/2,1/2\}\)，则对 \(1\le m\le O(R)\) 有
\[
 {\rm KL}\!\left(\mathcal L_\Pi({\cal I}_m,{\cal P}_{m,T})
                 \,\big\|\,\mathcal L_\Pi({\cal I}_m)\otimes
                              \mathcal L({\cal O}_{m,T})\right)
                  \le C_k(1+T)m^{-\delta}.                            \tag{3}
\]
因此即使取 \(T=o(m^\delta)\)，任何对全部高模路径的非线性读数也具有同一总变差比较。一个波长为 \(R/|\ell|\) 的模实际运行时间为 \(T/\gamma_\ell\asymp T R^3/(k|\ell|^2)\)。任意仅依初时资料的事件若概率为 \(p>0\)，由相对熵的条件分解，其条件高模路径相对同一 OU 记录的熵至多为 (3) 右侧除以 \(p\)。这也明确了选取稀有中心起点的代价。

## 磁均值在短空间波段的费用

在非常数余弦空间写
\[
 G_0=(K_RL)^+,\quad E=\operatorname{diag}\pi-\pi\pi^{\mathsf T},
 \quad S=G_0^{1/2}E G_0^{1/2},\quad A=(I+S)^{-1},\quad
 Z=G_0^{1/2}(X-\pi Y),\quad Q_m=1_{\{|\ell|>m\}} .
 \tag{4}
\]
沿用质量稿的高斯分解，给定 \((\sigma,t)\)，整个 \(V(0)\) 向量的条件协方差为 \(A\)，条件均值为 \(AZ\)，且 \(2D_\pi(X)=Z^{\mathsf T}AZ\)。\(A\) 的谱在 \([(1+C/k)^{-1},1]\) 内。[校准网的横场坐标与指数矩 (1)–(5)](tilted-local-mass-match.md)

需要从原热态传入真实时钟的是下式，它在本次记录上对全部 \(d\) 统一，
\[
                 E_\Pi\|Q_m AZ\|^2\le C_k m^{-\delta}.               \tag{5}
\]
给 Hubbard 变量 \(t\) 后，自旋参照是普通场 \(\mu_t\)。质量稿的中心协方差比较和热核迹尾已给 \({\rm tr}(Q_m{\rm Cov}_{\mu_t} Z)\le C_k m^{1-\min\{2,\zeta\}}\)。对条件均值只需一个补充估计。取 \(t\ge0\)，写 \(\Delta(t)=t^2/2-\log\mu e^{tY}\)，\(\delta_i(t)=t\pi_i-E_{\mu_t}X_i\)，则 \(0\le\delta_i\le C t/N,\ \sum\delta_i=w(t)=\Delta'(t)\le t\)。故 \(\|\delta-\pi w\|_2^2\le C t w/N\)。由 \(\|Q_mG_0^{1/2}\|^2\le CN/(k m^2)\)，
\[
      \|Q_m E_{\mu_t}Z\|^2\le C\,t w(t)/(k m^2)
                                    \le C\Delta(t)/(k m^2).            \tag{6}
\]
负 \(t\) 用对称性。质量稿中的 Lee–Yang 逐因子界 \(t w(t)\le4\Delta(t)\) 及 \(E_{\rm Hub}\Delta(t)\le C\) 给 \(E_{\rm Hub}\|Q_m Z\|^2\le C_k[m^{1-\min\{2,\zeta\}}+m^{-2}]\)，不需先令 \(d\to0\)。转到真实自旋边际用密度 \(e^{D_\pi}/E_{\rm Hub}e^{D_\pi}\)。Schwarz 将 \(E_{\rm Hub}[ e^{D_\pi}\|Q_m Z\|^2]\) 上盖为 \((E_{\rm Hub}\|Q_m Z\|^2)^{1/2}(E_{\rm Hub}[e^{2D_\pi}\|Z\|^2])^{1/2}\)，后项由指数矩及 \(\|Z\|^2\le C D_\pi\) 统一控制。最后 \(\|Q_m(A-I)\|\le\|Q_m S\|\le C/(km)\)，由 (4) 及 \(\|E\|\le C/N\)。这证明 (5)。

## 真实漂移的可和余项

在第 \(\ell\) 模的物理方程中，相对于裸 OU 的漂移差为 \(r_\ell=v_\ell^{\mathsf T}(X-\operatorname{diag}\pi\,H)\)。存在逐模的定号恒等式
\[
 \gamma_\ell^{-1}E_\Pi r_\ell^2
       =E_\Pi|\langle v_\ell,AZ\rangle|^2+
          \frac{N|\langle \pi,v_\ell\rangle|^2}{\theta_\ell}
                               +\langle v_\ell,SASv_\ell\rangle .     \tag{7}
\]
令 \(h_\ell=v_\ell^{\mathsf T}H\)。由真实生成元 \({\cal H}h_\ell=v_\ell^{\mathsf T}(BH-X)\)，有 \({\cal E}(h_\ell)=1,\ \|{\cal H}h_\ell\|_2^2=v_\ell^{\mathsf T}B v_\ell\)。将 \(r_\ell=\gamma_\ell h_\ell-{\cal H}h_\ell\) 展开，得到 (7) 的第一项加上 \(\langle v_\ell,(A-I)v_\ell\rangle+\gamma_\ell^{-1}\sum_i\pi_i v_\ell(i)^2\)。用 \(I-A=S-SAS\) 及 \(S\) 的定义即证。两个各自含 \(\sum_i\pi_i v_\ell(i)^2/\gamma_\ell\) 的项完全抵消，之后才能在三维对所有模求和。

第二项的高模总和至多为 \(C/(km^2)\)，因为 \(N\|\pi\|_2^2\le C\)。对第三项，写 \(D=\operatorname{diag}(\theta_\ell)\)，使 \(S=D^{-1/2}(NE)D^{-1/2}\) 于非常数空间成立（中间取其压缩）。Schatten 不等式给
\[
 {\rm tr}(Q_mSASQ_m)\le\|Q_m S\|_{\rm HS}^2
   \le C\left(\sum_{|\ell|>m}\theta_\ell^{-2}\right)^{1/2}
          \left(\sum_{\ell\ne0}\theta_\ell^{-2}\right)^{1/2}
   \le C k^{-2}m^{-1/2}.                                              \tag{8}
\]
由 (5)、(7)、(8)，\(\sum_{|\ell|>m}\gamma_\ell^{-1} E_\Pi r_\ell^2\le C_k m^{-\delta}\)。若 \(\nu_\ell\) 是真实可逆动力中 \(V_\ell\) 的谱测度，则 \(\int (\omega/\gamma_\ell-1)^2\,d\nu_\ell=\gamma_\ell^{-1}E r_\ell^2\)。这给原动力的空间模式分辨时间谱，无需假设磁化弛豫指数。

证明 (3) 时先保持 \({\cal I}_m\) 原律，条件于它只将初始高模换为独立标准正态。由 (4) 的高斯条件律，初始相对熵为
\[
 \tfrac12\!\left[E\|Q_m AZ\|^2+{\rm tr}(Q_m(A-I)Q_m)
                          +\log\det(I+Q_m S Q_m)\right]
 \le\tfrac12[E\|Q_m AZ\|^2+{\rm tr}(Q_m SASQ_m)] .                   \tag{9}
\]
行列式取高模子空间。其来源是给低模后的高模精度恰为 \((A^{-1})_{hh}=I+Q_m S Q_m\)，上界用 \(\log\det(I+D)\le{\rm tr}D\) 及 (7) 所用的抵消。

在正向比较过程中，仅在各模自己的物理区间 \([0,T/\gamma_\ell]\) 将 \(h_\ell\) 漂移改为 \(-\gamma_\ell h_\ell\)，其它场分量、原自旋更新核均按原公式运行。目标区间上的高模遂是独立 OU，并独立于 \({\cal I}_m\)。按真实平稳路径计算的连续漂移相对熵为 \(T\sum_{|\ell|>m}E r_\ell^2/(4\gamma_\ell)\)。这是在共同**物理时间**中逐站白噪声作正交变换后的 Girsanov 公式，各模截止只决定何时撤掉其漂移差。可先对场幅停止。固定格场维数下两种漂移至多线性增长、磁强迫有界，两个过程均非爆炸，解除停止保留相对熵上界。硬自旋的条件更新率在两份路径似然中相同。给时间零的真实完整状态后，反向过去与正向未来条件独立且同用原可逆生成元。因此双侧比较只将动态费用乘二，初始费用仍只付 (9) 一次。数据处理和 (5)、(8) 给 (3)。可首先在自由外盒做此方向的漂移比较。全格的有限辅助场也可直接在同一组真实更新噪声中改变有限维连续漂移。

## 带变号剖面的低频磁读数

校准网还有另一块谱。在 \(\Lambda\) 内给磁源外留一只固定宏观小球，令 \(k\) 充分大但不随 \(R\) 改变。则 \(NB\) 至少有一个非主实本征向量 \(v\)，\(\|v\|_2=1\)，满足
\[
        NBv=\beta v,\qquad c k\le\beta\le C k,\qquad
        |\alpha_v|:=|\sqrt N\,\pi^{\mathsf T}v|\ge c .                \tag{10}
\]
向量和本征值可以随格长选取。写 \(e={\bf1}/\sqrt N,\ w=N\operatorname{diag}\pi\)，\(0\le w\le C I\)，\(\langle e,we\rangle=1\)。由常数试探，正的单位基态 \(v_0\) 有本征值 \(\beta_0\le1\)。Neumann 非常数谱隙给 \(\|v_0-e\|\le C/\sqrt k\)，从而 \(\beta_0\ge\langle v_0,wv_0\rangle\ge1/2\)。在无源球内取非负光滑测试向量 \(f\)，离散系数为 \(O(N^{-1/2})\)，使 \(\langle e,f\rangle\ge c,\ \|NB f\|\le C k\)。此时 \(\langle NB e,f\rangle=0\)。其基态贡献 \(\beta_0\langle e,v_0\rangle\langle v_0,f\rangle\ge c'\)。本征值 \(>Dk\) 的尾项至多 \(\|we\|\|NB f\|/(Dk)\le C/D\)。选固定大 \(D\)，剩余贡献的绝对值有固定下界。由最小最大原理该区间内的非主模本征值至少 \(ck\)，个数被同区间的 Neumann 计数统一上盖，故其中一个模有 \(|\langle NB e,v\rangle|=|\alpha_v|\ge c\)。这样的 \(v\) 必须变号。

用这枚实际确定的剖面测 \(Y_v=\sqrt N\,v^{\mathsf T}X,\ h_v=v^{\mathsf T}H/\sqrt N,\ W_v=\sqrt N\,v^{\mathsf T}(BH-X)=\beta h_v-Y_v\)。本征方程给 \(N{\cal H}h_v=W_v\)。给自旋 \(W_v\) 是方差 \(\beta\) 的中心高斯。于是相同**变号**剖面的局域力与未来磁化仍有正响应。若 \(\nu\) 是 \(W_v\) 的时间谱除以 \(\beta\)，\(\nu\) 是概率律，且
\[
 C_v(u)=\beta^{-1}\operatorname{Cov}_\Pi(W_v(0),Y_v(u))
   =\int[(\beta/N)/\omega-1]e^{-u\omega}\,d\nu(\omega),\quad
 0\le C_v(u)\le1,\quad
             \int_0^\infty C_v(u)du=N\operatorname{Var}_\Pi(Y_v)/\beta^2 .
 \tag{11}
\]
确实 \(\int (\beta/N)\omega^{-1}\,d\nu=1\)，面积使用 \(E[h_v\mid \sigma]=Y_v/\beta\)。递减函数的协方差给符号，非退化时 \(u>0\) 严格正且只出现一个峰。[单谱符号变换的推导 (2)](tilted-local-zero-mode.md)

在 \(d\to0\) 的这些记录上 \(\operatorname{Var}_\Pi(Y_v)\asymp_k\epsilon^{-2}\)。要确认该估计对随格长选取的 \(v\) 一致，先由裸场的热核支配 \(e^{-uB}\preceq e^{-uK_RL}\)（逐核比较）在 \(u=N/k\) 处得 \(\|v\|_\infty\le C/\sqrt N\)。因此 \(Y_v-\alpha_vY\) 的源系数模逐站由 \(Ca_i\) 盖住，且其与 \(Y\) 在原零场的磁协方差恰为零。给定 Hubbard 参数 \(t\)，这份残差的均值模至多 \(C|\Delta'(t)|\)，由 (6) 前的非负缺失磁腿求和。其中心波动的各固定阶矩由零场磁协方差上盖，且 \(|\Delta'(t)|\le Cd|t|^3\) 与原 Hubbard 尾界保证所需均值矩一致有界。再用 \(e^{D_\pi}\) 的二次矩转到实际自旋边际，得到 \(\|Y_v-\alpha_vY\|_{L^2(\Pi)}\le C_k\)。结合 (2) 所用的原磁化幅度及 (10) 即证。

在 (11) 的面积谱中，仅取 \(\omega\ge\Omega\) 的正部至多 \(1/\Omega\)，因 \(\int (\beta/N)\omega^{-1}d\nu=1\)。取 \(\Omega=2\beta^2/(N\operatorname{Var}_\Pi Y_v)\)，则真实 \(\omega\le C_k\sqrt d/N\) 的部分承担至少一半面积。真实迟滞 \(u\ge c_k N/\sqrt d\) 也承担至少一半，因为 \(C_v\le1\)。这枚非主裸模的频率本来是 \(\beta/N\asymp k/N\)，所得更低动力频带来自其与原宽磁腿的耦合。高模的 (3) 已将能从短空间波段读到的初始磁信息压到零。低模出现长的正迟滞仍与 \(d\to0\) 相容。尚缺能排除该迟滞或强制原加权平均提前回返的三维估计。
