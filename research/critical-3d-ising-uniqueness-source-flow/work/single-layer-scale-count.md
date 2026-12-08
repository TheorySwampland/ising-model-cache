# 单层删面损失趋零时，偏离高斯自由场的尺度数

考虑题面的临界零场、原方差规范 $X_R$，参考非负紧支光滑窗 $\psi$ 满足 $E X_R(\psi)^2=1$。取前文的一张正深度格层和其上的任一固定非零正窗，记 $e_R$ 为删面前后同一方差的损失，也可取任意一个固定非零实剂量的压力损失。用 $\Gamma$ 表示同一规范的无质量高斯自由场律，用 $U$ 表示场律弱拓扑中 $\Gamma$ 的任一开邻域。

若 $R_n\to\infty$ 且 $e_{R_n}\to0$，则存在**与该序列无关**的有限整数 $M_U$，使对每个固定整数 $N$，在任意充分大的 $n$ 都有
$$
 \#\{j\in[-N,N]\cap\mathbb Z:\ \operatorname{Law}(X_{2^jR_n})\notin U\}\le M_U.                  \tag{1}
$$
特别地，可沿所给全列选取 $N_n\uparrow\infty$ 保持相同预算，并使 $2^{-N_n}R_n\to\infty$。单层判据已经在其邻近的一整段伸缩尺度内选择高斯自由场的任意既定精度，只容许有界个例外。下文还给出不先指定零损失子列的密度结论。[单层损失与零质量谱原子](positive-layer-boundary-test.md)

## 一个倍宽的参考窗记录了多少谱质量

若 $X$ 是任意原场切线，置 $\psi_r(x)=\psi(x/r)$、$Q_X(r)=r^{-5}E X(\psi_r)^2$。由无接触的 Källén–Lehmann 表示，
$$
 Q_X(r)=\int_{[0,\infty)} H(rm)d\rho_X(m),\qquad
 H(z)=\int\!\int\frac{\psi(x)\psi(y)}{4\pi|x-y|}e^{-z|x-y|}\,dx\,dy .
$$
$H$ 对正实轴严格递减，在零点正且有限，在正无穷趋零。$Q_X(1)=1$，一般 $\rho_X$ 无需总质量有限。令
$$
 d(X)=\log_2\frac{Q_X(1)}{Q_X(2)} .
$$
$d(X)\ge0$ 且连续，因为场律紧性接口含统一矩控制及定倍方差下界。$d=0$ 迫使谱只支撑于零，进而由 Coulomb 协方差的原场刚性得到 $\operatorname{Law}(X)=\Gamma$。因此，在落于 $U$ 外的紧切线集上有 $d(X)\ge h_U>0$；若该集合为空，则 (1) 可取 $M_U=0$。[二点谱及全场刚性](relative-momentum-profile.md)

写 $T_rX(f)=X(f(\cdot/r))/(E X(\psi_r)^2)^{1/2}$。同一切线上的每一次伸缩满足
$$
 d(T_{2^j}X)=\log_2\frac{Q_X(2^j)}{Q_X(2^{j+1})}.
$$
若 $X$ 是 $e_{R_n}\to0$ 的同列聚点，已有 $0<\rho_X(\{0\})\le\rho_X([0,\infty))\le2\rho_X(\{0\})$。单调收敛和有界收敛给 $Q_X(0+)/Q_X(+\infty)=\rho_X([0,\infty))/\rho_X(\{0\})$。于是两端无限的尺度和满足
$$
          \sum_{j\in\mathbb Z}d(T_{2^j}X)
       = \log_2\frac{\rho_X([0,\infty))}{\rho_X(\{0\})}\le1.       \tag{2}
$$
故可取 $M_U=\lfloor 1/h_U\rfloor$。例如用一个正数 $a$ 表示可分辨的倍宽缺口，整条切线上 $d\ge a$ 的 dyadic 宽度数至多 $\lfloor1/a\rfloor$。这里控制任意完整场律的邻域，是因为每个离开该邻域的切线均有倍宽缺口。

若 (1) 对某个固定 $N$ 失效，抽取 $X_{R_n}\Rightarrow X$，并固定至少 $M_U+1$ 个反例下标。原规范的伸缩恒等式和矩紧性给各 $X_{2^jR_n}\Rightarrow T_{2^j}X$。$U$ 外闭，所以这些下标各支付 $h_U$，与 (2) 矛盾。对 $N$ 逐一作晚宽选择，即得到趋于无穷的 $N_n$。

## 任意晚宽区段中的密度

对整数 $k$ 记 $b_k=\mathbf1_{\{\operatorname{Law}(X_{2^k})\notin U\}}$，令 $S_\varepsilon=\{k\ge0:b_k=1,\ e_{2^k}\le\varepsilon\}$。则
$$
 \lim_{\varepsilon\downarrow0}\limsup_{n\to\infty}
      \sup_{a\ge0}\frac{|S_\varepsilon\cap[a,a+n)|}{n}=0.          \tag{3}
$$
确实，对固定块长 $N$ 有 $\varepsilon_N>0$ 及 $A_N$，使每个从 $a\ge A_N$ 起始的 $N$ 格块中 $S_{\varepsilon_N}$ 的点数至多为 $M_U$。否则选 $\varepsilon\downarrow0$ 且起点趋无穷的反例块，以块中第一个此种低损失异常宽度作中心。其后最多 $N-1$ 个相对下标里连同中心共有超过 $M_U$ 个场律异常，违反 (1)。将长区间划成 $N$ 格块，忽略有限前缀和末块，得到 (3) 的内层上极限至多 $M_U/N$ 对所有 $\varepsilon\le\varepsilon_N$ 成立。

若单层损失在某个正上密度的宽度集合中趋零，则其中的场律对任意固定观测精度趋于 $\Gamma$ 的例外集有零上 Banach 密度。若进一步有全尺度严格幂上盖，前文已给固定单层损失在原二幂前缀的正比例宽度上有正下界；(3) 单独来自谱预算，允许检验任意平移的长宽度段。每个孤立低损失宽度本身的场律仍可能位于 (1) 的例外中。
