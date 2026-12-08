# 单融合直角对径向伸缩谱的约束

沿用[单融合角谱](fused-angular-spectrum.md)的实际候选、$A,\Delta,b$ 和 $P(v,t)=2A^2-J_v(t)$。令 $\mu_\ell$ 是 $b_\ell(v)=\langle L_\ell(t)P(v,t)\rangle$ 的正 Bochner 测度，包括径向标量 $\ell=0$；$L_\ell(1)=1$，$v$ 是两半径之比的对数。固定夹角余弦 $t=0$，定义两个有限正测度
$$
 \nu_+=\mu_0+\sum_{j\ge1}(8j+1)L_{4j}(0)\mu_{4j},\qquad
 \nu_-=\sum_{j\ge0}(8j+5)|L_{4j+2}(0)|\mu_{4j+2}.
$$
融合 Gram 核的球谐分解给出 $\sum_\ell(2\ell+1)\mu_\ell(\mathbb R)=P(0,1)$，故各项按总变差求和，$P(v,0)$ 是 $\nu_+-\nu_-$ 的 Fourier 变换。奇角动量在直角处全部消失。记 $\gamma(\xi)=(2\pi)^{-1/2}e^{-\xi^2/2}$。对每个 $0<\alpha<\pi/2$，存在仅依赖 $\Delta,\alpha$ 的 $C_{\Delta,\alpha}$ 使
$$
 \left|\,[\gamma*(\nu_+-\nu_-)](\xi)-2A^2\gamma(\xi)\,\right|
 \le C_{\Delta,\alpha} A\sqrt b\,e^{-\alpha|\xi|}.                 \tag{1}
$$
此式在没有预设单融合角协变或径向协变的情形成立。它要求直角取正号的谱在高频有额外质量时，取负号的偶角动量在同一频率窗补偿。

## 直角的 OS 延拓

取融合场 $E$ 在原点。另两个自旋的时间均为 $T$，同一条横轴的坐标为 $h+1,h-1$。以 $C(T,h)$ 记 $E$ 与这个去均值自旋对的相关函数。OS 能动量满足 $H\ge |P_{\rm space}|$，故 $C$ 在 $\operatorname{Re}T>|\operatorname{Im}h|$ 联合全纯。具体地，在两个半空间各留正时间 $u$，剩余平移的谱乘子是 $\exp[-(T-2u)H+ihP_1]$。取 $2u=\operatorname{Re}T-|\operatorname{Im}h|$ 时，该乘子是收缩。融合场向量的范数为 $\sqrt b(2u)^{-2\Delta}$；去均值双自旋向量的范数至多 $\sqrt2 A(2u)^{-2\Delta}$，因为 Lebowitz 上界中余下两项的每条跨镜面边都至少长 $2u$。因而
$$
 |C(T,h)|\le \sqrt{2b}A\,(\operatorname{Re}T-|\operatorname{Im}h|)^{-4\Delta}.
$$
全纯性可在每个内点取更小的固定 $u$，用正的谱衰减逐阶求导。这里两种 OS 向量只需四点二次型。

令 $T=\operatorname{sech}v,\ h=\tanh v$。对实 $v$，两条由原点连出的边正交，且长度满足 $r_+/r_-=e^v,\ r_+r_-=2/\cosh v$。于是
$$
 J(v,0):=J_v(0)=(2/\cosh v)^{2\Delta}\, C(\operatorname{sech}v,\tanh v).
$$
对 $v=x+iy,\ |y|<\pi/2$，有
$$
 \operatorname{Re}T-|\operatorname{Im}h|=\frac{\cos y}{\cosh x+|\sin y|}>0 .
$$
故此式给整个开带的全纯延拓，幂取实轴上为正的支。在 $|y|\le\alpha$ 上，$|J(x+iy,0)|\le C_{\Delta,\alpha} A\sqrt b\, e^{2\Delta|x|}$。对 $e^{-v^2/2}J(v,0)$ 作 Fourier 变换，在 $\xi>0$ 时把积分线移至 $\operatorname{Im}v=-\alpha$，在 $\xi<0$ 时取 $+\alpha$。由 $P=2A^2-J$ 和归一化 Gaussian 的变换即得式（1）。

## 径向谱的代价

对 $R>0$，将式（1）在 $|\xi|\ge R$ 积分。每个 $|\eta|\ge R$ 的频率经 Gaussian 卷积后至少一半质量仍在该集合，因此
$$
 \mu_0(\{|\eta|\ge R\})
 \le 2\nu_-(\mathbb R)+4A^2\Pr(|Z|\ge R)
       +C_{\Delta,\alpha}A\sqrt b\,e^{-\alpha R},\qquad Z\sim N(0,1). \tag{2}
$$
这里 $\nu_-(\mathbb R)\le [P(0,1)-b_0(0)]/2$，因为 $\sup_{j\ge0}|L_{4j+2}(0)|=1/2$。式（1）还保留了取负号谱的频率位置，比只使用其总质量的式（2）更强。

对每个 $0<s<\pi/2$，$\nu_+$ 与 $\nu_-$ 的 $\cosh(s\xi)$ 矩同时有限或同时发散。取 $s<\alpha<\pi/2$，式（1）使两者卷积的差绝对可积于该权重；正测度与 $\gamma$ 卷积恰将其 $\cosh(s\xi)$ 矩乘 $e^{s^2/2}$。当这些矩有限时，实轴 Fourier 恒等式向虚轴延拓（在边界用支配收敛），给出
$$
 \int[\cosh(s\xi)-1]\,d\nu_+
 -\int[\cosh(s\xi)-1]\,d\nu_-=J(0,0)-J(is,0).                    \tag{3}
$$
因此只要 $\ell=2\bmod 4$ 的补偿谱消失，标量谱便具有所有 $s<\pi/2$ 的指数矩，即使仍有其他角动量。特别在角依赖全部消失时，$\nu_+=\mu_0,\nu_-=0$ 且 $J(0,0)=b$，于是
$$
 \int[\cosh(s\xi)-1]\,d\mu_0
 \le b+\sqrt{2b}A\,\frac{(2\cos s)^{2\Delta}}{(1-\sin s)^{4\Delta}},
 \qquad 0<s<\pi/2 .                                                \tag{4}
$$
上界直接取自 $v=is$ 的 OS 范数。它控制剩余标量缺陷的全部高阶伸缩矩，仍允许标量谱在非零频率有质量。

式（4）还给出端点指数。对 $R\ge2$ 取 $s=\pi/2-1/R$，用 $\cosh(sR)-1\ge c e^{sR}$、$\cos s\asymp R^{-1}$ 与 $1-\sin s\asymp R^{-2}$，有
$$
 \mu_0(\{|\xi|\ge R\})\le C_\Delta
      [b+A\sqrt b\,R^{6\Delta}]\,e^{-\pi R/2}
$$
（角依赖消失时）。零频原子不进入这个估计。
