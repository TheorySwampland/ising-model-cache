# 用平面条件副本分解闭区域通量

固定原临界自由态 $\mu$、方向 $e=e_\nu$、格距 $a=1/R$ 与 $A=A_R=(R^3\chi_R)^{1/2}$。取一个固定的非退化轴向长方体，对应微观半开格盒 $D$。令 $\tau(x)=x+1_D(x)e$，$\mu_D$ 为从 $\mu$ 按 $z_x=\sigma_{\tau(x)}$ 复制的律。$R(\mu_D-\mu)$ 对原光滑磁积的读数是[锐边界平移通量][sharp]，它包括跨界及重叠磁源。下文沿用这个前向号。结论先针对一个盒，不假设任意水平集的隐藏自旋也组成单层。

## 正则化出射面

设入面 $I=\{y\in D:y-e\notin D\}$、出面 $O=\{x\in D:x+e\notin D\}$、$U=O+e$。$I$ 是被遗漏的输入面，$U$ 是被读两次的输入面。去掉输出 $O$ 后，$\tau:\Lambda\setminus O\to\Lambda\setminus I$ 是双射，逆记 $r$。板宽最终大于两个格距，$U$ 的外邻域避开 $I$。

从原样本 $\sigma$ 出发，给定 $\sigma_{U^c}$，独立地再抽一整体平面 $\widehat\sigma_U$，其律就是原模型在该条件下的平面 Gibbs 律。定义正的端点律 $\nu$ 为
$$
 z_x=\begin{cases}\widehat\sigma_{x+e},&x\in O,\\
                     \sigma_{\tau(x)},&x\notin O.
       \end{cases}
$$
两个端点 $\mu,\nu$ 都在原始全格自旋空间。对同一组普通线性磁观测 $X_z(f)=A^{-1}\sum_x f(x/R)z_x$ 比较，均不改磁源读法。

这里用到一个低维输入。经典红外界给三维最近邻单位耦合临界点 $\beta_c\le W/6<0.253$，其中 $W=1.516386\ldots$ 是简单立方格 Watson 积分。Fröhlich、Simon、Spencer §3 式 (3.3)（期刊第 86 页）给出 $N=1,\ v=3$ 的 $T_c\ge 3.956776\ldots$，在本文每无向键计一次、$k_B=J=1$ 的单位中 $\beta_c=1/T_c$；等价地 $W=\int_{[-\pi,\pi]^3}(1-\frac13\sum_j\cos k_j)^{-1}d^3k/(2\pi)^3$。故 $\gamma=4\tanh\beta_c<1$。任一单层有限矩形上的最近邻 Ising，包括来自其余固定格点的任意正负外场，都满足 Dobrushin 收缩。具体而言，翻转一个邻居对单点条件分布的总变差影响至多 $\tanh\beta_c$；影响矩阵一行之和至多 $\gamma$。逐步迭代给出距测试点 $L$ 之外边界条件的影响至多 $C\gamma^L$。对单点磁场扰动应用同一迭代，再对扰动点求和，给出截断协方差的绝对行和上界 $C/(1-\gamma)$。矩形边缘也满足这些估计。[Fröhlich–Simon–Spencer 的红外界][fss]；[三维归一化与 Watson 常数][critical]。

对固定紧复参数集取 $H_x=A^{-1}\sum_j\lambda_j f_j(x/R)$。给定输入面的外部 $\sigma_{U^c}$，令 $M(h)=E[e^{h\cdot\sigma_U}\mid\sigma_{U^c}]$。在 $U$ 坐标上记 $h_y=H_y$、$k_y=H_{y-e}$。两端复制法对该面的指数磁读数分别为 $M(h+k)$ 与 $M(h)M(k)$，其余磁因子完全相同。$|h\cdot\sigma_U|,|k\cdot\sigma_U|\le CR^2/A=o(1)$（用 $\chi_R\gtrsim R^{4/3}$）。指数映射在该复圆盘上有界 Lipschitz；用两份独立条件样本写复随机变量的方差，结合协方差行和界，
$$
 |M(h+k)-M(h)M(k)|
 \le C\sqrt{E|h\cdot(\sigma_U-m)|^2\ E|k\cdot(\sigma_U-m)|^2}
 \le C R^2/A^2 ,
$$
其中 $m=E[\sigma_U\mid\sigma_{U^c}]$。外部磁因子的绝对值期望由原磁指数矩上界控制，拉回原格后系数仍受固定光滑正包络支配。乘以 $R$ 后在稍大紧集用 Cauchy 公式，得到每个固定磁积 $P=\prod_i X_z(f_i)$ 的估计
$$
 |R(\nu P-\mu_D P)|\le C_{n,f}/\chi_R.                       \tag{1}
$$
若所有源与出射层缓冲，输出在这些源上逐构形保持锐复制值，(1) 的左侧恰为零。穿过面、同时读到两份旧坐标、磁窗互相重叠时使用完整协方差估计。一份平面副本就适用于所有固定磁阶。

## 几何似然的各面势

写 $H_S(s;h)=\beta_c\sum_{\langle y,y'\rangle\subset S}s_y s_{y'}+\sum_{y\in S}h_y s_y$，$Z_S(h)=\sum_s e^{H_S(s;h)}$。$h_I$ 是旧 $I$ 的外邻场，$h_U$ 是旧 $U$ 的外邻场；其余输入值按 $\sigma_y=z_{r(y)}$ 读取。两个场都在各自几何面附近确定。在含有边界和缓冲的有限自由盒计算，
$$
 \begin{split}
 B(z):=\log\frac{d\nu}{d\mu}(z)
  ={}&\beta_c\left[
       \sum_{\langle y,y'\rangle\subset\Lambda\setminus I}
          z_{r(y)}z_{r(y')}
            -\sum_{\langle x,x'\rangle\subset\Lambda}z_xz_{x'}\right]
       +\log Z_I(h_I)\\
    &+H_U((z_{y-e})_{y\in U};h_U)-\log Z_U(h_U).
 \end{split}                                                     \tag{2}
$$
第一行恢复旧系统未遗漏部分的能量并对 $I$ 求和，第二行就是独立抽取第二份 $U$ 的条件对数概率。原配分函数约去。各输出构形均可达到。第一行两个键和在远离边界的部分一一抵消，$r(y)$ 与 $y$ 至多相隔一步，剩余键全在边界的固定格宽内。将每条剩余键指派给最近的一面，用固定次序处理棱角，得到有界的局部项。$H_U$ 也只含有界的局部项。有限盒放大后此式稳定，给出原无限自由态的密度。

对于两个平面配分和，精确恒等式为
$$
 \log Z_S(h)-\log Z_S(0)
     =\sum_{i\in S} h_i\int_0^1 E_{S,sh}[s_i] \,ds .
$$
$|h_i|\le 6\beta_c$。积分中仅保留距 $i$ 不超过 $L$ 的面内格点，以自由边界截断，误差为 $C\gamma^{L-O(1)}$；自由边界切去的键也可以看成边界场影响的上界。原矩形边从未补点。故有常数 $b_0$、归到各面的局部函数 $b_{F,x,L}$ 使
$$
 \left\|B-b_0-\sum_{F,x}b_{F,x,L}\right\|_\infty\le CR^2e^{-cL}.
                                                               \tag{3}
$$
每项有统一 sup 范数，支集距其面元 $x$ 至多 $L+O(1)$ 格，项数 $O(R^2)$。$I$ 与 $U$ 同形，两个零场常数实际上可以约去。棱边归属影响单面读数的具体定义。式 (3) 分解的是对数密度；原复制密度中的强制相等条件已由 (1) 支付。

沿正测度路径 $d\mu_t=e^{tB}d\mu/\mu(e^{tB})$，$0\le t\le1$。在每个 $t$，几何导数作用于完全相同的磁积 $P$。取 $L=\lceil(\log(2+R))^2\rceil$，则
$$
 R(\mu_D P-\mu P)
 = R\sum_{F,x}\int_0^1
        \operatorname{Cov}_{\mu_t}(b_{F,x,L},P)\,dt
       +O_{n,f}(\chi_R^{-1})+o(R^{-m})                        \tag{4}
$$
对每个固定 $m$ 成立。等式来自基本微积分与 (1)；(3) 的截断误差用 $\|P\|_\infty\le C(R^3/A)^n$ 直接支付，对中间律无需场矩假设。每项物理支持半径趋零。可以把 $B$ 本身也用 (3) 代替来定义插值测度，此时密度比由 $\exp(O(R^2 e^{-cL}))$ 控制，仍由同一超多项式误差支付。

若尝试将 (4) 读作原模型中的一组面项，取回原律须证明的带符号差额为
$$
 R\sum_{F,x}\int_0^1
 [\operatorname{Cov}_{\mu_t}(b_{F,x,L},P)
       -\operatorname{Cov}_{\mu}(b_{F,x,L},P)]\,dt
 =R\sum_{F,x}\int_0^1(1-s)\,
       \kappa_{\mu_s}(B,b_{F,x,L},P)\,ds .                     \tag{5}
$$
式 (5) 是这项具体替换的精确余项，尚无其趋零的估计；可选择其它传回的候选。式 (4) 未给出各个面的单独有界性或与邻盒的相反面抵消。

## 同一条件高斯核下的逐面恒等式

取一组墙 $W$，包含整盒边界的固定厚度格点层，再加间距 $b$ 的网格墙，把其余点分成直径 $O(b)$ 的有限室。厚度取到能读取式 (2) 的所有外场和剩余键。这已经使每个 $b_{F,x,L}$ 墙可测，因为平面内截断只在切向延伸，读入外场仍在原固定厚度格层内。记原墙边缘为 $\pi$。$B$ 墙可测使所有 $\mu_t$ 的墙边缘为 $d\pi_t=e^{tB}d\pi/\pi(e^{tB})$，其给墙后的原 Gibbs 核 $K(\eta,dz)$ 与 $t$ 无关。

对每室用[条件块模型](block-gaussian.md)的同一个 $K_G(\eta,dz)$，即保留墙坐标、用逐室独立的联合高斯匹配 $K$ 的均值和协方差。定义 $\bar\mu_t=\pi_t K_G$，对所有固定 $R,b,t,F,x,L$ 有
$$
 \operatorname{Cov}_{\mu_t}(b_{F,x,L},X(f)X(g))
 =\operatorname{Cov}_{\pi_t}(b_{F,x,L},K[X(f)X(g)])
 =\operatorname{Cov}_{\bar\mu_t}(b_{F,x,L},X(f)X(g)).
$$
第一步是塔律，第二步是 $K_G[X(f)X(g)]=K[X(f)X(g)]$ 对墙构形逐点成立。磁源可以重叠或穿过墙。若磁阶更高而每室接触至多一支磁源，展开磁积中的坐标后，各室都只须提供条件一阶矩，仍有完全相同的逐项等式。这个条件允许每条磁源本身穿过多个室。两端和每个 $t$ 使用相同的室内核；真实墙边缘 $\pi_t$ 的变化完整保留在每个面项的读数里。

## 单面片能辨认哪条测度

一个可计算的模型调节显示，保持磁矩极限与收缩面片支持，仍可能把整个归一化响应丢在测度变化里。取 $M=(\mu+\nu)/2$。在真实端点 $\mu,\nu$ 之间用等权随机标签 $S\in\{-1,+1\}$ 选择，分别对应 $-1,+1$。恰有
$$
 E[2RSP]=R(\nu P-\mu P),\qquad E[S]=0.
$$
$M$ 的零几何磁矩与原模型沿同一子列有相同极限，由 (1) 和[锐复制的源增量估计][sharp]。下面的面片只需读一个输出构形，不读辅助标签。

在出射面的相对内部选一个面积 $O((\log R)^2)$ 格点的方片，正常坐标记 $O=\{x_\nu=n\}$，$U=\{x_\nu=n+1\}$。方片内按固定间隔取 $N\asymp(\log R)^2$ 个横向位置 $i$，使选中位置彼此不邻接。记 $s_{k,i}=z_{(k,i)}$，$b_i^{\rm lat}$ 为 $O$ 上四个横向邻居之和。给其余自旋后，被选中的 $s_{n,i}$ 在两条律中各自条件独立。在 $\mu$ 的单点均值和 $\nu$ 的条件副本均值分别为
$$
 m_i^0=\tanh[\beta_c(b_i^{\rm lat}+s_{n-1,i}+s_{n+1,i})],
 \quad
 m_i^1=\tanh[\beta_c(b_i^{\rm lat}+s_{n-1,i}+s_{n+2,i})] .
$$
后一式由旧 $U$ 的左邻输入在输出 $n-1$、右邻在输出 $n+2$ 得出，并只使用面内部的四个横向邻居。取有界记录
$$
 A_i=(s_{n+2,i}-s_{n+1,i})(s_{n,i}-m_i^0).
$$
在 $\mu$ 下其条件均值为零。在 $\nu$ 下其条件均值至少 $c_1 1_{s_{n+2,i}\ne s_{n+1,i}}$，其中可取 $c_1=4\beta_c\operatorname{sech}^2(6\beta_c)>0$。这是同一 $(n+2,n+1)$ 差分作用于严格递增的 $\tanh$。在 $\nu$ 下 $n+1,n+2$ 两外层取值仍是原输入的真正相邻格层；在原输入中条件于其余自旋，让选中的 $n+1$ 层自旋浮动，独立且每次与其 $n+2$ 邻居不同的条件概率至少 $p_*=(1-\tanh(6\beta_c))/2$。故低于 $p_* N/2$ 个不匹配的概率至多 $Ce^{-cN}$。这一步只控制被选中 $O$ 坐标以外的事件，可与上一步条件浓缩顺次使用。

令 $S_P(z)=+1$ 当 $N^{-1}\sum_i A_i>c_1p_*/4$，否则取 $-1$；下标在此表示面片，判别规则与磁探针无关。两次有界独立变量的 Hoeffding 界给出
$$
 \mu(S_P=+1)+\nu(S_P=-1)\le C e^{-cN}.
$$
因而以同一个面片读数 $Z_R=2R S_P$ 作用于 $M$ 时，
$$
 \operatorname{Cov}_{M}(Z_R,P)
    =R(\nu P-\mu P)+o(R^{-m})
$$
对任意固定 $m,n$ 成立；用 $\|P\|_\infty$ 的多项式界也支付了中心化差别。该读数支集物理直径为 $O(\log R/R)$，$\|Z_R-E_M Z_R\|_{L^2(M)}=2R(1+o(1))$。同一函数放回原态，$\|Z_R-E_\mu Z_R\|_{L^2(\mu)}\le CR e^{-cN/2}$，故其归一化混合响应趋零。对于[有非零相对平移接触的原磁子列和分离测试][shrink]，可取一个只包住内磁源的固定轴向盒，(1) 的右侧误差消失。两种权重上的单面片响应相差该非零接触，面片的位置可任选在出射面的宏观内部。这是原律权重传回失败的实例。它不判定具体 Gibbs 路径 (5) 的值，也未给出单面片的 OS 范数结论。

## 两端相对熵的面积界

把判别方片改为出射面上一个固定正宏观面积的内部子方片，仍保持到棱边的正距离，可取 $N\asymp R^2$。同一有界记录和浓缩证明给事件 $E=\{S_P=+1\}$，满足 $\mu(E)+\nu(E^c)\le C e^{-cR^2}$。对映射 $1_E$ 应用相对熵的数据处理不等式，在两个方向上，较常见端点事件在相应另一端都只有指数小概率。具体地若 $p=\nu(E),q=\mu(E)$，则二元相对熵 $d(p\Vert q)\ge p\log(1/q)-\log 2$；互换测度并换取 $E^c$ 同理。于是 $D(\nu\Vert\mu), D(\mu\Vert\nu)\ge c'R^2$。式 (2) 直接给 $\|B\|_\infty\le C'R^2$，因为只余面积量级的键，两单层配分和的对数也由格点数乘常数控制，故这两个相对熵均为 $\Theta(R^2)$。

同一结论在真实的正 Gibbs 路径上给出
$$
 \int_0^1\operatorname{Var}_{\mu_t}(B)\,dt
 = E_\nu B-E_\mu B
 =D(\nu\Vert\mu)+D(\mu\Vert\nu)\asymp R^2.
$$
若 $Z(t)=\mu(e^{tB})$，将积分分为 $E,E^c$，分别用 Hölder，以
$\mu(E)^{1-t}\nu(E)^t+\mu(E^c)^{1-t}\nu(E^c)^t$ 为上界，可得 $Z(t)\le C e^{-c\min(t,1-t)R^2}$。端点磁矩差仅是平移刻度的量，而面上的密度变化有面积量级的相对熵。这一估计尚不决定式 (5) 中磁三阶累积量的符号。

[sharp]: https://github.com/TheorySwampland/ising-model-cache/blob/6f168062cc88dcb2f5d594d99ee2066e2114be95/research/critical-3d-ising-stress-reconstruction/work/sharp-region-translation.md
[fss]: https://math.caltech.edu/SimonPapers/65.pdf
[critical]: https://arxiv.org/abs/2611.31872
[shrink]: shrinking-contact.md
