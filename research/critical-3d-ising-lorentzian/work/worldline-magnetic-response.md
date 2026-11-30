# 单格磁探针在零频率的真实响应

令 $\mu_Z$ 为原临界无限自由态中 $Z_0\Omega$ 的正能量谱，变量为真实格点能量 $H$，故 $G(ne_3)=\int e^{-nH}d\mu_Z(H)$。置 $J(r)=[\log(2+r)]^{1/3}/[\log\log(10+r)]^{2/3}$。由[临界二点上界](stretched-infrared-bound.md#边界指数的对数因子)，对 $0<E<1/2$，
$$
        \mu_Z([0,E])\le C E e^{-cJ(1/E)},\qquad
        \int_0^1\frac{(1+|\log H|)^k}{H}\,d\mu_Z(H)<\infty
                                     \quad(k\ge0).                 \tag{1}
$$
前式将原热核取到 $n=\lfloor1/E\rfloor$。后式按二幂能段求和即可。原世界线上的静态线性磁响应因而有实际有限的热力学极限；若仅在实时间长窗平均一枚格点磁探针，方差尺度下的低能向量却趋于零。

## 一个真实洛伦兹探针的低能成本

对任一固定实光滑紧时间形状 $f$、任一有限横向权 $a(x)$，在 $T\ge2$ 记
$$
        V_T=T^{-1/2}\int dt\,f(t/T)
                        \sum_x a(x)Z_x(t)\Omega .
$$
由谱定理和横向平移不变性，
$$
       \|V_T\|^2\le \|a\|_{\ell^1}^2\,
                         T\int|\widehat f(TH)|^2 d\mu_Z(H)
                    \le C_f\|a\|_{\ell^1}^2 e^{-c'J(T)} .          \tag{2}
$$
对 $H\le T^{-1}$ 用 (1)。在 $T^{-1}<H\le T^{-1/2}$ 的二幂段，$J(1/H)\ge c_1 J(T)$，乘上 Fourier 快降后可对段数几何求和；$H>T^{-1/2}$ 直接用快降和总谱质量一。若横向权按 $\ell^2$ 归一，且只占 $o(e^{c'J(T)})$ 个格点，则这整份原实时间向量也趋零。这给以微观局部源制备有限宏观频率磁态的横向支撑一项定量费用。

对两枚真实格点 $x,y$，以 $\mu_{xy}$ 表交叉谱。谱 Cauchy–Schwarz 和平移使其在每段的总变差受 $\mu_Z$ 上盖。因此原单自旋迟滞部在零频率有 Abel 极限
$$
 \lim_{\epsilon\downarrow0}\int_0^\infty e^{-\epsilon t}
                  i\,\omega([Z_x(t),Z_y])\,dt
                    =2\int_{(0,\infty)}\frac{d\mu_{xy}(H)}H .      \tag{3}
$$
实交叉谱给左式为 $2\int H/(H^2+\epsilon^2)\,d\mu_{xy}(H)$，(1) 支付收敛。$x=y$ 时右式严格正。该静态响应允许 Gaussian 一磁谱，本身不能作非高斯见证。

## 相同物理格柱的欧氏时间平均

现在在欧氏 Ising 自旋配置中取
$$
  B_{x,T}(s)=T^{-1/2}\sum_{n=1}^{\lfloor Ts\rfloor}\sigma_{(x,n)}
$$
并作分段线性插值。对固定有限个横向格点，这些过程在每个有界时间区间上联合趋于 Brownian 运动，协方差为
$$
   E[B_x(s)B_y(t)]=(s\wedge t)\,K(x-y),\qquad
   K(z)=\sum_{n\in\mathbb Z}G((z,n)).
$$
$K(0)\ge1$。这个结论同时允许若干簇的起点随 $T$ 平移、各簇内部的格距固定而簇间距离趋于无穷。不同簇的极限独立，因为 $G((z,n))\le q(\max\{|n|,|z|_\infty\})$，且 $\sum_n q(n)$ 有限。所取格柱若均在 $|x|\le C T$，这些 Brownian 运动还同**该批尺度原本的方差归一体磁化切向**独立。

给出一个直接证明，以便区分两种时间读数。任两有界实函数 $F_1,F_2$ 的逐自旋 Lipschitz 常数为 $a_i,b_i$ 时，
$$
        |\operatorname{Cov}(F_1,F_2)|
                  \le\sum_{ij}a_i b_jG(i-j).
$$
取 $S=\sum_i a_i\sigma_i$、$S'=\sum_i b_i\sigma_i$。$S\pm F_1$ 与 $S'\pm F_2$ 均递增，将 FKG 协方差分别用在两组同号和两组异号上，再相加即可；复特征函数可分别估计实、虚部。沿时间按固定格长 $l$ 分块。将各块换成独立副本时，归一特征函数误差按块对累加，至多为 $C\sum_{d\ge1}\min(1,d/l)q(d)+O_l(1/T)$。这覆盖有限线性组合的各符号和各时间段。独立块在 $T\to\infty$ 时有 Gaussian 极限，因为每块有确定上界 $C l/\sqrt T$，其总方差由原两点的和计算。随后 $l\to\infty$，误差趋零并得到所列协方差。任意一段长 $k$ 的和由 Wick 的原四矩上界给四阶矩至多 $C k^2$，在插值后的短时间段也给通常的紧性。

最后体磁化和格柱过程的特征函数误差至多
$$
 C T^{-1/2}b_T\!\sum_{n\le C T}\sum_{z\in Q_{C'T}}
            G((x,n)-z)
       \le C T^{1/2}b_T\chi_{C''T}
       \le C\,\sqrt{\chi_T/T^2}\longrightarrow0 .
$$
使用 $b_T^2 T^3\chi_T\asymp1$、临界固定倍率易感率比较及 (2) 所引的原全格上界。实际空间和、各时间的有限维特征函数和紧性同时给出所述独立性。式 (2) 读原实时间幺正演化，最后一节则读 Gibbs 配置中的欧氏时间和；它们由同一磁谱导出不同的长时结论。
