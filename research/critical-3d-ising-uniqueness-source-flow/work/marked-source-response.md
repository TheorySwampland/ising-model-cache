# 用一个原格自旋校准完整源响应

在固定临界自由态中写 $t=\log R,\ X=Y_t(f)=b(1/R)\sum_x f(x/R)\sigma_x$，取 $f\ge0$ 光滑紧支。$v=E X^2,\ u=E(\sigma_0 X)$；$v$ 用题面的共同窗归一化。对正参数 $\lambda$ 测同一个实频 $\theta=\pi/2$ 的标量
$$
 D=(1+2\lambda u+\lambda^2v)^{1/2},\qquad
 H_t(\lambda;f)=E\cos\!\left(\theta\frac{\sigma_0+\lambda X}{D}\right).
                                                                  \tag{1}
$$
带标记的变量直接取自同一个原格样本。标记的归一化权重在微观格点，随格距观察的源属于扩充的正源族；恢复的场仍是题面原来的光滑源场。

## 微观标记的全尺度积分

[原窗与两点估计][base] 给 $b(1/R)\asymp(R^3\chi_R)^{-1/2}$，$\chi_{CR}\le C_f\chi_R,\ \chi_R\le CR^2$。因此
$$
 0\le u\le C_f b(1/R)\chi_{C_fR}
       \le C_f(\chi_R/R^3)^{1/2}\le C_f e^{-t/2}.
$$
原几何流 $X'=Y_t(Af-k(t)f)$，$A=-x\cdot\nabla,\ k(t)=E[Y_t(\psi)Y_t(A\psi)]$ 有界。取一个固定非负光滑紧支包络盖住 $f, |Af-kf|$。同一估计给 $|u'|=O_f(e^{-t/2})$，共同矩界给 $|v|+|v'|\le C_f$。[精确尺度导数][drift]

设 $\phi_t(z)=Ee^{izX},\ M_t(z)=E[\sigma_0 e^{izX}]$。自旋翻转使 $M_t$ 只有奇数阶。按原 Ising 偶矩的 Wick 配对上界，每个含 $\sigma_0$ 的项中，该自旋必须同一个带窗因子配对。对非负 $f$，
$$
 0\le E[\sigma_0 X^{2m+1}]\le (2m+1)!!\,u\,v^m,\qquad
 |M_t(z)|\le |z|u\,e^{v|z|^2/2}.
$$
导数只将一个 $X$ 换成 $X'$；展开格点和，利用偶自旋矩非负逐系数取绝对值，用前述包络支配。每个配对仍有一个 $O_f(e^{-t/2})$ 的标记腿，其余两两配对有固定方差上盖。幂级数局部一致可求导，故在每个固定复频盘内
$$
 |M_t|+|\partial_t M_t|+|\partial_z M_t|=O(e^{-t/2}).             \tag{2}
$$
同法无标记的 $\phi_t$ 及此处需要的一、二阶频率导数和混合尺度导数在紧盘上有界。这些估计直接来自原律，未将标记和宏观场预先独立化。

令 $d=(1+\lambda^2v)^{1/2}$，引入函数
$$
 h_t(\lambda;f)=\cos(\theta/d)\,\phi_t(\theta\lambda/d).
$$
用 $e^{iy\sigma_0}=\cos y+i\sigma_0\sin y$ 分解 (1)。实轴上特征函数实值，分解的第二项为 $i\sin(\theta/D)M_t(\theta\lambda/D)$。在任一固定 $0\le\lambda\le L$，$D,d\ge1$，而 $|D-d|+|\partial_t(D-d)|\le C_{f,L}e^{-t/2}$。代入 (2) 及链式法则得
$$
 |H_t-h_t|+|\partial_t(H_t-h_t)|\le C_{f,L}e^{-t/2},
 \qquad
 \int_T^\infty|\partial_t(H_t-h_t)|\,dt\le2C_{f,L}e^{-T/2}.       \tag{3}
$$
因此可在两个任意晚时刻间替换整段标记的尺度响应。式 (3) 的小性不要求 $v$ 或 $\phi_t$ 已经收敛。

## 单一频率识别方差和完整场律

有限格距直接给出
$$
 H_t(0)=\partial_\lambda H_t(0)=0,\qquad \partial_\lambda^2 H_t(0)=\theta(v-u^2), \tag{4}
$$
其中 (4) 的一阶导数也针对 $\lambda$。事实上 $Z=(\sigma_0+\lambda X)/D$ 在零处的前两阶导数为 $X-u\sigma_0$ 和 $(3u^2-v)\sigma_0-2uX$，再用 $\cos(\theta\sigma_0)=0,\ \sin(\theta\sigma_0)=\sigma_0$。由此恢复 $v$ 的有限格距误差至多 $C_f/R$。

取一可数正测试族，其有理正组合足以极化并在 Schwartz 空间中稠密张成。固定任一列互不相同的 $\lambda_n>0,\ \lambda_n\to0$。则以下两个命题等价：

1. 题面共同归一化的场律沿所有实格距收敛。
2. 每个上述正源 $f$ 和每个 $n$ 的 $H_t(\lambda_n;f)$ 在 $t\to\infty$ 有极限。

为证逆向，比较任意两条场律切线。沿每条子列的同窗二阶矩与特征函数收敛，由 (3)，其标记响应极限是
$$
 \cos\!\left(\theta/\sqrt{1+\lambda^2v}\right)
 \phi\!\left(\theta\lambda/\sqrt{1+\lambda^2v}\right).
$$
此式在 $\lambda=0$ 附近解析；所有 $\lambda_n$ 的一致取值确定整个解析芽。二次项为 $\theta v\lambda^2/2$，故两切线的 $v$ 相同。若 $v>0$，任一充分小正 $\lambda$ 的余弦因子严格正，除掉后得到两 $\phi$ 在零点附近相同。指数矩界给整个标量律相同；若 $v=0$ 则两者都退化为零。正源极化、紧性与矩确定性给完整场律唯一。正向由切线公式及 (3) 得出。非零性和全部固定 Schwartz 混合矩随后由[同一归一化的既有接口][base]给出。

[已有四阶重建][anchor] 以宏观非高斯源作方差标尺。这里的单个微观自旋能在高斯分支上也恢复相对方差，而且其尺度误差有绝对积分上界。标记的引入并未支付 $h_t$ 本身的漂移。以 $f=\psi$ 为例，$v=1$。展开 $h_t$ 时 $\lambda^2,\lambda^4$ 项不随 $t$ 改变；$\lambda^6$ 项含 $\theta^5 E Y_t(\psi)^4/48$，其余仅依 $\theta$。这是该参考窗首个仍需原格尺度选择的矩。控制一个参考窗的四阶响应还不足以识别整个场律。

## 固定一块增长区域内的全部自旋

同一误差还可以对介观区域内任意指定的自旋构型取上确界。设 $B_r=\{x:\|x\|_\infty\le r\}$，$1\le r\le R$。固定有限个光滑紧支观测 $f_i$，可带符号。对它们组成的向量 $Y_t$，用普通欧氏空间的 Wasserstein 一阶距离，有
$$
 \sup_{\eta\in\{\pm1\}^{B_r}}
 W_1\big(\operatorname{Law}(Y_t\mid\sigma_{B_r}=\eta),\
            \operatorname{Law}(Y_t)\big)
 \le C_{(f_i)}\left[b(1/R)r^3+r^2\sqrt{\chi_R/R^3}\right].         \tag{5}
$$
式中保留原态的 $b$。证明先在容纳源的有限自由盒中作单调耦合，以下估计用无限自由态两点作上界，再取体积极限。最近邻的空间 Markov 性使盒外的条件律只依赖内边界所给的自旋，所有条件律均夹在全负与全正内边界之间。按顺序把内边界逐点钉到正。一枚新钉点 $y$ 对外点 $x$ 的均值增量，精确为当前协方差 $\operatorname{Cov}(\sigma_x,\sigma_y)/(1+E\sigma_y)$。先前正钉点可由非负外场取极限。GHS 使当前协方差不超过零场的 $G(x-y)$，而分母至少为一。全负边界反号对称，因此两个极端均值之差至多 $2\sum_{y\in\partial B_r}G(x-y)$。对一般条件构型和无条件混合律，分别单调耦合到同一全负外部律，再用三角不等式。带号观测逐格取绝对系数，单调自旋之差的绝对期望等于均值差。每个边界点与所有测试位置的两点和至多 $C\chi_{C R}\le C'\chi_R$，而 $|\partial B_r|=O(r^2)$。内区即使所有自旋相反也只付 $O(b(1/R) r^3)$。相加即得 (5)。这里使用 GHS 的非负场版本，任意混合符号的内区条件只用于空间 Markov 性和单调夹逼。[GHS 与原模型的使用范围][ghs]

因此 $r=o(R^{1/4})$ 时，任何如此指定的微观构型都不能改变原有子列的有限维磁场极限。若 $r\le R^{1/4-\varepsilon}$，误差沿几何层绝对可和。这给出一个可用于比较不同小区域条件的尺寸；固定比例大块之间仍可能有不衰减的相关。

[ghs]: https://doi.org/10.1063/1.1665211
[base]: ../input/foundation.md
[drift]: https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/scale-drift.md
[anchor]: https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-moment-variance-reconstruction.md
