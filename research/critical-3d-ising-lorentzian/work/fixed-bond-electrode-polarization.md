# 固定格距热键与四根电极的极化

四枚分离真磁根取为 $a,b,c,d$。在有限自由图中，$C_4=G(a,b,c,d)$ 是原四源正参考的归一常数，$E_*$ 为其期望，$E_\sigma$ 取四份独立零场原自旋。本文在**固定观察键**上分出两种电极贡献，一种在唯一配对图上，另一种只在全配对图上。两者之差消掉全部含同副本近端的热矩，另有一个用两次独立电压实测全配对概率的矩判据。[相反可见侧上的磁根电压](opposite-side-electrode-gate.md) · [四源电极图](parity-electrode-posterior.md)

## 四根筛选

保留四根全在 $P=+$ 的记录，给每根作消去对角项的 Hadamard 变换。记所得**未归一**新图测度为 $Q$，原参考已归一。令 $H=\ker B^{\mathsf T}$，$\mathcal R=RH$，$k=\dim\mathcal R-1$。$k=0,2$ 都是全配对，$k=1$ 是唯一配对。相应新旧权比依次为 $1,4$ 与 $1$。设 $l=ab,m=ac,n=ad$，也用这些记号表示四根偶子集模 $1111$ 的三个非零类。写 $r_i=R^{\mathsf T}i$、$x_i=[r_i]\in\operatorname{coker} B$、$I_i=\mathbf1_{x_i=0}$。在 $k=0$ 三类全零，在 $k=2$ 三类非零互异，在唯一 $l$ 的图上 $x_l=0,\ x_m=x_n\ne0$。根类的加法关系沿用 $R^{\mathsf T}1111=B\mathbf1$。

两枚同侧观察点的偶极仍记作 $e=xy$，即其缩点向量之和。若在负侧，记 $J_e=\mathbf1_{e\in\operatorname{im}B^{\mathsf T}}$。当 $I_iJ_e=1$ 时取 $B^{\mathsf T}w=e$，置 $\chi_i(e)=(-1)^{w\cdot r_i}$。当观察点在正侧时，写 $t_e=[e]\in\operatorname{coker}B$。定义原图中两种指示

$$
\begin{aligned}
N_i(e)&=\mathbf1_{\{\text{四根正，唯一 }i,\ e\text{ 两端负},\ J_e=1,\ \chi_i(e)=-1\}},\\
S_i(e)&=\mathbf1_{\{\text{四根正},\ k=2,\ e\text{ 两端正},\ t_e=x_i\}} .
\end{aligned}
$$

对于真近邻，$N_i$ 是一条闭负键，打开即从唯一图升到 $k=2$。$S_i$ 是一条闭正键，打开即把 $RH$ 限在 $i^\perp$，落到唯一 $i$。因为 $t_e=x_i\ne0$，该限制恰删去一维。对较远两点，同一模二公式仍成立，用开一条指定短路实现时还须沿路处于该侧。所有逐图式均保留缩点的重数。

根上的 $U,V$ 分别是 $\eta_{12},\eta_{13}$ 两种字符。取行向量

$$
v_0=(1,1,1,-1),\quad v_U=(1,1,-1,1),\quad v_V=(1,-1,1,1),\quad v_{U+V}=(-1,1,1,1).
$$

写 $M_z^j=\mathbf1_{P_z=+}\sum_s v_{js}\sigma_z^s/2$。$F_{L,M}$ 表示四根乘积，在 $z\in A$ 的行标为 $\mathbf1_L(z)U+\mathbf1_M(z)V$，$F_i=F_{i,\varnothing}$。用 $A_{ij}=(\eta_{ij}+\eta_{(ij)^c})/2,\ D_{ij}=(\eta_{ij}-\eta_{(ij)^c})/2$ 读正、负两侧。简记 $A_{ij,e}=A_{ij}(x)A_{ij}(y)$，$D_{ij,e}$ 类同。令

$$
F=F_l-F_m-F_{l,m},\qquad Z_-(e)=D_{12,e}-D_{13,e},\qquad Z_+(e)=A_{12,e}-A_{13,e}.
$$

在每个有限图上有

$$
\frac{E_\sigma[F Z_-(e)]}{2C_4}=E_*[N_l(e)-N_m(e)],\qquad
\frac{E_\sigma[F Z_+(e)]}{C_4}=4E_*[S_l(e)-S_m(e)]. \tag{1}
$$

在 $Q$ 下给定图，负侧观测对 $F_i Z_-$ 的字符系数为 $I_iJ_e(1-\chi_i)$，对 $F_{l,m}Z_-$ 为 $I_lI_mJ_e(\chi_m-\chi_l)$。因此 $k=0$ 的所有项准确抵消。正侧的对应两式为 $\mathbf1_{t_e=x_i}-I_i\mathbf1_{t_e=0}$ 与 $I_m\mathbf1_{t_e=x_l}-I_l\mathbf1_{t_e=x_m}$。组合后只在 $k=2$ 剩下 $\mathbf1_{t_e=x_l}-\mathbf1_{t_e=x_m}$。各式都带观察端所在侧的指示。单项还给 $2C_4 E_*N_i(e)\le E_\sigma[F_i Z_-(e)]$。

## 原热键与磁二点差分

设 $\varepsilon_s=\sigma_x^s\sigma_y^s$，$B_{ij}=\sigma_x^i\sigma_y^j-\sigma_y^i\sigma_x^j$。展开四份原自旋，即得

$$
4Z_-=(\varepsilon_1-\varepsilon_4)(\varepsilon_2-\varepsilon_3)+B_{14}B_{32},\qquad
4Z_+=(\varepsilon_1-\varepsilon_4)(\varepsilon_2-\varepsilon_3)-B_{14}B_{32}. \tag{2}
$$

记第一项为 $T$，$t_J=\operatorname{Cov}(\varepsilon,\sigma_J)$。给定根展开的一项，副本 $s$ 上的根集为 $J_s$。若四集全偶，$T$ 的期望因子准确为

$$
[t_{J_1}G(J_4)-G(J_1)t_{J_4}]
[t_{J_2}G(J_3)-G(J_2)t_{J_3}].
$$

其它奇偶型下为零。$B_{14}B_{32}$ 只在四集全奇时存活，因子为 $d(J_1,J_4)d(J_3,J_2)$，其中 $d(J,K)=G(x,J)G(y,K)-G(y,J)G(x,K)$。因此 (1) 两侧之差从原格代数上删净了所有近端热矩，包括根展开中的三次项。

下述渐近式先作自由耗尽，再取四个两两分离的宏观根窗，在其未来选一个与各根有 $cR$ 时间空档的紧工作窗。设轴向二点 $q$ 正则变差，$h=q(R)$，且穿孔紧集的二点放缩为 Riesz 核。$C_4\asymp h^2$。固定 $|y-x|\le r_0$，写 $r=|y-x|$，$\tau_e=\max_{i\ne j}t_{ij}/h^2$，其中 $i,j$ 现在指原磁根。两固定近根在两份真有源电流中相遇给 $\tau_e=o(1)$，在上述窗中一致。$-\kappa_4$ 对铁磁键的单调性给 $0\le t_{abcd}\le\sum_{ij|ku}(G_{ij}t_{ku}+G_{ku}t_{ij})\le C h^3\tau_e$。对非邻近探针可在零强度处添该键取右导数。[固定近根接通及热协方差](current-ergodic-intersection.md) · [耦合单调性及勘误](intact-thermal-bound.md)

对任一奇数根集 $J$，$|G(x,J)|\le C h^{(|J|+1)/2}$，而 $|G(y,J)-G(x,J)|\le C(r/R)h^{(|J|+1)/2}$。后式把时间空档分三段，左右两端作反射平方，奇根态及单磁态的范数分别至多 $C h^{|J|/2}$、$C h^{1/2}$，因为镜根和原根均分离，逐副本 Wick 上盖可用。中段的 $e^{-cRH}(\tau_{y-x}-1)$ 范数至多 $Cr/R$，横向位移用原谱锥，法向用正转移。故两枚 $d$ 各付一次 $r/R$。单个根 $M_z^j$ 的线性项和补三次项系数都是 $v_{js}/4$。选入至少一枚三次根时，热项至多 $C h^5\tau_e^2$，行列式项至多 $C h^5(r/R)^2$。[原转移谱锥](local-transfer-cone.md)

对四个线性根，置 $d_{ij}=G(i,x)G(j,y)-G(i,y)G(j,x)$。以下三行分别对应 $F_l,F_m,F_{l,m}$。左列为 $256$ 倍 $E_\sigma[F_i T/8]$ 的线性部分，右列为 $32$ 倍 $E_\sigma[F_i B_{14}B_{32}]$ 的线性部分，$F_i$ 表示该行的根因子。

| 根因子 | 热项 | 空间差分项 |
| --- | --- | --- |
| $F_l$ | $t_{ac}t_{bd}+t_{ad}t_{bc}$ | $d_{ac}d_{bd}+d_{ad}d_{bc}$ |
| $F_m$ | $t_{ab}t_{cd}+t_{ad}t_{bc}$ | $d_{ab}d_{cd}-d_{ad}d_{bc}$ |
| $F_{l,m}$ | $t_{ab}t_{cd}-t_{ac}t_{bd}$ | $-d_{ab}d_{cd}+d_{ac}d_{bd}$ |

例如热列令两根入副本 $1$ 或 $4$，其余入 $2$ 或 $3$，各组的系数是两行相应坐标积之差。右列每个分组的系数是两组行分别在列 $(1,4)$、$(3,2)$ 的二阶子式乘积，并须加上交换两组后的项。于是

$$
\begin{aligned}
C_4 E_*[N_l-N_m]&=(t_{ac}t_{bd}-t_{ab}t_{cd})/128
                 +O(h^5\tau_e^2+h^4(r/R)^2),\\
4E_*[S_l-S_m]-2E_*[N_l-N_m]&=-\frac{d_{ad}d_{bc}}{32 C_4}
                 +O\big(h^3(r/R)^2\big),\\
E_*N_i(e)&\le C h^2\big(\tau_e^2+(r/R)^2\big)=o(h^2). \tag{3}
\end{aligned}
$$

第一、三式可以对任意数目的规定近邻或有界长度路径端点求和。在一张面积 $O(R^2)$ 的规定格层，所有这类负键证书的命中概率至多 $o(R^2 h^2)$。每个格点的候选路径数由固定长度控制。第二式则保留了一个非零的真近邻差分。取横向单位步，把 $a,b$ 放在工作窗左侧、$c,d$ 放在右侧，让两组根的对数 Riesz 导数分离。原二点在空档内的二阶差至多 $Ch/R^2$。用 $\epsilon R$ 的割线辨认**一个格步**的梯度，即 $R\nabla_v G/h\to\partial_v C$。所得 $d_{ad}d_{bc}$ 在缩小的固定工作窗中同号且 $\asymp h^4/R^2$。因此若在此逐一查看一组 $I$ 条实际同向近邻键，这两种证书并集的期望键数至少 $c|I|h^2/R^2$。该下界容许由全配对的正侧贡献承担。[格差与放缩割线](plane-conditional-stiffness.md)

对一条确定近邻，冻结其余图。若关着时出现 $N_i(e)$，打开后成为全配对，且开态质量与闭态质量之比至少 $v/4$。因此 $E_*N_i(e)\le(4/v)\Pr_*(\text{全配对})$，而 $S_i(e)$ 已包含在全配对中。在上述非零梯度根窗中直接得到 $\Pr_*(\text{全配对})\ge c h^2/R^2$。逐键比较的常数一致。对许多探针在同一记录中自适应选择成功者时，开态的逆像数随记录变化。[固定中性键的条件开率](collective-electrode-opening.md)

## 许多规定键的矩

真空中 $E_\sigma Z_\pm(e)=0$。对 $e=xy,f=uv$ 有精确式

$$
E_\sigma[Z_\pm(e)Z_\pm(f)]=\tfrac14\left[
\operatorname{Cov}(\varepsilon_e,\varepsilon_f)^2+
\{G(x,u)G(y,v)-G(x,v)G(y,u)\}^2\right]. \tag{4}
$$

(2) 的交叉项由各副本奇偶性消失。固定格距范围内由 Lebowitz 及红外界，(4) 至多 $C_{r_0}(1+|x-u|)^{-4}$，三维绝对可和，包含两探针重合的对角项。若每种有向偶极只列有界次，则对任意有限实权 $w_e$ 有 $\|\sum w_e Z_\pm(e)\|_2\le C_{r_0}\|w\|_{\ell^2}$。

对负侧实际证书还有直接二访式，各 $e,f$ 即使共端或完全相同亦适用

$$
4E_*[N_i(e)N_i(f)]\le E_\sigma[F_i Z_-(e)Z_-(f)]/C_4. \tag{5}
$$

给定 $Q$ 图，负端侧别外的根字符系数为 $I_i[J_{e+f}(1+\chi_i(e+f))-J_eJ_f(\chi_i(e)+\chi_i(f))]$，无解处置相应项为零。两偶极都可解时这等于 $I_i(1-\chi_i(e))(1-\chi_i(f))$。否则仍非负。因此任意非负权的真实二阶总量由 (5) 双重和上盖。

四根以互异宏观体窗上的光滑非负概率权抹平，一律先对原未归一分子求平均，再除以 $\bar C_4$。令 $\delta=\Pr_*(\text{全配对})$。只读正侧的两种字符时，$Q$ 的期望可在原四份磁测度上插入 $F_{\varnothing,\varnothing}/\bar C_4$。此软根插入在任何固定 $L^j$ 中有一致范数。确实根的单色软磁矩由 Wick 上盖。补三次根的偶矩中，每份单副本磁矩 $0\le G(J)\le1$ 替成 $G(J)^3$ 只会减小。四根再用 Hölder。因此 (4) 在 $Q$ 的两种公平正侧字符上给 $\|\sum_e w_e Z_+(e)\|_s\le C_s\|w\|_2$，$1<s<2$。当 $k=2$，再乘正侧 $U$ 在 $r_l,r_m$ 的符号差，其条件均值正是 $\sum_e w_e(S_l-S_m)$。由 $Q(k=2)\le4\delta$ 与 (3)，

$$
\left|\sum_e w_e E_*[S_l-S_m]\right|\le C_s \|w\|_2\delta^{1-1/s},\qquad
\left|\sum_e w_e E_*[N_l-N_m]\right|
\le C_s \|w\|_2\delta^{1-1/s}+C h^2(r_0/R)^2\|w\|_1. \tag{6}
$$

分母也可完全由同一张原有限图的磁矩给出。以下式子对点根用 $C_4$，对软根用上述平均约定。任取实数 $c_e$，置 $L_U=\sum w_e(A_{12,e}-c_e)$、$L_V=\sum w_e(A_{13,e}-c_e)$，并设

$$
M=\frac{E_\sigma[F\sum w_e Z_+(e)]}{C_4},\qquad
V=\frac{E_\sigma[(F_{l,l}-F_{l,m}-F_{m,l}+F_{m,m})L_U L_V]}{C_4}.
$$

给定 $Q$ 图，令 $\Psi$ 为 $(\chi_U(r_l)-\chi_U(r_m))L_U$ 在一份公平正侧电压 $U$ 上的条件均值，这里的 $\chi_U(r)=(-1)^{U\cdot r}$。正侧的两次电压独立，故 $V=Q[\Psi^2]\ge0$。在 $k=2$ 两根字符单独的均值均零，故中心 $c_e$ 随意，且 $M=Q[\mathbf1_{k=2}\Psi]$。Cauchy–Schwarz 给实际全配对概率判据

$$
                       |M|^2\le4\delta V. \tag{7}
$$

还可一次筛选两枚不同的正侧根类。令 $F_{\rm alt}=\sum_{\pi\in S_3}\operatorname{sgn}(\pi)F_{\pi(l),\pi(m)}$，置换作用于 $l,m,n$。则 $E_\sigma[F_{\rm alt}A_{12,e}A_{13,f}]/C_4$ 正是 $Q$ 中下式的积分

$$
\mathbf1_{k=2,\ e,f\text{ 两端正}}\sum_{\pi\in S_3}\operatorname{sgn}(\pi)
      \mathbf1_{t_e=x_{\pi(l)}}\mathbf1_{t_f=x_{\pi(m)}}. \tag{8}
$$

当 $k\le1$，相等的两根类可互换，反号抵消。余下的有符号量只计两枚探针同时命中不同非零根类。任一个探针因子都可减常数，删除因子的项逐图为零。(7) 还有优化实权与中心的自由。现有固定根接通只给 (3) 中热系数的上界，尚未给 $|M|^2/V$ 的统一正下界。在几何开边方向，图上已经找到的不定数目候选也可能映到同一全配对图，对其二阶数目的控制仍有作用。[只抽一侧时的稳定证书](collective-electrode-opening.md)

## 两条真键同时升降根空间

保留同一个 $F_{\rm alt}$，令

$$
K_U(e)=A_{12,e}-D_{12,e}
      =\tfrac12[\eta_{12}(x_0)\eta_{34}(x_1)+\eta_{34}(x_0)\eta_{12}(x_1)],\qquad
K_V(f)=A_{13,f}-D_{13,f}.
$$

这里 $e=(x_0,x_1), f=(y_0,y_1)$。每份原副本在 $e$、$f$ 各有且只有一端。按两个偶极的侧别展开 $C_4^{-1}E_\sigma[F_{\rm alt}K_U(e)K_V(f)]$，四种逐图系数都要求两条键各自改变根空间。

* 两者正时正是 (8)。若是两条真近邻，先后打开它们把 $k=2$ 降到 $k=0$。
* 两者负时，根上的两个不同类都须可解，故 $k=0$。还须 $J_e=J_f=1$。系数为 $\sum_\pi\operatorname{sgn}(\pi)\chi_{\pi(m)}(e)\chi_{\pi(l)}(f)$，在 $e,f$ 读到的根线性型独立时为 $\pm4$，其余为零。确实每个非零线性型在三类的字符是一个正、两个负，交替和是这两行与全一行的行列式。两条实际负键同时打开，正根空间增加两个独立方向，升到 $k=2$。
* $e$ 正而 $f$ 负时，混合读数带 $J_f\mathbf1_{t_e=x_i} I_j(-1)^{w_f\cdot(r_i+e)}$，其中 $i=\pi(l),j=\pi(m)$，整体还有 $K_V$ 展开的负号。在 $k=0$ 对固定 $i$ 交换另两个标签即抵消。在 $k=2$ 则 $I_j=0$。余下必须唯一 $j$ 且 $t_e=x_{i\ne j}\ne0$，两枚可能的 $i$ 的相位之比是 $\chi_j(f)$，因为 $w_f\cdot R^{\mathsf T}1111=f\cdot\mathbf1=0$。所以只剩 $\chi_j(f)=-1$ 的 $\pm2$。此时开正键能降至 $k=0$，开负键能升至 $k=2$。$e$ 负而 $f$ 正时交换角色。

这个双键组合全部可在一份原模型的普通磁矩中计算。按 $a,b,c,d$ 排行、$(0,0),(0,1),(1,0),(1,1)$ 排列，有有限图恒等式

$$
 E_\sigma[F_{\rm alt}K_U(e)K_V(f)]
   =\frac1{64}\!
     \sum_{\substack{D\subset A\\ |D|\ {\rm odd}}}
     \det\left[G\big(D\triangle\{i\}\triangle\{x_s\}
                                 \triangle\{y_t\}\big)\right]_
                                 {i\in A,\ (s,t)\in\{0,1\}^2}. \tag{9}
$$

为证，四根的物理因子在 $a$ 取固定行 $U+V$，在 $b,c,d$ 对 $U,V,0$ 作行列式。逐根取出 $(1+P_i)/4$，令 $D$ 为选择 $P_i$ 的根集。两枚 $K$ 在每副本合计给两个原自旋，所以根槽经 $D$ 翻转后的副本奇偶都须为偶。后三根的三个线性色互异。只有四根线性色互异且 $|D|$ 奇才满足该奇偶要求。四根的实际系数是 $v_{U+V,s_a}$ 乘其余三行、三列的余子式，准确等于四种颜色置换的符号乘 $4$。两枚 $K$ 的两两端点赋色恰好把四个副本双射到四列。独立交换任一键两端是偶置换，因而四次平均给同一行列式。这证明 (9)。

令 $C(s,t)$ 为 (9) 中的四行列向量。列消元可将四列换成 $C(0,0),\Delta_f C,\Delta_e C,\Delta_e\Delta_f C$，两次差分都是实际端点差。故 (9) 在任一观察键自身重合时严格为零。单根 $D$ 只用一行二点和三行四点，三根 $D$ 只用三行四点和一行六点。对空间分离且真格距固定的两键，它直接给同时升降的有符号量，避免任何同一键内的局部热系数。

取一条真正的两步路 $x,z,y$，令 $e=(x,z), f=(z,y)$。两个偶极若各自同侧，就必然三点同侧。混合侧别于是逐图消失。(9) 的全部质量只在原全配对扇区，其中$k=2$ 的新旧权比为四，系数模为一。$k=0$ 的新旧权比为一，系数模为四。定义 $u=\sigma_x\sigma_z, v=\sigma_z\sigma_y$，故 $uv=\sigma_x\sigma_y$。对 $b=u,uv,v$ 写 $t_J^b=\operatorname{Cov}(\sigma_J,b)$。现在 (9) 的四列是三个实际偶函数和恒等函数。各列减去相应均值倍的恒等列，再将恒等列从第三位移至首位，得到完全由固定原局部热矩表示的约束

$$
\left|\sum_{\substack{D\subset A\\ |D|\ {\rm odd}}}
\det\!\left[G(J_i),\ t^{u}_{J_i},\ t^{uv}_{J_i},\ t^v_{J_i}\right]_{i\in A}\right|
\le 256 C_4\delta,\qquad J_i=D\triangle\{i\}. \tag{10}
$$

更精确地，右端只须计算两条邻键在这条实际路径上合计改变两维根空间的全配对记录。单根 $D=\{i\}$ 时第 $i$ 行只有首项一，故 (10) 的相应被加数是 $(-1)^{\operatorname{pos}(i)+1}\det[(t^u_{ij},t^{uv}_{ij},t^v_{ij})]_{j\ne i}$。在 (3) 的根几何中，令 $\tau$ 为三个探针的最大 $\tau_e$。每个三根 $D$ 的行列式至多 $C h^8\tau^3$，因为四个 $J_i$ 的总根数是十，三个热列各再付 $h\tau$。由此可直接用三种固定局部热响应的三阶子式检验 (10)。现有 $\tau=o(1)$ 只从上控制这些子式，对所需下界仍须保留其方向和量级。
