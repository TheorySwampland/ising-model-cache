# 二次增长的损失与临界场、亚临界温差

以下采用[热估计](thermal-bubble.md)与[尺度经验分布](logarithmic-selection.md)的记号。令 $R_j=2^j$，$H_j=\chi_{R_j}$，$D_j=3-\mathbb E X_{1/R_j}(\psi)^4$。用实际亚临界磁化率 $X(\beta)$ 定义唯一的 $t_j>0$，使 $X(\beta_c-t_j)=aH_j$，其中 $a>0$ 是热估计中固定的小常数，$j$ 取足够大。原格距前缀满足
\[
 \boxed{\quad\sum_{j=j_0}^{N}\!\left[D_j+
 \min\{1,(t_jH_j)^{-2}\}\right]
 \le C\left[1+\log\frac{C_0 4^N}{H_N}\right].\quad}                 \tag{1}
\]
取 $C_0$ 足够大使对数非负。约束来自端点实际磁化率，允许中间的局部指数和四阶缺口振荡。

例如若 $X(\beta_c-t)\le K t^{-1}[\log(e/t)]^\alpha$ 于全部充分小 $t$，$0\le\alpha<1/2$，则
\[
 \chi_R\le C R^2\exp[-c_\alpha(1+K)^{-2}
                          (\log R)^{1-2\alpha}] .                      \tag{2}
\]
这在 $\alpha=0$ 给出上增长指数与二之间的正间隔。已有[原二点的无条件对数上界](https://github.com/TheorySwampland/ising-model-cache/blob/2eae9725b005946878258d98bf6e1e145c62e891/research/critical-3d-ising-lorentzian/work/running-magnetic-amplitude.md)适用于更一般的情形；(2) 的增量是给定亚临界偏离单极点的速度后，对原临界二点质量的定量约束。

## 有限前缀

上述已有磁振幅稿的式 (1)、(3)、(4) 提供一个正序列
\[
 v_j=\int(1+4^j t)^{-1}\nu_0(dt)+2^{-j/2},\qquad
 v_j/4\le v_{j+1}\le v_j ,
\]
其中 $\nu_0$ 为原格磁谱。令 $P_j=R_j^{-5}\operatorname{Var}(\sum_x\psi(x/R_j)\sigma_x)$，则
\[
 P_j\asymp H_j/4^j,\qquad
 c(v_j-2^{-j/2})-C2^{-j}\le P_j\le C v_j,
 \qquad\sum_{j=m}^{n} D_j(P_j/v_j)^2
       \le C[1+\log(v_m/v_{n+1})].                                  \tag{3}
\]
源 $\psi$ 固定。这一原格区间不等式使用实际 Ising 四阶与反射正性。

取固定 $3/2<q<2$，以 $s_j=\log_2(4^jv_j)$ 选取 $s_j-qj$ 的严格纪录。相邻增量 $0\le s_{j+1}-s_j\le2$，故截至 $N$ 的非纪录时刻总数至多
\[
 C+\frac{2N-s_N+s_0}{2-q}= C+\frac{\log_2(v_0/v_N)}{2-q}.
\]
确实每次纪录最多把历史最大值提高 $2-q$，总提高至少 $s_N-qN-s_0$。在每个充分大的纪录时刻，$4^jv_j\ge c2^{qj}$，于是 $2^{-j/2}=o(v_j)$，式 (3) 使 $P_j\asymp v_j$。对任意 $i\le j$，同一纪录给 $H_i/H_j\le C2^{-q(j-i)}$，因为分子至多 $C4^iv_i$，分母至少 $c4^jv_j$。因此[热估计的环带求和及 (3)、(7)](thermal-bubble.md)在这些时刻给 $B_{R_j}\le C H_j^2/R_j^3$ 与 $t_jH_j\sqrt{D_j}\ge c$。纪录时刻的 (1) 左边由 (3) 收费，非纪录时刻用 $D_j\le3$ 和计数上界。最后 $H_N\le C4^Nv_N$ 且 $v_{N+1}\ge v_N/4$，证明 (1)。

零场亚临界四点配对上界给 $X'(\beta)\le6 X(\beta)^2$，积分至 $\beta_c$ 得 $X(\beta_c-t)\ge1/(6t)$。因此 $t_j\ge1/(6aH_j)$，且普通红外界给 $\log(e/t_j)\le C(1+j)$。在 (2) 的假设下，$t_jH_j\le C K(1+j)^\alpha$。将相应下界代入 (1) 并求和，得到 (2) 在二次幂半径的结论。用磁化率的单调性补齐全部实半径；常数可吸收有限初始段。

## 每条实际切线上的区间预算

记 $T=\mathcal R_2$，$D(\mu)=-\kappa_{4,\mu}(X(\psi))$，$V_\mu(r)=\operatorname{Var}_\mu X(\psi_r)$。任意原场切线 $\mu$ 与每个整数 $k\ge1$ 都满足
\[
 \sum_{j=0}^{k-1}D(T^j\mu)\le
 C\left[1+\log\frac{2^{5k}}{V_\mu(2^k)}\right].                  \tag{4}
\]
常数对切线和区间长度一致；以 $T^m\mu$ 为起点即可平移区间。

先取 dyadic 切线 $\nu$。若它高斯，各项均为零。若非高斯，由[单窗四阶检测](stationary-fourth.md)有 $D(\nu)>0$。沿定义这条切线的子列 $R_{n_l}$，由[原格光滑窗上界 (1)](https://github.com/TheorySwampland/research-atlas-cache/blob/dcf2aad2092154c1f12017b6d33cacfbf773da66/problem/0013-three-dimensional-ising-limit/attempt/20261207-gap-audit/work/window-bubble-bound.md) 的 $D_n\le C(H_n^2/R_n^3)/(1+\log B_{R_n})$ 及 $B_{R_n}\to\infty$，必有 $H_{n_l}/R_{n_l}^{3/2}\to\infty$。每个固定移位同样成立，因相邻固定尺度的磁化率上下可比。故该序列上 (3) 的 $P_{n_l+j}\asymp v_{n_l+j}$ 对每个固定 $j$ 最终成立，比较常数绝对一致，起始位置可以依 $k$。对长度 $k$ 的整段用 (3)，右边换成 $C[1+\log(P_{n_l}/P_{n_l+k})]$，只在两个端点支付比较常数。由
\[
 \frac{P_n}{P_{n+k}}=
 \frac{2^{5k}}{V_{\mu_{1/R_n}}(2^k)}
\]
取极限即得 (4)。一般实格距切线都是某 dyadic 切线的 $s\in[1,2]$ 相位 $\mathcal R_s\nu$。由正的负四阶测度和正窗嵌套，
$D(T^j\mathcal R_s\nu)\le 2^{10}D(T^{j+1}\nu)$。又 $1\le V_\xi(s)\le32$ 对所有切线 $\xi$ 一致，故对应的两个长度 $k$ 的端点方差比仅相差固定因子，得一般情形。切线上 $V_\mu(2^k)\le 2^{5k}$ 由正 Yukawa 质量表示给出。

例如若实际切线 $\mu$ 的协方差有正的质量零极点，其 Coulomb 分量使 $V_\mu(2^k)\ge c_\mu 2^{5k}$，故沿其全部正向 dyadic 尺度，四阶缺口可求和。由[整段特征响应估计](stationary-fourth.md)，各尺度段的特征函数相对于同协方差高斯场的误差也可求和。这里讨论切线的谱，原未归一磁谱中的零质量原子另受前述振幅定理约束。

## 二次增长附近的整场误差

对任一 $T$ 不变的实际切线概率 $\Pi$，记 $\bar d=\int\log_2[V_\mu(2)/8]d\Pi$。令 $\mathsf G_\psi$ 为固定 $\psi$ 方差归一的 Coulomb 高斯场。给定有界空间窗 $A$ 与幅度 $B$，有
\[
 \int \sup_{1\le s\le2,\;\operatorname{supp} f\subset A,\;|f|\le B}
 \left|\mathbb E_{\mathcal R_s\mu}e^{iX(f)}
            -\mathbb E_{\mathsf G_\psi}e^{iX(f)}\right|d\Pi(\mu)
 \le C_{A,B}(2-\bar d),                                             \tag{5}
\]
上确界取实光滑测试。可在可分连续函数测试类和相位的可数稠密子集中取上确界，得到相同值。对二次幂 dilation 下不变的一条场律，可直接取其点质量。若该场连续尺度协变、磁维数为 $\Delta_\sigma$，则 (5) 右边是 $C_{A,B}(2\Delta_\sigma-1)$。对原格距经验极限，可先取任意有限组固定测试与相位，由共同矩界传递；不需预设某个高斯分支发生。

证明先将 (4) 对不变概率积分，由方差乘法公式，除以 $k$ 后取极限得 $\int D\,d\Pi\le C(2-\bar d)$。对每条切线，特征值距其同协方差高斯值的整段误差由[单窗上界 (4)](stationary-fourth.md)控制为 $C_{A,B}D(T^h\mu)$，其中 $h$ 固定。对于真正 Coulomb 协方差的偏差，用平滑窗复述[正谱的定量端点界 (10)–(16)](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/gaussian-endpoint-scale-flow.md)。具体地，取 $H(z)=\int\psi(x)\psi(x+z)dx$，$K(m)=\int H(z)e^{-m|z|}/|z|\,dz$。每种单质量的归一核为 $e^{-m|z|}/(|z|K(m))$，加上归一接触核 $\delta_0/H(0)$，得到协方差的概率混合。在 $b_\mu=1-V_\mu(2)/32$ 中，接触核的成本为 $3/4$，单质量的成本为 $1-K(2m)/K(m)\ge c\min(m,1)$。后者由 $K'(0)<0$、严格递减以及 $K(m)\sim4\pi H(0)/m^2$ 得出。单质量核与 $m=0$ 核在固定有界集上的总变差至多 $C\min(m,1)$，小 $m$ 用局部一阶展开，大 $m$ 用有限的单质量核总质量，归一接触核的费用也足够。因此固定紧窗内有界 $f$ 的两方差差至多 $C_{A,B} b_\mu$。对 $\mathcal R_s\mu$ 的方差同时比较分子 $f_s$ 与分母 $\psi_s$，利用 $s\in[1,2]$ 和分母统一正下界，同一成本即可。最后 $b_\mu\le(\log2)(2-\log_2[V_\mu(2)/8])$，高斯特征值关于非负方差是 $1/2$-Lipschitz。合并得 (5)。

把 (5) 被积函数中的上确界记为 $e_{A,B}(\mu)$。上述逐条切线的估计给出 $e_{A,B}(\mu)\le C_{A,B}[D(T^h\mu)+b_\mu]$。由 $1-u\le-\log u$ 及方差乘法公式，
\[
 \sum_{i=0}^{k-1} b_{T^i\mu}\le \log\frac{2^{5k}}{V_\mu(2^k)}.
\]
用 (4) 控制四阶和，固定移位 $h$ 至多增加 $3h$，故
\[
 \sum_{i=0}^{k-1} e_{A,B}(T^i\mu)\le
 C_{A,B}\left[1+\log\frac{2^{5k}}{V_\mu(2^k)}\right]. \tag{6}
\]
特别地，只要实际切线在质量零处有正谱权重，右边在全部 $k$ 上有界。沿其每个充分大的尺度段，整场特征函数趋于同一个归一 Coulomb 高斯场，且各段的统一误差可求和。这一结论无须不变概率或复现性。

上增长指数达到二时的密度一 Coulomb 选择、长双侧窗口及尖锐时间磁观测，已有[专门的尺度选择证明](https://github.com/TheorySwampland/ising-model-cache/blob/2eae9725b005946878258d98bf6e1e145c62e891/research/critical-3d-ising-lorentzian/work/coulomb-scale-selection.md)。式 (4)–(6) 控制任意实际切线、任意不变扇区偏离该端点的费用。它们尚未限制不同内部扇区必须具有相同的协方差或四阶数。

## 原格距与固定 Coulomb 场的有限前缀比较

固定紧窗 $A$ 及常数 $L$，令 $\mathcal F$ 为支撑在 $A$、$\|f\|_{C^8}\le L$ 的实光滑函数。记
\[
 E_j=\sup_{s\in[1,2],\,f\in\mathcal F}
 \big|\mathbb E e^{iX_{1/(sR_j)}(f)}-\mathbb E_{\mathsf G_\psi}e^{iX(f)}\big|.
\]
则每个原格距前缀都有
\[
  \sum_{j=j_0}^N E_j\le C_{A,L}\left[1+\log\frac{C_0 4^N}{H_N}\right].    \tag{7}
\]
固定阶的混合矩与 Coulomb Wick 矩的绝对差也满足 (7)，常数另依阶数，所有探针均可独立取自 $\mathcal F$。因而容差 $\eta$ 下原前缀中的不合格尺度段至多 $C_{A,L}\eta^{-1}[1+\log(C_0 4^N/H_N)]$ 个。这一估计包含任意选定的有限测试族，并在原格距上直接比较完整协方差。

证明使用[原三动量比较 (1)](https://github.com/TheorySwampland/ising-model-cache/blob/2eae9725b005946878258d98bf6e1e145c62e891/research/critical-3d-ising-lorentzian/work/spectral-binder-sum.md)及[经典规范方差 (3) 的推导](https://github.com/TheorySwampland/ising-model-cache/blob/2eae9725b005946878258d98bf6e1e145c62e891/research/critical-3d-ising-lorentzian/work/running-magnetic-amplitude.md)。令 $H_f(z)=\int f(x)f(x+z)dx$，$K_f(m)=\int H_f(z)e^{-m|z|}/|z|\,dz$，$P_j(f)=R_j^{-5}\operatorname{Var}\sum_x f(x/R_j)\sigma_x$。真实格点 Stieltjes 谱 $\nu_0$ 与经典连续 Yukawa 比较给
\[
 \left|P_j(f)-\frac1{4\pi}\int K_f(R_j\sqrt t)\nu_0(dt)\right|
 \le C_{A,L}/R_j .                                                      \tag{8}
\]
低动量原密度误差是 $C/(R_j|q|)$，以 $|\widehat f(q)|^2$ 积分可和。高动量及采样混叠用 $|\widehat f(q)|\le C_{A,L}(1+|q|)^{-8}$、原红外界和 $\nu_0$ 的有限总质量，均为 $O_{A,L}(R_j^{-1})$ 或更小。原缩放恒等式把相位 $s$ 变为探针 $f_s,\psi_s$；在 $1\le s\le2$ 此组仍有共同支撑及 Fourier 衰减界。

写 $a_j=(4\pi)^{-1}\int K_\psi(R_j\sqrt t)\nu_0(dt)$。这是实际光滑窗的正谱近似，单调不增。已有全尺度 $P_j(\psi)\asymp H_j/4^j\gtrsim R_j^{-2/3}$，故 $a_j\asymp H_j/4^j$，将 (8) 换成归一化方差的误差可求和，为 $O_{A,L}(R_j^{-1/3})$。相位分母所用 $P_j(\psi_s)\ge P_j(\psi)$；对应谱分母也有同样的单调下界。单质量的概率混合如 (5) 的证明，此次缩为壳 $j$ 的谱费用 $1-a_{j+1}/a_j$，它正是该壳归一混合中 $1-K_\psi(2m)/K_\psi(m)$ 的平均。于是每个 $s,f$ 与固定 Coulomb 协方差之差至多
\[
  C_{A,L}(1-a_{j+1}/a_j+R_j^{-1/3}).
\]
整段偏离自身高斯值的费用至多 $C_{A,L}D_{j+h}$。对 $j$ 求和，(1) 控制四阶部分，固定移位 $h$ 只花有界端点；协方差部分由 $\log(a_{j_0}/a_{N+1})$ 上盖并有 $a_{N+1}\asymp H_{N+1}/4^{N+1}\gtrsim H_N/4^N$，得到 (7)。固定阶矩应用[同一非负 Wick 缺口的包络界](stationary-fourth.md)，将混合矩相对其自身 Wick 配对的差压在 $C_{A,L,p}D_{j+h}$；每项 Wick 配对的协方差由 (8) 的极化估计支付。

## 消去格点比较量的补项

原格距上的场误差可以从任一壳层开始计算。对 $m\le n$ 有
\[
 \boxed{\quad \sum_{j=m}^n(E_j+D_j)\le
 C_{A,L}\left[1+\log\left(C_0\,
       \frac{H_m/4^m}{H_{n+1}/4^{n+1}}\right)\right].\quad}             \tag{9}
\]
同样可将 $E_j$ 换为固定阶的混合矩误差。式 (9) 的右边只使用这一段的两个实际端点；$C_0$ 可使其对数非负。证明说明为何已有磁振幅论证中的附加 $2^{-j/2}$ 在此模型可以去掉。

具体地，取 $u_j=\int(1+4^jt)^{-1}\nu_0(dt)$。正的单质量积分给 $c/(1+m^2)\le K_\psi(m)\le C/(1+m^2)$，故 $u_j\asymp a_j\asymp H_j/4^j\gtrsim 2^{-2j/3}$。这里用的是原格点下界，并已由 (8) 独立建立。经典规范的实际窗方差与 $u_j$ 因而上下可比。$u_j/4\le u_{j+1}\le u_j$。

重新使用[磁振幅论证的式 (5) 及其后一节](https://github.com/TheorySwampland/ising-model-cache/blob/2eae9725b005946878258d98bf6e1e145c62e891/research/critical-3d-ising-lorentzian/work/running-magnetic-amplitude.md)，将磁场除以 $\sqrt{u_j}$。其反射范数平方估计变为
\[
 \big\|[X_j^{\rm cl}(\Delta f)/\sqrt{u_j}]\big\|^2
 \le C_f\left[\frac{u_j-u_{j+1}}{u_j}+\frac{2^{-j}}{u_j}\right],
 \qquad X_j^{\rm cl}(f)=2^{-5j/2}\sum_x f(x/2^j)\sigma_x .
\]
第一项直接由每个谱质量在 $4^jt$ 的反射界与相邻 Stieltjes 核差给出，第二项是三动量近似的绝对格误差除以当前方差。后者总和有限，由 $2^{-j}/u_j\le C2^{-j/3}$。以此核对原文的区间证明：局部矩上界来自 $P_j(f)\le C_fu_j$，尺度移位的正四点测度满足同一恒等式，系数换为 $(u_{j+1}/u_j)^2$。在区间 $[m,n]$，其系数误差总和由 $\log(u_m/u_{n+1})$ 上盖；反射的误差总和由 $C_f[1+\log(u_m/u_{n+1})]$ 上盖。移位端点及格平移取整费用仍一致有界。若经典规范四阶测度除 $u_j^2$ 后的区间总和 $Z$ 不能受该预算控制，对违反的一列区间有 $Z\to\infty$、预算为 $o(Z)$。原文两侧反射 Cauchy–Schwarz 的归一误差仍为 $o(1)$；所得非零负四阶极限照原文精确 dyadic 齐次，满足相同的混合 Laplacian 方程与接触估计，已证分布分类给出矛盾。于是
\[
 \sum_{j=m}^n D_j(P_j/u_j)^2\le C[1+\log(u_m/u_{n+1})].
\]
由 $P_j\asymp u_j$ 得到 (9) 的四阶部分。(8) 后的协方差计算亦可从 $m$ 开始，费用为 $C[1+\log(a_m/a_{n+1})]$。固定移位只多出有限项，这就得到全部 (9)。直接沿定义切线的 dyadic 子列取该区间极限也是 (4) 的另一推导，毋须分辨其四阶缺口。亚临界温差的费用在 (1) 中从固定起始壳计，因热估计的泡图还涉及该壳以前的尺度。

## 两枚固定探针给出的反向界

只取两枚正源也能从下界测出上式的协方差费用。令 $P_j=P_j(\psi)$。固定充分小的 $\tau>0$，使 $\tau\max(1,\sqrt{P_{j+1}/P_j})\le1$ 对全部 $j$ 成立；相邻固定比的方差上下可比。把 $\tau\psi$ 和 $\tau\psi_2/\sqrt{32}$ 纳入 $\mathcal F$，必要时增大其固定窗与范数界。则有逐壳的精确比较
\[
  \left|\log(P_{j+1}/P_j)\right|\le C E_j.                             \tag{10}
\]
事实上 $Y=X_{1/R_{j+1}}(\psi)$ 满足 $\mathbb EY^2=1$、$\mathbb EY^4\le3$，且 $X_{1/R_j}(\psi_2/\sqrt{32})=\sqrt{x}\,Y$，其中 $x=P_{j+1}/P_j$。两枚探针在固定 Coulomb 场的特征值相同，都是 $\exp(-\tau^2/2)$。实际在相位 $2$ 和 $1$ 的读数则是 $F(1)$ 与 $F(x)$，其中 $F(y)=\mathbb E\cos(\tau\sqrt y\,Y)$。由 $z\sin z\ge z^2-z^4/6$，在 $y$ 介于 $1$ 和 $x$ 之间时，$-F'(y)\ge (\tau^2/2)(1-\tau^2 y\mathbb EY^4/6)\ge\tau^2/4$。所以 $|x-1|\le 8 E_j/\tau^2$，$x$ 的统一正下界给 (10)。右边可只取这两个实际读数相对共同目标值的最大误差。

式 (8) 还给 $P_j=a_j(1+O(2^{-j/3}))$。由于 $a_j$ 递减，$[\log(P_{j+1}/P_j)]_+\le C2^{-j/3}$，故所有 $n\ge m$ 一致有
\[
 \sum_{j=m}^n|\log(P_{j+1}/P_j)|=\log(P_m/P_{n+1})+O(2^{-m/3}).
\]
原光滑磁振幅沿二次幂格距的向上变差因而可求和。

结合 (9) 与 $P_j\asymp H_j/4^j$，整个原区间有双边比较
\[
  c\big[1+|\log(P_m/P_{n+1})|\big]
  \le 1+\sum_{j=m}^n E_j
  \le C\big[1+|\log(P_m/P_{n+1})|\big].                                \tag{11}
\]
下界同样可用这两个读数。特别地，由[已有原磁化率的无条件对数改进 (2)](https://github.com/TheorySwampland/ising-model-cache/blob/2eae9725b005946878258d98bf6e1e145c62e891/research/critical-3d-ising-lorentzian/work/running-magnetic-amplitude.md)，$P_{N+1}\le C(1+N)^{-\epsilon}$，故对所有充分大的 $N$，$\sum_{j=j_0}^N E_j\ge c\log N-C$，其中仍只需上述两枚正源。即使某条实际切线按 (6) 可求和地趋向 Coulomb 场，原格距全前缀的误差至少按此速度积累；这里的下界由二点磁振幅的变化提供。
