# 任意两实尺度间有效磁耦合的首个非高斯修正

取原临界自由态、共同的题面归一 $b_r,b_R$ 和同心正高斯窗 $f(x)=e^{-|x|^2/2}$。令 $U=X_{1/r}(f)$、$V=X_{1/R}(f)$，$1\le r\le R$。写 $B=-\kappa_4$、$c=E UV>0$，并记
$$
 A=B(U^3,V)/c,\qquad E=B(U^2,V^2)/c,\qquad B_1=B(U,V^3)/c .
$$
重复幂表示标号槽。$d_i=-\kappa_4(X_{1/i}(\psi))$ 使用原单位方差参考窗，$d=\max(d_r,d_R)$。在原格给两枚辅助 Ising 自旋分别接上磁源 $hU,kV$，$h,k>0$ 固定。求和原格自旋后两枚辅助自旋间的精确耦合及合并正源的压力相互作用为
$$
 K=\tfrac12[P(hU+kV)-P(hU-kV)],\quad
 J=P(hU+kV)-P(hU)-P(kV),\qquad P(Y)=\log E e^Y .
$$
故 $K=\operatorname{artanh}\langle s_1s_2\rangle$ 只需一个二值相关读数。

对所有充分晚的实半径一致，当 $d\to0$ 时，
$$
 \begin{split}
 K/(hk c)&=1-(h^2A+k^2B_1)/6+O_{h,k}((A+B_1)d^{1/4}),\\
 J/(hk c)&=1-(h^2A+k^2B_1)/6-hkE/4
                         +O_{h,k}((A+B_1)d^{1/4}).                    \tag{1}
 \end{split}
$$
$c\asymp (r/R)^{3/2}\sqrt{\chi_R/\chi_r}$ 可以比 $d$ 的任何幂都小。这里的余项相对于首个非高斯修正仍小。无须先取 $d\to0$，两个相对损失也都满足
$$
 c_{h,k}(d_r+d_R)\le 1-K/(hk c),\ 1-J/(hk c)
            \le C_{h,k}(\sqrt{d_r}+d_R).                              \tag{2}
$$
因此一列任意相隔的晚半径对中，$K/(hk c)\to1$ 当且仅当两个端点序列的所有场聚点均为高斯。首阶线性响应 $c$ 在同一对格窗及原零场测量。已有[许多尺度同时加源](dense-scale-sign.md)控制辅助符号的长程传播率，本稿识别两源完整压力在高斯值以下的相对首项。

## 两个方向的带标记四阶

令 $N_i=i^3 b_i\asymp\sqrt{i^3/\chi_i}$。原二点行和给 $c\asymp N_r/N_R$；下界保留两窗的内盒，上盖用固定平移盒的行和及高斯尾。所有尺度有
$$
       c_0d_r\le A\le C\sqrt{d_r},\qquad B_1\asymp d_R,\qquad
                      0\le E\le\sqrt{A B_1}.                         \tag{3}
$$
最后一步对 $B(\cdot,\cdot,U,V)$ 用半正定性，它来自 Ding–Song–Sun 的任意外场协方差上盖在零场的二阶导数。四槽 Hölder 和正窗的平移覆盖还给 $B(U^4)\asymp d_r,\ B(V^4)\asymp d_R$。[原格四槽比较](scale-averaged-fourth-response.md)

为证 $A$ 的下界，以 $L=b_r\sum_{x\in Q_r}\sigma_x$ 为内窗，$L$ 的权逐点由常数倍 $U$ 支配，且 $B(L^4)\gtrsim d_r$。内窗支撑上 $GL\le C/N_r$，大源 $GV$ 的下确界及上确界均与 $1/N_R$ 同阶。相邻单元的[一枚局部时钟换出一条实际磁腿，式 (1)](../../critical-3d-ising-lorentzian/work/one-clock-four-leg-relay.md)给 $B(L^3,V)\ge c_0 (N_r/N_R) B(L^4)$；这里沿用该研究输入的证明地位。对 $B_1$，任意 $|x|\le Cr$ 有 $N_R B(\sigma_x,V^3)\gtrsim d_R$，全部 $x$ 都有上盖 $N_R B(\sigma_x,V^3)\lesssim d_R$。下盖在大参考窗四次和中固定第一点再共同平移至 $x$，用其余三个高斯权在固定宏观盒有正下界。上盖在 $x+Q_{\lfloor R\rfloor}$ 内平均所有真实平移的四槽量，用加宽高斯统一盖住三枚平移窗，然后对第一槽的平移参考窗和后三槽用四槽 Hölder。故上盖亦对支撑外部的 $x$ 一致。乘小窗的各磁权并求和即证所需比较。[格点标记的平移估计](site-saturation.md)

在有限自由图上定义 $m_V(z)=E_{zU}V$。带格点标记的 Lee–Yang 正实部表示，对 $V$ 的各站点依 $E(\sigma_x U)$ 的磁权求和，给一枚概率测度 $\nu$ 使
$$
        m_V(z)/(zc)=\int(1+pz^2)^{-1}\nu(dp),\qquad
        \int p\,d\nu=A/6,\qquad 0\le p\le p_*:=\sqrt{B(U^4)/12}.       \tag{4}
$$
为证最后的支撑，上半虚轴第一枚 $E e^{zU}$ 的零点以内 $m_V$ 解析且边界纯虚，故该开段无 Herglotz 边界质量。正源 Lee–Yang 乘积的各逆平方零点 $p_i$ 满足 $12\sum p_i^2=B(U^4)$，从而 $1/|\operatorname{Im}z_1|^2\le p_*$。可能的线性项位于 $p=0$。[带标记的正谱推导](site-saturation.md) 这给 $A\le6p_*$。在实际固定强度 $h$，亦给 $1-m_V(h)/(hc)\asymp_h A$，互换 $U,V$ 得 $B_1$。GHS 在正象限给 $J\le\min(k m_V(h),h m_U(k))$。对 $K$，沿一枚耦合积分，任意背景下正负磁场差由无背景的正负磁场差上盖，故有相同的上界。[Ding–Song–Sun 定理 1.1](https://arxiv.org/abs/2107.09243) · [两枚磁星的单边比较](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0013-three-dimensional-ising-limit/attempt/20261207-gap-audit/work/one-sided-star-response.md) 于是对任意宽度，(2) 两个左端实际都有 $c_{h,k}(A+B_1)$ 的下界。

## 在极小的跨尺度二点权上展开带场协方差

按 $U,V$ 的跨窗二点权抽一对端点，在相应有源电流加一份独立真空的并图中删去**完整载标分量**。$D$ 为剩余自由图，其上所有源仍用原磁权。对任意实磁源 $Y$，精确的带场协方差为
$$
 \operatorname{Cov}_{Y}(U,V)/c
             =\mathbb E_D \exp\{-2[P_H(Y)-P_D(Y)]\}.                  \tag{5}
$$
零场宿主为 $H$。该式先由正磁源的鬼点换源得到，有限图乘去分母后为整函数恒等式，故也可用于有符号磁场及零点附近复参数。重合端点保留载标站。[跨窗根分解](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0013-three-dimensional-ising-limit/attempt/20261207-gap-audit/work/one-sided-star-response.md)

记 $\Delta_U=\operatorname{Var}_H U-\operatorname{Var}_D U$，$\Delta_V$ 类似，$\Delta_{UV}=c-E_D UV$。它们均非负，平均依次为 $A/2,B_1/2,E/2$，由 (5) 的二次项得到。在 (5) 中取 $Y=izU$，左侧为 $m'_V(iz)/c$；(4) 给其 $z^4$ 系数 $5\int p^2\,d\nu$。右侧逐项展开，故
$$
 \tfrac12\mathbb E_D\Delta_U^2+
 \tfrac1{12}\mathbb E_D[B_H(U^4)-B_D(U^4)]
     =5\int p^2\,d\nu\le (5/6)p_* A.                                \tag{6}
$$
左边两项分别非负，使用带号 Ursell 函数的增域单调性。对 $V$ 有相同结论。[单窗删根的六阶分解](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0013-three-dimensional-ising-limit/attempt/20261207-gap-audit/work/root-magnetic-loss.md) · [带标记累积量增键定理的修正证明](https://arxiv.org/abs/2611.09151)

现取 $Y=sU+tV$，$|s|\le h, |t|\le k$。四槽的带号截断在正测试上逐槽非负且随宿主增加。故对 $D$ 和 $H$，权取绝对值的包络 $|s|U+|t|V$ 的四阶缺口均为 $O_{h,k}(d)$。其逆平方最大零点为 $O_{h,k}(\sqrt d)$，正源对数母函数中六阶及以上项的绝对值总和为 $O_{h,k}(d^{3/2})$，由 $\sum p_i^j\le(\max p_i)^{j-2}\sum p_i^2$ 求和即可。任意带号 $Y$ 的 Taylor 系数绝对值仍由此包络逐阶支配，因带符号 Ursell 核逐标签非负。因此在 $d$ 充分小时，两个实压力均有上述一致六阶余项。对有限图这同时保证对数的 Taylor 支在所用磁强处有效，因其系数绝对收敛且指数给原母函数的解析延拓。

写 $\Delta_Y=s^2\Delta_U+2st\Delta_{UV}+t^2\Delta_V$，$\Delta B(Y)=B_H(Y^4)-B_D(Y^4)$。下式对 $s,t$ 两种符号一致：
$$
 2(P_H(Y)-P_D(Y))=\Delta_Y-\Delta B(Y)/12+O_{h,k}(d^{3/2}) .
$$
因为 $0\le\Delta_{UV}\le c$，(6) 及 (3) 给
$$
 \mathbb E_D \Delta_Y^2+\mathbb E_D|\Delta B(Y)|
       \le C_{h,k}(A+B_1)(\sqrt d+c).
$$
具体地，混合二点差的平方至多 $c\Delta_{UV}$；混合四阶的三种差各由未删图的对应四阶 $cA,cE,cB_1$ 上盖，纯四阶差用 (6)。所有 $\Delta_Y$ 均有固定绝对上界。于是将指数展开至一次再取原根期望，若 $c\le d^{1/4}$，得到
$$
 \operatorname{Cov}_{sU+tV}(U,V)/c
   =1-(s^2A+2st E+t^2B_1)/2
       +O_{h,k}((A+B_1)d^{1/4}).
$$
这里 $d^{3/2}\le C(A+B_1)\sqrt d$ 由 (3)。在 $[0,h]\times[0,k]$ 积分得 $J$，在 $[0,h]\times[-k,k]$ 积分后除以二得 $K$，混合项在后者相消。在 $c>d^{1/4}$ 时直接展开原三个压力至四阶，除以 $hk c$ 的六阶误差至多 $C_{h,k}d^{5/4}$。两种情况合起来即 (1)。每步可对有限自由盒先推导代数式，再固定 $r,R$ 耗尽图及增加高斯截断；统一个别矩和指数矩界使各源与压力趋于真实值。有限图上使用其实际 $c,A,B_1$，(3) 中的几何下界只在热力学极限使用。由 (1)、(3) 得到小 $d$ 时 (2) 右界；其余 $d$ 由 $(\sqrt{d_r}+d_R)$ 的正下界及 $K,J\ge0$ 给出。

## 可以增长的实际磁强

若 $d\to0$ 且 $h,k>0$ 可变，令 $T=(h d_r^{1/4}+k d_R^{1/4})$。在 $T\to0$ 时，一致有 $J/(hk c), K/(hk c)\to1$。这包括共同剂量 $o(d^{-1/4})$。证明保留根权：(5) 中任意 $|s|\le h,|t|\le k$ 的绝对磁权四阶均为 $O(T^4)$；两压力分别以方差的一半逼近，绝对误差 $O(T^4)$，对带号剂量仍用同一系数支配。由 (3)，$\mathbb E_D\Delta_Y\le (|s|\sqrt A+|t|\sqrt{B_1})^2/2\le C T^2$。Jensen 给 $\operatorname{Cov}_{sU+tV}(U,V)/c\ge \exp[-C(T^2+T^4)]$，Ding–Song–Sun 给上盖一。沿两种矩形积分即得所称结论。虽然两尺度的真实磁腿可以趋于零，全部估计仍保留它作为乘数。这个判别识别两端非线性对原磁腿的修正，选择所有晚尺度的共同协方差及相互竞争的非高斯切线仍需其它原态输入。
