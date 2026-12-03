# 单钳磁跳在任意硬构形下的供应

采用原临界无限体积零场自由态的固定正探针，记方差归一磁化为 \(Y=\sum_i a_i\sigma_i\)，\(d=3-\mu Y^4\)。旧单钳实验在含 \(N\asymp R^3\) 个站点的自由立方中，以固定充分大刚度 \(K\) 运行真实场 Langevin 和单位自旋热浴。每次磁提议用现场的原 Ising 协方差抽取拒绝位。记 \(W\) 为从平稳联合律和独立均匀行走起点出发至首次拒绝的时间。此前的条件 Poisson 逼近处理 \(d\tau/N\) 有界的时窗，保留实际场的随机暴露。本稿从固定硬构形的高斯条件律得到对所有时长的一条指数界。[原磁提议与条件 Poisson 式 (1)–(3)](../../critical-3d-ising-spde/work/tilted-repeated-magnetic-jump.md)

沿任何 \(d\to0\) 的尺度序列，存在确定的 \(e_R\to0\)，使每个 \(\tau\ge0\) 都满足
\[
 \Pr(W>\tau)\le \exp[-(b_K-e_R)d\tau/N],\qquad
 b_K=\frac{1+g}{2(2+g)}.                                             \tag{1}
\]
这里 \(g\) 是三维 Neumann 八分格上 \(KL\) 的角点 Green 值，\(L\) 为无权图 Laplace。界也适用于先固定任意硬构形、从该构形的软场条件平衡启动并将硬构形一直冻结的实验。查询用的 Ising 协方差始终是给定当前场的原 Gibbs 响应。实际存在确定的冻结构形，在其上对全部 \(\tau\) 同时有 \(\Pr(W>\tau)\ge\exp[-(b_K+e_R)d\tau/N]\)。因而 (1) 的系数是对全部冻结构形一致时可取的最佳首阶系数。此结论没有假定单位硬自旋热浴的谱隙。

## 任意硬构形的条件均值

设 \(G_{ij}=\mu(\sigma_i\sigma_j)\)，\(P_{ij}=a_iG_{ij}a_j\)，\(\pi=P\mathbf1\)，\(x\) 为原装置的源外角点。条件于整份硬构形，场 \(H\) 的律是 \(N(m,C)\)，其中
\[
 B=KL+\operatorname{diag}\pi+e_xe_x^{\mathsf T},\qquad
 C=B^{-1},\qquad m=C(a_i\sigma_i)_i .
\]
原体探针有 \(\|\pi\|_\infty\le c/N\)，\(\sum_i\pi_i=1\)，\(a_*=\max_i a_i\le c/\sqrt{N\chi_R}\)。原易感率下盖使 \(R^2a_*\to0\)。旧电阻估计给充分大固定 \(K\) 下 \(0\le C_{ij}\le t_0<1\)，特别 \(\|C\|\le N\)。[条件高斯协方差及式 (21)](../../critical-3d-ising-spde/work/tilted-local-boundary.md) · [原磁源的尺寸](../../critical-3d-ising-spde/work/tilted-dipole-local-field.md)

令 \(y=Y(\sigma)\)。对每个构形都有
\[
 \|m-(y/2)\mathbf1\|_\infty
     \le (c/K)(R^2a_*+|y|).                                           \tag{2}
\]
确实 \(\sum (\pi_i+\mathbf1_{i=x})m_i=y\)，故 \(y/2\) 是 \(m\) 的加权平均。Neumann 伪逆 \(L^+\) 的对角一致有界，故逐元绝对值有界。其行绝对和至多 \(cR^2\)，这是将中心化热核从零积至 \(R^2\) 时用行绝对和至多二，随后用余弦基给的逐元 \((c/N)e^{-cs/R^2}\) 积分。把 \(L^+/K\) 作用在 \(Bm=(a_i\sigma_i)\) 上，得到 \(m\) 减去其均匀平均。上式的行和界控制源项与 \(\pi_i m_i\)，逐元界控制角点的 \(m_x\)。因此 \(\operatorname{osc}m\le(c/K)(R^2a_*+\|m\|_\infty)\)。用 \(\|m\|_\infty\le|y|/2+\operatorname{osc}m\) 吸收右侧，即得 (2)。以下固定 \(K\) 使 (2) 中 \(|y|\) 的系数小于 \(1/4\)。

## 逐站截断后的磁响应

对场值 \(h\) 令 \(W_{ij}(h)=a_i a_j\operatorname{Cov}_{ah}(\sigma_i,\sigma_j)\)，\(q_i(h)=\sum_j(P_{ij}-W_{ij}(h))\)，\(Q(h)=\sum_i q_i(h)\)。Ding–Song–Sun 与 FKG 给 \(0\le W_{ij}\le P_{ij}\)。以下 \(E_\sigma\) 表示在固定硬构形的 \(N(m,C)\) 下平均。取逐站截断 \(v_i(h)=q_i(h)\wedge(\sqrt d/N)\)。核心估计为
\[
 \inf_{\sigma} E_\sigma\sum_i v_i(H)\ \ge\ (b_K-o(1))d.               \tag{3}
\]

先在 \(|y|\le A\sqrt{\log(1/d)}\) 内计算，\(A\) 为稍后选定的固定数。以 \(b_{ijkl}=-a_i a_j a_k a_l\kappa_\mu(\sigma_i,\sigma_j,\sigma_k,\sigma_l)\ge0\) 记零场四根权，令 \(u_i(h)=\tfrac12\sum_{jkl} b_{ijkl}h_kh_l\)。已有的平移根界是 \(\sum_{jkl} b_{ijkl}\le c d/N\)，而 \(\sum_{ijkl} b_{ijkl}=d\)。给定构形后每个 \(H_i\) 的任一固定阶矩范数都在 \(c_p(1+|y|)\) 以下。[逐站根界 (2)](../../critical-3d-ising-spde/work/tilted-pin-path-score.md)

在此窗口，有符号压力展开给
\[
 E_\sigma\sum_i|q_i(H)-u_i(H)|=o(d),\qquad
 \|u_i(H)\|_{L^2(E_\sigma)}\le c (d/N)(1+|y|)^2.                      \tag{4}
\]
为核对误差，置 \(S(h)=\sum b_{ijkl}(|h_i|+2)(|h_j|+2)(|h_k|+2)(|h_l|+2)\)，则 \(\|S(H)\|_p\le c_p d(1+|y|)^4\)。当 \(S(h)\) 小于固定小常数，在 \(h+s\mathbf1+t w\)、\(|s|,|t|\le1\)、\(\|w\|_\infty\le1\) 的复圆盘中，四次之后的对数母函数系数绝对和至多 \(cS(h)^{3/2}\)。这是旧有符号展开直接对逐坐标复参数取绝对值的界。两次 Cauchy 微分并对所有实 \(w\) 取上确界，恰给 (4) 左边在好集上的被积项。坏集用 \(\sum q_i\le1\)、\(\sum |u_i|\le cS\) 和 \(S\) 的任意高矩控制。由于 \(d^{1/2}(1+|y|)^6\to0\) 一致，得到 (4) 首式。次式由逐根界与高斯矩直接得出。于是截断损失至多为 (4) 首式加 \((N/\sqrt d)\sum_i E_\sigma u_i^2=o(d)\)。[零场有符号压力余项 (7)](../../critical-3d-ising-spde/work/tilted-harmonic-memory.md)

令 \(D_{kl}=\sum_{ij}b_{ijkl}\)。矩阵 \(D\) 半正定，因为任意实场下每对自旋的协方差在零场达到最大值，在任意有符号方向作二阶微分后再以 \(a_i a_j\ge0\) 求和即可。故
\[
 E_\sigma\sum_i u_i(H)=\tfrac12\sum_{kl}D_{kl}C_{kl}+\tfrac12m^{\mathsf T}Dm
                    \ge (b_K+o(1))d .                                  \tag{5}
\]
第一个等号后的首项可以独立校准。在两站均远离角点、互相也相距至少 \(l\to\infty\) 时，\(C_{kl}=(1+g)/(2+g)+o(1)\) 一致；近根或近针的 \(D\) 总权至多 \(cl^3/N\)。取 \(l^3=o(Nd)\)，硬自旋下盖 \(Nd\gtrsim\chi_R\to\infty\) 允许这一选择。除以 \(2d\) 后即得 \(b_K\)。仅使用独立常数方向的高斯方差 \(1/2\) 也足以在 (5) 中给出 \(1/4\) 的系数。[校准质量下的远根协方差及近根权，式 (25) 后](../../critical-3d-ising-spde/work/tilted-local-boundary.md)

余下 \(|y|>A\sqrt{\log(1/d)}\)。利用翻号取 \(y>0\)。对同一张图逐站补场至 \(h_i^+=\max(h_i,1)\)。记 \(\delta_i=a_i(1-h_i)_+\)，沿这段场插值，有
\[
 \sum_i |q_i(h^+)-q_i(h)|
       \le c\sqrt{\delta^{\mathsf T}G\delta}
       \le c\Big[\sum_i\pi_i(1-h_i)_+^2\Big]^{1/2}.                     \tag{6}
\]
为证首式，将左侧取成与任意 \(\|w\|_\infty\le1\) 配对的上确界。沿场段的导数是 \(\sum w_i a_i\sigma_i,Y,\delta\cdot\sigma\) 的三阶累积量。头两个观测在段上任意场下中心化后都具有方差代理一的次高斯界，因为它们的方差在任意进一步倾斜下均可由 \(a^{\mathsf T}Ga=1\) 上盖。第三个观测的方差至多 \(\delta^{\mathsf T}G\delta\)。Hölder 给一、二观测的四阶中心矩，Schwarz 处理第三个。末式由 \(2uv\le u^2+v^2\) 及 \(P\ge0\) 逐元求和。由 (2)，每一 \(m_i\ge y/4-o(1)\)；由一致的条件高斯方差界，(6) 的 \(E_\sigma\) 期望至多 \(c e^{-c' y^2}\)。选定足够大的 \(A\) 后该费用为 \(o(d)\)，统一于全部剩余构形。

在补齐的场中，GHS 逐对给 \(q_i(h^+)\ge q_i(\mathbf1)\)。普通单位场的逐根比较给 \(q_i(\mathbf1)\le c\sum_{jkl} b_{ijkl}\le cd/N\)，故这些值低于截断。Lee–Yang 单标量乘积给 \(Q(\mathbf1)=d/2+O(d^{3/2})\)，亦可将 (4) 的确定性展开取在 \(h=\mathbf1\)。由于 \(b_K<1/2\)，截断的 Lipschitz 性及 (6) 给 (3) 在大磁化区成立。[普通正场的逐对上下界 (1)](../../critical-3d-ising-spde/work/source-geometry.md) · [标量 Lee–Yang 乘积](../../critical-3d-ising-spde/work/ordinary-field-chain.md)

## 真实行走的首次拒绝

用均匀站 \(i\) 加入原联合时钟。在第一次拒绝即停止的半群中，除了环境生成元，行走部分的非负算子精确为
\[
                 KL+L(W(H))+\operatorname{diag}q(H).
\]
这里 \(L(W)\) 为对称导纳对应的图 Laplace。该式包括自环提议的拒绝杀率。它由提议后的实际接受概率直接得出，允许场和硬自旋持续更新。[原有符号场的精确接受与拒绝核](../../critical-3d-ising-spde/work/tilted-physical-killing.md)

固定 \(\sigma\) 的纤维包括软场和均匀行走站。单位迁移率场 Dirichlet 型和原近邻行走型之和，在该纤维有隙 \(\gamma\ge c/N\)，分别由 \(\|C\|\le N\) 的高斯 Poincaré 及 Neumann 行走隙 \(cK/R^2\) 得出。保留这两项及截断杀率 \(v=v_i(H)\)。令 \(\bar v\) 表示纤维均值，\(s=\sqrt d/N\)。对任意纤维测试 \(f=\bar f+f_0\)，\(\bar f=Ef\)，\(c_f=\|f_0\|_2\)，其带杀型至少为
\[
      \gamma c_f^2+\bar v\,\bar f^2-2|\bar f|c_f\sqrt{s\bar v}
      \ge (\gamma/2)c_f^2+(1-2s/\gamma)\bar v\,\bar f^2 .
\]
由于 \(\bar v\le s=o(\gamma)\) 及 (3)，这至少为 \((b_K-o(1))(d/N)\|f\|_2^2\)。按真实硬构形的边际律积分，加回非负的硬浴型与 \(L(W)\) 型，完整带杀生成元也有该谱底。其平稳生存概率是 \(\langle1,e^{-\tau\mathcal K}1\rangle\)，其中 \(\mathcal K\) 是该带杀算子，立得 (1)。在固定 \(R\) 上场与提议仅用有限支撑，可直接在无限自由态的联合 Dirichlet 型作上述纤维估计。冻结的单一纤维同理。

最后，依次为各正系数选取符号，使每一步的部分和绝对值尽可能小，即得 \(|y|\le a_*\) 的确定构形。由 (2)，该构形下 \(\|m\|_\infty=o(1)\)。由 \(D_{kl}\ge0\) 逐元且总和为 \(d\)，(5) 的均值项为 \(o(d)\)。(4) 给该纤维 \(E_\sigma Q=(b_K+o(1))d\)。以常数一的谱测度对指数函数作 Jensen，平稳冻结实验的生存概率至少是 \(\exp[-\tau E_\sigma Q/N]\)，达到 (1) 声称的相反界。

## 原场尚需的强度

即使零场硬磁化高斯化，原联合钟在 \(N/d\) 时长也由横向场平衡和同号补场强制产生拒绝。相同冻结构形给出的相反界，限定了逐构形方法所能独立支付的量。在真实平稳原钟上，若能沿无界尺度在 \(O(N)\) 时间以固定正概率见到拒绝，旧的一阶强度上界 \(\Pr(W\le\tau)\le C\tau d/N\) 即给原 Binder 的正子列。(1) 的供给率仍为 \(d/N\)。为达到原场终点，需要额外的临界空间估计，把平稳原磁提议的拒绝率提高到 \(c/N\)。[原磁跳强度与四根读数](../../critical-3d-ising-spde/work/tilted-repeated-magnetic-jump.md)

## 从源外 FK 前沿直接支付静态概率

另从真实空间几何着手。取旧稿已选出的原尺度与分离正探针 \(g\)，其同源磁化协方差有固定正下界。记 \(A=\{i:a_i>0\}\)，\(B_g=\{i:g(i/R)>0\}\)。在有限自由外盒内钉 \(A\) 的自旋为正，写 \(\phi_A\) 为相应原 FK 边际。定义 \(D_0\) 为没有物理开路从 \(A\) 到 \(B_g\) 的事件；接通始终沿原开边判定。用原实场 \(h_*\asymp d^{-1/2}\) 的外部磁化集中及加正钉的单调性，在所选 \(d\to0\) 尺度上有
\[
      \limsup_{\Lambda\uparrow\mathbb Z^3}\phi_A(D_0)
                           \le 2e^{-c/d}.                              \tag{7}
\]
原稿证明的是外部接通磁质量小于 \(b/\sqrt d\) 的概率上界，故可用于完全断连。这里仅在上游使用钉源辅助测度，(7) 中的 \(d\) 仍在未钉、零场的无限自由态计算。[分离探针及源区钉正后的式 (8)–(9)](../../critical-3d-ising-spde/work/tilted-spatial-fluctuation.md) · [旧静态断连接缝估计](../../critical-3d-ising-spde/work/wired-exterior.md)

在 \(A,B_g\) 间取嵌套的确定性盒 \(U_j\supset A\)，令 \(B_g\) 始终在最大盒外。从最大盒到最小盒逐层揭示。到达 \(U_j\) 时只揭示两端均在 \(U_j^c\) 的边。计数 \(H_j\) 为跨进 \(U_j\) 的边中，外端已经沿所读开边与 \(B_g\) 相连的条数。这里允许露出整个外盒，所有跨进当前盒的边尚未读取。在第一处 \(H_j\le m\) 停止，封闭这至多 \(m\) 条边便保证 \(D_0\)，因为从接收窗首次进入盒子的路一定用其中一条。每边给定其它任意已读状态的关闭概率至少为 \(1-p=e^{-2\beta_c}\)。因此在每一有限自由外盒有
\[
      \phi_A(D_0)\ \ge\ e^{-2\beta_c m}\,
                          \phi_A\{\min_j H_j\le m\}.                    \tag{8}
\]
未到达停止层时的判定只依赖当前已读资料，层数再多也只支付一次封闭费用。与 (7) 合并，沿同一批原尺度，\(\limsup_\Lambda\phi_A\{\min_jH_j\le m\}\le 2\exp(2\beta_c m-c/d)\)。假设高斯化时，以趋一的概率每一层都有至少常数倍 \(1/d\) 条仍可向内接通的候选边。反向，若可独立证明某列尺度有 \(\limsup_\Lambda\phi_A\{\min_jH_j\le m_R\}\ge p_R>0\)，则得到以纯 FK 前沿为输入的
\[
                 d_R\ \ge\ \frac{c}{2\beta_c m_R+\log(2/p_R)}          \tag{9}
\]
在原有小缺口估计适用时成立。特别是固定 \(m_R,p_R\) 就够。\(H_j\) 计的是尚可接通的边，不能以最终打开的边数代替。

事后可识别的割也能给独立几何判据，但要计回添边的可能数。取环带中一组确定边 \(E\)，包含一张分隔 \(A,B_g\) 的完整切面，\(n=|E|=O(R^3)\)。设 \(L\) 为在实开图中从 \(E\) 至少需关几条开边才能达到 \(D_0\)，已断开时取零。对一张已断开图 \(\omega\)，记 \(J(\omega)\) 为 \(E\) 中一端物理可达 \(A\)、另一端物理可达 \(B_g\) 的闭边数，令 \(v=p/(1-p)\)。对任何整数 \(k\ge0\) 有有限图不等式
\[
  \phi_A(L\le k)\ \le\ \phi_A(D_0)\,
  E_{\phi_A}\!\left[\left.\sum_{j=0}^{k} v^j{J(\omega)\choose j}\,\right|D_0\right].
                                                                         \tag{10}
\]
对 \(0<L=j\le k\) 的开图，按确定顺序选一个最小割并关闭其边，得到已断开图。因该割包含极小，恢复其中任意一条边就足以重新接通，所以被关闭的全 \(j\) 条边都计入该图的 \(J\)。图和所关边集可恢复原记录；在 FK 权中重新开 \(j\) 条边使权增加至多 \(v^j\)，分量权只会减小。逐图枚举逆像得 (10)。在源区有多个物理分量时，顶点的源可达性按可达任一源点理解，论证不受边界的虚拟粘合影响。

例如一列尺度上 \(\phi_A(L\le k_R)\) 在外盒极限中至少为固定 \(p_0>0\)，用 \(J\le n\) 即从 (7)、(10) 得 \(d_R\gtrsim_{p_0} [1+k_R\log(e n/k_R)]^{-1}\)（\(1\le k_R\le n\)）。若要固定下界，(10) 允许改用真正已断开图的近接触组合数，只须它的条件期望有常数上界，且小割有正概率。这说明知道少数边在事后足以切断，还须知道多少对向分量可能把它们接回去。

这里已从近邻条件能量支付了前沿处全部未读边的封闭代价，也从原 FK 权支付了事后重建。尚缺的首项是三维临界源钉扎环带自身的薄前沿概率，或 (10) 中原分量的近接触数与小割的联合控制。有限体积的单钳正缺口和固定小图里的割分别没有提供这项无界尺度概率。(9) 目前是静态条件下界。
