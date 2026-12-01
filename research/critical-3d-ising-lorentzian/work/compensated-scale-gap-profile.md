# 严格平方可积锚的漂移门槛与同一正核对照

先考虑以下原模型表象。若全部磁化切向高斯，则对每个到格距一直具有统一幂 $b<3/2$ 的真实平方可积过去锚，其每份联立极限均有非零正四点

$$
          U(f_1,f_2,f_3,f_4)
             =\int\prod_{\ell=1}^4 (C*f_\ell)(z_\ell)\,
                        V(dz_1\cdots dz_4),\qquad V\ge0,             \tag{1}
$$

其中 $C$ 是同一个锚的二点，$V$ 共同平移不变。**在 (1) 下，$p_*<6/5$ 的全高斯反设矛盾，$p_*=6/5$ 时实际二进时间的 $3/5$ 必须给相同的 Newton 磁核与首阶局域星。** 本单元四叶分析给出的局部正性和向后四点界也单独推出这两个结论，见 (4) 后的低通论证。对任意 $p_*<3/2$，若实测的长记录间四点跌落小于 (3) 的预算，矛盾仍成立。(3a) 定量控制整个容许区间的二点偏离、顶点尺度漂移与同前缀 Binder 跌落。在 $6/5\le p_*<3/2$ 内，后文以同一份正 Yukawa 协方差与同一份四线性正核同时实现 (1) 和双尺度小盒比较，确定这些输入可排除的范围。[四根合并项及 DSS 检验](four-root-trace-residue.md) · [严格记录的 $6/5$ 结论](strict-record-gap-drift.md)

## 同一批长间隔要支付的原四点跌落

记 $h_j$ 为边长 $2^j$ 的原格块平均磁化方差，$T_j$ 为该平均的负四阶累积量，$d_j=T_j/h_j^2$。写

$$
 x_j=\tfrac32j+\log_2h_j,\quad y_j=\log_2d_j,\quad
 z_j=2x_j-y_j,\quad \alpha=\limsup_jx_j/j=\tfrac32-p_*>0 .
$$

所有相邻增量有界，$y_j\le C$。固定 $0<\delta<\alpha$，取 $x_j-\delta j$ 的前缀最大纪录 $\mathcal G_\delta$。可取无界末端 $N\in\mathcal G_\delta$ 使 $x_N/N\to\alpha$。每枚纪录均为到格距的真正严格平方锚。若 $t<s$ 为相邻纪录，$\delta(s-t)\le x_s-x_t\le\delta(s-t)+O(1)$。由 (1) 的共同体积下界，在每个带纪录标记的真实极限锚 $\omega$，

$$
          \sup_{m\ge1}\lim_{j\to\omega}(z_{j+m}-z_j)<\infty .       \tag{2}
$$

确实，一份宽度 $D=2^m$ 的概率磁源的势，在大盒深处对任意有界相对位移均至少为 $c H_\omega(D)$，后者是归一格块平均的方差。$V$ 的一个有界相对坐标集有正质量，再乘共同中心的 $cD^3$ 体积，与实际 $U(F_D^4)\le C H_\omega(D)^2\lim d_{j+m}/d_j$ 比较即得 (2)。先固定 $m$ 取原格极限，常数可依 $\omega$。[一般径向磁核的大窗下界](stieltjes-four-leg-growth.md#正顶点所需的远磁质量)

对这些 $N$，按 $[0,N)$ 的均匀时间取平稳子极限，保留所有相邻增量及纪录指示。记

$$
 \begin{split}
 b_M(N)&=\frac1N\sum_{s-t>M}(s-t),\\
 L_M(N)&=\frac1N\sum_{s-t>M}(y_t-y_s)_+ ,
 \end{split}
$$

两和均按 $0\le t<s\le N$ 间的相邻真纪录。沿进一步子列可使每个整数 $M$ 的两读数收敛，再令 $M\to\infty$；极限记为 $b_\infty,L_\infty$。全高斯及 (1) 要求

$$
               L_\infty\ge 2\alpha-2\delta b_\infty,\qquad
               b_\infty\le\frac{1/2-\alpha}{1/2-\delta}.            \tag{3}
$$

给出估计的时间次序。长度 $\le M$ 的全部纪录段可由到该点前后 $M$ 个真的二元标记判断。$M\to\infty$ 后，只留下能反复返回纪录的遍历分量，在这些分量 (2) 迫使平均 $\Delta z\le0$。其余整段满足 $z_s-z_t\le2\delta(s-t)+(y_t-y_s)_++O(1)$，每个长段一次付常数，总费用 $\le CN/M$。全段 $z_N-z_0\ge2x_N-O(1)$ 给第一项。长段的平均 $\Delta x$ 趋于 $\delta$，其余分量的平均 $\Delta x\le1/2$ 由滑动红外给出，故得第二项。同一实际前缀还须在可反复返回纪录的部分，以正的 $\Delta y$ 总量至少支付 $2(\alpha-\delta b_\infty)$ 的平均费用。这部分来自 $\Delta y=2\Delta x-\Delta z$，并非一种宏观正 Binder 下界。

于是任一 $\delta$ 和一列上述 $N$，只要长间隔中原 Binder 的对数跌落小于 (3)，全高斯就被排除。这适用于全部 $p_*<3/2$；例如沿该前缀 $\sum_{j<N}|\log d_{j+1}-\log d_j|=o(N)$ 即足够。若只用无迹平方在原格给出的 $d_s/h_s\ge c_\delta d_t/h_t$，则 $L_\infty\le(3/2-\delta)b_\infty$。同 (3) 合并再令 $\delta\downarrow0$，得 $p_*\ge6/5$。这一步的每笔四点损失都始于一枚真 SQ 记录，不需只在个别的高斯切向比较另一个磁核。[原模型从小尺度到任意大尺度的未截断比较 (8)](traceless-small-box-recursion.md#原四点的全尺度比较与空间支撑)

## 所有严格指数下的顶点相对维数

固定 $0<\delta_0<\alpha$，先选 $N\in\mathcal G_{\delta_0}$、$x_N/N\to\alpha$。它们也属于每个 $\mathcal G_\delta$，$0<\delta\le\delta_0$。用同一列 $N$ 同时记录 $\delta_l\downarrow0$ 的所有二元标记和实际归一 $C_j,U_j$。后两者在紧窗的质量由方差及四槽 Hölder 控制。每槽的固定立方体边界在正的共同平移不变极限中为零质量，可先将全部坐标共同平移再对位移作 Lebesgue 平均验证。因此精确宽块读数和原尺度变换都保留于联立极限。令 $E_l$ 为某个整数平移见到 $\mathcal G_{\delta_l}$ 纪录的事件，$E_l$ 随 $l$ 递增，$b_l=1-P(E_l)$。相邻长间隔端点的原格小盒比较及 (2) 给

$$
 \int_{E_l^c}\Delta x=\delta_l b_l,\qquad
 \int_{E_l^c}\Delta y\ge(\delta_l-3/2)b_l,\qquad
 \int_{E_l}\Delta z\le0 .
$$

令 $E=\bigcup_l E_l$，定义三个非负的尺度量

$$
 a=\int_E(1/2-\Delta x),\qquad k=-\int_E\Delta z,\qquad
 \rho=-\int\Delta y=-\lim_N y_N/N.
$$

首项的非负性来自每个原切核的 $H_C(2)\le1/2$。$\int_{E^c}\Delta x=0$ 给 $P(E)=2\alpha+2a$，且 $\int_E\Delta y=2\alpha+k$。把 $\int_{E^c}\Delta y\ge-(3/2)P(E^c)$ 代入，得同一份真实前缀的余量

$$
                  3a+k+\rho\le5p_*-6 .                              \tag{3a}
$$

其中 $k$ 还能直接从四腿顶点的相对位置读取。取 $E$ 中一份遍历分量，记其期望为 $\mathbb E_0$。首阶表象先在实际的纪录时刻成立，尺度变换使它在该纪录的一切整数平移也成立。写 $L$ 为当前磁协方差的逆 Stieltjes 算子。对紧光滑 $g$ 已有 $Lg\in\mathcal A$、$C*Lg=g$；$\mathcal A$ 的范数是各单位盒上确界的和。(1) 的非负紧测试可用极限扩至非负 $\mathcal A$ 测试，得到 $\int\prod(C*|Lg_i|)\,dV<\infty$。于是紧截 $Lg_i$ 后用此积支配，可直接取 $V(g_1\otimes\cdots\otimes g_4)=U(Lg_1,\ldots,Lg_4)$。这使 $V$ 在原 $(C,U)$ 上唯一且可测。可测性也可在非零动量由 $\widehat C$ 的 Gaussian 磨光读出 $1/\widehat C$、再作有限空间截断验证。[逆谱测试的单位盒范数及 $CLg=g$](irregular-wick-amputation.md#非齐次截肢在大窗中的增长)

以第一根位置作共同中心，写 $V_\omega=dz_1\,\nu_\omega(dw)$，$w=(z_2-z_1,z_3-z_1,z_4-z_1)$。$\nu_\omega$ 是非零、局部有限的正测度。同一原宽块的归一给 $U_\omega((\mathbf f)_2)=H_C(2)^2 2^{\Delta y}U_{\mathsf T\omega}(\mathbf f)$。每条磁腿满足 $(C_\omega*f_2)(2x)=H_C(2)(C_{\mathsf T\omega}*f)(x)$。代入并积掉公共中心，得

$$
            \nu_{\mathsf T\omega}(A)=2^{\Delta z}\nu_\omega(2A).
$$

对原点任一相对球 $B_r$，平稳性给 $P(\nu(B_r)>0)=P(\nu(B_{2r})>0)$。令半径趋无穷，所列概率均为一。故 $g_r=\log_2\nu(B_r)$ 有限，且

$$
 g_r\circ\mathsf T-g_r=\Delta z+
              \log_2[\nu(B_{2r})/\nu(B_r)].
$$

左边的时间部分和除以历时依概率趋零，只用 $g_r$ 有限及平稳性。对右端末项的非负截断先用遍历定理，得末项可积，再对整式用遍历定理。于是每个固定 $r>0$ 上末项的期望都等于 $k_0=-\mathbb E_0\Delta z\ge0$，并有 $g_r\circ\mathsf T^{\pm m}/m\to0$ 几乎处处。把缩放律迭代到 $2^{\pm m}B_1$，得顶点在原点的双向相对体积指数

$$
        \lim_{m\to\infty}\frac{\log_2\nu(B_{2^m})}{m}
        =\lim_{m\to\infty}\frac{\log_2\nu(B_{2^{-m}})}{-m}
        =k_0 .                                                        \tag{3b}
$$

若 $k_0=0$，每个二进球的非负对数增量均为零，故全部相对质量支撑在 $w=0$。反过来，只要 $\nu(\{0\})>0$ 以正概率发生，其发生事件因尺度协变而在该分量上概率为一；对这个有限正质量本身取对数的共同边际差，立即得到 $\mathbb E_0\Delta z=0$。故每个相关遍历分量恰有两种可能，或者为全对角星，或者全对角质量为零且相对质量有严格正指数 (3b)。$k$ 为各分量 $k_0$ 按实际历时在 $E$ 上的积分。

## 等号时真实 Newton 星所占的时间

设 $p_*=6/5$ 且全部切向高斯，保留 (1) 的假设。则 (3a) 迫使 $a=k=\rho=0$、$P(E)=2\alpha=3/5$。在 $E$ 上 $\Delta x=1/2$ 几乎处处。协方差的正 Yukawa 谱在一步平均方差上取 $H_C(2)=1/2$ 的等号，只容许全部质量位于零、接触项为零。写 $C_N(x)=c_N/|x|$ 并以 $C_N(F,F)=1$ 决定 $c_N$，其中 $F=\mathbf1_{[0,1]^3}$。各相关遍历分量上 $k_0=0$，故 (3b) 的等号将四条 Newton 磁腿都定于同一个顶点。由 $U(F^4)=1$，几乎处处有

$$
 C=C_N,\qquad U(\mathbf f)=
   \frac{\displaystyle\int\prod_i(C_N*f_i)(z)\,dz}
        {\displaystyle\int (C_N*F)(z)^4\,dz},\qquad
                 2^{\Delta y}=2 .                                    \tag{4}
$$

最后一式用星形的 $U((F_2)^4)=1/2$ 除 $H_C(2)^2=1/4$。补事件的条件平均为 $\mathbb E[\Delta x\mid E^c]=0$、$\mathbb E[\Delta y\mid E^c]=-3/2$，全体的 $\mathbb E\Delta y=0$。这里的概率是二进时间的实际前缀平均所给，$2^{\Delta y}$ 始终为同一原宽块的四点增益。有限前缀中的 $d_j$ 本身仍然可以趋零。如果达到端点的一列真实记录前缀上无法包含这一份额的同构 Newton 星，端点也闭合。[原二点的 Newton 等号](irregular-wick-amputation.md#平稳尺度轨道上的必要漂移)

## 只用原四叶时的零动量分量

上述 $p_*<6/5$ 的排除、(3) 和 (3a) 实际只需每个纪录分量有 $\mathbb E_0\Delta z\le0$。已有四叶补偿和局部 DSS 在每枚真严格 SQ 锚给出 $V=L^{\otimes4}U\ge0$ 和如下逆向尺度界，对每一固定 $m\ge1$ 成立，常数独立于 $m$，$e=2^{-m}$，

$$
            \lim_{j\to\omega} d_{j-m}/d_j\le C_\omega e^3 H_C(e)^2 .
$$

取对数正是 $\sup_m\lim_{j\to\omega}(z_j-z_{j-m})<\infty$。在有正纪录率的任一平稳遍历分量，向后遍历定理即给所需的非正均值。因此这些阈值只使用原四叶的局部不等式。[两枚至四枚真磁源收尖，式 (8b)–(8d)](four-root-trace-residue.md#两枚至四枚真磁源同时收尖)

一般 $\alpha>0$ 时，局部形式还能在全部有正纪录率的遍历分量上判清可能的零模。记 $\tau_j=\log_2 T_j$，用精确的概率立方体作磁源。在原格上边长翻倍的概率立方是八个同形小概率立方的平均。由平移不变和四槽 Hölder，$T_{j+1}\le T_j$，所以 $\Delta\tau\le0$ 于每份实际场景。

* 若 $\mathbb E_0\Delta\tau<0$，遍历定理对典型的联立切向给 $U((F_{2^m})^4)=2^{m\mathbb E_0\Delta\tau+o(m)}\to0$。四叶单侧势表示给 $U^V=C^{\otimes4}V\le U$ 对非负磁源逐槽成立。令 $\Pi_D$ 是支撑 $|k|\le2/D$、在 $|k|\le1/D$ 等于一的实光滑低通。用 $D$ 尺度平移格盒、Schwartz 尾及四槽 Hölder 得 $U(|\Pi_D f|^4)\le C_f U((F_D)^4)\to0$。任何带一枚低通槽的混合项在 $U$ 中均趋零，在 $U^V$ 中可先将各源取绝对值再以 $U$ 上盖，亦然。余下四个高通槽 $f_i'=(I-\Pi_D)f_i$ 满足 $\psi_i=C*f_i'\in\mathcal S$，因 Stieltjes 乘子在穿孔动量光滑、各固定阶导数在其中至多有多项式增长。由 $V=L^{\otimes4}U$ 得 $U(\mathbf f')=V(\bigotimes_i\psi_i)=U^V(\mathbf f')$。首项可截 $\psi_i$ 再在 Schwartz 范数撤截，末项用单侧上盖延至 $\mathcal A$ 中的有号测试。撤低通得完整的 (1)，$U(F^4)=1$ 保证 $V\ne0$。因此 (3b) 在所有这类分量成立。
* 若 $\mathbb E_0\Delta\tau=0$，则 $\Delta\tau=0$ 在全部整数平移几乎处处。原宽源的精确尺度式给 $U((F_{2^l})^4)=1$，每个正负整数 $l$ 均如此。用任一足够大的二进概率立方覆盖事先给定的四个同宽二进小立方，把大立方铺成所有等宽概率小立方的平均。每组四个小立方的混合值都至多一，全部混合值的平均又恰等于一，故每项为一。可任意平移大立方，再沿网格任意加细，得 $U=dx_1\,dx_2\,dx_3\,dx_4$。写 $p_0=-\mathbb E_0\log_2 H_C(2)\ge1$，$\Delta\tau=2\log_2 H_C(2)+\Delta y$ 给 $-\mathbb E_0\Delta z=4p_0-3\ge1$。这枚分量中的首阶四点可完全由四槽零动量读出。

记第二类在原时间平均中所占为 $m_0$。由 (3a)，$m_0\le k\le5p_*-6$，第一类至少占 $P(E)-k\ge9-7p_*+5a+\rho$。特别 $p_*<9/7$ 时已经有正份额的实际分量满足完整 (1)。在 $p_*=6/5$ 时，第二类份额为零，$E$ 上直接是第一类，(4) 的 $3/5$ 确定 Newton 星随之由原四叶局部输入闭合。[局部正性、单侧表示及高通测试](four-root-trace-residue.md#两枚至四枚真磁源同时收尖) · [一般逆符号的紧截断检验](irregular-wick-amputation.md#非齐次截肢在大窗中的增长)

## 使两种尺度费用分开的正谱

以下是尺度论证适用范围的对照，不是三维最近邻 Ising 的自旋律。固定 $6/5\le p<3/2$，令 $\lambda=3-2p\in(0,3/5]$。在对数半径 $u=\log_2 r$ 上，从一个够大的整数起，连续排放长度各为 $k$ 的整段，$k$ 逐一增加。在第 $k$ 段的前部取

$$
       l_k=\lfloor\lambda k-k^{2/3}\rfloor,\quad
       b_k=k-l_k,\quad g_k=\lfloor\sqrt k\rfloor .
$$

前 $l_k$ 层取 $\gamma(u)=0$，接着 $b_k$ 层取 $\gamma(u)=1/2$。头部有限若干层可取零。定义 $S(u)=2^{-\int_0^u\gamma(t)\,dt}$，将 $-dS(u)$ 推至质量 $m=2^{-u}$ 得正测度 $\xi$。取一个三维正 Yukawa 混合

$$
               C(x)=\frac1{4\pi|x|}
                             \int e^{-m|x|}\,\xi(dm).                \tag{5}
$$

对 $j\ge0$，$C(2^je_1)\asymp 2^{-j}S(j)$。下界只用 $m\le2^{-j}$，上界逐壳利用 $S(j-a)/S(j)\le2^{a/2}$ 以及 $e^{-2^{a-1}}$ 的尾。全程 $1\le p_{\rm loc}\le3/2$ 的两侧幂比较也以同一常数成立。连续立方平均自旋的方差记为 $h(R)=C(F_R,F_R)$，其中 $F_R=R^{-3}\mathbf1_{[0,R]^3}$。由紧支撑的帐篷卷积核和径向单调，$h(R)\asymp R^{-1}S(\log_2 R)$。累积 $b_k$ 所占的比例趋于 $1-\lambda$，故 $\lim -\log h(R)/\log R=1+(1-\lambda)/2=p$。

以另一枚非负函数控制四点权。令 $\omega(u)=0$ 于前 $l_k$ 层及后段两端各 $g_k$ 个保护层，只在后段中间取

$$
            \omega_k=\frac{l_{k+1}+s_{k+1}-s_k}{b_k-2g_k},\qquad
            s_k=\log_2\log(k+2).
$$

对充分大 $k$ 有 $0<\omega_k\le3/2$。在 $\lambda=3/5$ 的端点，预留的 $k^{2/3}$ 大于所去的两个 $\sqrt k$ 保护层，仍得此界。设 $m(u)=2^{-\int_0^u\omega(t)dt}$，将正测度 $-dm(u)$ 推至长度 $a=2^u$，记为 $\zeta$。其长尺度尾为 $\zeta([2^j,\infty))=m(j)$。这些保护层防止原四点损失直接出现在一枚严格 SQ 锚的任意固定倍数之外。

## 一份四线性正核的所有尺度

取 $C_a(x)=e^{-|x|/a}C(x)$，仍是正 Yukawa 混合。对紧光滑外源定义

$$
 \mathcal T(f_1,f_2,f_3,f_4)
     =\int \zeta(da)\int_{\mathbb R^3}
                          \prod_{i=1}^4(C_a*f_i)(z)\,dz .           \tag{6}
$$

这是一份跨所有尺度共同使用的四点测度，正、对称、共同平移不变。在两枚非负源和两枚相同实源上非负，因而有原 DSS 型二次正性及四槽 Hölder。称 $T_R=\mathcal T(F_R^4)$、$d(R)=T_R/h(R)^2$。所有 $R\ge1$ 统一有

$$
         T_R\asymp m(\log_2R)R^3h(R)^4,\qquad
         d(R)\asymp m(\log_2R) R^3h(R)^2 .                          \tag{7}
$$

事实上 $a\ge R$ 时 $\int(C_a*F_R)^4\asymp R^3h(R)^4$。下界在宽窗深处取固定分数球，上界在 $O(R)$ 的区域以 $Ch(R)$ 估平均，外面用 $C(s)\le C(R/s)h(R)$，其四次远尾可积。若 $1\le a<R$，则 $\|C_a\|_1\asymp a^3h(a)$；Young 上界和中心球下界给 $\int(C_a*F_R)^4\asymp R^{-9}a^{12}h(a)^4$。在 $a/R\asymp2^{-n}$ 的小壳，与 (7) 右侧相比，费用至多 $C2^{-[12-4(3/2)-3/2]n}=C2^{-9n/2}$，用了 $h(a)/h(R)\le C(R/a)^{3/2}$ 及 $\zeta([a,\infty))/m(\log_2R)\le(R/a)^{3/2}$。大截止尾本身给下界。

以每段第 $l_k$ 层末尾作峰。到下一峰，$\log_2[R^3(R^{-1}S(\log_2R))^2]$ 增加 $l_{k+1}$，$\log_2m$ 减少 $l_{k+1}+s_{k+1}-s_k$。由 (7)，每峰实际 $d$ 与 $2^{-s_k}=1/\log(k+2)$ 上下可比，整个第 $k$ 段内也以相邻两峰的固定倍数上盖。因此 $d(R)\to0$、$-\log d(2^j)=O(\sqrt j)=o(j)$，而对任意固定 $a>0,\ 0<\theta<1$，$\sum_{j=\lfloor\theta N\rfloor}^N d(2^j)^a\to\infty$，因这种区间含 $\asymp_\theta\sqrt N$ 枚真宽盒峰。峰高还可趋零得任意慢，只须 $s_k\uparrow\infty$ 且 $s_{k+1}-s_k\le1$。原四点小盒比较在该对照中甚至可不使用 $\Xi_r$。由 (7) 及 $\omega\le3/2$，

$$
                \frac{d(R)}{h(R)}\ \ge\ c\,\frac{d(r)}{h(r)}
                                  \qquad(1\le r\le R),               \tag{8}
$$

因为 $R^3 h(R)/(r^3h(r))\ge c(R/r)^{3/2}$，而 $m(\log_2R)/m(\log_2r)\ge (R/r)^{-3/2}$。$d(R)$ 也符合原磁腿给出的绝对次幂以下基线。所构造的对象限于二点及四点正核。

最后取**任意**具有统一 $h(2^{j-l})/h(2^j)\le K2^{b l}$、$b<3/2$、$0\le l\le j$ 的无界原始时标。其距 $\{\omega>0\}$ 的对数距离 $M_j$ 必趋无穷。否则有一列离某中间跌段有界，往前至少 $g_k-O(1)\to\infty$ 步全在斜率 $1/2$ 的后段，且相对方差至少为 $c2^{3l/2}$，与真历史上盖矛盾。因此 $\zeta$ 在 $[R2^{-M_j/2},R2^{M_j/2}]$ 上为零。比 $R$ 小的截止对 (7) 的全部相对质量为 $O(2^{-cM_j})$。比 $R$ 大的截止均满足 $a/R\to\infty$，合计质量恰为 $m(\log_2R)$。

在任一这样的时标上取协方差同步极限 $C(R\,\cdot)/h(R)\to C_*$。对每个固定紧光滑 $f_i$，大截断核在有限宏观窗中可一致撤去 $e^{-|x|/a}$，用 $|x|^{-3/2}$ 的局部可积上盖卷磁源即可。共同中心的远尾由 $|z|^{-4}$ 可积，统一于截断及尺度；小截止项对一般紧源由同一宽正盒及四槽 Hölder 上盖。故相对于本尺度的宽四点，精确有

$$
       U_*(f_1,\ldots,f_4)
            =c_* \int_{\mathbb R^3}\prod_{i=1}^4(C_* * f_i)(z)\,dz,
                                  \qquad 0<c_*<\infty .             \tag{9}
$$

宽盒本身也可直接按上述卷积界计算其正常数分母。式 (9) 就是 (1)，$V_*$ 为全对角上的正常数倍 Lebesgue 测度，所有四叶污染系数均可取零。此式适用每条真 SQ 子列。四点的相对下降积累在距任何真 SQ 锚越来越远的边际平台内部；若先取锚的实际极限，再放大任意固定倍数，这些下降全在所见尺度以外。

因此，即使原轴向的对数幂指数存在、所有真 SQ 联立切向都取最简单的正局域四腿顶点、且 (8) 成立，$p\ge6/5$ 仍可与跨尺度的损失共存。这一例子限定所用的尺度论证。跨过剩余区间的一项具体物理输入是约束 (3) 的长间隔跌落，例如由真实四磁源在边际平台内的接续给出低于 $2\alpha$ 的总跌落，或把正四腿传递变为对随格距增长的外窗一致的原模型下界。
