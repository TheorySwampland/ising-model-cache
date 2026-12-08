# 匿名自旋计数实现固定噪声的镜像读数

令 $Y=\sum_x b_x\sigma_x$ 为方差一的非负镜像磁窗，$X$ 为正侧的方差一磁窗，$B=\sum b_x$，$c=EXY$。在各格点独立投放 $N_x\sim\mathrm{Pois}(n b_x/B)$ 枚探针，独立于原自旋。仪器只报告命中正、负自旋的次数之差。令 $K_+,K_-$ 表示两类总次数，$T=B(K_+-K_-)/n$。固定精度取 $n=\lambda B^2$，$\lambda>0$；比较读数为 $Z=Y+\lambda^{-1/2}N$，$N$ 为独立标准高斯量。定义增益
\[
 G(T)=E[E(X\mid T)^2]-\frac{c^2}{1+1/\lambda},\qquad
 G(Z)=G_{\lambda^{-1/2}} .
\]
对每个 $B\ge1$，有
\[
            |G(T)-G(Z)|
        \le C_\lambda B^{-4/5}\log(2+B).                              \tag{1}
\]
无需在实验中加入高斯噪声，也无需报告位置或簇图。

## 两种读数的条件分布与预测误差

给定全体自旋，$K_\pm$ 独立且为均值 $n(1\pm Y/B)/2$ 的 Poisson 变量。这一条件律只依赖 $Y$。取 $h=B/n=1/(\lambda B)$，则 $T\in h\mathbb Z$，$E[T\mid Y]=Y$，$\operatorname{Var}(T\mid Y)=1/\lambda$。因此 $T$ 与 $Z$ 的线性预测解释方差完全相同。给定 $Y=y$，$T$ 的条件特征函数为
\[
 \phi_y(t)=\exp\{n(\cos(ht)-1)+i\lambda B y\sin(ht)\}.
\]
写 $g_y$ 为 $N(y,1/\lambda)$ 的密度。在格点反演区间 $|t|\le\pi/h$，由 $1-\cos(ht)\ge 2(ht)^2/\pi^2$、Taylor 余项及 $|y|\le B$，
\[
 |\phi_y(t)-e^{-t^2/(2\lambda)+iyt}|
 \le C_\lambda e^{-c_\lambda t^2}(t^4/B^2+|t|^3/B).
\]
实部指数之差至多 $C_\lambda t^4/B^2$，相位之差至多 $C_\lambda |y|\,|t|^3/B^2$，给出上式。高斯特征函数在反演区间外的积分以 $B^2$ 指数衰减。由 Fourier 反演，所有 $j,y$ 一致有
\[
          |h^{-1}\Pr(T=jh\mid y)-g_y(jh)|\le C_\lambda/B .
\]
取独立的 $U\sim\mathrm{Unif}[-h/2,h/2]$，$T+U$ 的条件密度在每个格胞内等于对应格点概率除以 $h$。$g_y$ 的导数一致有界，故该条件密度与 $g_y$ 的逐点差仍至多 $C_\lambda/B$。$T-y$ 的条件四阶矩为 $3/\lambda^2+h^2/\lambda$，$U$ 也有界。分别在 $|z-y|\le B^{1/5}$ 及其余区域用密度差和四阶矩尾界，得到
\[
 \sup_{|y|\le B}\|\mathcal L(T+U\mid y)-N(y,1/\lambda)\|_{\rm TV}
                      \le C_\lambda B^{-4/5}.                          \tag{2}
\]
由 $T+U$ 四舍五入可恢复 $T$，独立的格胞内随机量不改变最优预测。因此 (2) 也给出两个标量仪器间的双向随机模拟：向前添加 $U$，向后把高斯读数舍入格点。

因两个通道给定自旋均只依赖 $Y$，(2) 对 $(X,T+U)$ 与 $(X,Z)$ 的联合律同样成立。将 $X$ 截断到 $[-A,A]$ 得 $X_A$。对任一读数 $V$，
\[
 E[E(X_A\mid V)^2]=\sup_{|g|\le A} E[2X_A g(V)-g(V)^2].
\]
所以更换通道产生的差至多 $C_\lambda A^2B^{-4/5}$。原窗 Wick 界给 $E e^{tX}\le e^{t^2/2}$，故 $\|X-X_A\|_2\le C e^{-A^2/4}$ 对 $A\ge1$ 成立（对 $(|X|-A)_+^2$ 积分尾界）。条件期望是 $L^2$ 收缩，去截断时两平方范数之差至多 $2\|X-X_A\|_2$。取 $A^2=8\log(2+B)$ 即证 (1)。

还可直接校核三次仪器的偏差。若 $d=3-EY^4$，$D=3c-E[XY^3]$，$a=c/(1+1/\lambda)$，则
\[
              E[(X-aT)T^3]=a d-D-3a h^2 .                              \tag{3}
\]
事实上 $T$ 给定 $Y$ 的前三个中心累积量（自二阶起）为 $1/\lambda,h^2Y,h^2/\lambda$。与同均值高斯量相比，$EXT^3$ 的修正为 $h^2 c$，$ET^4$ 的修正为 $h^2(4+1/\lambda)$，相减即得。

## 匿名仪器的临界抽样量

现允许 $n$ 任意，并把两项匿名计数**同时**交给仪器。以两个独立 $\mathrm{Pois}(n/2)$ 的乘积律为参照 $Q$。写 $u=y/B$，取 $0\log0=0$，则
\[
 D_{\rm KL}(\mathcal L(K_+,K_-\mid y)\|Q)
 =\tfrac n2[(1+u)\log(1+u)+(1-u)\log(1-u)]\le n u^2 .
\]
末步用 $\log(1\pm u)\le\pm u$ 及边界连续性。平均后，$EY^2=1$ 和互信息链式法则给 $I(X;K_+,K_-)\le I(Y;K_+,K_-)\le n/B^2$。给定任一报告 $k$，将条件律相对原 $X$ 律的熵用 $tX$ 测试，利用原窗次高斯界并优化 $t$，可得 $D_{\rm KL}(\mathcal L(X\mid k)\|\mathcal L(X))\ge E[X\mid k]^2/2$。因此
\[
 \frac{c^2}{1+B^2/n}\le E[E(X\mid T)^2]
 \le E[E(X\mid K_+,K_-)^2]\le\min(1,2n/B^2).                        \tag{4}
\]
左端是 $T$ 的实际最佳线性预测解释方差。故在 $c\ge\delta>0$ 的宽上，匿名仪器读到正常数**总解释方差**的最小预算量级恰为 $B^2$。这个结论涉及匿名计数；给出采样位置、原图以及命中簇的全部颜色时，所揭示的信息更多。[稀疏探针的原 FK 质量](sparse-bridge.md)

端点 $p_*=3/2$ 有 $B^2\asymp R^3/\chi_R=R^{3/2+o(1)}$。分别取固定 $\lambda=1/4,1/9$ 便得到两档原自旋计数器。在[已有的二幂宽](mirror-regression.md)上，某一固定档的**非线性**增益 $\gtrsim (\log R)^{-2}$ 同宽转移到匿名计数，在[整面残差有正下界的同宽列](aligned-scale.md)上相应的 $\log^+(1/G)=o(\sqrt{\log R})$ 也保留。这两类结论都由 (1) 的幂次误差直接给出。端点的正常数非线性增益仍依赖原场。

上面的预算下界还适用于逐枚揭晓自旋、记录位置并且允许自适应选点的仪器。对任意至多 $n$ 次查询的记录 $\mathcal H_n$，
\[
       E[E(X\mid\mathcal H_n)^2]\le C_f n/B^2 .
\]
可先固定独立的选点随机数。给定已知历史 $\mathcal H$，下一枚尚未查询的原自旋 $\sigma_i$ 是二值量，条件均值鞅的这一步均方增量恰为 $\operatorname{Cov}(X,\sigma_i\mid\mathcal H)^2/\operatorname{Var}(\sigma_i\mid\mathcal H)$。后一个方差由最近邻有限能量下盖于 $\operatorname{sech}^2(6\beta_c)$。钉住已读点后，任意外场协方差上盖与零场比较给 $|\operatorname{Cov}(X,\sigma_i\mid\mathcal H)|\le\sum_x |a_x|G(x-i)\le C_f/B$，末步用平移盒磁化率行和和体窗归一。重读同一点无增量。由鞅差正交求和即得。取点可以在镜窗以外；若把 FK 簇图额外交给仪器，记录的定义随之改变。[自适应单自旋查询的原条件协方差估计 (2)](../../critical-3d-ising-uniqueness-source-flow/work/spin-query-budget.md)
