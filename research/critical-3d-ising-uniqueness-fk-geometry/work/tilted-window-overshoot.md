# 正窗稀有磁化的精确尾、超额与空间条件涨落

在原三维最近邻临界无限自由态选非零非负光滑紧支窗 $f$ 和有限个实紧支光滑源 $g_j$，满足 $|g_j|\le C f$。记 $Y(v)=y\sum_xv(x/R)\sigma_x$，$H(t)=\log\mathbb E e^{tY(f)}$。取固定 $t>0$，以 $\mathbb E_t$ 记真实的 $e^{tY(f)-H(t)}$ 退火倾斜。置 $m=H'(t)$、$V=H''(t)$，$U_j=[Y(g_j)-\mathbb E_tY(g_j)]/\sqrt V$。用 $v_0=f,v_j=g_j$ 写 $\Sigma_{ij}=\operatorname{Cov}_t(Y(v_i),Y(v_j))/V$，故 $\Sigma_{00}=1$。

只要 $R\to\infty,\ y=y_R\downarrow0$ 且
\[
                         R^3y^2/\log^5(2+R)\longrightarrow\infty,               \tag{1}
\]
原零场磁化的尾有相对误差趋零的公式
\[
       \mathbb P(Y(f)\ge m)
           =\frac{\exp[H(t)-t m]}{t\sqrt{2\pi V}}(1+o(1)).                      \tag{2}
\]
在此事件下，超额 $Y(f)-m$ 趋于率为 $t$ 的指数分布。给定同一事件，$(Y(f)-m,U)$ 的联合律与独立乘积
\[
      \operatorname{Exp}(t)\ \otimes\
      N(0,\Sigma_{gg}-\Sigma_{g0}\Sigma_{0g})                                  \tag{3}
\]
的有界 Lipschitz 距离趋零。该高斯协方差允许退化，并在每个格距用同一真实倾斜测量。(1)–(3) 不要求热力学临界指数、相关长度界或接线单臂上界。例如 $1/y=o(R)$ 时已经适用。均值与指数代价保留原格点精度，仅以它们的主阶代换并不能保持 (2) 的相对精度。

## 倾斜压强的低频界

令 $A=R^3y^2$。条件于一个奇偶子格上的自旋，另一子格相互独立，单站的有效场绝对值至多 $6\beta_c+t y\|f\|_\infty$。在 $f$ 有正下界的小球内有 $c_fR^3$ 个同一子格顶点。全方差公式给 $V\ge c A$，而自旋有界给 $V\le C R^6$。倾斜律的 FKG 使 $\Sigma$ 全部元素一致有界，这里对可变符号探针逐点用 $|g_j|\le C f$。

考虑任意 $0\le v\le 2 f$，令 $K_v(z)=\log\mathbb E_t e^{zY(v)}$，选择 $K_v(0)=0$。它在以零为心的固定盘 $|z|<t/4$ 内解析，且较小盘内 $|K_v''|\le C_t R^3$，常数对 $v$ 一致。事实上外场实部在所有 $f>0$ 的站严格为正；没有源的站先加正实场再取零，多变量 Lee–Yang 和 Hurwitz 给无零性。先在自由有限图、再作穷尽，有限支撑源的矩母函数复紧集收敛且在实轴正；故该性质传到原态。用 $\operatorname{Re} K_v(z)\le |z|y\sum 2 f(x/R)$，经 Borel–Carathéodory 与 Cauchy 即得导数界。[多变量 Lee–Yang 的本单元应用](ordered-zero-increment.md)

取充分小的固定 $a>0$，把 $K_v''$ 在零处展开到 $d=\lceil C_t\log(2+R)\rceil$ 次。选 $a$ 比上面的盘小固定倍数，截断多项式 $B$ 在 $|z|\le a$ 的一致误差至多 $R^{-10}(|z|/a)^{d+1}$。在实区间 $[0,a]$，GHS 给
$0\le K_v''(s)\le K_v''(0)=V_v\le4V$，因此 $\sup_{[0,a]}|B|\le V_v+R^{-10}$。对 $B$ 在此实区间反复用 Markov 多项式导数不等式，得 $|B^{(k)}(0)|\le(C_a d^2)^k(V_v+R^{-10})$。由零点处的 Taylor 展开，对于 $|u|\le c/d^2$，
\[
 |K_v''(iu)-V_v|\le C(V+1)d^2|u| .
\]
若 $f/2\le v\le2 f$，FKG 还给 $V_v\ge V/4$。再缩小 $c$ 并积分两次即有
\[
        |\mathbb E_t e^{iuY(v)}|\le e^{-c'V u^2},\qquad |u|\le c/d^2 .         \tag{4}
\]
由 (1)，$d^2/\sqrt V\to0$。对每个固定阶 $k\ge3$，前述端点导数界给 $Y(v)/\sqrt V$ 的第 $k$ 阶累积量为 $O_k((d^2/\sqrt V)^{k-2})$。在 $v=f+\sum \lambda_j g_j$ 的一固定实系数小盒上这一界一致，故有限次多项式的系数界给其极化的全部混合累积量趋零（也可允许 $f$ 系数在一的小邻域内变动）。在任意 $\Sigma$ 收敛的子列，经矩方法，倾斜下 $( (Y(f)-m)/\sqrt V, U)$ 趋于相应的联合高斯。

## 固定长度区间的局部极限

给定固定频率向量 $\eta$，考虑 $\phi_\eta(u)=\mathbb E_t\exp[iu(Y(f)-m)+i\eta\cdot U]$。当 $|u|\sqrt V\ge C_\eta$ 时，合成的实源可写成 $u v$，其中 $f/2\le v=f+\sum_j\eta_jg_j/(u\sqrt V)\le2 f$。故 (4) 适用。在 $c/d^2\le |u|\le T$、任意固定 $T$ 上，奇偶格条件化还给
\[
              |\phi_\eta(u)|\le e^{-c_f A u^2}.                               \tag{5}
\]
每个条件独立自旋的特征函数模平方等于 $1-(1-m_x^2)\sin^2(u y v_x)$，其中 $|m_x|$ 一致小于一。$y\to0$ 使正窗小球中 $\sin^2(u y v_x)\ge c_f y^2 u^2$ 在全频段成立。相乘并积分掉已知自旋即得 (5)。(1) 使 $\sqrt V\exp[-c A/d^4]\to0$，付清每个固定非零频带的贡献。

沿 $\Sigma$ 收敛的子列，令 $B_\Sigma$ 表示 (3) 的协方差极限。由 Fourier 反演，复测度
\[
 \sqrt{2\pi V}\,\mathbb E_t[e^{i\eta\cdot U};\,Y(f)-m\in ds]
       \ \longrightarrow\ e^{-\eta^\top B_\Sigma\eta/2}\,ds                  \tag{6}
\]
在每个有界区间上按连续紧支测试弱收敛。先用 Fourier 变换光滑紧支的 Schwartz 测试：频率代 $w=u\sqrt V$，对固定 $w$ 用联合高斯极限，(4)、(5) 支付余部。对 $w$ 的高斯积分正好给 (6) 的系数。为延拓测试，在 $\eta=0$ 时用一份 Fourier 变换紧支的非负 Schwartz 函数上盖单位区间指标（例如在零附近不为零的带限 Schwartz 函数平移伸缩后取模平方并乘常数）。其所有平移的 Fourier 绝对值相同，刚才的界给 $\sup_b\sqrt V\,\mathbb P_t(Y(f)-m\in[b,b+1])\le C$。于是对光滑紧支函数可在 Fourier 端截断并用 Schwartz 误差去截断，继而逼近连续紧支函数。对于有跳点的区间测试，使用 $\eta=0$ 时的局部 Lebesgue 极限支配端点误差。

(6) 中取 $e^{(-t+i\theta)s}\mathbf1_{s\ge0}$，无穷远由单位区间的统一上界求和截断；极限积分是 $1/(t-i\theta)$。精确倾斜公式中再乘 $e^{H(t)-tm}$，$\eta=\theta=0$ 得 (2)，一般频率除以零频结果即得 (3)。$\Sigma$ 有界，故沿所有收敛子列的识别足以给出原列的距离结论。论证不要求 $Y(f)$ 有密度；例如格点等权窗的格距在此归一中趋零。

## 由均匀等温线读出桥的协方差

再设热力学均匀压强 $P(y)$ 在零处以 $1<p<2$ 正则变化，$M=P'$，$L=R^3P(y)\to\infty$。若
\[
                           M(y)/(yR)\to0,                                     \tag{7}
\]
有以下额外识别。写 $A_f=\int f^p$。$m/L\to p t^{p-1}A_f$、$V/L\to p(p-1)t^{p-2}A_f$，并有
\[
     \Sigma_{ij}\longrightarrow
                \frac{\int_{\{f>0\}}f^{p-2}v_i v_j}{A_f}.                     \tag{8}
\]
在 (7) 下，即使 (1) 未付，(2)–(3) 仍成立。若用[接线单臂的局部化条件](magnetic-profile-deviation.md)代替 (7)，结论也相同。对任一 $x>0$，以 $t_R$ 解 $H'(t_R)=xL$ 后，(2)–(3) 可取这个精确鞍点，超额极限率为 $(x/(p A_f))^{1/(p-1)}$；以精确 $t_R$ 代入有限格距右端。

给出不需接线臂的 (7) 的局部化。对任一固定非负紧支 Lipschitz 源 $v$，分割包围其支撑的大立方成边长 $l$ 的原格胞，以胞上常数逼近源的误差为 $O(l/R)$。对数矩母函数的差至多 $C_v R^3(l/R)yM(C_v y)$，因为真实非负场中的每点均值被匀场 $M(C_v y)$ 支配。在胞间及大盒外边界插值断键，非负外场下每条键对磁压增量的代价介于零与 $\beta_c M(C_v y)^2$（GKS 和 GHS）；原零场分母也使用同样断键。边数 $O_v(R^3/l)$，每个独立自由胞内均匀压增相对无限体压强的绝对误差又至多 $C l^2 M(C_v y)^2$。[断键比较 LP5–LP6](https://github.com/TheorySwampland/ising-model-cache/blob/bab77164816a545e8ff8b47089768de46764065a/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/local-pressure-response.md) 利用 $yM(y)\asymp P(y)$ 和 GHS 幅度比较，故归一于 $R^3P(y)$ 的误差至多 $C_v[l/R+M(y)/(yl)]$（含格点求积误差）。由 (7) 可使两项都消失。这给 $\log\mathbb E e^{Y(v)}/L\to\int v^p$；这里的断键论证仅使用非负源。在 $1/y=o(R)$ 上 (7) 自动成立。

对复参数 $(z,\lambda)$ 使 $z f+\sum\lambda_jg_j$ 的实部逐点至少为某个 $\epsilon f$，多变量 Lee–Yang 同上。取含 $(t,0)$ 和所有 $(t+i u,0)$ 的凸管域，例如 $\operatorname{Re}z>C\sum_j|\operatorname{Re}\lambda_j|$。从正实点继续的归一对数矩母函数在此域全纯，实部由相应实源的压强除以 $L$ 上盖，在紧集一致有界（用点序比较至一个固定正倍 $f$）。在一个固定正实点其值有界，故由 Borel–Carathéodory 沿有限球链给正规族。上述实正源极限及解析唯一性给复紧上一致极限
$\int_{\{f>0\}}(z f+\sum\lambda_jg_j)^p$，取右半平面幂支。这给 (8) 及全部阶导数的一致收敛。

此时在 $c\le |u|\le T$ 时，$\phi_\eta(u)$ 以 $L$ 为速度指数衰减，因为 $\operatorname{Re}(t+iu)^p<t^p$（对正 $u$ 微分，导数为 $-p\,\operatorname{Im}(t+iu)^{p-1}<0$）。在更小的频带，三阶解析导数为 $O(L)$，二阶在 $f/2\le v\le2f$ 的上述有限参数族归一后严格为正，用 Taylor 展开即可取得 (4) 至固定小频率。因而同一局部极限证明适用。有关导数和频率估计都在 $t$ 的正紧区间内一致，且 $H'/L$ 的极限严格递增，故为 $xL$ 选择精确鞍点有效。

## 实际切场的精确尾概率

在[切场体压强 (8)](wired-bulk-pressure.md) 的接线臂及热力学正则变化假设下，任取一条实际切场 $X$。记 $h(s)=\log\mathbb E e^{sX(f)}$，以 $h'(s_x)=x$ 选鞍点，则
\[
   \mathbb P(X(f)\ge x)\sim
       \frac{\exp[h(s_x)-s_xx]}{s_x\sqrt{2\pi h''(s_x)}}\qquad(x\longrightarrow\infty).      \tag{9}
\]
在这一尾事件下，$s_x(X(f)-x)$ 收敛于均值为一的指数律。各 $X(g_j)$ 减去 $s_xX(f)$ 倾斜律下的真实均值并除以 $\sqrt{h''(s_x)}$，与超额联合收敛到独立的高斯桥，其协方差是 (8) 对 $v_0=f$ 的 Schur 补。切场 $X$ 的自旋翻转也给出对应的负尾。

事实上，对 $Y=sX$ 用上一节的复源论证。每个固定 $s$ 下，切场多源矩母函数由原格距的整个矩母函数在紧集上的极限给出；原格距的二点矩上界和零场 GHS 矩母上界保证正规性，实源收敛识别极限。在同一管域内由多变量 Hurwitz 及正实点归一，极限无零点。切场体压强 (8) 给 $s\to\infty$ 时实正源除以 $A s^p$ 的极限 $\int v^p$，其中 $A=\lim_j R_j^3P(b_{R_j})>0$ 对该切场固定。于是上一节的紧频带衰减、局部极限及倾斜还原逐项适用，取 $t=1$ 得 (9)。由同一解析导数极限，$h'(s)\sim pAA_f s^{p-1}$、$h''(s)\sim p(p-1)AA_f s^{p-2}$，故充分大 $x$ 的鞍点存在且唯一。指数项保留了真实的 $h(s_x)$ 和 $s_x$。
