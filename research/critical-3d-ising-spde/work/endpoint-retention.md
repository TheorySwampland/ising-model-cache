# 端点撤场后真实热浴保留的块信息

2026-11-30，作者推导。在三维端点的共同 SQ 记录或对角二点记录上，用固定强度 \(t>0\) 的真正 iid 高斯外场制备原 Ising 自旋，随后完全撤场并运行率一最近邻热浴。对每个预定 \(s_R=o(R^2)\)，末态的一张块磁化快照和最初的块场标签可以估计施场幅度，误差在 \(\sqrt m\) 倍尺度趋于标准正态。初态整配置关于这些标签的信息与末态块快照的信息相差 \(o(1)\)，为**绝对**损失。在平方泡发散时，还可分辨真白制备和零场测量的不同次项。这些结论均容许非高斯磁化切线。[平方迹有界时的两个物理实验](field-retention.md) · [一般端点的连续补偿制备](continuum-endpoint.md)

## 两条原热浴路径律

显式记号均为格点量。在固定体窗取 \(X_i=\sqrt{q_R}\sigma_i,\ q_R=R^3/V_R\)，令 \(K=\mu_R XX^{\mathsf T}\)、\(u=\sqrt t\)；\(\mu_R\) 始终是原临界零场态。在真白制备 \(\mathsf Q\) 中，先抽 \(g\sim\gamma=N(0,I)\)，再抽 \(\sigma_0\sim\mu_{u g\cdot X}\)，撤场后用原零场热浴生成 \(\sigma_v\)。零场测量 \(\mathsf P\) 先生成原平稳热浴轨迹，再取 \(g=uX_0+n\)，其中 \(n\) 是独立标准高斯。记
\[
 B=K(I+2tK)^{-1},\quad S=I-tB,\quad C=K(I+tK)^{-1},\quad
 K_-=K(I+2tK)(I+tK)^{-2}.
\]
第三个参考 \(\Pi^0\) 的自旋轨迹仍为原零场平稳热浴，它附加的标签为 \(g=uSX_0+S^{1/2}n\)。以 \(w(X_0)=\exp\{-t^2(X_0^{\mathsf T}BX_0-\operatorname{tr}BK)/2\}\) 倾斜 \(\Pi^0\) 得 \(\Pi^*\)。在 \(\Pi^*\) 下给定标签的自旋与后续实际轨迹核都与 \(\mathsf Q\) 相同，资料边际记为 \(z_R\gamma\)。在前述端点记录上，\(\sup\operatorname{tr}K^3<\infty\)、\(K_R\to K_\infty\) 于 \(S^3\)，每个固定阶的 \(\mu_R w^k\) 一致有界，且 \(z_R\to z>0\) 于同一份白噪声下的 \(L^1\)。这些结论沿所选的零场切线成立；对只问保留首项和误差分布的原记录，可沿任意子序列再取切线。[补偿二次权、真正白底的配分比 (9b)](continuum-endpoint.md)

撤场后的全部物理时间公用下列换律估计，有 \(\eta_t>0\) 使
\[
             E_\gamma z_R^{-1-\eta_t}\le C_t,\qquad
        \left\|\frac{d\mathsf Q}{d\Pi^0}\right\|_{2+\eta'_t}
                      \le C_t\quad\text{对某个 }\eta'_t>0.             \tag{1}
\]
为证，保持 \(\Pi^*\) 的初始倾斜先验，另加更强读数 \(\sqrt T X_0+n'\)。用同一二次权倾斜协方差 \(K\) 的高斯先验后，其协方差恰为 \(K_-\)。强资料在这份高斯参照的标准坐标中有某个 \(1+\epsilon_T\) 阶一致似然矩。确实，未倾斜的真实强资料相对 \(N(0,I+TK)\) 已有此种矩界；对它乘以 \(E(w/\mu_R w\mid\text{强资料})\)，在植入底测度用 Hölder 与条件 Jensen，稍减指数即保留一致界。两种高斯强资料的协方差差为 \(T(K-K_-)=Tt^2K^3(I+tK)^{-2}\)，迹范数有界且协方差均至少为 \(I\)，故两参照之间的小正阶换律矩一致有界。[任意切线的匹配似然矩 (3)](continuum-endpoint.md)

从该强资料降级到 \(\Pi^*\) 的标签，匹配高斯的目标恰为 \(\gamma\)，其标准坐标 Mehler 收缩 \(M\) 满足
\[
              MM^*=I-S+(t/T)S^2 .
\]
因 \(\|I-S\|\le t\|K\|/(1+2t\|K\|)<1/2\)，可取足够大且固定的 \(T\)，使 \(\|M\|^2<1/2\) 有统一余量。取 \(b>1\)、\(0<p_0<1\) 使 \(\|M\|^2<(1-p_0)/(1+b)\)。强资料的有限前向熵给其密度的 \(p_0\) 阶范数正下界，Gaussian OU 反向超收缩遂给 \(\int z_R^{-b}d\gamma\le C_t\)；各向异性部分先按 Markov 核降级，凹次幂的范数只会增大。最后 \(d\mathsf Q/d\Pi^0=(w/\mu_Rw)/z_R(g)\)。在 \(\Pi^*\) 下，\(z_R(g)^{-1}\) 的 \(1+b\) 阶矩等于白底的 \(b\) 阶负矩，而 \(w\) 的所有固定正阶矩有界。取 \(2<2+\eta'_t<1+b\) 再用 Hölder 得 (1)。[白噪声反向超收缩的强度条件](screening-clock.md)

这里真正未补偿的联合路径熵可以发散。在每个有限支撑，\(d\mathsf P/d\mathsf Q=L_t(g)\)，其中 \(L_t\) 是未倾斜的普通植入资料相对白噪声的密度。相对其匹配高斯密度 \(G_t\)，有 \(L_t/G_t=M_R z_R\)，\(M_R\) 及其倒数有界。由 (1) 得 \(E_\gamma|\log z_R|\le C_t\)。于是
\[
    D(\mathsf Q\Vert\mathsf P)=\tfrac{t^2}{4}\operatorname{tr}K^2+O_t(1),
    \qquad D(\mathsf P\Vert\mathsf Q)=\tfrac{t^2}{4}\operatorname{tr}K^2+O_t(1).
                                                                         \tag{2}
\]
第一式将 \(-E_\gamma\log G_t=\tfrac12\operatorname{tr}[\log(I+tK)-tK(I+tK)^{-1}]\) 展开到二阶。第二式用真植入资料与匹配高斯有相同协方差，且它们的前向相对熵至多 \(t^3\operatorname{tr}K^3/6\)。两式对整个共同后续热浴都精确地归约到初始标签，常数与观察时长无关。[植入熵的三次迹扣除](endpoint-likelihood.md)

## 动态位移与初始场强

取实空间块平均正交投影 \(P\)，块边长介于 \(\ell,2\ell\)，使用加密的 dyadic 分割，格心取整。记
\[
 m=\operatorname{tr}(PK),\quad b_P=\operatorname{tr}[(PKP)^2],\quad
 c_P=\operatorname{tr}(PK^2),\quad
 x_R=\lceil\sqrt{1+s_R}\rceil/R .
\]
固定 \(3/2<p<2\) 作统一上包络，选择
\[
       \ell/R\asymp x_R^a,\qquad 0<a<(3-p)/(3+p).                     \tag{3}
\]
这确保 \(\ell\gg\sqrt{1+s_R}\) 且 \(\ell/R\to0\)。原零场热浴的短时空间传播、易感率比较和非负块源的 Lebowitz 界给
\[
 \begin{split}
 &cR/\ell\le m\le C(R/\ell)^p,\qquad
 b_P\le c_P\le C(R/\ell)^{2p-3}=o(m),\\
 &E_{\Pi^0}\Delta_R\le C(R/\ell)^3x_R^{3-p},\quad
       \Delta_R=\|P(X_{s_R}-X_0)\|^2,\qquad
 {\rm Var}_{\mu_R}\|PX\|^2\le2b_P .
 \end{split}                                                            \tag{4}
\]
其中 \(c_P\) 的上界来自任意秩 \(k\) 投影的 \(\|K P\|_{\rm HS}^2\le Ck^{(2p-3)/3}\)；共同 \(p=3/2\) 包络可用 \(C\log(2+R/\ell)\)。原热浴位移按边长 \(\lceil\sqrt{1+s_R}\rceil\) 的小格估计，彼此相隔 \(k\) 个小格的半群损失有 \(Ce^{-ck}\) 上界，再在每个大块内求和。此估计用零场生成元的实际时钟。[原热浴块位移 (1)](field-retention.md) · [端点协方差的秩估计](continuum-endpoint.md)

在真正制备下也有 **总均方位移** \(E_{\mathsf Q}\Delta_R=o(1)\)。对任意固定 \(d\ge1\)，非负块源的 Wick 矩及每个时刻的零场平稳性给 \(\|\Delta_R\|_{L^d(\Pi^0)}\le C_d m\)，具体先用 Minkowski 求和各块的 \(2d\) 阶矩。由 (1) 可选共轭指数 \(q<2\)，再用 \(1/q=1/2+1/(2d)\) 插值，
\[
       E_{\mathsf Q}\Delta_R\le C_t\|\Delta_R\|_q
                    \le C_t\sqrt{m E_{\Pi^0}\Delta_R}=o(1)
\]
由 (3)。在指定时间 \(s=s_R\)，从 \(\mathsf Q\) 的末态与原标签所得读数满足
\[
 \frac{\langle Pg,PX_s\rangle}{m}\longrightarrow u,\qquad
 \frac{\langle Pg,PX_s\rangle-u m}{\sqrt m}\Longrightarrow N(0,1).    \tag{5}
\]
为证，先在 \(\Pi^0\) 用独立噪声分解，
\[
 \langle Pg,PX_s\rangle
 =\langle n,S^{1/2}PX_s\rangle+
   \tfrac u2(\|PX_0\|^2+\|PX_s\|^2-\Delta_R)
                     -ut\langle BX_0,PX_s\rangle .
\]
由 (4)，中项减 \(um\) 后除以 \(\sqrt m\) 趋零。\(BX_0\) 在空间 Hilbert 范数下紧，因为其协方差 \(B K B\) 随 \(K_R\to K_\infty\) 于 \(S^3\) 而在迹范数中收敛。\(PX_s/\sqrt m\) 的范数依概率趋一且每个固定方向配对趋零，用有限秩近似得最后一项除以 \(\sqrt m\) 趋零。噪声项给定整条自旋轨迹是高斯，其归一方差为 \(\langle PX_s,S PX_s\rangle/m\to1\)，因 \(B_R\) 按算子范数趋向紧算子。它与任意预定有限组标签坐标中噪声部分的条件交叉协方差也趋零，每一列由 \(\langle PX_s,S h\rangle/\sqrt m\) 给出，零场下二阶矩至多 \(C\|h\|^2/m\)。故其标准正态极限与任意有界自旋轨迹测量及固定有限组粗噪声读数渐近独立。

向 \(\mathsf Q\) 换律保留这个高斯极限。先在 \(\Pi^0\) 插入自旋权 \(w/\mu_Rw\)，由其一致二阶矩截断；然后在 \(\Pi^*\) 下用固定有界连续粗标签函数 \(h(g)\) 逼近 \(1/z_R(g)\)。误差恰为 \(\int|1-h z_R|d\gamma\)，由 \(z_R\to z>0\) 于 \(L^1(\gamma)\)，可先逼近 \(1/z\) 于 \(L^1(z\gamma)\) 再取格极限。这也给 (5) 对固定粗场读数和有界自旋轨迹测量的稳定形式。

例如在 \(N_R\) 份独立白场中均匀选择一份制备，只给出各份的块场和同一张末态块磁化。按配对最大值猜测初始标签。若 \(\log N_R=tm/2+\alpha\sqrt m+o(\sqrt m)\)，此规则的成功概率趋于 \(\Phi_{\rm N}(-\alpha/u)\)，其中 \(\Phi_{\rm N}\) 是标准正态分布函数。确实 (4) 与 (1) 给 \(\|PX_s\|^2=m+o_{\mathsf Q}(\sqrt m)\)。给定末态，所有错误标签的配对是独立的 \(N(0,\|PX_s\|^2)\)；标准高斯尾使其最大值为 \(um+(\alpha/u)\sqrt m+o_{\mathsf Q}(\sqrt m)\)。对正确标签使用 (5) 即得。这是此项可实施判决在撤场时钟上的成功率。

## 标签互信息的首项与撤场损失

同尺度先有上界 \(I_{\mathsf Q}(Pg;\sigma_{[0,s]})\le t m/2\)，对一切 \(s\ge0\) 成立。给定独立的补空间场 \((I-P)g\)，将普通场中一份初态配置的 Gibbs 密度视为 \(Pg\) 的函数。用标准高斯对数 Sobolev 不等式估计其熵，再按零场配置积分，给
\[
 I_{\mathsf Q}(Pg;\sigma_0\mid (I-P)g)
  \le\tfrac t2 E_\gamma\operatorname{tr}(P H_g P)
  \le\tfrac t2 m,\qquad H_g=\operatorname{Cov}_{\mu_{ug}}(X).
\]
第一步的得分为 \(uP(X-\mu_{ug}X)\)。末步用 \(P\) 逐项非负以及 DSS 给 \(0\le(H_g)_{ij}\le K_{ij}\)。给定初态，整段零场热浴与标签独立。下界用 (4)–(5) 在真实联合律与独立的两边际乘积律间作检验。在真联合律中，\(\langle Pg,PX_s\rangle>(u-\epsilon)m,\ \|PX_s\|^2\le(1+\epsilon)m\) 的概率趋一；独立乘积律的相同概率至多 \(\exp[-(u-\epsilon)^2m/(2(1+\epsilon))]\)。二元相对熵和 \(\epsilon\downarrow0\) 给
\[
    I_{\mathsf Q}(Pg;PX_s)/m\longrightarrow t/2 .                       \tag{6}
\]

还能在有限的绝对熵精度上比较所留的两份读数，
\[
  I_{\mathsf Q}(Pg;\sigma_{[0,s]})-I_{\mathsf Q}(Pg;PX_s)
       =I_{\mathsf Q}(Pg;\sigma_{[0,s]}\mid PX_s)\longrightarrow0.      \tag{7}
\]
先选正且有界上下界的固定粗标签函数 \(h\)，以 \(h(Pg)\) 倾斜 \(\Pi^*\) 得 \(R_h\)，可令 \(\limsup_R D(\mathsf Q\Vert R_h)\) 任意小。事实上这个熵是
\[
              E_\gamma[-\log z_R-\log h]+\log E_\gamma(z_Rh).
\]
\(\log z_R\to\log z\) 于白底 \(L^1\)，由 (1)、\(z_R\to z>0\) 及 \(\int z_Rd\gamma=1\) 得到。先截 \(1/z\) 于 \([1/M,M]\)，再在 \(L^1(\gamma+z\gamma)\) 用有界连续粗柱函数逼近。可以直接用固定 dyadic 块指标，格点取整产生的噪声坐标差随 \(R\) 消失，所选 \(P\) 最终细化该固定分块。

在 \(R_h\) 中，给定整段自旋轨迹，\(Y=Pg\) 的核为
\[
             T_v(dy)\propto h(y)N(v,J)(dy),\quad
        v=uPSX_0,\quad J=PSP|_{PH},\qquad J\succeq I_{PH}/2.
\]
只用末态给出 \(\hat v=uPSP X_s\)。有 \(E_{\mathsf Q}\|v-\hat v\|^2=o(1)\)。除了刚证的 \(E_{\mathsf Q}\Delta_R=o(1)\)，这里只需 \(B(I-P)X_0\to0\) 于 \(L^2(\mathsf Q)\)。在 \(\Pi^0\) 下，其平方均值是 \(\|B(I-P)K^{1/2}\|_{\rm HS}^2=o(1)\)，因为 \(B_R\) 在 \(S^3\) 强收敛且 \(\|K^{1/2}\|_{S^6}\) 有界。高阶范数一致也成立：对任意向量 \(\|Bv\|\le\|Kv\|\)，所以只需控制 \(\|KX\|\) 和 \(\|KPX\|\)。对逐项非负矩阵 \(A\)，Wick 及 Minkowski 给 \(\|\,\|AX\|^2\,\|_{L^d(\mu_R)}\le C_d\operatorname{tr}(AKA^{\mathsf T})\)；这两矩阵的迹均由 \(\operatorname{tr}K^3\) 上盖。于是 (1) 与插值给所需真制备均方收敛。

设 \(\epsilon_R\) 为给定整段自旋后真实 \(Y\) 核相对 \(T_v\) 的条件熵在 \(\mathsf Q\) 下的平均。链式法则给 \(\epsilon_R\le D(\mathsf Q\Vert R_h)\)。对均值参数族 \(T_v\)，相对任一共同高斯 \(N(v,J)\) 的密度在两正常数之间，所以其协方差在所有 \(v\) 上都至多 \(C_h J\)。两次积分此协方差给 \(D(T_v\Vert T_{\hat v})\le C_h\|v-\hat v\|_{J^{-1}}^2\)，也给每个方向的中心化次高斯矩界。后者用熵变分上盖真实条件均值相对 \(E_{T_v}Y\) 的 \(J^{-1}\) 均方偏差，平均不超过 \(2C_h\epsilon_R\)。由于 \(\log(dT_v/dT_{\hat v})\) 是 \(Y\) 的仿射函数，故真实条件核相对 \(T_{\hat v}\) 的平均熵至多
\[
 \epsilon_R+C_h E_{\mathsf Q}\|v-\hat v\|^2
               +C_h\sqrt{\epsilon_R E_{\mathsf Q}\|v-\hat v\|^2}.
\]
真实给定 \(PX_s\) 的 \(Y\) 核在所有只依该快照的核中使平均熵最小，因而上式控制 (7)。先固定 \(h\) 取格极限，再把 \(\limsup\epsilon_R\) 压至零即可。

## 真白制备的次项

在同一时间和分块上，真白制备保留的信息满足
\[
 I_{\mathsf Q}(Pg;PX_s)
       =\tfrac t2 m-t^2c_P+\tfrac{t^2}{4}b_P
                      +O_t(\sqrt{1+c_P})+o(1).                          \tag{8}
\]
当 \(c_P\to\infty\) 时，这给出发散次项；\(b_P\) 与 \(c_P\) 的差为 \(\|P K(I-P)\|_{\rm HS}^2\)，不必把所选物理分块视作协方差的谱投影。

先给实际白场下的均值得分一个一致先验。写 \(m_g=\mu_{ug}X\)。有
\[
                       E_\gamma\|m_g-u Cg\|^2\le C_t .                  \tag{8a}
\]
这容许非零差值。由格点 \(L_t/G_t=M_R z_R\)，有 \(\nabla\log z_R=u(m_g-uCg)\)。由 (1) 的强资料构造，\(z_R=\Gamma(M)f_T^*\) 且 \(\|f_T^*\|_{1+\epsilon}\le C_t,\ \|M\|\le r<1\)。取 \(r<r'<1\)，先按 \(M/r'\) 降级，再用 \(r'I\) 的 Mehler 核。其任一单位方向导数可在独立高斯积分中乘相应的一维高斯再用 Hölder，得到 \(\|\nabla z_R\|_{L^{1+\epsilon}(\gamma;\ell^2)}\le C_t\)，与维数无关。结合 (1) 的负矩，\(\|\nabla\log z_R\|\) 在白场下依概率一致紧。其 Lipschitz 常数受 \(t\|H_g-C\|_{\rm op}\le C_t\) 控制，故高斯浓缩与有界中位数给所有固定有限阶矩的一致界，特别得到 (8a)。

由 (7) 只须计算初态互信息。记 \(k=\operatorname{rank}P,\ Y=Pg,\ v=uPSX_0,\ J=PSP|_{PH}\)。以 \(D_0\) 表示在 \(\mathsf Q\) 初态边际下，标签条件律相对 \(N(v,J)\) 的平均条件熵。由 (1) 及链式法则 \(0\le D_0\le D(\mathsf Q\Vert\Pi^0)\le C_t\)。真实 \(Y\) 边际是标准高斯，故有精确公式
\[
 I_{\mathsf Q}(Y;\sigma_0)
   =-\tfrac12\log\det J+D_0
            -\tfrac12\{E_{\mathsf Q}\|Y-v\|_{J^{-1}}^2-k\}.             \tag{8b}
\]
若起始输入为匹配高斯的真白制备，则 \(X\mid g\sim N(uCg,C)\)，\(E XX^{\mathsf T}=K_-\)，且 \(Y\mid X\sim N(v,J)\)。从此基准扣除括号。记 \(\bar M=E_{\mathsf Q}X_0X_0^{\mathsf T},\ \bar H=E_\gamma H_g\)，以及
\[
     V=S P J^{-1}P S,\qquad U=\operatorname{sym}(S P J^{-1}P).
\]
白场分部积分给 \(E_{\mathsf Q}X_0g^{\mathsf T}=u\bar H\)。所以 (8b) 大括号恰为
\[
       t\operatorname{tr}[V(\bar M-K_-)]
                         -2t\operatorname{tr}[U(\bar H-C)] .            \tag{8c}
\]

对 \(A=U,V\)，有 \(|\operatorname{tr}[A(\bar M-K_-)]|\le C_t\sqrt{1+b_P}\)。为见这一点，写 \(|A|_{\rm e}\) 为逐元绝对值。互补自旋域的中心化行列式在零作二阶展开给
\[
       {\rm Var}_{\mu_R}(X^{\mathsf T} A X)
                   \le4\operatorname{tr}(|A|_{\rm e}K|A|_{\rm e}K).
\]
这是对有符号的对称 \(A\) 的原自旋不等式。[中心化指数矩 (4)](endpoint-preparation.md)

对上述两枚矩阵，都有逐项 \(|A|_{\rm e}\le P+D\)，其中 \(D\) 对称非负逐项，\(\|D\|_{S^3}\le C_t\)。给出构造以保留小于平方泡的误差。展开 \(B=K-2tK^2+4t^2K^{3/2}(I+2tK)^{-1}K^{3/2}\)，可用逐项非负的 \(L=K+2tK^2+4t^2 b b^{\mathsf T}\) 上盖 \(|B|_{\rm e}\)，\(b_i=\sqrt{(K^3)_{ii}}\)，故 \(\|L\|_{S^3}\le C_t\)。设 \(T=PBP\)。在块空间上展开 \((I-tT)^{-1}\) 到二阶，余下 \(t^3T^{3/2}(I-tT)^{-1}T^{3/2}\) 的逐项绝对值由 \(C_t a a^{\mathsf T}\) 上盖，\(a_i=\sqrt{(T^3)_{ii}}\)，\(\sum_i a_i^2\le C_t\)。因此 \(|P J^{-1}P-P|_{\rm e}\) 由 \(t P L P+t^2(P L P)^2+C_t a a^{\mathsf T}\) 上盖。再按 \(S=I-tB\) 左右相乘并对称化，除去 \(P\) 的每项都由有限个 \(S^3\) 范数有界的非负乘积上盖。于是中心化迹至多 \(b_P+C_t\)：交叉迹 \(|\operatorname{tr}(DKPK)|\le\|D\|_{S^3}\|K\|_{S^3}^2\)，含两个 \(D\) 的迹用四个 \(S^4\) 范数。由 (1)，真初态相对 \(\mu_R\) 的密度在 \(L^2\) 有界，故配上中心化二次型最多花 \(C_t\sqrt{1+b_P}\)。将 \(K\) 换成 \(K_-\) 只再花 \(O_t(1)\)，因为 \(K-K_-\) 迹范数有界。

又由总方差
\[
  \bar H-C=\bar M-K_-
      -E_\gamma[m_gm_g^{\mathsf T}-t Cgg^{\mathsf T}C].
\]
对末项用 (8a)。\(\|UC\|_{\rm HS}\le\|PC\|_{\rm HS}+C_t\le\sqrt{c_P}+C_t\)，因为 \(U-P\) 的 \(S^4\) 范数有界（也可直接用上段逐项支配的四边闭路）。两交叉项经 Cauchy–Schwarz 各至多 \(C_t\sqrt{1+c_P}\)，纯剩余均值项为 \(O_t(1)\)。这样 (8c) 整体至多 \(C_t\sqrt{1+c_P}\)。

最后在块空间 \(J=I_P-tPBP\)，\(\|tPBP\|<1/2\)。其对数行列式的三阶及以上余量由 \(\operatorname{tr}K^3\) 控制。又 \(\operatorname{tr}(PB)=m-2t c_P+O_t(1)\)，\(\operatorname{tr}[(PBP)^2]=b_P+O_t(1)\)，后式用 \(K-B\) 的 \(S^{3/2}\) 界与 \(K,B\) 的 \(S^3\) 界。代回 (8b) 即得 (8)。若 \(c_P\) 有界，该式只给有界余项；(7) 对真实撤场造成的绝对信息损失仍给 \(o(1)\)。

## 零场测量的有限非高斯信息差

在平稳零场的测量律 \(\mathsf P\) 下，令 \(Y_0=Pg=Pn+uPX_0\)。给定初末态比较两份独立单位高斯核，得到
\[
 0\le I_{\mathsf P}(Y_0;PX_0)-I_{\mathsf P}(Y_0;PX_s)
                         \le \tfrac t2E_{\Pi^0}\Delta_R=o(1).
\]
初态加性通道另一方面有精确的匹配熵恒等式。写 \(J_t=D(\mathcal L(W+u\Phi|_D)\Vert N(0,I+tK_\infty))\)，则沿所选切线
\[
  I_{\mathsf P}(Y_0;PX_s)=\tfrac t2 m-\tfrac{t^2}{4}b_P
     +\tfrac12\log\det{}_3(I+tK_\infty)-J_t+o(1).                     \tag{9}
\]
这里 \(\log\det{}_3(I+tK_\infty)=\operatorname{tr}[\log(I+tK_\infty)-tK_\infty+t^2K_\infty^2/2]\)。具体地，初态互信息等于 \(\tfrac12\log\det(I_P+tPKP)\) 减去块植入资料对块匹配资料的相对熵。在匹配标准坐标中，块数据读出投影到 \(\operatorname{ran}[(I+tK_R)^{1/2}P]\)；这些正交投影强趋于恒等，因为 \(P\to I\) 强且 \(I+tK_R\) 的平方根按算子范数收敛到有界可逆的极限。完整匹配标准似然于同一白底强 \(L^1\) 收敛并有一致 \(L^{1+\epsilon}\) 界，故块条件期望的熵趋于 \(J_t\)。又 \(PK_RP\to K_\infty\) 于 \(S^3\)，故行列式去掉前两阶后收敛。结合前一式即得 (9)。[端点预白资料的强收敛 (3)–(5)](continuum-endpoint.md) · [两时刻高斯测量的物理恒等式 (4)](field-retention.md)

同一块快照因而涉及三种不同的量。撤场的真白制备支付 (8) 的次项，平稳零场的独立测量在扣除 \(b_P\) 的项后留下有限的 \(J_t\)，而把两种**全标签联合路径律**直接比较则支付 (2) 的全格平方泡。\(J_t>0\) 当且仅当 \(D\) 内原切线非高斯；目前仍需从原模型证明这一正值。
