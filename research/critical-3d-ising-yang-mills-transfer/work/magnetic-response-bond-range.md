# 暖易感率对不同格距真键的响应

令 $G$ 为平移不变、无序、零场铁磁 Ising 的真实两点，$\chi=\sum_zG(0,z)$。以 $S$ 表总磁化，先在平移不变有限环面计算，最后在所用无序温度耗尽。$\partial_{J_z}$ 指给全部平移的无向 $z$ 键同时加同一强度，$z\ne0$；卷积核则按汉密尔顿指数 $\tfrac12\sum_{x,z}J(z)\sigma_x\sigma_{x+z}$ 计。原三维最近邻态的轴向指数长记作 $a=\lceil\xi_\beta\rceil$，$u_a$ 与 $d=d_{Ca}$ 用未改临界窗测量。

## 真实热响应的条件负定性

在任意有限无场铁磁图，取非负磁源 $Y=\sum f_x\sigma_x$、$F_x=E(\sigma_xY)>0$。存在实 Hilbert 空间的一组单位向量 $v_x$，使
$$
 1-\langle v_x,v_y\rangle
   =\frac{\operatorname{Cov}(\sigma_x\sigma_y,Y^2)}{2F_xF_y},
 \qquad
 \langle v_x,v_y\rangle
   =\frac{-\kappa_4(\sigma_x,\sigma_y,Y,Y)}{2F_xF_y}.                \tag{1}
$$
事实上在任意有号外场下逐对截断磁两点受零场上盖，因而 $\operatorname{Var}(Y)$ 在零场沿任一有号方向达到最大。其负 Hessian 是 (1) 分子组成的半正定矩阵。由于 $\sigma_x^2=1$，其对角元恰为 $2F_x^2$。式 (1) 给出的 Gram 内积是非负的；以 $f_zG(x,z)/F_x$、$f_wG(y,w)/F_y$ 各抽一个远端，两份有源电流在并图中接通的普通概率就是该内积。于是格距 $s$ 的一对端点的**分离率平方根**受任一连接路径上各邻端分离率平方根之和上盖。这在每个固定远窗和同一幅格图上成立。[任意有号场的磁两点上盖](https://arxiv.org/abs/2107.09243) · [固定两端的四阶半正定性](film-surface-field.md) · [对暖远窗的实空间应用](thermal-pair-interaction-match.md)

取 $Y=S$，则 $F_x=\chi$。写 $K(z)=\langle v_0,v_z\rangle$。每个固定无序温度，$0\le K\le1$ 且 $K$ 可和，后者由暖负四阶的树图及可和两点得出。正定性给一份谱概率 $\rho_\beta$ 于格动量环面，满足
$$
 b_\beta(z):=\frac{\partial_{J_z}\chi}{2\chi^2}
       =1-K(z)=\int(1-\cos(k\cdot z))\,d\rho_\beta(k).
                                                                    \tag{2}
$$
这里 $K(0)=1$。归一因子可直接从 $\partial_{J_z}\chi=\operatorname{Cov}(\sigma_0\sigma_z,S^2)$ 检查；在不与负向重复计数的无穷格上这对每个非零 $z$ 成立。相应密度为 $\sum_z e^{ik\cdot z}K(z)$ 乘归一 Haar 测度。最近邻原模型中 $b_\beta(e_i)=b_0(\beta)=\chi'_\beta/(6\chi_\beta^2)$。特别 $b_\beta(z)\le |z|_1^2 b_0(\beta)$。即使热键改变了磁测量的两端，(2) 仍只用同一暖模型的真实微分。若 $D_\beta=-\sum_{x,y,z}U_{4,\beta}(0,x,y,z)$，式 (1) 还给 $\sum_zK(z)=D_\beta/(2\chi^2)$。因此 $D_\beta\gtrsim\chi^2 b_0^{-3/2}$ 于三维，因为所有 $|z|_1\le c/\sqrt{b_0}$ 都有 $K(z)\ge1/2$。

还可用连续时间的普通最近邻游走来挑热键的两个端点。令 $P_t$ 为总跳率一的分布，$\omega(k)=1-\tfrac13\sum_{i=1}^3\cos k_i$。将零位移看作自旋平方的常数项，真实归一温度响应为 $\sum_zP_t(z)b_\beta(z)=1-\int e^{-t\omega(k)}d\rho_\beta(k)$。它随 $t$ 递增且凹，初斜率为 $b_0$。若 $t=a^2$ 处的响应至多为 $1-\eta$，则 $\rho_\beta\{\omega(k)\le C_\eta/a^2\}\ge\eta/2$。由于谱密度逐点至多 $D_\beta/(2\chi^2)$，这就给 $D_\beta/(a^3\chi^2)\ge c_\eta$。沿 $\chi_\beta\gtrsim u_a$ 的暖温列，末节 (6) 随即给临界非高斯子列。该读数只涉及原模型对一组零剂量磁键的导数；这里的游走只决定测哪些站对。

这个谱律还能逐温度积分。对两个偶、有限程且非负的平移耦合核 $J_1,J_2$，记 $\lambda_J(k)=\sum_z J(z)(1-\cos(k\cdot z))$。若 $\lambda_{J_1}\le\lambda_{J_2}$ 逐动量成立，则
$$
                      \chi(J_1)\le\chi(J_2).                         \tag{3}
$$
在有限环面把核从 $J_1$ 线性插值到 $J_2$。沿每个实际铁磁中间态，逆易感率的负导数是 $\int(\lambda_{J_2}-\lambda_{J_1})\,d\rho$，非负。在环面直接由卷积形式微分，半周期的位移也按对称核的 $1/2$ 正确计数。取无序热力学极限即得 (3)，例如两端都是实际无序态时可用周期耗尽。类似地，任意本来允许的共同铁磁核都可先加在两端。按每一格步的实增量表示多格步，含 $\sum_zK(z)|z|_1|z_i|$ 的三个最近邻刚度即可上盖新增平移核的符号。这是对长短程分配的比较，并没有用它替代原模型的临界点。

## 在总交换强度固定时重新分配一份 $1/\chi$

取原无序态 $J$ 和偶、非负、有限程的概率耦合核 $P$，$P(0)=0$。令 $D=-\sum U_4(0,x,y,z)$，$Q=\|P\|_\infty D/(2\chi^2)$。对真实模型 $J+tP$，$s=t\chi<1$ 时有
$$
 (1-s)\ \le\ \frac{\chi}{\chi(J+tP)}
       \ \le\ C\,[\,1-s+\sqrt Q\,].                                \tag{4}
$$
该式定量比较趋近 $t\chi=1$ 的整个区间。首先写 $\chi_t$、$D_t$ 为新模型的真实热力学量。微分耦合给
$$
 \partial_t\chi_t=\chi_t^2-\tfrac12\sum_z P(z)
     [-\kappa_{4,t}(\sigma_0,\sigma_z,S,S)],\qquad
 0\le\chi_t'\le\chi_t^2,\qquad D_t\le D(1-t\chi)^{-4}.
$$
最后的上盖由混合六阶的非负号给 $\partial_t D_t\le4\chi_t D_t$。这是同一份格上四个磁槽的传播。[单层正耦合的微分与传播 (1)–(3)](positive-coupling-transport.md) 这些微分可先在有限环面实施，并在任一固定 $s<1$ 耗尽；原态指数可和，$G_t\le(I-tG_0P)^{-1}G_0$ 在稍小的正指数权中可和，故整个所用剂量在无序侧。设 $y(s)=\chi/\chi_t$。由 (2) 的非负逐站权，
$$
   y(0)=1,\qquad -1\le y'(s)\le -1+\frac{Q y(s)^2}{(1-s)^4}.
$$
在 $1-s\ge 3\sqrt Q$ 的区间，只要 $y(s)\le2(1-s)$，积分就给 $y(s)\le(1-s)+4Q/(1-s)<2(1-s)$，故连续性关闭该界。超过这段后用 $\chi_t$ 非减。$3\sqrt Q\ge1$ 时上盖直接由 $y\le1$ 得到。这给 (4)，无需给新增各边分配不同的临界温度。

在三维最近邻原态，把总强度 $t=1/\chi_\beta$ 从六个最近邻方向均匀撤出，全数放入 $P$。新的对称物理核是
$$
  J^{\rm new}(z)=\left(\beta-\frac{1}{6\chi_\beta}\right)
        {\bf1}_{|z|_1=1}+\frac{P(z)}{\chi_\beta}.
$$
其非对角耦合的行和准确等于 $6\beta$。令 $\epsilon_\beta=\sup_{\beta-1/(6\chi_\beta)\le\gamma\le\beta} b_0(\gamma)$。在 $Q_\beta=\|P\|_\infty D_\beta/(2\chi_\beta^2)\le1$ 时，
$$
  \frac{\chi(J^{\rm new})}{\chi_\beta}
       \ge \frac{c}{\epsilon_\beta+\sqrt{Q_\beta}} .                  \tag{5}
$$
从真实冷减耦合后的 $\widetilde\beta=\beta-1/(6\chi_\beta)$ 出发，$\chi_{\widetilde\beta}^{-1}-\chi_\beta^{-1}\le\epsilon_\beta/\chi_\beta$ 是原热导的积分。$b_0\le1$ 使两易感率可比，而 $t\chi_{\widetilde\beta}<1$。暖负四阶的增键单调性给 $D_{\widetilde\beta}\le D_\beta$，代 (4) 即证 (5)。在全高斯的三维剩余支，固定两邻端的两枚临界 IIC 在有限随机距离内接通。用 Panis 定理 3.1 (3.2) 的普通磁端权传递到各充分近临界温度，得到 $\epsilon_\beta\to0$。[三维近根的有限见证](../../critical-3d-ising-lorentzian/work/current-ergodic-intersection.md) · [局部事件的暖源收敛](https://arxiv.org/html/2406.15243v2#S3.SS1)

## 将核的支撑放到相关长度以内

对每个无序温度，设 $\delta=d_{Ca}(u_a/\chi_\beta)^2$。在三维有
$$
 g_\beta:=\frac{D_\beta}{a^3\chi_\beta^2}
       \le C \min\{1,\delta\}\,[1+\log^+(1/\delta)]^9.               \tag{6}
$$
以不交的边长 $a$ 小立方铺格，$X_j$ 表第 $j$ 胞的均匀自旋平均。平移后先在原点胞内平均固定第一站，另三站在全格求和。于是 $D_\beta=a^9\sum_{i,j,k}[-\kappa_4(X_0,X_i,X_j,X_k)]$。每个括号都非负，由四槽 Hölder 及临界原窗上盖为 $C d_{Ca}(u_a/a^3)^2$。若四胞直径以胞宽计为 $l$，另由真实换源 $-U_4\le2G(x,y)G(z,w)$，可先挑跨直径的配对。普通胞平均的磁二点至多 $C(\chi_\beta/a^3)e^{-c l}$ 于该长腿，任一短腿至多 $\chi_\beta/a^3$。长腿上盖用轴线转移 $q_\beta(r)\le e^{-(r-a)/\xi_\beta}q_\beta(a)$、MMS 及 $q_\beta(a)\le C\chi_\beta/a^3$。对至多 $O((l+1)^9)$ 个直径不超过 $l$ 的组三元胞按 $\min(\delta,e^{-cl})$ 求和便得 (6)。这个估计处理的是全空间无序态的非线性易感率，临界四点只在一个真胞量取。

因而沿任一 $\delta\to0$ 的温列，比如 $\chi_\beta\gtrsim u_a$ 的全高斯温列，令 $s=\lceil a\,\delta^\gamma\rceil$、$0<\gamma<1/3$，将 $P$ 选作 $Q_s$ 中除原点外的均匀核。(6) 给 $Q_\beta\le C_\gamma\delta^{1-3\gamma}[1+\log(1/\delta)]^9=o(1)$。未改模型的易感率 $\chi_\beta$ 因而必须在 (5) 的**真实有限耦合**重新分配下放大无界倍数，即使该核支撑的半宽是 $o(a)$，总键强逐站保持相同。相反，在这条温列上若实际放大倍数保持有界，就能排除全高斯。还未证明三维最近邻系统对这项次相关长度的交换重分配具有这样的上盖。式 (1) 的邻点费用与较长真键的响应属于同一份原格，它们在中间尺度怎样接合仍决定两点路线能否闭合。

还可按原临界两点选择 $b$，使 $u_b\asymp\chi_\beta$，允许 $b/a$ 趋零。取任意 $M\ge2$，写 $p_\beta(r)=\chi_\beta^{-1}\sum_{|x|_\infty>r}G_\beta(0,x)$，则
$$
 \frac{D_\beta}{b^3\chi_\beta^2}\le
 C\left[M^9 d_{Cb}\left(\frac{u_b}{\chi_\beta}\right)^2+
             \frac{\chi_\beta^2}{b^3}\,p_\beta(Mb/2)\right].        \tag{7}
$$
对四个磁端直径至多 $Mb$ 的部分，用 (6) 的分胞证法只计相应的 $O(M^9)$ 组，不移大原临界测试窗。其余部分用零场四点树图 $-U_4(x_1,\ldots,x_4)\le2\sum_z\prod_i G_\beta(x_i,z)$。对三个自由磁端及中心 $z$ 求和，所得四条相对位移恰按四份普通两点权归一，其中至少一条长于 $Mb/2$。[零场四点树图](https://arxiv.org/html/1912.07973v4#S4.SS1) 因此只要真实两点的这个外尾和第一项在同一 $M$ 上都趋零，(5) 已经要求在 $o(b)$ 内的键强重分配能使磁易感率放大无界倍。具体可取核宽为 $b$ 乘 (7) 右侧的任意固定 $\gamma$ 次幂，$0<\gamma<1/3$，再向上取整。

例如记 $J_b^\beta=\chi_\beta^2/b^3$。对任意变化温列，若
$$
 d_{Cb}\,[\,\max(1,a/b)\{1+\log(2+J_b^\beta)\}\,]^9\longrightarrow0
 \quad\text{且}\quad u_b\asymp\chi_\beta,                            \tag{8}
$$
这个结论就成立。将方括号再乘一个足够慢的发散因子作 $M$。暖两点的指数尾 $p_\beta(R)\le C e^{-cR/a}$ 使 (7) 第二项趋零，所选慢因子保住第一项。若实际两点远尾较轻，可直接用 (7)。这样即使磁量半径与最轻传播质量的长度之间有发散比值，也能在原磁量所属的尺度使用有限强度实验。

## 在原格的一种自旋上测有限匀场磁功

上述交换可用一个完全由原格零场自旋计算的插入测量，而且能在固定的块磁场单位看出放大。先取偶边长环面，记其站数为 $N$，分黑白两个子格。令 $P_1$ 为六个最近邻的均匀概率，$K_s$ 是 $Q_s$ 中偶宇称位移的对称均匀概率，$P=K_s*P_1$。此 $P$ 只取黑白异色位移、没有对角，$\|P\|_\infty\le Cs^{-3}$，支撑半宽不超过 $s+1$。设 $(J_t)(z)=6\beta P_1(z)+t[P(z)-P_1(z)]$。设 $L_x=\beta\sum_{y\sim x}\sigma_y$ 为黑站处由六枚白自旋给出的实际分子场，记
$$
 B_s=\frac12\sum_{x,y\ {\rm 黑}}K_s(y-x)
                 (L_x-L_y)(\tanh L_x-\tanh L_y)\ \ge0 .
$$
这是用两处未改原格的局部场读出的平方差权，大小与相应的 $(L_x-L_y)^2$ 在固定常数内可比。以下保留写出的精确系数。令 $\lambda=t/(6\beta)$、$S=\sum_x\sigma_x$，定义每站磁功
$$
 W^{\rm obs}_s(h)=\frac1N\log
   \frac{E_{\beta,0}\exp[hS-\lambda B_s]}
        {E_{\beta,0}\exp[-\lambda B_s]} .
$$
$0\le\lambda\le1$、$\beta_c/2\le\beta\le\beta_c$ 时，和真实交换后模型在匀场的每站磁功 $W_{J_t}(h)$ 相比有体积一致的误差
$$
                  |W^{\rm obs}_s(h)-W_{J_t}(h)|
                        \le C(\lambda^2+\lambda |h|).                \tag{9}
$$
确实给定全部白自旋，黑自旋条件独立。改变前后每个黑站所见场依次为 $h+L_x$ 与 $h+\bar L_x$，$\bar L_x=L_x+\lambda[(K_s*L)_x-L_x]$。在分配函数中消去这些黑自旋，两图的比逐份白报告为 $\prod_x\cosh(h+\bar L_x)/\cosh(h+L_x)$ 的原态均值。该乘积不超过一，由 $\log\cosh$ 的凸性及 $K_s$ 的平移性可见。其对数与 $-\lambda B_s$ 之差至多 $C N(\lambda^2+\lambda|h|)$，因为 $|L_x|\le6\beta$、$\log\cosh$ 的二阶导数至多一，且 $\tanh$ 为一阶 Lipschitz。平移及对称性使一次差之和准确等于 $B_s$。在场 $h$、零场各估一次即证 (9)。先作热力学极限仍成立，固定 $s$ 时各作用有限程。

具体取 $\chi=\chi_\beta\asymp u_a$、$g=D_\beta/(a^3\chi^2)$、$Q=\|P\|_\infty D_\beta/(2\chi^2)$。假定 $g,Q,\epsilon_\beta\to0$；如 (6) 所示，在这条热匹配的全高斯温列上 $s=\lceil a d^\gamma\rceil$、$0<\gamma<1/3$ 就可。选实际参数
$$
 \eta=\max\{\sqrt{\epsilon_\beta}, Q^{1/4}, g^{1/4}\},\qquad
       t=(1-\eta)/\chi,\qquad h=1/\sqrt{a^3\chi}.
$$
在原总交换不变的这一模型，$\chi_{J_t}\gtrsim\chi/\eta$、$D_{J_t}\le D_\beta/\eta^4$。第一式从 $\beta-t/6$ 用 (4)，此时 $1-t\chi_{\beta-t/6}$ 介于 $\eta$ 和 $\eta+C\epsilon_\beta$；第二式是上文同一真实四阶传播。均匀 Lee–Yang 乘积给 $W_{J_t}(h)\ge h^2\chi_{J_t}/2-h^4D_{J_t}/24$，故
$$
       a^3W_{J_t}(h)\ge c/\eta,\qquad
       a^3W_{\beta}(h)\le\tfrac12.                                  \tag{10}
$$
因为剩余的绝对费用至多 $g/(24\eta^4)\le1/24$，而 $\eta\to0$。第二式只用未改原态的 GHS。这里已经把无穷小易感率的放大移到了真实有限匀场；即使放大后的模型在更小的场迅速弯曲，(10) 也须成立。

写 $J_a^\beta=\chi^2/a^3$。在 $\inf J_a^\beta>0$ 的这条分支上，(9) 对 $a^3W^{\rm obs}$ 的误差至多 $C/J_a^\beta+o(1)$，其中 $\lambda |h|a^3\le C a^{3/2}/\chi^{3/2}\to0$。若 $J_a^\beta\to\infty$，误差实际趋零。正对数幂 $q_c(r)\asymp r^{-3/2}(\log r)^\alpha$、$\alpha>0$ 且 $\chi_\beta\asymp u_a$ 时正有这个余量。于是只用原三维态、一批白站局部磁场差以及同一个总自旋 $S$，全高斯也要求 $a^3W^{\rm obs}_s(1/\sqrt{a^3\chi})\to\infty$。沿一列对该比值给出有界独立估计即可回原场。未加 $\lambda B_s$ 的普通磁功已被 (10) 上盖，尚需控制的是这批次相关尺度的场差与同一匀场磁化的共同分布。

## 固定剂量下只用白自旋的准确预测

还可不输入 $d$ 来选择实验参数。固定 $0<\eta<1$、$0<r<1$ 及实数 $T$，令 $s=\lfloor ra\rfloor$、$t=(1-\eta)/\chi_\beta$、$h=T/\sqrt{a^3\chi_\beta}$。保留真正的凸性差
$$
 {\cal B}_{s,\lambda}=\sum_{x\ {\rm 黑}}
       [\log\cosh L_x-\log\cosh\bar L_x]\ge0,\qquad
 S_W=\sum_{y\ {\rm 白}}\sigma_y.
$$
只给白站施 $2h$ 场，给定白号后黑站始终处于零外场。故有限环面上有精确式
$$
 \frac1N\log
    \frac{E_{\beta,0}\exp[2h S_W-{\cal B}_{s,\lambda}]}
         {E_{\beta,0}\exp[-{\cal B}_{s,\lambda}]}
         = W_{J_t}(2h\,{\bf1}_{W}).                                  \tag{11}
$$
左侧的两个函数都只看同一份未改最近邻零场图的白自旋，且每个 $\bar L$ 只需从预定半宽 $s$ 读数。用 $\lambda B_s$ 代替 $\mathcal B_{s,\lambda}$ 才花 (9) 的二阶费用。

白磁化的零场方差可从上下同时标定。一般有限铁磁图上，对称逐项非负的增键方向 $A$ 满足
$$
        \frac{d}{dt}G_{J+tA}^{-1}+A\succeq0 .                        \tag{12}
$$
由两个单站的 Ding–Song–Sun 上盖，对每一对 $x,y$，矩阵 $[-\kappa_4(\sigma_x,\sigma_y,\sigma_i,\sigma_j)]_{i,j}$ 半正定，因为任意有号外场中两点截断关联在零场达到最大。把这些矩阵以 $A(x,y)/2$ 求和，再用固定正矩阵 $G_t^{-1}$ 在两侧相乘。零场的耦合微分 $G'_t=G_t A G_t-(A:D_t)/2$ 即给 (12)。这个序对任意有号线性磁测试成立。取平移不变的纯黑白异色作用 $J_t$，由零耦合一路增加到该作用，在棋盘动量 $\boldsymbol\pi=(\pi,\pi,\pi)$ 有 $\widehat G_{J_t}(\boldsymbol\pi)\le(1+6\beta)^{-1}$，因为新增总行和为 $6\beta$、此模的键乘子为 $-6\beta$。因此 $4\operatorname{Var}(S_W)/N=\chi_{J_t}+\widehat G_{J_t}(\boldsymbol\pi)$，而 $-\kappa_4(S_W)/N\le D_{J_t}$ 由零场负四点逐项非负给出。

沿 $\chi_\beta\gtrsim u_a$ 的全高斯温列，对上述每一组**事先固定**的 $r,\eta,T$，(11) 给出的普通白号观测量满足
$$
 \lim_{\beta\uparrow c} a^3\lim_{N\to\infty}
    \frac1N\log
    \frac{E_{\beta,0}\exp[\,2h S_W-{\cal B}_{s,\lambda}\,]}
         {E_{\beta,0}\exp[-{\cal B}_{s,\lambda}]}
                   =\frac{T^2}{2\eta}.                               \tag{13}
$$
确实 (6) 使 $g\to0$，固定 $r$ 后 $Q=O_r(g)\to0$。在 (4) 的证明中保持 $\eta$ 固定，$0\le y(s')-(1-s')\le C_\eta Q$ 对 $s'\le1-\eta$ 一致。合并 $\chi_{\beta-t/6}/\chi_\beta\to1$ 后即得 $\chi_{J_t}/\chi_\beta\to1/\eta$，$D_{J_t}\le D_\beta/\eta^4$。对正白磁源的 Lee–Yang 磁功上下盖，二次项的棋盘余量为 $O_T(1/\chi_\beta)$，四次误差至多 $C_{\eta,T}g$，完成 (13)。$r$ 可任取很小的固定数，也可在这个极限之后令 $r\downarrow0$。若 $J_a^\beta\to\infty$，(13) 中可用一次项 $\lambda B_s$ 代替精确凸性差，因为每站的误差为 $O(\lambda^2)$。

由此，对任意一组固定 $r,\eta,T$，若原三维模型在保住暖磁量的一列上偏离 (13) 的明确值一个正常数，原临界场即有非高斯子列。比如 $\eta=1/2,T=1$ 预言每个相关体积的值是一，撤去所加的白号代价时相同读数在全高斯下趋于 $1/2$。当前需要估计的全是原白号下两个明确可积函数之比；尚未由白自旋的几何证明真实偏离。
