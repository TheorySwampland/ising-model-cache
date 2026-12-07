# 双副本接触项在加噪原格点场中留下的独立观测

使用[带噪原格点极限](noisy-lattice-limit.md)的记号。沿 $a_R\to a>0$、$\phi_R\Rightarrow\Phi$ 的实际半径列，以 $b\ge0$ 为两份独立格点磁场在同址乘积中留下的白噪声方差密度。用 $W_1$ 表示单位强度白噪声，把原观测 $W_v+t h\phi_R$ 整体除以 $\sqrt v$，写成 $W_1+s h\phi_R$、$s=t/\sqrt v$。以下在有界立方 $D$ 上，$h$ 为其中非负光滑紧支窗，$s$ 为充分小的固定实数。记 $P_{R,h,s}$ 为这个观测的律，$P_{h,s}=\mathcal L(W_1+s h\Phi)$，$\gamma=\mathcal L(W_1)$。

在这份白噪声背景下，任意有限组信号 $(h,s)$ 的联合似然比趋于下列两个独立观测的似然比：
\[
       W_1+s h\Phi,\qquad W_2+s^2\sqrt{b/2}\,h^2 .                            \tag{1}
\]
$W_2$ 是另一份单位白噪声。无信号时参考律为 $(W_1,W_2)$。具体地，各格点似然比在参考律下与有限多个原白噪声测试联合收敛，似然比的任意线性组合的绝对一阶矩也收敛。故任意二选一的最优检验误差、任意固定有限先验的最优判别成功率，都可用 (1) 计算。比较同一信号在原格距与其连续弱极限的律，特别得到
\[
  \lim_R d_{\rm TV}(P_{R,h,s},P_{h,s})
      =2\Phi_{\rm N}\!\left(\frac{s^2\sqrt{b\int h^4}}{2\sqrt2}\right)-1,      \tag{2}
\]
$\Phi_{\rm N}$ 为标准正态分布函数。即使连续磁场非高斯，全部额外判别力仍由一个高斯均值平移给出。$b=0$ 时该差为零。此处参数大小只须满足[双副本指数矩的邻域](noisy-lattice-limit.md)，可对各固定有限信号族统一选取。结论对任何产生上述 $a,\Phi$ 的子列成立。

## 用小距离的原二点对提取第二个观测

记 $k_R(x,y)=(R^3/H_R)G([Rx]-[Ry])$。在 $D^2$ 上它有一致的逐行平方积分界；离对角紧集上趋于 $K(x-y)$。[双副本接触定理 (2)](overlap-contact-product.md)给 $k_R^2\,dx\,dy\Rightarrow K(x-y)^2dx\,dy+b\,dx\,\delta_x(dy)$。可选确定的 $\epsilon_R\downarrow0$ 充分慢，使限制在 $|x-y|<\epsilon_R$ 的平方测度弱趋 $b\,dx\,\delta_x(dy)$；由逐行界，盒边界不会留质量。先用可数稠密测试逐个固定半径，再沿尺度作对角选取。对任何用于读数的非负窗 $g$，定义对称非负核
\[
    A_{R,g}(x,y)=g(x)k_R(x,y)g(y)\mathbf1_{|x-y|<\epsilon_R},\qquad
    C_{R,h}(x,y)=h(x)k_R(x,y)h(y).
\]
有 $\|A_{R,g}\|_{\rm op}\le C_g\epsilon_R^{3/2}\to0$（逐行 Cauchy–Schwarz 及 Schur 界）。其 Hilbert–Schmidt 内积满足
\[
 \operatorname{Tr}(A_{R,g}A_{R,f})\to b\int g^2 f^2,qquad
 \operatorname{Tr}(A_{R,g} C_{R,h})\to b\int g^2 h^2 .                         \tag{3}
\]
参考白噪声下读取二次 Wiener 积分 $S_{R,g}=I_2(A_{R,g})$，即对二次型扣除白噪声自身的均值。任意线性组合的核仍有趋零的算子范数并有收敛的平方迹；对角化后是小权重的独立中心化 $\chi^2_1$ 和。于是这些读数联合趋于 $\sqrt{2b}\,W_2(g^2)$，并与原白噪声独立。独立性可显式验证：先投掉任一固定有限维白噪声坐标涉及的行列，二次积分的均方误差至多 $C\,\mathrm{rank}(P)\|A\|_{\rm op}^2$，剩余积分与这些坐标严格独立。

在格点信号律下读同一二次量，记 $Y_R=h\phi_R$。有
\[
 S_{R,g}(W_1+sY_R)=I_2(A_{R,g})(W_1)+2s W_1(A_{R,g}Y_R)
                              +s^2\langle Y_R,A_{R,g}Y_R\rangle .
\]
平移恒等式先在有限投影上成立，再用均方收敛；各固定格距的 $Y_R$ 是有限秩、独立于 $W_1$ 的 $L^2(D)$ 向量。中项二阶矩除去常数为 $\operatorname{Tr}(A_{R,g}^2 C_{R,h})\le\|A_{R,g}\|_{\rm op}\|A_{R,g}\|_{\rm HS}\|C_{R,h}\|_{\rm HS}\to0$。末项的均值用 (3)，且
\[
 \operatorname{Var}\langle Y_R,A_{R,g}Y_R\rangle
   \le 2\operatorname{Tr}(A_{R,g} C_{R,h} A_{R,g} C_{R,h})
   \le 2\|A_{R,g}\|_{\rm op}^2\|C_{R,h}\|_{\rm HS}^2\to0 .
\]
第一步对四点协方差用 Wick 交叉配对上界，积分权 $A_{R,g}$、$h$ 均非负；第二步用 Hilbert–Schmidt 不等式。因此在 $P_{R,h,s}$ 下，读数与有限多个观测场的线性坐标联合趋于
\[
 \left(W_1+s h\Phi,\quad
       \big[\sqrt{2b}\,W_2(g^2)+s^2 b\!\int g^2h^2\big]_g\right) .
\]
在取极限前原磁场与用于二次积分的白噪声独立。取 $g=h$ 就能从一份样本读出 (2) 所需方向；所有候选的窗均可放入同一有限组。

## 为什么读数保留了全部似然

设 $L_{h,s}=dP_{h,s}/d\gamma$。令 $Z_g=\sqrt{2b}\,W_2(g^2)$。在参考律下 (1) 的密度是
\[
  L_*(W_1,Z)=L_{h,s}(W_1)\exp\{s^2 Z_h/2-s^4 b\!\int h^4/4\}.
\]
上一节证明了对有限个宏观白噪声坐标与 $S_{R,g}$ 的有界连续测试 $F_R$，有 $\mathbb E_\gamma L_{R,h,s} F_R\to \mathbb E L_* F$，其中 $F$ 是极限坐标上的同一函数，$L_{R,h,s}=dP_{R,h,s}/d\gamma$。还须排除这些读数留下额外的判别信息。[原双副本平方似然公式 (1)、(3)](noisy-lattice-limit.md)恰给出
\[
          \lim_R\mathbb E_\gamma L_{R,h,s}^2
           =\mathbb E_\gamma L_{h,s}^2\, e^{s^4 b\int h^4/2}
           =\mathbb E L_*^2 .
\]
在乘积参考律上以有界连续圆柱函数 $F$ 将 $L_*$ 逼近到任意 $L^2$ 精度，只需用可数完备的宏观白噪声坐标与 $Z_h$。上述两个极限连同 $\mathbb EF_R^2\to\mathbb EF^2$ 给
$\lim_R\mathbb E_\gamma|L_{R,h,s}-F_R|^2=\mathbb E|L_*-F|^2$。逐个候选如此逼近，即得联合似然收敛及一致可积性；用密度的加权最大值求先验最优成功率。还可在列表中加入只依赖原白噪声、固定不变的 $L_{h,s}$，用宏观圆柱函数直接逼近即可。此时全变差极限为
$\mathbb E[L_{h,s}(W_1)|e^{s^2Z_h/2-s^4 b\int h^4/4}-1|]/2$。由独立性和一维高斯平移的全变差公式，得到 (2)。因此缺失的强收敛正好由近距 FK 交集的一个平方读数解释。
