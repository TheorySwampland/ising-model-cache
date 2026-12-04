# 从一个小胞的四点读到两端的真实有限场变化

在任一有限零场铁磁 Ising 图取三个非负线性磁量 $A,B,X$，令 $V_X=E X^2>0$，$C_A=E[AX]$、$C_B=E[BX]$。以下只写 $C_A C_B>0$ 的情形；没有连接的项可丢去。令 $y$ 为 $\mathcal Z_X(z)=E e^{zX}$ 的首个正虚零点高度，$\rho_X=2/(V_Xy^2)$，$D=-\kappa_{4,0}$。用
$$
 p=\frac{D(A,B,X,X)}{2C_A C_B}\in[0,1]
$$
记录零场两点加键响应中的接通份额。对 $a,b$ 为实际站且 $A=\sigma_a,B=\sigma_b$ 时，它就是从两站向同一窗 $X$ 独立取伙伴后，两份有源电流并图四标同通的概率。对实剂量 $t\ge0$，定义
$$
 L(t)=E[AB]-\operatorname{Cov}_{tX}(A,B),\qquad
 H(t)=E_{tX}[AB]-E[AB].
$$
对 $0<t\le y/2$ 有共同的绝对常数 $c$ 使
$$
 \begin{split}
 L(t)&\ge c t^2 C_A C_B\,
       \frac{p}{[1+\log(1/p)]^2},\\
 H(t)&\ge c t^2 C_A C_B\,
       \frac{1-p}{[1+\log(1/(1-p))]^2}.                            \tag{1}
 \end{split}
$$
端值为零的分子一律取零。两项分别保留连通二点损失和未经截断的双自旋响应。它们各自随 $t$ 单调增加，其和恰为 $E_{tX}A\,E_{tX}B$。因此 (1) 对任意更强剂量仍可在右边用 $y/2$。所用磁源、窗口及两端无需相接，常数不受其中距离影响。

## 虚轴上的两个非负系数列

置 $m_A(z)=E_{zX}A$。对每个非负 $A$，混合 Lee–Yang 表示给
$$
 \frac{m_A(iw)}{iw C_A}=\int (1-vw^2)^{-1}d\nu_A(v),\qquad
        \operatorname{supp}\nu_A\subset[0,y^{-2}],\quad\int d\nu_A=1 ,
$$
式中末项表示总质量一。定义
$$
 -L(iw)=\operatorname{Cov}_{iwX}(A,B)-E[AB],\qquad
 -H(iw)=E[AB]-E_{iwX}[AB].
$$
二者都在 $w^2$ 上有非负实幂级数。第一项来自所有偶阶截断的交替号。对第二项，先取 $A=\sigma_a,B=\sigma_b$，它等于 $-\log \mathcal Z_X(iw)$ 对铁磁键 $J_{ab}$ 的导数（可先以零强度添加此键）。删去同站的常数项；逐阶有号 Ursell 增键单调即给正系数。对正磁量逐对求和。两级数相加准确等于 $[m_A(iw)/i][m_B(iw)/i]$，故对于任一项的 $w^{2j}$ 系数 $a_j$ 都有
$$
 0\le a_j\le j C_A C_B y^{-2(j-1)},\quad j\ge1;\qquad
 a_1=C_A C_B p\ \ \text{或}\ \ C_A C_B(1-p).                      \tag{2}
$$
最后两个一阶值亦可直接由零场四点及两种交叉配对得到。解析恒等式只在首零点内使用。[混合磁响应的正谱表示](../../critical-3d-ising-conformal-limit-phase-2-session-4/work/mixed-source-response.md) · [Camia–Jiang–Newman 订正后的逐键定理 1](https://arxiv.org/html/2611.09151v1)

在实轴，GHS 与 GKS 分别使 $L,H$ 非负非减。把其中一项写为 $t^2 C_A C_B f(x)$，实外场剂量取 $t\sqrt x,\ 0\le x\le1$。由 (2) 得 $f'(0)=p_0$，$p_0$ 为对应的 $p$ 或 $1-p$，且在 $[0,1]$ 截到 $n$ 次的多项式 $P_n$ 的余差至多 $C(n+1)4^{-n}$。Markov 的区间多项式不等式给 $p_0=|P_n'(0)|\le2n^2\|P_n\|_\infty\le2n^2[f(1)+C(n+1)4^{-n}]$。取 $n=\lceil K[1+\log(1/p_0)]\rceil$、$K$ 固定足够大，得 (1)。例如对每个固定 $\epsilon>0$，若取 $t^2/y^2\le\frac14p_0^\epsilon$，余差可保留 $(t^2/y^2)^n$，于是只需依 $\epsilon$ 的固定 $n$。此时相应的 (1) 不需再除对数平方。

在未加虚场的源图上，(2) 还能控制稀有的实际删域损失。按 $G(A,B)$ 取两端，并抽其有源加真空的完整分量 $K$。$G(A,B)=0$ 的项不取样。令 $U_K=V_X-G_{H-K}(X,X)$。对 $w=y/2$，有
$$
 G(A,B) E^{AB,0}[\exp(w^2 U_K)-1]
      \le C w^2 C_A C_B .                                           \tag{3}
$$
删除和撤正源逐阶缩小 $-\log\mathcal Z_X(iw)$ 的系数，故 $[\mathcal Z_{H-K}(iw)/\mathcal Z_H(iw)]^2\ge e^{w^2 U_K}$。其在 $K$ 上的平均乘 $G(A,B)$ 等于 $\operatorname{Cov}_{iwX}(A,B)$。用 (2) 求和即得 (3)。这里预指定的 $A,B$ 可以是远站，(3) 保留二者各自到 $X$ 的磁腿，在稀有删孔上没有除以整窗四阶。[原有源分量的虚场删除与首零点 (1)–(3)](root-collision-zero-spectrum.md)

## 原四磁端在胞外时的用途

在正则平方边际取小胞 $Q$，$X=M_Q$、$V_Q=E X^2$、$d_Q=-\kappa_4(X)/V_Q^2$、$\rho_Q=2/(V_Q y^2)$。外站 $a,b$ 可分别预定，或用两个非负的远处体源。三远腿定理给 $p\ge c d_Q$。因而取**同一正实场** $t=y/2$，在该宿主有逐外端估计
$$
 G(A,B)-\operatorname{Cov}_{tX}(A,B)
    \ \ge\ \frac{c d_Q}{\rho_Q[1+\log_+(1/d_Q)]^2}\,
                   \frac{G(A,X)G(B,X)}{V_Q}.                       \tag{4}
$$
普通场剂量 $t^2 V_Q$ 在这里可达 $1/(2\rho_Q)$。若宏观外端均距胞为 $O(R)$ 且相应两点为 $h_R$ 阶，则右侧除以 $G(A,B)$ 是 $h_R/h_r$ 乘所示四阶系数（对格站），保留了一份真实小胞磁势。首零点分散时可接收比固定方差单位场更大的放大量。$t^2V_Q=d_Q^\epsilon/(2\rho_Q)$ 也可用同一宿主把真实响应下盖成零场斜率乘 $c_\epsilon t^2$。[三条独立远腿 (2)](two-remote-magnetic-ends.md#保留三条实际远腿)

这项供应可以直接在物理分量上测量。给局部 $tX$ 场的一份真正单色电流删掉虚拟场边，记所有带标物理分量的站集为 $Y_t$。再独立取上述远端 $AB+0$ 完整根 $K$。其实际接触概率满足
$$
 \Pr(Y_t\cap K\ne\varnothing)
           \ge \frac{G(A,B)-\operatorname{Cov}_{tX}(A,B)}{2G(A,B)} .   \tag{5}
$$
给定 $K$，先揭一份局部场的零源参照中所有碰到 $K$ 的中性分量，记它们的并为 $C(K)$（含 $K$）。有场避开率为 $E_0\exp[-W(t;C(K))]\le e^{-W(t;K)}$，因为 $W$ 是删域前后相对于零场的对数磁压差，随删区增加。对远端根，$\operatorname{Cov}_{tX}(A,B)=G(A,B)E_K e^{-2W(t;K)}$。由 $1-e^{-v}\ge(1-e^{-2v})/2$ 即得 (5)。固定 $R,r,t$ 耗尽自由宿主，有限窗特征函数的零点及真实场压差可送到无限态；根先限于大盒再用原逃逸上盖。[全剂量有场试验与确定障碍](field-current-sampling.md#任意正场下全部带标分量的命中只用一枚普通本色根定价)

(5) 的场标落在 $Q$，而带标分量可以走到 $Q$ 外。它没有把实际共站计入 $Q$，不同胞的场图也并非同一份零场两根。进入内部匹配仍需对命中位置及共同宿主作物理传递。对近邻键的温度响应可改用 (1) 的第二行；把非负热键权求和后，函数 $x/[1+\log(1/x)]^2$ 在 $[0,1]$ 上递增凸，故整组键只付加权平均分离率的同一对数费用。
