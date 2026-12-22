# 源钉扎外部的双侧磁化与断连概率

2026-11-30。对[临界外场空间涨落式 (9)](tilted-spatial-fluctuation.md)中的源区 \(A\) 与分离的外部读数，本文给出相反方向的估计。在任一有限自由盒中，保持源区全正钉扎，将一层分隔边的耦合强度从零连续恢复。源区与接收区各自单独施场所产生的磁化在分隔层上的**乘积**控制完全断连的对数代价。对接收区作独立随机抽点，还可同样控制外部连接质量的拉普拉斯变换。两项都是原 Ising 模型中的下界。

## 骨架边层上的两个单源响应

设有限图的无量纲铁磁耦合为 \(J_e\ge0\)，\(A,B\) 为不交且非空的钉扎集。取边集 \(E_*\)，删去后没有连通分量同时碰到 \(A,B\)。令 \(J_e(t)=tJ_e\) 对 \(e\in E_*\)，其余耦合不变。写 \(m_t^A(x)\) 为仅将 \(A\) 钉为正时的点磁化，\(m_t^B(x)\) 同理。定义
\[
 \mathcal I(A,B)=2\int_0^1
 \sum_{xy\in E_*}J_{xy}
 [m_t^A(x)m_t^B(y)+m_t^A(y)m_t^B(x)]\,dt .                         \tag{1}
\]
取仅钉 \(A\) 的 FK 边律 \(\phi_A\)，用 \(K_A\) 表示沿实际开边可达任一 \(A\) 点的格点。则
\[
 \phi_A(K_A\cap B=\varnothing)
 \ \ge\ \frac{Z_{+,-}(1)}{Z_{+,+}(1)}
 \ \ge\ e^{-\mathcal I(A,B)} .                                       \tag{2}
\]
两个配分函数分别固定 \(A\) 为正、\(B\) 为指定符号，其余顶点自由。为证第一步，在两边均钉正时的 Edwards–Sokal 展开中，碰到任一钉的分量只有一种着色。把 \(B\) 的符号全部反转，恰好删去有开边分量同时碰到两组钉的构型，其余构型权重完全保留。故配分函数比等于两边均钉正的 FK 物理断连概率。给已有的正钉再加正钉使 FK 边律随机增加，故仅钉 \(A\) 的物理断连概率更大。这里的连通事件始终在原图的开边上判断。

写 \(F(t)=\log[Z_{+,+}(t)/Z_{+,-}(t)]\)。割边全关时可翻转所有碰到 \(B\) 的分量，故 \(F(0)=0\)。在固定耦合下独立抽取两份自旋 \(\sigma,\tau\)，分别取 \(++\) 与 \(+-\) 钉扎。令 \(S=\{x:\sigma_x=\tau_x\}\)，则 \(A\subset S,\ B\subset S^c\)。给定 \(S\)，一致域内的自旋与相异域内的第一份自旋独立，分别取诱导子图的 \(2J(t)\) Ising 律，前者在 \(A\) 上全正，后者在 \(B\) 上全正。跨域边在两份能量之和中相消。因此 \(S\) 的概率正比于
\[
 Z_{S,2J(t)}^{A+}\,Z_{S^c,2J(t)}^{B+}.
\]
这个集合律满足 FKG 格条件。具体地，第一因子除去 \(2^{|S\setminus A|}\) 后，可写成固定全集上带正钉的独立自旋对被保留边的相互作用取平均。GKS 给对数配分函数关于边耦合的单调性及非负混合偏导。诱导边集满足 \(E(U\cap V)=E(U)\cap E(V)\)、\(E(U\cup V)\supset E(U)\cup E(V)\)，故第一因子对顶点集对数超模。第二因子取补集后仍对数超模，基数因子满足模等式。这也证明了以下所需的正关联。两副本的一致域分解在仓库已有使用。[一致域与相异域分解，第 5 节](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md)

置 \(s_x=(\sigma_x+\tau_x)/2,\ d_x=(\sigma_x-\tau_x)/2\)。条件均值 \(f_x(S)=\mathbb E(s_x\mid S)\) 在 \(S\) 外为零，在 \(S\) 内是带 \(A\) 正钉的磁化，故由 GKS 随 \(S\) 增加。对偶地，\(k_y(S)=\mathbb E(d_y\mid S)\) 随 \(S\) 减少。两者均非负。条件域独立性及 FKG 给
\[
 0\le\mathbb E(s_xd_y)=\mathbb E[f_x(S)k_y(S)]
     \le \mathbb E s_x\,\mathbb E d_y.
\]
记原图的两套点磁化为 \(m_{++},m_{+-}\)。由自旋翻转，\(\mathbb E s_x=(m_{++}(x)-m_{-+}(x))/2\)，而 \(\mathbb E d_y=(m_{++}(y)-m_{+-}(y))/2\)。Ding–Song–Sun 的单调比较允许在前一个差中撤去 \(B\) 的背景场，在后一个差中撤去 \(A\) 的背景场，由此 \(\mathbb E s_x\le m_t^A(x),\ \mathbb E d_y\le m_t^B(y)\)。两套硬钉互不相交，满足该定理对无穷场的条件。[Ding–Song–Sun，定理 1.1](https://arxiv.org/abs/2107.09243)

现在逐边求导，并用 \(\sigma_x\sigma_y-\tau_x\tau_y=2(s_xd_y+d_xs_y)\)，即得
\[
 0\le \partial_{J_{xy}(t)} F
 \le 2[m_t^A(x)m_t^B(y)+m_t^A(y)m_t^B(x)] .                          \tag{3}
\]
沿边层积分得到 (2)。两个单源磁化均在原耦合 \(J(t)\) 下求值。一致域中出现的双倍耦合已通过正关联和背景场比较消去。

可以在一个桥边上核定乘积的尺度。若删边 \(xy\) 将图分为左右两块，\(A,x\) 位于左块、\(B,y\) 位于右块，令 \(a=m_0^A(x), b=m_0^B(y)\)。在独立两块上展开桥边权重得 \(F(1)=2\operatorname{artanh}(ab\tanh J_{xy})\)，故零耦合处的导数恰为 \(2ab\)。一般边层可有反复过层的路径，(3) 对它们仍然适用。

## 只在接收区施普通有限场

固定原题的 \(b_x=g(x/R)/\sqrt{V_R}\ge0\)，令 \(B=\{x:b_x>0\}\)、\(W=\sum_x b_x\mathbf1_{\{x\in K_A\}}\)。对 \(s\ge0\)，在 (1) 的 \(m_t^B\) 位置改用仅施外场 \(s b\) 的普通点磁化 \(m_t^{s b}\)，所得积分记为 \(\mathcal I(A,s b)\)。则
\[
 \mathbb E_{\phi_A}e^{-sW}\ \ge\ e^{-\mathcal I(A,s b)},\qquad
 \phi_A(W\le L)\ \ge\
 \frac{[e^{-\mathcal I(A,s b)}-e^{-sL}]_+}{1-e^{-sL}}\quad(s,L>0).
                                                                         \tag{4}
\]
从 \(B\) 中按概率 \(p_x=1-e^{-s b_x}\) 独立选出随机集合 \(T\)，称其掩码律为 \(\pi\)。给定 \(K_A\)，无标记命中的概率为 \(e^{-sW}\)。对各 \(T\) 用 (2)，空集取零代价，再用 Jensen 得到 \(\mathbb E_{\phi_A}e^{-sW}\ge \exp[-\mathbb E_{\pi}\mathcal I(A,T)]\)。

为控制随机单源磁化，固定 \(t\)，以 \(\mu_{t,0}\) 记零场自由自旋律。用 \(Z(T)=\mu_{t,0}\prod_{i\in T}(1+\sigma_i)\) 对 \(\pi\) 加权，所得掩码与全正条件律的混合恰为场 \(\alpha_i=\operatorname{artanh}p_i\) 的自旋律。由于 \(Z(T+i)/Z(T)=1+m_t^T(i)\ge1\)，且 \(m_t^T(y)\) 随 \(T\) 递增，乘积掩码的 Harris 不等式给 \(\mathbb E_\pi m_t^T(y)\le m_t^\alpha(y)\)。又由 \(2e^v-1\le e^{2v}\) 得 \(\alpha_i=\tfrac12\log(2e^{s b_i}-1)\le s b_i\)。故 \(\mathbb E_\pi\mathcal I(A,T)\le\mathcal I(A,s b)\)。最后按 \(W\le L\) 分解拉普拉斯变换即得 (4)。随机硬钉与普通场之间的加权混合在此前的平面实验中给出。[普通磁场与随机硬钉混合](random-plane-pin.md)

## 三维临界尺度上的代价

对[式 (9) 的外部读数](tilted-spatial-fluctuation.md#the-source-wired-exterior)，\(g\) 的支撑可取在 \(\varphi\) 支撑的一张坐标支撑面之外，二者有固定正距离。用含 \(A_R\) 的轴向长方体，向外加一固定小比例的 \(R\) 作缓冲，再取其出边为 \(E_*\)。该层含 \(O(R^2)\) 条边，所有端点距两组钉均至少 \(c_0R\)，在充分大的自由盒中真正分离两组钉。写 \(\theta(r)=\langle\sigma_0\rangle_{\Lambda_r,\beta_c}^{+}\)。在端点周围取不含钉的小立方体，以全正边界支配其任一外部自旋，再由 GKS 将削弱的耦合增到 \(\beta_c\)。这对所有 \(t\) 给 \(m_t^A,m_t^B\le\theta(\lfloor cR\rfloor)\)，常数 \(0<c<c_0\)。于是对各充分大的盒
\[
  \phi_A(W=0)\ \ge\ \exp[-C R^2\theta(\lfloor cR\rfloor)^2].          \tag{5}
\]
临界自发磁化为零保证 \(\theta(r)\downarrow0\)，故这个物理隔离事件的负对数为 \(o(R^2)\)。与式 (9) 比较，在其交叉协方差有下界的尺度上 \(D_R\ge c'/[1+R^2\theta(\lfloor cR\rfloor)^2]\)。孤立概率的指数较直接关闭整层有所改善。已知三维连续性没有给出足够的速率以在 Binder 下界上超过原电流估计。高维 FK 单臂定理的有线边界上界适用于 \(d\ge4\)。[临界自发磁化的连续性](https://arxiv.org/abs/1311.1937) · [高维单臂定理](https://arxiv.org/abs/2510.23423) · [已有三维电流下界 (64)](../../critical-3d-ising-non-gaussian-tangent/work/ope-current.md#combined-lower-bound-without-a-bounded-height-hypothesis)

保留 \(t\) 有一个可单独检验的改进。令 \(P_R(t)\) 为 (1) 的含因子 2 的被积函数，两个源分别钉正，每项都只用一个源的自旋律。若对充分大的盒、所选的无界尺度及 \(t<1\)，有 \(P_R(t)\le C(1-t)^{-\gamma}\)，则 \(\gamma<1\) 给出尺度一致的完全断连概率，并由式 (9) 推出原探针的正 Binder 上极限。边界情形 \(\gamma=1\) 给出 \(D_R\gtrsim1/\log(2+R)\)，因为仍有 (5) 证明中的 \(P_R(t)\le C R^2\)，对这两个上界取小后积分至 1 即可。式 (4) 亦可只在需要的场强 \(s\asymp D_R^{-1/2}\) 上使用，允许保留少量与源相连的读数质量。这些边层响应的上界在三维尚待证明，完全恢复耦合时的单臂连续性单独给出的结论为 (5)。
