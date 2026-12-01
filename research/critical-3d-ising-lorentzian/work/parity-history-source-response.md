# 仅用四副本乘积历史预测四枚磁源

在有限零场自由图的四份独立原自旋上，写 $T_z=\prod_{j=1}^4\sigma_z^{(j)}$，$M_i=\sum_x f_i(x)\sigma_x$ 为四个非负磁源，$X=\prod_i M_i^{(i)}$，$U=-\kappa_4(M_1,M_2,M_3,M_4)/2$。对格点窗 $D$ 记 $A_D=E|E[X\mid T_D]|$，$T_D$ 在此表示 $D$ 内各点的完整记录，单个字符另写 $\chi_J(T)=\prod_{z\in J}T_z$。正交 Hadamard 四盘积 $Q$ 的测度 $\mu(dt)=E[Q\mathbf1_{T\in dt}]$ 非负，质量 $U/2$，且 $E[X\mathbf1_{T\in dt}]=\mu(-dt)-\mu(dt)$，故 $A_D\le U$。以下的有限图恒等式适用于任意 $D$，包括未来半空间内的有限窗。[四副本预测不等式](four-replica-prediction.md) · [有限能四磁态与未来乘积历史](local-parity-lorentz-response.md)

## 实际四源分量给出的全部偶字符

先取固定外端 $S=(1,2,3,4)$。令 $g(J)=\langle\sigma_J\rangle$，每个外标记出现一次后按 $f_i$ 求和即可恢复平滑端。对任一偶集合 $J$，包括空集，将每份原自旋的期望改为有符号偶泛函 $\langle\,\cdot\,\sigma_J\rangle/g(J)$。对四份同样的偶泛函，Hadamard 四盘积的展开等于单份四阶累积量的负四分之一，和无插入时完全相同。乘回四份 $g(J)$ 即得

$$
 \widehat\mu(J)=\tfrac14 g(J)^2
 \bigg[\sum_{ij\mid kl}g(ij\triangle J)g(kl\triangle J)
                   -g(J)g(S\triangle J)\bigg].                       \tag{1}
$$

(1) 是多项式恒等式。若有限自由图不连通而 $g(J)=0$，外盘分配为 $4$ 或 $2+2$ 时至少有两份原副本只含 $J$，等式亦成立。

在原 $S,0$ 两整数电流总图中给每个实际分量独立贴公平符号 $\epsilon_C$。四端同簇的未归一质量为 $U$。记所在条件律为 $P_*$。若四端分裂为 $\pi=ij\mid kl$ 两个实际分量，记质量及条件律为 $w_\pi,P_\pi$。分别定义事件 $E_0(J)$ 和 $E_\pi(J)$，前者要求 $J$ 在每个分量中均有偶数个标记，后者要求 $J$ 在两枚外源分量中均为奇、在其余分量中均为偶。原换色引理给出

$$
 \boxed{\quad
 \widehat\mu(J)=\tfrac12 g(J)^2
       \left[ U P_*(E_0(J))+\sum_{\pi} w_\pi P_\pi(E_\pi(J))\right].
 \quad}                                                               \tag{2}
$$

确实，(1) 括号是符号积 $\epsilon_J$ 乘 $\sum_{ij\mid kl}\epsilon_i\epsilon_j-1$ 的未归一均值。四端同簇时后者等于 $2$。分裂时它等于两枚外源分量的符号乘积的两倍。对实际分量符号积分正好给出 (2)。这一步保留了 $J$ 在中性分量上的约束。奇 $J$ 则已有 $\widehat\mu(J)=-\frac12\prod_i\langle M_i\sigma_J\rangle$。[实际分量赋号与两标记换源](connected-current-pair-occupation.md#四个外端的一色换源及危险平方的抵消) · [奇字符](four-replica-prediction.md#条件于四份振幅的正测度)

例如对任意实奇函数 $L(T_D)$，设 $a=|E[XL]|$、$B=2\int L^2\,d\mu$。则

$$
 A_D\ge a^2/B .                                                       \tag{3}
$$

这是对 $|E[X\mathbf1_{T\in dt}]|\le\mu(dt)+\mu(-dt)$ 使用 Cauchy–Schwarz 的结果。若 $a>0$，实际可取 $b(T_D)=\operatorname{clip}(L/(2B/a),-1,1)$，视 $E[XL]$ 的符号整体乘 $\pm1$。因为 $|x-\operatorname{clip}(x,-M,M)|\le x^2/M$，有 $E[Xb]\ge a^2/(4B)$。(2) 对 $\chi_J$ 展开计算这个 $B$ 时只需偶集合。于是一个具体的充分判据是在无界尺度找到奇函数 $L$，使 $|E[XL]|^2/B\ge c>0$；读数的截断直接发生在可观测历史上。

## 一整盒真实未来格点

取 $D$ 为未来一固定三维开盒的格胞，$N=|D|\asymp R^3$。磁盘取[有限能试验](local-parity-lorentz-response.md)的归一化，在窗内 $c\sqrt h\le F_i(z)=\langle M_i\sigma_z\rangle\le C\sqrt h$，四盘的原方差有统一上界。取 $L=N^{-1/2}\sum_{z\in D}T_z$ 和 $r=\sqrt N h^2$，有 $c r\le E[XL]\le C r$。

在正则 $q(R)=R^{-p}\ell(R)$、$1<p<3/2$ 分支，记 $G_{zw}=g(z,w)$，(2) 的两点核满足

$$
  0\le 2\widehat\mu(\{z\}\triangle\{w\})
      \le C[U G_{zw}^4+hG_{zw}^3+h^2G_{zw}^2] .                      \tag{4}
$$

具体地，两枚外源簇各含一个格点的未归一质量由四条相应的 $F_i$ 相乘上盖，调换两点同样成立。四端同簇时，两点同在某个中性分量的项为 $U E_*G_{H-K_*}(z,w)^2\le U G_{zw}^2$。两点都在 $K_*$ 的未归一质量由[真实两访上界 (6)](connected-current-pair-occupation.md#四个外端的一色换源及危险平方的抵消)支付。其中 $U(S\setminus i,w)\le C\sqrt h$，混合少端缺口 $U(i,j,z,w)\le F_i(z)F_j(w)\le Ch$，两者都用原任一配对接通率至多一。故这项至多 $C(hG_{zw}+h^2)$。最后乘入 (2) 的 $G_{zw}^2$。相同格点也包含在内。这里未要求这四枚指定磁盘本身的缺口与宽体源缺口相当。

该正则分支 $\sup_z\sum_w G_{zw}^3<\infty$，而 $\sup_{z\in D}\sum_{w\in D}G_{zw}^2\le C N h^2$，后者用 $p<3/2$ 的 Potter 上盖作壳求和。对 (4) 求和，(3) 给出

$$
 B\le C(U+h+r^2),\qquad A_D\ge c\frac{r^2}{U+h+r^2} .               \tag{5}
$$

另有只依赖三维红外界的显式读数。在原四副本上，对所有 $m\ge1$，

$$
       \|L\|_{2m}\le C m^2,\qquad
       A_D\ge \frac{c r}{[1+\log^+(1/r)]^2}.                        \tag{6}
$$

为证第一式，对 $2m$ 个位置的单副本偶矩以 $(2m-1)!!$ 枚 Wick 配对上盖。四副本的矩是其四次幂，用 $(\sum_{\pi}v_\pi)^4\le ((2m-1)!!)^3\sum_\pi v_\pi^4$。每一固定配对的格点和不超过 $(C N)^m$，因为红外界使 $\sup_z\sum_{w}G_{zw}^4<\infty$，同格点亦计入。乘 $N^{-m}$ 并取 $2m$ 次根即得。因此 $P(|L|>t)\le C e^{-c\sqrt t}$。又 $\|X\|_2\le C$，对 $M=C_0[1+\log^+(1/r)]^2$，充分大固定 $C_0$ 保证 $E[|XL|\mathbf1_{|L|>M}]\le c r/2$，这里 $c$ 是 $E[XL]/r$ 的下界。取 $b=\operatorname{clip}(L/M,-1,1)$ 即得 (6)。在这支尺度上 $r\to0$，(5)–(6) 所得的宏观预测优势都还可趋零。

## 确定稀疏网格的全次数预测

在任一事先给定的 $D$ 上，令 $k=|D|$。对于 $|J|$ 奇数写 $c_J=\prod_i\langle M_i\sigma_J\rangle$，并设 $\eta_z$ 为独立公平符号。对签名测度直接作均匀 Walsh 展开时，真实 $T_D$ 原子概率的分母在其一范数中精确消去，故

$$
 A_D=E_\eta\left|\sum_{\substack{J\subset D\\ |J|\ {\rm odd}}}
                                      c_J\chi_J(\eta)\right| .       \tag{7}
$$

写 $s_m=\max_{z\in D,\, W\subset D,\, |W|\le m}
\sum_{w\in W\setminus\{z\}}G_{zw}$，$\Lambda_D=\max_{2\le m\le k}(k/m)^{1/4}s_m$，$k=1$ 时取零。只要 $F_i(z)\le C\sqrt h$ 且 $\Lambda_D$ 至多某个足够小的常数，有

$$
    \sum_{\substack{J\subset D\\ |J|\ge3,\ |J|\ {\rm odd}}}
                        c_J^2\le C k h^4\Lambda_D^8 .                 \tag{8}
$$

对 $|J|=m$ 的一枚单副本，先用 Wick 上盖把一条磁源腿接到 $J$ 中某个点。余下 $m-1$ 个不同点依次取首点，与各可用点配对；每步的全部边权和至多 $s_m$。故单副本至多 $Cm\sqrt h\,s_m^{(m-1)/2}$。四份相乘再平方，乘 $\binom{k}{m}\le k(e k/m)^{m-1}$ 即得第 $m$ 层至多 $C k h^4 m^8(e\Lambda_D^4)^{m-1}$。奇数层从 $m=3$ 求和得 (8)。

当各 $F_i(z)\ge c\sqrt h$ 时，均匀符号下 $V_1=\sum_{z\in D}c_{\{z\}}\eta_z$ 的一范数由 Khintchine 不等式在 $c'\sqrt k h^2$ 与 $C'\sqrt k h^2$ 之间。(8) 使其余字符的一范数至多 $C\sqrt k h^2\Lambda_D^4$。因而得到双向的全次数结论

$$
    c''\sqrt k h^2 \le E\!\left[X\,
                   \operatorname{sgn}\!\left(\sum_{z\in D}c_{\{z\}}T_z\right)\right]
                 \le A_D\le C''\sqrt k h^2 .                         \tag{9}
$$

等号处的任意判号均可。若取不加权的普通多数票也有同一下界，因为对均匀符号每个 $\eta_z$ 与普通多数票的相关相同，且其和等于 $E|\sum_z\eta_z|\asymp\sqrt k$。这是对全套实际符号的判号，下界不涉及给出辅助几何。

例如从同一固定宏观窗取间距 $\asymp R k^{-1/3}$ 的准均匀网格，假设 $G_{zw}\le C h[R/|z-w|]^{a}$，$a<9/4$，覆盖上述正则分支。在任一格点周围，按距离排序后第 $j$ 枚其它网格点距至少 $cR(j/k)^{1/3}$，故 $s_m\le Ch k^{a/3}m^{1-a/3}$，从而 $\Lambda_D\le C k h$。对 $k\le c_0/h$，式 (9) 在一整套同时读取的格点上成立。它给 $k\asymp1/h$ 的读数 $\asymp h^{3/2}$，仍低于有限能态所需的常数。

对单个事先位置任意的奇字符还有不依赖几何的界。对奇集 $J$ 及一个真实磁端 $x$，在 $x\triangle J,0$ 总图中其源分量至少包含 $J$ 的一枚标记，分配该标记并换源给 $\langle\sigma_x\sigma_J\rangle\le\sum_{z\in J}G(x,z)g(J\setminus z)$。若 $x\in J$，$z=x$ 一项自身足够。在立方二分格把 $J\setminus z$ 较多的一侧全部给定补图后积分，每个条件均值绝对值至多 $q=\tanh(6\beta_c)<1$。这给出 $c_J\le C h^2 |J|^4 q^{2(|J|-1)}$，只要求 $\sup_{z\in J}F_i(z)\le C\sqrt h$。故即使与实际 $T$ 独立的辅助几何能在全格选择一枚奇字符，其直接响应仍至多 $Ch^2$。

## 位置可随真实历史改变的全格查询

同一历史也可自己决定下一枚观测位置。固定深度 $k$ 的确定决策树，$z_j$ 由先前 $j-1$ 枚报告决定，每条路径上的位置互异。备选位置允许取自整个 $D_{\rm all}$，可远多于 $k$。令 $Y_j=T_{z_j}$，并设窗内所有可用位置均满足 $c\sqrt h\le F_i(z)\le C\sqrt h$。对一条走满的路径，按其 $k$ 枚实际读取位置计算上节的 $s_m$。假设每条路径上

$$
      \max_{2\le m\le k}(k/m)^{1/2}s_m\le\lambda                     \tag{10}
$$

且 $\lambda$ 为充分小的常数。则由真实记录自己选点的任一策略仍满足

$$
 c'\sqrt k h^2\le
 E\!\left[X\,\operatorname{sgn}\!\left(\sum_{j=1}^k Y_j\right)\right]
 \le E|E[X\mid Y_1,\ldots,Y_k]|\le C'\sqrt k h^2 .                 \tag{11}
$$

将同一棵树喂以独立公平符号 $\eta_1,\ldots,\eta_k$。对每一条路径 $\eta$，真实叶事件只是该路径各点的符号已指定，其指示函数等于 $2^{-k}\prod_j(1+\eta_j T_{z_j})$。因此对公平叶测度的签名密度可以逐个最大指标展开为鞅和

$$
  D_k=\sum_{j=1}^k \eta_j
       \sum_{\substack{I\subset[j-1]\\ |I|\ {\rm even}}}
              c_{\{z_j\}\cup\{z_\ell:\ell\in I\}}\prod_{\ell\in I}\eta_\ell .
                                                                         \tag{12}
$$

每个 $\eta_j$ 前的系数仅读到 $\eta_{j-1}$。对 $m=|I|+1\ge3$，上节逐点 Wick 配对给每项系数上界 $Ch^2 m^4 s_m^{2(m-1)}$。固定 $j$ 的选项数至多 $(e k/(m-1))^{m-1}$。由 (10)，该增量除去 $I=\varnothing$ 后的系数绝对值至多 $Ch^2\lambda^4$。各个 $j$ 的这些鞅差正交，故所有余项合计的公平二范数至多 $C\sqrt k h^2\lambda^4$。主项 $\sum_j c_{\{z_j\}}\eta_j$ 的二范数至多 $C\sqrt k h^2$。

对普通多数票 $b(\eta)=\operatorname{sgn}(\sum_j\eta_j)$，给定过去、平均独立未来，可知 $E_\eta[\eta_j b(\eta)\mid \eta_{<j}]\ge0$。乘入可预测系数 $c_{\{z_j\}}\ge c h^2$ 后求和，得到主项对 $b$ 的均值至少 $c h^2 E_\eta|\sum_j\eta_j|\ge c'\sqrt k h^2$。与余项合并即证 (11)。独立随机种子可以先条件固定。对于至多 $k$ 步的停止树，若所有前缀满足同一行和界，(12) 只需把每次增量乘可预测的继续标记，(11) 的上界仍成立。

在严格正则 $p<3/2$ 分支，预选 $p<a<3/2$，使用 $G_{zw}\le Ch(R/|z-w|)^a$。若每条路径上新位置距此前各位置均至少 $cR k^{-1/3}$，格点装球计数给 $s_m\le Ch k^{a/3}m^{1-a/3}$。由于 $1/2-a/3>0$，(10) 左侧至多 $Ckh$。因此在 $k\le c_0/h$ 时，(11) 控制包括自适应移动、每步可能位置远多于 $k$ 的所有这种试验。这里的几何约束可以逐路径检验；发现很多互相贴近的格点后在其中连读的策略需要另外估计。
