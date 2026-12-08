# 两个最近邻平移力在分离窗口中的补偿

选取一条实际高斯磁子列，写体协方差 $C=c\delta+K$，$K(r)=\int e^{-mr}\rho(dm)/(4\pi r)$。本节在原模型中使用真正的单点 Gibbs 得分和一只平滑磁导数。对两个相隔正距离的力窗，算出它们扣除连续磁场可测分量后的交叉读数；无需质量矩、共形展开或预设应力开面核。[短程性的跨尺度传递](https://github.com/ACACIA0047/research-discussion/blob/main/topic/approximate-renormalization/short-range-transport.zh.md)

## 同一个原力及其连续磁投影

沿用 $X_R(f)=A_R^{-1}\sum_y f(y/R)\sigma_y$。取光滑径向偶的单位质量核 $s_\epsilon$ 支于半径 $\epsilon$ 的球，令 $V_{R,i}(z)=X_R(\partial_i s_\epsilon(z-\cdot))$，$E_x=(\sigma_x-m_x)/(1-m_x^2)$，$m_x=\tanh(\beta_c\sum_{y\sim x}\sigma_y)$。对紧支光滑实向量窗 $h$ 用
$$
 F_{R,\epsilon}(h)=\frac{A_R}{R^3}\sum_{x,i}h_i(x/R)E_x V_{R,i}(x/R).
$$
因中心导数为零，$V$ 不读 $\sigma_x$，而 $E_x$ 的条件均值为零、条件摘腿权为一。特别地，$F$ 已中心化；当两窗距离大于 $2\epsilon+2/R$ 时，两力的原态协方差**逐格等于零**。这是对原偶平移力的两个插入施加的短程恒等式。

固定 $\epsilon>0$，任意固定 $n$ 个普通紧支磁窗都有
$$
 \lim_R E\!\left[F_{R,\epsilon}(h)\prod_a X_R(f_a)\right]
 =\sum_{i,a}\int h_i(z) f_a(z)\,
           E\!\left[V_i(z)\prod_{b\ne a} X(f_b)\right]d^3z,\quad
 V_i=\partial_i s_\epsilon*X.                                      \tag{1}
$$
在每一项对中心自旋作半差。乘积的半差与 $A_R^{-1}\sum_a f_a(x/R)\prod_{b\ne a} X_R(f_b)$ 的差，在任意固定 $L^p$ 中为 $O(A_R^{-2})$，由各窗扣去本站再展开且所有固定阶磁矩有界。$V$ 的固定阶范数在固定 $\epsilon$ 上一致有界，误差在格和中为 $O(A_R^{-1})$。被积窗的各阶平移导数也有共同磁矩界，故可用紧集上的 Riemann 和传极限。这一步对非高斯切线同样成立。在高斯极限令 $\epsilon\downarrow0$，(1) 给真磁矩在各源处的平移导数（白项按分布配对，磁窗可相互重叠）。

置 $P=C^{-1}$，把同一磁场作线性滤波 $D=P X$，即 $E[D(f)X(g)]=\int fg$、$E[D(f)D(g)]=\langle f,Pg\rangle$。若 $C$ 有传播部分，它在动量至少为 $c'/(1+|k|^2)$；纯白分支也有有界逆。因此 $P$ 在动量至多二次增长。真实高斯空间中
$$
                   Z_\epsilon(h)=\sum_i\int h_i(z):D(z)V_i(z):\,d^3z             \tag{2}
$$
是平方可积的二阶 Wick 量。具体地，将 $D$ 平滑后取极限：平方范数的第一项是 $P(x-y)$ 同光滑紧支函数 $h_i(x)h_j(y)E[V_i(x)V_j(y)]$ 的配对，第二项的交叉核仅为平滑的 $s_\epsilon$ 导数。相同估计对两个不同平滑宽度的交叉范数成立，故有强 $L^2$ 极限。Wick 展开让 $D$ 逐一摘取一只外磁根，正给 (1)。所有磁多项式在高斯空间稠密，所以 (2) 是满足这些磁矩的唯一体磁场可测 $L^2$ 变量。固定宽度先于去格距对角；未给单个未平滑力的普通范数上盖。

## 原态的两力补偿由实际二点确定

为在两力真空方差可能发散时说明“扣除”所指的极限，选一列递增、并集稠密的有限维连续磁多项式空间。每一级只用原磁窗多项式表示的一组线性无关向量，取其实际格上普通正交投影 $P_{R,N}$。有限 Gram 与力的矩由 (1) 收敛，极限 Gram 可逆。先 $R\to\infty$，再 $N\to\infty$，两投影的交叉内积因而趋于 $E[Z_\epsilon(h)Z_\epsilon(k)]$。去格距以后再让 $\epsilon$ 变小；每个固定的分离几何终将有 $\operatorname{dist}(\operatorname{supp}h,\operatorname{supp}k)>2\epsilon$。因此原力扣除这组连续磁读数后，其交叉内积恰趋于**可见交叉内积的相反数**。这里投影的是依次增加的宏观读数，非固定格距上用全部原自旋多项式回归（后者已包含原力自身）。

写 $P$ 的离对角核为 $-J(r)$。由倒 Stieltjes 表示，若 $\widehat C(\xi)^{-1}=a+b|\xi|^2+\int |\xi|^2/(|\xi|^2+t)\,\nu(dt)$，则
$$
                 J(r)=\frac{1}{4\pi r}\int t e^{-\sqrt t r}\nu(dt),\quad r>0.
$$
在分离支撑上，(2) 的交叉 Wick 收缩 $E[D(x)V_j(y)]E[V_i(x)D(y)]$ 为零。剩余收缩等于 $(-J)(-\partial_i\partial_j(s_\epsilon*s_\epsilon*K))$。分离紧集上 $K$ 的各阶导数连续，故最终得到
$$
 \lim_{\epsilon\downarrow0}\lim_{N\to\infty}\lim_R
 E\!\left[(I-P_{R,N})F_{R,\epsilon}(h)\,(I-P_{R,N})F_{R,\epsilon}(k)\right]
   =-\int h_i(x) k_j(y) J(|x-y|)\partial_i\partial_j K(x-y)\,d^3x\,d^3y .       \tag{3}
$$
重复指标求和。该值对稠密磁测试的选取、径向平滑核及其缩小速度的上述迭代极限无依赖。在两个固定分离窗上也可先选所需精度，再对角取 $R$。已有[有白接触的全空间剪切得分](exterior-precision-shear.md)研究单份普通磁变量的全局范数；(3) 允许无白且无任何单力的统一普通范数界。

例如取 $K(r)=A r^{-p}$，$0<p<3$、$\widehat C(k)=B|k|^{-(3-p)}$，其中假设 $c=0$ 且 $0<\alpha=3-p<2$。则 $J(r)=j r^{-3-\alpha}$，$j>0$，(3) 的核为
$$
           -j A p\,r^{-8}\big[(p+2)n_i n_j-\delta_{ij}\big],\qquad n=(x-y)/r.
$$
在 $p=3/2$ 的高斯纯幂分支，两窄正窗若沿分离轴同向读取，交叉补偿为负；将两读数方向同时转至横向则为正。强度幂次都是 $r^{-8}$。这个例子采用齐次高斯切线，不能从原轴下衰减指数取值直接代入。在无白的单一自由质量上 $J=0$，分离补偿消失。对其它无白、无质量隙的实际高斯切线，若 $J\not\equiv0$，它在每个分离距离为正，且 $K''>0$、$K'/r<0$，同样可用窄窗读出两种符号。

(3) 把一条精确最近邻约束从格点传到有限距离：原力在分离处为零，而其宏观磁可测部分和余项各有可测的带号交叉项。它控制分离力，而非应力本身的自关联；由散度积分回同一局部张量、在其窗口内给有限反射预算，仍是独立的问题。

## 固定磁动量分辨率所需的普通范数

纯幂高斯分支还给一个与力的微观选择无关的数。采用 $\widehat f(p)=\int e^{-ipx}f(x)d^3x$，记 $e^0_{ij}(h)=(\partial_i h_j+\partial_j h_i)/2-\delta_{ij}\operatorname{div}h/3$。令 $V_\Lambda(h)$ 为要对所有 $|p|,|q|\le\Lambda$ 的两磁探针实现**去平滑后的** (1) 时，体磁空间中所需最小普通平方范数。可在带内用实 Schwartz 磁窗及其有限线性组合，再在二阶混沌取闭包。对任意 $0<\alpha\le2$、$\widehat C(p)=B|p|^{-\alpha}$，有
$$
 \lim_{\Lambda\to\infty}\frac{V_\Lambda(h)}{\Lambda^3}
    =\int\!\left[\frac{(1-\alpha/3)^2}{12\pi^2}(\operatorname{div}h)^2
                  +\frac{\alpha^2}{90\pi^2}|e^0(h)|^2\right]d^3x .                  \tag{4}
$$
特别是 $p=3/2$ 的无散度剪切，最小平方范数的首项就是 $\Lambda^3\int |e^0(h)|^2/(40\pi^2)$。这里的普通范数是概率 $L^2$；即使 $\alpha=2$ 的自由局域应力，普通范数与反射分离范数所测的量也不同。

在磁白化坐标中将 (2) 的两条腿都投到该动量球，再令 $\epsilon\downarrow0$。一切磁对的 Ward 唯一确定这一对称二阶核，球内有限平方积分给出 Riesz 代表并达到最小值。Wick 的两个配对和核的对称化给精确式
$$
 V_\Lambda(h)=\frac{1}{2(2\pi)^6}
 \int_{|p|,|q|\le\Lambda}\left|\widehat h(-p-q)\cdot
 \left[q\left(\frac{|p|}{|q|}\right)^{\alpha/2}
         +p\left(\frac{|q|}{|p|}\right)^{\alpha/2}\right]\right|^2 d^3p\,d^3q.
$$
置 $l=p+q$，方括号全程至多 $C_\alpha |l|$：$|p|\le2|l|$ 时用 $0\le\alpha/2\le1$ 逐项估计，其余处对两个长度之比作一阶比较，利用 $p+q=l$ 消去零阶大项。固定 $l$ 及 $u=p/\Lambda\ne0$，极限是 $l-\alpha n(n\cdot l)$，$n=u/|u|$。两个球的指标在单位球边界外逐点趋于同一个指标。以 $C|l|^2|\widehat h(-l)|^2$ 支配，先径向积 $\int_0^1 r^2dr=1/3$，再用 Plancherel。球上 $\int(n^T e^0 n)^2 d\Omega=(8\pi/15)|e^0|^2$ 且 $\int n^T e^0 n\,d\Omega=0$，给 (4)。

每个固定带宽和精度的下界可以有限个原磁窗读取：在二阶核范数中逼近其 Riesz 代表的有限张量和，测试取光滑紧支 Fourier 窗；再在物理位置乘扩大截断，磁 Gram 和固定光滑 $h$ 的 Ward 配对由 Schwartz 收敛保持。因此任意只对普通紧支窗给出正确两磁 Ward 的原格力序列，都须付这些依次增加的普通范数下界。式 (4) 没有令带宽随格距同步增长，也没有为原应力的反射范数设定增长率。
