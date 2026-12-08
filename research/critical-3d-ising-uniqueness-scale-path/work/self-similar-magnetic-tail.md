# 自相似切线的磁化尾常数与零点密度

取一条连续自相似的实际归一化切线 $\mu$。设 $X(f(\cdot/L))\stackrel{\rm law}=L^y X(f)$，且 $3/2<y<3$。记 $q=3/y\in(1,2)$、$q'=q/(q-1)$。全尺度场律唯一时自动有自相似性及 $y=(5-a)/2$，其中 $a$ 为相邻轴点的极限斜率。以下只需这一条切线本身满足假设。对非零 $f\in C_c^\infty$、$f\ge0$，有同一个常数 $0<c_\mu\le\infty$ 使
$$
 \lim_{t\to\infty}t^{-q}\log E_\mu e^{tX(f)}
       =c_\mu\int f(x)^q\,dx .                                  \tag{1}
$$
若 $c_\mu<\infty$，记 $A_f=c_\mu\int f^q$，则
$$
 \begin{split}
 \lim_{x\to\infty}x^{-q'}\log\mathbb P_\mu(X(f)\ge x)
     &=-(q-1)q^{-q'}A_f^{-1/(q-1)},\\
 \lim_{T\to\infty}T^{-q}\#\{j:0<y_j\le T\}
     &=\pi^{-1}\sin(\pi q/2)\,A_f ,
 \end{split}                                                     \tag{2}
$$
其中 $iy_j$ 为 $X(f)$ 的矩母函数的正虚轴零点，按重数计。若 $c_\mu=\infty$，则 (1) 的左端对每个正窗都趋于无穷。原晶格的归一化压强 $K_r$ 一致有界足以保证 $c_\mu<\infty$。后一个条件有待在原模型上判定。

## 固定大盒与变化的正源

记 $\Lambda_L=[0,L]^3$、$\Phi(g)=\log E_\mu e^{X(g)}$。立方指标和有界阶梯测试通过均方逼近定义：二点协方差局部有限，平移不变性及边界的零 Lebesgue 测度使测试误差趋零；零场高斯矩界同时保证指数矩收敛。联合倾斜下仍有 FKG（先在原格固定非负测试取极限）。因此对不交格胞的非负测试，$\Phi(\sum_j g_j)\ge\sum_j\Phi(g_j)$。对 $0\le g\le h$ 还有 $\Phi(g)\le\Phi(h)$，用 FKG 及翻转对称性应用于 $g,h-g$ 即得。用边长 $l$ 的立方体平铺大盒 $\Lambda_L$ 的内部，有
$$
 p(u)=\lim_{L\to\infty}L^{-3}\Phi(u\mathbf1_{\Lambda_L})
      =\sup_{l>0}l^{-3}\Phi(u\mathbf1_{\Lambda_l}).
$$
在右边固定任一 $l$ 即给出下极限；上极限直接由上确界控制。对 $u>0$，非零立方方差使 $p(u)>0$。自相似性给出 $p(u)=u^q p(1)$，即取 $c_\mu=p(1)$。有界原格压强时，[原场平铺上界](magnetic-pressure-scale.md) 适用于立方指标，给出 $p(1)<\infty$。

现在设 $c_\mu<\infty$。在固定立方盒上作有限个等方格胞划分，对应扩大 $L$ 倍的格胞记为 $Q_j$。令 $0\le h_j\le H$ 为各格胞源强。不同格胞间的相互作用给对数矩母函数带来的差额满足
$$
 0\le\Phi\Big(\sum_jh_j\mathbf1_{Q_j}\Big)
          -\sum_j\Phi(h_j\mathbf1_{Q_j})
 \le \Phi\Big(H\sum_j\mathbf1_{Q_j}\Big)-\sum_j\Phi(H\mathbf1_{Q_j}).
$$
确实，差额对每个 $h_i$ 非减，其偏导是全体正源下与只加第 $i$ 块源时该块磁化的均值之差，FKG 沿其余正源的倾斜给出非负性。右端除以 $L^3$ 后趋零，因大盒及每一格胞的单位体积极限都是 $p(H)$。所以任意非负阶梯源的热力学极限恰为 $\int p(h(x))dx$。用内外阶梯近似夹住 $f$，得到
$$
 L^{-3}\Phi(f(\cdot/L))\longrightarrow c_\mu\int f^q .
$$
自相似性以 $t=L^y$ 给出 (1)。若 $p(1)=\infty$，只取 $f$ 有正下界的一个内立方就得到同样的无穷极限；此时没有使用无穷量相减。

## 由对数矩母函数到原磁化与 Lee–Yang 计数

写 $\phi(t)=\Phi(tf)$，$X=X(f)$。上尾的指数上界由 $\phi(t)-tx$ 优化。下界在密度 $e^{tX-\phi(t)}$ 的倾斜律下证明。给定 $\epsilon>0$，以 $\pm\eta t$ 作指数 Markov 界，利用 $\phi((1\pm\eta)t)/t^q\to A_f(1\pm\eta)^q$，先选足够小的固定 $\eta>0$，得
$$
 \mathbb P_t\{|X/t^{q-1}-q A_f|>\epsilon\}
 \le 2e^{-c_{\epsilon} t^q}
$$
对大 $t$ 成立。将密度乘回，在 $x=(qA_f-\epsilon)t^{q-1}$ 处得到
$\log\mathbb P\{X\ge x\}\ge \phi(t)-(qA_f+\epsilon)t^q+o(t^q)$。令 $\epsilon\downarrow0$ 得 (2) 的首式。

对零点计数，$q<2$ 及 (1) 消去了 Lee–Yang 乘积的高斯指数因子，故 $\phi(t)=\sum_j\log(1+t^2/y_j^2)$。记 $N(b)=\#\{y_j\le b\}$。由 $\phi(t)\ge(\log2)N(t)$ 有 $N(b)\le C b^q$ 对所有 $b>0$ 成立（原点附近有无零邻域）。考虑测度 $\rho_T=T^{-q}\sum_j\delta_{y_j/T}$，局部质量界给出任意子列的模糊收敛子列。对 $0<\epsilon<1<L$，$\rho_T$ 在 $u<\epsilon$ 和 $u>L$ 两端对测试 $\log(1+z^2/u^2)$ 的积分分别为 $O_z(\epsilon^q(1+|\log\epsilon|))$ 和 $O_z(L^{q-2})$，来自计数界的分部积分。因此任一极限 $\rho$ 满足
$$
 \int_0^\infty \log(1+z^2/u^2)\,\rho(du)=A_f z^q\qquad(z>0).
$$
对 $z^2$ 求导得到 $(u^2)_*\rho$ 的 Stieltjes 变换；此变换在 $\int(1+u^2)^{-1}\rho(du)<\infty$ 的正测度中唯一。直接代入 $d\rho=cq u^{q-1}du$，分部积分给出变换前的积分为 $c\pi z^q/\sin(\pi q/2)$。唯一性确定 $c=A_f\sin(\pi q/2)/\pi$。极限在 $1$ 无原子，在零附近一致紧，取 $(0,1]$ 的质量即得 (2) 次式。以上常数只涉及该切线自身的压强；与先在原格取热力学极限所得压强的相等性尚需另外证明。

## 一枚正磁窗选出的整个磁化剖面

在 $c_\mu<\infty$ 的分支，固定非零正窗 $h$，条件只取**原场**的单个事件 $E_x=\{X(h)\ge x\}$。对每个实光滑紧支测试 $g$ 和 $\epsilon>0$，存在 $d>0$ 使
$$
 \mathbb P_\mu\!\left(
 \left|\frac{X(g)}{x}-\frac{\int h^{q-1}g}{\int h^q}\right|>\epsilon
 \,\middle|\, E_x\right)\le e^{-d x^{q'}} \qquad(x\gg1).             \tag{3}
$$
因此在任意固定有限组读数上，所选出的空间密度为 $h^{q-1}/\int h^q$。$g$ 可以跨过窗的边界，也可以完全在支撑外。后者的条件读数在除以 $x$ 后趋于零。

令 $A_h=c_\mu\int h^q$，$x=q A_h t^{q-1}$，考虑密度 $e^{t X(h)-\Phi(th)}$ 下的场。任一实源 $k$ 满足 $\Phi(k)\le\Phi(|k|)$：在格点展开偶矩，用 Griffiths 非负性逐项控制，再取极限。非负连续紧支源亦满足 (1)，由光滑上下逼近即可。故给定实 $u$，
$$
 \limsup_{t\to\infty}t^{-q}
   \log E_{th}\exp\big(ut X(g)\big)
 \ \le\ c_\mu\int \big(|h+ug|^q-h^q\big).
$$
右端在 $u=0$ 可微，导数为 $D=c_\mu q\int h^{q-1}g$，包括 $h=0$ 的部分。分别取小的正、负 $u$ 作指数 Markov 估计，得在倾斜律下 $|t^{1-q}X(g)-D|>\epsilon q A_h$ 的概率至多 $2e^{-c_\epsilon t^q}$。在 $E_x$ 上撤去倾斜时，密度至多 $e^{\Phi(th)-tx}$，而 (2) 给出 $\log P(E_x)=\Phi(th)-tx+o(t^q)$，相除即得 (3)。这里仅对非负源使用了 (1) 的精确极限。

沿任何实现 $\mu$ 的原生半径列，也可让阈值 $x$ 足够慢地趋于无穷，在真正的零场自旋中得到相同条件密度及 (2) 第一式的代价。具体地，先将 $x$ 固定在趋于无穷的一串连续点上，原生参考磁化的事件概率收敛且严格为正。联合读数用闭集上界并把偏差阈值略微缩小，再选每个阈值的起始半径，使尾概率的相对误差小于 $1/j$，条件偏差概率仍指数小。在各段上固定该阈值，对可数个预定测试及有理正容差作对角化即可。没有给出适用于任意增长速度的原格阈值结论。
