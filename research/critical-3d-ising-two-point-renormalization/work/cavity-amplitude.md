# 从两个小球的原格外部预测反演固定振幅

在[两球分隔定理](separated-ball-prediction.md)的同一临界最近邻原态改用给定候选 $1\le p<3/2$ 的**绝对**磁窗规范
$$
           X_R^{(p)}(f)=R^{-3+p/2}\sum_z f(z/R)\sigma_z .
$$
在以原点为球心、半径为 $\epsilon$ 的球 $A$ 中取 $f=1_A$。记 $T_R(\epsilon)$ 为 $X_R^{(p)}(1_A)$ 用**只剔除单球**后全部外部原自旋线性预测的最小残差方差。再取相同半径、球心距离一的第二球 $B$（$\epsilon<1/2$），记 $B_R(\epsilon)$ 为两球之并外部的非线性最优预测与线性最优预测之差在两个球磁化上的交叉协方差。第二球球心取 $e_1$。这两项用不同的外部观测区域，均保留全部相应的微观外部自旋。下文取单位球定义 $T_R(1)$ 时只使用第一项。

**库仑候选。** 在 $p=1$ 时，仅测一个单球的标量便有
$$
      T_R(1)\longrightarrow T_*\in(0,\infty)
      \quad\Longleftrightarrow\quad
      G(x)\sim \frac{45 T_*}{16\pi^2|x|} .                              \tag{1}
$$

**较大指数。** 取 $1<p<3/2$、$\alpha=(3-p)/2$。设 $J_*>0$。以下两个原格条件合在一起，等价于各方向一致的固定振幅 $G(x)\sim A|x|^{-p}$：
$$
 \begin{gathered}
   0<\liminf_R T_R(1)\le\limsup_R T_R(1)<\infty,\\
   \lim_{\epsilon\downarrow0}\limsup_{R\to\infty}
       \left|\frac{B_R(\epsilon)}{T_R(\epsilon)^2}-J_*\right|=0,\\
   A=\frac{4^\alpha\Gamma(3/2+\alpha)}
            {\pi^{3/2}|\Gamma(-\alpha)|\,c_p J_*},\qquad
   c_p=2^{3-p}\pi^{3/2}\frac{\Gamma((3-p)/2)}{\Gamma(p/2)} .            \tag{2}
 \end{gathered}
$$
取 $R\to\infty$ 后才将两个球收小；后一行把一条离原点的观测与绝对振幅直接换算。反演均无需事先假定正则变化。上述原格判据的极限值还未确定。

## 小球内部的线性残差与球间跳核

在原有 $q_R=G(Re_1)$ 规范，单球方差的任一切向极限是 $T_K(\epsilon)=\langle1_A,G_A1_A\rangle$，两球交叉项极限是 $B_K(\epsilon)=\langle1_A,G_{A\cup B}1_B\rangle$。这是[分隔与精度对偶 (2)–(3)](separated-ball-prediction.md)；以指示窗代替光滑窗时，用球内的光滑窗在体协方差范数逼近即可。原格边带的残差同样由原磁化方差控制，统一小距离可积性、边界零体积给该逼近的一致性。$T_K(1)>0$ 由一个球内光滑势的变分下界得到，各切向中还一致有上下盖（上盖用原有限窗方差，下盖由紧性和子列极限反证）。故原格 $T_R(1)\asymp R^p q_R$。在 (1) 或 (2) 的假设下，按 $R^p G(R\,\cdot)$ 可取绝对切核，每条半径序列都有更细子列。以下的 $K$、$T_K$、$B_K$ 均用这份绝对规范；相同的变分定理仍然适用。

对任一绝对切核，记其精度的局域梯度系数为 $b\ge0$、跳跃密度为 $j(z)$。质量项 $a$ 为零：$K(re_1)\gtrsim r^{-3}$ 于 $r\ge1$，故 $\int_{\mathbb R^3}K=\infty$；Tonelli 给 $1/\psi(0+)=\int K$。任意固定单位向量 $e$ 上有
$$
 \lim_{\epsilon\downarrow0}B_K(\epsilon)/T_K(\epsilon)^2=j(e),\qquad
 \lim_{\epsilon\downarrow0}\frac{4\pi}{45}\frac{\epsilon^5}{T_K(\epsilon)}=b.
                                                                         \tag{3}
$$

为证第一式，取 $u=G_{A\cup B}1_B$，令 $I_A=\int_Au,\ I_B=\int_Bu$、$T=T_K(\epsilon)$。记 $j_\pm$ 为跨球跳核的最大最小值（上标 $+$ 对应最大），由双球方程与正性
$$
 j_-T I_B\le I_A\le j_+ T I_B,\qquad
 T\le I_B\le T+j_+T I_A .
$$
两球全残差的交叉项正是 $I_A$，$T\to0$ 由自由协方差的球内积分上界。对连续的离零跳核 $j_\pm\to j(e)$，故夹逼得极限，局域切核也成立。

第二式中 $b=\lim_{s\to\infty}\psi(s)/s$ 由完整 Bernstein 表示给出。单球变分式按 $x=\epsilon y$ 和 $v(x)=\epsilon^2w(y)$ 缩放，$\epsilon^{-5}T_K(\epsilon)$ 等于单位球上用符号 $\epsilon^2\psi(|\xi|^2/\epsilon^2)$ 所得的扭转刚度，即常数源 $1$ 的总势。该符号不小于 $b|\xi|^2$，并在每个固定光滑试探的能量中收敛到它（用 $\psi(s)\le C(1+s)$）。若 $b>0$，先取固定试探再取上确界，配合能量的反向界，得单位球 Laplace 扭转刚度除以 $b$；若 $b=0$，按任意常数放大一个正积分的固定试探，得到 $+\infty$。$-\Delta v=1$ 在单位球内的零边界解为 $(1-|y|^2)/6$，其积分为 $4\pi/45$。遂得 (3)。

## 只用单位球距识别全尺度极限

在 (1) 中以单球缩放得每个绝对切核满足 $T_K(r)=T_* r^5$，因为半径 $rR$ 上的单球实验就是宽 $R$ 的半径 $r$ 球，磁窗系数比为 $r^{3-p/2}$。非整格半径用相同的实半径约定或内外半径相差 $O(1)$ 的球逼近；由投影的变分收敛，二者沿同一切向到相同球域。故 (3) 给 $b=4\pi/(45T_*)>0$。单位球中的扭转刚度已经等于仅带 $b|\nabla v|^2$ 时的上界。若 $j\not\equiv0$，加入的跳跃能量在每个非零紧支势上严格正，取完整能量的变分极大元（球内逆施于 $1$）就严格低于该上界。因此只能有 $\psi(s)=bs$，所有绝对切核为 $1/(4\pi b|x|)$，得 (1)。正向代入库仑切核即得相应极限。

结合仓内额外的[逐点 Yukawa 展开 (1)](../../critical-3d-ising-uniqueness-scale-path/work/pointwise-difference.md)，第一项还给出无须选分支的实际极限。该稿给 $q_R=(4\pi R)^{-1}\int e^{-R\sqrt y}\rho(dy)+O(R^{-2})$，$\rho$ 为一份固定有限正测度。令 $A_0=\rho(\{0\})/(4\pi)$。若 $A_0>0$，原模型具有全尺度固定库仑振幅；若 $A_0=0$，上面的 $T_R(1)\asymp Rq_R$ 给趋零。故在 $p=1$ 规范下总有
$$
          \lim_{R\to\infty}T_R(1)=\frac{16\pi^2}{45}A_0 .
$$
[折叠壁根簇的第 $R$ 层占点期望](local-displacement.md)在同一输入下趋于 $\pi A_0$。这两项的极限允许同时为零；要判定库仑振幅确实存在且为正，仍须决定低质量原子。

在 (2) 中已有 $R^p q_R\asymp1$，故各绝对切核在全空间满足 $K(x)\asymp |x|^{-p}$。于是 $\nu([0,\infty))=\lim_{r\downarrow0}4\pi rK(re_1)=\infty$，并有 $b=\lim_{s\to\infty}1/[s S(\sqrt s e_1)]=0$，第二个极限用 $s/(s+m^2)\uparrow1$。由 (2) 的两层极限对每一切核使用 (3)，得 $j_K(e_1)=J_*$。对任何固定 $t>0$，在同列把宽放大到 $tR$，其绝对切核为 $K_t(x)=t^p K(tx)$，所以 $j_{K_t}(x)=t^{6-p}j_K(tx)$。因此各切核在一切非零点共享 $j_K(x)=J_*|x|^{-(6-p)}$，用到了原模型角向输入。此时 $a=b=0$，全精度由跳核唯一确定，为 $\psi(|\xi|^2)=(A c_p)^{-1}|\xi|^{2\alpha}$，常数来自分数 Laplacian 的热核表示。取 Fourier 倒数得到唯一绝对切核 $A|x|^{-p}$，离零紧集上的紧性给原格各方向一致渐近。反过来若原固定纯幂成立，将其唯一切核代入球域极限及 (3) 即得全部条件。

这些读数有可区分的物理来源。单球线性残差只需二点函数。两球的 $B_R$ 则由实际微观外部的条件均值构成，最近邻分隔把它等同于连续精度的跳跃读数。直接跨越两球的长键会在这一等式中留下球内条件协方差项。
