# 原轴质量谱两端的乘积与整面残差下界

在 $p_*=3/2$，记 $F_R=F(R^{-2})\asymp\chi_R$，$H_R=F_R/R^{3/2}=R^{o(1)}$。取单元的方差一正乘积窗 $X_R$，写 $c_R=E[X_R\theta X_R]$、$\delta_R=E r_R^2$。对每个固定 $c_0>0$，存在仅依窗口、原模型及 $c_0$ 的常数 $a>0$，使所有充分大的整数宽均满足
\[
       c_R\ge c_0\quad\Longrightarrow\quad
                    \delta_R\ge \frac{a}{1+H_R^2}.                    \tag{1}
\]
特别是趋于单质量自由场、整面预测渐近线性的宽列，仍须付出这个原格误差。估计由低质量和高质量之间一条全尺度的正下界给出；它也适用于所讨论宽度的体场尚未有极限的情形。

## 在任意质量处分割原临界预算

以 $s=\sqrt\tau$ 推送原格轴 Stieltjes 测度 $\nu_0(d\tau)$ 得 $\rho$，写
\[
 A(t)=\int_{[0,t]}d\rho(s),\qquad
 I(t)=\int_{(t,\infty)}\frac{d\rho(s)}s .
\]
则对所有充分小的 $t>0$ 有 $A(t)I(t)\ge a_0>0$。这个式子保留原模型谱的绝对归一。为证，写 $L(r)=\int e^{-rs}d\rho(s)$、$P(r)=\int_0^rL(x)dx$。原格轴关联 $q(n)=G(ne_1)$ 对所有整数 $n\ge1$ 有 $nq(n)\le C L(n)$。事实上连续 Yukawa 参照的逐点误差在 $p_*>1$ 时有原两点的小幂相对上盖，有限多个起始点可改常数吸收。$\rho$ 有限且无零原子（否则 $q(n)\gtrsim n^{-1}$ 与本端点矛盾）。$\rho$ 的支撑触及零，否则同样的相对比较使 $q(n)$ 指数衰减，与临界点态幂下界冲突。[同格参照与原轴二点](../../critical-3d-ising-lorentzian/work/lattice-magnetic-markov-reference.md)

由 $L$ 单调，$J_n=\sum_{j\le n}(1+j)q(j)\le C(1+P(n))$。原 Duminil-Copin–Panis 折叠预算 $nq(n)J_n\ge c$ 遂给 $L(n)(1+P(n))\ge c'$。[原模型单尺度预算 (2)](../../critical-3d-ising-lorentzian/work/marginal-shell-scale.md) 两个正核满足
\[
             L(n)\le A(t)+I(t)/(en),\qquad P(n)\le nA(t)+I(t).
\]
第一式在高质量段用 $ns e^{-ns}\le e^{-1}$，第二式用 $1-e^{-ns}\le\min(ns,1)$。$\rho$ 在某个正的紧质量区间有正质量，故 $t$ 小时 $I(t)$ 有统一正下界；又 $A(t)\downarrow0$。取 $n=\lceil I(t)/A(t)\rceil$，两个上盖分别为 $O(A(t))$ 和 $O(I(t))$。代回原格预算即得所断言的乘积下界。

沿用[实际格层的谱公式 (1)](sharp-layer-residual.md)，$\pi_R$ 是 $d\rho(s)/[(R^{-2}+s^2)F_R]$ 在 $m=Rs$ 下的像。原单位的乘积精确变为
\[
 H_R^2
 \left[\int_{m\le M}(1+m^2)d\pi_R(m)\right]
 \left[\int_{m>M}\frac{1+m^2}{m}d\pi_R(m)\right]\ \ge a_0
          \qquad(0<M\le t_0 R).                                     \tag{2}
\]
两括号分别等于 $(R^2/F_R) A(M/R)$ 与 $(R/F_R) I(M/R)$。在每个固定 $M>0$ 处，后一个括号至少为 $a_0/[(1+M^2)H_R^2]$；这部分高质量即使在弱收敛中消失，也能留在格层方差中。

若归一尖层一阶谱矩 $\int\sqrt{1+m^2}\,d\pi_R\le C$，(2) 进一步给出两头真实谱权的下盖
\[
 \pi_R([0,M])\ge c_C M/H_R^2\quad(0<M\le1),\qquad
 \int_{m>M}m\,d\pi_R\ge c_C/(M H_R^2)\quad(1\le M\le t_0R).        \tag{3}
\]
第一式因第二括号至多 $C'/M$；第二式因第一括号至多 $C'(1+M)$。特别是在体谱集中到一枚严格正质量、原尖层有界的宽上，固定在该质量两侧的任一对截止，均有原格谱的定量下盖。

## 从高质量尾传回同宽整面预测

当 $c_R\ge c_0$，存在 $M_0,b>0$ 使所有这些晚宽的 $\pi_R([0,M_0])\ge b$。否则可对角取得 $\pi_R\Rightarrow\delta_\infty$ 的反例，参照归一体谱趋纯白，正侧窗和镜像的支撑分离，使归一反射协方差趋零。体窗在 $F_R$ 单位的方差一致上下有界，故此论证不损失自归一的条件。

把乘积窗写成 $h(x')\psi(z)$。在一枚固定非零切向动量紧矩形上令 $\omega=\sqrt{|k|^2+m^2}$、$l(\omega)=\int\psi(z)e^{-\omega z}dz$、$d\gamma_{R,k}=(1+m^2)d\pi_R/(2\omega)$，选该矩形使 $|\widehat h|\ge b_h>0$。各纤维的实际等时谱、体面互谱、反射谱（横窗因子另计）与
\[
       \int d\gamma_{R,k},\quad \int l\,d\gamma_{R,k},\quad
                                 \int l^2d\gamma_{R,k}
\]
之差一致至多 $C R^{-\beta}$，其中可取任一固定 $0<\beta<1/2$、$R$ 充分大。确实，第一项的格误差为 $O(R\log R/F_R+R^{-2})$。另两项在同一格层公式中以一至两枚固定深度窗作 Riemann 和；$z$ 始终与零有固定间距，故 $\omega$ 微分或 $z$ 微分带来的多项式由指数衰减支付，费用 $O(R^{-1})$。这项绝对误差在等时谱发散时也适用。[原格法向核及全部线性面自旋的投影](sharp-layer-residual.md)

在所选矩形内，实际和参照等时谱均有统一正下界，体面互谱有统一上界。故原反射谱减去体面互谱平方除以等时谱，与参照的
\[
    \int l^2 d\gamma_{R,k}
       -\frac{(\int l\,d\gamma_{R,k})^2}{\int d\gamma_{R,k}}
\]
之差仍为 $O(R^{-\beta})$。用两份独立质量的 $[l(\omega)-l(\omega')]^2$ 积分表示此差额的主项，分母为 $2\int d\gamma_{R,k}$。$m\le M_0$ 的 $\gamma$ 质量有统一正下界，其 $l$ 亦有统一正下界。取充分大的固定 $M>M_0$，使 $m>M$ 的 $l$ 至多为该下界一半。此高质量区的 $\gamma$ 质量与 $T=\int_{m>M}(1+m^2)d\pi_R/m$ 一致可比，而全质量至多 $C_M(1+T)$。保留低、高各一份的组合，即得参照差额至少为 $c T/(1+T)$。由 (2) 及 $H_R=R^{o(1)}$，原格误差比此下界小一个趋零因子。对矩形积分，保留 $|\widehat h|$ 的下界及其格近似；矩形外的真实投影差非负。除回体窗方差即为 (1)。

写 $\mathcal B_R=\sum_{|z|_\infty\le R}G(z)^2$。在 $c_R\ge c_0$ 的同一批宽上，原窗反泡式给 $d_R\gtrsim H_R^2/\mathcal B_R$（固定倍径泡用壳单调吸收），而两档回归有 $\max_{\eta=2,3}\sqrt{G_\eta(R)}\gtrsim_{c_0} d_R$。故 $H_R\ge1$ 时还有
\[
        \delta_R\,\max_{\eta=2,3}\sqrt{G_\eta(R)}
                    \ \ge\ c_{c_0}/\mathcal B_R .
\]
这一估计在每一个满足条件的原宽同时控制两项。[同宽反泡界](aligned-scale.md) · [两档镜像回归](mirror-regression.md) 它尚容许 $H_R$、$\mathcal B_R$ 同时发散时镜像非线性增益趋零。

## 逆谱几乎仿射时另一个同宽判据

记 $t=R^{-2}$，$p=1/F$，$e=tp'(t)/p(t)$、$K=-t^2p''(t)/p(t)$。固定 $0<\epsilon<1/2$。在任何一列满足
\[
           \epsilon\le e\le1-\epsilon,\qquad H_R^2K\longrightarrow0
\]
的宽上，都有 $\|P_{\mathrm{lin}(\Pi)}X_R\|_2^2\to0$，而 $c_R$ 有统一正下界。即整面条件均值的方差渐近全部留在非线性部分。这与单由较大逆谱曲率检出非线性互补。

对 $z=(1+m^2)^{-1}$，在原轴 Stieltjes 式中微分，准确有 $e=\int z\,d\pi_R$、$K=2\operatorname{Var}_{\pi_R}z$。选充分小的固定 $M_->0$，使 $m\le M_-$ 时 $z\ge1-\epsilon/2$。Chebyshev 给 $\int_{m\le M_-}(1+m^2)d\pi_R\le C_\epsilon K$。由 (2)，$\int_{m>M_-}(1+m^2)d\pi_R/m\ge c_\epsilon/(H_R^2 K)$。因此在每个固定的非零紧切向动量环上，真实的 $b_{R,0}(k)$ 一致趋于无穷；谱中所有大于 $M_-$ 的质量均已计入。另一方面，$e\ge\epsilon$ 强制 $\pi_R$ 在某个固定有界质量区有统一正份额，故任一体协方差聚点在所用非负反射窗上严格正，由紧性给 $c_R\ge c_\epsilon>0$。在每条子列再抽体协方差聚点；[整面谱式 (3)](sharp-layer-residual.md)在无限分母时给真实线性投影范数趋零，从而原列也如此。

特别是若还满足 $(\log R)H_R^2/\mathcal B_R\ge a>0$，则这同一列上残差有正常数下界，且两档固定噪声的较大增益至少为 $c_a/(\log R)^2$，取子列可固定其中一档。这一条件可用原轴谱和平方泡检查。反过来，若[同宽逆对数结论 (1)](shell-readout.md)失败，则每个固定 $a,\epsilon$ 对应的充分晚整数宽上，只要上述强度下界和斜率条件成立，便有 $H_R^2K\ge b_{a,\epsilon}>0$。这样，强峰上的逆谱曲率虽可趋零，其趋零速度仍受到原格振幅的限制。

## 有界振幅的上穿宽

若 $h_*=\liminf_{R\to\infty}H_R<\infty$，对每个固定的 $h>h_*$，同一列实际宽可同时满足
\[
 H_R\to h,\qquad c_R\ge c_f>0,\qquad
 \delta_R\ge c_f'/(1+h^2),
 \qquad G_R(\text{任一固定有限组带正噪声的光滑体窗})\to0.              \tag{4}
\]
最后一项对每组预定窗成立。其直接给出本模型内整面正常数残差与宏观读数渐近线性并存的条件。若 $h_*=0$，另有 $H_R\to0$ 的宽列保持 $c_R\ge c_f>0$，且 $\delta_R-c_R\to0$、所有这些带噪增益仍趋零。

确实，$\limsup H_R=\infty$；否则轴壳上盖 $R^{3/2}q(R)\lesssim H_R$ 将给 $\mathcal B_R=O(\log R)$，违背原临界平方泡结论。实宽 $R=e^y$ 有 $(\log H)'=2e-3/2$ 且导数有界。在趋晚的 $H<h$ 与其后 $H>h$ 之间取首次到达 $h$ 的时刻，就有 $e\ge3/4$。取整对 $H/h$ 及 $e$ 只有 $o(1)$ 的误差，后者因 $e'=2[K-e(1-e)]$ 一致有界。$e\ge 2/3$ 强制有界质量的正份额，故如前 $c_R\ge c_f$。应用 (1) 并按需调低常数。原临界改进四点树图已给任何 $\chi_R/R^{3/2}$ 有界宽列的所有体场聚点均高斯；固定噪声的回归连续性遂给 (4) 的最后一项。[有界振幅上的实际高斯性 (5)](../../critical-3d-ising-lorentzian/work/marginal-current-tree.md) · [固定噪声的回归界](regression-band.md) 若 $h_*=0$，把上穿水平依次取趋零正数，选足够晚的宽。从 (2) 固定 $M$ 后的上质量尾趋于无穷，尖层分母发散，故线性整面投影趋零。

每个固定 $h>h_*$ 的上穿列还给 $R^{-9/4}\sum_x f(x/R)\sigma_x$ 的非零反射正高斯子列，保留同列全部固定混合矩。该纯幂磁化恰等于 $\sqrt{H_R}$ 乘以 $F_R$ 单位的体磁化；取后者的收敛子列，再用 $c_R\ge c_f$ 及 $F_R$ 单位参考窗方差的正下界，即有非零的反射范数。这里的前提 $h_*<\infty$ 在原端点尚待判定。
