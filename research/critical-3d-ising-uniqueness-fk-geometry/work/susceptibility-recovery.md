# 磁化率低谷后的增长与白噪声到 Coulomb 的伸缩

采用相邻单元后来核对的[原格平面删键估计](../../critical-3d-ising-uniqueness-source-flow/work/separator-scale-rigidity.md)，所有充分大尺度都有 $\chi_R\ge cR^{3/2}$、$G(Re_1)\ge cR^{-3/2}$。再采用[逐尺度振幅定理](../../critical-3d-ising-uniqueness-source-flow/work/all-scale-marginal-amplitude.md)，这两个边际振幅均趋于无穷。因此本文关于更深低谷的结论记录了只用反射与滑动界时的条件推论；在上述仓内输入下，其前提已从三维原模型排除。

取三维最近邻临界自由 Ising 态。写 $\chi_n=\sum_{|x|_\infty\le n}G(x)$、$g_k=G(ke_1)$，$u,D$ 是 $\log\chi_n/\log n$ 的下、上极限。首先，在全部实半径上有严格的绝对振幅改进
\[
                    \frac{\chi_n}{n^{4/3}}\longrightarrow\infty .
                                                                            \tag{1}
\]
这仍容许下增长指数等于 $4/3$。若达到已有约束的边缘 $u=2D/(2D-1)<3/2$，且 $\chi_n=n^{u+o(1)}$，则低增长半径之前与之后的两个**等长对数区间**分别选出白噪声和 Coulomb 高斯自由场。另在幂上包络和低谷幂振幅均有常数控制时，低谷处的每枚场切线本身都由短距的白噪声伸缩至长距的 Coulomb 场。

## 原点簇质量的滑动界

置 $A_n=\chi_n/n^2$、$B_n=\sum_{k\le n}k g_k$；这里 $B$ 只表示轴上的加权两点和。原格点 MMS、红外与滑动磁化率估计给
\[
  g_k\le C\chi_k/k^3,\quad \sum_{k\le n}k^2g_k\le C\chi_n,\quad
  k g_k\le C,\qquad A_n\le C A_t\quad(n\ge t\ge1).
\]
使用三维的反射下界，固定倍数的半径可用滑动估计吸收，
\[
       1\le C g_{\lfloor n/4\rfloor}(\chi_n+nB_n)
          \le C(\chi_n^2/n^3+\chi_n B_n/n^2).                               \tag{2}
\]
[定理 1.3 证明中的反射组合界](https://arxiv.org/abs/2404.05700) · [Aizenman–Duminil-Copin 定理 5.6，精确滑动界 (5.24)](https://arxiv.org/abs/1912.07973) · [原模型滑动比较](fk-response-law.md) · [磁化率上下指数约束](susceptibility-excursion.md)

对 $1\le t\le n$，$k\ge t$ 时 $k g_k\le C A_t$。把 $B_n$ 按 $t$ 和 $m$ 分段，前段至多 $Ct$，中段至多 $C A_t m$，后段至多 $C\chi_n/m$。取 $m=\sqrt{\chi_n/A_t}$，有
\[
                  B_n\le C\big(t+\sqrt{A_t\chi_n}\big).                     \tag{3}
\]
因 $\chi_n\ge\chi_t$，$m\ge t$；若 $m>n$ 直接用前两段。假如 (1) 失败，取一列 $\chi_n\le K n^{4/3}$。这使 $A_n\to0$ 沿该列成立，滑动界随即给出 $A_t\to0$ 沿**所有** $t\to\infty$ 成立。在 (2) 中代入 (3)，先固定 $t$ 让 $n$ 沿该列趋于无穷，得到 $1\le C K^{3/2}\sqrt{A_t}$。再让 $t\to\infty$ 即矛盾。

(3) 也给显式的有限半径关系
\[
          (\chi_n/n^{4/3})^3 A_t\ge c,\qquad 1\le t\le\sqrt n .              \tag{4}
\]
确实，(2) 右边至多常数倍的 $\chi_n^2/n^3+t\chi_n/n^2+\sqrt{A_t}\chi_n^{3/2}/n^2$。若前两项任一超过一固定小常数，则 $\chi_n\ge c' n^{3/2}$；已有 $\chi_t\ge c''t^{4/3}$ 使此时 (4) 成立。否则第三项必有正下界，平方即得 (4)。

相同分支讨论给 $n^2 g_n\to\infty$。若 $A_n\to0$，则 $kg_k\to0$、$B_n=o(n)$，由 (2) 的第一步在半径 $4n$ 处得到结论。若 $\limsup A_n>0$，滑动界给 $\chi_n\ge c n^2$。在 $[n,Ln]$ 取充分大的固定 $L$，环带的磁化率至少 $c_L n^2$，其中各点两点函数至多 $g_n$，故 $g_n\ge c'_L/n$。MMS 将 $|x|^2G(x)\to\infty$ 传到所有方向。此处仅使用较弱的点态结论。

## 等长对数区间的恢复

现在设 $u=2D/(2D-1)<3/2$，取 $\chi_n=n^{u+o(1)}$。原模型的 $4/3\le u\le D\le2$ 使 $D>3/2$。由 (2) 与先前的分段估计 $B_n\le C_\delta\chi_n^{1-1/(D+\delta)}$，在这列上
\[
 B_n=n^{2-u+o(1)} .
\]
对每个 $m\ge n$，
\[
       B_m\le B_n+C m A_n,qquad \chi_m\le C (m/n)^2\chi_n.
\]
所以在 $n\le m\le n^{4-2u}$ 上 $B_m\le n^{2-u+o(1)}$。将 (2) 用在 $m$，或者 $\chi_m\ge c m^{3/2}$，或者 $\chi_m\ge c m^2/B_m$。由于 $m^{1/2}\le n^{2-u}$，与上界合起来得到一致的两侧估计
\[
             \chi_m=m^2 n^{u-2+o(1)},\qquad n\le m\le n^{4-2u}.              \tag{5}
\]
误差 $o(1)$ 在指数 $n$ 上，对整个区间一致。(2) 在 $4m$ 给轴上两点的相应下界：当 $m\le n^{4-2u}$，$B_{4m}\le n^{2-u+o(1)}$，$\chi_{4m}/m\le C m A_n\le n^{2-u+o(1)}$。由 MMS 和滑动界也有 $m g_m\le C A_n$，遂得 $m g_m=n^{u-2+o(1)}$，固定倍率及方向变动不影响该指数。

令 $\lambda=3-2u>0$。在 $[n^{1-\lambda},n]$ 中，[低谷前的区间选择](susceptibility-excursion.md)给以相对频率趋一选出纯接触协方差、规范白噪声及确定的纯小簇剩余协方差；其转折半径为 $n^{2u-2+o(1)}$，替换为 $n^{1-\lambda}$ 至多改动 $o(\log n)$ 个二进尺度。在 $[n,n^{1+\lambda}]$，(5) 给平均对数增长率二。对任一二进尺度经验极限，场律上的连续函数 $J(P)=\log_2 v_P(2)-3$（$v_P$ 为参考窗方差比）都满足 $J\le2$；等号强制没有接触项且全部 Yukawa 谱在质量零处，规范场为 Coulomb 高斯自由场。故第二段以相对频率趋一选出这枚场。两段按长度加权得
\[
   [n^{2u-2},n^{4-2u}]\ \text{中的场律对数经验极限}
             =\tfrac12\delta_{\rm white}+\tfrac12\delta_{\rm Coulomb}.         \tag{6}
\]
这里经验分布作用于完整的场律。取各个固定对数容差检验弱距离即得分段的频率陈述。实际窗方差比与 $\chi$ 比较只给区间首尾有界误差，除以区间长度便消失。连续对数平均可对二进格网相位积分得到。[最大增长时的谱选择](susceptibility-excursion.md) · [Coulomb 协方差的场识别](spectral-band-selection.md) 特别地，$u=4/3$ 时 $D=2$，从固定半径至 $n^{4/3}$ 的经验权重为 $3/4$ Coulomb 和 $1/4$ 白噪声。

不同低谷位置也受约束。若还有 $m>n$、$\chi_m=m^{u+o(1)}$，且 $\log m/\log n\to a\in(1,\infty)$，则
\[
                    D<2,\qquad a\ge (D-1)/(2-D).                            \tag{7}
\]
由低谷前的半径选择，在 $r=m^{u/D+o(1)}$ 时 $\chi_r=m^{u+o(1)}$。当 $a>1$，此值严格大于 $\chi_n$，故 $r>n$。滑动上界给 $m^{u+o(1)}\le C r^2 n^{u-2+o(1)}$，取对数并代入 $u=2D/(2D-1)$ 即得。特别在 $u=4/3$ 处，两列低谷的对数半径之比不能趋于严格介于一和无穷的数。这容许 $m=n^{1+o(1)}$ 的成组低谷。

## 振幅有界时低谷本身的场切线

令 $3/2<D<2$、$u=2D/(2D-1)$，再假设存在常数 $K$ 使所有 $k$ 有 $\chi_k\le Kk^D$ 且所考察一列 $n$ 有 $\chi_n\le K n^u$。则该列每枚场切线 $P$ 的相对位移二点测度有严格正的接触原子及严格正的零质量谱原子。两者的大小下界由 $K,D$ 和归一化窗控制。这时固定同一枚 $P$ 考察进一步伸缩，沿所有 $h\downarrow0$ 的场极限为规范白噪声，沿所有 $h\uparrow\infty$ 的场极限为规范 Coulomb 高斯自由场。

有常数上包络时，分段估计直接给 $B_k\le C_K\chi_k^{1-1/D}$。因 $2u<3$，(2) 在低谷给 $B_n\ge c_K n^{2-u}$。取 $r=\lceil L n^{u/D}\rceil$，充分大的固定 $L$ 使 $B_n-B_r\le C\chi_n/r\le (c_K/2)n^{2-u}$；这里 $u-u/D=2-u$。由 $B_r$ 的上界可得 $\chi_r\ge c'_K n^u$。所以 $r/n\to0$，且 $\chi_r/\chi_n$ 有正下界。在相对位移测度 $b_n^2 n^3\sum_zG(z)\delta_{z/n}$ 的每个子列极限中，原点必保留正质量：用任意固定小闭球包住所述 $r$ 球，再令其半径减至零即可。这就是参考窗归一化下 $P$ 协方差的接触项；从格点和到平移方向积分可用紧支源自相关的 Riemann 和。

固定任意 $t>0$ 并取 $m=\lfloor tn\rfloor$。现在 $B_{4m}\le B_n+O_t(n^{u-1})\le C_K n^{2-u}+O_t(n^{u-1})$，当 $4m<n$ 用 $B_{4m}\le B_n$ 即可。$\chi_{4m}/m=O_t(n^{u-1})$，因为半径比固定。$u-1<2-u$ 使这两个带 $t$ 的误差除以 $n^{2-u}$ 后消失。用反射界在半径 $4m$ 给
\[
           \liminf_{n\to\infty}\frac{n^3 g_{\lfloor tn\rfloor}}{\chi_n}
                             \ge c_K/t,\qquad 0<t<\infty .                   \tag{8}
\]
常数与 $t$ 无关。按 MMS，在半径 $t$ 至 $2t$ 的宏观壳内全部 $z$ 都可用轴上 $\lfloor Ctn\rfloor$ 的值从下盖；测试正源后 (8) 将壳内的协方差核从下盖为 $c'_K/t$（体积元取通常的相对位移 Lebesgue 测度）。

写极限径向核为 $c_0\delta_0+F(|x|)/|x|$，$F$ 为非负递减的 Yukawa 谱 Laplace 变换，则前两段分别给出 $c_0>0$ 和 $F(t)\ge c''_K$ 对全部 $t>0$ 成立。于是 $F(\infty)>0$，按单调极限即为质量零处的谱权重。对 $h\downarrow0$，由相对位移测度局部有限性，接触项在进一步伸缩并按其实际方差归一后独自留下。对 $h\uparrow\infty$，$F(h|z|)\to F(\infty)$，$h\ge1$ 时可用可积的局部上盖 $F(|z|)/|z|$，接触项在 $h^{-5}$ 的窗方差单位下趋零。由这两个协方差分支的完整场识别及紧性即得所称整段短距、长距极限。短距极限的 FK 几何也只有确定的白噪声剩余协方差。以上振幅假设已由篇首的原格平面估计排除。

## 轴上两点低谷的几何后果

记 $p^+=\limsup(-\log g_n)/\log n$。有
\[
                   p^+\le D\min\{1,(3-u)/u\}.                              \tag{9}
\]
更具体地，在 $g_n=n^{-p+o(1)}$ 的一列上，取子列使 $\chi_n=n^{c+o(1)}$。则
\[
 c\ge\frac{(p-1)D}{D-1},\qquad
 \chi_m=n^{c+o(1)}\quad
       \big(n\le m\le n^{(c+p)/3},\ c+p>3\big).                            \tag{10}
\]
所以当 $p>(4D-3)/(2D-1)$，轴上两点函数的低谷**单独**就迫使临界原模型出现白噪声切线，且其 FK 极限几何为确定的白噪声剩余协方差。在 (10) 的整个区间上，按 $dm/m$ 均匀取尺度时，这种场与几何的联合极限具有概率一。

证明中用 MMS 将壳上的两点函数从上盖为 $g_{|x|_\infty}$。从而 $\chi_k\le C k B_k$，而 (2) 在 $4n$ 结合固定尺度比的磁化率比较给
\[
 1\le C n g_n B_{4n}
   \le C_\delta n g_n\chi_n^{1-1/(D+\delta)},\qquad \delta>0 .
\]
取对数、再令 $\delta\downarrow0$ 即得 (10) 的首式和 $p\le D$。另外 MMS 直接给 $\chi_m\le\chi_n+C m^3 g_n$，由此得到 (10) 的第二式，误差对所取区间一致。若 $c+p>3$，在上端取绝对下指数有 $u\le 3c/(c+p)$，故 $p\le c(3-u)/u\le D(3-u)/u$；若 $c+p\le3$，直接有 $p\le3-c\le3-u$。这就证明了 (9)。所给严格阈值保证 $c+p>3$。在这个多项式宽的区间取伸缩经验测度，增长均值为零；非负磁化率增长、场伸缩不变性和已有的零增长切线识别使该测度集中在规范白噪声。其 FK 结论由原模型白噪声几何的唯一性得出。[伸缩经验测度与端点场](susceptibility-excursion.md)

特别地，若 $p^+=2$，取 $g_n=n^{-2+o(1)}$ 的任意一列。(10) 迫使 $D=c=2$。从 $1$ 至 $n$ 的对数经验测度由最大增长率选出 Coulomb 高斯自由场；从 $n$ 至 $n^{4/3}$ 的经验测度由 (10) 选出白噪声。因此截至 $n^{4/3}$ 的磁场对数经验律中，两个场的权重分别为 $3/4$ 和 $1/4$。这里的触发条件完全由轴上两点函数给出。

还有一个不需幂次余量的判据。若 $\liminf n^{3/2}g_n=0$，伸缩系统存在两枚真实场切线，其长、短距磁化率指数分别同时 $\le1$ 和同时 $\ge3/2$，两枚场律局部互奇异。只需扩展已有磁化率低谷论证的慢分支。若所有不变测度的增长均值均大于 $1$，紧性与有限块平均给出一致的超线性滑动下界 $\chi_m/\chi_k\ge c(m/k)^{1+\epsilon}$（$m\ge k$ 足够大）。这时 $B_m\le C\chi_m/m$，按二进环带求和即可；代入 (2) 有 $\chi_m\ge c' m^{3/2}$。取固定大 $L$ 使 $\chi_{Ln}\ge2\chi_n$，MMS 环带上盖给 $C_L n^3g_n\ge\chi_{Ln}-\chi_n\ge\chi_n$，与所给下极限矛盾。故最小平均值至多为 $1$，再取遍历分量。快分支仍由 $D\ge3/2$ 的前缀对数经验律产生；两枚场的双向指数及局部互奇异性沿用先前的遍历切线识别。[双向指数与局部互奇异判据](susceptibility-excursion.md)
