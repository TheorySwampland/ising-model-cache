# 分离成功的临界磁流中仍有局部必经单位

取三维零场最近邻临界 Ising 无限自由态，写 $G=G_{\beta_c}$、$u_R=\sum_{Q_R}G$、$B_s=\sum_{Q_s}G^2$、$J_R=u_R^2/R^3$、$q(s)=G(\lfloor s\rfloor e_1)$。固定非负光滑体源 $0\le f\le1$，在一个小立方体上等于一且紧支撑，$f_R(x)=f(x/R)$。记 $V_\beta=\sum_{a,b}f_R(a)f_R(b)G_\beta(a,b)$，$V=V_{\beta_c}\asymp_f R^3u_R$。在每个充分大的 $R$ 取

$$
 V_{\beta_-}=V/2,\qquad \alpha=\beta_-/\beta_c,\quad
 \epsilon=1-\alpha,\quad T_R=\epsilon u_R .                         \tag{1}
$$

此温度存在，因 $V_0=O_f(R^3)$、$u_R\to\infty$，且原自由态二点从下连续。下文直接在精确临界抽取两条独立原磁流。端点按 $f_R(a)f_R(b)G(a,b)/V$ 取样，避免从平方距离偏置端点返回磁化测试时的附加费用。$\epsilon$ 是同一测试方差减半所需的实际温差。比较 $V_\beta\le C_f R^3\chi(\beta)$，在 $\chi(\beta)=c_fu_R$ 取足够小的 $c_f$，再用原磁化率的温差界，得 $T_R\le C_f B_R$。在未决慢幂区间，有限盒热微分的近根接通进一步给出 $T_R\to\infty$。[温差与磁化率，式 (4)、(6)](near-critical-length-amplitude.md) · [同一磁窗的减半温差，式 (2)](thermal-window-rigidity.md)

令 $p$ 为按以上四端取样、两份原有源电流在并图中四标记全相通的概率，换源给 $p=-\kappa_4(M(f_R))/(2V^2)$。以下一律先在有限自由图作换源，再在固定 $R$ 取自由耗尽。固定源的有限图方差减半温度亦可由从下连续、严格单调传至 (1)。奇端重合按模二消去，端点标记仍保留。

## 随机删域的温差

以 $\nu$ 记一份蓝色临界源电流加同温独立真空的完整根分量 $K$ 的律。$D=H\setminus K$ 表示删去该分量的余图，$V_{\beta,D}=G_{\beta,D}(f_R,f_R)$，删去的端点贡献零。换源与删域分解给

$$
       \mathbb E_\nu V_{c,D}=(1-p)V,\qquad
       Q(dK)=\frac{V_{c,D}}{(1-p)V}\nu(dK).
$$

这里 $c$ 作温度下标表示 $\beta_c$。$Q$ 是两份原有源电流分离成功时，蓝根在完整并图中的分量律。给定它，余图 $D$ 中的红色是临界有源电流，按 $D$ 自己的 $f_R$-磁腿抽两端，蓝色剩余为同温真空。这来自固定根分量后电流权重在补图的分解。[原四点的精确删域式](../../critical-3d-ising-lorentzian/work/magnetic-component-deletion.md)

在 $D$ 中保留原临界红流，再独立抽取一份 $\beta_-$ 真空，按[软削弱传输](soft-current-transmission.md)定义其单位并图的辅助两点 $g_m$。GKS 使 $V_{-,D}\le V_-=V/2$，故

$$
  \mathbb E_Q g_m=\mathbb E_Q\frac{V_{-,D}}{V_{c,D}}
               =\frac{\mathbb E_\nu V_{-,D}}{(1-p)V}
               \le\frac1{2(1-p)}.                                  \tag{2}
$$

所有红流及新增真空的条件抽样均并入 $\mathbb E_Q$。因此即使在原四点分离成功后，热削弱仍须损失一份正常数的传输。此式无须对每个随机余图给出磁化率下界。

从红色奇边图抽标准有序骨架，擦除回路得简单路 $\gamma$。其每枚单位都属于原生奇边分量。在原两电流分离时，红源路完全在余图中，按固定检查顺序得到的骨架与在原红色自身读取的骨架相同。取一枚充分大的固定数 $M$，令 $W=Q_{\lceil MR\rceil}$。无条件时红骨架出 $W$ 的概率至多 $C_f/M$：对每对端点将首碰面后的余段反射，其未归一权由六个像点的二点和上盖。对于 $f_R$ 支撑中的两端，这些二点各至多 $C_f u_R/(MR^3)$，由 MMS 及滑动红外界得到。再按 $f_R$ 积分即可。在分离成功律中，出窗概率至多 $C_f/[M(1-p)]$。[骨架首碰面反射，式 (48)–(57)](https://arxiv.org/html/2011.02814#S3) · [像点费用](../../critical-3d-ising-lorentzian/work/free-cylinder-variance.md)

取 $p\le1/8$；更大的 $p$ 已给固定模板的正常数下界。在每张图上 $g_m\ge\alpha^{|\gamma|}$。由 (2)，以 $Q$-概率至少一个固定 $c_0>0$ 有 $\gamma\subset W$ 且 $|\gamma|\ge c_1/\epsilon$，其中 $c_1>0$ 可取足够小。这个结论在全部大尺度成立。

## 将长磁路换为真正的局部必经单位

在 $D$ 的强红、弱真空单位并图中，记 $N_r$ 为 $\gamma$ 上逐个删去该单位后，其自身两端在以起点为中心的 $Q_r$ 内不连通的单位数。所用真空实际抽在 $D$ 中。记

$$
 L_r(h)=\sum_{z\in Q_r}G(h-z)^2,\qquad F=G*f_R .
$$

给定 $D$ 并揭露强红的完整根分量，沿一条长度至多 $\lceil1/\epsilon\rceil$ 的共有补图路径换色，每段路径的权比有共同常数。这给[有限换色与局部回路估计 (2)、(4a)](thermal-channel-length.md)在 $D$ 中的版本，使用的两点都可从上增大至 $G$。另给强红加一份独立同温真空，仅用于上估两个指定访问点的概率。按固定端点的两访界，乘回 $Q$ 的 $V_{c,D}$ 权后，$y,u$ 的联合访问概率至多

$$
 \frac{2F(y)G(y-u)F(u)}{(1-p)V}.
$$

在 $y\in W$ 上求和，用 $\|F\|_\infty\le C_fu_R$，得到穿孔强红的实际传输界

$$
 \mathbb E_Q\!\left[\mathbf1_{\{\gamma\subset W\}}\alpha^{N_r}\right]
     \le \mathbb E_Q g_m+
       \frac{C_{M,f}\epsilon^2u_R}{1-p}\sum_h G(h)L_r(h).           \tag{3}
$$

若 $G(h)\le C_q(1+|h|_\infty)^{-q}$、$1<q<3/2$，右侧的和至多 $C_q(1+r)^{6-3q}$。内段 $|h|_\infty\le2r$ 分别对 $G$ 与 $G^2$ 求和；外侧用 $L_r(h)\le C_qr^3 |h|_\infty^{-2q}$，尾部因 $3q>3$ 可积。这里的局部误差完全由未删临界两点上盖；保留来做接触测试的红标记仍在分离成功的真实删域里。

特别地，若 $p_*=3/2$，则 $u_R=R^{3/2+o(1)}$、$B_R=R^{o(1)}$。对每个固定 $0<\theta<1$，取 $r=\lfloor R^{1-\theta}\rfloor$，(3) 的误差至多 $R^{-3\theta/2+o(1)}$。由 (2)、(3) 及出窗上盖，在**每个**充分大的 $R$ 都有

$$
 Q\{\gamma\subset W,\ N_r\ge c_1/\epsilon\}\ \ge c_0,\qquad
                      1/\epsilon=R^{3/2+o(1)}.                     \tag{4}
$$

例如固定 $c_1$ 使 $e^{2c_1}(4/7)<3/4$，再取 $M$ 使出窗概率小于 $1/16$，即可留统一余量。一般慢幂也可直接使用 (3) 的实际误差。式 (4) 使用的是原四点分离成功时的强色奇边，并未以未穿孔样本的局部必经概率代替它。

若只假设 $p_*\ge6/5$，仍可在每个大尺度取 $r=\lfloor R^a\rfloor$、任意固定 $a<5/26$ 且 $a>0$，保留 (4) 的正常数概率和 $c_1/\epsilon$ 数量门槛。确实，对 $1<q<p_*$，在 $\chi(\beta)=c_f u_R$ 用 $\beta_c-\beta\le C_q u_R^{-q/(3-q)}$，所以 $\epsilon^2u_R\le C_qu_R^{-3(q-1)/(3-q)}$。DCP 的局部下界与加权和分割给 $u_R\ge c_q R^{2(3-q)/(5-2q)}$。在 (3) 选 $q$ 充分接近 $6/5$，误差即为固定负幂。这两条输入只用未删临界模型及实际温度。[磁化率的热界](ym-propagator.md#温度带的两个边缘) · [局部磁化率下界的分割](massive-momentum-window.md#原格在窗内实际保留的谱质量)

## 一份独立磁探针对真实红标记的查询

选固定非负紧光滑 $\psi\ge f$，在 $Q_{M+2}$ 上等于一。令 $V_\psi=G(\psi_R,\psi_R)\asymp_{M,\psi}R^3u_R$。另取一份按 $\psi_R(c)\psi_R(d)G(c,d)/V_\psi$ 抽两端的临界蓝源，独立补一份临界真空，记完整源分量为 $K'$。它与原来两份有源电流及新增弱真空独立。对 $y,z\in W$，同温换源的一访等式与两访上盖给

$$
 \Pr(y\in K')\ge c_{M,\psi}\frac{u_R}{R^3},\qquad
 \Pr(y,z\in K')\le C_{M,\psi}\frac{u_R}{R^3}G(y-z).               \tag{5}
$$

因为 $G*\psi_R$ 在 $W$ 上介于 $c u_R$ 和 $C_{M,\psi}u_R$ 之间。[原换源一访、两访，命题 A.3](https://arxiv.org/html/1912.07973v4#A1.SS2)

在 (4) 中从起点互异的真标记取 $n=\lfloor c_1/(2\epsilon)\rfloor$ 个，记其集合为 $T$。$\epsilon\to0$，故取整无碍。全尺度长路版本则从 $\gamma$ 上取 $n$ 个不同顶点。给定原记录，在 $\sum_{y\in T}\mathbf1_{\{y\in K'\}}$ 上用 (5) 作二矩下界：

$$
 \Pr(T\cap K'\ne\varnothing\mid T)
      \ge c_{M,\psi}\frac{u_R}{R^3}
                 \frac{n^2}{\sum_{y,z\in T}G(y-z)}.                \tag{6}
$$

令 $p_{f,\psi}$ 为一条 $f_R$ 磁腿和一条 $\psi_R$ 磁腿的原两电流接通率。去掉原两磁流的分离条件，使红标记扩大为整条原生奇边骨架，对独立探针的一侧比较给

$$
 (1-p)\Pr_Q(T\cap K'\ne\varnothing,\ T\ \text{已取到})
             \le 2p_{f,\psi},\qquad
 p_\psi:=\frac{-\kappa_4(M(\psi_R))}{2V_\psi^2}
             \ge\frac{V}{V_\psi}p_{f,\psi}.                        \tag{7}
$$

第一式对固定四端先用 $h\le2p-p^2$，再按两对源积分。第二式用 $-U_4\ge0$ 和 $\psi\ge f$。若原先 $p>1/8$，也有 $p_\psi\ge (V/V_\psi)^2p$。这一步只把**单色奇边分量**用来做接触下界。含全部偶重数的强色正支撑只进入 (3) 的占点上盖。[固定四端的单侧接触比较](../../critical-3d-ising-lorentzian/work/first-backbone-meeting.md)

在原红骨架上再次用两访界。对 $y,z\in W$ 乘 $G(y-z)$ 求和，整条红骨架在窗内的磁势总和期望至多 $C_{M,f}u_R B_{2MR+2}$。条件分离最多再付 $(1-p)^{-1}$。在选到 $T$ 的事件上对 (6) 的分母作 Cauchy–Schwarz，得到每个充分大尺度的固定模板下界

$$
 p_\psi \ge c_{M,f,\psi}\min\!\left\{1,\frac{1}{R^3B_R\epsilon^2}\right\}
       \ge c'_{M,f,\psi}\min\!\left\{1,\frac{J_R}{B_R^3}\right\}.   \tag{8}
$$

$B_{2MR+2}\le C_M B_R$ 用 MMS 和固定倍率分盒。长路版本的 (8) 不需要指数或正则变化假设，不需要改变半径，也不必把亚临界的四点迁回临界点。$p_*=3/2$ 时它已可由 (4) 的穿孔局部必经单位交付。在数量级上，旧全窗估计还有 $J_R/[B_R^2\log(2+B_R)]$；(8) 保留了可实测温差并辨认出成功律下的接触来源。[已有全窗 Binder 下界](../../critical-3d-ising-lorentzian/work/magnetic-backbone-mass-budget.md)

## 只向近接触收取内半径泡图

固定 $1\le s<2MR+2$。在 $y$ 的 $s$-盒中，对有序磁骨架计算 $\sum_{z\in\gamma\cap Q_s(y)}G(y-z)$。其标定指数矩使用的行和至多 $C B_{Cs}$：对 $\sum_{z\in Q_s(y)}G(y-z)G(z-u)$ 用 Cauchy–Schwarz，平移盒上的平方和由 MMS 盖在原点固定扩大盒的平方和上。按不同标点在有序骨架上的首次出现排序，两端磁腿各付不超过 $C u_R$；每多一个标点付这份行和。已知的标定访问指数尾遂给

$$
 \mathbb E\#\left\{y\in\gamma\cap W:
       \sum_{z\in\gamma\cap Q_s(y)}G(y-z)>C B_{Cs}t\right\}
      \le C_{M,f} u_R e^{-t},\qquad t\ge1.                         \tag{9}
$$

擦除回路仅会去掉原有序磁骨架的顶点。$Q$ 是原两源分离条件，故其下的坏点上界只多 $(1-p)^{-1}$。取 $t=C_{M,f}\log(2+T_R)$ 使坏点均值小于 $c_0 n/4$。在至少 $c_0/2$ 的真实成功记录上，可以在前述红标记中保留固定比例的 $n$ 枚低近势顶点。对这份截成指定大小的电荷，每个标记来自 $Q_s(y)$ 以外的势至多 $nq(s)$。在 (6)–(7) 代入，得

$$
 p_\psi\ \ge c_{M,f,\psi}\min\!\left\{1,\
 \frac{J_R}
 {\displaystyle\min\left\{
   T_R B_{2MR+2}\log(2+T_R),\
   \inf_{1\le s<2MR+2}
       [\,T_R B_{Cs}\log(2+T_R)+u_R q(s)\,]\right\}}\right\}.       \tag{10}
$$

第一项是取全窗、无远点的选择；第二项仅将 $Cs$ 以内的泡图乘上热宽与对数费用。全尺度长路与平方边际端点的穿孔局部必经标记均可依上述证明使用。(9) 的原有序路径指数矩见[标定一枚实际访问点](../../critical-3d-ising-lorentzian/work/endpoint-retarded-backbone.md#一条有序磁骨架上标定一枚访问点)。

例如在条件幅度 $q(R)\asymp R^{-3/2}\exp[(\log R)^b]$、$1/2<b<1$ 下，MMS 壳求和给 $u_R\asymp R^{3/2}e^{(\log R)^b}$，$B_R\asymp(\log R)^{1-b}e^{2(\log R)^b}$。在 (10) 可用 $T_R\le C B_R$ 并取 $s=\lfloor R\exp[-(\log R)^b]\rfloor$。此时 $u_R q(s)$ 比 $B_R B_{Cs}\log(2+B_R)$ 小一个 $\exp[-(1/2+o(1))(\log R)^b]$ 因子，而 $\log(B_R/B_{Cs})=(2b+o(1))(\log R)^{2b-1}$。与只使用全窗泡图的 $J_R/[B_R^2\log(2+B_R)]$ 相比，(10) 在这类边际幅度上严格提高一个发散因子。该幅度是条件示例，现有估计尚未确定实际三维模型的幅度。

在 $p_*=3/2$ 的分支，还可把上面局部必经的认证从新增的弱真空传回实际临界真空，得到完整同温磁腿上的同阶计数。[同一份临界真空中的绕行查询](critical-vacuum-bypass.md)

距离正常数还差红标记对蓝源的磁容量。在 (6) 选到 $n$ 枚真标记的同一个成功律里，若 $\sum_{y,z\in T}G(y-z)$ 只需 $O(u_R n^2/R^3)$ 且保留正常数概率，(7) 即给固定测试的非高斯子列。当前 (8)、(10) 已除去逐个随机余图的磁腿下界；同一批标记在各半径产生多次命中的损失仍可能随尺度增长。
