# 用一个分离球壳的加权和恢复固定二点振幅

取[原球壳的记号](overlap-shell-ratio.md)。固定 \(0\le\gamma\le1\)，置 \(p=(3+\gamma)/2\)、\(a=\log3,\ b=\log2\)，并设
\[
 d=d(\gamma)=\frac{\int_0^a e^{\gamma t}dt}{\int_0^b e^{\gamma t}dt},
 \quad h(t)=1_{(0,a)}(t)-d1_{(0,b)}(t),\quad
 K(t)=-e^{-\gamma t}\int_{-\infty}^t e^{\gamma v}h(v)dv .
\]
\(K\) 连续、支撑在 \([0,a]\)，在内部严格为正。以 \(x=\log R\)，定义单个原模型读数
\[
 W(x)=e^{-\gamma x}\sum_{z\ne0}
            K(\log|z|-x)G(z)^2 .
\]
则对给定 \(A>0\)，有沿所有方向、所有充分大格点的等价式
\[
 G(z)\sim A|z|^{p-3}
 \quad\Longleftrightarrow\quad
 W(x)\longrightarrow 4\pi A^2\int_0^a e^{\gamma t}K(t)dt .           \tag{1}
\]
这里选择的是原格点振幅。对固定光滑窗，这还使 \(b_R R^{(3+p)/2}\) 有正有限极限，故得到同一固定纯幂归一化下的非零场子列及沿各场子列的全部混合矩；全场唯一性仍要控制高阶。

## 从加权球壳反演原格非接触核

令 \(\sigma\) 是 \(\sum_{z\ne0}G(z)^2\delta_{\log|z|}\)。设 \(W(x)\to L\in(0,\infty)\)，对任意 \(x_i\to\infty\) 考虑 \(\tau_i(dv)=e^{-\gamma(x_i+v)}\sigma(x_i+dv)\)。由于 \(K\) 在任一固定内段上有正下界，\(W\) 的晚尺度上盖给 \(\tau_i\) 的局部统一质量界。每个模糊聚点 \(\tau\) 在所有单位区间上有同一个质量上界，且对任意 \(t\in\mathbb R\)
\[
 \int k(v-t)\tau(dv)=L,\qquad k(v)=e^{\gamma v}K(v).                  \tag{2}
\]
确实左边以 \(\tau_i\) 代入正好为 \(W(x_i+t)\)。核 \(k\) 的实 Fourier 变换处处非零。它在零点为正。在 \(\xi\ne0\) 若消失，由 \(k'=-e^{\gamma v}h(v)\)，令 \(s=\gamma+i\xi\)，将得到
\[
                   d e^{sb}=e^{sa}+d-1 .
\]
因 \(d e^{\gamma b}=e^{\gamma a}+d-1\) 且 \(d>1\)，三角不等式取等要求 \(e^{i\xi a}=e^{i\xi b}=1\)，与 \(a/b\) 无理矛盾。包括 \(\gamma=0\) 时该论证也成立。因此 (2) 唯一给 \(\tau=(L/\int k)dv\)。具体地，减去这份常数测度，所得温和分布与反向 \(k\) 的卷积为零。其 Fourier 变换乘 \(\widehat k(-\xi)\) 为零；对任何紧支光滑频率测试除以这个从不消失的光滑函数，即得该分布为零。这里用到紧支可积核与温和分布的卷积定理。

记 \(C_0=L/\int k\)。于是以 \(x_i=\log R\) 平移的平方壳测度除以 \(R^\gamma\) 后在紧区间趋于 \(C_0e^{\gamma v}dv\)，特别 \(U_R\asymp R^\gamma\)。MMS 的 \(U_R\le C H_R^2/R^3\) 给 \(H_R\ge c R^p\)；各二倍壳原磁化率由 Cauchy–Schwarz 至多 \(C R^{3/2}\sqrt{U_R}\)，向内求和得 \(H_R\le C R^p\)，同时排除归一化位移原子。由[原环带紧性和切线径向性](overlap-shell-ratio.md)，格胞密度 \(R^{3-p}G(\lfloor Rz\rfloor)\) 在穿孔紧集上的聚点均为非负径向函数 \(g\)。其平方的对数半径推前为上述同一极限，故 \(4\pi r^3g(r)^2=C_0r^\gamma\)。于是所有方向和半径给同一振幅 \(A=\sqrt{C_0/(4\pi)}\)。逆向由紧环带的 Riemann 和即得。原光滑窗方差再用相对半径 \(\epsilon\) 内的质量 \(O(\epsilon^p)\) 控制碰撞，便得其精确极限 \(R^{-3-p}V(1/R)\to A\iint \psi(x)\psi(y)|x-y|^{p-3}\,dx\,dy\)。

## 一个只需要积分的固定振幅条件

所有大 \(x\) 处 \(W(x)>0\)，且几乎处处有
\[
        W'(x)=e^{-\gamma x}U_{e^x}(J_{e^x}-d).                        \tag{3}
\]
这是逐段求导，因 \(K'+\gamma K=-h\)，而格点测度在紧对数区间内只有有限个原子。由此，若
\[
                \int_{R_0}^\infty |J_r-d|\,dr/r<\infty,              \tag{4}
\]
则 (1) 的左右两侧均对某个 \(A>0\) 成立。无需另假定 \(J_r\to d\)。为证，取 \(\delta=\log(4/3)\)，把整个 \((e^x,2e^x]\) 壳放进 \(K(\cdot-x+\delta)\) 的统一正内段，可得 \(e^{-\gamma x}U_{e^x}\le C W(x-\delta)\)。所以 \(|W'(x)|\le C |J_{e^x}-d| W(x-\delta)\)。对过去的运行上确界作积分上盖，Gronwall 及 (4) 先给 \(W\) 全尾有界，再得 \(W'\) 可积。若其有限极限是零，记 \(m(x)=\sup_{y\ge x}W(y)\)，从无穷远反向积分得
\[
 m(x)\le C m(x-\delta)\int_x^\infty |J_{e^t}-d|dt .
\]
右边系数趋零，沿固定步长迭代使 \(m(x)\) 比任意 \(e^{-Mx}\) 更快下降。另一方面 Duminil-Copin–Panis 原壳下界 \(U_r\ge c/B_{Cr}\ge c'r^{-3}\)，用上述平移得 \(W(x)\ge c'' e^{-(\gamma+3)x}\)，矛盾。这证出所需的严格正极限。

## 原格比值的次阶项决定磁振幅的对数修正

只假设 \(J_R\to d(\gamma)\)。已有[双倍率分离壳定理](overlap-shell-ratio.md)给以 \(U_R\) 归一的对数平方壳极限为 \(e^{\gamma v}dv/\int_0^b e^{\gamma t}dt\)，并在环带上给对应的磁二点极限。以 \(K\) 作测试，得到
\[
 \frac{W(\log R)}{R^{-\gamma} U_R}\to
 \frac{\int e^{\gamma t}K(t)dt}{\int_0^b e^{\gamma t}dt}
 =d'(\gamma)>0 .
\]
最后的等式由 \(k'=-e^{\gamma t}h(t)\) 分部积分，再对 \(d(\gamma)\) 的商求导。令 \(A_R=R^{3-p}G(\lfloor R\rfloor e_1)\)，环带收敛也给 \(A_R^2/W(\log R)\) 有正有限极限，与方向无关。于是存在 \(\epsilon_R\downarrow0\)，对全部 \(S\ge R\) 有
\[
 \left|\log\frac{A_S}{A_R}
       -\frac1{2d'(\gamma)}\int_R^S(J_r-d)\frac{dr}{r}\right|
 \le\epsilon_R\left(1+\int_R^S |J_r-d|\frac{dr}{r}\right).          \tag{5}
\]
这是对 (3) 的对数形式积分，两个端点的原轴振幅以 \(W^{1/2}\) 替换仅产生一致的 \(o_R(1)\)。特别，若 \((J_R-d)\log R\to\alpha\in\mathbb R\)，则沿所有格点方向
\[
          G(z)=|z|^{p-3}(\log |z|)^{\alpha/(2d'(\gamma))+o(1)} .
\]
若 \(\alpha=0\)，上式只确定对数幂为零。在边缘 \(\gamma=0\) 时，另采用[实际增长环与原四点估计](shell-excursion.md)就有 \(\alpha\ge c>0\)，并排除 (4) 的发生；该输入不用于反演或 (3)–(5)。
