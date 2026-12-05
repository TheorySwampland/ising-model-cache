# 原磁源的平均分叉与二点斜率

三维单位最近邻、零场、精确临界无限自由态，记 $q(r)=G(re_1)$，$u_r=\sum_{Q_r}G$，$B_r=\sum_{Q_r}G^2$，$A_r=r^3q(r)^2$。在原奇边图上只给 $0,x$ 两枚源，取 $b(x)=E_{0,x}[(\deg_\eta(0)-1)/2]$。置 $v=\tanh\beta_c$，$b_c=(5v-1)/(2(1+v))$，$c_v=2(v^{-1}-v)$。若所有方差归一磁场子列高斯，则原单源的有号分叉满足
$$
 \boxed{\displaystyle
 \liminf_{R\to\infty}\frac1{\log R}
       \sum_{r=2}^{R-1} r\,c_v[b(re_1)-b_c]\ \ge\ \frac34 .}          \tag{1}
$$
因此一列前缀的对数平均低于 $3/4$ 一个固定量，就给原场非高斯子列。可允许其中任意多枚单独半径超过 $3/4$ 的逆平方阈值。反过来，全高斯也迫使同一分叉在阈值下方累计足量的亏损。存在 $c>0$，对每个充分大 $R$ 都有
$$
       \sum_{r=2}^{R-1}\frac{[\,3/4-r^2 c_v(b(re_1)-b_c)\,]_+}{r}
                  \ \ge\ c\log\log R .                                \tag{1a}
$$
故一列前缀的左侧为 $o(\log\log R)$ 也足够。两种检验都只用原磁源的一个六邻星。平均式还有一个振幅项和一个非负平方项；在振荡端点，过陡的一次倍径还受到临界自由反射下盖的独立限制。

## 原格差分的全尺度误差

以下反设给 $q(r)=r^{-3/2+o(1)}$、$B_r=r^{o(1)}$、$A_r/B_r\to0$，以及 $d_r\ge cA_r/B_r$。这里 $d_r$ 始终是同一固定非负光滑体窗的归一负四阶；末式用 $u_r\ge c r^3q(r)$。原零横动量转移取到的有限正测度在 $m=\sqrt{\tau}$ 下记为 $\nu$。置
$$
 L(t)=\int e^{-tm}\nu(dm),\quad K(x)=\frac{L(|x|)}{4\pi|x|},\quad
 \pi_t(dm)=e^{-tm}\nu(dm)/L(t),\quad a(t)=E_{\pi_t}(tm).
$$
对于任意固定的 $j$ 枚单位格移的前差 $D^j$、任意 $\epsilon>0$，有
$$
             |D^j(G-K)(x)|\le C_{j,\epsilon}|x|^{-2-j+\epsilon}.
                                                                         \tag{2}
$$
原全角估计给小动量上 $|\widehat G(k)-F(|k|^2)|\le C/|k|$，其中 $F(s)=\int(s+m^2)^{-1}\nu(dm)$；在 $|k|\asymp h$ 的穿孔壳，各密度的 $i$ 阶导数均为 $O_i(h^{-2-i})$。乘 $j$ 枚格差相位，在 $|k|\le2r^{-\alpha}$ 的绝对积分为 $O(r^{-\alpha(j+2)})$。外区每个光滑二幂壳沿 $x$ 的最大坐标分部 $N$ 次，费用 $C_{N,j}r^{-N}h^{j+1-N}$。取 $N>j+2$，$\alpha=N/(N+1)$，壳和与内区同阶。连续参照在高频先对未差分的密度作光滑截断，其逆变换在每个 $x+O_j(1)$ 为 $O_N(r^{-N})$，再取固定次格差。让 $N$ 随 $j,\epsilon$ 选定即得 (2)。[原格全角密度、穿孔导数与无差位置比较 (1)](../../critical-3d-ising-lorentzian/work/lattice-magnetic-markov-reference.md) · [反泡图及全高斯下的全距幂 (2)、(4)](bubble-four-point-bound.md)

写 $\Delta=\sum_{|e|_1=1}(T_e-I)$，$r=|x|_2$。连续参照有 $\Delta_{\mathbb R^3}^k K=K E_{\pi_r}m^{2k}$ 于 $x\ne0$。格上 $\Delta^k$ 的主项是该微分，Taylor 余项至多 $C_kr^{-2k-3}$，由 $\nu$ 有限及 $|\nabla^jK|\le C_jr^{-1-j}$ 得到。$\Delta^k$ 是 $2k$ 阶格差的有限和，故对任一固定 $k\ge1$，由 (2) 一致于方向有
$$
         r^{2k}\frac{\Delta^kG(x)}{G(x)}
             =E_{\pi_r}(rm)^{2k}+O_k(r^{-\delta}).                   \tag{3}
$$
可取某一固定 $\delta>0$，各固定阶的起始半径可不同。确实 $G(x)=K(x)(1+O(r^{-\delta_0}))=r^{-3/2+o(1)}$，且各固定阶 $E_{\pi_r}(rm)^j\le C_j L(r/2)/L(r)=r^{o(1)}$。对 $\log K(re_1)$ 作固定次差分或求导时，同一比较使 $j$ 阶导数为 $r^{-j+o(1)}$。

## 真实分叉的平方余项

对 $e=(0,i)$ 翻动一条原奇键，从 $0,x$ 到 $i,x$ 是双射，权重乘 $v^{1-2\mathbf1_{e\in\eta}}$。把六个 $i$ 相加、再减六，得到逐 $x\ne0$ 恒等式
$$
      V(x):=c_v[b(x)-b_c]=\Delta G(x)/G(x).
$$
可在两端有完整邻星的有限自由盒先翻键再耗尽。若直接在无限自由自旋中读取，令 $S_y=\sum_{i\sim y}\sigma_i$、$U_y=S_y-6\tanh(\beta_c S_y)$，则 $\langle U_0\sigma_x\rangle=\Delta G(x)$；两星分离时 $\langle U_0U_x\rangle=\Delta^2G(x)$。后式逐中心各用一次其六邻条件期望即可。[原奇边源的一键换源与两星恒等式 (5)–(6)](../../critical-3d-ising-free-tangent/work/ym-kinetic-transfer.md#原单磁源的两阶分叉读法) · [六邻条件磁场与线性 Laplacian (1)](../../critical-3d-ising-lorentzian/work/magnetic-field-equation.md)

对整数 $2\le A<R$，源分叉有以下平衡。写 $W(t)=t^{3/2}q(t)$ 于整数 $t$。对任意充分大 $A$，
$$
 \begin{aligned}
 &\sum_{r=A}^{R-1}\left[rV(re_1)-\frac{3}{4r}\right]
     +2\log\frac{W(R)}{W(A)}+a(R)-a(A)\\
 &\hspace{30mm}=\sum_{r=A}^{R-1}\frac{(a(r)-1/2)^2}{r}
                   +O(A^{-\delta}).                                  \tag{4}
 \end{aligned}
$$
误差界与上端 $R$ 无关，必要时减小一次 $\delta$。用 $d/d\log t$ 记作点号，有 $\dot a=a-\operatorname{Var}_{\pi_t}(tm)$，故 $E_{\pi_t}[(tm)^2]=a^2+a-\dot a$。又 $\int_A^R(a-1/2)\,dt/t=-\log[\sqrt R L(R)/(\sqrt A L(A))]$。把 $a^2+a-3/4=(a-1/2)^2+2(a-1/2)$ 代回 (3)。连续积分换成左端点和时，$E_{\pi_t}[(tm)^j]$ 对 $\log t$ 的导数为 $jE[(tm)^j]-\operatorname{Cov}((tm)^j,tm)=t^{o(1)}$。每个单位区间的误差为 $r^{-2+o(1)}$，(3) 自身的误差和为 $O(A^{-\delta})$。最后 $\sqrt t L(t)/(4\pi)=W(t)(1+O(t^{-\delta}))$。由正 Laplace 的对数凸性，$a(R)\le2\log[L(R/2)/L(R)]=o(\log R)$，$\log W(R)=o(\log R)$。固定下端，(4) 除以 $\log R$ 即得 (1)，其超额是右侧的非负平方平均加 $o(1)$。

还可保留整个平方泡的振幅。令 $s=\lfloor R/(1+a(R))\rfloor$。对数凸的支线给 $L(s)\ge L(R)\exp[(1-s/R)a(R)]$，从而 $A_s\ge c A_R e^{2a(R)}/(1+a(R))$。由 $A_s\le C d_s B_s$ 得 $A_R e^{a(R)}\le C d_s B_R$。代入 (4)，对于固定充分大 $A$，
$$
      \sum_{r=A}^{R-1}\left[rV(re_1)-\frac{3}{4r}\right]+\log B_R
          \ \ge\ \log(1/d_s)+\sum_{r=A}^{R-1}
                     \frac{(a(r)-1/2)^2}{r}-C_A
          \ \longrightarrow\ \infty .                                \tag{5}
$$
因此即使首项平均恰为 $3/4$，一列前缀在扣掉 $\frac34\log R-\log B_R$ 后仍保持有界，也足以闭合。若已知 $q(r)\asymp r^{-3/2}(\log r)^\alpha$，则 $a(r)$ 由半径比一致上盖，(4) 给更精细的下盖 $\frac34\log R-2\alpha\log\log R-O(1)$ 加同一平方和。

为证 (1a)，以 $t=\log r$ 作变量，取 $h(t)=\sqrt r L(r)$、$w(t)=E_{\pi_r}[(rm)^2]$。直接微分得 $h'/h=1/2-a(r)$ 及 $h''-2h'=(w-3/4)h$。故正量 $Y=2h-h'=(3/2+a(r))h$ 满足
$$
       \frac{Y'}{Y}=\frac{3/4-w}{3/2+a(r)}
                      \ \le\ \tfrac23(3/4-w)_+ .
$$
从固定起点积分，得到 $\log\max_{2\le r\le R}W(r)\le C+\tfrac23\sum_{r=2}^{R-1}[3/4-r^2 V(re_1)]_+/r$。此处 $W$ 与 $h/(4\pi)$ 的相对误差由 (2) 给出；正部是 Lipschitz 函数，(3) 与前述矩导数比较让积分离散误差的绝对和有限。全高斯要求每个充分大前缀均有 $\max_{2\le r\le R}W(r)\ge c'(\log R)^\alpha$，其中 $\alpha>0$ 固定，于是同一 $R$ 给 (1a)。[同一前缀的原振幅纪录 (1)](adaptive-bubble-doubling.md)

保留 $Y'/Y$ 的符号时，令 $P_r=r\log[q(r)/q(r+1)]$。同一源的一枚朝外奇键的翻边权期望就是 $q(r+1)/q(r)$。由 (2) 及 $\log K$ 的导数界，$P_r=1+a(r)+O(r^{-\delta})$。于是直接积分并离散化也给
$$
  \sum_{r=A}^{R-1}\frac{3/4-r^2V(re_1)}{(1/2+P_r)r}
   =\log\frac{(1/2+P_R)W(R)}{(1/2+P_A)W(A)}+O(A^{-\delta}).         \tag{5a}
$$
在 $q(r)\asymp r^{-3/2}(\log r)^\alpha$ 的支上，$P_r$ 由固定倍率上盖，故从固定下端读到的同源有号总量为 $\alpha\log\log R+O(1)$。

## 过平与过陡的一次倍径

记 $z_r=2q(2r)/q(r)$、$Z=L(2r)/L(r)$、$M=\log(1/Z)$。两种比值相对只差 $O(r^{-\delta})$。在全高斯反设，所有大整数半径都必须满足
$$
 (1-z_r)\frac{B_r}{A_r}\longrightarrow\infty,\qquad
 z_r^2(1+M)\frac{B_r}{A_r}\longrightarrow\infty,\qquad
 z_r\sqrt{B_{\lfloor r/(1+M)\rfloor}}\longrightarrow\infty .         \tag{6}
$$
$M$ 换成 $\log^+(1/z_r)$ 也可，改动截断半径时 $B$ 的固定倍数比较足够。特别沿一列有 $z_r\sqrt{B_r}\le C$ 就给非高斯。第一式也排除了 $z_r\ge1$ 的任意无穷子列。

先设 $\varepsilon=1-Z$ 很小。对 $r\le t\le r/(4\varepsilon)$，$L(t)/L(r)=E_{\pi_r}\exp[-(t-r)m]\ge1-\lceil t/r\rceil\varepsilon$，由 $1-w^j\le j(1-w)$。取 $R=\lfloor r/(4\varepsilon)\rfloor$，得 $A_R\ge cA_r/\varepsilon$。另一方面 $q(t)\le C(r/t)q(r)$ 于所有 $t\ge r$，故沿最大范数壳求和得 $B_R\le B_r+C A_r/\varepsilon$。反泡图在 $R$ 给 $d_R\ge c A_r/(\varepsilon B_r+A_r)$。若 $\varepsilon$ 有正常数下盖，直接用 $A_r/B_r\to0$。格误差乘 $B_r/A_r=r^{o(1)}$ 后趋零。这也给 $a(r)\ge1-Z\gg A_r/B_r$。对非整数 $r$，取整造成的 $a(r)$、$Z$ 绝对差为 $r^{-1+o(1)}$，由上节矩导数界。因此 (3) 及 Jensen 给任意固定 $k\ge1$、全部格点方向
$$
 \frac{|x|^{2k}\Delta^k G(x)}{G(x)}
       \left(\frac{B_{\lfloor |x|\rfloor}}{A_{\lfloor |x|\rfloor}}\right)^{2k}
       \longrightarrow\infty,\qquad
             \Delta^k G(x)=|x|^{-3/2-2k+o(1)}>0 .                    \tag{7}
$$
远六邻星与远自旋、两个分离六邻星分别取得 $k=1,2$ 的正号。第一项也迫使单源分叉在全部充分远的 $x$ 严格超过 $b_c$。

只读同一半径的一阶磁斜率也可。令 $a_r^\circ=\tfrac r2\log[q(r-1)/q(r+1)]-1$。它等于 $a(r)+O(r^{-\delta})$，由 (2) 的一阶差和 $\log K$ 的导数估计。既已得 $a(r)\gg A_r/B_r=r^{-o(1)}$，置 $s_r=\lceil r/a_r^\circ\rceil$。$\log L$ 在 $r$ 的支线给 $A_{s_r}\ge cA_r e^{2a_r^\circ}/a_r^\circ$。若 $s_r>r$，逐壳上界为 $B_{s_r}\le B_r+C A_r/a_r^\circ=(1+o(1))B_r$；若 $s_r\le r$ 则直接用 $B_{s_r}\le B_r$。原反泡下盖因此要求
$$
 d_{s_r}\ \ge\ c\,\frac{A_r e^{2a_r^\circ}}{B_r a_r^\circ}
      \qquad\text{于所有充分大的 }r .                                 \tag{7a}
$$
若 $H_r=B_r/A_r\to\infty$，出现 $a_r^\circ\ge\tfrac12\log H_r+\tfrac12\log\log H_r-O(1)$ 的一列陡斜率即可闭合。该式的 $1$ 来自三维参照核的 $1/r$ 因子。

陡侧取 $b=\lfloor r/(1+M)\rfloor$，$M=o(\log r)$。$\log L$ 在 $[r,2r]$ 的弦向左延伸给 $L(b)\ge e^{(1-b/r)M}L(r)$，故 $A_b\ge c A_r/[Z^2(1+M)]$。用 $d_b\ge c A_b/B_b$ 即得 (6) 的第二式。证明其中第三式只须考虑 $M\ge1$。原临界自由反射给
$$
 L(2r)\left[1+\sum_{j\le 2r}(1+j)q(j)\right]\ge c.
$$
这是三维 Duminil-Copin–Panis 下盖，最大范数壳及轴向单调使原分母可缩回 $2r$ 的固定倍率。对任意 $0\le t\le t+b\le r$，对数凸性给 $L(t+b)\le e^{-bM/r}L(t)$，其中 $bM/r$ 有固定正下界。从 $0$ 到 $r$ 逐段长 $b$ 求几何级数，因此 $\int_0^r L(t)\,dt\le C\int_0^b L(t)\,dt$。$rL(r)\le C b L(b)$ 又把 $[r,2r]$ 付在同一上界。Cauchy–Schwarz 与三维 MMS 壳计数给 $1+\int_0^b L(t)\,dt\le C\sqrt{bB_b}$。于是 $L(2r)\ge c/\sqrt{bB_b}$。结合 $L(b)\ge c e^{2M}L(2r)$，得到 $e^{4M}\le C B_b^2d_b$。由于 $b\to\infty$，这给 (6) 的第三式。[临界自由反射定理 1.3](https://arxiv.org/html/2404.05700v2#S1.SS1) · [三维轴向单尺度分母 (2)](../../critical-3d-ising-lorentzian/work/marginal-shell-scale.md#单尺度原格预算)

## 在两枚固定端键上读出斜率

令 $e_i'=(0,e_i)$、$f_i'=(re_1,re_1+e_i)$，$T_i(r)=\partial_{J_{e_i'}}\partial_{J_{f_i'}}\log G(0,re_1)$ 在完整临界原耦合处取值。用 $i=1,2$ 分别作纵向、横向读数。有
$$
 \begin{aligned}
       r^2T_2(r)&=1+a(r)+O(r^{-\delta}),\\
       r^2T_1(r)&=-1-\operatorname{Var}_{\pi_r}(rm)+O(r^{-\delta}),\\
       \sum_{r=A}^{R-1}r[T_1(r)+T_2(r)]&=a(R)-a(A)+O(A^{-\delta}).
 \end{aligned}                                                         \tag{8}
$$
故 (4) 的每枚 $a(r)$ 可直接换成同距的 $r^2T_2(r)-1$，误差仍对上端一致。

写 $C_i$ 为这两枚原键能的零场协方差。联合插入两键把两个磁端同时平移一格。分别插一枚横键的磁腿均为 $q_\perp=G(re_1+e_2)$，所以 $T_2=1-(q_\perp/q(r))^2-C_2$。格对称使 $q_\perp-q(r)$ 等于切向中心二阶差的一半。(2) 可用于这一二阶差，径向参照在轴上的切向 Hessian 为 $K'(r)/r$；故 $q_\perp/q(r)=1-[1+a(r)]/(2r^2)+O(r^{-2-\delta})$。纵向有 $-T_1=q(r-1)q(r+1)/q(r)^2-1+C_1$。其对数二阶差用 (2) 的零、一、二阶减去 $\log K$ 的对应差，误差为 $O(r^{-2-\delta})$；可将 $\log(1+(q-K)/K)$ 作差，余下因子的各固定阶差由 (2) 与 $K$ 的导数界给出。连续二阶导数 $(\log K)''=r^{-2}+\operatorname{Var}_{\pi_r}(m)$。两项 $C_i$ 均由 Lebowitz 不等式上盖为 $r^{-3+o(1)}$。这给前两式，末式用 $\dot a=a-\operatorname{Var}(rm)$ 和 (4) 的同一可和离散误差。[两枚纵键换源及热协方差 (5)](incipient-mixing-magnetic-response.md#必须出现一对有超出逆平方响应的真实端键)

这些返回已排除前缀平均分叉过小、或某一倍径过平或过陡的历程。若真实临界两点有规则的 $r^{-3/2}$ 乘正对数幂，(6) 允许 $z_r\to2^{-1/2}$，(1) 也允许平均分叉恰取 $3/4$；该分支尚待独立的单源分叉或热响应估计。
