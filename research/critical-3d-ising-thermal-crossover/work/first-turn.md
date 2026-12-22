# 用磁化率的固定比例损失定位首次转折

在三维最近邻 Ising 高温无限态中，沿用[题面](../input/problem.md)的无量纲场和符号。记 $B=1+\sum_xG_\beta(x)^2$、$h_b=\sqrt{6\chi/D}$。在 $p_*=3/2$、$q_c(n)\asymp n^{-3/2}(\log n)^a$、$a\ge0$ 的分支，对每个充分近临界的温度有
$$
 \frac{H_1}{h_0}\le C(\log r)^{5a+3/2}(1+\log\log r)^{3/2}.                 \tag{1}
$$
此前同条件的上界为 $C(\log r)^{18a+3}$。下述证明用整段场强共同承担的磁化率损失，可以绕过起始差分 $D_f(h_0)$ 随 $A$ 变小的损失。[原首次下降估计 (2)–(6)](https://github.com/TheorySwampland/research-atlas-cache/blob/9afd293ac2dfe6829ce45114c19ac8ed98e45f70/problem/0013-three-dimensional-ising-limit/attempt/20261205-thermal-variance-window/response-crossover.md)

## 首次下降前积累了多少差分

原稿由 Aizenman–Fernández 得 $f(h)\le C_0 B h^{-2/3}$ 于 $0<h\le1$；由 $m(h)\le1$，增大常数后此界也适用于 $h\ge1$。令 $U=(4 C_0B/\chi)^{3/2}$，故 $f(U)\le\chi/4$。原 Lee–Yang 公式给 $f(h)/\chi=E_\mu[(1+h^2/\alpha^2)^{-1}]$ 与 $E_\mu\alpha^{-2}=D/(6\chi)$，Jensen 给 $f(h_b)\ge\chi/2$。这些式子也可先在有限盒证明再耗尽。特别地 $U>h_b$。[磁化微分不等式 §2.1](https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf#page=8)

令 $N=\lceil\log_2(U/h_b)\rceil$。从 $h_b$ 到 $2^Nh_b$ 望远镜求和，得到某个 $j<N$ 满足 $D_f(2^jh_b)\ge\chi/(4N)$。若 $H_1$ 晚于此格点，则后继各二幂步在首次下降前都保有这个下界。另一方面 $D_f(v)\le f(v)\le C_0 Bv^{-2/3}$。取 $v$ 为首个严格超过 $U(2N)^{3/2}$ 的网格点，假如 $H_1>v$ 就产生矛盾。较早的首次下降已自动满足同一上界。于是
$$
 H_1\le C U[1+\log(U/h_b)]^{3/2}.                                    \tag{2}
$$
对 $1<q<4$，$H_q=\inf\{h:Q(h)\le q\}$ 还满足 $H_q\le C_q U$。确实，若到 $v=2^Nh_b$ 尚未跨阈值，之前的差分反向按比 $1/q$ 递减，故 $\chi/4\le \sum_{j<N}D_f(2^jh_b)\le D_f(v)/(q-1)$。再过只依赖 $q$ 的有限步仍不跨阈值，差分就会超过 $\chi$。两项论证都只在首次跨阈值以前比较相邻差分。

## 匹配到原模型的长度

写 $l=\log r$。原稿给 $B\lesssim l^{2a+1}$、$u_r\asymp r^{3/2}l^a$、$A\le C$。实际振幅满足
$$
 \frac{U}{h_0}\asymp \frac{B^{3/2}r^{3/2}}{z^2u_r}
 \lesssim l^{2a+3/2}z^{-2}.
$$
对这里的两侧可比假设，可以改进 $z$ 的下界。取最小 $s$ 使 $u_s\ge\chi$，则 $u_s\asymp\chi$。若 $m\ge s$ 且 $m\le L_{1/4}(\beta)$，原稿的反射估计 (7) 给
$$
 1\le C q_\beta(\lfloor m/4\rfloor)
       \big[\chi + m\sum_{k\le m}(k+2)q_\beta(k)\big]
   \le C\frac{\chi}{m^3}\big[\chi + C m\chi/s\big].
$$
末步中，第一个因子用 MMS 和球和。和式在 $k\le s$ 用临界上盖求和，在 $k>s$ 用 MMS 壳和 $\sum(k+2)^2q_\beta(k)\lesssim\chi$。于是 $r\lesssim L_{1/4}+1\lesssim s(1+u_s/s^{3/2})\lesssim s(1+\log s)^a$，第一步由锐长度的指数衰减。此推导仅使用对数幂的上下盖，无须另设慢变振幅。若 $s\ge r$ 则 $z\gtrsim1$；若 $s<r$，有 $\log s\asymp l$、$s/r\gtrsim l^{-a}$，故 $z\gtrsim l^{-3a/2}$。结合 $h_b/h_0=\sqrt{6/A}\gtrsim1$，将这些界代入 (2) 得 (1)。同一个 $z$ 的估计还将原四点反泡界 $A\gtrsim z^4/l$ 改写为 $A\gtrsim l^{-6a-1}$。[锐长度反射估计 (7)](https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-yang-mills-transfer/work/boundary-marginal.md) · [原四点界 (8a)](https://github.com/TheorySwampland/research-atlas-cache/blob/9afd293ac2dfe6829ce45114c19ac8ed98e45f70/problem/0013-three-dimensional-ising-limit/attempt/20261205-thermal-variance-window/cubic-response.md)

## 六阶响应限制下降延迟

所有近临界高温态还满足一个保留四、六阶响应的估计。记 $D_6=m^{(5)}(0)$，$M=3\chi D_6/(10D^2)\ge1$，$s=h_b/\sqrt M$。则
$$
 c s\le H_1\le C s\exp(C M).                                           \tag{3}
$$
在原稿的零点测度中 $t=h^2/\alpha^2$，线性权为 $\mu$，再以 $t$ 加权得 $\nu$。在 $h=s$ 恰有 $E_\mu t=1/M$、$E_\nu t=1$。在 $\nu(t\le2)\ge1/2$ 上对 $3/[(1+t)(1+4t)]$ 取下界，得 $D_f(s)/\chi\ge c/M$。首次下降前的望远镜预算至多容纳 $C M$ 次这样的差分。另一方面由原零点公式 $4-Q(h)\le60E_\nu t=60(h/s)^2$ 得到下界。上述期望可在固定温度的有限盒用盒中矩定义，再取其极限。[三场强的零点公式 (6)](https://github.com/TheorySwampland/research-atlas-cache/blob/9afd293ac2dfe6829ce45114c19ac8ed98e45f70/problem/0013-three-dimensional-ising-limit/attempt/20261205-thermal-variance-window/cubic-response.md)

具体地，若沿一列 $g\ge c>0$，原六点积分上界使 $M$ 有界，故 $H_1\asymp h_b\asymp 1/\sqrt{r^3\chi}$。这时 $H_1/h_0\asymp1/z$，该列的剩余问题全部归到热磁化率与临界窗磁化率之比。在一般平方边际分支，(1)–(3) 仍允许该比值或首次转折的场强比发生慢变。几何振幅与真实外场重加权可分别用[根簇估计](cluster-mass.md)检验。
