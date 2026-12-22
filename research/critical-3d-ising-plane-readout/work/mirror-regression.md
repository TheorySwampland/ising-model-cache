# 一枚镜像体窗的非线性预测与两个四阶量

在三维最近邻、零场、精确临界无限自由态，取入口的固定非负光滑乘积窗，位于平面上方正物理距离处。以自身标准差归一化为 $X$，令 $Y=\theta X$。二者都是原场的普通体读数。记
\[
 c=E[XY]=\|E[X\mid\sigma_\Pi]\|_2^2,\qquad
 d=3-EY^4,\qquad D=3c-E[XY^3].
\]
最后两个数分别是单窗和跨面的四阶累积量取负。令 $N$ 为独立标准正态，$Z_\eta=Y+\eta N$，$a_\eta=c/(1+\eta^2)$，以及
\[
 G_\eta=\|E[X\mid Z_\eta]-a_\eta Z_\eta\|_2^2 .
\]
固定两档仪器噪声，例如标准差 $2,3$。有与格距、窗形及 $c$ 无关的常数，使
\[
 \boxed{\quad
 \max\{G_2,G_3\}\ \asymp\ (D+c d)^2 .
 \quad}                                                               \tag{1}
\]
上界控制给定读数后**所有**非线性预测。一枚三次测试在这两档中的至少一档已达到右边的量级。若一列尺度上有正常数下界，再取子列即可从头到尾使用同一档。一贯使用各自固定的噪声，未在单次回归中把两档读数同时交给预测者。

## 三次观测的下界

对任意 $\eta>0$，回归误差与 $Z_\eta$ 正交。展开三次矩得
\[
 E[(X-a_\eta Z_\eta)Z_\eta^3]=a_\eta d-D,\qquad
 \sqrt{G_\eta}\ge\frac{|a_\eta d-D|}{\sqrt{E Z_\eta^6}} .          \tag{2}
\]
正磁窗的六阶 Wick 界给 $E Z_\eta^6\le15(1+\eta^2)^3$。取两档后，$D$ 与 $c d$ 到这两个三次读数的线性映射可逆，其系数只依两档噪声。因此下界也适用于任意两档预先固定且不同的正噪声。Lebowitz 不等式给 $D,d\ge0$，故得 (1) 的下界。这里 (2) 允许某一档恰好抵消。

## 用 Lee–Yang 零点控制所有预测

这一节同样适用于任意两枚非负系数磁窗，均中心化、方差归一。先取有限零场铁磁图。写 $M(z)=E e^{zY}$、$H_X(z)=E[X e^{zY}]$。正磁源的 Lee–Yang 乘积与混合响应的正测度表示给出
\[
 M(z)=\prod_j(1+\lambda_j z^2),\quad \sum_j\lambda_j=1/2,
 \qquad
 \frac{H_X(z)}{M(z)}=\sum_i\frac{w_i z}{1+\ell_i z^2},
 \quad \sum_i w_i=c,\quad \sum_i w_i\ell_i=D/6 .                  \tag{3}
\]
其中 $w_i\ge0$，每个 $\ell_i>0$ 是乘积中出现的一项 $\lambda_j$。确切地说，混合响应的实部在右半平面非负；它的 Herglotz 测度只支撑在响应的极点上，而这些极点须来自 $M$ 的零点。有限图实轴响应有界，表示中的线性漂移为零。重复零点只需移去一个因子。两个输入的证明分别见[正源乘积与四阶矩](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/gaussian-detection-repair.md) §2 和[混合源表示](../../critical-3d-ising-conformal-limit-phase-2-session-4/work/mixed-source-response.md) MR7–MR14。

对 Taylor 系数逐项比较，得到
\[
 0\ \preceq\ c zM-H_X
 =z^3\sum_i w_i\ell_i\frac{M(z)}{1+\ell_i z^2}
 \ \preceq\ \frac D6 z^3 e^{z^2/2}.                                \tag{4}
\]
确实，移去一个正因子后，各系数均非负，且由 $\prod_j e^{\lambda_j z^2}$ 的对应系数上盖。把 $X$ 换成 $Y$，同式控制 $zM-M'$，上盖中 $D$ 换成 $d$。因而
\[
 T(z):=H_X(z)-a_\eta\{M'(z)+\eta^2 z M(z)\}
\]
的系数绝对值逐项由 $(D+a_\eta d) z^3 e^{z^2/2}/6$ 的系数上盖。对称性与 $a_\eta(1+\eta^2)=c$ 同时消去偶次及线性项。

记 $p$ 为 $Z_\eta$ 的密度，$h(z)=p(z)(E[X\mid Z_\eta=z]-a_\eta z)$。其双边 Laplace 变换为 $e^{\eta^2 w^2/2}T(w)$。以下证明对每个固定 $\eta>0$ 都有
\[
                 G_\eta\le C_\eta(D+a_\eta d)^2 .                    \tag{5}
\]
令 $m(t)=M'(t)/M(t)$。在实轴上 $0\le m'(t)=\operatorname{Var}_t(Y)\le1$。上界可由 (3) 首式对 $\log M$ 求两次导数得到，因为每一项至多 $2\lambda_j$。给定读数 $z$，唯一选 $t$ 使 $z=m(t)+\eta^2t$，则 $|t|\le |z|/\eta^2$。按 $e^{tZ_\eta}$ 倾斜后，磁窗与噪声仍独立，后者的均值变为 $\eta^2t$。在这一倾斜律的均值 $z$ 处，密度至少是 $(2\pi\eta^2)^{-1/2}e^{-1/(2\eta^2)}$，由 Jensen 应用于 $\exp[-(Y-m(t))^2/(2\eta^2)]$ 得到。换回原密度，
\[
 p(z)\ge c_\eta M(t)\exp(\eta^2t^2/2-tz).
\]

对 (3) 中任一零因子参数 $\ell$ 和 $w=t+is$，有
\[
 \left|\frac{M(w)}{1+\ell w^2}\right|
   \le C(1+|s|)(1+|t|)M(t).
\]
当 $|s|<1/(2\sqrt\ell)$ 时，分母实部至少 $3/4$。其余情形取 $s_0=\operatorname{sgn}(s)/\sqrt\ell$。从零点 $is_0$ 沿线段积分 $M'$ 到 $w$，线段上的导数绝对值由 $M(t)(1+|t|)$ 上盖，因为 $|m(v)|\le|v|$、$\operatorname{Var}_vY\le1$ 对实 $v$ 成立。约去分母中的 $|w-is_0|$ 后，另一因子的倒数至多 $1/\sqrt\ell\le2|s|$。零点本身取连续延拓。

式 (4) 的精确和式及其 $X=Y$ 版本，把 $T(w)$ 写成 $w^3\sum_i k_i M(w)/(1+\ell_i w^2)$，其中允许合并两份极点表，$\sum |k_i|\le(D+a_\eta d)/6$，$\sum k_i=(a_\eta d-D)/6$。对 $e^{tz}h(z)$ 作 Fourier 反演，上述商的界连同 $e^{-\eta^2s^2/2}$ 给
\[
 |h(z)|\le C_\eta (D+a_\eta d)(1+|t|)^4
                M(t)e^{\eta^2t^2/2-tz}.
\]
除以 $p(z)$，再对 $p$ 取平方平均。$Z_\eta$ 的固定阶矩由 Wick 界一致控制，于是得 (5)。以上估计在有限自由盒内与宿主体积无关。固定原宽先耗尽宿主，两枚有界磁窗的分布及矩收敛，固定高斯噪声的预测平方范数也收敛，见[原稿 (11)](../../critical-3d-ising-yang-mills-transfer/work/magnetic-plane-prediction.md)。所以 (1)、(2)、(5) 均适用原无限自由态。

**接近高斯时的首项。** 由 (3)，$\ell_{\max}\le(\sum_j\lambda_j^2)^{1/2}=\sqrt{d/12}$，故 $D\le c\sqrt{3d}$。在上面的 $T(w)$ 中用 $1/(1+\ell_i w^2)=1-\ell_i w^2/(1+\ell_i w^2)$。第一项反演为 $-(a_\eta d-D)p^{(3)}/6$。余项多了 $w^2$，系数总变差至多 $\ell_{\max}(D+a_\eta d)/6$；同一 Fourier 估计只把四次多项式上盖改成六次。因此
\[
 \left\|E[X\mid Z_\eta]-a_\eta Z_\eta+
   \frac{a_\eta d-D}{6}\frac{p^{(3)}(Z_\eta)}{p(Z_\eta)}\right\|_2
       \le C_\eta \sqrt d\,(D+a_\eta d).
\]
这里的导数估计也可在每个固定原宽的自由耗尽下传递：平滑密度及各阶导数局部一致收敛；有 $p^{(3)}(Z_\eta)/p(Z_\eta)=-\eta^{-3}E[N^3-3N\mid Z_\eta]$ 的一致四阶矩上盖。

在任何 $d\to0$ 的尺度列，单窗 Lee–Yang 乘积（或[修正的标量矩界](../input/foundation.md)）给 $Y\Rightarrow N(0,1)$。平滑后上述导数和密度在紧集上一致趋于方差 $1+\eta^2$ 的高斯公式，尾部由刚给的四阶矩界控制。从而
\[
 \sqrt{G_\eta}
 =\frac{|a_\eta d-D|}{\sqrt6(1+\eta^2)^{3/2}}
     +o(D+c d)\qquad(\eta>0\text{ 固定}).                             \tag{5a}
\]
同一论证在 $L^2$ 中给实际回归修正的首项 $(a_\eta d-D)\,\mathrm{He}_3(Z_\eta/\sqrt{1+\eta^2})/[6(1+\eta^2)^{3/2}]$，其中 $\mathrm{He}_3(u)=u^3-3u$，误差为 $o(D+cd)$。在三次读数发生首阶抵消的一档，(5a) 仍适用。在 $c$ 有正下界的选宽上，由 (1) 和 $D\le c\sqrt{3d}$，两档镜像增益具有正常数上极限，当且仅当单窗 $d$ 有正常数上极限。整面残差给 $c\ge\delta_R$；它尚未给 $d$ 的这个下界。

## 同一场子列上的判别

取任一方差归一场律及全部混合矩收敛的实际子列，极限记 $P$。固定正窗自归一与共同窗归一均有双侧方差比较，比例在该场子列上收敛。若 $P$ 非高斯，[正光滑窗检测定理](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/compact-detector.md) (1.2) 应用于预先指定的 $X,Y,Y,Y$，给 $D$ 的严格正极限。其理由是负截断四点在分离配置上实解析、逐点非负，且无碰撞质量；它在任一非空开配置区上恒为零都会迫使整场高斯。由 (1)，这批原宽上的两档最大增益有正常数下界。反向，$P$ 高斯时 $D,d$ 都趋零，由 (5) 每一固定档的增益都趋零。因而**任何预先指定的正窗及其镜像、两档固定噪声，就足以辨别每一个实际高斯与非高斯候选**。给定极限后至少一档成功，亦可用固定噪声连续性逐档取极限。

同一列还有 $G_\eta\le C_\eta c^2 d$，由 $D\le c\sqrt{3d}$ 及 $0\le d\le2$。所以若真正找到正常数增益，该列 $c=E[X\theta X]$ 也有正下界。极限中这枚固定窗本身就给出非零 OS 反射范数，无须另换场候选。两档均有消失型下界时，还不能作此非高斯推断。

## 原格上已达到的尺度

写 $q(s)=G_c(0,se_1)$、$Q_R=[-R,R]^3\cap\mathbb Z^3$、$u_R=\sum_{Q_R}G_c(0,x)$、$B_R=\sum_{Q_R}G_c(0,x)^2$。固定正窗的未归一方差与 $R^3u_R$ 可比。采用[原格反泡下界](../../critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md) (2)，即 $d\ge c_f u_R^2/(R^3 B_R)$。

* **端点的原残差尺度。** 当 $p_*=3/2$，在[整面残差稿](https://github.com/TheorySwampland/research-atlas-cache/blob/9afd293ac2dfe6829ce45114c19ac8ed98e45f70/problem/0013-three-dimensional-ising-limit/attempt/20261207-gap-audit/work/magnetic-plane-residual.md)选出的每个充分大好宽上，$c\ge\delta_R\ge\delta>0$。对任意 $\epsilon>0$，轴向上包络及 MMS 给 $B_R\lesssim_\epsilon R^{2\epsilon}$。临界折叠下界 $q(R)\gtrsim [R\sum_{j\le CR}(j+2)q(j)]^{-1}$ 与同一上包络给 $u_R\gtrsim_\epsilon R^{3/2-\epsilon}$。代入 (1)，对每个 $s>0$ 都有 $\max(G_2,G_3)\ge c_{s,f} R^{-s}$。这是与原非线性残差同时成立的下界。
* **一次独立的二幂选宽。** 取固定二幂整数 $K$ 足够大，使两窗任意跨窗站对的 $\ell^1$ 距离及 $Q_R$ 中各点到原点的 $\ell^1$ 距离均不超过 $S=KR$。MMS 给 $c\gtrsim R^3q(S)/u_R$、$u_R\gtrsim R^3q(S)$。新壳满足 $B_{2S}-B_S\lesssim S^3 q(S)^2$。于是在每一枚二幂原宽，
\[
 \max_{j=2,3}\sqrt{G_j(R)}
   \gtrsim c d
   \gtrsim \frac{B_{2S}-B_S}{B_S}
   \ge \log B_{2S}-\log B_S,                                       \tag{6}
\]
其中链中各比较的常数只依固定窗和 $K$。在三维，仓内[平方泡逐壳估计](../../critical-3d-ising-lorentzian/work/marginal-shell-scale.md)给 $B_R/\log R\to\infty$。若所有充分大的 $n$ 都有 $(B_{2^{n+1}}-B_{2^n})/B_{2^n}\le1/(2n)$，迭代将给 $B_{2^n}=O(\sqrt n)$。故一档固定噪声在无穷多个二幂原宽上满足 $G_\eta(R)\ge c_f/(\log R)^2$。这次选宽不需要端点假设；(6) 自身没有给出这些宽上的整面残差份额。
* **可校准的边际分支。** 若实际原两点满足全尾双侧包络 $q(r)\asymp r^{-3/2}(\log r)^\alpha$（固定 $\alpha\ge0$），仓内[逐壳删根投影](../../critical-3d-ising-yang-mills-transfer/work/localized-magnetic-root-projection.md) (1) 给固定正窗 $d\asymp1/\log R$。同一包络使 $c\asymp1$。以一个固定正平台同时盖住 $X,Y$ 两窗的支撑，用未归一的四点缺口逐项非负及方差比有界，得 $D\lesssim 1/\log R$。故在这个条件分支，所有大尺度上 $\max(G_2,G_3)\asymp(\log R)^{-2}$。即使取镜像读数的最优非线性函数，量级仍然消失。端点 $p_*=3/2$ 本身容许有别于该包络的振荡。

共同场归一与各窗自归一之间的方差比双侧有界；对镜像二者完全相同。[原场子列与固定噪声传递](../input/foundation.md)因此可用于任一正常数增益的尺度列，得到同一子列的非高斯场律及全部混合矩。目前无条件的 (6) 及端点的次幂下界仍允许该增益趋零。[跨窗 FK 簇的判据](bridge-cluster.md)给出可直接在原自由态检验的下一项几何估计。
