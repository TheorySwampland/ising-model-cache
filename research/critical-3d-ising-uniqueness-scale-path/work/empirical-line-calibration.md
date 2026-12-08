# 三条原磁窗的二值检验不需预先标定任何方差

取[坐标半轴上两条布朗磁化行](line-magnetization.md)，间距 $w=\lceil r\rceil$、各长 $n$。用 $m_j^{(i)}$ 表示在第 $i=1,2$ 行第 $j$ 个位置的**未归一化**参考磁化 $\sum_x\psi((x-jwe_i)/r)\sigma_x$，$t_i=\sum_{j=1}^n m_j^{(i)}$。在第一行取 $k=\lfloor(\log n)^2\rfloor$、$\ell=\lfloor n/k\rfloor$，$J_1,\ldots,J_k$ 为依序 $\ell$ 个窗的完整段。置
$$
 H=\sum_{j=1}^n(m_j^{(1)})^2,\qquad
 B=\sum_{p=1}^k\left(\sum_{j\in J_p}m_j^{(1)}\right)^2 .
$$
中央原磁化 $m_0=\sum_x\psi(x/r)\sigma_x$，真实 Binder 缺口 $d_r=3-E(b_r m_0)^4$。对**全部**足够大的内半径，同一确定几何、同一算式的一个比特
$$
            E_n=\{8(t_1^2+t_2^2)H>n\,m_0^2 B\}
$$
满足
$$
     d_r/1024-e_n
        \ \le\ 2\sqrt2/3-P(E_n)
        \ \le\ 3d_r/1024+e_n,\qquad
 e_n=C(\log n)^{-1/12}[\log\log(n+3)]^{1/6} .                       \tag{1}
$$
所有读入的磁窗都非负。判定只使用次数、加法、乘法和一次大小比较；无需输入 $b_r$、行协方差、其它未知矩或试选系数。几何布局可以在选起点前固定。

更一般，$A$ 为任意位置、边长 $a=o(nw)$ 的原自旋立方，其内某个实线性磁窗原始读数为 $m_f$（可变号）。对任意 $\lambda>0$ 改取事件
$$
          E_n(f,\lambda)=\{(t_1^2+t_2^2)H>2\lambda n m_f^2 B\}.
$$
令 $h=\exp[-\lambda(b_r m_f)^2]$、$\eta=(a+w)/(nw)+1/\log n$。则在整串微观自旋上有未归一误差
$$
 E\left|P(E_n(f,\lambda)\mid\sigma_A)-h\right|
      \le C\left[\sqrt\eta\log(e/\sqrt\eta)\right]^{1/6}              \tag{2}
$$
于小 $\eta$ 成立，常数与 $m_f,\lambda$ 无关。若 $Eh$ 有正下界，事件在 $A$ 中生成的条件律与 $h\,\operatorname{Law}(\sigma_A)/(Eh)$ 在总变差中相距至多 (2) 乘 $C/(Eh)$。在参考窗检验中 $\lambda=1/16$ 和 $Eh\ge e^{-1/16}$，只需选 $a=O(w)$。在一般情形也可先选择任意 $A$，再选择依赖于该 $A$ 全部自旋的实值 $m_f$；同一实分析估计对这种阈值仍然成立。

## 同一行提供两份经验方差

写 $v=v_r(n)$。在证明中使用原格校准以计算误差，$S=b_r^2 H/n$、$D=b_r^2 B/(nv)$。对单窗及非负大段都用原零场的[平方磁化四点上盖 (2)](projective-spin-law.md)。行中两个相距 $j$ 的归一窗有协方差 $O((1+j)^{-1})$，平方可和，所以 $ES=1$、$\|S-1\|_2\le C/\sqrt n$。令 $Z_p=b_r\sum_{j\in J_p}m_j^{(1)}/\sqrt{nv}$。其每段方差至多 $1/k$，所有段间协方差非负、双和至多一。因此
$$
 \operatorname{Var}D \le 2\sum_{p,q}\operatorname{Cov}(Z_p,Z_q)^2
       \le 2/k,\qquad
 ED=\frac{k\ell v_r(\ell)}{nv}=1+O\!\left(\frac{\log k}{\log n}+\frac{k}{n}\right).
$$
后一式用[行方差的统一二倍增量界](line-magnetization.md)。于是 $\|D-1\|_2\le C\log\log(n+3)/\log n$。对 $S,D$ 为零或离一超过 $1/2$ 的情形以这两个界平方支付即可，(1) 的原比特在此仍按开头的不等式判定。

## 条件均匀分布的速率

先用真方差写 $G_i=b_r t_i/\sqrt{nv}$，$U=\exp[-(G_1^2+G_2^2)/2]$。给定 $A$ 后的联合特征函数 $\phi_A(\xi)$ 满足
$$
 E\left|\phi_A(\xi)-e^{-|\xi|^2/2}\right|
       \le C\sqrt\eta\,(|\xi|+|\xi|^2+|\xi|^3),\qquad \xi\in\mathbb R^2 .             \tag{3}
$$
[整盒自旋的条件预测界 (3)](conditional-line-magnetization.md)给 $C|\xi|\sqrt\eta$ 的有、无条件差。无条件时用[布朗极限证明的 $k$ 段](line-magnetization.md)：每行舍去余点的归一 $L^2$ 至多 $\sqrt{k/n}$，两行内及两行间的分离费用至多 $C|\xi|^2[\log k/\log n+k/n+1/\log n]$。相比同方差独立高斯段，将每项特征函数展开到二阶，第三绝对矩之和 $O(k^{-1/2})$ 给 $C|\xi|^3/\sqrt k$。各行独立段的总方差与一的差为上述 $|ED-1|$，故所有项被 (3) 支付。误差允许在大频率超过一。

设 $d=\sqrt\eta$。对二维圆盘半径 $0\le R\le M$，将扩大或缩小 $\epsilon$ 的圆盘与半径 $\epsilon$ 的光滑概率核卷积，上下夹住圆盘指标。各圆盘的 Fourier 变换绝对值至多 $C(M+1)^2$。取所有半径的上确界、再期望，(3) 与核变换的快衰减给两侧误差 $C(M+1)^2d\,\epsilon^{-5}$。高斯半径有一致有界的密度，圆盘移动的费用 $C\epsilon$，$R<\epsilon$ 时亦成立。更大半径合计的误差由 $P(|G|>M)$ 和标准高斯尾上盖，其无条件期望为 $Ce^{-cM^2}$，因两行均为方差一的归一非负源、GHS 给次高斯尾。取 $M=C_0\sqrt{\log(e/d)}$、$\epsilon=[d\log(e/d)]^{1/6}$。由单调连续变换（圆盘边界原子用左右极限比较），即得
$$
       E\sup_{0\le u\le1}|P(U\le u\mid\sigma_A)-u|
                         \le C [d\log(e/d)]^{1/6}.                    \tag{4}
$$

在 $S,D$ 的正常范围，实际比特等价于 $\widehat U<\widehat h$，其中 $\widehat U=U^{1/D}=\exp[-(t_1^2+t_2^2)/(2B)]$，$\widehat h=h^{1/S}=\exp[-\lambda n m_f^2/H]$。在 $1/2\le x\le 2$ 上，对所有 $0\le z\le1$，$|\partial_x z^{1/x}|\le C$。在例外集任意将所需变量补为 $[0,1]$ 中的值，以其概率支付原比特的可能差异。因而 $E|\widehat U-U|+E|\widehat h-h|\le C\log\log(n+3)/\log n$。在 (4) 中用已知自旋决定的阈值 $h\pm e$ 夹逼；替换导致误判的概率至多为 (4) 的两倍加 $2e+C\log\log(n+3)/(e\log n)$。取 $e=[\log\log(n+3)/\log n]^{1/2}$，小于 (2) 的上盖。由此得到条件似然的 (2) 及其归一推论。最后将 $\lambda=1/16$ 代入[正源缺口与二次磁化权重的双边界](common-magnetic-reference.md)，即得 (1)。

这种实验还比较一般内探针。取任意两个起始半径序列，同一算法测定 $P(E_n(f,\lambda))$，$n$ 任意趋无穷。若在一个正强度开区间内的稠密 $\lambda$ 及一个可数稠密测试族上，两端每项概率差都趋零，则沿任何共同收敛子列有相同的标量 $E e^{-\lambda X(f)^2}$。Laplace 唯一性、原自旋翻转及 Cramér–Wold 给相同的全场与全部混合矩。不同内尺度的这些裸自旋概率是否实际趋同，仍须在原模型上判定。
