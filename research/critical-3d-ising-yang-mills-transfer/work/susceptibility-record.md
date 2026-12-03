# 用出现在原尺度前缀中的易感率增长排除全高斯

取三维最近邻、精确临界、零场的无限体积自由态。写 $\chi_R=\sum_{|u|_\infty\le R}\langle\sigma_0\sigma_u\rangle$，用二进对数定义

$$
 X_j=\log_2\chi_{2^j}-\tfrac32j,\qquad
 u_{j,k}=(X_{j+k}-X_j)/k,\qquad [v]_+=\max(v,0).
$$

下文以旧稿的严格平方历史截肢和跨尺度原四点比较为输入，原稿标注前者尚待独立复核。若全部方差归一磁化切向高斯，则对每个固定整数 $k\ge1$ 和实数 $t\ge0$，

$$
 \liminf_{N\to\infty}\left\{
 \frac1N\sum_{j=0}^{N-1}[1-t u_{j,k}]_+
               -\frac{4X_N}{3N}\right\}\ge0.                    \tag{1}
$$

这是只用原易感率的必要条件。特别地，若某固定 $k$ 和 $\varepsilon>0$ 满足

$$
 \liminf_{N\to\infty}\frac1N\#
 \{0\le j<N:\ \chi_{2^{j+k}}/\chi_{2^j}<
                          2^{(3/2+\varepsilon)k}\}=0,            \tag{2}
$$

则存在非高斯原磁化子列。允许任意晚、长度无界的例外区间，也只须选一列前缀。比如，若仅在若干 $[a_i,b_i]$ 上逐个起点成立该固定倍率的增长，而 $b_i\to\infty$、$a_i/b_i\to0$，那么取 $N_i=b_i$ 即可使用 (2)。作为量词的对照，在标量数据上令 $X_j$ 的逐步增量在 $[4^m,4^m+m)$ 为零，其余为 $1/4$。它满足 (2)，但每个固定倍率都反复遇到纯临界增长区间，且对应的两点衰减指数为 $5/4$。此例只区分条件的强弱。[旧全尾一倍率条件](../../critical-3d-ising-lorentzian/work/stieltjes-four-leg-growth.md) · [原截肢体积界 (1)](../../critical-3d-ising-lorentzian/work/strict-record-volume-bound.md)

## 在长记录间隙保留两点增量

令 $h_j$ 为边长 $2^j$ 的立方体平均自旋方差，$d_j$ 为同一平均的负四阶累积量除以 $h_j^2$，置 $x_j=3j/2+\log_2h_j$、$y_j=\log_2d_j$、$z_j=2x_j-y_j$。有 $x_j-X_j=O(1)$，$y_j\le C$，且各一步对数增量一致有界。在 $x_j-\delta j$ 的前缀最大时标 $a$ 上，从格距到 $2^a$ 有统一严格平方历史。使用两项原稿输入。第一，在全高斯反设下，任何这类 $a\to\infty$ 的联立切向都满足 $\sup_{l\ge0}\lim_a(z_{a+l}-z_a)<\infty$，常数可依切向。第二，对任意实际 $s\ge a$，有 $y_s-y_a\ge x_s-x_a-3(s-a)/2-C_\delta$。第二项容许 $s$ 及中间时标失去平方控制。[严格历史的原格体积比较](../../critical-3d-ising-lorentzian/work/strict-record-volume-bound.md) · [记录与跨尺度比较 (2)–(4)](../../critical-3d-ising-lorentzian/work/strict-record-gap-drift.md)

任取使 (1) 左侧取下极限的前缀，再抽到 $X_N/N\to\alpha$。只需讨论 $\alpha>0$。固定 $0<\delta<\alpha$，按上述所有记录切开 $[0,N)$，最后一段的右端可以是尚未回到记录的 $N$。每段 $[a,s)$ 有

$$
 x_s-x_a\le\delta(s-a)+C,\qquad
 z_s-z_a\le(3/2+\delta)(s-a)+C_\delta.                     \tag{3}
$$

第一式在完整段中由 $s-1$ 尚未超过上次记录和一步上界得到，在未完成的最后一段中直接由上次记录得到。第二式应用上一段的第二项输入。

记 $B_{N,m}$ 为长度超过 $m$ 的段的并集，其段数至多 $N/m$。先抽子列使各固定 $m$ 的长度占比和所需的增量均值收敛，令 $b=\lim_{m\to\infty}\lim_N |B_{N,m}|/N$。短段上 $\Delta z$ 的和在这两个极限下除以 $N$ 后至多零。具体地，一起平均有界增量轨道和实际记录指示，得到平稳弱极限。有正记录密度的遍历分量在一次真实记录锚的极限处应用第一项输入，遍历定理给该分量的平均 $\Delta z\le0$。完整短段的指示只读前后 $m$ 个记录指示，随 $m$ 增至双向有限距离内都见到记录的事件。平稳复返使该事件在正记录密度分量上概率一，在其余分量上概率零。未完成的短尾长度至多 $m$。这正是旧记录计数中可沿任意前缀使用的部分。[短段统计与遍历分解](../../critical-3d-ising-lorentzian/work/strict-record-gap-drift.md#有无回到记录的两部分时间)

由 $z_N-z_0\ge2X_N-O(1)$，在长段使用 (3) 的第二式，得到 $2\alpha\le(3/2+\delta)b$。在同一批长段内，保留 (3) 第一式给出的磁增量。对每个完整或截断的 $[a,s)$，

$$
 \sum_{j=a}^{s-1}u_{j,k}
 =\frac1k\sum_{l=0}^{k-1}(X_{s+l}-X_{a+l})
 \le \delta(s-a)+O(k+1).
$$

此处 $x$ 换成 $X$ 的费用在区间端点支付，故每段只花固定常数。每个长段都保留 $[1-tu_{j,k}]_+\ge1-tu_{j,k}$，余处用非负性。对固定 $k,t$ 先取前缀极限，再送 $m\to\infty$，总平均至少为 $(1-t\delta)b$。取 $t\delta<1$，再送 $\delta\downarrow0$ 给 (1)。各 $\delta$ 可独立抽取记录环境，左端的原两点平均与 $\alpha$ 已在最初的前缀上固定。

定量地，设 $q_N=N^{-1}\#\{j<N:u_{j,k}<\varepsilon\}$。单调性给 $u_{j,k}\ge-3/2$，且 $N^{-1}\sum_{j<N}u_{j,k}=X_N/N+O(k/N)$。于是 $X_N/N\ge\varepsilon-(3/2+\varepsilon)q_N-O(k/N)$。取 $t=1/\varepsilon$，(1) 的正部平均至多 $(1+3/(2\varepsilon))q_N$。全高斯因而要求

$$
 \liminf_N q_N\ \ge
 \frac{4\varepsilon^2}{(3/2+\varepsilon)(3+4\varepsilon)}.        \tag{4}
$$

连 (4) 的正阈值都达不到便已足够。举例，倍率 $2^k$ 的严格增益为每层 $1/4$ 时，长前缀中低于该门槛的层所占比例必须至少为 $1/28$。若保留实际增量和前缀净增长，直接用 (1) 更强。

## 同一前缀中的切向

仅用两点增量轨道 $\Delta X$ 就能表述 (1) 的切向后果。沿任意前缀子列得到其平稳经验极限 $\mu$，写 $v$ 为遍历分量的平均一步增量，$\alpha=\int v\,d\mu$。对每个固定 $t$，先对 $k$ 用遍历定理及有界收敛，(1) 给

$$
                    \int[1-tv]_+\,d\mu\ge 4\alpha/3 .
$$

若 $v\ge0$ 几乎处处，再令 $t\to\infty$ 得 $\mu\{v=0\}\ge4\alpha/3$。尤其只要**一份前缀经验极限**的遍历分量几乎处处都有 $v>0$，即得非高斯。这里允许正漂移任意接近零。这与在全部可能平移长窗口的轨道闭包中取最小增长指数的旧判据有不同的量词。[原尺度轨道与全闭包判据](../../critical-3d-ising-lorentzian/work/irregular-wick-amputation.md#任意轴向二点的复返分类)

若只取一个可远离前缀起点的长窗 $[a,b]$，还可精确保留其左端的四点费用。假设沿一列这样的窗口 $a\to\infty$、$L=b-a\to\infty$，每个 $j\in[a,b]$ 都具有共同的严格格距历史，即 $h_{j-l}/h_j\le C2^{(3/2-\delta)l}$ 对所有 $0\le l\le j$ 成立。全高斯时有

$$
             \limsup\frac{2(x_b-x_a)-(y_b-y_a)}{L}\le0.            \tag{5}
$$

否则有子列满足 $z_b-z_a\ge2\eta L$，$\eta>0$。在 $[a,b]$ 最小化 $z_n-\eta n$ 得 $z_{n+l}-z_n\ge\eta l$ 对 $0\le l\le b-n$ 成立。又 $z_b-z_n-\eta(b-n)\ge\eta L$，一步上界保证 $b-n\gtrsim L$。在真尺度 $n$ 处抽联立聚点就违反截肢体积界。若从窗口中有固定未来余量的左端读数，增长给 $q(2^a)\asymp h_a$ 及所需宏观壳比较时，原磁路径的一访与两访估计还给 $-y_a\le a/2-x_a+O(\log(2+a))$。因此 $2(x_b-x_a)$ 超过这个量一个正比例的 $L$ 时，(5) 与 $y_b\le C$ 已矛盾。[原路径下界与所需壳比较 (3)](../../critical-3d-ising-lorentzian/work/slow-loss-wick-record.md#真磁幅与四点费在同一段有界)

仅要求一条切向有很快的未来两点增长，仍容许四点以同样的相对速度上升。具体取旧稿构造的同空间正 Yukawa 磁核和四槽星形核中的 $P=2$。其下指数 $p_*=4/3$。第 $l$ 个周期先有长 $(1/2+o(1))l^2$ 的段，其 $x^0$ 每步增量为 $-1/2$，随后有长 $l^2$ 的低衰减段，其 $x^0,y^0$ 增量分别为 $1/2,1$。实际格块式积分的 $x,y$ 与 $x^0,y^0$ 相差统一常数。取低衰减段中走过 $\lfloor0.85l^2\rfloor$ 的位置作锚。对 $\delta=1/12$，前一段在 $x^0_j-\delta j$ 中的下降为 $(7/24+o(1))l^2$，已走过的低衰减段回升 $(0.85\cdot5/12+o(1))l^2$。历次周期末峰值最终严格递增，故该锚具有至格距的统一严格历史。其后仍有 $(0.15+o(1))l^2$ 步处在低衰减段。于同一锚的任一联立切向，任意固定 $D=2^m\ge1$ 有 $h_{j+m}/h_j$ 的极限 $H(D)\asymp D^{-1}$，而 $d_{j+m}/d_j$ 的极限 $s(D)\asymp D$，常数与 $m$ 无关。因此 $D^3H(D)^2$ 无界，$D^3H(D)^2/s(D)$ 仍有界。锚上的 $-y_j=O(l^2)=o(j)$ 甚至给出绝对尺度的次幂四点下界；它仍然容许四点花掉整个剩余窗口的增长。这个参照满足旧稿的正核与尺度比较，未实现为原 Ising 自旋律。[两种正核及真实体源积分 (6)–(7)](../../critical-3d-ising-lorentzian/work/strict-record-gap-drift.md#短树表示何时不能决定更高的最慢指数)

原临界态已有的 $\limsup X_N/N\ge0$ 不能供应 (1) 的严格反例。一个明确的原模型输入是找到固定 $k,\varepsilon$ 和一列尺度前缀，使增长失败的比例严格小于 (4)。只在单个远区间或单个两点切向上取得增长时，需用同一窗口的左端四点或前缀统计支付相对增长。

## 同一原壳上的自由面通量

可以用一个原自由盒系综给出 (4) 的单向检验。取 $R=2^j$、$K=2^k\ge2$、$L=KR\ge8$，写 $S_R=\chi_R/R^2$。对各整数 $n\in I_L=[3L/4,L]\cap\mathbb Z$，在原自由立方 $Q_n$ 的中央半面 $F_n^\circ=\{(n,u):|u|_\infty\le\lfloor n/2\rfloor\}$ 上取真实通量 $Z_n^\circ=\sum_{x\in F_n^\circ}G_{Q_n}(0,x)$。按此二点权抽终点和原源骨架 $\gamma$，独立抽关于格点面 $x_1=n+h$ 折叠的真空附面分量 $B_{n,h}$。定义

$$
 \overline F_L(h)=\frac1{|I_L|}\sum_{n\in I_L}
       Z_n^\circ\,\mathbb P_n^\circ(\gamma\cap B_{n,h}=\varnothing).
$$

对每个二幂 $1\le h\le L/8$，有无条件原格比较

$$
 \chi_L-\chi_R\ \ge\ \frac{3L^2}{16h}\,\overline F_L(h).          \tag{6}
$$

为证，固定一个横坐标 $u$ 和外层半径 $n$。令 $f_{n,h}(u)$ 为该终点的未归一避孔磁权，面窗外记零。保留避孔骨架、在余域作 GKS 扩边，再用折叠换源，得到 $0\le f_{n,h}(u)\le G(n,u)-G(n+2h,u)$ 于窗内。相同的换源表明右端在全部横坐标和正层非负。对 $L/2<b\le3L/4$ 的整数 $b$ 与 $|u|_\infty\le L/2$，沿 $b+2h\ell$ 望远镜，有

$$
 G(b,u)\ \ge\sum_{\substack{n\in I_L\\n\equiv b\pmod{2h}}}
                         f_{n,h}(u).
$$

这里所有保留的 $n$ 都不小于 $b$，末端剩余磁相关非负。固定 $n\in I_L$ 时，那 $L/4$ 个连续的 $b$ 中恰有 $L/(8h)$ 个与 $n$ 同余，因为 $2h$ 整除 $L/4$。对 $b,u$ 求和。上述薄长方体的六个轴向带号转像两两不交，全部落在 $Q_L\setminus Q_R$；各自磁质量由原态对称性相同。再用 $|I_L|\ge L/4$ 即得 (6)。这里始终在原磁腿上相加，横向 Fourier 相位或梯度的绝对值未带来常数损失。[逐终点骨架与折叠换源](../../critical-3d-ising-free-tangent/work/mirror-flux-intersection.md#临界锐性留下的磁腿) · [移动镜面和同图占时](magnetic-flux.md#独立移动真空镜面)

因此在尺度 $j$，只要某个这样的 $h$ 给出

$$
 \frac{\overline F_{KR}(h)}{h S_R}\ \ge\
   b_{K,\varepsilon}:=\frac{16(K^{3/2+\varepsilon}-1)}{3K^2},     \tag{7}
$$

原增长便有 $u_{j,k}\ge\varepsilon$。可逐个 $j$ 选择不同 $h$。若没有任何 $h$ 达标的尺度沿一列前缀所占比例严格低于 (4)，即有非高斯子列。对 $0<\varepsilon<1/2$，相对门槛 $b_{K,\varepsilon}$ 随大固定 $K$ 按 $K^{-1/2+\varepsilon}$ 衰减。每个窗只用外端的一段平均生存磁通量，费用以同一窗的 $S_R$ 计价。如果 $S_R$ 已经很小，所需的绝对避孔率也随之减小。

这个门槛也有纯二点的充分检验。记 $\ell(d)=-\log[1-G(2de_1)]$，$g_n(w)=G_{Q_n}(0,w)$，$s_n^\circ(w)=\sum_{x\in F_n^\circ}G_{Q_n}(w,x)$，定义

$$
 E_{n,h}^\circ=\frac1{Z_n^\circ}\sum_{w\in Q_n}
     \ell(n+h-w_1)\,g_n(w)s_n^\circ(w),\qquad
 \overline F_L(h)\ \ge\
       \frac1{|I_L|}\sum_{n\in I_L}Z_n^\circ e^{-E_{n,h}^\circ}.   \tag{8}
$$

确实，条件于骨架，用完整折叠分量的逐点披露，避孔率至少为 $\exp[-\sum_{w\in\gamma}\ell(n+h-w_1)]$，其中每个不同站只计一次。再加一份独立自由盒真空电流，骨架包含在并图源分量中；一次访问换源给后者在 $w$ 的占据率为 $g_n(w)s_n^\circ(w)/Z_n^\circ$。逐 $n$ 的 Jensen 即证 (8)。临界锐性和中央窗比较已给 $Z_n^\circ\ge c_\beta>0$。例如在 $I_L$ 中只须有比例 $\theta$ 的半径满足 $E_{n,h}^\circ\le A$，且 $\theta c_\beta e^{-A}\ge b_{K,\varepsilon}hS_R$，本窗便已达标。骨架本身在低费用形状上的正概率也可直接保留在 $\overline F_L$ 中。现有内区占时估计在特定历史记录上给体费用 $O(\chi_n^2/n^3)$，终端领圈及该量偏大的窗口仍需另计；DCP 的通量下界供给 $Z_n^\circ$，尚未供给式 (8) 指数的所需上界。[中央自由面通量下界 (3)](../../critical-3d-ising-free-tangent/work/mirror-flux-intersection.md#窗口内部的全尺度下界) · [体费用与终端领圈](magnetic-flux.md#小首项分支迫出的单面占时)

式 (6) 在每个固定的 $0<\beta\le\beta_c$ 同样成立。由全格两点的温度单调性，临界壳质量逐点支配该较低温度参数的壳质量。因此右端可逐窗取任一 $\beta_j\le\beta_c$ 在**整个** $I_L$ 上的 $\overline F_{L,\beta_j}(h)$，左端和 (7) 的 $S_R$ 仍用精确临界值。在剩余的 $p_*\ge6/5$ 分支，若 $(\beta_c-\beta_j)\chi_R(\beta_c)\le T$，固定 $T$ 的原热窗定理进一步给 $\chi_R(\beta_j)/\chi_R(\beta_c)\to1$。故用同温 $\chi_R(\beta_j)/R^2$ 检验 (7) 时，只需给右侧门槛留一个固定的正相对余量。这种换温只比较最终的壳质量，不要求折叠差随温度单调。[同一原临界规范的热窗 (1)](../../critical-3d-ising-free-tangent/work/thermal-window-rigidity.md)
