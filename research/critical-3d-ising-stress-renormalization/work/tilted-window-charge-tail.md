# 一只实偏置平面磁窗测无穷正荷的应力尾

固定[四磁径向谱分解](four-point-charge-decomposition.md)的实际磁场子列。正则二点为单位纯幂，$1/2<\Delta<1$，原分离四点有该稿规定的正、幺正、收敛、局部有限的径向展开，并且维三自旋二权 $b>0$。取一只非负光滑紧支平面窗 $f$，在某开圆盘上为正。写 $U=s(f)$、$V=K(f,f)$、$Y=(Ms)(f)$，其中 $M$ 是原磁双根球壳制备的归一膨胀荷。只取正则磁层。固定一次实偏置 $h>0$，测偏置律下原磁 $U$ 的一维矩母函数
$$
              Z_h(z)=\frac{\mathbb E e^{zU+hY}}{\mathbb E e^{hY}} .
$$
$Y$ 须按原荷构造；偏置后的读出始终是同一个普通平面磁窗。在已取的磁子列上可由这对变量的混合矩取得 $Z_h$，无需对微观应力指数赋予额外一致可积性。

每个上半平面零写成 $-h\lambda+i y$，$m$ 为其重数。横坐标直接给荷。若对某个 $s_0>2/3$ 有
$$
           I_{s_0}=\frac{12}{V^2}\sum_{Z_h(-h\lambda+i y)=0,\ y>0}
                                \frac{m}{\lambda^{s_0}y^4}<\infty ,
                                                                    \tag{1}
$$
则同一子列上有原生局部对称的一次应力，对全部固定磁阶和重叠磁窗满足完整平移 Ward。虚轴零使 (1) 取无穷大。判据允许在任意窄的轴旁条带内有无限多零，也允许有非零方差的广义自由零荷。以下推导还给出一般张量测试中高阶连通尾的速率、一项可直接按零线求和的较弱条件，以及只用实磁混合矩的检验。特别地，若每一正荷竖线的总四阶亏损至多为常数乘它到虚轴的距离，且虚轴无零，也给完整 Ward，见 (4a)。

## 偏置将同一虚零的不同荷分到不同竖线

写 $U_\lambda=s_\lambda(f)$，$p_\lambda V=\mathrm{Var}(U_\lambda)$。$Y=\sum\lambda U_\lambda$，各组在平面上独立，$0\le\lambda\le\|M\|$，$\sum p_\lambda=1$。每组的[真实平面 Lee–Yang 因子](planar-charge-lee-yang.md)为
$$
 F_\lambda(z)=\mathbb E e^{zU_\lambda}
  =e^{a_\lambda z^2}\prod_{y>0}(1+z^2/y^2)^{m_{\lambda,y}},
 \qquad a_\lambda+\sum_y m_{\lambda,y}/y^2=p_\lambda V/2 .
$$
由此在每个紧复圆盘 $|F_\lambda(z)-1|\le C p_\lambda$，并对 $z+h\lambda$ 有相同估计；用乘积绝对展开和 $1+x\le e^x$ 即得。尾因子一致趋一，尾乘积在该圆盘无零。[同面原磁和一次荷的联合乘积](planar-zero-charge.md)给出了这对平面变量的原格实现。独立性和次高斯界给 $Z_h(z)=\prod F_\lambda(z+h\lambda)/F_\lambda(h\lambda)$。所以任一零的完整坐标和重数均来自那组的单窗因子。原 $U$ 的一个共同虚零在这里按荷值分开。每个正荷都有零，零荷有零恰当且仅当它非高斯，见[单窗荷矩判据](planar-charge-moment.md)。这些事实也适用于无限个趋零的本征荷。定义
$$
    w_\lambda=\frac{12}{V^2}\sum_{y>0}m_{\lambda,y}y^{-4}
             =-\frac{\kappa_4(U_\lambda)}{V^2}
             =p_\lambda^2 D_{\lambda,f},
 \qquad 0\le w_\lambda\le2p_\lambda^2.                                  \tag{2}
$$
于是 (1) 是这只窗的四阶亏损荷测度的负矩。

## 由零的横坐标和高度控制全部未定标的磁阶

[单平面窗的三维四点控制](single-window-four-point.md)及[六磁连通量的应力提取](connected-charge-tail.md)给出一般张量测试上的求和。两磁连通块的三点型已定标，只花 $O(p_\lambda)$。四磁及以上连通块对每个固定阶和紧集，在单位 $C^1$ 张量测试上的代价至多为
$$
 C_\epsilon p_\lambda^2 b_X^{-1}D_{\lambda,f}^{3/2-\epsilon}
   = C_\epsilon b^{-1}\lambda^{-1}
                   w_\lambda^{3/2-\epsilon}p_\lambda^{2\epsilon},
 \qquad b_X=b\lambda/p_\lambda,\quad 0<\epsilon<1/2 .                  \tag{3}
$$
这个界已含单根碰撞的守恒扩张和多磁碰撞的可积几何因子。对 $r=(1-2\epsilon)^{-1}>1$ 作 Hölder，(3) 中的总预算除去常数至多为
$$
 \left(\sum_{\lambda>0}\sqrt{w_\lambda}
               (w_\lambda/\lambda)^r\right)^{1/r}
      \left(\sum_{\lambda>0}p_\lambda\right)^{1-1/r}.                 \tag{4a}
$$
这是因为 $(3/2-\epsilon)r=r+1/2$。由 (2)，$\sum\sqrt{w_\lambda}\le\sqrt2$。因此虚轴无零时，只要对某个 $r>1$，实测的比 $w_\lambda/\lambda$ 关于这张有限测度有有限的 $r$ 次矩，就给完整一次 Ward。特别地，若每条靠近虚轴的正荷竖线都有 $w_\lambda\le C\lambda$，便已足够。各线上的亏损可直接相加测量，荷权可以未知。

另一简便条件是虚轴无零，且对某个 $1<q<3/2$ 有
$$
                     \sum_{\lambda>0}\lambda^{-1}w_\lambda^q<\infty    \tag{4}
$$
即足够，只须在 (3) 取 $\epsilon=3/2-q$ 及 $p_\lambda\le1$。此项预算没有用磁权的短距双磁投影。

在 (1) 下把 $s_0$ 降到某个 $s\in(2/3,1)$ 且 $s\le s_0$，因荷谱有界仍有 $I_s<\infty$。取 $1<q<3/2$ 使 $sq>1$。低于截断 $t$ 的未定标连通块代价至多为常数乘
$$
  \sum_{0<\lambda<t}\lambda^{-1}w_\lambda^q
       \le t^{sq-1}
          \left(\sum_{0<\lambda<t}\lambda^{-s}w_\lambda\right)^q .     \tag{5}
$$
这里用正数的 $\ell^q$ 范数不超过 $\ell^1$ 范数。另加两磁块的尾 $C\sum_{0<\lambda<t}p_\lambda\to0$；(5) 只给未定标部分的幂速率。虚轴无零已证明零荷缺席或广义自由。按[原格截断的慢对角](infinite-charge-stress.md)与[零荷修补](zero-charge-stress.md)，再在有白接触时用[同一磁子列上的条件预测和白创新](contact-lift.md)，就得到所述含接触的一次 Schwinger 插入。这个论证使用原四点谱假设；(1) 与 (4) 都是充分条件。

一个只用零位置的例子是：虚轴无零，且对所有充分高的零有 $\lambda\ge c y^{-a}$，其中 $0<a<3$。选 $s>2/3$ 使 $as\le2$，则高零在 (1) 中总共只花 $C\sum m/y^2\le CV/2$。低零仅有限个，因为全部零的实部有界。更一般，若同一偏置边缘满足 $\sum_{y\ge1}m/y^r<\infty$，可把条件放宽至 $a<3(4-r)/2$，其中 $0<r\le2$。所给幂与 (3) 的任意小指数损失相配，未由此得到临界等号。

## 偏置均值可识别一类全部磁权

一次实偏置的平均值还给出
$$
 C_h=\frac{Z_h'(0)}{Z_h(0)}-
          2h\sum_{\lambda,y}\frac{m_{\lambda,y}\lambda}{y^2+h^2\lambda^2}
                   =2h\sum_\lambda\lambda a_\lambda\ge0 .             \tag{6}
$$
这是因子分解在实偏置处的一阶对数导数，求和由 $\sum m/y^2<\infty$ 和荷谱有界支配。若 $C_h=0$，所有正荷的 $a_\lambda$ 均为零，每个正荷的完整单磁权都可由自己的竖线读出，
$$
                   p_\lambda=\frac2V\sum_y m_{\lambda,y}/y^2 .
$$
此时在虚轴无零的条件下，单一边缘就能直接检验前稿的完整择优预算 $\sum_{\lambda>0}p_\lambda^2\min\{b_X^{-1/2},b_X^{-1}D_{\lambda,f}^{3/2-\epsilon}\}$。零荷可保留未知高斯方差。$a_\lambda$ 指正则场在该窗上的整函数二次系数；该计算没有将它解释为独立的空间高斯子场。

## 只用实混合矩的等价检验

若要绕过复零，取已知谱上界 $B>\|M\|$。对整数 $N\ge1$ 用多项式
$$
 Q_N(t)=\frac{1-T_N(1-2t)}{2N^2t},
 \qquad Q_N(0)=1 ,
$$
$T_N$ 为第一类 Chebyshev 多项式。其次数至多 $N-1$。对 $0<t\le1$，令 $\theta=\arcsin\sqrt t$，则 $Q_N(t)=\sin^2(N\theta)/(N^2 t)\le\min(1,(N^2t)^{-1})$。若 $N^2t\le1/4$，则 $N\theta\le\pi/4$，并有 $Q_N(t)\ge4/\pi^2$。由[原荷的平面矩公式](planar-charge-moment.md)可测
$$
        A_N=-V^{-2}\kappa((Q_N(M/B)s)(f),U,U,U)
            =\sum_{\lambda\ge0}w_\lambda Q_N(\lambda/B)\ge0 .
$$
对每个 $0<s<1$ 有
$$
        I_s<\infty
       \quad\Longleftrightarrow\quad
         \sum_{j=0}^{\infty}2^{2sj} A_{2^j}<\infty .                  \tag{7}
$$
确实在 $t>0$，以 $2^j\asymp t^{-1/2}$ 切开，上述两个上界分别给 $\sum_j 2^{2sj}Q_{2^j}(t)\le C_s t^{-s}$；反向用 $2^{2j}t\le1/4$ 的最大尺度，若无此尺度则用 $Q_1=1$。在 $t=0$ 该和发散。对正测度 (2) 使用 Tonelli 即得 (7)，常数可依 $B$。例如充分大的二幂 $N$ 上若 $A_N=O(N^{-4/3-\eta})$，任一 $\eta>0$ 都给完整一次 Ward。每项至多使用 $2N+2$ 条原磁腿及已有局部荷壳的极限。确定真实临界子列的四点谱及其零线靠近虚轴的速度仍是开放的模型估计。
