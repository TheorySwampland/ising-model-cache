# 原分离球壳在每个截止以前的累计正偏离

在同一原临界自由态上沿用[分离球壳稿](overlap-shell-ratio.md)的欧氏球记号
\[
 B_R=\sum_{|z|\le R}G(z)^2,\quad U_R=B_{2R}-B_R,\quad
 J_R=(B_{3R}-B_R)/U_R,\quad j_*=\log3/\log2 .
\]
置 \(I(r,s)=\int_r^s(J_t-j_*)_+\,dt/t\)。采用相邻研究稿的[原四点与实际泡图增长环数估计 (1)](../../critical-3d-ising-lorentzian/work/bubble-amplitude-budget.md)，继承其加权四点、局部树图、壳清除及非仿射极限论证的研究地位。则对固定充分大的 \(R_0\)，存在模型常数 \(c>0,C<\infty\)，使
\[
 I(R_0,S)\ge c\log\log S-C
 \qquad(S\ge R_0),\qquad
 \limsup_{r\to\infty}(\log r)(J_r-j_*)_+\ge c .                       \tag{1}
\]
这是对全部实际半径前缀的约束，连 \(J_r\) 有没有极限都不必预设。过去用历史最大泡图只得 \(\sqrt{\log\log S}\)；这里在每次泡图增长时支付那一段的壳比偏离，再与全部前缀所允许的增长次数合并。

## 用相邻两段的偏离支付泡图增长

固定 \(D=2\)，令 \(X_i=\lfloor\exp(D^i)\rfloor\)，\(I_i=I(X_i,X_{i+1})\)，另记 \(B^Q_s=\sum_{|z|_\infty\le s}G(z)^2\)，以便原样使用邻稿的立方计数。在全部充分大的 \(i\) 上有
\[
 u_i=\log(B^Q_{X_{i+1}}/B^Q_{X_i})\le C_D+C(I_{i-1}+I_i).            \tag{2}
\]
先在 \([X_{i-1},X_i/2]\) 选一个 \(r\)，使 \(U_r\le C_D B_{X_i}/\log X_i\)。确实以 \(dt/t\) 在此区间积分 \(U_t\)，每个格点至多计 \(\log2\) 的权重，区间对数长度则与 \(\log X_i\) 同阶。对 \(X_i\le t\le X_{i+1}\)，[球壳的两起点估计 (11)](overlap-shell-ratio.md)给
\[
 U_t\le C\exp[C(I_{i-1}+I_i)]\,B_{X_i}/\log X_i .
\]
由 \(X_i\) 向上经过至多 \(C_D\log X_i\) 个二倍壳便到 \(X_{i+1}\)，终点可取不完整壳。故欧氏泡图比值至多 \(C_D\exp[C(I_{i-1}+I_i)]\)。MMS 向内缩放或固定倍率泡图比较给 \(B_r\le B_r^Q\le B_{\sqrt3r}\le C B_r\)，即得 (2)。这里 (2) 是每一段的局部费用，大跳也须在自己的半径附近支出。

取 \(0<\theta<(\log D)/2\)，记 \(k_N=\#\{1\le i<N:u_i\ge\theta\}\)，\(f_N=\log^+(B^Q_{X_N}/\log X_N)\)。原 Duminil-Copin–Panis 下界的[球壳推论](overlap-shell-ratio.md)给 \(U_r\ge c/B_{Cr}\ge c'/B_{2r}\)。所以 \(B_{2r}^2-B_r^2\ge c'\)，二倍求和得 \(B_R\ge c\sqrt{\log R}\)。将 \(\sum_{i<N}u_i=\log B^Q_{X_N}-O(1)\) 中的低增长项用 \(\theta\) 盖住，对其余各项才用 (2)，从而
\[
  (\tfrac12\log D-\theta)N\le C_D(1+k_N)+C I(R_0,X_N).                \tag{3}
\]
固定早期项已吸收。原四点与泡图估计给 \(k_N\le C(1+\log N+f_N)\)。另一方面，[壳比的历史积分上界 (9)](overlap-shell-ratio.md)与欧氏球、立方的固定倍比较给 \(f_N\le C+C I(R_0,X_N)\)。这在 (3) 中给 \(I(R_0,X_N)\ge cN-C\)（减小 \(c\) 后吸收 \(\log N\)）。任意 \(S\) 在相邻两截止间用积分单调性，得到 (1) 第一式。若第二式的上极限小于第一式中某个更小的 \(c\)，则最终的正部积分上盖为该小常数乘 \(\log\log S\) 加常数，矛盾。

## 近边缘的每个截止都需积累足够泡图

还能将振幅下界落在当前截止。设有 \(K<\infty\)，使对每个充分大的 \(i\) 都有 \(I_i\le K\)。这个假设允许在任一具体半径上发生窄的偏离。则存在 \(\delta_K>0\) 使
\[
        B_R\ge c_K(\log R)^{1+\delta_K}
                      \qquad(R\text{ 充分大}).                        \tag{4}
\]
确实 (2) 给每个 \(u_i\) 共同的上界 \(C_D+2CK\)。利用相同的 \(\sqrt{\log X_N}\) 下界，按阈值 \(\theta\) 分开求和就有 \(k_N\ge c_K N-O(1)\)。代回环数上界给 \(f_N\ge c'_K N\)，固定倍比较及两个相邻截止的 \(\log X_N\) 可比，即得 (4)。该假设在 \((J_r-j_*)_+\le K'/\log r\) 时自动成立。

特别当真实模型若选出边缘二点指数，又有 \((J_r-j_*)\log r\to\alpha\in\mathbb R\)，必有 \(\alpha\ge c>0\)。如何由这个有符号读数恢复轴向磁化关联的对数修正，见[球壳偏离与固定二点振幅](shell-amplitude.md)。原模型是否选择边缘指数或该具体修正仍未确定。

## 同一累计偏离到达降温模型的原锐长度

令 \(t=\beta_c-\beta\ge0\)，\(G_\beta\)、\(J_r^\beta\) 分别为温度参数 \(\beta\) 的零场自由态二点函数及以它构成的同一壳比，\(L(\beta)\) 为通量阈值固定的原锐长度。对任意固定 \(0<\beta_0<\beta_c\)，有
\[
 \int_{R_0}^S(J_r^\beta-j_*)_+\frac{dr}{r}
       \ge c\log\log S-C,\qquad
 \beta_0\le\beta\le\beta_c,\quad R_0\le S\le L(\beta).                \tag{5}
\]
这允许两个起点各自先降温并取各自的实际红外截止。为得此式，先在原微观格上作统一点态比较
\[
                 0\le G(z)-G_\beta(z)\le C\sqrt t.                    \tag{6}
\]
只需考虑小正 \(t\)。取中心自由格立方的半径 \(N\asymp t^{-1/2}\)。若 \(|z|_\infty\le N/2\)，两端点离边界至少 \(N/2\)。[六面反射的临界自由盒误差](../../critical-3d-ising-lorentzian/work/marginal-bubble-response.md)至多为 \(C\chi_{CN}/N^3\le C/N\)，最后用原红外界。在此同一有限自由盒上用 Lebowitz 四点不等式对温度从 \(\beta\) 积分到 \(\beta_c\)。导数至多是两种交叉二点乘积对盒内全部键之和，GKS 允许每个因子用全格临界 \(G\) 上盖。对每个键方向用 Cauchy–Schwarz，所得和至多 \(CB_{CN}\le CN\)，因为 \(G(z)\le C/(1+|z|)\)。\(\beta\) 的无限自由态再从上支配该盒的同温二点，合计误差 \(C/N+CtN\)。若 \(|z|_\infty>N/2\)，直接用临界红外界即可，证明 (6)。

把 (6) 用在两个实际壳的 \(\ell^2\) 范数，归一化分母取 \(\sqrt{U_r}\)，得到
\[
       |J_r^\beta-J_r|\le C\min\{1,\sqrt{t r^3/U_r}\}
                       \le C\min\{1,r^2\sqrt t\}.                     \tag{7}
\]
具体地，两份格点向量相减的范数至多 \(C\sqrt{t r^3}\)，两个临界壳的范数由 \(J_r\le C\) 同时上盖为 \(C\sqrt{U_r}\)。相对误差小时分母在两端可比，范数比平方即给第一式。其余情况用 \(J_r^\beta\le C\)，由任意温度的原 MMS 向内比较得到，常数一致。第二式用 \(U_r\ge c/B_{Cr}\ge c'/r\) 及原红外界。故截至 \(S'=\min(S,t^{-1/4})\)，以 \(dr/r\) 积分 (7) 的误差为 \(O(1)\)。在原锐长度区间已有 \(L(\beta)\le Ct^{-2}\)，见[温度磁化率与原锐长度的比较](../../critical-3d-ising-lorentzian/work/marginal-bubble-response.md)。所以 \(S\le L(\beta)\) 意味着 \(\log\log S'\ge\log\log S-O(1)\) 于大截止上成立。先在 \(S'\) 使用 (1)，再用降温态正部积分对截止的单调性，就得 (5)。它约束的是累计量；单个接近锐长度的壳比仍允许有显著温度偏差。
