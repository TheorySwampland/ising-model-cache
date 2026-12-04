# 厚壳磁钟给出的自由出口速率

假设三维精确临界原态的轴值在所有充分大格距满足
$$
     q(r)\asymp r^{-3/2}\ell(r),\qquad \ell>0\ \text{慢变}.
$$
不要求 $r^{3/2}q(r)$ 自身慢变。写 $u=u_R=\chi_R$、$n=R^3$、$h=u/n$、$J_R=u^2/n$。取固定非负光滑宽窗 $\varphi$，在以下源、壳及其固定倍数平移所需的立方上至少为一；$d_R$ 是该窗原方差归一的负四阶。取每个 $R$ 先耗尽自由宿主。对确定的立方自由盒出口以及同半径四点有
$$
 \begin{split}
 m_R&=\sum_{i\in Q_R,\ z\notin Q_R,\ i\sim z}\beta_cG_{Q_R}(0,i)
                         \ \ge\ c\,d_R^{-1/12},\\
 d_R&\ \ge\ c_\eta (1+J_R)^{-39-\eta}\qquad(\eta>0).
 \end{split}                                                          \tag{1}
$$
均适用于所有充分大整数 $R$，常数可依两侧包络和固定几何。首式从真立方盒穿过厚壳的清除量得到。次式另选带内孔的折叠自由域，这个域的出口核不等于 $m_R$。所用全剂量比较是原双真空清除漂移；它比仅从小剂量区解析延拓保留更长的定量范围。[确定立方出口 (9)–(10)](separator-root-occupation.md#厚壳中只测盒心的出口总量) · [折叠域的逐键费用](../../critical-3d-ising-lorentzian/work/stopped-shell-contact.md#选定一张短跳费用小的确定图)

## 终端系数只付空间平方平均

在一个固定倍数盒中的任意确定格点集 $P$ 运行清除钟，每站速率 $a=1/u$。对原磁源 $X_w=b\sum_x w_x\sigma_x$ 写 $b=(nu)^{-1/2}$、$V_w=\operatorname{Var}_0 X_w$，$w$ 支撑在这个盒内，可以带号。以下 $\|w\|_2$ 用格点计数。记 $\mathcal G_T$ 为原双真空清除至 $T$ 的平均余图二点，$G^T$ 为同一格点原协方差带精度 $T/u$ 的正 ridge。沿用[终端误差与真实平方跳 (1)–(3)](../../critical-3d-ising-free-tangent/work/bulk-mask-increment.md#冻结终端线性系数的正误差)，有对 $T\ge1$ 的界
$$
 0\le (G^T-\mathcal G_T)(bw,bw)
       \le C\sqrt{d_R}\left[T^2\|w\|_2^2/n+T^3 V_w\right].          \tag{2}
$$
半正定性给混合误差至多为两侧右端的几何平均。正则双侧包络的 Potter 界给任意固定 $3/2<p<2$ 的 $G(z)\le Ch[R/(1+|z|)]^p$ 于固定倍数窗口，故原根平方跳估计中 $G^{3/2}$ 行和的常数对所有这些半径一致。

为证改进的剂量幂，记 $f_s^w=\sqrt a(G_{H_s}bw)|_P$、$K_s=aG_{H_s}|_P$，$H_s$ 为实际删域。原平方跳证明对每个确定 $w$ 以
$$
 T a^2 b^2\sum_{i,j,y,z}|w_iw_j|G(y-z)\mathcal D_0(i,j,y,z)
$$
上盖 $E\sum_{s\le T}\|\Delta f_s^w\|^2$，其中 $y,z\in P$，$\mathcal D_0=-\kappa_4$ 逐项非负。此步可在足够大的自由宿主用无限自由态的正磁核和正四阶上盖。固定三个位移 $j-i,y-i,z-i$ 后，$i$ 的求和至多给 $\|w\|_2^2$。对无权的同一个平移不变非负核，在扩大固定倍数的立方中每组这些位移至少有 $c n$ 个共同平移。因此上式至多为 $\|w\|_2^2/(cn)$ 乘扩大窗的全指标平方跳上盖。后者由 $p<2$ 的根平方估计至多 $CT\sqrt{d_R}$。这一步允许 $P$ 及 $w$ 的形状随 $R$ 改变。

原终端回归向量 $v=(I+TK_0)^{-1} f_0^w$ 满足 $\|v\|_2^2\le V_w/(4T)$，由原协方差块半正定及 $\sup_{s\ge0}s/(1+Ts)^2=1/(4T)$。又 $K_s v=f_s^{\sqrt n v}$，把 $v$ 在 $P$ 外补零。于是第二个噪声的平方跳至多 $CT\sqrt{d_R}\,\|v\|_2^2$。代回上述终端漂移误差，其两项分别乘 $2T$、$2T^3$，即得 (2)。这里用的是实际平均余图和同格 ridge 的误差本身，无须倒推带掩码自旋后验的不等式。

## 同一格上保住可变小球的跳跃

采用[格上磁 Markov 参照 (1)](../../critical-3d-ising-lorentzian/work/lattice-magnetic-markov-reference.md)。记格 Laplacian 为 $\mathcal L$，该文由**原零横动量磁谱**构造 $C=F(\mathcal L)$。固定倍数空间窗上，$G-C$ 的绝对行列和至多 $C u R^{-\zeta}$，某个固定 $\zeta>0$。这是格上角向 Fourier 比较及位置分部得到的有限尺度幂精度，不是从轴向慢变的收敛速率推得。对任一子域势 $(T/u)\mathbf1_P$，Markov 参照在 $P$ 上 $(I+(T/u)C_P)^{-1}$ 的绝对行和至多二，来自被杀概率恒等式。全观测盒的 $G/u,C/u$ 算子范数有界，二者差范数 $O(R^{-\zeta})$。由正半定矩阵 ridge 的两次 resolvent 恒等式，余核的算子范数误差（除以 $u$）至多 $C(1+T)^2 R^{-\zeta}$：中间两个逆的 $\ell^2$ 范数均至多一。因此归一磁源 $f,g$ 的误差还只乘 $\|f\|_2\|g\|_2/n$，其中 $f,g$ 是 $b$ 之外的站权。后面全部 $T$、缩窗比的倒数都是 $R^{o(1)}$。固定窗的 $d_R^{-1}=R^{o(1)}$ 亦由[原四点反泡图下盖](bubble-four-point-bound.md)及上述包络得到。

下面给格参照两球下盖，避免对缩小的内窗调用未定速的连续极限。写
$$
 p(s)=1/F(s)=\alpha+\beta s+
             \int_{(0,\infty)}\frac{s}{s+\lambda}\,\kappa(d\lambda).
$$
$F(s^{-2})\asymp u_s$ 于大 $s$。确实原格与 $C$ 的盒行和误差是上述小幂；而格简单随机游走质量 $\lambda$ 的 Green 在 $Q_s$ 中总和与 $(\lambda+s^{-2})^{-1}$ 可比。上盖取无质量盒行和 $Cs^2$ 与总和 $1/\lambda$ 的较小者，下盖积分到 $c s^2$ 时游走仍在盒内的固定概率。对 Stieltjes 测度积分可证所称比较。

存在固定 $0<c_1<c_2$ 和 $c>0$，使 $\kappa([c_1/R^2,c_2/R^2])\ge c/u_R$。为证，在 $u_Rp(t/R^2)$ 的 Bernstein 表示中将 $\lambda$ 改为 $R^2\lambda$ 并把测度乘 $u_R$。以 $(1+\lambda)^{-1}$ 加权、在零与无穷远分别并入常数和线性项，所得正测度质量为 $u_Rp(R^{-2})\asymp1$。若所有固定内部区间都不能保住统一正质量，则有子列趋于仅端点有质量，其极限函数为仿射。对每个固定 $t>0$，由 $u_s\asymp s^{3/2}\ell(s)$ 和慢变性，每个极限却在全正轴满足 $c t^{3/4}\le p_\infty(t)\le C t^{3/4}$，常数与 $t$ 无关。这排除仿射。此紧性只取固定常数，不在 $R$ 与钟强度之间引入未知的趋零误差。[谱表示的内部质量检验](../../critical-3d-ising-lorentzian/work/positive-shell-jump.md#常数与格点回归)

两枚站相距固定倍数 $R$ 时，$p(\mathcal L)$ 的非对角跳率至少 $c/(n u_R)$。事实上 $\lambda/(\lambda+\mathcal L)$ 的相应核在上述内部谱带至少 $c/R^3$（在 $[R^2,2R^2]$ 积分格简单游走的连续时间局部中心极限定理），再乘带内 $\kappa$ 质量。取内球半径 $r=\lfloor\delta R\rfloor$、外球半径 $c_3 R$，间距 $\asymp R$，且两球均不碰时钟。$r\to\infty$，可让 $\delta\downarrow0$。作为概率源，内外端均取各自内半球上的固定形状光滑非负 bump 除以总质量。转换为 $b$ 之外的站权乘 $n$，故 $f$ 高 $O(\delta^{-3})$，$g$ 高 $O(1)$，均有 $O(n)$ 总权。对一枚边长 $s$ 的球，取其中标准正 bump $v_s$，值不超过一且在内球有正下盖。其杀灭形式能量至多 $Cs^3/u_s$，因为 $p(\lambda)\le C u_s^{-1}(1+s^2\lambda)$，而 $\langle v_s,\mathcal Lv_s\rangle\lesssim s$。可再给全图加质量 $u_R^{-1}$，不改变这个上盖。故只在该球中存活的逆算子 $B_s$ 满足 $\langle v_s,B_s v_s\rangle\ge c s^3u_s$，由正定形式 Cauchy 得到。让区域外杀灭，只保留内、外球及两球间的一次实跳；正 resolvent 展开与这项单球驻留给
$$
 C^T(bf,bg)\ \ge\ c\,u_r/u_R\ \ge\ c_\epsilon\delta^{3/2+\epsilon}
                         \qquad(0\le T<\infty).                       \tag{3}
$$
确切地，两球间的核下盖乘各自 $B_s v_s$ 的总和，而总和至少为 $\langle v_s,B_s v_s\rangle$；再按两源总质量及 $b^2$ 换单位。有限实跳与 Dirichlet 逆的比较见[闭壁的双球式 (13)](antisymmetric-plane-transport.md#闭合格壁上必访而只访低阶次数的根)。这在同一格上保证任意 $R^{o(1)}$ 剂量下 $G^T$ 仍保有 (3) 减去 $R^{-\zeta+o(1)}$ 的量。

## 立方出口和折叠域分别检验

先取固定比例内球、外球和中间厚壳 $P$，使每个内源站 $x$ 加上 $Q_R$ 后，其出界站都落在 $P$。例如取 $P=Q_{2R}\setminus Q_{R/2}$，$x\in Q_{R/4}$，外球在 $Q_{2R}$ 以外并与之相隔 $cR$。此时两源有界，(3) 为固定正常数。在 $T=c_0 d_R^{-1/6}$ 上，选小固定 $c_0$ 使 (2) 的混合误差小于 (3) 的一半；若 $T$ 不足一，所需出口下盖由临界 $m_R\ge1$ 给出。每份真实清除余图以 $x+Q_R$ 用 Simon–Lieb，所生壳源是内源与总质量 $m_R$ 的确定出口卷积。[原清除耗散与移动中心 (10)](separator-root-occupation.md#厚壳中只测盒心的出口总量)给 $\mathcal G_T(bf,bg)\le C m_R/\sqrt T$，故得 (1) 首式。这没有为 $m_R$ 另加两点夹逼假设以外的表面输入。

再以 $A=1+J_R$、$a_+=3/2+\epsilon$、$a_-=3/2-\epsilon$ 表示振幅与 Potter 的两侧指数，固定小 $\epsilon>0$。用半宽固定比例 $R$ 的 Duminil-Copin–Panis 六面折叠试验，按真实原电流预选一个自由子域及其非负出口核 $p$。存在与 $R$ 无关的小 $c$，使可同时满足
$$
              \|p\|_1\le C A,\quad
    \sum_{|y|\le C_0\delta R}p(y)\le\tfrac12,\quad
                \delta=c A^{-1/a_-}.                                 \tag{4}
$$
此处距离取立方距离，$C_0$ 盖住移动内核的直径。为核对 (4)，固定根的折叠逐键平均上盖是 $C[G(x)-G(\vartheta x)]G(y-\vartheta y)$，按六面求和。离对应面 $cR$ 以上时，全和至多 $C h u= C J_R$，限制到 $|y|\le C_0\delta R$ 后至多 $C h u_{C_0\delta R+O(1)}\le C J_R\delta^{a_-}$（此处 $\delta R\to\infty$）。$y$ 离面 $l\le cR$ 时，第一因子由格梯度上盖 $C(1+l)h/R$，第二因子至多 $Ch(R/(1+l))^{a_+}$。每层 $CR^2$ 项，$a_+<2$ 使总和为 $O(J_R)$。原点不在所获自由域的概率为 $o(1)$，两项 Markov 即可选定 (4)。[折叠的逐键上盖及短跳选择](../../critical-3d-ising-lorentzian/work/stopped-shell-contact.md#选定一张短跳费用小的确定图)

令源 $f$ 在中心 $Q_{\delta R}$ 内一枚半宽 $c'\delta R$ 的球上，时钟覆盖 $P=Q_R\setminus Q_{\delta R}$，$g$ 仍在距 $Q_R$ 正宏观距离的外球内；取折叠盒半宽 $R/2$，使所有首次离开内核的跳都落在 $P$。在每份真清除余图，由内核逐次以 (4) 的平移出口作 Simon–Lieb。留在内核的正算子行和与列和均不超过 $1/2$，落在钟内的正卷积的 $\ell^2$ 范数至多 $\|p\|_1$。所以首次离开内核的壳源 $g_{\rm exit}$ 可在所有清除余图统一取，且 $\|g_{\rm exit}\|_2\le C A\|f\|_2\le C A\sqrt n\,\delta^{-3/2}$。此处只给**停时后的入口**付平方平均，反复返回内核的分支已经求和。[移动出界核与停止](../../critical-3d-ising-lorentzian/work/optimized-shell-exit.md) 对其使用钟上的平均余图方差上盖 $u/T$，并与 $g$ 作正定 Cauchy，得
$$
                 \mathcal G_T(bf,bg)\le C A\delta^{-3/2}T^{-1/2}.
                                                                         \tag{5}
$$
内窗的原方差满足 $V_f\le C\delta^{-a_+}$，因为行和至多 $C u_{\delta R}$ 且源权高 $C\delta^{-3}$；另有 $\|f\|_2^2/n\le C\delta^{-3}$、$V_g+\|g\|_2^2/n\le C$。取
$$
                       T=C_1 A^2\delta^{-3-2a_+} .                    \tag{6}
$$
选充分大的固定 $C_1$，则 (5) 小于 (3) 的一半。此时 $T\ge\delta^{-(3-a_+)}$，(2) 的混合误差至多 $CT^3\delta^{-a_+/2}\sqrt{d_R}$。格 Gaussian 相对参照的 $R^{-\zeta+o(1)}$ 误差也是 $o(\delta^{a_+})$。因而
$$
 d_R\ge c T^{-6}\delta^{3a_+}
          \ge c_\epsilon A^{-12-(18+15a_+)/a_-}.                    \tag{7}
$$
令固定的 $\epsilon$ 趋近零，该幂次趋于 $39$，给 (1) 次式。若将原两点取为慢变包络，Potter 比较只作用于包络；没有在任何一步把格误差写成带未知速度的 $o(1)$ 再乘 $T$。

[当前泡环数 $k(R)$ 的宽窗四点上盖 (6b)](thermal-peak-return.md#每个指定半径的温宽和它以前的好环) 给 $d_R\le C R^{-3/2}+C J_R e^{-c k(R)}$。因 $A=R^{o(1)}$，与 (7) 合起来得到 $k(R)\le C_\eta[1+\log(1+J_R)]$，无需轴值与其慢变包络的比收敛。精确轴值 $q(r)=r^{-3/2}\ell(r)$ 的同类环数下盖已经在[热峰 (6c)](thermal-peak-return.md#慢变轴值在当前谷须支付的环数)证明。此处增加的是确定立方的逐半径出口速率、真宽窗四点的显式振幅幂次，以及对上下常数可比情形的结论。比如只给双侧 $q(r)\asymp r^{-3/2}(\log\log r)^b$，$b\ge0$，则 $B_R\asymp\log R(\log\log R)^{2b}$，在 $r_i=\lfloor\exp(D^i)\rfloor$ 取固定 $D$ 足够大以吸收两侧常数，全部晚期环均有固定相对增量。此时 $k(R)\gtrsim\log\log R$，而 $\log(1+J_R)=O(1+\log\log\log R)$，两者矛盾。它排除的是这类双侧可比的原两点历程；单凭 (1) 尚不能排除所有慢变振幅。
