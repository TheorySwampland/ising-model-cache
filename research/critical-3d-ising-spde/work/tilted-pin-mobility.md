# 一个体积内能同时驱动多少站

2026-12-01。保持同一枚校准角钳、同一原 Ising 场边际、同一匹配高斯比较和同一总瞬时噪声方差。对边际 Langevin，噪声协方差每行至多有 \(b\) 个非零项时，需要至少 \(N/(b d^2)\) 量级的物理时间才能从软场路径认出原四点，\(d=D_R\)。这个界包括读到整张当前场以后自适应分配迁移率的可逆动力。相邻格块内增加一份公共噪声可以达到此阶，只读平均场与角点就能检验。取 \(b=1\) 恰是原单位站钟的路径尺度。[单位站点白噪声的路径得分、根密度与尺度 (1)–(6)](tilted-pin-path-score.md)

## 固定噪声总量下的界

沿 \(R\to\infty,\ d_R\to0\)，令 \(g=\nabla\Delta(H)\)。\({\sf P},{\sf Q},M,v_R,T\) 沿用同一原校准单钳；\(q_i\) 是未归一的标根四点剖面，\(\sum q_i=d\)。取确定的对称正定迁移矩阵 \(D_s\)，可以依赖物理时刻。假设每行非零项至多 \(b\) 个，\(\operatorname{tr}D_s\le N\)，系数在有限时间内分段连续。两种过程的场噪声同为 \(\sqrt{2D_s}\,dW_s\)，高斯源漂移为 \(-D_sMH\)，硬源漂移为 \(-D_s(MH+g)\)。两边均从各自平衡态出发，每一瞬时生成元保持对应平衡律。对真实归一的两条路径有
\[
    D_{\rm KL}(\mathbb P_\tau\Vert\mathbb Q_\tau)
       +D_{\rm KL}(\mathbb Q_\tau\Vert\mathbb P_\tau)
                              \le C d^2(1+\tau b/N).                      \tag{1}
\]
因为每个方向的动态代价是 \(\tfrac14\int_0^\tau E\,g^{\mathsf T}D_s g\,ds\)。原电流删域估计给各站统一的 \(\|g_i\|_{2,{\sf P}+{\sf Q}}\le C d/N\)。半正定性给 \(2|(D_s)_{ij}|\le(D_s)_{ii}+(D_s)_{jj}\)，故 \(\sum_{ij}|(D_s)_{ij}|\le bN\)。相加并用单时熵即证。允许把几乎全部总迁移率确定地给少数站；对角加速的 \(b\) 仍是一。在格距至多 \(\ell\) 的有限程驱动中可取 \(b\le C(1+\ell)^3\)。[逐端预算及真实路径的熵公式](tilted-pin-path-score.md)

## 格块公共噪声取到时间尺度

将立方划成 \(n_B\) 个格块，体积均与 \(b\) 同阶，边长与 \(b^{1/3}\) 同阶。端部余层可均摊给相邻格块。令
\[
  D={I+\sum_B (b/|B|)\mathbf1_B\mathbf1_B^{\mathsf T}\over
                             1+b n_B/N},\qquad
  D\mathbf1=\gamma\mathbf1,\quad
  \gamma={1+b\over1+b n_B/N}\asymp b .
\]
它由站点独立白噪声及各块独立的公共白噪声实现，\(\operatorname{tr}D=N\)。用 \(q(B)=\sum_{i\in B}q_i\)。两个方向的路径熵，相对各自初态熵所增加的每单位时长，都等于
\[
 {5v_R^3\over48(1+b n_B/N)}
       \left[\sum_i q_i^2+\sum_B {b\over |B|}q(B)^2\right]
                        +o(bd^2/N).                                     \tag{2}
\]
原真力的全向量余项为 \(o_{L^2}(d/\sqrt N)\)，乘 \(D^{1/2}\) 之后至多放大 \(O(\sqrt b)\)。用 \(E T^6=15v_R^3+o(1)\) 得 (2)。其中块和至少为 \(b d^2/N\)，由 Cauchy 直接按块体积加权；由 \(q_i\le Cd/N\) 亦有同阶上界。这些比较对随 \(R\) 增长的块统一。

令 \(\tau=\tau_R\)，比较在同一块动力下的硬源和高斯源。若 \(\tau b d^2/N\to0\)，整条路径总变差趋零。若该乘积趋于无穷，仅两条曲线 \(T,H_x\) 的总变差已经趋一。若乘积介于两个固定正常数之间，两条曲线的总变差有固定正下界，整条路径的总变差有严格小于一的固定上界。此结论允许观测时长短于原单位迁移率钟的体积弛豫时间。

具体地，因 \(M\mathbf1=e_x,\ D\mathbf1=\gamma\mathbf1\)，两条曲线确定
\[
 dI_\gamma={N\,dT+\gamma H_x\,ds\over\sqrt{2N\gamma}},
 \qquad
 \widehat d_\gamma=-6\sqrt{2N/\gamma}\,
                       {\int_0^\tau T^3 dI_\gamma\over\int_0^\tau T^6 ds}.
                                                                            \tag{3}
\]
在高斯参照下 \(I_\gamma\) 有单位布朗增量。在硬源中额外漂移为 \(-\sqrt{\gamma/(2N)}\,\ell(H)\)，旧实场结果给 \(\ell=dT^3/6+o_{L^p}(d)\)。在每个时刻 \(T\) 的密度一致有界，两种平衡都如此。因此 \(\tau^{-1}\int T^6 ds\) 的倒数紧，因为若该均值小于 \(z\)，至少半段时长满足 \(|T|\le(2z)^{1/6}\)。鞅积分的二阶矩为 \(O(\tau)\)，漂移近似的时间平均误差为 \(o_{\mathbb P}(d)\)。当 \(\tau\gamma d^2/N\to\infty\)，(3) 除以 \(d\) 在硬源下趋一、高斯源下趋零，无需时间混合。中间时窗取 \(-\tau^{-1/2}\int T^3 dI_\gamma\)。两边均值之差与 \(\sqrt{\tau\gamma d^2/N}\) 同阶，两边二阶矩由 \(C(1+\tau\gamma d^2/N)\) 上盖。因此 Cauchy 对两密度之差给总变差的正下界。上界由 (1) 的有限熵及 Hellinger 不等式 \(\|\mathbb P-\mathbb Q\|_{\rm TV}\le\sqrt{1-e^{-D_{\rm KL}(\mathbb P\Vert\mathbb Q)}}\) 得到。

对等体积块取 \(b\asymp1/d\) 时，纯软场观测可达到 \(N/d\) 时间阶，所需公共驱动的边长为 \(d^{-1/3}\) 的量级。对任意确定的空间程 \(o(d^{-1/3})\) 的迁移率，保持总白噪声方差时，(1) 排除了这一时间阶上的固定辨识优势。真正逐站运动的硬自旋时钟可在保持原噪声几何的情况下通过外部磁跳查询达到 \(N/d\)；该试验额外使用当时有场 Ising 的磁响应。两种实验的资源、路径律和时间都因此得到定量比较。它们尚未给出原缺口在无限尺度上的正下界。[同一实际原热浴中的磁查询与停止读数](tilted-repeated-magnetic-jump.md)

## 读全场后选择移动位置

若迁移率依赖正在观察的场，选中的站与力相关。对称正定 \(D(H)\) 可根据全场取值，每行仍至多 \(b\) 个非零项，且对每一份场 \(\operatorname{tr}D(H)\le N\)。取使两份扩散均良定义的光滑系数，例如在每个有限 \(R\) 上一致椭圆、有界导数。漂移分别为 \(\operatorname{div}D-D MH\) 和 \(\operatorname{div}D-D(MH+g)\)。两过程以各自 Gibbs 律可逆，散度项在路径比较中相消。此时全部原尺度上仍有
\[
 D_{\rm KL}(\mathbb P_\tau\Vert\mathbb Q_\tau)
    +D_{\rm KL}(\mathbb Q_\tau\Vert\mathbb P_\tau)
              \le C d^2(1+\tau b/N).                                    \tag{4}
\]
因此只要 \(bd\to0\)，即使在各时刻读取全场再集中分配站点速度，\(N/d\) 时长的整份软场轨迹在两律下也渐近相同。此处 \(D\) 是当前场的同一预定函数；历史反馈的时间边际需要另行确定。

关键是对两种平稳场有
\[
       \left\|\max_i|g_i(H)|\right\|_2\le C d/N .                         \tag{5}
\]
以下 \(d<1\)。把原四、六根的逐项绝对 Ursell 核乘全部 \(a\) 后分别记为 \(b^{(4)},b^{(6)}\)，其一、二根边际用相应的一个或两个下标表示。逐站根界给 \(b^{(s)}_i\le C d^{s/4}/N,\ s=4,6\)。还有两根界 \(b^{(s)}_{ij}\le C/N^2\)。四根由 \(b^{(4)}_{ij}\le2\pi_i\pi_j\) 已知。对六根，在两枚按 \(a\) 积分的标记之间取旧的六阶键导数恒等式。热导项非负，剩下的分割至多为
\[
    C\{\pi_i q_j+\pi_j q_i+b^{(4)}_{ij}\}
\]
（两枚自由源收缩的方差为一）。这给六根的二根上界，亦包含重根。[六阶键导数与正分割 (2)](dipole-connected-vertex.md) · [一根预算 (2)](tilted-pin-path-score.md)

以绝对值估计沿射线的力积分，令 \(U(H)={\cal B}([a|H|]^4)\)。在每份原电流分量上直接使用两域磁压展开 \((1-e^{-2L_C})_+\le 2|L_C|\)。二阶项的核是删域二点差；四阶项是正删域四点核差；其余在每份分量上至多为 \(C U(H)^{3/2}\)。给定提议端点，二点核差平均后给已标四根。四点核差平均、再乘 \(P_{ij}\)，逐项由相应六根上盖：在原有符号场分量公式的四阶系数中，另一项为两个非负删域二点核的乘积。乘末端 \(|H_j|\) 积分并对乘积作算术几何平均，遂有逐样本界
\[
 |g_i(H)|\le C\sum_{s=4,6}\sum_j b^{(s)}_{ij}|H_j|^{s-1}
                         + C U(H)^{3/2}\sum_j P_{ij}|H_j| .              \tag{6}
\]
这里只用已标分量的上盖，未用有符号外场下的逐分量正性。[两域的绝对压力余项及精确分量 (1)–(4)](tilted-physical-killing.md)

为控制 (6) 的全空间最大值，用普通空间平均剥去全部站共享的场 \(T\)，写 \(\eta=H-T\mathbf1\)。设每个预定的行权 \(h_{ij}\ge0\) 都有 \(\sum_jh_{ij}\le1,\ \max_jh_{ij}\le C/m\)。只要 \(m\ge c R^\alpha\) 对某个固定 \(\alpha>0\)，任一固定整数 \(r\ge1,\ p<\infty\) 均有
\[
        \left\|\max_{i\le N}\sum_j h_{ij}|H_j|^r\right\|_p\le C_{p,r,\alpha}.
                                                                            \tag{7}
\]
证明可取 \(r\ge2\)，其余由 Hölder。两种势的 Hessian 均至少为 \(B_0=KL+e_xe_x^{\mathsf T}\)。故以 \(B_0^{1/2}H\) 为坐标，两律的 Poincaré 常数至多为一。令 \(P_0=I-\mathbf1\mathbf1^{\mathsf T}/N\)，有 \(P_0B_0^{-1}P_0=G_0=(KL)^+\)，可由带针的裸场按常数平移积分直接验证。逐行令 \(F_i=(\sum_jh_{ij}|\eta_j|^r)^{1/r}\)。在上述坐标中，\(\eta\) 到加权二范数的 Lipschitz 常数平方至多
\[
 \|\operatorname{diag}(\sqrt{h_i})G_0\operatorname{diag}(\sqrt{h_i})\|
  \le\sup_j\sum_l h_{il}|G_{0,jl}|\le C_K(m^{-1/3}+R^{-1}).
\]
中式用加权 Schur 检验，末式用自由盒 Coulomb 核，在距离 \(m^{1/3}\) 内付最大密度、外部付总质量。到无穷范数的 Lipschitz 常数由 \(G_0\) 的有界对角控制。插值知 \(F_i\) 的 Lipschitz 常数至多 \(C_{K,r}(m^{-1/3}+R^{-1})^{1/r}\)。逐站统一矩给 \(\sup_i EF_i\le C_r\)。对中心 \(F_i\) 的幂反复使用上述 Poincaré 界，得对任意固定 \(n\)，\(\|F_i-E F_i\|_n\le C_n\operatorname{Lip}(F_i)\)；例如对偶次幂递推，\(\operatorname{Var}(|F_i-EF_i|^{j})\le j^2\operatorname{Lip}(F_i)^2 E|F_i-EF_i|^{2j-2}\)。在 \(N\asymp R^3\) 行取最大只付 \(N^{1/n}\)，先取充分大的固定 \(n\) 即由 \(m\ge cR^\alpha\) 吸收。加回具有全部统一矩的同一 \(T\) 即得 (7)。[固定刚度的三维 Neumann 核](tilted-local-stiffness.md) · [单钳的 Hessian 及场矩](tilted-local-rejection.md)

在 (6) 的两项分别取行权 \(N b^{(s)}_{ij}/(C d^{s/4})\)，可用 \(m\asymp N d^{s/4}\)。最后一项取 \(NP_{ij}/C\)，可用 \(m\asymp\chi_R\)，因为 \(\max a_i^2\le C/(N\chi_R)\)。题面原硬自旋下界 \(Nd\gtrsim\chi_R\) 及已有的全尺度 \(\chi_R\gtrsim R^{4/3}\) 给最小的 \(Nd^{3/2}\gtrsim R^{1/2}\)。故三组行权均满足 (7)。再用 \(\|U\|_p\le C_p d\) 和 Hölder，(6) 给出 (5)，无需选易感率记录。最后用 \(\sum_{ij}|D_{ij}(H)|\le bN\) 逐样本控制路径代价即得 (4)。[原硬自旋和磁化率下界的来源](path-entropy.md) · [公开的临界二点不等式](https://arxiv.org/abs/2404.05700)

## 主动磁查询也可自由挑站

同一逐站估计还给真正热浴中一个与选站政策无关的结论。令 \(r_{ij}(H)=1-W_{ij}(H)/P_{ij}\) 为当时校准的拒绝概率，\(u_i(H)=\sum_jP_{ij}r_{ij}(H)\) 为将一枚原提议器放在 \(i\) 时的拒绝速率。对任意固定 \(1\le p<\infty\) 有
\[
  \left\|\max_i u_i(H)\right\|_{L^p({\sf P})}
       +\left\|\max_i|g_i(H)|\right\|_{L^p({\sf P})}\le C_p d/N ,
 \qquad E_{\sf P}\max_i u_i(H)\ge c d/N .                                \tag{8}
\]
力的证明在 (7) 中取需要的矩阶即可。对速率，使用 (6) 的同一电流上盖，只需去掉 \(H_j\) 的末端因子以及射线积分，四、六根项的场幂改为 \(s-2\)，余项为 \(C\pi_i U(H)^{3/2}\)。(7) 再给所需最大值。下界用 \(E_{\sf P}\sum_i u_i(H)\asymp d\) 的原单钳预算。力亦有同阶的一阶下界：写 \(\ell=\sum_i g_i\)，原恒等式 \(E[H_x\ell]=1-EH_x^2\ge cd\)。固定大 \(A\)，用 \(\|\ell\|_2\le Cd\) 和 \(H_x\) 的次高斯尾扣除 \(|H_x|>A\)，得 \(E|\ell|\ge c'd\)。因而即使可读全图并选出最强非线性力，\(N\max_i|a_i[(GaH)_i-\mu_{aH}\sigma_i]|\) 仍与 \(d\) 同一量级。这里须测条件磁化，\((GaH)_i\) 指 \(\sum_j G_{ij}a_jH_j\)。

设外部观察者在时间 \(s\) 用非负可预测权 \(p_i(s)\) 分配一枚提议器，满足 \(\sum_i p_i(s)\le1\)。可使用完整真实环境和所有已出的标记，移动位置不收费；在选定位置仍按原磁导纳 \(P_{ij}\) 和原有场提议核产生独立新查询。则对任何 \(\tau>0\) 和任何这样的选站政策，
\[
       \Pr(\text{至 }\tau\text{ 至少拒绝一次})
          \le E \int_0^\tau\sum_i p_i(s)u_i(H_s)\,ds
          \le C\,\tau d/N .                                              \tag{9}
\]
环境可用原硬自旋及白噪声联合时钟；(9) 只需其平稳单时律，选择不反作用于它。普通不间断行走已经在 \(N/d\) 时间内获得固定的真实拒绝概率。因此只靠观察环境挑最好站、跨格远跳、或在一次拒绝前改变部署，都无法提前这一数量级。若可在选站之后另行偏置目标端点、增加总提议强度或预读本次电流，所用的物理试验已改变，需要另算速率。[真实时钟上的可达到等待时间 (1)](tilted-repeated-magnetic-jump.md)
