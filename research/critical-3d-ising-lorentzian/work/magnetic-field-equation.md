# 原局部磁场方程在固定热谱窗口中的三条磁腿

在三维临界最近邻 Ising 模型中，单点条件均值所给的三邻居、五邻居组合有一个严格定号的融合 Wick 差。取一枚局部星形插入和三枚两两分离的光滑磁源，把星形插入按三根磁腿的尺度放大。其单副本读数趋零，按同一格点二点配出的读数严格为负。后者可由三份独立的原自旋在同一个固定正能窗内实现。结论延伸到齐次近临界温窗。相同星形插入在较大的 $R^2$ 放大下，还可从原两点谱中读出质量平方。三个或五个近端自旋的格距始终固定，因此这些结论允许四个固定线性磁源仍有高斯极限。

对轴向星形中的任意三个不同邻居，单副本的真实六阶累积量本身也有双边估计。对任意五个不同邻居，相应的负八阶累积量满足同一估计。二者均与三条根到远源的磁腿之积加上原四点亏额相当，比较常数对全部远端位置一致。于是按原磁化尺度平均后的六阶、八阶有号组合为 $\asymp h_R+D_{4,R}$，其中 $D_{4,R}$ 是题面的四枚固定线性磁源所给的亏额。这个双向比较直接在原零场测度成立。

以下 $H_\beta$ 为把一个格点空间坐标当作欧氏时间得到的原转移生成元。热浴动力学中，已有紧支撑探针的弱 Stein 恒等式、三阶 Hermite 检验及过滤的力。本节使用原平衡态的单点条件均值。[热浴力过滤的既有结论](../../critical-3d-ising-spde/work/filtered-force.md)

## 条件方程与三根磁腿的尺度

写 $N=\{\pm e_1,\pm e_2,\pm e_3\}$，$T_{j,x}=\sum_{A\subset N,\ |A|=j}\prod_{v\in A}\sigma_{x+v}$，$S_x=T_{1,x}$。令 $a_j=a_j(\beta)$ 为 $\tanh(\beta S_x)=a_1S_x+a_3T_{3,x}+a_5T_{5,x}$ 的系数。定义

$$
 O_{\beta,x}=a_3T_{3,x}+a_5T_{5,x}-(1-6a_1)\sigma_x,\qquad
 s^\gamma_x=(\sigma_x-\tanh(\gamma S_x))\cosh^2(\gamma S_x).
$$

对不含中心点 $x$ 的任意 $F$，单点条件平均给

$$
 \langle O_{\beta,x}F\rangle_\beta
       =-a_1\langle\Delta_{\rm lat}\sigma_x\,F\rangle_\beta,
 \qquad \Delta_{\rm lat}\sigma_x=S_x-6\sigma_x.                         \tag{1}
$$

相同条件使 $s^\beta_x$ 在与反射面有空隙的 OS 空间为零。在有限自由盒的内部即可得 (1)，再按原自由耗尽传递。对临界单腿 IIC 系数，$\lambda(S)=6$ 及 (1) 给 $a_3\lambda(T_3)+a_5\lambda(T_5)=1-6a_1$，所以 $O_c$ 已经减去正确的一根磁腿。IIC 还给每个单独的 $T_j-\lambda(T_j)\sigma$ 在磁化尺度上的均方收敛。[有限邻域的 IIC 替换](local-spin-projection.md) · [邻居展开与单个三邻居的远端亏额](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit/work/boundary-regression-bound.md)

以下用临界方差确定 $b_R$，写 $\Psi_R(g)=b_R\sum_y g(y/R)\sigma_y$ 和 $h_R=(b_RR^3)^{-2}\asymp\chi_R/R^3$。设 $f,g_1,g_2,g_3$ 是四枚固定位形，支撑彼此有正距离。取 $X_i=\Psi_R(g_i)$，在实际温度 $\beta$ 用其自己的二点定义

$$
 \mathcal H_{3,\beta}(X_1,X_2,X_3)
     =X_1X_2X_3-\sum_{\{i,j\}}\langle X_iX_j\rangle_\beta X_k,
       \qquad \{k\}=\{1,2,3\}\setminus\{i,j\}.
$$

对 $f_R(x)=f(x/R)$ 写 $L_R f_R(x)=R^2\Delta_{\rm lat}f_R(x)$，在 $\Psi_R$ 中也允许此格点权。离散分部和 (1) 给

$$
 \frac{b_R}{h_R}\sum_x f_R(x)
       \langle O_{\beta,x}\mathcal H_{3,\beta}\rangle_\beta
    =-\frac{a_1}{R^2h_R}\,
       \kappa_{4,\beta}(\Psi_R(L_R f_R),X_1,X_2,X_3).                 \tag{2}
$$

右端的四阶累积量一致有界。固定支撑内 $L_R f_R$ 及其误差 $L_R f_R-(\Delta f)_R$ 分别有 $C_f$ 和 $C_fR^{-2}$ 的上界，应用原磁化的 Wick 矩上界即可。原三维下界 $\chi_R\ge cR^{4/3}$ 使 $R^2 h_R\to\infty$。用正时且离时零有空隙的 $f$ 制备向量，记 $[\,\cdot\,]_\beta$ 为原转移中的相应态，则

$$
 \left[\frac{b_R}{h_R}\sum_x f_R(x)O_{\beta,x}\right]_\beta
       =-\frac{a_1}{R^2 h_R}[\Psi_R(L_R f_R)]_\beta,\qquad
 \left\|\left[\frac{b_R}{h_R}\sum_x f_R(x)O_{\beta,x}\right]_\beta\right\|
        \le \frac{C_f}{R^2 h_R}.                                    \tag{3}
$$

同一不等式乘以任意范数至多一的原谱滤波仍成立。这里把 (1) 用于反射面另一侧的全部圆柱函数，它们在原重建空间稠密。临界及 $\beta\le\beta_c$ 的范数由临界正包络二点控制。普通概率空间里的局部创新含对角涨落，(3) 使用正时间空隙。[易感率下界及原规范](gaussian-scale-orbit.md) · [局部创新的普通方差](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit/work/composite-response.md)

## 五邻居留下的内部收缩

取与原格共同两点 $G_\beta$ 的中心高斯族 $\zeta_x$，在相同的多项式中把每个 $\sigma_x$ 换成 $\zeta_x$，记期望为 $E_{\rm W}$。对任何协方差聚点 $C$，令 $\ell_i(z)=(C*g_i)(z)$。沿对应临界子列，

$$
 \frac{b_R}{h_R}\sum_x f_R(x)E_{\rm W}[O_{\beta_c,x}\mathcal H_{3,c}]
       \longrightarrow 6K_c\int f(z)\prod_{i=1}^3\ell_i(z)\,dz ,
 \qquad
 K_c=20a_3+4a_5\sum_{\{v,w\}\subset N}G_c(v-w)<0 .                  \tag{4}
$$

格点上的单腿除以 $\sqrt{h_R}$ 为 $b_R^2R^3\sum_y G_\beta(y-x)g_i(y/R)$。正测度 $b_R^2R^3\sum_yG_\beta(y)\delta_{y/R}$ 在紧集上质量一致有界，通过再配一枚光滑体源识别其与 $g_i$ 的卷积极限，导数的包络给局部一致收敛到 $C*g_i$。单位格移不改变极限。Wick 减除项恰好消去外部三点之间的每一种配对。每组三邻居留下 $3!$ 个不同的外部匹配，共 $\binom63=20$ 组。每组五邻居须在内部配成一对，其余三个向外匹配。每对内部邻居恰出现于 $\binom43=4$ 组五邻居。中心单自旋项贡献为零。最后 $b_RR^3\sqrt{h_R}=1$ 给 (4) 的规范。取非负非零源，任何含非零位置谱的切向都使其中的积分严格正。这些条件特别适用于 $p_*>1$ 的无接触方差记录。[方差记录的分离源与位置谱](positive-shell-jump.md)

令 $u=\tanh(2\beta)$ 和 $r=a_5/|a_3|$。对邻居和 $6,4,2,0$ 验证 Walsh 展开得

$$
 a_3=-\frac{u^3}{4(1+3u^2)},\qquad
 a_5=\frac{u^5}{2(1+u^2)(1+3u^2)},\qquad
 r=\frac{2u^2}{1+u^2}\le u\le 2\beta .
$$

取 $\lambda(k)=2\sum_{i=1}^3(1-\cos k_i)$，$A(k)=6-\lambda(k)$，$d\bar k=d^3k/(2\pi)^3$，$W=\int 6/\lambda(k)\,d\bar k$，积分域为 $[-\pi,\pi]^3$。临界态在零动量无原子，原格红外界 $\widehat G_c(k)\le1/(\beta_c\lambda(k))$ 和 $\int\lambda\,d\bar k=6$ 给

$$
 \langle S_0^2\rangle_c
       \le\beta_c^{-1}\int A(k)^2/\lambda(k)\,d\bar k
       =6(W-1)/\beta_c .
$$

因为 $2\sum_{\{v,w\}}G_c(v-w)=\langle S_0^2\rangle_c-6$，有 $4r\sum_{\{v,w\}}G_c(v-w)\le24(W-1)<20$，故 $K_c\le-|a_3|[20-24(W-1)]<0$。[原格红外界的规范](rotation-infrared-slack.md) · [简单立方格的 Watson 积分](https://arxiv.org/abs/1004.1435)

此处只需粗界 $W<11/6$，亦可不求 Watson 积分值。设 $p_{2n}$ 为简单立方随机游走的 $2n$ 步返原概率。$\widehat p(k)=\sum_i\cos(k_i)/3$ 在 $k\mapsto k+(\pi,\pi,\pi)$ 下变号。在 $\widehat p\ge0$ 的半区用 $\widehat p^{2n}\le\exp[-2n(1-\widehat p)]$，再由 $1-\cos v\ge2v^2/\pi^2$ 放大高斯积分域，得 $p_{2n}\le(3\pi)^{3/2}/(32n^{3/2})$。有限和 $\sum_{n=0}^{25}6^{-2n}\sum_{i+j+k=n}(2n)!/(i!j!k!)^2$ 等于 $7311836926188454323025546275876265/5133117902915993882050116855005184<29/20$。尾和至多 $(3\pi)^{3/2}/80$。两项之和小于 $11/6$。

## 在实际近临界转移中测量融合差

上述比较允许 $\beta=\beta_R\uparrow\beta_c$，其中 $(\beta_c-\beta_R)d_{c,R}$ 有界、$d_{c,R}^2=\sum_{x,y\in Q_R}G_c(x-y)^2$。临界与冷侧的同一组体磁化有趋零的均方耦合误差，固定距离的 $G_{\beta_R}(v-w)$ 由自由耗尽和单调性趋于 $G_c(v-w)$。故 (2)–(4) 在整个温窗保留同一极限。[齐次全空间的近临界耦合，式 (1)、(5)](thermal-operator-weight.md)

式 (4) 的参考值可仅用原模型的可测量期望实现。取三份独立的 $\beta_R$ 自旋。对于三元集 $A\subset N$，写

$$
 P_{A,x}=\sum_{(u_1,u_2,u_3)\ {\rm 排列}\ A}
       \sigma^{1}_{x+u_1}\sigma^{2}_{x+u_2}\sigma^{3}_{x+u_3},\qquad
 B_x=a_3\sum_{|A|=3}P_{A,x}
       +a_5\sum_{|D|=5}\sum_{\{v,w\}\subset D}
                G_\beta(v-w)P_{D\setminus\{v,w\},x}.
$$

$B_x$ 配对到 $Y^\times=X_1^1X_2^2X_3^3$，逐格精确等于 (4) 中的 Wick 配对。真实单副本 $O_{\beta,x}$ 配到 $\mathcal H_{3,\beta}$ 则给 (2)。这两种制备都可放进同一个张量积转移，生成元 $D_\times$ 为三份实际 $RH_\beta$ 之和。单副本制备在另外两份放真空。三份上的正时间星形态 $v^\times_R=[(b_R/h_R)\sum f_R B_x]$ 范数一致有界。把它向反射面平移一半的预留正时空隙后，平方中的三条跨面腿各由 $C_fh_R$ 上盖，规范与双和给 $(b_R/h_R)^2 R^6 h_R^3=1$。这里用 MMS 的 $G_c(z)\le C_\delta\chi_R/R^3$ 于 $|z|_\infty\ge\delta R$，冷侧由临界上盖。同理，三个分离外源的向量 $y^\times_R$ 及单副本三源向量范数均有固定上界。

令星形与外源分别位于反射面的两侧，各留固定时间空隙。对与 OS 内积相配的两枚正侧制备，把星形测试先从原位置反射过来。四枚测试可以只在时间坐标上分离。对 $t\ge0$，$\langle v^\times_R,e^{-tD_\times}y^\times_R\rangle$ 的极限为 (4) 中把外部三源再远移 $t$ 后的值。格时取整误差由预留空隙给的统一指数谱尾控制。这些有界变差的交叉谱测度弱收敛，由全部 $t\ge0$ 的 Laplace 变换确定。可选每个测试都是非负时间形状与同一横向形状的乘积，后者取非负紧光滑函数与其反射的卷积，使横向 Fourier 因子也非负。在两点质量表示中，极限交叉谱是 $6K_c$ 乘上一枚正测度。其能量为

$$
 E=\omega_1+\omega_2+\omega_3,\qquad
 \omega_j=(|k_j|^2+m_j^2)^{1/2}.
$$

确实，将三条跨面真实磁腿分别作横向 Fourier 变换。正时间形状产生正的 Laplace 因子，空间因子是 $\widehat f_{\rm sp}(-\sum_j k_j)\prod_j\widehat g_{j,\rm sp}(k_j)$，质量权为 $\prod_j[\nu(dm_j)d^2k_j/((2\pi)^2\,2\omega_j)]$。所有 Fourier 因子在原点附近严格正。任取带正谱权的一段有限质量，再取小的非零动量，就得到正且有限的总能量。于是存在固定 $0<E_0<E_1<\infty$ 和 $0\le w\le1$、$w\in C_c(E_0,E_1)$，使

$$
 \lim_R\langle v^\times_R,w(D_\times)y^\times_R\rangle<0,\qquad
 \lim_R\left\langle
       \left[\frac{b_R}{h_R}\sum f_R O_{\beta_R,x}\right]_{\beta_R},
       w(RH_{\beta_R})[\mathcal H_{3,\beta_R}]_{\beta_R}
                \right\rangle=0 .                                  \tag{5}
$$

第二式直接由 (3) 得到。正时间间隔允许在每一温度自己的原热谱上使用同一 $w$，无需比较不同 Hilbert 空间的谱投影。式 (5) 给单副本减三副本的严格正差，包含的分别是中心有三枚或五枚格点自旋的六点或八点量，另有定义中的低阶减项。

## 温度固定的局部磁响应与质量平方

为识别 (3) 在 $R^2b_R$ 尺度上的实际热谱，冻结 $s_x^c=s_x^{\beta_c}$ 这一格点函数，再在 $\beta=\beta_c-t$ 测它。符号 $\doteq_\beta$ 表示对全部不含中心点的插入有相同矩。在同一个实际温度中，恒有

$$
 s^{\beta+v}_x\doteq_\beta
       -\tfrac12\sinh(2vS_x)
       -\tfrac12\tanh(\beta S_x)[\cosh(2vS_x)-1].                    \tag{6}
$$

这是将 $s^\gamma_x=[\sigma_x(1+\cosh(2\gamma S_x))-\sinh(2\gamma S_x)]/2$ 作单点条件平均。特别地，$t^{-1}s_x^c\doteq_\beta -S_x+O(t)$，格点余项绝对值一致有界于 $Ct$。若 $0<t\le T/d_{c,R}$，则 $d_{c,R}\ge cR^{3/2}$ 以及 $b_RR^3\asymp R^{3/2}/\sqrt{\chi_R}$ 使误差经磁化规范求和后仍趋零。两枚实际正时态因此满足

$$
 \begin{split}
 \left[\frac{b_R}{t}\sum f_R s^c_x\right]_{\beta}
      &=-6[\Psi_R(f)]_\beta+o_{\rm OS}(1),\\
 \left[R^2b_R\sum f_R O_{\beta,x}\right]_{\beta}
      &=-a_1(\beta)[\Psi_R(L_R f_R)]_\beta .
 \end{split}                                                        \tag{7}
$$

第一式中 $\sum f_R S_x=\sum(6 f_R+\Delta_{\rm lat}f_R)\sigma_x$。例如 $t=\tau/R^2$ 对每个固定 $\tau>0$ 都在温窗内，因为三维红外给 $d_{c,R}\le CR^2$。这时两种局部插入均可固定用 $R^2 b_R$，冻结插入的首系数为 $-6\tau$。

正时单腿在质量 $m$ 的跨面分量上满足 $\Delta C_m=m^2 C_m$，接触项因空隙消失。因此 (7) 两行的极限谱乘子分别是 $-6$ 与 $-a_1(\beta_c)m^2$。例如对一枚非零正时时间形状和横向 Fourier 形状，$w(RH_\beta)$ 作用后的两态 Gram 矩阵是对 $(-6,-a_1m^2)$ 的外积用 $|w(\omega)U_f(\omega,k)|^2\,d^2k\,\nu(dm)/((2\pi)^2\,2\omega)$ 积分的极限表达式，这里 $U_f(\omega,k)=\int_0^\infty e^{-t\omega}\widehat f(t,k)\,dt$。其收敛由 (7)、正时空隙与原磁化二点的冷侧耦合得到。若无接触 $p_*>1$ 方差记录的切向取作 $C$，则 $\nu$ 的支撑含无限多个不同质量。可选 $f$ 及固定有界能窗同时读到两段不同质量，所得 Gram 行列式严格正，等于正因子乘该权下 $m^2$ 的方差。单独的第二行与磁态的交叉谱在选到正质量的窗内严格为负。[质量支撑及真实转移的磁谱](mass-resolved-boundary.md)

另有一个同温度的有限差分可逐项访问邻居函数。取 (6) 于 $v=\pm u$ 后相减，得 $s^{\beta-u}_x-s^{\beta+u}_x\doteq_\beta\sinh(2u S_x)$。右端恰为 $(\cosh 2u)^6\sum_{j=1,3,5}(\tanh 2u)^jT_{j,x}$。取三个不同的 $u>0$，Vandermonde 逆给每个 $T_j$ 各自的分离矩。这里改变的是测量函数，三种差分放在同一份 Gibbs 态和同一原转移中。

## 单副本六阶及八阶累积量的双边估计

固定 $A\subset N$，取 $j=|A|=3$ 或 $5$，令 $X_1,X_2,X_3$ 为中心固定格盒以外的非负权磁化。这里的 $\kappa_{j+3}$ 把 $A$ 的每一枚自旋分别作为一个标签。写 $L_i(x)=\langle\sigma_xX_i\rangle_\beta$、$D_4(x;\mathbf X)=-\kappa_{4,\beta}(\sigma_x,X_1,X_2,X_3)$。在原最近邻无限自由态及充分大自由盒的内部，若 $\beta_c/2\le\beta\le\beta_c$，则

$$
 \begin{split}
 \kappa_{6,\beta}((\sigma_{x+v})_{v\in A},\mathbf X)
      &\asymp D_4(x;\mathbf X)+\prod_iL_i(x) \qquad (|A|=3),\\
 -\kappa_{8,\beta}((\sigma_{x+v})_{v\in A},\mathbf X)
      &\asymp D_4(x;\mathbf X)+\prod_iL_i(x) \qquad (|A|=5).
 \end{split}                                                        \tag{8}
$$

先取原有限盒和三个远端点自旋。为给下界，将 $x+A$ 中每个顶点都删成只与 $x$ 相邻的叶点。至多五个所选邻居使中心仍与盒外相连。在所得图 $H_-$ 中，这些叶自旋给定中心后各自独立，且条件均值为 $(\tanh\beta)\sigma_x$。联合矩的任一分块都只含每枚叶最多一次，所以相应 $\kappa_{j+3}$ 精确等于 $(\tanh\beta)^j$ 乘 $j$ 枚中心重复标签的同阶量。为给上界，将原图中 $x$ 到所选邻居的耦合增至无穷，得到并点图 $H_+$。其累积量就是多枚中心重复标签的量。有限铁磁 Ising 的有符号累积量对增键单调，遂将原格的两个有符号量分别夹于这两图。[Camia–Jiang–Newman，定理 1](https://arxiv.org/abs/2207.12247) · [原作者的更正证明](https://arxiv.org/abs/2611.09151)

对任一图，以远场倾斜稳态的中心均值记为 $m(\mathbf t)$，对应权为 $\exp(\sum_i t_iX_i)$。再加中心场 $s$ 时，配分比恰为 $\cosh s+m(\mathbf t)\sinh s$。其对数关于 $s$ 在零点的三阶、五阶导分别为 $-2m+2m^3$、$16m-40m^3+24m^5$。用 $m(0)=0$，关于每个外场微分一次，得

$$
 \kappa_6(x,x,x,\mathbf X)=2D_4(x;\mathbf X)+12\prod_i L_i(x),
 \qquad
 -\kappa_8(x,x,x,x,x,\mathbf X)=16D_4(x;\mathbf X)+240\prod_i L_i(x).
                                                                    \tag{9}
$$

两种改图的 $L_i$ 和 $D_4$ 与原图有统一正的上下比。为证此点，在 $x$ 周围取包含全部改动的固定盒 $B$，边界顶点距所选邻居至少两步。三种图在 $B$ 里的子图均连通，边界顶点与盒外边完全相同。并点先取有限图上的强键极限，删去自环并将平行边看成有限正耦合。在一份整数电流的求和中固定所有盒外边流量，内部每个顶点要求的奇偶由盒外边及源确定。三个内图可行的条件均为这些要求的总和是偶数。只要可行，就可在内图取一条边奇偶链实现这张表，再给每一条偶边加到正偶流量，使全部内边占据。有限多个奇偶表与固定内图给所有可行表的内部配分和以共同的正上下界，强制全部内边占据后亦有共同的正下界，常数在所给温区一致。这首先比较了二点的带源分子及真空分母。

对于 $D_4(x;y_1,y_2,y_3)$，用两份源为 $\{x,y_1\}$ 及 $\{y_2,y_3\}$ 的原电流，带上并图的 $x\leftrightarrow y_2$ 指示，再除以两份真空配分和、乘二。给定两份盒外电流，只要该事件可发生，$y_2$ 就能沿外边到达某个边界顶点。反过来，一旦外部可达且两份奇偶表均可行，在第一内图强制全部内边占据即保证 $x\leftrightarrow y_2$。因此三个图中带指示的内部和均与相同的外部可达指示界比。求和外部并用前述分母比较，即得 $D_4$ 的双向比较。这一证明对每个固定 $R$ 的自由耗尽一致。最后乘三个非负远端格权、求和，(9) 给出 (8)。[原格四点的两电流接通公式](native-ray-recurrence.md)

对非负 $f$，定义原格有号组合

$$
 U_R=-b_R\sum_x f_R(x)\left[
 a_3\sum_{|A|=3}\kappa_{6,\beta}((\sigma_{x+v})_{v\in A},\mathbf X)
   +a_5\sum_{|A|=5}\kappa_{8,\beta}((\sigma_{x+v})_{v\in A},\mathbf X)
 \right].
$$

由于 $a_3<0<a_5$，两类贡献有同号。对非负非零的四枚分离体源，沿 (4) 中具有非零位置谱的温窗子列，单腿卷积的局部一致收敛给 $b_R\sum f_R\prod_i L_i(x)\asymp h_R$。于是

$$
   U_R\asymp h_R-\kappa_{4,\beta}(\Psi_R(f),X_1,X_2,X_3).           \tag{10}
$$

因为红外界给 $h_R\le C/R$，在这条子列上，$U_R$ 的正下极限与四个固定原磁源的负四阶累积量的正下极限等价。即使原四点趋零，三条真实磁腿仍可单独支付 $U_R/h_R$ 的正常数下界。式 (5) 估计的是整个星形矩经远源 Wick 减除后的有界热谱差，(8)–(10) 给的是未经能量截断的单副本全连通项。

## 四枚线性磁源的余项

对一条高斯切向，温窗内的 $R^2b_R O_\beta$ 由 (7) 完全落在极限单磁场线性张成中。它对远端正确减除的三磁态在任何固定有界连续能窗均趋零，因为高斯场的一阶与三阶混沌正交，时间平移与其连续谱滤波保留两者。三粒子对照则按 (5) 保有固定信号。这里未要求广义自由场的欧氏 Wick 立方在重合处有有限二阶矩。

以一个三邻居项和三个远源为例，将六个标签的真实矩按累积量展开，先减远源内部配对，再减同协方差的全 Wick 值。精确余项包括六阶累积量，以及一对近端内部配对乘剩余四阶累积量、一对近远配对乘剩余四阶累积量。前一种剩四个分离位置，后一种剩两个邻居与两个远源。五星另有八阶及两个四阶的乘积。单点方程定号的是这些项在 (4) 的加权和，含中心单自旋的减项也须保留。即便所有分离四点只知 $o(1)$，含分离四点的内部配对项在 $b_R/h_R$ 规范下还能被放大 $h_R^{-1}$。式 (8) 表明全连通项自身还含由三条普通磁腿支付的正份额。IIC 单腿替换没有在 $h_R$ 精度下消去这份预算。要从局部方程证出题面的严格非高斯性，仍需在原尺度 $b_R$ 上给 $U_R$ 一个正下极限，或从真实四个分离磁源的其他读数直接得到它。
