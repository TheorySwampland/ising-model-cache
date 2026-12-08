# 从同一份原格样本的最大空球恢复磁化密度

沿[稀有尺度访问](native-scale-selection.md)的任意确定半径列 $R_{j+1}/R_j\ge q>1$，用 $d$ 个线性无关的实 Schwartz 磁窗观测同一份无限临界自旋，令 $I_N=[N,2N)\cap\mathbb Z$。写 $p_j$ 为该稿中只在格点归一宽度 $\sqrt{b_{R_j}}$ 平滑的真实边缘密度，$\bar p_N=N^{-1}\sum_{j\in I_N}p_j$，$\omega_d$ 为欧氏单位球体积。实际读数 $Y_j$ 全程不平滑。对磁化值 $z$ 定义
$$
 D_N(z)=\min_{j\in I_N}|Y_j-z|,\qquad
 \rho_N(z)=\max_{|u-z|\le1/\log N}D_N(u).
$$
则对每个紧集 $K\subset\mathbb R^d$，几乎必然有
$$
 \sup_{z\in K}\left|
 \frac{N\omega_d\,\bar p_N(z)\,\rho_N(z)^d}{\log N}-1
 \right|\longrightarrow0.                                             \tag{1}
$$
若沿该列原场趋于 $\mu$，则 $\log N/(N\omega_d\rho_N(z)^d)$ 在紧集上一致趋于**这条切线**在 $d$ 窗上的密度 $p_{\mu,g}(z)$。任何原切线都可在这种几何分离的半径列上实现。于是两条不同的切线如在该组磁窗上不同，总有某些 $z$ 令同一原样本沿两列得到不同的空球振幅。已有的[经验访问数](scale-integral-selection.md)处理半径 $N^{-\alpha}$、$\alpha<1/d$ 的较大目标。(1) 给达到所有局部目标所需的精确对数修正和由原边缘量决定的常数。在下述证明中还可得到对**固定目标**的几乎必然律
$$
 \limsup_{N\to\infty}\frac{N\omega_d\,\bar p_N(z)\,D_N(z)^d}
                              {\log\log N}=1 .                         \tag{2}
$$

## 对数强度下的空访概率

用 $I$ 表示位于 $[c_0N,C_0N]$ 内、长度 $M\asymp N$ 的任一连续整数段，$\bar p_I=M^{-1}\sum_{j\in I}p_j$。目标 $A$ 可以是一或两枚不交球，每球半径至多 $C(\log N/N)^{1/d}$；其中心可依赖 $N$。记 $\lambda=\sum_{j\in I}P(Y_j\in A)$。对任何 $0<\beta<1$、任意给定 $H>0$，有 $\eta>0$ 和常数使
$$
 \begin{split}
  P(Y_j\notin A,\ j\in I)&\le e^{-\lambda}(1+O(N^{-\eta}))+O(N^{-H}),\\
  P(Y_j\notin A,\ j\in I)&\ge e^{-\lambda}(1-O(N^{-\eta}))
                                  -O(N^{-\beta}\log^2 N)-O(N^{-H}).
 \end{split}                                                           \tag{3}
$$
尤其 $\lambda\le(1-\epsilon)\log N$ 时，取 $\beta>1-\epsilon$ 即得两侧均为 $e^{-\lambda}(1+O_\epsilon(N^{-\eta'}))$，$H$ 可任意大。对一枚球，作为 $M$ 个概率之和的 $\lambda$ 与 $M\omega_d u^d\bar p_I(z)$ 相差 $O(Nu^{d+1}+N^{-H})=o(1)$，见[原格带限估计 (3)](native-scale-selection.md)。

证明沿指标顺序分成长度 $\lfloor N^\beta\rfloor$ 的保留段，段间去掉 $s=\lceil A_1\log N\rceil$ 步，最后不足整段的部分照此保留或去掉。去掉指标的期望命中数是 $O(N^{-\beta}\log^2 N)$。在每一段内，只用 Bonferroni 的两项估计空访概率。尺度比在固定区间 $[q,A_0]$ 的对子全体有 $O(N)$ 对，每对双重命中概率 $O(u^{d+1})$，$u=C(\log N/N)^{1/d}$；其余段内对子有 $O(N^{1+\beta})$ 对，各为 $O(u^{2d})$，均由[两个实际尺度的小球估计 (2)](native-scale-selection.md)。因此段内的双计误差之和是 $O(N^{-\eta})$，而各段期望命中数之平方和至多 $C N^{\beta-1}\log^2N$。对所有保留段的空访边缘概率取积就得到 $e^{-\lambda}(1+O(N^{-\eta}))$，可减小 $\eta$ 以吸收去掉的期望数。

还需比较整份原样本上各段的乘积。以宽 $e=N^{-B}$ 的 $[0,1]$ 斜坡替代球指示，选择 $B$ 使所有壳层误差之和小于 $N^{-H}$。每个段的平滑空访函数是该段 $1-w_j(Y_j)$ 的乘积，绝对值至多一，沿自旋有序变化的绝对增量被该段所有绝对磁窗增量之和乘 $C/e$ 支配。对过去所有保留段的乘积亦然。用 FKG 协方差包络逐段分离，整个费用至多 $C e^{-2}N^2q^{-s/2}$；取 $A_1$ 充分大即小于 $N^{-H}$。这给只看保留段的空访概率。加入间隔内所有真实读数时，上界仍成立，下界以间隔期望数支付，即得 (3)。该论证在 $\lambda$ 随 $\log N$ 增大时保留了正确的空访概率量级。

## 一小片磁化值中的最大空球

先对一段 $I$ 考察 $D_I(x)=\min_{j\in I}|Y_j-x|$。固定 $0<\epsilon<1/4$。以至少 $1-O_\epsilon(N^{-\eta_\epsilon})$ 的概率，同时对 $z\in K$，
$$
   \frac{(1-\epsilon)\log N}{M\omega_d\bar p_I(z)}
    \ \le\ \max_{|x-z|\le a/\log N}D_I(x)^d
    \ \le\ \frac{(1+\epsilon)\log N}{M\omega_d\bar p_I(z)} .          \tag{4}
$$
此处 $a>0$ 可任意固定。密度在 $K$ 的固定紧邻域有共同的正上下界和 Lipschitz 常数。

上界用间距 $c_\epsilon(\log N/N)^{1/d}$ 的确定网格覆盖这邻域。在每格点 $t$ 用半径 $u(t)^d=(1+\epsilon/2)\log N/(M\omega_d\bar p_I(t))$ 的球。由 (3)，其空访概率至多 $O(N^{-1-\epsilon/3})$。网格点数 $O_\epsilon(N/\log N)$，故上述球全被击中的失败概率为负幂。选小 $c_\epsilon$，由三角不等式和密度 Lipschitz 界即给每个 $x$ 的上界；当 $|x-z|\le a/\log N$ 时密度从 $x$ 换到 $z$ 仅付 $O_K(1/\log N)$ 的相对误差。

下界先固定 $z$。在 $B(z,a/(3\log N))$ 内放置 $\gtrsim_{\epsilon,a} N/(\log N)^{d+1}$ 枚不交等半径球，取
$$
         u^d=\frac{(1-\epsilon/2)\log N}{M\omega_d\bar p_I(z)} .
$$
各球的实际强度 $\lambda_t=(1-\epsilon/2)\log N+O_K(1)$，因此其空访概率 $p_t=e^{-\lambda_t}(1+O(N^{-\eta'}))$，用 (3) 的两面界。两枚球的空访联合概率由 (3) 上界，至多 $p_tp_v(1+O(N^{-\eta''}))$：两球不交使强度恰好相加，选择 $H$ 大以吸收加法余项。空球个数 $S$ 的均值至少 $c N^{\epsilon/2}/(\log N)^{d+1}$，其方差至多 $ES+C N^{-\eta''}(ES)^2$。由 Chebyshev，在这一小片中找不到空球的概率至多 $C N^{-\eta_\epsilon}$。对 $K$ 的间距 $a/(4\sqrt d\log N)$ 网格及其紧邻域并合，代价仅为对数幂；任一 $z$ 的搜索球包含某格点的较小搜索球，密度的相对误差同前。调整常数即得 (4)。

为对**全部** $N$ 同时成立，固定小 $\theta>0$，取 $n_k=\lfloor(1+\theta)^k\rfloor$。对 $n_k\le N\le n_{k+1}$，$I_N$ 包含 $[n_{k+1},2n_k)$ 且包含于 $[n_k,2n_{k+1})$。在此两段用 (4)，各取搜索半径 $2/\log n_k$ 与 $1/(2\log n_k)$；其高概率误差沿 $k$ 可和。两端段的密度和与 $N\bar p_N$ 至多相差 $O_K(\theta N+1)$，而后者在紧集至少为 $c_KN$。由空球对观测数的单调性得上、下界。令 $\theta,\epsilon$ 取遍趋零的可数正数，再将紧集穷尽，即得 (1)。此过程也使沿预先指定的可数多条半径列及磁窗组的结论都在同一份原样本上成立。

## 一个指定目标的最长空访

对 (2) 的上界，仍取 $n_k$ 网格及内含段 $I=[n_{k+1},2n_k)$。测定阈半径 $u^d=(1+\epsilon)\log\log n_k/(M\omega_d\bar p_I(z))$，(3) 得该球未被访问的概率 $O((\log n_k)^{-1-\epsilon/2})$，沿 $k$ 可和。先令 $\theta$ 很小再送 $\epsilon\downarrow0$ 给上极限至多一。

下界取 $n_k=4^k$ 的互隔段 $I_{n_k}$，在上式把阈值系数换为 $1-\epsilon$。由 (3)，空访概率渐近于 $(\log n_k)^{-1+\epsilon}$，其和发散。可在每段以 $n_k^{-B}$ 宽的斜坡及独立均匀数定义平滑标记的空访事件；选 $B$ 大使与实际事件不符的概率沿 $k$ 可和。两段辅助事件的协方差由其条件空访概率的 FKG 包络控制，绝对值至多
$$
 C n_k^{B+1} n_l^{B+1} q^{-(n_l-2n_k)/2},\qquad l>k .
$$
双和有限。因此前 $K$ 段的空访次数方差至多其均值加常数。沿均值超过 $j^2$ 的首个 $K$ 取 Chebyshev 和 Borel–Cantelli，得几乎必然无穷多次空访。换回实际事件，送 $\epsilon\downarrow0$ 即得 (2)。这里使用移动的后半段，避免在早期固定格距偶然精确命中目标对整个无限前缀最小值的影响。
