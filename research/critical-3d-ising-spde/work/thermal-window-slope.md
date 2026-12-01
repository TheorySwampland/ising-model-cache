# 原临界局部温导的有限泡下界

2026-12-01，作者推导。设 \(Y=\sum_i a_i\sigma_i=M_R(\varphi)/\sqrt{\operatorname{Var}_c M_R(\varphi)}\)，\(\varphi\ge0\)，在其一个固定正平台内选边长与 \(R\) 成比例的立方 \(Q^+\)。写 \(G_c(x)=\mu_c(\sigma_0\sigma_x)\)、\(\chi_R=\sum_{Q_R}G_c\)、\(B_r=\sum_{Q_r}G_c^2\)、\(E_{Q^+}=\sum_{ij\in E(Q^+)}\sigma_i\sigma_j\)。对原无限临界自由态、所有充分大尺度，

\[
 T_R=\operatorname{Cov}_c(Y^2,E_{Q^+})
      \ \ge\ c\frac{\chi_R}{1+B_{CR}},\qquad
 R\tau_R=\frac{R T_R}{\chi_R}\ \ge\ c\frac{R}{1+B_{CR}}.             \tag{1}
\]

这里的 \(C,c>0\) 只随固定几何和模型改变。本单元的全尺度结论 \(|x|G_c(x)\to0\) 给 \(B_{CR}=o(R)\)。相对四点尾和给出的点态对数改进进一步给 \(R\tau_R\gtrsim[\log(2+R)]^{2\varepsilon}\)。因而热窗回返判据所需的 \(R\tau_R=O(1)\) 子列在这些原临界估计下不存在。泡式 (1) 自身只用原格的二点函数、有限自由盒比较和电流切换。经典 \(G_c(x)\lesssim(1+|x|)^{-1}\) 单独代入只给常数下界。[热窗回返判据 (7a)](rotor-chain-window-return.md) · [全尺度点态改进及其四点输入 (1)、(2)、(9)](coulomb-rate.md) · [相对四点尾和](quartic-window.md)

## 一个自由子盒和完整图的热导

先在有限零场铁磁图 \(\Lambda\) 工作，写 \(G_D\) 为自由诱导子图 \(D\) 的二点，在任一标号不属于 \(D\) 时取零，包括对角。选 \(W\subset B\subset\Lambda\) 及支于 \(W\) 的非负磁源 \(b\)。记 \(X=\sum b_x\sigma_x\)、\(F_D=G_D b\)、\(v_D=\langle X^2\rangle_D\)、\(T_{kl}=\operatorname{Cov}_\Lambda(X^2,\sigma_k\sigma_l)\)。对每个 \(v\in W\) 指定一枚 \(B\) 内的邻点 \(u(v)\)，各无向键 \(u(v)v\) 互异。立方格深处可固定用 \(u(v)=v+e_1\)。设

\[
 \mathcal B=\max_{k\in B}\sum_{v\in W} G_B(v,k)G_\Lambda(u(v),k),
 \quad S=\sum_{kl\in E(B)}T_{kl},\quad
 j=\max_{kl\in E(B)}J_{kl},\quad q=\min_{v\in W}\tanh J_{u(v)v}.
\]

对这两张图有

\[
 q\frac{v_B^2}{\sum b_x^2}
 \ \le\ \sum_{v\in W}F_\Lambda(u(v))F_B(v)
 \ \le\ (1+j\mathcal B) S+\mathcal B v_\Lambda .                    \tag{2}
\]

左边由 GKS 的 \(G_\Lambda(u,x)\ge G_\Lambda(u,v)G_\Lambda(v,x)\)、\(G_\Lambda(u,v)\ge\tanh J_{uv}\)、自由域单调性和 Cauchy–Schwarz 给出。右边的每一枚温度导数都在原完整图中。Aizenman–Fernández 对齐次总易感率的泡不等式用到全空间求和，此处将一条磁腿的起始自由域选在指定热窗内。[Aizenman–Fernández，(5.23)–(5.31)](https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf#page=40)

以 \(\mathbb E^{xu,0}\) 表示完整图上独立的 \(\{x\}\triangle\{u\}\) 源、空源两流，\(C_u\) 为并图中 \(u\) 的分量。定义有向部分

\[
 I_{uv}^{xy}=G_\Lambda(x,u)\mathbb E^{xu,0}
                       G_{\Lambda\setminus C_u}(v,y),\qquad
 I_{uv}=\sum_{x,y}b_x b_y I_{uv}^{xy}.
\]

在四源、空源并图中按 \(u,v\) 是否分离切换，两种分离配对分别给 \(I_{uv}^{xy},I_{vu}^{xy}\)。例如在第一种配对暴露含 \(x,u\) 的分量后，\(v,y\) 只在余域带源。因此 \(T_{uv}=I_{uv}+I_{vu}\)。根相合时各源集取对称差，根仍是相应分量中的指定顶点。

对任一确定的集合 \(C\subset\Lambda\)，从磁端 \(y\in B\) 看其首次从 \(B\setminus C\) 跨入 \(C\) 的边，有

\[
 F_B(v)\le F_{\Lambda\setminus C}(v)
   +\sum_{k\in B\cap C}G_B(v,k)
     \left[b_k+\sum_{l\sim_B k}J_{kl} F_{\Lambda\setminus C}(l)\right].       \tag{3}
\]

具体地，若 \(y\in C\)，保留端点项 \(b_y G_B(v,y)\)。若 \(y\in D=B\setminus C\)，在 \(B,D\) 分别放 \(vy\) 源和空源流。\(G_B(v,y)-G_D(v,y)\) 是其未归一权中 \(y,v\) 在 \(D\) 内不连的部分，在 \(D\) 内切换即可验证。此时第一流从 \(y\) 出去必过 \(l\in D,k\in B\cap C\)。用流强 \(n_{lk}\) 上盖所过边的指示并抽去一份，得到系数 \(J_{kl}\)。事件 \(y\leftrightarrow l\) 于 \(D\) 内不变，再切换 \(yl\) 后，余权上盖为 \(G_D(y,l)G_B(k,v)\)。当 \(v\notin D\) 时同一证明直接给出边界项。在余腿上用 \(D\subset\Lambda\setminus C\) 的 GKS 即得 (3)。

现取 \(C=C_u\)。端点项用精确的 \(G_\Lambda(x,u)\mathbb P^{xu,0}(k\in C_u)=G_\Lambda(x,k)G_\Lambda(u,k)\)。对边界项，涉及的另一条切换是

\[
 \begin{aligned}
 &G_\Lambda(x,u)\mathbb E^{xu,0}
       [\mathbf 1_{k\in C_u}G_{\Lambda\setminus C_u}(l,y)]\\
 &\quad=G_\Lambda(l,y)\mathbb E^{ly,0}
       [G_{\Lambda\setminus C_l}(x,k) G_{\Lambda\setminus C_l}(u,k)]
 \ \le\ G_\Lambda(u,k) I_{kl}^{xy}.                                      \tag{4}
 \end{aligned}
\]

先在 \(k\in C_u\) 上切换 \(uk\)，两流的源变为 \(xk,uk\)。两端的等式可在同一非归一双流和中核对。两流分别带 \(\{x\}\triangle\{k\}\triangle\{l\}\triangle\{y\}\) 和 \(\{u\}\triangle\{k\}\) 源，限制为 \(x,k,u\) 在一个分量，\(l,y\) 在另一个。先暴露 \(C_k\)，得到左边切换后的余域二点。先暴露 \(C_l\)，得到右边的两个余域二点乘积；两份自由流在余域各自接到 \(k\)。最后用 GKS 上盖第二个因子，再以同一个两分量求和交换 \(xk\) 与 \(ly\) 的暴露顺序，即 \(G_\Lambda(l,y)\mathbb E^{ly,0}G_{\Lambda\setminus C_l}(x,k)=I_{kl}^{xy}\)。若标号重合使两组要求不交的根相同，则受限和为零。组内标号重合时空源及孤点约定仍给原式。[随机电流切换引理](https://arxiv.org/html/1912.07973v4#S3)

把 (3) 乘 \(b_xG_\Lambda(x,u)\)，对红流及 \(x\) 求和，用 (4) 得逐起点式

\[
 F_\Lambda(u)F_B(v)\le I_{uv}
  +\sum_{k\in B}G_B(v,k)G_\Lambda(u,k)
     \left[b_k F_\Lambda(k)+\sum_{l\sim_B k}J_{kl} I_{kl}\right].         \tag{5}
\]

对 \(v\in W\) 取指定的 \(u(v)\) 求和，首项至多 \(S\)。端点和为 \(\mathcal B v_\Lambda\) 的上界，另一项按无向键合并两种方向即至多 \(j\mathcal B S\)。这就证明 (2)。

## 原正平台与泡的尺度

在 \(Q^+\) 内置边长 \(2L\asymp R\) 的立方 \(B\)，选其中心半径 \(r=\lfloor L/K\rfloor\) 的立方 \(W\)。固定足够大 \(K\)，取 \(b=b_0\mathbf1_W\le a\)，\(b_0\asymp(R^3\chi_R)^{-1/2}\)。则 \(\sum b_x^2\asymp1/\chi_R\)、\(v_\Lambda\le1\)，且 \(v_B\ge c>0\)。说明最后一步：无限态中 \(v_\infty\asymp b_0^2r^3\chi_r\)。六面反射的自由盒比较将 \(W\) 内每对自旋的损失上盖为至多六个距离 \(\gtrsim Kr\) 的镜像二点。MMS 及滑动红外给这些值至多 \(C\chi_r/(Kr^3)\)，故总损失至多 \((C/K)b_0^2r^3\chi_r\)。固定比例尺度的 \(\chi_r\gtrsim_{r/R}\chi_R\) 保证剩余量有正下界。这里不要求热协方差随外盒单调。[自由盒镜像比较，§3 式 (39)–(54)](https://arxiv.org/html/2011.02814#S3) · [自由盒磁方差截取及模型输入](thermal-window.md) · [固定倍易感率比较](spatial-field-screen.md)

以 \(G_c\) 上盖 (2) 中两磁腿，对 \(v,u(v)=v+e_1\) 的和用 Cauchy–Schwarz，得 \(\mathcal B\le B_{CR}\)。所有原键耦合为 \(\beta_c\)，且 \(T_{kl}(b)\le T_{kl}(a)\) 由 GKS 对非负源展开逐项成立。先得 \((1+\beta_c B_{CR})T_R\ge c\chi_R-B_{CR}\)。\(\chi_R\to\infty\)、\(G_c(x)\to0\) 及 \(\chi_{CR}\lesssim_C\chi_R\) 给 \(B_{CR}=o(\chi_R)\)。固定 \(R\) 耗尽外部自由盒，左端热协方差只是有限支撑的自旋矩，得到 (1)。

用本单元的点态输入 \(G_c(x)\lesssim[(1+|x|)\log^\varepsilon(2+|x|)]^{-1}\) 按壳求和，\(B_{CR}\lesssim R\log^{-2\varepsilon}(2+R)\)。若仅使用 \(|x|G_c(x)\to0\)，同一求和给 \(o(R)\)。在具有过去包络指数 \(p'<3/2\) 的严格记录，还能对 \(G_c(x)\lesssim(\chi_R/R^3)(R/(1+|x|))^{p'}\) 求平方和，得

\[
 R\tau_R\ \gtrsim\ \frac{R^4}{\chi_R^2}
                          \qquad (p'<3/2\text{ 的记录}).                 \tag{6}
\]

若轴向衰减指数 \(p_*>1\)，任意 \(1<\alpha<\min(p_*,3/2)\) 的全尺度包络 \(G_c(x)\le C_\alpha(1+|x|)^{-\alpha}\) 给 \(R\tau_R\gtrsim_\alpha R^{2\alpha-2}\)。特别在 \(p_*=3/2\) 端点对每一 \(\delta>0\) 有 \(R\tau_R\gtrsim_\delta R^{1-\delta}\)。在 \(p_*=1\) 仍可使用上述相对四点尾和给的对数率。[严格记录的过去包络](interior-response.md) · [轴向指数与端点约定](rotor-chain-window-return.md)

## 固定实场与自由盒温移

给原临界无限态施加物理磁场 \(tY\)，\(t\ne0\) 固定。GKS 给 \(\operatorname{Cov}_c(E_{Q^+},Y^{2k})\ge0\)。在 \(e^{tY}\) 的偶展开保留二次项，用 \(\mu_c e^{tY}\le e^{t^2/2}\) 及 (1)，得到同一组键的有限场读数

\[
 \mu_{c,tY} E_{Q^+}-\mu_c E_{Q^+}
 \ \ge\ \tfrac12 t^2 e^{-t^2/2}T_R
 \ \ge\ c_t\frac{\chi_R}{1+B_{CR}} .                                  \tag{7}
\]

因此在题面的磁源与边窗上，按 \(\chi_R/R\) 归一的实场键能增量也发散。有限场同温比较在一般铁磁图上已有，(1) 给这里的临界空间尺度。[单键实场比较 (1)](palm-thermal-saturation.md)

另可用包含题面**完整磁源**的固定倍自由立方 \(H\)，给所有原近邻取同一逆温度 \(\theta\in[\beta_c/2,\beta_c]\)。系数 \(a\) 一直取原临界归一，\(v(\theta)=\langle Y^2\rangle_{H,\theta}\)。把 (2) 用于 \(B=\Lambda=H\)，支撑与壁之间留一个格距，则 \(S=v'(\theta)\)，\(q\ge\tanh(\beta_c/2)\)，\(\mathcal B\le B_{CR}\)，\(\sum a_x^2\asymp1/\chi_R\)。故对 \(w=1/v\) 有 \(w'\le C w-c\chi_R/(1+B_{CR})\)。由临界向冷侧积分，对 \(0\le s\le\beta_c/2\) 得

\[
 v(\beta_c-s)\ \le\
 \frac{C}{v(\beta_c)^{-1}+s\chi_R/(1+B_{CR})}.                        \tag{8}
\]

选固定盒倍数使 \(v(\beta_c)\ge3/4\)。取 \(s=A(1+B_{CR})/\chi_R\)，其中 \(A\) 是足够大的常数，则 (8) 使原磁化方差至少损失固定量。记 \(K_\theta(t)=\log\langle e^{tY}\rangle_{H,\theta}\)。每一温度的同场能量比较给 \(\partial_\theta K_\theta(t)\ge(t^2/2)e^{-t^2/2}v'(\theta)\)，所以同一温移还有 \(K_{\beta_c}(t)-K_{\beta_c-s}(t)\ge c_t>0\)。这份有限温移结论对应全自由盒均匀降耦合。(1)、(7) 对应无限态在指定内窗的原局部导数和临界固定实场。上述下界未给出原 Binder 缺口的固定正下界。
