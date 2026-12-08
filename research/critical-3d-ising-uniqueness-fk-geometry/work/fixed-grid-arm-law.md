# 固定中心格网在有臂抽样门槛上的联合磁场律

沿用[有臂固定格网的二阶估计](sparse-grid-threshold.md)。边长 $m$ 的每个原格胞取同一个确定偏移的中心 $c$，$I_c$ 表示中心在胞内连到其内边界，$p_m=\mathbb EI_c$。设 $m\to\infty$，$m/R\to0$，$e=\chi_m/\chi_R\to0$。置 $w=b_Rm^3$，$N=(R/m)^3$，$q_R=Nw^2=b_R^2R^3m^3$，$Y_R(f)=w\sum_c f(c/R)I_c\sigma_c$。若 $q_Rp_m\to\lambda<\infty$，则对每条真实磁场切线 $X_R\Rightarrow X$ 和每个有限实紧支光滑源族有
\[
                 (X_R,Y_R)\ \Rightarrow\ (X,X+\sqrt\lambda\,W),               \tag{1}
\]
$W$ 是独立于 $X$ 的标准空间白噪声。这里使用每个格胞的固定中心及原簇颜色，格网点位没有额外随机化。结合二阶门槛，(1) 在正端点识别出同一样本的误差律。结论涉及联合磁读数；没有对给定原键后的噪声律作断言。

**全实半径的确定格网。** 对每个预指定的 $\lambda>0$，在每个充分大的实观测半径 $R$ 都能仅用原单臂概率和窗方差选定奇数边长 $m(R)$，使 $q_R p_{m(R)}\to\lambda$，同时满足题首全部条件。因此这一个确定抽样规则的多源读数全列收敛，当且仅当原磁场唯一：对任一切线，其特征泛函乘上的因子为 $\exp[-\lambda\int f^2/2]$，处处非零；原场紧性及 (1) 使所有子列适用。

具体地，令 $F(n)=(2n+1)^3\pi(n)$、$H(s)=\max_{1\le n\le s}F(n)$。对全部大整数 $s$ 有
\[
                      \chi_s\le C H(s)^{4/5}.                                \tag{1a}
\]
事实上，[自由单臂估计 (1b)](one-arm.md)给 $\sqrt{\chi_{2r}}-\sqrt{\chi_r}\le Cr^{3/2}\pi(r)\le C H(s)r^{-3/2}$，只需 $1\le r\le s$。取二进整数 $r_0\asymp H(s)^{2/5}$，必要时取至少一。若 $r_0\ge s$ 则红外上界 $\sqrt{\chi_s}\le Cs$ 已足够；否则从 $r_0$ 到第一个不小于 $s$ 的二进倍数望远镜，红外界给初值 $Cr_0$，增量总和至多 $CH(s)r_0^{-3/2}$。两项均为 $O(H(s)^{2/5})$，即 (1a)。

取 $D_R=\lambda/(b_R^2R^3)\asymp_\lambda\chi_R$，令 $n$ 为首个 $F(n)\ge D_R$ 的正整数，并设 $m=2n+1$。这种首穿对每个大 $R$ 均存在，且 $n\le\lfloor R/3\rfloor$：在 $s=\lfloor R/3\rfloor$ 用 (1a) 及固定倍率磁化率比较得 $H(s)\gtrsim\chi_R^{5/4}>D_R$。因 $D_R\to\infty$，有 $n\to\infty$。单臂概率单调，故一次向上越界最多满足 $1\le F(n)/D_R\le[(2n+1)/(2n-1)]^3=1+O(1/n)$。奇数格胞准确有 $p_m=\pi(n)$，给出 $q_Rp_m=\lambda(1+O(1/n))$。又 $H(n)=F(n)$，由 (1a) 和固定倍率比较得 $\chi_m\le C\chi_n\le C_\lambda \chi_R^{4/5}$。最后滑动红外 $\chi_R/\chi_m\le C(R/m)^2$ 给 $m/R\le C_\lambda\chi_R^{-1/10}$，故这个全实半径规则满足 (1) 的假设。

## 两种点权的二点求积

把原密格点的权写成 $b_R$，中心的权写成 $w$，相应源分别为 $g,f$，下文两种源都由一固定紧盒中的常数上盖。中心与中心配对时总要求位置不同，此后称“去自配对”。设 $T_R(f)=w\sum_cf(c/R)\sigma_c$。则
\[
 \begin{aligned}
 &\mathbb E[T_R(f)X_R(g)]-\mathbb E[X_R(f)X_R(g)]\longrightarrow0,\\
 &\mathbb E[T_R(f)T_R(g)]-w^2\sum_cf(c/R)g(c/R)
                     -\mathbb E[X_R(f)X_R(g)]\longrightarrow0.               \tag{2}
 \end{aligned}
\]
在原二阶稿的条件 $m\le R^{1-\epsilon}$、$m^2\log(2m)=o(\chi_R)$ 下，第一行把零平均周期掩模的 Fourier 和与密格源的 Fourier 和积分。前者的中心在 $2\pi/m$ 的非零倍频，后者在零频；二者的乘积一致任意幂小，具体由[非零频率格胞分离估计 (4)](cluster-scale-selection.md)的快速衰减和 $m\le R^{1-\epsilon}$ 得到。谱测度总质量为一。第二行对原文 (4) 极化，利用 $q_R\log(2m)/m=O(m^2\log(2m)/\chi_R)=o(1)$，中心自项是 $q_R(\int fg+O_K(R^{-K}))$。文末给出题首更弱条件下的实空间证明。原格二点函数可在极限有接触；(2) 仍比较完整的两点型。

以下还用各配对的胞边缘界：在固定大支撑盒中，限制任一端点在某个指定胞，去自配对的两点质量至多 $C/N$。原点–原点对每个原点先作行和 $C\chi_R$。中心–原点对若固定中心也用此行和；若原点限于一个胞，$c-x$ 随该胞的 $x$ 及各中心 $c$ 没有重复，仍只成本 $Cwb_R\chi_R$。中心–中心则在 (2) 第二行取一枚更大紧盒上恒为一的非负光滑窗。其去自配对总质量为 $O(1)$，而对每个 $0<|mz|_\infty\le CR$ 的位移，扩大后的恒一盒容许至少 $cN$ 对具有该位移的中心。正性给 $w^2\sum_{0<|mz|_\infty\le CR}G(mz)\le C/N$，即所需逐胞上界。据此所有去自配对的总质量为 $O(1)$，两份独立配对中，指定两个端点落在距离 $\eta R$ 内的总质量至多 $C(\eta+m/R)^3$。

## 每个中心至多出现一次的矩

先让 $k$ 个中心标签取彼此不同的位置，另取 $l$ 个任意密格标签，各乘相应权及测试。则原自旋的这个混合矩和与 $\mathbb E[X_R(f)^kX_R(g)^l]$ 的差趋零。证明用普通矩的累积量分划。每块均保留块内部不同中心的限制，可先去掉各块之间的不同中心限制：两块碰到同一中心的代价 $O_{k,l}(1/N)$，因为逐块 Wick 上盖（累积量按矩分划展开）给每个胞边缘 $O(1/N)$，且各配对均保留中心去自配对。两点块用 (2)，奇数块为零。

对 $n\ge4$ 的偶数连通块，在有两标签相距 $\le\eta R$ 的区域使用[不含指定近对的 Wick 配对界 (2)](separated-scale-response.md)。这两标签属于两个不同配对，上一节的独立胞边缘界给被删的总绝对质量 $O_n((\eta+m/R)^3)$，对全密格亦成立。在其余区域插入一光滑分离截断，归一化核 $(b_R R^3)^n U_n$ 在分离构型紧集上沿磁场切线局部一致收敛到连续核，见[分离格点累积量收敛接口](anchored-covariance.md)。于是两种网格的 Riemann 和有同一极限：密网格的体积因子是 $R^{-3}$，稀网格的是 $N^{-1}=m^3/R^3$。最后 $\eta\downarrow0$ 即证混合矩和的比较。

给这 $k$ 个不同中心各乘 $I_c$ 后，比较仍成立。给定原键，原符号乘积期望只在每簇含偶数标签时非零。失败中心所在簇完全限于本胞，所以若这一构型对原矩有贡献，失败中心只能与本胞内至少一枚密格标签同簇。单纯中心的情形由此得到精确相等。一般情形把此误差按可能的中心–密格标签对求和，在原自旋矩上加约束 $|c-x|_\infty\le 2m$。按 Wick 展开上界；指定两标签若恰相配，其总质量至多 $Cw b_R N\chi_{2m}=O(\chi_{2m}/\chi_R)=o(1)$。若不相配，用独立胞边缘成本 $O(1/N)$。其余配对质量有界，故误差趋零。

特别地，对任意固定 $s,t\in\mathbb R$，
\[
 \mathbb E\!\left[e^{isX_R(g)}
       \prod_c(1+itw f(c/R)I_c\sigma_c)\right]
       -\mathbb E e^{i(s X_R(g)+tX_R(f))}\longrightarrow0 .                   \tag{3}
\]
逐阶展开左侧的乘积与指数，系数即上面的混合矩除以 $k!l!$。级数可在任意固定 $(s,t)$ 紧集一致逐项传递：系数绝对值取正测试和绝对参数，上盖以全矩的 Wick 匹配，中心–中心配对内必须取不同位置，其余跨配对限制可舍去。各类配对总质量有同一常数上界，所以正系数的整个双级数至多 $\exp[C(|s|+|t|)^2]$，在稍大参数圆盘使用此界亦控制尾部。右侧的原场有通常的 Wick 界。

## 随机对角量的指数矩

置 $D_R(f)=w^2\sum_cf(c/R)^2 I_c$。其均值趋于 $\lambda\int f^2$。有 $w\to0$：取 $g_R=(b_RR^3)^{-1}$；[小窗单臂比较 (2)](random-arm-sampling.md)给 $g_R/p_m\to0$，因为 $p_m\ge\pi(m)$ 且 $\chi_{2m}/\chi_R\to0$，而 $w=(q_Rp_m)g_R/p_m$。由 $0\le\operatorname{Cov}(I_c,I_d)\le G(c-d)$（揭示 $C(c)$ 后余域为自由 FK），非自项的胞边缘界和自项 $\operatorname{Var}I_c\le p_m$ 给出
\[
          \operatorname{Var}D_R(f)\le C_f w^2(1+q_R p_m)=o(1).                \tag{4}
\]
还需要所有固定 $s>0$ 有 $\sup_R\mathbb E e^{sD_R(f)}<\infty$，才能在 (3) 中去掉随机对角。下面给出有限格点证明。

一枚完整簇的对角权 $d_C=w^2\sum_{c\in C} f(c/R)^2 I_c$ 是合簇时超可加的非负权。[完整簇删除的指数矩不等式](deterministic-fk-dust.md)给
\[
        \log\mathbb E e^{s(D_R-\mathbb ED_R)}
                   \le \mathbb E\sum_C(e^{s d_C}-1-s d_C).                   \tag{5}
\]
令 $n_C$ 为该簇在共同支撑盒内的格网中心数。$n_C=1$ 的簇对右侧至多贡献 $C_{s,f} w^2\mathbb E D_R$。对 $n_C\ge2$，有 $d_C\le w^2\|f\|_\infty^2 n_C$。令 $a=s\|f\|_\infty^2 w^2$，$z=e^a-1$，则
\[
 e^{a n}-1-a n=(z-a)n+\sum_{k\ge2}z^k\binom nk.
\]
记 $B_k=\mathbb E\sum_C\binom{n_C}{k}$。偶数 $k=2j\ge2$ 满足 $w^{2j} B_{2j}\le C^j/(2^j j!)$：互异中心全同簇项由自旋 $2j$ 点矩及 Wick 配对支配，再用非自配对总质量界。对奇数 $k\ge3$，由二项系数的相邻比有 $\binom nk\le 2[\binom n{k-1}+\binom n{k+1}]$。因 $n\mathbf1_{n\ge2}\le2\binom n2$、$z-a=O(w^4)$，线性项为 $O(w^2)$。偶数幂直接求和为 $O(w^2)$；奇数幂最小的 $z^3 B_4$ 已为 $O(w^2)$，其余由上述阶乘界作指数级数求和也是 $O(w^2)$。故 (5) 右端为 $O_{s,f}(w^2)$，证得所需一致可积性。

最后在每一份原配置上展开 $\log(1+itw f_cI_c\sigma_c)$。其和为 $itY_R(f)+t^2 D_R(f)/2+O_{f,t}(wD_R(f))$，各因子模的乘积至多 $e^{t^2D_R(f)/2}$。由 (4) 和上述任意固定阶指数矩，可在期望中将乘积换为 $e^{itY_R(f)}\exp[t^2\lambda\int f^2/2]$，误差趋零。代入 (3)，即得 $X_R(g),Y_R(f)$ 的联合特征函数；源可先任意实线性组合，识别 (1) 的全部有限读数。

## 仅以胞内磁化率控制实空间求积

令 $F(v)=\int f(u)g(u+v)\,du$。在任一固定 $z$ 上，密格平移乘积 $f(x/R)g((x+z)/R)$ 的归一化格和与 $F(z/R)$ 相差 $O(R^{-1})$。以中心 $c$ 为第一个点同样有 $O(m/R)$，两界均对 $z$ 一致，且只需 $|z|_\infty\le CR$。因此中心–密格配对的位移 $z$ 遍历整个密格，系数 $wb_R N=b_R^2 R^3$；它与全密格两点型相差 $O_{f,g}(m/R)$。中心–中心有位移 $mk\ne0$，系数 $w^2 N=b_R^2R^3m^3$。

将全密格位移分成 $B_k=mk+\{0,\ldots,m-1\}^3$。以下界常数容许依赖固定支撑尺度 $C$。对二进整数 $A\ge4$，近部 $|k|_\infty\le A$ 的密格总质量至多 $\chi_{CAm}$；相应的去自稀格质量 $m^3\sum_{0<|k|_\infty\le A}G(mk)$ 也至多 $C\chi_{CAm}$。事实上在 $L\le|k|_\infty<2L$ 上，每个 $G(mk)$ 被 $cmL\le|u|_\infty\le2cmL$ 的每个 $G(u)$ 支配，取 $c<1/6$，用 [MMS 比较 (5.4)](https://arxiv.org/html/1912.07973v4#S5.SS1)。该内壳有 $\asymp(mL)^3$ 个点，每一内壳只与有界多个相邻尺度的内壳重叠。对二幂 $L$ 求和即证。这也给包含整个支撑时的统一稀格总质量 $C\chi_{CR}$。

外部的二进壳 $s\le|mk|_\infty<2s$ 上（$s\ge Am$），有
\[
 \sum_{k\ {\rm in\ shell}}\sum_{z\in B_k}|G(z)-G(mk)|
                           \le C(m/s)\chi_{Cs}.                               \tag{6}
\]
由同一文献 (5.2) 在 $j+\tfrac12$ 处的反射，$G$ 依每个坐标的绝对值非增。分出各坐标正负和一个先达到阈值 $s$ 的坐标，整个格胞壳只需固定个轴平行矩形块。每胞的极差由绝对坐标最小与最大两角的函数值差上盖；允许用完整边长 $m$ 的闭胞角点。角点差拆作三个坐标的逐步位移，再逐行望远镜。每方向有 $O((s/m)^2)$ 行，每行的端点成本至多 $\sup_{|z|_\infty\ge s/2}G(z)\le C\chi_{Cs}/s^3$，后式仍由内缩壳比较给出。乘回每胞点数 $m^3$ 得 (6)。零坐标反射面可作为矩形块的边面，负侧的角点次序反向。二进壳取 $s/m$ 为整数，端面的有限格胞厚度改变上述常数即可。

将 (6) 从 $s=Am$ 求至 $CR$，用 $\chi_{Cs}\le C'\chi_R$ 后总和至多 $C\chi_R/A$。将 $F(z/R)$ 在每胞换为 $F(mk/R)$，及之前两种平移乘积的求和误差，合计至多归一化后的 $O_{f,g}(m/R)$。近部用[滑动比较](fk-response-law.md) $\chi_{CAm}/\chi_R\le C A^2 e$。于是 (2) 两行的误差均至多 $C_{f,g}(m/R+A^2e+1/A)$。取二进 $A\asymp e^{-1/3}$ 得 $O_{f,g}(m/R+e^{1/3})$。此时 $Am=o(R)$ 也由滑动界 $m/R\le C\sqrt e$ 保证。故题首条件已足以使用 (2) 及后面的全部格胞边缘、多点和指数矩证明。

对任意噪声大小还有绝对误差公式
\[
 \mathbb E|Y_R(f)-X_R(f)|^2
       =p_m w^2\sum_c f(c/R)^2+O_f(m/R+e^{1/3}).                            \tag{7}
\]
两个不同中心的着色二点不受筛选影响，自项准确为 $p_m w^2\sum f_c^2$。混合中心–密格的失败项只花 $O_f(\chi_{2m}/\chi_R)$，见 (3) 前的同胞配对估计，故由 (2) 展开误差即得 (7)。在 $q_Rp_m\to\lambda<\infty$ 时主项趋于 $\lambda\int f^2$，对任一非零源均方恢复当且仅当 $q_Rp_m\to0$。整个推导先减去未经筛选的准确中心自项，允许该自项任意大。

若 $a=q_Rp_m\to\infty$，令 $\theta=Np_m$。当 $\theta\to\infty$，(1) 改为 $(X_R,Y_R/\sqrt a)\Rightarrow(X,W)$。事实上在 (3)–(5) 将 $w$ 换成 $w/\sqrt a=\theta^{-1/2}\to0$。非自中心配对总质量为 $O(1/a)$，混合配对为 $O(1/\sqrt a)$，因此 (3) 左端的乘积在联合期望中只留下纯密格项；对角均值则趋于 $\int f^2$。其余方差及指数矩证明原样适用。

当 $a\to\infty$ 而 $\theta\to\theta_0<\infty$，实际保留的固定中心在宏观空间形成强度 $\theta_0\,du$ 的 Poisson 点过程，按原颜色分出的两群独立且各有一半强度。证明取 $0\le u_c=1-e^{-h(c/R)}\le1$，$h$ 非负连续紧支。FK 正关联给
\[
 0\le \mathbb E\prod_c(1-u_c I_c)-\prod_c(1-u_c p_m)
            \le\sum_{c<d}u_cu_d\operatorname{Cov}(I_c,I_d)
            \le C_h/w^2=o(1).
\]
中间一步逐因子拆开：$1-\prod_{j\in J}(1-u_j I_j)$ 为递增函数，把它从 $\sum_{j\in J}u_j I_j$ 减去也递增；对另一个指示应用 FKG 后即可望远镜。最后一步用 $\operatorname{Cov}(I_c,I_d)\le G(c-d)$ 及非自配对总质量界，且 $w^2=a/\theta\to\infty$。独立 Bernoulli 乘积有上述 Poisson 极限，因为 $p_m\to0$ 且 $Np_m\to\theta_0$。同一紧窗内两个不同中心共属一簇的概率亦至多 $C_h/w^2$；余下各中心的原颜色在给定键后独立公平，给出所述两色极限。$\theta_0=0$ 时紧窗内保留点依概率消失。
