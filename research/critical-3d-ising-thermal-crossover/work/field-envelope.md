# 盒磁化偏离的四次代价

设临界轴二点有双侧界 $G_c(ne_1)\asymp n^{-3/2}(1+\log n)^a$，$a\ge0$。写 $L_x=1+\log(1/x)$、$t=\beta_c-\beta$、$S_K=\sum_{[1,K]^3}\sigma_x$。以 $s>0$ 表示每站磁化的偏离，取
$$
 k_s=s^{-4/3}L_s^{2a/3},\qquad J(s)=k_s^{-3}=s^4L_s^{-2a}.
$$
对充分小的 $s$，在精确临界零场原律，以及满足 $t\le c s^2 L_s^{-2a}$ 的高温零场原律中，所有 $K\ge C k_s$ 同时满足
$$
 \mathbb P_\beta(S_K\ge K^3s)\ \ge\ \exp[-C K^3 J(s)].                 \tag{1}
$$
若临界等温线满足 $m_c(h)\le C h^{1/3}L_h^{2a/3}$，则对所有 $\beta\le\beta_c$ 和 $K\ge1$，还有
$$
 \mathbb P_\beta(S_K\ge K^3s)\ \le\ \exp[-c K^3 J(s)].                 \tag{2}
$$
反过来，若对每个充分小的 $s$，(2) 在 $\beta_c$ 对某个趋于无穷的盒长序列成立，常数 $c$ 对 $s$ 一致，即已推出上述临界等温线上界。若仅沿 $s_j\downarrow0$ 有这种盒长序列，则已有四个固定分离窗在某个精确临界尺度子列上保有正的归一四点亏损。

## 同温分块与场上界

取小常数 $d>0$、$k=\lfloor d k_s\rfloor$，将大盒每一边划分为长在 $[k,2k]$ 中的整段。临界时每个小长方体 $A$ 的方差满足 $V_A/|A|^2\ge c k^{-3/2}(1+\log k)^a$。这由 MMS 和轴下盖得出，盒内每对自旋的二点均有同阶下盖。在高温侧，$A$ 含边长 $k$ 的自由立方体。恢复盒外的键及观测站点只会增加零场总方差。[有限盒的热比较](thermal-box.md)给该自由盒方差以 $c k^3 u_k$ 下界，只需 $t u_{k_s}\le c_0$，其中 $u_k=\sum_{Q_k}G_c(0,x)$。这里 $u_{k_s}\asymp s^{-2}L_s^{2a}$，而 $k_s^{-3/2}(1+\log k_s)^a\asymp s^2$。先固定小 $d$，再选择温差常数，即有 $V_A\ge4 s^2|A|^2$。

Lebowitz 给 $\langle S_A^4\rangle\le3 V_A^2$。对 $S_A^2$ 作 Paley–Zygmund，再用自旋翻转对称，便有 $\mathbb P_\beta(S_A\ge s|A|)\ge3/32$。这些事件均随自旋增加，FKG 使它们同时成立的概率至少为单盒下界的乘积。因盒数至多 $C(K/k_s)^3$，得到 (1)，边缘格点也全在上述分割内。

在零场边缘分布中，给盒内施场 $h>0$。由增场单调性，把盒外也升到同样场只会增加各站磁化。因此
$$
 \log\mathbb E_\beta e^{hS_K}\le K^3\int_0^h m_c(y)\,dy
                  \le C K^3 h^{4/3}L_h^{2a/3}
$$
在已述等温线上界下成立。在指数 Markov 不等式取 $h=d' s^3L_s^{-2a}$，令固定 $d'>0$ 充分小，第二项至多为 $K^3hs/2$，即得 (2)。

## 从大盒概率恢复临界场

固定 $s$，取唯一正场 $h$ 使 $m_c(h)=2s$。写 $P_K(y)=K^{-3}\log\mathbb E_c e^{y S_K}$。有限程 DLR 估计给 $P_K(y)\to p_c(y)-p_c(0)$，因为删去穿过盒边界的键对两种场的对数配分函数各至多花费 $O(K^2)$，一致于外部自旋。极限在 $h>0$ 可微，导数为 $2s$。在以 $e^{hS_K}$ 倾斜的零场边缘分布下，$S_K/K^3$ 依概率趋于 $2s$。具体地，用 $P_K(h+v)-P_K(h)$ 及 $P_K(h-v)-P_K(h)$ 的指数 Markov 界，再固定充分小的 $0<v<h$ 即可。

于是 $s\le S_K/K^3\le3s$ 在倾斜律中概率趋一。用 $P_K(h)\ge0$ 撤回倾斜，有
$$
 \limsup_{K\to\infty}-K^{-3}\log\mathbb P_c(S_K\ge K^3s)\le 3hs .
$$
若 (2) 沿所给盒长成立，就有 $h\ge c' s^3L_s^{-2a}$。在场 $h_s=c's^3L_s^{-2a}$ 上，得到 $m_c(h_s)\le2s\asymp h_s^{1/3}L_{h_s}^{2a/3}$。$s$ 跑遍一段区间时这涵盖全部小场；仅有一列时，调用[盒方差场到分离四点的推导 (6)](temperature-budget.md)，得到所称的精确临界四窗。

## 极限盒磁化的涨落尾与虚零点

令 $V_K=\langle S_K^2\rangle_c\asymp K^{9/2}(1+\log K)^a$。取 $S_K/\sqrt{V_K}$ 的任意临界弱子列极限 $Y$。GHS 高斯上盖给固定指数矩的一致可积性，故此归一化下 $\mathbb E Y^2=1$。固定充分大的 $u$，代入 $s=u\sqrt{V_K}/K^3$，则 $K^3 J(s)\asymp u^4$，比较常数对 $u$ 一致，所需的 $K$ 下限可以依赖 $u$。在 (1) 的闭尾事件上取上极限，在 (2) 使用 $u/2$ 的开尾事件取下极限，便得
$$
 e^{-C u^4}\le\mathbb P(Y\ge u)
        \quad\text{及在等温线上盖下}\quad
 \mathbb P(Y\ge u)\le e^{-c u^4}.                                      \tag{3}
$$
从而在 (2) 的条件下，对所有大 $v$ 有 $\log\mathbb E e^{vY}\asymp v^{4/3}$。下界在 (3) 取 $u=d''v^{1/3}$，上界将尾积分按 $vu-cu^4$ 的最大值估计。

这个增长阶还给每个极限律的一系列低密度虚零点。有限体积多元 Lee–Yang 性、耗尽与指数矩界使 $F(z)=\mathbb E e^{zY}$ 是偶整函数，零点仅在虚轴。由 $|F(z)|\le F(|z|)$ 和 (3)，其阶为 $4/3$。用 Hadamard 分解并成对合并 $\pm i y_j$，偶性和 $F(0)=1$ 固定剩余指数因子，故
$$
 \log F(v)=\sum_j\log(1+v^2/y_j^2).
$$
若 $N(R)=\#\{j:0<y_j\le R\}$ 含重数，则 $N(R)\le\log F(R)/\log2\le CR^{4/3}$。反过来，$y_j>MR$ 对 $\log F(R)$ 的贡献至多 $C M^{-2/3}R^{4/3}$，由 $\log(1+x)\le x$ 和分部求和得出。$y_j<\eta R$ 的贡献至多 $C\eta^{4/3}(1+|\log\eta|)R^{4/3}$，用 $N(y)\le C y^{4/3}$ 分部求和即可，此界由原点附近无零延及整个正半轴。固定大 $M$、小 $\eta$，两项合计小于 $\log F(R)/2$，而中段每个零点至多贡献 $\log(1+\eta^{-2})$。因此每个充分大的 $R$ 均有 $N(MR)-N(\eta R-)\asymp R^{4/3}$。这里的零点属于方差归一化的临界盒极限，(1) 的概率则直接在原温度的无限格态中测量。热侧首次转折的常数振幅子列仍待证明。

## 高温原模型的高斯偏离区间

在原最近邻高温态上，取 $K\ge C_0r$、$N=K^3$、$V=\langle S_K^2\rangle_\beta$，令 $X=S_K/\sqrt V$ 和
$$
 \eta=\frac{D}{K^3\chi^2}=g(r/K)^3 .
$$
此处无需等温线上盖。对 $u\ge1$、$\eta u^2\le c_0$，温度与 $K$ 一致地有
$$
 0\le-\log\mathbb P_\beta(X\ge u)-\tfrac12u^2
       \le C(u+\eta u^4).                                               \tag{4}
$$
尤其若 $g\to0$，取 $K=\lceil C_0r\rceil$，在整个 $1\ll u\ll g^{-1/2}$ 区间上对数尾皆为 $-(1+o(1))u^2/2$。这里测量的是零场原自旋的涨落。若 $K/r\to\infty$，对每站偏离 $s$，只需 $K^3s^2/\chi\to\infty$ 和 $D s^2/\chi^3\to0$ 即得对数尾 $-(1+o(1))K^3 s^2/(2\chi)$。

确实按 $G_\beta(x)/\chi$ 取位移 $Z$，两个盒的交叠格点数给 $V/(N\chi)=\mathbb E\prod_i(1-|Z_i|/K)_+\ge1-Cr/K$，用了[磁位移的一阶矩](second-moment-window.md)。因此 $V\asymp N\chi$。Lebowitz 的四点符号给 $0\le-\kappa_4(S_K)\le ND$，故 $B=-\kappa_4(X)\le C\eta$。令 $P(\lambda)=\log\mathbb E_\beta e^{\lambda X}$。盒内施场的 Lee–Yang 公式在正实轴上给
$$
 \lambda-B\lambda^3/6\le P'(\lambda)\le\lambda,\qquad
 0\le P''(\lambda)\le1 .
$$
第一对界逐频率用 $1-x\le(1+x)^{-1}\le1$，其中 $x=\lambda^2/y_j^2$；第二对界用方差非负与 GHS。可在任意更大的有限宿主先证再耗尽。由 $P(\lambda)\le\lambda^2/2$ 得到 (4) 的左侧。

令 $w=u+4$、$\lambda=w+Bw^3$。取 $c_0$ 使 $Bw^2\le1/8$，上式给 $w\le P'(\lambda)\le\lambda$。在 $e^{\lambda X}$ 倾斜律中，离均值至多 $2$ 的概率至少为 $3/4$，这一事件包含在 $[u,\lambda+2]$ 中。撤回倾斜并用 $P(\lambda)\ge\lambda^2/2-B\lambda^4/24$，得到
$$
 \log\mathbb P_\beta(X\ge u)
 \ge\log(3/4)-\lambda^2/2-2\lambda-B\lambda^4/24
 \ge-u^2/2-C(u+B u^4).
$$
这证明了 (4)。最后取 $u=Ns/\sqrt V$，在 $K/r\to\infty$ 时 $V/(N\chi)\to1$，即得每站偏离的结论。

在较短的 $1\ll u\ll\eta^{-1/4}$ 区间，还能保留高斯尾的前因子。若 $\Phi$ 为标准高斯分布函数，则
$$
             \mathbb P_\beta(X\ge u)=(1+o(1))[1-\Phi(u)].                \tag{5}
$$
另外，在 $\eta\to0$、$|\lambda|\sqrt\eta\to0$ 时，盒内施加真实场 $\lambda/\sqrt V$ 后，$X-P'(\lambda)$ 的全部矩趋于标准高斯矩。对此只需实轴估计 $0\le 1-P''(y)\le B y^2/2$，它来自逐零点的 $1-(1-x)/(1+x)^2\le3x$。在 $[\lambda,\lambda+v]$ 把二阶导数积分两次，任意固定实 $v$ 的中心化对数矩母函数便趋于 $v^2/2$。

为证 (5)，局部场边缘分布的零点写成 $\pm i y_j$。每个 $y_j\ge(12/B)^{1/4}$，因 $\sum_jy_j^{-4}=B/12$。在 $|z|\le c B^{-1/4}$ 取对数的原点分支，逐项对 $\log(1+z^2/y_j^2)$ 求导给 $|P''(z)-1|\le C B|z|^2$，常数 $c$ 可固定。取 $\lambda=u$、$T=cB^{-1/4}/2$，对所有 $|t|\le T$，沿 $\lambda+it$ 的直线积分给倾斜中心变量的对数特征函数
$$
 P(\lambda+it)-P(\lambda)-itP'(\lambda)
       =-t^2/2+O\big(Bt^2(\lambda^2+t^2)\big).
$$
在此区间误差均至多 $t^2/4$ 于充分小的 $B$。Esseen 平滑不等式将倾斜中心变量到标准高斯的 Kolmogorov 距离控制在
$$
 C/T + C B\int_0^T t(\lambda^2+t^2)e^{-t^2/4}\,dt
      =O(B^{1/4}).
$$
由 $|P'(u)-u|\le Bu^3/6$，在同一倾斜律下 $W=X-u$ 至标准高斯的分布距离为 $O(B^{1/4}+Bu^3)=o(1/u)$。函数 $e^{-uw}1_{w\ge0}$ 的总变差为二，故其期望与高斯期望相差 $o(1/u)$，而高斯期望等价于 $1/(u\sqrt{2\pi})$。最后 $P(u)-u^2=-u^2/2+O(Bu^4)=-u^2/2+o(1)$，撤回倾斜即得 (5)。
