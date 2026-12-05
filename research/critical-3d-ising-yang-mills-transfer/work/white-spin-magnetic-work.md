# 白自旋磁功、六个邻站与零场温度矩

在三维原最近邻无序态取 $v=\chi_\beta$、$a=\lceil\xi_\beta\rceil$，$P=K_s*P_1$、$s=\lfloor r a\rfloor$，其中 $0<r<1$ 固定，$K_s$ 为偶宇称立方均匀核，$P_1$ 为六邻均匀核。$J_u=6\beta P_1+u(P-P_1)$，$t=(1-\eta)/v$，$0<\eta<1$。在黑白二部格只给白站 $2h$ 场，$h=T/\sqrt{a^3 v}$。记 $W_u(h)$ 为此场的每站压强增量。消去所有黑自旋后的准确凸性差表明，$W_t(h)$ 就是原零场白报告的指定对数矩之比。归一值 $a^3W_t(h)$ 的全高斯预测为 $T^2/(2\eta)$，适用于 $v\gtrsim u_a$ 的温列。下面均先在偶边环面取每站热力学极限。[原白号上的准确观测 (11)–(13)](magnetic-response-bond-range.md)

## 真有限温度从哪一侧接近

设同图在白场与零场间的期望增量为 $\Delta_h$。对一枚黑站 $x$，定义
$$
 D_1(u)=\sum_zP_1(z)\,\Delta_h\langle\sigma_x\sigma_{x+z}\rangle,\qquad
 L_P(u)=\sum_z P(z)[G_{u,0}(x,x+z)-\Gamma_{u,2h{\bf1}_W}(x,x+z)].
$$
这两项各自非负，由 GKS 及 GHS 得到。给实际白、黑磁化分别记 $m_W,m_B$。因两种核行和均为一，全部键均跨黑白，一次真实插值严格给
$$
  2\partial_u W_u(h)=m_Bm_W-D_1(u)-L_P(u).                            \tag{1}
$$
以零场易感率 $v_u$ 及棋盘动量的零场谱值 $v_{\pi,u}$ 计，GHS 给 $m_W\le h(v_u+v_{\pi,u})$、$m_B\le h(v_u-v_{\pi,u})$，故乘积至多 $h^2v_u^2$。降去最近邻再加 $uP$ 给 $v_u\le v/(1-uv)$。原图白场的磁功至多 $h^2(v+v_{\pi,0})/2$，且 $0\le v_{\pi,0}\le1$。积分 (1) 得
$$
 a^3W_t(h)\le \frac{T^2}{2\eta}+\frac{T^2}{2v}
                        -\frac{a^3}{2}\int_0^t(D_1+L_P)\,du .           \tag{2}
$$
这两个独立的正损失都在规定的实际磁场。尤其 $\eta=1/2,T=1$ 时，一列上最后的积分乘 $a^3$ 有正下极限，就严格低于所预言的一。

即使不测该积分，每个充分近临界的无序温度也有严格的有限尺度差。写 $\beta_-=\beta-t/6$、$v_-=\chi_{\beta_-}$、$b_0(\gamma)=\chi'_\gamma/(6\chi_\gamma^2)$ 和 $B_\beta=\sum_zG_{\beta,0}(z)^2$。真实热宽给
$$
 a^3 W_t(h)
  \le \frac{T^2}{2[\eta+6v\int_{\beta_-}^{\beta}b_0(\gamma)\,d\gamma]}
                                      +\frac{T^2}{2v}
  \le \frac{T^2}{2\eta}-\frac{c_{\eta,T}}{B_\beta}
                         \quad(T\ne0).                                \tag{3}
$$
首式是 $v_t\le v_-/(1-tv_-)$ 与 $v_{\pi,t}\le1$。次式用同温零场的热微分 $b_0(\gamma)\gtrsim1/B_\gamma$、$B_\gamma\le B_\beta$ 及三维红外 $B_\beta\lesssim\sqrt v$。特别在 $\eta=1/2,T=1$ 从下侧接近；三维中 $B_\beta\to\infty$，这个符号本身容许极限等于一。[真实热斜率和平方泡](../../critical-3d-ising-lorentzian/work/marginal-bubble-response.md)

## 六白邻号的条件磁化

令 $A_x=\tfrac16\sum_{y\sim x}\sigma_y$。给定全部白号后，黑站的精确条件磁化为
$$
 \tanh[(6\beta-u)A_x+u(K_s*A)_x].
$$
在白场及零场两态，$\operatorname{Var}((K_s*A)_x)\le\|P\|_\infty v_u$，其均值至多 $2h v_u$（这里及以下可取 $T>0$）。因此在 $0\le u\le t$ 一致有
$$
 D_1(u)=\Delta_h E\,f_{\beta-u/6}(A_x)
             +O_{r,\eta,T}\!\left(v^{-1}\sqrt{v/a^3}\right),
 \qquad f_\gamma(A)=A\tanh(6\gamma A).                              \tag{4}
$$
在剩余平方边际 $v=a^{3/2+o(1)}$，误差是 $o(v/a^3)$；所需精度只用 $a/v\to0$。

给正场引入一枚鬼站。对偶函数的观测可把鬼簇的号也独立公平化。加鬼键后原六个邻站的 FK 分割可与零场耦合，使有场分割由零场分割并块而成。两个独立公平号换成一个共同公平号，对正权自旋和提高任意凸函数的均值。这给 $A_x$ 的偶凸序。$f_\gamma$ 在 $A=k/3$、$-3\le k\le3$ 的离散二阶差严格为正且有统一上下界。确实写 $z=\tanh(2\gamma)$，这些二阶差的最小值是 $(2z/3)(1-z^2)(1-3z^2)/[(1+z^2)(1+3z^2)]$，最大值为 $2z/3$。三维最近邻的严格临界上界 $\beta_c<0.23$ 保证 $z<1/\sqrt3$；且 $\gamma\to\beta_c>0$。将 $f_\gamma-c A^2$ 和 $C A^2-f_\gamma$ 在相邻取值间作线性延拓，二者均凸。于是
$$
 c\,\Delta_h E A_x^2\le \Delta_h E f_{\beta-u/6}(A_x)
                    \le C\,\Delta_h E A_x^2,\qquad
 A_x^2=\tfrac16+\tfrac1{18}\sum_{\{y,z\}\subset\{w:w\sim x\}}
                                     \sigma_y\sigma_z .                \tag{5}
$$
十五个白对的场增量各由 GKS 非负。若在 $v\gtrsim u_a$ 的全高斯温列，(2)、(4)–(5) 迫使这十五项中每一项在真实重分剂量上的平均都是 $o(v/a^3)$。单独一对在正比例剂量上仍有 $c\,v/a^3$ 的场增量，就可回到临界原场。[三维临界点的严格上界，Qiu](https://arxiv.org/abs/2611.31872)

也只须选一个剂量。对任意非负场及两枚键 $e,f$，写 $m_*=\sup_y m_y$，有
$$
 |\operatorname{Cov}_H(E_e,E_f)-\operatorname{Cov}_0(E_e,E_f)|
       \le C m_*^2\sum_{i\in e,j\in f}G_0(i,j).                       \tag{5a}
$$
两个无向点对可为待测白对、实际热键等任意距离。对四枚各异的端，按两种交叉、分离配对展开。先揭某一枚避鬼根 $K$，两根都避鬼的部分用四种可选端对之和除二。与零场相比，第一根未归一磁权的损失至多 $G_0(i,j)-\Gamma_H(i,j)\le m_*^2$，乘余下一条零场腿。给定该根后，第二根在同一删域的磁腿损失也至多 $m_*^2$，乘第一条零场腿。恰有一根接鬼的新增项只含删域两枚磁化的乘积，同样至多 $m_*^2$。共享一站时展开 $\sigma_x^2=1$ 后直接用 $0\le\Delta_h\langle\sigma_i\sigma_j\rangle\le m_*^2$，此时右侧含 $G_0(x,x)=1$。[两种分离配对与避鬼根的准确系数 (2)](magnetic-crossover-thermal-flow.md)

沿 $J_u$ 求导任一固定白对的 $\Delta_h\langle\sigma_y\sigma_z\rangle$，将 (5a) 对其余键以 $|P-P_1|$ 求和，得导数绝对值至多 $Cm_*^2v_u\le C_{\eta,T}v^2/a^3$。同一剂量上，记 $\nu_H,\nu_0$ 为六白号模去共同翻号后所得的两份分布。其总变差位于 $\tfrac12\max_{y,z}\Delta_h\langle\sigma_y\sigma_z\rangle$ 和 $\sum_{y<z}\Delta_h\langle\sigma_y\sigma_z\rangle$ 之间。在前述 FK 单调耦合中，只要六站上的两个分割一致即可使用相同的颜色，不一致必有一对白站新相连。全同号事件也够，其指示等于这六站全部偶单项的和除以 $32$，每个单项的场增量由 GKS 非负。于是若在任一指定 $0\le u_0\le t$ 有 $\|\nu_H-\nu_0\|_{\rm TV}\ge\epsilon v/a^3$，或全同号概率的增量达到此值，一枚白对的信号在长度至少 $c_{\eta,T}\min(\epsilon,1-\eta)/v$ 的相邻剂量段仍留一半。(2)–(5) 给归一磁功相对于预测值的固定正下差。也可只测 $u_0=0$，此时两份都是未改原最近邻格在白场与零场的真实局部律。取其余中间剂量时，白报告须按 [原凸性差恒等式 (11)](magnetic-response-bond-range.md) 重权。

整枚有限白块也可在任一指定剂量上测。取 $\ell=\lfloor s/3\rfloor$、$X=(K_\ell*\sigma_W)(y)$，$y$ 为白站。有
$$
 D_1(u)+L_P(u)\ \ge c\,[\operatorname{Var}_{u,0}X
                    -\operatorname{Var}_{u,2h{\bf1}_W}X]\ \ge0.       \tag{5b}
$$
确实 Ding–Song–Sun 的有号场差定理作用于一站 $x$：$m_x(g+H)+m_x(H-g)\le2m_x(H)$ 于所有 $H\ge0$、有号 $g$。沿任一 $g$ 方向在零求二阶，再沿非负 $H$ 积分，给全矩阵 $\Gamma_0-\Gamma_H\succeq0$。其对角为 $m_x^2$，各元由 GHS 非负。故可写 $(\Gamma_0-\Gamma_H)_{xy}=m_xm_y\langle v_x,v_y\rangle$，$v_x$ 均为单位向量。写 $\delta=D_1/(m_Bm_W)$，六种方向相等，每枚邻站有 $\|v_B-v_{B+e}\|^2=2\delta$。以同一 $K_\ell$ 平均这两个向量，记为 $V,U$，则 $\|U-V\|^2\le2\delta$。又逐址有 $K_s\ge c K_\ell*K_\ell$，因为后者支撑在偶立方 $Q_{2\ell}$ 且最大质量为 $O(\ell^{-3})$。平移对称和逐元非负给 $L_P/(m_Bm_W)\ge c\langle V,U\rangle\ge c(\|U\|^2/2-\delta)$。$m_W^2\|U\|^2$ 正是 (5b) 的方差差；GKS 给 $m_B\ge\langle\sigma_B\sigma_{B+e}\rangle m_W\ge\tanh(\beta-t/6)m_W$。这证得 (5b)。[有号场差定理，Ding–Song–Sun](https://arxiv.org/abs/2107.09243)

给白–白归一 Gram 核的偶子格平移谱记作 $\rho_W$。$\|U\|^2=\int|\widehat K_\ell|^2d\rho_W$，且 $1-\int|\widehat P_1|^2d\rho_W\le2\delta$，后式由一枚黑向量与六相邻白向量均值的内积为 $1-\delta$ 得到。因此 (1) 的两个真余量同时上盖白谱的固定高频部分和 $|k|\lesssim1/s$ 的低频部分（偶子格的倒格矢予以认同）。在全高斯的匹配温列，$J_u$ 逐键支配 $\beta_-$ 原图，混合 Lee–Yang 在该温度、同样白场给 $m_W\gtrsim hv$，因为 $v_-\asymp v$、$D_{\beta_-}\le D_\beta=o(a^3v^2)$；两种磁化均有同量级下盖。若末端达到 (13)，这两部分白谱都须趋零。(5b) 的方差差是 $m_W^2$ 减一笔正权平均的原白对场增量；由 (5a) 及 GHS 给 $|\partial_u m_W|\le C m_*v_u$，其导数也至多 $C_{\eta,T}v^2/a^3$。所以可逐个指定实剂量使用这个检验，尤其在 $u_0=0$ 只需一枚未改白块的两次方差。

### 固定站距的信号在整段剂量有独立上盖

对上述整段 $0\le u\le(1-\eta)/v$，固定任意真实格距 $z\ne0$，并令 $\gamma=\beta-u/6$、$v_\gamma=\chi_{\gamma,0}$。得到
$$
 0\le\Delta_h \langle\sigma_0\sigma_z\rangle_{J_u}
 \le \frac{(2h)^2}{2(1-u v_\gamma)^2}\,\partial_{J_z}\chi_{\gamma,0}
 \le C_{\eta,T}\frac{v}{a^3}\,|z|_1^2
             \sup_{\beta-1/(6v)\le\gamma'\le\beta}b_0(\gamma').      \tag{5c}
$$
先在 $\gamma$ 底图上加 $\tau P$。给固定的 $z$ 键轨道另加非负耦合 $\alpha$，整条 $\tau$ 流保持这些附加键不变。沿 $\tau$，真实 $\chi_\tau$ 的微分为 $\chi_\tau^2-\tfrac12 P:D_\tau$，这里两外槽为总磁化并按站数归一。负四阶的增键单调性使 $\partial_\alpha(P:D_\tau)\ge0$，故 $0\le\partial_\tau\partial_\alpha\chi_\tau\le2\chi_\tau\partial_\alpha\chi_\tau$。沿 $\tau\le u$ 积分，因 $\chi_\tau\le v_\gamma/(1-\tau v_\gamma)$，得到上式的平方因子。将白场上盖到全格正场 $2h$，利用逐键磁热保留率对场积分，其键能增量至多为 $(2h)^2\partial_{J_z}\chi_{J_u}/2$。有限阶微分可先在环面求出；固定原温度时此剂量仍在严格无序区，允许作热力学极限。最后用原零场 Gram 三角不等式 $\partial_{J_z}\chi_{\gamma,0}\le2v_\gamma^2|z|_1^2 b_0(\gamma)$。[增键输运与全格热导的格距律](magnetic-response-bond-range.md) · [三维普通近邻源的有限接通见证](../../critical-3d-ising-lorentzian/work/current-ergodic-intersection.md)

三维剩余分支的 $b_0\to0$。于是 (5a) 旁六枚指定白邻站的场致号分布变化，在**每个**亚极点剂量均为 $o(v/a^3)$；所有有限几何的白对和固定个数邻号也如此。总变差的上盖用前面单调 FK 分割的并合。更一般，只看一对站时，格距为 $o((\sup b_0)^{-1/2})$ 的场信号仍小于这个尺度。这排除了靠固定格星信号偏离磁功值的实现，并把可用的平均热损集中到 (5b) 中随 $a$ 放大的白块。对一枚原正场图还可用 (5c) 的首式直接估最近邻 $D_1(u)$，从而在 (2) 的温积分里，其每相关体积的总贡献为 $o(1)$。

## 只在未改最近邻零场测温度矩

参照态取 $\beta_-=\beta-t/6$ 的普通白号，不含磁场也不含任何长键。黑站所见原分子场为 $L_x^-=\beta_-\sum_{y\sim x}\sigma_y$，写
$$
 V=\sum_{x\ {\rm 黑}}\log\!\frac{\cosh(L_x^-+t(P*\sigma)_x)}
                                      {\cosh L_x^-},\qquad
 Z=\frac{e^V}{E_-e^V},\qquad
 M_p=\lim_{N\to\infty}\frac1N\log E_- Z^p,\quad p>1 .                \tag{6}
$$
$Z$ 是 $J_t$ 的白边际相对这份原温度白边际的准确密度，(6) 的测量完全在参照态；局部那部分降温的短程能量波动已经消去。对每个固定 $r,\eta$ 有
$$
 \begin{split}
 &0\le a^3 M_p\le C_r, &&1<p\le p_*:=1/(1-\eta),\\
 &a^3 M_p\longrightarrow\infty,\quad &&p>p_*,
             \quad\text{若全高斯且 }v\gtrsim u_a .
 \end{split}                                                         \tag{7}
$$
第一行对每个无序温度的上述取法均成立（$s$ 取正整数且 $a$ 充分大）。第二行可由一列原零场上某一个固定 $p>p_*$ 的有界上盖推翻。这里 $M_p/(p-1)$ 是每站 Rényi 散度。

为证第一行，给定白号作条件 Jensen，$E_-e^{pV}$ 至多为全格从 $J_-=6\beta_-P_1$ 实加 $ptP$ 的配分比，且 $E_-e^V\ge1$。令 $g=G_{\beta_-,0}$、$k=P*g/v_-$ 为一枚对称概率核。对于任意 $b v_-\le1$，有
$$
  0\le p(J_-+bP,0)-p(J_-,0)
       \le \frac12\sum_{j\ge1}\frac{(b v_-)^j}{j}k^{*j}(0)
       \le C/s^3.                                                     \tag{8}
$$
在严格不等号范围，Lebowitz 沿正耦合将两点逐项上盖于 $g*\sum_{j\ge0}(bP*g)^{*j}$，再对真实零场键能导数 $\tfrac12(P*G_{J_-+bP})(0)$ 从零积分。先对每个 $b v_-<1$ 耗尽，再由压强对有限总键强的 Lipschitz 连续性到端点。各项的 $k^{*j}(0)\le\|K_s^{*j}\|_\infty\le C/(s^3 j^{3/2})$：每步先报三个坐标的奇偶型，给定这些型后各坐标独立，在同奇偶的连续格区间上均匀。每坐标的 $j$ 步卷积最大质量至多 $C/(s\sqrt j)$。将公差二除去，均匀区间特征函数在 $|\theta|\le c/s$ 有 $e^{-c's^2\theta^2}$ 上盖，在 $c/s\le|\theta|\le C/s$ 有固定的严格折损，在 $C/s\le|\theta|\le\pi$ 由 $C'/(s|\theta|)$ 控制，积分即可，$j=1$ 直接计数。三坐标相乘再撤去奇偶报告。$p\le p_*$ 给 $ptv_-\le1$，取 $b=pt$ 得 (7) 第一行，包括端点。

为证第二行，令 $q=p/(p-1)$，以 $E_-$ 的 Hölder 和原白子格 GHS 得
$$
 a^3 W_t(h)\le \frac1q a^3 W_{J_-}(2qh{\bf1}_W)
                              +\frac{a^3M_p}{p}
                 \le \frac{qT^2}{2}(1+1/v)+\frac{a^3M_p}{p}.          \tag{9}
$$
若 $p>p_*$，则 $q<1/\eta$。原稿 (13) 对每个事先固定的 $T$ 都给 $T^2/(2\eta)$。先取温列下极限，再令固定 $T$ 任意大，即得 (7)。在 $\eta=1/2$，二阶的归一对数矩有界，每个固定 $p>2$ 的同一归一量都须发散。

原磁功本身也可只留 $V$ 对长磁场的一阶项 $tO_s^- =t\sum_{x\ {\rm 黑}}\tanh L_x^- (P*\sigma)_x$。点态余量介于零与 $t^2\sum(P*\sigma)_x^2/2$。在准确的 $J_t$ 白场及零场分别用 Jensen，每站误差至多 $C t^2\sup_x E_{J_t,H}(P*\sigma)_x^2$；上盖依次由 $\|P\|_\infty v_t$ 和 $4h^2 v_t^2$ 支付方差与均值平方。因此
$$
 \left|a^3 W_t(h)-
     a^3\lim_{N\to\infty}\frac1N\log
        \frac{E_-\exp(2hS_W+tO_s^-)}{E_-\exp(tO_s^-)}\right|
                                      \le C_{r,\eta,T}/v .             \tag{9a}
$$
这项线性化没有用到 $v^2/a^3$ 的正下界，六邻温度变化一直保留在普通参照态中。

## 给定白号的黑磁化在临界系数的实际值

可直接使用起初的 $\beta$，保留原六邻条件磁化
$$
 O_s=\sum_{x\ {\rm 黑}}\tanh\!\left(\beta\sum_{y\sim x}\sigma_y\right)
                                      (P*\sigma)_x,\qquad
 Z_\beta(z)=a^3\lim_{N\to\infty}N^{-1}\log E_{\beta,0} e^{z O_s/v}.
$$
以下 $k=P*G_{\beta,0}/v$ 完全是这一温度的两点概率核。记 $g_\beta=D_\beta/(a^3v^2)$ 并设
$$
 \Phi_\beta(z)=\frac{a^3}{2}
                   \sum_{j\ge1}\frac{z^j}{j}k^{*j}(0).
$$
有
$$
 \begin{split}
 &0\le Z_\beta(z)\le \Phi_\beta(z)\le C_r
                                    && (0\le z\le1),\\
 &0\le\Phi_\beta(1)-Z_\beta(1)
                  \le C_r(g_\beta^{1/3}+v^{-1}),\\
 &Z_\beta(z)\to\infty &&(z>1\ \text{固定，全高斯且 }v\gtrsim u_a).
 \end{split}                                                          \tag{10}
$$
一次对两点给定的返回和有固定正偏差，或任一超阈温度矩的一列有界，均能在保住暖磁量时回到原场。这个检验只需未改白自旋、其六邻条件磁化及同温两点，没有将平方泡从整体能量方差中相减。

记 $F_\beta(z)=a^3[p(J+zP/v,0)-p(J,0)]$。对每站条件对数配分作一阶 Taylor，余量非负，至多 $(z/v)^2(P*\sigma)_x^2/2$。在实际加核图下用 Jensen，得
$$
 0\le F_\beta(z)-Z_\beta(z)
       \le\frac{a^3 z^2}{4v^2}
                    (P*P*G_{J+zP/v,0})(0)\le C_r/v,\quad 0\le z\le1. \tag{11}
$$
最后用和 (8) 同一条 Neumann 上盖。卷积展开中有一个额外的 $P$，故第 $j\ge0$ 项至多 $Cv s^{-3}(j+1)^{-3/2}$，在 $z=1$ 仍可求和。可先在严格亚阈证明，再用两种每站压强的连续性到阈值。又 $E_{\beta,0}O_s/N=(P*G_{\beta,0})(0)/2\ge0$，所以 $Z_\beta(z)$ 非负且随 $z\ge0$ 非减。

为下盖 $F_\beta$，设 $A=P/v$，$C_u$ 为实加 $uA$ 后的零场磁协方差，$C_u^{\rm G}=G_{\beta,0}*\sum_{j\ge0}u^j k^{*j}$。在 $u<1$，两者逐点差非负。其行和差 $e(u)$ 满足
$$
 e'(u)\le \frac{2e(u)}{1-u}
        +\frac{\|A\|_\infty D_\beta}{2(1-u)^4},\qquad e(0)=0 .       \tag{12}
$$
这是同一实核的易感率导数。一次项为两行和的平方差除以 $v$，负四阶的绝对项由 $\|A\|_\infty D_{\beta,u}/2$ 上盖；原六阶传播给 $D_{\beta,u}\le D_\beta/(1-u)^4$。因此 $e(u)\le\|A\|_\infty D_\beta u/[2(1-u)^3]$。两压强导数之差至多 $a^3\|A\|_\infty e(u)/2$。积分至 $1-\epsilon$ 花 $C_r g_\beta/\epsilon^2$，而 $\Phi_\beta(1)-\Phi_\beta(1-\epsilon)\le C_r\epsilon$ 来自 (8) 的可和返回概率。取 $\epsilon$ 为 $g_\beta^{1/3}$，较大 $g_\beta$ 时直接用 $C_r$，再用 (11) 即得 (10) 第二行。[原有源四阶的增键传播](positive-coupling-transport.md) · [暖非线性易感率的临界上盖 (6)](magnetic-response-bond-range.md)

最后在**未改**齐次暖态只开真实匀体场 $h=T/\sqrt{a^3v}$，磁化为 $m$，磁功为 $W_\beta^{\rm hom}(h)$。用这份实场作相对熵变分，熵每站为 $hm-W_\beta^{\rm hom}(h)$。因这时黑条件磁化是 $\tanh(L_x+h)$，有
$$
 E_h O_s/N\ge\tfrac12 m^2
  -\tfrac h2[\,m+\sqrt{v\|P\|_\infty}\,]\qquad(h>0).
$$
第一项来自真实黑白两点不低于 $m^2$，第二项用条件磁化的一阶 Lipschitz 性和暖场截断两点的零场上盖。全高斯且 $v\gtrsim u_a$ 时，所有固定 $T$ 都有 $m/(hv)\to1$、$W_\beta^{\rm hom}(h)/(h^2v)\to1/2$。放进变分便得 $\liminf Z_\beta(z)\ge(z-1)T^2/2$，再令 $T$ 任大。这条超阈下盖只用原场的真实磁功。三维原格在超阈有无有界温列，仍需估计上述普通白号的指数矩。[未改暖实场保持线性的必要条件 (3)](warm-magnetic-field-scale.md)

只开原白场 $H>0$ 还能定量。写 $w=(v+v_{\pi,0})/2$、$b=(v-v_{\pi,0})/2$、$\zeta=2zb/v$。黑站现在恰有条件磁化 $\tanh L_x$，故 $E_H O_s/N\ge m_Bm_W/2$，而每站相对熵由 GHS 上盖于 $Hm_W/4$。以总白磁化为源的 Lee–Yang 磁化下盖给 $m_W\ge Hw/(1+q)$、$m_B\ge Hb/(1+q)$，其中 $q=H^2 D_\beta/(6b)$；两种混合负四阶均由全体的 $D_\beta$ 上盖。若 $\zeta>1$，取 $q=(\zeta-1)/(\zeta+1)$ 代入熵变分，就有
$$
        Z_\beta(z)\ \ge \frac{3wb}{8v^2g_\beta}
                              \frac{(\zeta-1)_+^2}{\zeta}.             \tag{13}
$$
在 $\zeta\le1$ 时取零下盖。因 $v_{\pi,0}\le1$，这在 $z-1\gg \sqrt{g_\beta}+1/v$ 的超阈窗保证发散。式 (13) 自身不假设原场高斯。
