# 一枚临界无限磁簇的穿壳占站

取真正的三维最近邻临界无限自由态，假设所有方差归一化磁场子列高斯。设 $K^1$ 是 Panis 的一份 $0\infty$ 有源电流加独立真空的原点分量，$K^2$ 是两份独立 $0\infty$ 有源电流总图的原点分量。两种分量都几乎必然无穷。先取两枚远端的极限时，$K^2$ 还等于[按原磁腿删损取权的双无源根的局部极限](incipient-vacuum-magnetic-loss.md)。以下读数直接在两个固定的无限体积概率律上测取。每次增加空间半径都可使用同一份样本。

取任一尺度列 $a\to\infty$，设 $U^{-1}\sum_z G(0,z)\delta_{z/a}\to C$ 在紧集上弱收敛，$U\asymp u_a$，$C$ 是无原点接触原子的非零磁核。用 $\mu_a^i=U^{-1}\sum_{z\in K^i}\delta_{z/a}$。对任意光滑非负紧支撑 $h$，
$$
  \lim_{a\to\infty}E e^{-\mu_a^1(h)}
      =v_h(0),\qquad
  v_h=(I+C h)^{-1}\mathbf1,\qquad
  v_h(0)^2\le\liminf_a E e^{-\mu_a^2(h)}
     \le\limsup_a E e^{-\mu_a^2(h)}\le v_h(0).
                                                                        \tag{1}
$$
$C$ 表卷积，$h$ 表乘法。$v_h(0)$ 是以 $C$ 为 Green 核的从属 Brownian 运动从原点出发、至其寿命终点所积占时的 Laplace 变换。因而 $\mu_a^1$ 在局部有限测度上依分布收敛到单条这样的占时。纯正质量 $C=m^2(-\Delta+m^2)^{-1}$ 给出生成元 $m^{-2}\Delta$ 和独立的率一指数寿命；$C(x)=c|x|^{-3/2}$ 给出终身运行的各向同性 $3/2$ 稳定过程，其时间规范由 $c$ 确定。[两磁窗之间的过程表示](../../critical-3d-ising-lorentzian/work/current-occupation-limit.md) · [原两点的格和连续 Markov 参照](../../critical-3d-ising-lorentzian/work/lattice-magnetic-markov-reference.md)

## 将一枚远端先送到无穷

普通双无源在一组有限站上各以 $h(z/a)/U$ 开独立钟。记截至 $t$ 已删的全部整簇为 $J_t$、余域为 $D_t$。钟数和普通无源根均几乎必然有限，后者用所余 $rG(0,re_1)\to0$。对任意先固定的有限洞 $J$，取 $D=H-J$，定义
$$
 H_D(x)=\lim_{|b|\to\infty}G_D(x,b)/G_H(0,b),\qquad
 0\le H_D(x)\le1,\qquad H_H(x)=1 .                                  \tag{2}
$$
删站取零。对未删 $x$，分子除原 $G_H(x,b)$ 是单色 $xb$ 源清空 $J$ 的全部邻键的概率除以真空清空同批键的概率。柱事件的 IIC 极限给存在性，原磁核的固定平移比趋一，增域给上下盖。[有源电流的局部极限，Panis 定理 3.1](https://arxiv.org/html/2406.15243v2#S3.SS1) · [原格固定平移比 (2)](../../critical-3d-ising-lorentzian/work/lattice-magnetic-markov-reference.md)

在给定 $D_t$ 的剩余普通图，第 $y$ 站下一次响钟时，$G_{D_t}(x,b)$ 的预期下降是 $G_{D_t}(x,y)G_{D_t}(y,b)$。给定已删的有限洞逐点先令 $|b|\to\infty$；被积量对固定 $a$ 与有限钟窗可由未删 $G(x,b)/G(0,b)$ 一致控制。于是向量 $H_t=(H_{D_t}(x))$ 的精确条件漂移为 $-T_t V H_t$，这里 $T_t(x,y)=G_{D_t}(x,y)/U$、$V_{yy}=h(y/a)$，只在包含各测试的固定倍 $a$ 盒中作矩阵计算。对各个起点还有
$$
 E^{x\infty,0} e^{-\mu_{a,x}^1(h)}
      =E_{00}H_1(x),\qquad
 E^{x\infty,x\infty} e^{-\mu_{a,x}^2(h)}
      =E_{00}H_1(x)^2.                                               \tag{3}
$$
左端格点势 $h(z/a)$ 在盒中固定，$\mu_{a,x}^i$ 从 $x$ 的分量计站。确实在有限端点时，钟没有揭中源分量的未归一权，分别是余域磁腿和余域中两条磁腿的乘积。双源同根使两条腿属于同一总分量，钟避开它一次即够。先固定所有格点及钟窗，再送磁端到无穷。根成员对局部收敛的传递用极限中唯一无限分量，簇内有限接通及簇外有限闭边界各有见证；(3) 由有限钟窗和 (2) 的有界收敛得到。一次访问给 $P^{x\infty,0}(z\in K_x^1)=G(x,z)$。[三维剩余分支的簇成员与一访](../../critical-3d-ising-lorentzian/work/current-ergodic-intersection.md)

## 固定实际起点的占时律

记 $P=T_0$、$R_t=P(I+tVP)^{-1}$，有限盒内积取 $a^{-3}\sum$。对固定测试 $f$、$b_t=(I+tVP)(I+VP)^{-1}f$ 有
$$
 \sup_{0\le t\le1}E\|(T_t-R_t)b_t\|_2^2=o(1),\qquad
 \frac{d}{dt}E\langle b_t,H_t\rangle
           =E\langle (R_t-T_t)b_t,V H_t\rangle .                    \tag{4}
$$
首式是[同一余域内局部磁势的平方跳估计 (3)](protected-root-distance-order.md)，此处只用一个胞。其噪声对有界测试在 $|u-y|\le\epsilon a$ 的费用由 $C u_{\epsilon a}/U$ 上盖，余下由该胞宽窗的原四阶缺口乘 $C_\epsilon$ 上盖。无接触原子和原场全高斯支付二者。固定盒压缩的 $P$ 在连续测试上强收敛至 $C$，行和有界，故确定的 $b_t$ 族在二范数可由有界测试紧逼近；$L^2$ 噪声上界处理逼近差。第二式由 (2) 的漂移、$b'_t=V R_t b_t$ 及矩阵对称性得到。由于 $0\le H_t\le1$，右边时间积分趋零，于是 $E\langle f,H_1\rangle\to\int f\,v_h$。$v_h$ 限于所用盒的解在盒内就是全空间解。过程的 Feynman–Kac 公式给 (1) 中的表示。它对起点连续，例如平移同一路径，两个光滑势之差用连续模乘较大紧盒的平均占时上盖。

取 $f$ 为支撑在原点的 $\epsilon$ 邻域内、积分一的光滑函数。依平移不变性，平均起点的势与固定原点的势相差至多 $\omega_h(2\epsilon)E|K_0^1\cap Q_{La}|/U$；后一期望等于 $u_{La}/U=O_L(1)$。依次送 $a\to\infty$、$\epsilon\downarrow0$，得到 (1) 首式。相同一访给紧集上的紧性；Laplace 泛函决定单源极限。双源上下盖是 (3) 对 $0\le H_1(0)\le1$ 取平方及 Jensen，保留同一张真实余域。

## 全部平方泡分支共用的厚壳

取 $A_r=\{z:r\le|z|_2\le2r\}$、$N_r^i=|K^i\cap A_r|$，$u_r=\sum_{Q_r}G$。在原轴向两点的平方泡中抽半径，$d\pi_L(r)$ 为 $r^2q(r)^2\,dr$ 于 $[1,L]$ 的归一概率，取格量时半径取整。对每个 $\gamma>0$，全高斯要求
$$
 \lim_{L\to\infty}\int E\!\left[\left(\frac{u_r}{N_r^i}\right)^\gamma\right]
          d\pi_L(r)=+\infty,\qquad i=1,2 .                           \tag{5}
$$
因此任一种真正的无限磁簇，任意正阶逆矩在一列平方泡截止上有界，都足以证明原场有非高斯子列。两个 $N_r^i$ 在有限尺度至少为跨过厚壳的格步数的常数倍，各自的逆矩有限。取 $U=u_r$，选 $h\in C_c^\infty$，$h\ge1$ 于 $\{1\le |z|\le2\}$，支撑于 $\{3/4<|z|<9/4\}$。以下说明为何一项判据同时覆盖两种谱形。

对任一无白接触的磁切核，若其逆符号不是仿射，则相应过程具有在每个非零距离都严格为正的 Lévy 跳密度。从原点留在小球一小段时间后，可在触及 $\operatorname{supp} h$ 之前跳进足够远的一枚定球，此事件有正概率。可把所需幅度的跳从其余部分作 Lévy 分解，限制首次大跳的时刻、落点及此前小跳和扩散的位移。其后以正概率一直避开 $\operatorname{supp} h$。具体地，设该支撑包含在固定球 $B$，把 $B$ 扩大一个单位得 $B'$。从 $B$ 内任一点出发，在 $B'$ 的平均余占时至少是 $C$ 的单位球质量。由强 Markov 性，从远处 $z$ 击中 $B$ 的概率至多 $\int_{B'} C(v-z)\,dv/C(B(0,1))$。三维正质量谱的径向 Green 在无穷处趋零，故可把此上盖压到一半以下。若是单一正质量的仿射逆，Brownian 运动有正概率在第一次出起点小球前终止。两种情形都给
$$
 p(C)=\Pr_0\!\left\{\int_0^\zeta h(X_s)\,ds=0\right\}>0,\qquad
 v_{th}(0)\downarrow p(C).
$$
纯无质量 Brownian 的确定连续穿壳与这一步的假设不同。在平方泡取样的任意子极限中，切核几乎处处无白接触，且空间正谱中从归一质量混合抽两次所得质量之和有连续指数律。故几乎处处可排除零质量的纯 Coulomb 核。余下各核都属于刚处理的情形。[原平方泡的质量恒等式 (1)–(5)](marginal-kinetic-matching.md#原平方泡抽取的磁质量) · [两类切核的原泡选取](bubble-short-magnetic-root.md)

若 (5) 在某列截止有界，抽其中一列使平方泡的归一两点剖面依分布收敛。可在共同耦合上逐个收敛剖面应用 (1)，因为该式适用于每条收敛的原半径列，$u_r$ 的规范亦由同一剖面在立方上的质量确定。近端有限半径的泡份额趋零。对每个先固定的 $t>0$，由 $x^{-\gamma}\ge(e/\gamma)^\gamma t^\gamma e^{-tx}$ 和 $N_r^i/u_r\le\mu_r^i(h)$，该有界的上盖至少为
$$
       (e/\gamma)^\gamma t^\gamma\,E_{\rm tan}[v_{th}(0)^2]
       \ \ge\ (e/\gamma)^\gamma t^\gamma\,E_{\rm tan}[p(C)^2] .
$$
这里先对所抽剖面用 Fatou，再令 $t$ 增大。最后一个期望严格为正，无需各切核的避壳率有预设的一致下盖。矛盾证明 (5)。原模型若只能给 $N_r^i\ge cr$ 或 $u_r$ 除以发散的对数幂，均仍容许 (5)。下一项是无限根在一枚真正必经的厚壳内的低占站率；有界的任意正阶逆矩已经足够。
