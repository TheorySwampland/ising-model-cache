# 临界前的封闭面与磁化率半质量半径

令 $\beta_c/2\le\beta<\beta_c$，取三维最近邻无限自由零场。下文常数对这段温度统一。记 $q(k)=G_\beta(ke_1)$，$\chi_r=\sum_{Q_r}G_\beta$，$J_r=\sum_{0\le k\le r}(1+k)q(k)$，$\chi=\chi_\infty$。这些是同一温度的实际原格量。记 $L(\beta)$ 为 Duminil-Copin–Panis 的锐长度（出口磁通小于 $1/2$ 的含原点集合所需的最小盒尺度，取原文的直径约定）。有
$$
 \chi_r(\beta)\ge c r^{3/2}\quad(1\le r\le L(\beta)),\qquad
                      \chi(\beta)\ge c L(\beta)^{3/2}.                \tag{1}
$$
另以真实磁二点的总质量定义长度
$$
              \ell=\chi/J_\infty,\qquad
              R_{1/2}=\inf\{r\ge1:\chi_r\ge\chi/2\}.
$$
采用 $1+r$ 处理格距一附近时，下列全部比较统一成立：
$$
 R_{1/2}\asymp\ell,\qquad
 D_r:=rJ_r/\chi_r\asymp 1+r/\ell\quad(r\ge1).
                                                                    \tag{2}
$$
存在定常 $s>1$ 使 $\chi_u/\chi_r\le C(u/r)^s$ 对 $1\le u\le r\le \ell$ 成立。在 $1\le r\le c\min(\ell,L(\beta))$，同温的原轴二点满足
$$
                         q(r)\asymp \chi_r/r^3\ge c' r^{-3/2}.       \tag{3}
$$
特别地 (3) 在 $r\le c L(\beta)^{3/4}$ 成立。保留温度自己的 $\ell$ 通常给更长的区间。这些近临界界不使用边际壳定理，也不预设关联长度或磁化率指数。

## 逆谱预算在各个温度统一

在该温度区间，轴谱 $H_\beta(t)=\widehat G_\beta(te_1)$ 为格 Laplacian 变量的正 Stieltjes 函数。角向夹逼为 $H_\beta(\|p\|_1)-C\le\widehat G_\beta(p)\le H_\beta(\|p\|_\infty)$ 于小动量，常数统一。格两色条件方差给 $\widehat G_\beta\ge c_0$；对于 $H_\beta(\|p\|_1)\le2C$ 的频段用这条正下盖，另一些频段吸收加性的 $C$。超出小动量区用统一红外上盖及条件方差。因此封闭面构造所需的逆谱比较与定倍界均在同温成立。[亚临界轴夹逼及 Stieltjes 表示](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-3/work/native-momentum-response.md) · [Aizenman–Duminil-Copin 推论 5.5](https://arxiv.org/html/1912.07973v4#S5.SS3)

这里还有 $H_\beta(1/r)\asymp\chi_r$，常数与温度无关。对固定非负光滑体窗的未归一磁化作方差，按格位移壳及 MMS 将其夹于 $c r^3\chi_r$ 与 $C r^3\chi_r$ 之间（定倍盒的磁化率至多相差常数）。另一方面 Fourier 窗在半径 $1/r$ 的小球上有正下盖，快速衰减和 $H_\beta(q/r)/H_\beta(1/r)\le C\max(1,q^{-2})$ 支付其余频率，给方差与 $r^3H_\beta(1/r)$ 可比。两个证明均可取同一个固定窗。MMS 的 $J_r\asymp\sum_{2^j\le r}2^{-j}\chi_{2^j}$ 同样有效。

有限图的逆协方差删面比较对所有铁磁耦合成立。于是[封闭格面估计 (6)–(7)](closed-surface-susceptibility.md)逐式应用于本温度。用位于封闭面两侧的固定正窗，把右侧距离取为充分大固定倍的 $r$。窗内有 $\asymp r^6$ 对站，MMS 给每对二点皆至少 $q(\lceil C_1r\rceil)$，推得同一温度、**全部半径**上的上盖
$$
                  q(r)\le C\chi_r^2/(r^4 J_r) .                     \tag{4}
$$
这里把 $r/C_1$ 的式子换回 $r$ 只用定倍半径比较。Duminil-Copin–Panis 的定理 1.3 明确适用于 $n\le L(\beta)$，在此区间给 $q(n)\ge c/(nJ_n)$，由 $\chi_{4n}\le CnJ_n$ 及定倍壳比较即得。两界在同温同半径相乘消去 $J_n$，得到 (1)。小固定半径由 $\chi_r\ge1$ 吸收。[锐长度定义 1.1 及折叠定理 1.3](https://arxiv.org/html/2404.05700v2#S1.SS1)

## 总质量怎样终止磁化率的增长

将 (4) 在 $Q_{2r}\setminus Q_r$ 求和，得到
$$
 \chi_{2r}/\chi_r\le1+C/D_r,\qquad
 D_{2r}\ge 2D_r/(1+C/D_r).                                          \tag{5}
$$
若 $D_r$ 超过一个固定大常数，第二式由此起在每个二倍步至少增长 $3/2$ 倍。第一式的对数上盖的总和遂至多 $C'/D_r$，故
$$
          1\le\chi/\chi_r\le \exp(C'/D_r)\qquad(D_r\ge C_0).        \tag{6}
$$
临界时总磁化率发散会彻底排除这个分支。[临界的分离面迭代](separator-scale-rigidity.md) 临界前的 (6) 则控制尚未落在盒内的真实二点质量。

因为 $\chi_r\le Cr J_\infty$，当 $r\le c_0\ell$ 有 $\chi_r\le\chi/2$，由 (6) 得 $D_r\le C$。另一方面 $J_\infty-J_r\le C\chi/r$，所以在 $r\ge C_1\ell$ 已有 $J_r\ge J_\infty/2$，以及 $D_r\ge r/(2\ell)$。取 $C_1$ 充分大，用 (6) 得
$$
                0\le1-\chi_r/\chi\le C\ell/r
                                 \qquad(r\ge C_1\ell).               \tag{7}
$$
故此段 $\chi_r\asymp\chi$ 及 $D_r\asymp r/\ell$。中间定比半径用固定倍比较，且 $\chi_r\le CrJ_r$ 给所有 $D_r$ 统一正下界，证明 (2)。在 $r\le\ell$ 的整段，用 $2^{-j}\chi_{2^j}$ 的前缀和与末项之比有界，逐步反向几何迭代即得开头的 $s>1$，常数只依 (2) 的公共上界。[二幂预算的证明](sharp-plane-scale-criterion.md)

选 $K$ 足够大且固定，当 $Kr\le\ell$ 有 $\chi_{Kr}\ge2\chi_r$。MMS 使壳差至多 $C_K r^3 q(\lfloor r\rfloor)$，故轴二点与 $\chi_r/r^3$ 可比；对较小半径统一正性来自 $\beta\ge\beta_c/2$。结合 (1) 得 (3)。最后 $\chi\asymp\chi_{C_1\ell}\le C\ell^2$ 由统一红外界，故 $\ell\ge c\sqrt{\chi}\ge c' L(\beta)^{3/4}$。

## 二点所抽到的端点

以 $\Pr(Z=x)=G_\beta(x)/\chi$ 抽一个根在原点的真实有源电流端点（等价地，以二点权抽位置）。上式给
$$
 \Pr(|Z|_\infty\le r)\le C(r/\ell)^s\quad(1\le r\le\ell),\qquad
 \Pr(|Z|_\infty>r)\le C\ell/r\quad(r\ge\ell).
$$
于是每个 $0<p<1$ 的矩关联长度 $(E|Z|_\infty^p)^{1/p}\asymp_p\ell$ 于 $\beta\uparrow\beta_c$；中位数给下界，尾积分给上界。每个 $0<a<s$ 的负矩也满足 $(E(1+|Z|_\infty)^{-a})^{-1/a}\asymp_a\ell$，由小球概率积分及盒内有固定正质量得到。两侧临界指数是否存在，及 $\ell$ 与锐长度是否以固定倍可比，仍未由这些估计决定。
