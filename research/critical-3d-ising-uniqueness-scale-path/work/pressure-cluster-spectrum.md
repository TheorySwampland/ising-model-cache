# 直接由磁场切线的压力读取同一份 FK 几何的质量指数

取实际磁场切线 $X$，并在其原格距实现列上取**任意**与原自由 FK 簇测度的联合极限。对一枚非零、非负、紧支光滑窗 $f$，令 $u_1\ge u_2\ge\cdots$ 为同一几何中簇在该窗的正质量（不足补零），$N(x)=\#\{i:u_i>x\}$。以下的几何量都保留原 FK 权重。若磁场离散或连续自相似，$b>1$ 倍的窗口磁化按 $b^\kappa$ 伸缩，$p_X(1)<\infty$ 且 $1<q=3/\kappa<2$，则对几乎每份联合极限几何，
$$
  c x^{-q}\le N(x)\le C x^{-q}\quad(x\downarrow0),\qquad
  u_j\asymp j^{-1/q},\qquad \sum_{u_i\le x}u_i^2\asymp x^{2-q}.     \tag{1}
$$
常数可以取为确定数，起始阈值容许依赖样本。相应的白噪声及非局部高斯余项均为零。给定几何后，原磁化的密度在整个实轴严格为正，且有整函数延拓；实尾满足 $-\log\Pr_{\rm col}(X(f)>v)\asymp v^{q/(q-1)}$。这里仅假设**磁场边缘律**的伸缩与体压，未假设 FK 记录本身具有伸缩律、单臂概率有尺度上界或原点簇体积有正则变化。相邻单元已从[单臂输入](../../critical-3d-ising-uniqueness-fk-geometry/work/one-arm-rank.md)导出同阶排序，从[原点簇方程与自由单臂界](../../critical-3d-ising-uniqueness-fk-geometry/work/small-cluster-spectrum.md)导出带精确系数的空间谱；本节的输入与二者不同。

## 同一尺度的实压力和质量带

按[原格 FK 删簇与排序](deterministic-tail.md)，给定几何后原窗律是独立公平颜色和 $\sum_i\varepsilon_i u_i$ 加可独立的中心高斯余项，余项方差 $D(f,f)$ 为确定数。于是
$$
  L_\omega(t)=\log E_{\rm col}e^{tX(f)}
       =D(f,f)t^2/2+\sum_i \log\cosh(tu_i).
$$
[有限压齐次场的真实磁压](bulk-magnetic-profile.md)给 $\Lambda_X(tf)\le C_f t^q$ 于 $t\ge1$；离散情形相位紧，仅改变常数。Jensen 给 $E_{\rm FK}L_\omega(t)\le\Lambda_X(tf)$，故 $D(f,f)=0$；用正包络或可数非负局部测试及极化也消去整场的独立高斯余项。由[给定真正簇颜色的原格下界 (4) 与集中估计 (6)](../../critical-3d-ising-uniqueness-fk-geometry/work/quenched-window-tail.md)，几乎处处于充分大 $t$ 有
$$
            c_f t^q\le L_\omega(t)\le C_f t^q .                        \tag{2}
$$
具体地，在该下界中取 $d=2\kappa-3$：二点自相似给归一窗在边长 $s$ 的二次质量 $\asymp s^{2\kappa}$，所以每个固定小二幂 $s$ 的原格磁化率比下极限 $\ge c s^d$。球盒比及固定光滑窗方差比较保证 $c$ 与 $s$ 无关。原证明只在窗有正下界的内盒排格，故适用各个 $f$；或在 $f$ 的平台中嵌入一枚缩小的正参考窗，逐簇质量及 $\log\cosh$ 单调。对于上界，集中 (6) 在联合极限中给 $|L_\omega(t)-E L_\omega(t)|=O_{\omega,f}(t\log(2+t))$，见[整数强度及插值](../../critical-3d-ising-uniqueness-fk-geometry/work/color-pressure-rank.md)。$q>1$ 足以吸收这个误差。

从 (2) 直接读出一个窄质量区间。$\log\cosh z\asymp\min(z^2,|z|)$。令 $x=1/t$，固定 $K>1$。$u_i<x/K$ 的总压力贡献至多 $C K^{-2} L_\omega(Kt)$，$u_i>Kx$ 的贡献至多 $C K L_\omega(t/K)$。由 $1<q<2$，二者之和对于足够大的固定 $K$ 至多 $c_f t^q/2$。故中间 $[x/K,Kx]$ 必有 $\ge c_K x^{-q}$ 枚质量，而 $N(x)\le L_\omega(1/x)/\log\cosh 1$。平移阈值的固定倍率给出 (1) 的计数和排序。平方质量的上盖由 $x^2 L_\omega(1/x)$ 给出，下盖只数 $[x/K^2,x]$ 中的这些簇。此论证没有从两侧幂界推断排序存在精确渐近常数。

对每个典型几何，在 $[1/(K^2|t|),1/|t|]$ 的质量用 $|\cos(tu_i)|\le e^{-c(tu_i)^2}$，余因子用一上盖。得到给定几何的特征函数 $|\phi_\omega(t)|\le e^{-c'|t|^q}$ 于充分大的 $|t|$，因而实密度可整延拓。严格正性可在固定样本上证明。依质量排名奇偶各分一组，两组依然具有 (1) 的排序幂界和整密度。平方可和、一次和发散且质量趋零的一个独立符号和有全实支撑：在任一小区间内用充分长的有限符号和逐步逼近目标（逐步减小误差的贪心法最终进入任意误差带），再把剩余符号尾方差取到足够小，由 Chebyshev 留下正的击中概率。两组给独立和，一组连续非负密度在某非空区间严格正，另一组在其任意平移像的开区间有正概率。卷积便在每一个实数处严格正。尾费上盖来自 (2) 的原几何尾下界，或对 $e^{tX(f)}$ 作 Paley–Zygmund；尾费下盖由 Chernoff。

## 只有尺度复返时的几何指数

取原切线集上的二倍归一伸缩不变遍历概率 $\pi$，要求该分量体积磁压几乎处处有限，且其[二点增长指数](recurrent-pressure-tail.md)为 $0<d<2$，令 $q=6/(3+d)$。对 $\pi$ 几乎每条磁场律、该律的**每一个**联合 FK 切线，几乎每份几何有
$$
   N(x)=x^{-q+o(1)},\qquad u_j=j^{-1/q+o(1)},\qquad
   -\log\Pr_{\rm col}(X(f)>v)=v^{q/(q-1)+o(1)}.                      \tag{3}
$$
量词对每个预定窗成立，可对可数窗族同时实现。该分量允许不同磁场律沿尺度流运动。证明用同一典型场的 $\Lambda_X(tf)=t^{q+o(1)}$，以及二点位移球质量 $H(s)=s^{d+o(1)}$。前者及几何集中给 $D=0$ 和 $L_\omega(t)\le t^{q+o(1)}$；对每个小 $\eta>0$，后者让上述原 FK 尾下界以 $d+\eta<2$ 作输入，故 $L_\omega(t)\ge c_\eta t^{6/(3+d+\eta)}$。取可数 $\eta\downarrow0$，得到 $L_\omega(t)=t^{q+o(1)}$。

在质量带证明中改取 $K=t^\epsilon$，$0<\epsilon<1$。两端压力至多 $t^{q-\epsilon(2-q)+o(1)}+t^{q-\epsilon(q-1)+o(1)}$，中间每项至多 $K$，故 $N(t^{-1-\epsilon}/2)\ge t^{q-\epsilon+o(1)}$。又 $N(1/t)\le t^{q+o(1)}$。令 $\epsilon\downarrow0$，给出 (3) 的前两式。后式由条件实磁压幂指数和 Chernoff、Paley–Zygmund（$L_\omega(2t)\le4L_\omega(t)$）得到。两组交错排序仍有同一对数指数。对任何 $1<q_0<q$，取全部 $j\ge |t|^{q+\epsilon}$ 时 $|tu_j|\le1$，其中首个同比例秩段的平方质量乘 $t^2$ 至少为 $|t|^{q+\epsilon(1-2/q)+o(1)}$；取足够小的 $\epsilon$，条件特征函数即被 $e^{-|t|^{q_0}}$ 上盖。与前节相同，给定实际几何的密度仍处处严格正且可整延拓。这条结论用有限压复返及原 FK 下界，未将运动的几何轨道视为一个不变几何律。

(1)、(3) 比较了同一磁分支在不同原格距实现时的空间簇读数；两种指数不同的分量给出几乎处处互斥的排序指数。这里先沿任一给定原格距列取联合几何极限，再送质量阈值到零。全格距是否选择同一磁分量仍待证明。
