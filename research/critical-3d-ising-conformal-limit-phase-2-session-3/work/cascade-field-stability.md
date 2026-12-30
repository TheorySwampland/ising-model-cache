# 实际电流删除历史的四阶总预算与自适应磁场稳定性

日期：2026-10-29。第七批，起点
`main@9d328408537c028a3687382f527a8eb20de97dbd`。
完整重读本单元入口。本文是作者推导；原始非高斯共形联合命题未解。

## 1. 新结果及其意义

第六批 [CD](current-deletion-flow.md) 已建立真正逐次电流删域的
集体屏蔽：增长数量的当前分量可以在直接源损失趋零时压低自由余域
方差。本稿继续研究同一个过程，没有把这些当前分量改称独立原分量。

本批发现，Phase 1 的正六腿恒等式 GG22 可以沿**整个删除历史**
望远镜求和。因此原四阶亏损本身支付全历史的二次跳跃预算，
不必只用最近 Lee–Yang 零点逐步估计：

$$
 E_0\sum_j(v_j-v_{j+1})^2\le\frac23K_H,\qquad
 E_0\sup_n\left|(v_0-v_n)
          -\sum_{j<n}\frac{K(D_j)}{2v_j}\right|^2
 \le\frac83K_H.
 \tag{CF1}
$$

这里 $K_H=-\kappa_{4,H}(X_H)$。这把 CD17–CD18 的
$O(\sqrt{K_H})$ 上界提高到 $O(K_H)$；旧界仍然成立。

更进一步，在每一步、抽取当前分量**之前**，可以根据已见的删除
历史选择任意磁场幅度 $t_j\in[0,T]$，然后使用当前真实余图上
该磁场的两腿 Palm 分量法则。令 $\mathbf P_0$ 为零场删除历史律，
$\mathbf P_\pi$ 为这一自适应场策略的历史律。只要
$T^2b<1$，其中 $b$ 是原最近零点参数的任意上界，就有

$$
 \boxed{\quad
 D(\mathbf P_0\Vert\mathbf P_\pi)
 \le\frac12\left[
 T^2\sqrt{\frac{2K_H}{3}}+
 \frac{K_HT^4}{12(1-bT^2)}
 \right]^2.
 \quad}
 \tag{CF2}
$$

这是从开始直到源灭绝的**完整分量删除序列**的相对熵，不含删除
次数、源支撑大小或外盒体积因子。由 Pinsker，

$$
 \|\mathbf P_0-\mathbf P_\pi\|_{\rm TV}
 \le\frac12\left[
 T^2\sqrt{\frac{2K_H}{3}}+
 \frac{K_HT^4}{12(1-bT^2)}
 \right].
 \tag{CF3}
$$

取 $b=\sqrt{K_H/12}$，在亏损消失分支，这支付
$T=o(K_H^{-1/4})$ 的增长磁场窗口。这里的历史记录由逐次保留的
完整分量、余域及同一策略选出的场构成。每步未保留的外部电流和
ghost 记录已经按真实法则求和；本稿不比较包含那些外部记录的
两个完整微观电流实验。

CF2 不是 Binder 正下界。它提供对实际磁场引导的整条删除历史的
控制，也说明在这个窗口内，磁场引导本身不能把零场所需的发散
分量数压缩到 $o(B_R^{-1})$。

## 2. 有限图与两种实际删除核

固定有限自由、零场、二体铁磁图 $H$，非负源 $w$，令每个诱导
自由余域 $D$ 保留原内部耦合及原源限制：

$$
 X_D=\sum_{i\in D}w_i\sigma_i,\quad
 F_D(t)=\log\mu_De^{tX_D},\quad
 v(D)=F_D''(0),\quad K(D)=-F_D^{(4)}(0).
 \tag{CF4}
$$

设 $v(H)>0$。当 $v(D)>0$，零场核 $Q_{D,0}$ 按
$w_aw_bG_D(a,b)/v(D)$ 抽有序源对，再抽独立 sourced-plus-vacuum
两条原电流，保留 $a$ 的完整并图分量 $C$。重复源仍保留标记
顶点。下一状态是实际自由诱导图 $D\setminus C$。

Phase 1 GG7–GG11 给同一图上的精确有限场核

$$
 \frac{dQ_{D,t}}{dQ_{D,0}}(C)
 =\frac{v(D)}{F_D''(t)}
       e^{-2[F_D(t)-F_{D\setminus C}(t)]}.
 \tag{CF5}
$$

其归一化就是已有的

$$
 F_D''(t)=v(D)E_{Q_{D,0}}
      e^{-2[F_D(t)-F_{D\setminus C}(t)]}.
 \tag{CF6}
$$

对于 $t>0$，$Q_{D,t}$ 有明确的原模型含义：在实际双无源
ghost 电流实验中，ghost 边耦合为 $tw_i$，以恰有两条 ghost
腿的完整内部分量数作 size bias，然后在这些两腿分量中均匀
选择一个。它不是仅条件于“两腿分量至少一个”后均匀抽取的
法则。$t=0$ 按 CF5 的连续延拓定义，恢复 $Q_{D,0}$。

每一步均在**当前**实际余图重新进行这个 Palm 实验。不同步骤
的分量不是同一份 ghost 电流记录中的分量，也不是原全图的独立
样本。

各 $Q_{D,t}$ 与 $Q_{D,0}$ 有相同支持。每个非墓地步骤删去至少
一个正源顶点，所以至多 $m=|\{i:w_i>0\}|$ 步后源灭绝。
之后补固定墓地步骤，令 $v,K,F,\delta$ 均为零；所有出现的商只
在 $v>0$ 时使用。此约定同时适用于所有场策略。

## 3. 正六腿活动量沿整个历史的总账

首先只在 $\mathbf P_0$ 下运行删除链。写

$$
 D_0=H,\quad D_{j+1}=D_j\setminus C_j,\quad
 v_j=v(D_j),\quad K_j=K(D_j),\quad
 \delta_j=v_j-v_{j+1}\ge0.
 \tag{CF7}
$$

继承的 CD6 / GG15 给

$$
 E_0(\delta_j\mid\mathcal F_j)=\mu_j=\frac{K_j}{2v_j}.
 \tag{CF8}
$$

令 $\mathcal A_3(D)\ge0$ 为 GG5 定义的当前图完整六 ghost 腿
活动量：包含两种 current color、全部内部整数计数、ghost
factorial 和真实外部零场分区函数平方；它不是某个未归一化
连通概率的替代记号。GG22 的第二条精确恒等式在当前图上是

$$
 K_j-E_0(K_{j+1}\mid\mathcal F_j)
 =\frac32E_0(\delta_j^2\mid\mathcal F_j)
       +\frac{45}{4v_j}\mathcal A_3(D_j).
 \tag{CF9}
$$

所有项非负。终止时 $K_m=0$，故对 CF9 求和、取期望得到新的
完整历史恒等式

$$
 \boxed{\quad
 K_H=\frac32 E_0\sum_{j<m}\delta_j^2
       +\frac{45}{4}E_0\sum_{\substack{j<m\\v_j>0}}
                      \frac{\mathcal A_3(D_j)}{v_j}.
 \quad}
 \tag{CF10}
$$

因此

$$
 E_0\sum_j\delta_j^2\le\frac23K_H,\qquad
 E_0\sum_{j:v_j>0}\frac{\mathcal A_3(D_j)}{v_j}
       \le\frac4{45}K_H.
 \tag{CF11}
$$

这是沿真实适应历史求和，未对分量重新独立化，也未加入接受权重。
单步恒等式完全归属 GG22；本稿的新用法是把其四阶下降直接作为
整条历史的可支付资源。仅使用 CD15 的最近零点相对矩界会丢失
这个更强的望远镜预算。

令

$$
 Z_n=(v_0-v_n)-\sum_{j<n}\mu_j
     =\sum_{j<n}(\delta_j-\mu_j).
 \tag{CF12}
$$

它是平方可积鞅。鞅差正交、条件方差不超过条件二阶矩及 Doob
不等式给

$$
 E_0 Z_m^2\le\frac23K_H,\qquad
 E_0\sup_{n\le m}|Z_n|^2\le\frac83K_H.
 \tag{CF13}
$$

同时直接有

$$
 E_0\max_j\delta_j^2\le\frac23K_H,\qquad
 P_0(\max_j\delta_j\ge u)\le\frac{2K_H}{3u^2}.
 \tag{CF14}
$$

于是 $B_R\to0$ 时整条历史的最大跳跃为
$O_{\mathbb P}(\sqrt{B_R})$；不需要 CD20 的对数放大。这个估计
只涉及方差损失，不是分量大小或直径的上界。

更完整地，

$$
 K_n+\frac32\sum_{j<n}\delta_j^2
     +\frac{45}{4}\sum_{\substack{j<n\\v_j>0}}
                          \frac{\mathcal A_3(D_j)}{v_j}
 \tag{CF15}
$$

是非负鞅，初值为 $K_H$。因此上述全历史预算也允许任意停止。
这里的非负性不需要先假设 $K_j$ 逐路径单调；后一性质在下一节
处理所有高阶解析余项时才由 CJN 输入。

## 4. 所有删域共用的可求和 Taylor 余项

采用 CD9–CD12 已明确读取的一手 Camia–Jiang–Newman 零场
Ursell 耦合单调性，定义

$$
 U_r(D)=(-1)^{r-1}\kappa_{2r,D}(X_D)\ge0,\qquad
 U_r(D')\le U_r(D)\quad(D'\subset D).
 \tag{CF16}
$$

允许重复标记及原正权源；不扩展到正场累积量的同向符号。
有限正源 Lee–Yang 乘积给

$$
 e^{F_D(z)}=\prod_\ell(1+\lambda_\ell(D)z^2),\qquad
 \frac{U_r(D)}{(2r)!}=\frac1r\sum_\ell\lambda_\ell(D)^r.
 \tag{CF17}
$$

最近零点参数 $b_D=\sup_\ell\lambda_\ell(D)$ 满足
$b_D\le b_H\le\sqrt{K_H/12}$。这里只使用最近零点，不声称
全部零点同向移动。固定任意 $b\ge b_H$ 及 $T^2b<1$，所有
余域的对数在同一圆盘中使用从零延伸的分支。

对每个删除步定义真实非负压力作用量

$$
 a_j(t)=2[F_{D_j}(t)-F_{D_{j+1}}(t)]\ge0.
 \tag{CF18}
$$

非负性来自 GKS 和非负源。逐项 Taylor 展开给

$$
 |a_j(t)-t^2\delta_j|
 \le r_j(T):=
 2\sum_{r\ge2}
 \frac{[U_r(D_j)-U_r(D_{j+1})]T^{2r}}{(2r)!},
 \qquad 0\le t\le T.
 \tag{CF19}
$$

每个 $r_j(T)\ge0$，且沿每条完整路径望远镜求和：

$$
 \begin{split}
 \sum_jr_j(T)
 &=2\sum_{r\ge2}\frac{U_r(H)T^{2r}}{(2r)!}\\
 &\le
 \left(\sum_\ell\lambda_\ell(H)^2\right)
        \frac{T^4}{1-bT^2}
 =\frac{K_HT^4}{12(1-bT^2)}
 =:\mathcal R_H(T).
 \end{split}
 \tag{CF20}
$$

中间不等式只用了 $2/r\le1$、$\lambda_\ell\le b$。该余项预算
逐路径确定，既不随删除次数增长，也不要求当前余图仍临界。

CF19–CF20 没有假定
$F_D(t)-F_{D'}(t)\le t^2[v(D)-v(D')]/2$。
分别对两侧应用 GHS 不能推出这个相对不等式；零场所有累积量
的单调也不自动给差零谱正测度。本稿保留实际可求和的余项，
不使用这个尚未证明的更强比较。

## 5. 自适应有限场历史的相对熵

一个策略 $\pi$ 在每步根据已见的分量/余域历史及一个两侧共用的
独立随机种子选择 $t_j\in[0,T]$，然后抽 $Q_{D_j,t_j}$。
选择发生在当前分量抽取之前。可以在任意停止时刻以后取 $t_j=0$。
若使用随机种子，先把种子加入两侧历史，条件化后应用以下证明，
最后平均即可。这里不允许策略读取尚未抽取的分量。

对于给定当前状态及已选 $t_j$，CF5 写为

$$
 dQ_{D_j,t_j}
 =\frac{e^{-a_j(t_j)}}{E_{Q_{D_j,0}}e^{-a_j(t_j)}}
     dQ_{D_j,0}.
 \tag{CF21}
$$

若 $a\ge0$，则 $e^{-a}\le1-a+a^2/2$ 和 $\log x\le x-1$
给局部反向熵

$$
 \begin{split}
 D(Q_{D,0}\Vert Q_{D,t})
 &=E_0a+\log E_0e^{-a}\\
 &\le\frac12E_0a^2.
 \end{split}
 \tag{CF22}
$$

用有限 Markov 历史的熵链式法则，所有条件期望均在同一
$\mathbf P_0$ 历史下取：

$$
 D(\mathbf P_0\Vert\mathbf P_\pi)
 \le\frac12E_0\sum_j a_j(t_j)^2.
 \tag{CF23}
$$

对随机向量 $(a_j)_j$ 使用 $\ell^2$ 及 $L^2$ 三角不等式；
CF19、$t_j\le T$、CF20 与 CF11 给

$$
 \begin{split}
 \left(E_0\sum_j a_j(t_j)^2\right)^{1/2}
 &\le T^2\left(E_0\sum_j\delta_j^2\right)^{1/2}
       +\left(E_0\sum_jr_j(T)^2\right)^{1/2}\\
 &\le T^2\sqrt{\frac{2K_H}{3}}+\mathcal R_H(T).
 \end{split}
 \tag{CF24}
$$

这证明 CF2–CF3。策略可以看到全部已发生的空间几何；没有为
候选策略数或停止次数作 union bound。重要的是使用完整历史
律的链式相对熵，且每一步的平方代价由 CF10 统一支付。

若取 $b=\sqrt{K_H/12}$ 并写
$x=T^2\sqrt{K_H/12}<1$，结论特别简洁：

$$
 \|\mathbf P_0-\mathbf P_\pi\|_{\rm TV}
 \le\sqrt2\,x+\frac{x^2}{2(1-x)}.
 \tag{CF25}
$$

所有由完整历史测得的事件、事后选出的前缀及停止记录，都服从
同一 TV 上界；这只是数据处理，不把事后选择当成合法的预测
场策略。

### 固定场的精确历史似然

当所有 $t_j=t$ 时，压力项本身也望远镜消去。在任意前缀，

$$
 \frac{d\mathbf P_t^{[n]}}{d\mathbf P_0^{[n]}}
 =e^{-2[F_H(t)-F_{D_n}(t)]}
       \prod_{\substack{j<n\\v_j>0}}\frac{v_j}{F_{D_j}''(t)}.
 \tag{CF26}
$$

右侧是 $\mathbf P_0$ 下均值一的似然鞅。源灭绝时
$F_{D_m}=0$，从而

$$
 E_0\prod_{j:v_j>0}\frac{v_j}{F_{D_j}''(t)}
 =e^{2F_H(t)},\qquad
 D(\mathbf P_0\Vert\mathbf P_t)
 =2F_H(t)+E_0\sum_{j:v_j>0}
             \log\frac{F_{D_j}''(t)}{v_j}.
 \tag{CF27}
$$

这保留了每个真实余域的磁化响应分母。不能只留下压力的望远镜
因子而省略这些分母。自适应场时 CF26 的单一压力望远镜形式
一般消失，但 CF19–CF24 的总预算仍然成立。

### 连实际方差速率时钟也可比较

还可给零场链加入等待时间：在状态 $D$ 等待独立
$\operatorname{Exp}(v(D))$ 时间，再按 $Q_{D,0}$ 删除分量。
场策略在进入当前状态时选定 $t_j$，在该等待区间保持不变，
相应等待时间为 $\operatorname{Exp}(F_D''(t_j))$，再按
$Q_{D,t_j}$ 删除。这个连续时间过程在此明确构造；其速率是实际
源方差，不是 iid pin 的 $W_R$ 到达时钟。

设 $\phi=F_D''(t)/v(D)=E_0e^{-a}$。两个指数等待时间的相对熵为
$-\log\phi+\phi-1$。与 CF22 的确切局部熵相加，分母项消去：

$$
 D(\text{零场等待及分量}\Vert\text{场等待及分量})
 =E_0a+\phi-1
 =E_0(a+e^{-a}-1)\le\tfrac12E_0a^2.
 \tag{CF27a}
$$

因此 CF2–CF3 原常数同样控制**包括全部等待时间**的完整删除
历史。策略也可使用此前已见的等待时间；每个当前场在等待开始
前选定，证明仍使用同一熵链式法则和 CF24。

固定场 $t$ 下，记 $\tau_n$ 为第 $n$ 次删除时刻，实际路径似然为

$$
 \frac{d\widehat{\mathbf P}_t^{[n]}}
      {d\widehat{\mathbf P}_0^{[n]}}
 =\exp\left\{
 -2[F_H(t)-F_{D_n}(t)]
 +\int_0^{\tau_n}
       [v(D_s)-F_{D_s}''(t)]\,ds\right\}.
 \tag{CF27b}
$$

这里速率比与 CF5 中的 $v/F''$ 精确抵消。源灭绝时 $\tau=\tau_m$
有限，故还有有限图精确式

$$
 E_0\exp\left\{\int_0^\tau
       [v(D_s)-F_{D_s}''(t)]\,ds\right\}=e^{2F_H(t)}.
 \tag{CF27c}
$$

此式继承于两个正规化有限历史律的似然，不靠未经支付的无穷
停止鞅可积性。零场连续时间生成元给
$\mathcal L_0v=-K/2$，于是

$$
 \widehat Z_s=(v_0-v(D_{s\wedge\tau}))
       -\frac12\int_0^{s\wedge\tau}K(D_r)\,dr
 \tag{CF27d}
$$

是鞅。其总跳跃平方期望仍为 CF11 的量，所以
$E\sup_s|\widehat Z_s|^2\le8K_H/3$，并且

$$
 E_0\frac12\int_0^\tau K(D_s)\,ds=v_0,\qquad
 E_0\left(\frac12\int_0^\tau K(D_s)\,ds-v_0\right)^2
 \le\frac23K_H.
 \tag{CF27e}
$$

这把方差损失的实际等待时钟也支付了；没有把它等同于普通 pin
时钟或给出一步原分量的正量。

## 6. 原三维临界模型的全历史后果

恢复本单元固定非零非负紧支光滑源 $f$ 和原无限自由态方差
归一化，记

$$
 \mu X_R^2=1,\quad B_R=-\kappa_4(X_R),\quad
 W_R=\sum_iw_i,\quad c_i=\mu(X_R\sigma_i),\quad
 M_R=\max_{w_i>0}c_i,
 $$
 $$
 \eta_R=m_c(W_R\|w\|_\infty)\to0,\qquad
 N_R=\lceil W_R^2\eta_R\rceil.
 \tag{CF28}
$$

在每个有限自由外盒 $H$ 使用这些相同源系数，
$v_H\uparrow1$、$K_H\uparrow B_R$。为避免假设完整无限体积分量
有限，以下概率先在有限 $H$ 构造，再按固定 $R$ 耗尽外盒，
最后取 $R\to\infty$。

假设沿某个尺度族 $B_R\to0$，并允许

$$
 T_R^4B_R\longrightarrow0.
 \tag{CF29}
$$

CF25 统一于外盒及全部合法自适应策略，给

$$
 \sup_{\pi:\,0\le t_j\le T_R}
 \|\mathbf P_{0,H,R}-\mathbf P_{\pi,H,R}\|_{\rm TV}
 \le C T_R^2\sqrt{B_R}+O(T_R^4B_R)
 =:\varepsilon_R\longrightarrow0.
 \tag{CF30}
$$

TV 是各有限 $H$ 上两个完整有限历史律的距离；这里没有声称
它们已经有一个唯一的无限域历史极限。

### 6.1 集体屏蔽可传给真实的自适应场删除

CD29–CD31 在零场给，记
$q_n=\sum_{i\notin D_n}w_ic_i$，

$$
 P_0\{v(D_{N_R})\le\sqrt{\eta_R},\
             q_{N_R}\le\sqrt{\eta_R}\}
 \ge1-C_f\sqrt{\eta_R}
 \tag{CF31}
$$

（充分大的有限外盒后，再按有序极限理解）。所以任意策略 $\pi$
也满足同一个事件下界，误差只增加 $\varepsilon_R$。更具体地，
有序极限中

$$
 E_\pi v(D_{N_R})\le C_f\eta_R+\varepsilon_R,\quad
 E_\pi q_{N_R}\le C_f\eta_R+\varepsilon_R.
 \tag{CF32}
$$

原源移除总系数比例也满足相同类型的界。这证明非零场实际 Palm
删除也可产生源几乎完整而自由响应几乎消失的余域。

这个陈述可以同时检测所有 $0\le u\le T_R$ 的真实磁化方差。
正源 Lee–Yang 乘积逐零点给

$$
 F_H''(u)\ge v_H-\frac12K_Hu^2.
 \tag{CF33}
$$

确切地，对 $z\ge0$，
$(1-z)/(1+z)^2\ge1-3z$；将此用于每个
$\log(1+\lambda u^2)$ 的二阶导数即可。对原图上的限制源 $X_D$
亦可应用，且 $-\kappa_{4,H}(X_D)\le K_H$。因此在 CF31 的同一个
几何事件上，

$$
 \begin{split}
 \operatorname{Var}_{\mu_{H,uX_D}}X_D
 &\ge v_H-2q_{N_R}-\tfrac12K_Hu^2,\\
 \operatorname{Var}_{\mu_{D,uX_D}}X_D
 &\le v(D).
 \end{split}
 \tag{CF34}
$$

第二式是正场 GHS。由 CF29，
$B_RT_R^2\to0$；故在同一实际余域上，原全图的限制源磁化
方差一致趋于一，而自由余域中的方差一致趋零。磁场在两侧均为
同一限制源 $uX_D$，没有混用全源与删源实验。

同理，CD33 给同一并集的纯相互作用压力
$J_{H,D}(u)=\log\mu_H e^{uX_D}-\log\mu_D e^{uX_D}$：

$$
 \sup_{0<u\le T_R}
 \left|\frac{J_{H,D}(u)}{u^2}-\frac12\right|
 \le\frac{1-v_H}{2}+q_{N_R}+\frac{v(D)}2
                              +\frac{K_HT_R^2}{24}.
 \tag{CF35}
$$

所以该相对压力结论也统一于 CF29 的增长窗口。$u=0$ 可按
二阶导数连续解释。不要求绝对误差 $J(u)-u^2/2$ 在增长窗口
趋零；后者需要额外的 $T_R^2\eta_R$ 等误差支付。

### 6.2 小磁场引导不能自行压缩删除步数

令 $\tau_a=\inf\{n:v_n\le av_H\}$，固定 $0<a<1$。CD39 的
零场一阶必要尺度和 CF3 直接给

$$
 P_\pi(\tau_a\le n)
 \le\frac{nK_H}{2a(1-a)v_H^2}
           +\|\mathbf P_0-\mathbf P_\pi\|_{\rm TV}.
 \tag{CF36}
$$

于是若 $B_R\to0$、$n_RB_R\to0$ 且 CF29 成立，

$$
 \limsup_{H\uparrow\mathbb Z^3}
       P_{\pi,H,R}(\tau_a\le n_R)\longrightarrow0,
 \tag{CF37}
$$

统一于所述自适应磁场策略。因此，虽然这种引导保留 CD 的
增长步数集体屏蔽，它本身无法在 Gaussian 分支把固定比例的
方差损失提前到 $o(B_R^{-1})$ 个当前分量。这是对具体合法实验
的限制，不是对所有空间压缩方法的否定。

## 7. 新旧边界与接续方向

新增的资源是完整历史的四阶预算 CF10、$L^2$ 方差时钟 CF13、
任意预测场策略的熵/TV 比较 CF2–CF3，以及其实际临界屏蔽和
步数后果。单步 Palm 公式、单步正六腿分解、零场偶阶单调性
均按来源保留，不另作新颖性声称。

CF30 不把独立 iid pin 记录变成这个电流删除历史。它不改变
PC33 对已知 near-complete pin 时间的充分误差预算的边界，
也不证明某个 $O(W_R)$ iid pin 前缀已有固定正反馈。

在 $B_R\to0$ 分支，完整历史仍可能由许多小方差作用组成。
新增的强时钟控制和自适应磁场稳定性让这一情形更明确，却不与
目前的临界源保留或空间密度界矛盾。真正可突破的下一步仍是
原分量空间几何：证明有限数量原分量承担固定宏观相互作用，
或证明这种许多小作用的几何在三维原法则中不可能。

正 Binder 幅度、固定纯幂、全序列场律、全部 OS 条件及完整
Möbius 协变均未由本稿解决。

## 来源与读取范围

- 本单元 [current-deletion-flow.md](current-deletion-flow.md)，
  已发表提交
  [d544628b](https://github.com/TheorySwampland/ising-model-cache/commit/d544628bd040d602f735c20fbd9ace3ccf9d4d3a)：
  CD4–CD12 的真正自由余域过程、全阶单调与统一零点窗口，
  CD21–CD39 的直接源预算、集体屏蔽及必要步数。既有证明
  作为输入，不另作无新增证据的独立复核。
- Phase 1
  [ghost-critical-geometry.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/ghost-critical-geometry.md)，
  固定提交 `ad44e35149b82033b1705c47aabe30227b469c73`，
  blob `9e5ec48820dd6140f3dfc435b22e4e8b6488d24b`：
  上批完整读取，本批直接重读 GG7–GG25 的原实验、Palm 归一化、
  活动量定义和六阶证明。CF5、CF6、CF9 均明确继承于此。
- F. Camia, J. Jiang, C. M. Newman,
  [Monotonicity of Ursell functions in the Ising model,
  arXiv:2207.12247v2](https://arxiv.org/pdf/2207.12247v2)，
  Theorem 1、Theorem 2 的加权源段。沿用 CD 对一手定理已核对的
  零场二体铁磁及重复标记范围；没有把正场高阶符号当作输入。
- 本批完整读取 session-4
  [two-channel-deletion.md](https://github.com/TheorySwampland/ising-model-cache/blob/9d328408537c028a3687382f527a8eb20de97dbd/research/critical-3d-ising-conformal-limit-phase-2-session-4/work/two-channel-deletion.md)，
  blob `2c4a81c6ee3b3a10f53f30d75dfbf14cd0034ec9`。
  其两通道证书是另一条具体空间接口；本稿证明不依赖该证书，
  未把已知集体压力下界反向代成证书下界。

全部新增结果为解析推导；没有安排不改变判断的有限盒样例计算。
