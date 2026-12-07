# 从多项式阈值到最大可达磁化的原格尾界

取原三维临界零场自由态，固定非零、非负、紧支光滑窗 $f$。记 $Y_R=X_{1/R}(f)$、$U_R=b_R\sum_x f(x/R)$，并记 $D_R(T)=-\log\Pr(Y_R>T)$。$U_R$ 是真实可达的最大值。下面保留 [Coulomb 振幅损失](bubble-coulomb-loss.md) 所采用的仓内原四点反泡图下界与格点 Yukawa 展开的研究地位。设 $0<\eta<1/2$ 可取到使
$$
 H_R/H_r\le C(R/r)^{2-\eta} c_r^{-\eta},\qquad H_R\le C R^{2-\eta},
 \quad c_r=H_r^2/(\omega r^3 B_r)
 \tag{1}
$$
对 $R\ge r\ge r_0$ 成立。其中 $H_r,B_r$ 是同一球内 $G,G^2$ 的和。若需减小原式的 $\eta$，与滑动红外的 $C(R/r)^2$ 取几何平均即可。令
$$
 \beta=3-\frac{6}{3-2\eta},\qquad
 \gamma=\frac{\beta}{2(1+\beta)},\qquad d=1+(1+\beta)\eta .
$$
这里 $0<\beta<1$、$\gamma<1/4$。对所有充分大的实半径 $R$ 及 **每个** $1\le T<U_R$，有
$$
 D_R(T)\le C_f\min\{R^3,\ T^6,\ (T^2R^{\beta\eta})^{3/d}\}.           \tag{2}
$$
特别地，对任意 $\gamma'>\gamma$，在 $R^{\gamma'}\le T<U_R$ 有统一幂界 $D_R(T)\le C_f T^{(6+3\beta\eta/\gamma')/d}$，指数严格小于六。阈值可贴近饱和值，毋须 $T=o(\sqrt R)$；达到饱和值时严格上尾自然为空。这是有限原格点的概率下界。

## 改进参与比的绝对下界

写 $g(k)=G(ke_1)$。Duminil-Copin–Panis 定理 1.3 在临界参数与 $d=3$ 给
$$
 g(n)\ge \frac{c}{\chi_{4n}+n\sum_{k\le 2n} k g(k)} .              \tag{3}
$$
这里 $\chi$ 是格立方磁化率，固定倍数的球与立方用 MMS 和固定倍率倍增比较。由 MMS 有 $g(k)\le C H_k/k^3$ 及 $H_r\ge c r^3 g(\lceil Cr\rceil)$，取固定足够大的 $C$。由 (1) 也有 $g(k)\le C k^{-1-\eta}$。对 $n\asymp r$ 且 $k\le 2n$ 用 $H_k\le C H_r$；把 $k g(k)$ 以 $C\min(k^{-\eta},H_r k^{-2})$ 控制，在 $v=H_r^{1/(2-\eta)}$ 两侧求和，得 $\sum k g(k)\le C H_r^{(1-\eta)/(2-\eta)}$。又 $\chi_{4n}\le C H_r\le Cr H_r^{(1-\eta)/(2-\eta)}$。从 (3) 在 $n=\lceil Cr\rceil$ 的下界得到
$$
 H_r\ge c r^{2(2-\eta)/(3-2\eta)} .
$$
此处使用定理的无指数假设版，而非将已存在的临界指数代入。[原论文定理 1.3，式 (1.12)](https://www.unige.ch/~duminil/publi/2024_lower_bound_Ising.pdf)

同一 MMS 上盖给 $G(z)\le C(1+|z|)^{-1-\eta}$。在半径 $v$ 以下对平方求和，在其外只去掉一个 $G$ 因子，得 $B_r\le C(v^{1-2\eta}+H_r v^{-1-\eta})\le C H_r^{(1-2\eta)/(2-\eta)}$。即使 $v>r$，第一项仍是内球的上界。于是
$$
                  c_r\ge c r^{-3} H_r^{3/(2-\eta)}\ge c r^{-\beta}.  \tag{4}
$$

## 优化对齐的原格磁窗

在 $f$ 的正平台内对齐 $\asymp L^3$ 个边长 $\asymp R/L$ 的小窗。它们均超过自身标准差一个小比例并令余源非负，FKG 和共同四阶界支付 $e^{-C_f L^3}$。精确的[原格下界 (2)](magnetic-tail-scale.md)给出阈值 $c_f L^{3/2}\sqrt{H_{R/L}/H_R}$。对所有 $2\le L\le R/r_0$ 的二幂（必要时增大固定 $r_0$），(1)、(4) 将这一阈值从下控制为
$$
 c_f L^{1/2}\max\{1, L^{\eta/2}(R/L)^{-\beta\eta/2}\}.
$$
第一项由滑动红外界得到。针对第二项取第一个 $L\ge A_f(T^2R^{\beta\eta})^{1/d}$ 的二幂，常数 $A_f$ 保证阈值严格高于 $T$。若它落在许可区间内便得 (2) 的第三项。超过区间则 $(T^2R^{\beta\eta})^{3/d}\ge c_f R^3$。此时把窗支撑内至多 $O_f(R^3)$ 枚自旋全部取正，概率至少 $2^{-O_f(R^3)}$，因为单点正号概率为一半且原律为 FKG。这个事件直接覆盖每个 $T<U_R$。同理针对第一项取 $L\ge A_f T^2$ 的最小二幂，支付 $C_f T^6$ 或直接使用全正事件。这一选择不对独立自旋作近似。

由 (2)，$D_R(T)/T^6\le C_f (R^\gamma/T)^{6(d-1)/d}$。因此在上述研究输入下，[移动六次尾部选择定理](magnetic-crossover.md)的概率条件可以只写作：存在 $R_i,T_i\to\infty$、$T_i<U_{R_i}$ 及 $c>0$ 使 $D_{R_i}(T_i)\ge cT_i^6$。式 (2) 自动将它送入 $T_i=O(R_i^\gamma)$、$T_i^2=o(R_i)$ 的原选择范围。是否在这个剩余的低阈值区间发生记录仍未知。
