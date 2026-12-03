# 由半方差温宽限制齐次两点的过去与未来

取三维最近邻单位耦合、精确临界、零场的无限体积自由态。写 $u_R=\sum_{Q_R}G_c$、$B_R=\sum_{Q_R}G_c^2$、$J_R=u_R^2/R^3$，$q(s)=G_c(\lfloor s\rfloor e_1)$，$c=\beta_c$。固定非负光滑紧支磁窗 $f$，在一个小立方上等于一。$V_{\beta,R}$ 是该窗在原齐次模型中的方差，$d_R=-\kappa_{4,c}(M(f_R))/V_{c,R}^2$。唯一的 $\beta_-(R)$ 使 $V_{\beta_-,R}=V_{c,R}/2$，置 $T_R=(1-\beta_-/c)u_R$。以下把同一温宽的上界和下界放在同一较小半径计算，再将热量消去。

## 同一半径上的两侧估计

令 $R_j=2^j$，$h_j$ 为边长 $R_j$ 的立方平均自旋的方差，$x_j=3j/2+\log_2 h_j$，故 $\log_2 J_{R_j}=2x_j+O(1)$。称 $j$ 具有斜率 $\delta$ 的严格平方历史，若 $0<\delta<1/2$ 且 $x_i\le x_j-\delta(j-i)+C_0$ 对 $0\le i\le j$ 成立，整次使用同一个 $C_0$。定义

$$
 p_0=3/2-\delta,\qquad \nu_\delta=1/p_0,\qquad
 a_\delta=2\delta\nu_\delta=\frac{4\delta}{3-2\delta}.
$$

在这种真实半径 $R=R_j$，$d=d_R$ 足够小时，取 $r=1+\lceil R d^{\nu_\delta}\rceil$，有

$$
 \frac{c_1J_R}{d B_{C r}\log(2+T_R)}\le T_R\le C B_{C r}.
 \tag{1}
$$

第一项和第二项的温度都由 $f$ 的实际半方差定义。严格历史及 MMS 给出对 $1\le s\le R$ 的

$$
 q(s)\le C\frac{u_R}{R^3}(R/s)^{p_0},\qquad
 B_s\le C J_R(s/R)^{2\delta},\qquad B_R\asymp J_R .
$$

第二式按二幂壳求和，最后的下比较来自 Cauchy–Schwarz。故移动泡图定理可取 $\gamma=2\delta$，其半径指数 $2/(3-\gamma)$ 恰等于 $\nu_\delta$。这证明 (1) 右侧。[首轮真空与热宽上盖，式 (1)、(5b)](vacuum-return-scale.md)

对左侧，用原临界有源电流的相遇估计。它允许比较半径 $s$ 在抽完候选点后再选，并给固定宽磁窗 $\psi$ 的归一四点下盖

$$
 d_{\psi,R}\ge c_2\min\!\left(1,
 \frac{J_R}{T_R B_{Cs}\log(2+T_R)+u_Rq(s)}\right).
$$

这里的 $T_R$ 仍由原窗 $f$ 给定。$\psi$ 的支撑可由有限个 $f$ 的正平台平移覆盖。负四阶核在非负测试上逐项非负，四槽 Hölder 将每个不同平移的混合项上盖于单个平移的齐次四点。两窗方差都与 $R^3u_R$ 可比，故 $d_{\psi,R}\le C d$。[原磁腿的近势与远端费用，式 (10)](../../critical-3d-ising-free-tangent/work/two-line-compulsory-contact.md) · [四槽与单面估计](../../critical-3d-ising-free-tangent/work/surface-encounter-growth.md#将热标记的实际命中交给单张格层)

取 $s=\lceil K R d^{\nu_\delta}\rceil$，其中 $K$ 固定且足够大。则 $d\,u_R q(s)\le C K^{-p_0}J_R$，可从相遇下界中吸收入左端。$d$ 足够小时 $s\le R$，于是两项估计使用的泡图至多相差一个固定倍率，得到 (1)。若 $p_*=\liminf_r[-\log q(r)]/\log r\ge6/5$，单位易感率热窗的刚性给 $T_R\to\infty$，故在 (1) 上 $R d^{\nu_\delta}\to\infty$，舍去取整无尺度损失。[真实半方差温宽发散，式 (2)](../../critical-3d-ising-free-tangent/work/thermal-window-rigidity.md)

直接后果为

$$
 d\,B_{Cr}^2\log(2+B_{Cr})\gtrsim J_R,\qquad
 d^{1+2a_\delta}J_R\log(2+J_R)\gtrsim_\delta1,\qquad
 T_R\log(2+T_R)\gtrsim_\delta d^{-(1+a_\delta)} .
 \tag{2}
$$

第一式保留真正移动半径。后两式用 $B_{Cr}\lesssim_\delta J_R d^{a_\delta}$。与单用首轮回传给出的 $1+a_\delta$ 次方相比，第二式支付了两个 $a_\delta$。这两次节省来自不同的物理量，分别是半方差温宽和同温长磁路上标记的近处磁势。

## 只读临界两点的三尺度检验

设全部方差归一磁化场切向均为高斯。令 $[a,b]$ 遍历一列实际二幂时标窗，$a\to\infty$，$L=b-a\to\infty$，窗中每个时标都有同一 $\delta,C_0$ 的严格平方历史。旧四磁源体积界在这样的窗给

$$
 \limsup\frac{2(x_b-x_a)-(\log_2 d_{2^b}-\log_2 d_{2^a})}{L}\le0 .
$$

这是由真实原四点接回两点的下游输入，沿用原稿的独立复核状态。正窗与立方指标的归一四点相差固定因子，上段的平移覆盖可向两个方向使用。[严格历史窗的端点式 (5)](susceptibility-record.md#同一前缀中的切向) · [原四磁源体积论证](../../critical-3d-ising-lorentzian/work/strict-record-volume-bound.md)

固定 $\eta>0$，写 $A=2(x_b-x_a)-\eta L$，考虑 $A\ge c_0 L$ 的窗。因 $d_{2^b}\le2$，有 $d_{2^a}\le C2^{-A}$。在 (1)–(2) 的左端选这个**同一** $a$，取 $v=\lceil C(1+2^{a-\nu_\delta A})\rceil$，则

$$
 B_v^2\log(2+B_v)\gtrsim_\delta J_{2^a}2^A,\qquad
 (1+2a_\delta)A\le 2x_a+O_{\delta,C_0}\!\left(1+\log(2+\log(2+J_{2^a}))\right).
 \tag{3}
$$

第一式的左侧只读较早半径 $v$ 的齐次临界两点，右侧只读起点和终点的磁方差。第二式由 (2) 直接取对数。因而一条这样的真窗子列只要在 (3) 任一式有超出常数或所列对数误差的违例，就有非高斯子列。各窗可远离前缀起点，窗外允许任意长的弱增长区间。

例如在 $\delta=1/16$ 的上述真实窗，若

$$
     x_a/a\longrightarrow1/10,\qquad
     (b-a)/a\longrightarrow7/40,\qquad
     (x_b-x_a)/(b-a)\longrightarrow1/2 ,
$$

则 (3) 不相容于全高斯。此处 $a_\delta=2/23$，送 $\eta\downarrow0$ 后，(3) 第二式除以 $a$ 要求 $189/920\le1/5$。只付一次 $a_\delta$ 在同一窗只给 $175/920\le1/5$。严格差额允许三份斜率在固定小邻域内变化。若右端 $b$ 还达到全尺度的最慢指数，$\lim x_b/b=15/94$ 对应 $p_*=63/47>4/3$。这里给出的是对原两点历程的排除条件。尚未证明实际三维模型出现这些窗。

## 全高斯迫出的长回返及其温宽

设 $6/5\le p_*<3/2$，$\alpha=3/2-p_*=\limsup x_j/j$，固定 $0<\delta<\alpha$。沿达到 $\alpha$ 的同一列完整前缀，取 $x_j-\delta j$ 的前缀最大时标为记录。全高斯时，旧记录计数迫出相邻真记录 $t<s$，$L=s-t\to\infty$，且

$$
 x_s-x_t=\delta L+O(1),\qquad
 \log_2(d_{2^t}/d_{2^s})\ge(\kappa_\delta-o(1))L,\qquad
 \kappa_\delta=\frac{\alpha-\delta}{1/2-\alpha}.
$$

只有两端的严格历史在此处自动成立。把 (1)–(2) 用在右端 $R_s=2^s$，及 $d_{2^t}\le2$，得到**同一实际半方差温度**的两侧速率

$$
\begin{split}
 \frac1L\log_2\frac{B_{2^s}}{T_{2^s}}&\ge a_\delta\kappa_\delta-o(1),\\
 \frac1L\log_2 T_{2^s}&\ge(1+a_\delta)\kappa_\delta-o(1),\\
 \frac1L\log_2\frac{T_{2^s}}{J_{2^s}^{1/4}}
      &\ge\kappa_\delta/4-o(1).
\end{split}\tag{4}
$$

第二行反演 $T\log(2+T)\gtrsim2^{(1+a_\delta)(\kappa_\delta-o(1))L}$，只在所给指数上损 $O(\log(2+L))$。第三行用一般的半方差估计 $d_R\gtrsim J_R/T_R^4$。在 $p_*=6/5$ 取 $\delta=3/20$，前两行分别至少是 $1/6-o(1)$ 和 $11/12-o(1)$。因此若某一达到前缀的全部充分长回返都使实际温宽增长较慢，或使温宽相对泡图只慢速下降，达不到 (4) 中相应的一个固定严格余量，便能排除全高斯。甚至可比较上次记录时已有的泡图。在这一端点，两端 $B\asymp J$ 给 $\log_2(B_{2^s}/B_{2^t})=2\delta L+O_\delta(1)$，所以 (4) 第一行强制同列的 $\log_2(T_{2^s}/B_{2^t})/L\le 16\delta^2/(3-2\delta)+o(1)$。[原长回返 (5a)–(5b)](../../critical-3d-ising-lorentzian/work/strict-record-gap-drift.md#使其余严格指数也闭合的一项真尺度输入) · [窄热带的四点下盖 (13)](current-encounter.md#从普通-fk-割键到四磁源首次命中)

仅用临界两点也可限制这些回返的年龄。由 (2) 及 $\log_2 J_{2^s}=2x_s+O(1)$，当 $L/t$ 下有正常数时有

$$
\left[\frac{1+2a_\delta}{2}\kappa_\delta-\delta-o(1)\right]L
       \le (\alpha+o(1))t .
\tag{5}
$$

这里 $x_t\le(\alpha+o(1))t$，$\log(2+x_s)=o(L)$，后式因 $L/t$ 下有界且 $x_s=O(s)$。当 $L/t\to0$ 结论中的相对年龄限制自动满足。于是若对某 $\epsilon>0$、某列达到前缀和全部足够小的固定 $\delta$，其中每个充分长回返均满足 $L/t\ge 2(p_*-1)+\epsilon$，就有非高斯子列。实际只需一个使 (5) 系数严格足够的 $\delta$，因为 $\alpha/[\kappa_\delta(1+2a_\delta)/2-\delta]\to1-2\alpha=2(p_*-1)$。这个检验只读齐次两点选出的回返，不需要每步的易感率倍率都严格增长。

作为量词检验，可在二进时标轮流取 $\Delta x=0$ 的平台及 $\Delta x=1/2$ 的增长段。从第 $k$ 个周期起点 $J^{(k)}$ 起，平台长度取 $H_k=\lfloor\lambda J^{(k)}\rfloor$，增长段长度取 $\lfloor 2\alpha H_k/(1-2\alpha)\rfloor$。则周期末端 $x_j/j\to\alpha$，中间均不超过 $\alpha+o(1)$。任一固定倍率都会遇到任意长的边际平台。在足够小的 $\delta$ 下，唯一类型的长回返由整个平台加随后恢复原记录线的时间组成，$L/t\to\lambda/(1-2\delta)$。若 $\lambda>1-2\alpha$，(5) 排除原模型采用这一类历程。向 $x_j$ 添一个统一有界的误差仍只改变长回返两端 $O_\delta(1)$ 步。旧稿的正 Yukawa 混合可给 $h_j^0=2^{x_j-3j/2}$ 常数倍的真实协方差积分，因为该比较序列的磁斜率介于 $1$ 与 $3/2$。这里的标量对照不指定近邻 Ising 的临界律。[正质量核的格块实现](../../critical-3d-ising-lorentzian/work/strict-record-gap-drift.md#短树表示何时不能决定更高的最慢指数)

## 库仑窗口中过去一段与剩余一段的费用

在 $p_*=6/5$、全高斯的分支，取达到 $x_N/N\to3/10$ 的共同前缀，截到最后一个 $\delta$ 记录。按相邻记录间距是否超过 $m$ 取走长回返，留下若干串 $I=[a,b)$。在串中写 $\ell=j-a$、$r'=b-j$。这里的 $r'$ 以二幂步数计。给定 $0<\eta<1/10$，在占全前缀至少 $3/5-o_\delta(1)$ 的时刻，同时满足

$$
 -\log_2 d_{2^j}\ge(1-\eta)r'-O(1),\qquad
 x_j-x_i\ge(1/2-\eta)(j-i)\quad(a\le i\le j).
 \tag{6}
$$

比例的顺序为先 $N\to\infty$，再 $m\to\infty$，最后 $\delta\downarrow0$，$\eta$ 固定。这些时刻同时可要求任意固定宽度的协方差倍率窗接近归一库仑核。第一式来自原短段串的四点预算。具体地，设 $z_j=2x_j-\log_2d_{2^j}$，$e_j=1/2-(x_{j+1}-x_j)$，则 $r'+\log_2 d_{2^j}\le 2\sum_{[j,b)}[e_i]_++[z_b-z_j]_++O(1)$。在每个串从最早违反第一式的位置选一个后缀。对这批不交后缀，$\sum[z_b-z_j]_+=o(N)$，来自固定宽度未来平均、再用有正记录频率的遍历分量上平均 $\Delta z\le0$。整个短段串的 $\sum[e_i]_+/N$ 在上述顺序趋零。再对每串的 $[e_i]_+$ 作向后一侧的离散极大估计，某段后向平均大于 $\eta$ 的时刻比例至多 $C\sum[e_i]_+/(\eta N)$，得到第二式。距任一串端不足固定 $k$ 的时刻至多 $O(kN/m+k)$。这些步骤均在同一前缀完成。[短段串的原预算，式 (6)–(8)](arm-scale-return.md#到下一次长回返的窗口占比) · [同一列的库仑等号](covariance-spectrum.md)

在 (6) 中定义 $g=(1-2\eta)\min\{\ell,(1-\eta)r'/(1+\eta)\}$。则还必须有

$$
\begin{split}
 \log_2(B_{2^j}/T_{2^j})&\ge g-O_{\delta,\eta}(1),\\
 \log_2 T_{2^j}&\ge(1-\eta)r'+g-O_{\delta,\eta}(1+\log(2+r')),\\
 \log_2 B_{2^j}&\ge(1-\eta)r'+2g-O_{\delta,\eta}(1+\log(2+r')).
\end{split}\tag{7}
$$

为证，把 (1) 的比较半径限制在这段真实的库仑增长中，取 $w=\max\{2^a,2^j d_{2^j}^{1/(1+\eta)}\}$。起点 $a$ 自己是 $\delta$ 记录，$B_{2^a}\le C_\delta J_{2^a}$。在 $a\le i\le j$，(6) 给 $u_{2^i}/u_{2^j}\le C2^{-(2-\eta)(j-i)}$、$q(2^i)\le C h_j2^{(1+\eta)(j-i)}$。自 $a$ 向上加各壳得 $B_{2^i}\le C_\delta J_{2^j}2^{-(1-2\eta)(j-i)}$。故在原相遇式中取 $s=\lceil K w\rceil$，照样可吸收 $u_Rq(s)$。只用距两串端趋于无穷的时刻即足，确保 $Kw<R$。

热宽上盖也可从不小于 $w$ 的第一个二幂起步。在[原同胞误差 (5b)](vacuum-return-scale.md#由平方泡的真实增量选取比较盒)中，代入上述 $u_s/u_R$ 上盖及 $q_s\le2$（此处 $q_s$ 是原文的同胞 Binder 量），剩余待比量是 $C d^{2/3}(R/s)^{(2+2\eta)/3}/\lambda_{\beta,s}$。在首个足够大的 $\lambda_{\beta,s}$ 以前，各步的相对泡增量至多为分子乘常数。自 $w$ 求几何级数仅付固定总额。若一直未合格，原宏观热桥下盖仍有效。由同一个 $\beta_-$ 到 $c$ 的热微分积分，得 $T_R\le C B_{Cw}$。这只在所列的局部历史使用约一的一次方半径指数，保留更早的真实泡图。

现在 $B_{Cw}\lesssim_{\delta,\eta}J_{2^j}\,2^{-g}$，而 $B_{2^j}\asymp_{\delta,\eta}J_{2^j}$。上式与相遇下界给 $T_{2^j}\log(2+T_{2^j})\gtrsim 2^{(1-\eta)r'+g}$，即证 (7)。在所有短串的右半段 $\ell\ge r'$。它们合计占全前缀 $3/10-o_\delta(1)$，可同时去掉 (6) 的例外和固定长度的两端。故在这部分原起点，(7) 要求过去的 $\log_2 B_{2^j}$ 至少支付 $(3-O(\eta))r'$ 减所列对数项。若在同一批右半段的固定正前缀占比上能从齐次两点读到严格的每步节省，即可排除这一端点。

## 齐次亚临界易感率的数值后果

以 $\chi(\beta)$ 记原无限格的总易感率，取 $w=c_f u_R$，$c_f>0$ 固定且足够小。由 $\|f_R\|_2^2\chi(\beta)\ge V_{\beta,R}$ 及 $V_{c,R}\asymp R^3u_R$，真实温度 $\beta(w)$ 满足 $\chi(\beta(w))=w$、$\beta(w)\le\beta_-(R)$。记 $\epsilon(w)=1-\beta(w)/c$，于是 $u_R\epsilon(w)\ge T_R$。由 $d_R\gtrsim J_R/T_R^4$ 得

$$
 d_R\gtrsim_f\frac{1}{R^3u_R^2\epsilon(c_f u_R)^4},\qquad
 \Gamma^+:=\limsup_{\beta\uparrow c}
      \frac{\log\chi(\beta)}{\log[1/(1-\beta/c)]}
       \ \ge\ \frac{4(3-p_*)}{9-2p_*}.
 \tag{8}
$$

第二式仅用 $d_R\le2$，在 $u_R=R^{3-p_*+o(1)}$ 的同一列上取极限，不需要全高斯。若实际齐次温律在临界左侧满足 $\chi(\beta)\le C(1-\beta/c)^{-\Gamma}$，$1\le\Gamma<2$，则全高斯还强制

$$
                      \frac{u_R^{\,4/\Gamma-2}}{R^3}\to0 .
 \tag{9}
$$

特别 $\Gamma=12/11$ 时，$\limsup_R u_R/R^{9/5}>0$ 就有非高斯子列。它允许其它半径具有不同幂次，也区分同一指数上的振幅。真实三维 $\Gamma^+$ 是否具有这一大小仍开放。[半方差与小于半方差的两个原温度](../../critical-3d-ising-free-tangent/work/two-line-compulsory-contact.md) · [原相遇给半方差的四点下界 (13)](current-encounter.md#从普通-fk-割键到四磁源首次命中)

在 (3) 的窗上，$R=2^a$、$w=c_f u_R$。保留同一 $A$ 并把 (2) 第三式及 $T_R^4\gtrsim J_R/d_R$ 一起代回，可进一步读出

$$
 \log_2\frac1{\epsilon(w)}
 \ \le\ \min\left\{\frac{2\log_2 u_R+3a-A}{4},\
       \log_2 u_R-(1+a_\delta)A+O_\delta(\log(2+A))\right\}+O_f(1).
 \tag{10}
$$

第二项使用 $T\log(2+T)\gtrsim2^{(1+a_\delta)A}$ 的单调反演。给定时标窗后，(10) 排除一整段实际亚临界易感率过慢的历程，温度由可观测的 $w$ 唯一确定。例如在 $\delta=1/10$ 的严格窗中取 $x_a/a\to1/4$、$L/a\to1/5$、$(x_b-x_a)/L\to1/2$。末端若达到最慢临界指数，则 $x_b/b\to7/24$、$p_*=29/24$。送 $\eta\downarrow0$ 后，(10) 第二项强制 $\Gamma^+\ge (7/4)/(7/4-8/35)=245/213$，整段严格低于这一常数的 $\Gamma^+$ 与该组全高斯历程不相容。只用 (8) 的临界总指数下界为 $86/79$。这组数值也满足 (3) 第二式及该窗原有的磁路四点幂下盖，不是上节已排除的那组斜率。

## 一次大窗减半同时作用于较小尺度

取 $f$ 的支撑 $\ell^\infty$ 直径小于一。若某个 $s\le c_0R$ 满足 $u_s\ge3u_R/4$，$c_0$ 依 $f$ 取足够小，原来的 $\beta_-(R)$ 在这个 $s$ 处满足

$$
 c_1 u_s\le \sum_{Q_s}G_{\beta_-(R)}\le(1-c_1)u_s,\qquad
 c_2\frac{u_R}{u_s}\left(\frac{J_s}{d_s}\right)^{1/4}
 \le T_R\le C\frac{u_R}{u_s}\,B_{C(1+s d_s^{\nu_s})}.
 \tag{11}
$$

$\nu_s=1/3$ 在任何半径可用。若 $s$ 具有相应严格历史，则可取 $\nu_s=\nu_\delta$。为证，设 $a_R(z)=R^{-3}\sum_x f_R(x)f_R(x+z)$，其最大值是 $a_R(0)>0$，在 $Q_s$ 上至少 $(1-\kappa)a_R(0)$，预先取 $0<\kappa<1/10$。$V_{c,R}\le R^3a_R(0)u_R$，减半后 $Q_s$ 的行和至多 $u_R/[2(1-\kappa)]$。另一方面，$V_{\beta_-,R}/[R^3a_R(0)]\ge(1-\kappa)u_s/2$，而 $Q_s$ 外的贡献至多 $u_R-u_s\le u_s/3$。这证明第一对不等式。

取一枚固定形状的小窗，在 $Q_{2s}$ 上为正平台。第一对不等式使它在同一 $\beta_-(R)$ 保留且损失固定比例的自身临界方差。损失由 $Q_s$ 内的正二点差直接积分，保留量由同一 $Q_s$ 的余下磁质量支付。小窗 $d_s$ 用前述固定形状比较。原窄热带证明只需损失固定比例，在该固定温段积分同一四点热导数上界即给左界。原移动泡图证明只需整段保留固定比例，在同一温段积分小窗的对数方差导数下界，其总变化至多固定常数，给右界。两个积分共用大窗的实际半方差温度。[固定比例热损失的导数论证](current-encounter.md#从普通-fk-割键到四磁源首次命中) · [同温比较盒和整段热宽](vacuum-return-scale.md#由平方泡的真实增量选取比较盒)

令 $s_R=\min\{s\le R:u_s\ge 3u_R/4\}$，全高斯时由 (11) 及 $s_R>c_0R$ 时的大窗自身下界，有全尺度限制

$$
             \frac{T_R}{J_R^{1/4}(R/s_R)^{3/4}}\longrightarrow\infty .
 \tag{12}
$$

$s_R\to\infty$ 因 $u_R\to\infty$。若 $s_R$ 还是严格平方记录，(11) 将小尺度的 $T/B$ 节省带到这个大窗，哪怕大窗已经离开严格记录。在 $p_*=3/2$ 端点，正斜率且无限延续的记录不再由 $\alpha>0$ 提供，(4)–(7) 的占比也随之失去前提。(8)、(9)、(11)、(12) 仍有各自列明的全尺度或质量半径含义。

以上没有排除区间 $[6/5,3/2]$ 的每一种齐次历程。例如旧正核对照可取每个边际或快速增长段的长度都是 $o(j)$，同时 $x_j=\alpha j+o(j)$、$\log_2d_{2^j}=o(j)$。此时 $B_{2^{j+o(j)}}=2^{2\alpha j+o(j)}$。给标量温宽 $T_{2^j}=2^{\alpha j}$ 已落在 (1) 的两端之间，并能支付这些次线性段的 (4) 或 (7) 费用。这只检验估计的强度。它未构造实际 Ising 半方差温度，也未给出原模型的临界指数。
