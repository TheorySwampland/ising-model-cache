# 在真实磁化四点的单位内删去整枚格键

对一份磁化方差，独立随机地删去若干整键，可以用确定减弱后的两点核夹住。对每份随机环境各自先计算连通四点，再平均，也有两个确定 Ising 图的精确比较。上盖只需每条键高温权的二阶矩。这允许把在部分格键上具有更强耦合的随机模型用于原临界四点的下盖，或者在同一条实际接缝上把均匀弱化换成许多各自完全切断的端口。下文均在零外场，概率先抽耦合、再按该图自身的真空配分函数归一。

## 任意偶阶的确定图比较

在有限图上令各边 $q_e=\tanh J_e\in[0,1)$ 为独立随机量，允许各自有不同的分布，任意固定键可视作常量。写 $T_{2m,J}(F_1,\ldots,F_{2m})=(-1)^{m-1}U_{2m,J}(F_1,\ldots,F_{2m})$，各 $F_i$ 为系数非负的线性磁源，允许重复。定义
$$
 \underline J_e=-\tfrac12\log\mathbb E e^{-2J_e},\qquad
       \tanh\overline J_{m,e}=(\mathbb E q_e^{\,m})^{1/m}.
$$
逐有限图、逐磁源成立
$$
 T_{2m,\underline J}(\mathbf F)
     \ \le\ \mathbb E_J T_{2m,J}(\mathbf F)
     \ \le\ T_{2m,\overline J_m}(\mathbf F).                         \tag{1}
$$
$m=1$ 给已知的两点夹逼，$m=2$ 给负四点的夹逼。左侧与阶数无关。[独立铁磁键的 FK 比较](../../critical-3d-ising-spde/work/pin-dilution.md#随机铁磁键的比较)

只放开一条键 $e=xy$。在缺少它的确定图内，令 $g=\langle\sigma_x\sigma_y\rangle_0$，$a(\mathbf h)=\langle\sigma_x\sigma_y\rangle_{\sum h_iF_i}$。加键引起的带源相对真空对数因子为 $\log[1+\lambda(q)(a(\mathbf h)-g)]$，其中 $\lambda(q)=q/(1+gq)$。对 $2m$ 个场求混合导数，所得正量 $T_{2m,q}-T_{2m,0}$ 是 $\lambda,\ldots,\lambda^m$ 的**非负系数多项式**。事实上只出现各块大小均为偶数的集合划分。对于大小为 $2j$ 的一块，$(-1)^{j-1}\partial_{\mathbf h}^{2j}a(0)=\partial_{J_e}T_{2j,0}\ge0$，由铁磁 Ursell 随键单调性。若共有 $l$ 块，对数的符号 $(-1)^{l-1}$ 与各块相乘恰好给 $(-1)^{m-1}$。更明确地，每个无序划分在正多项式中带 $(l-1)!$ 系数。[CJN 增键定理](https://arxiv.org/abs/2207.12247) · [原证明勘误](https://arxiv.org/abs/2611.09151)

对固定 $g\in[0,1]$，有 $\mathbb E\lambda(q)\ge\lambda(\tanh\underline J)$。要看这一点，选择 $q_*(g)$ 使 $\lambda(q_*)=\mathbb E\lambda(q)$，解得它是把 $q$ 按 $(1+gq)^{-1}$ 倾斜后的均值。它随 $g$ 递减，在 $g=1$ 时恰为 $\tanh\underline J$。由 Jensen，对于 $1\le l\le m$，$\mathbb E\lambda(q)^l\ge\lambda(\tanh\underline J)^l$。另一方面 $x\mapsto x/(1+gx^{1/m})^m$ 凹，其导数为 $(1+gx^{1/m})^{-m-1}$。对 $x=q^m$ 作 Jensen，再用 $L^l$ 与 $L^m$ 范数比较，给 $\mathbb E\lambda(q)^l\le\lambda(\tanh\overline J_m)^l$。逐条替换并利用其余随机边的独立性即得 (1)。硬约束边的极限亦可由有限图连续性处理。固定有限支撑磁源后，自由耗尽并用支配收敛即可使用相同界。

式 (1) 中 $L^m$ 的阶数在一般有限图上不能只用一阶矩替代。取仅由一条键连接的两个自旋，在四槽各取两枚左右自旋，有 $T_4(\sigma_x,\sigma_x,\sigma_y,\sigma_y)=2 q_e^2$。同一个反例也解释了先把自旋律混合再取四点的区别。对相同磁源 $F$，混合律的负四点为
$$
        T_{4,\mathrm{mix}}(F^4)
        =\mathbb E_J T_{4,J}(F^4)-3\operatorname{Var}_J(V_J),
                  \qquad V_J=\operatorname{Var}_{J}F .              \tag{2}
$$
若研究物理目标，(1) 直接把每个随机图的磁化观测送到真实的确定图。例如，若某族独立边满足 $\mathbb E\tanh^2 J_e\le\tanh^2 J^c_e$，按照原临界方差 $V_c$ 作单位后，原 $d_c$ 至少为 $\mathbb E_J[T_{4,J}(F^4)/V_c^2]$。这个方向允许部分样本的单键强于临界。若要用某样本按自身方差归一的 Binder，还须乘回 $(V_J/V_c)^2$。

## 原界面上许多互相独立的整键删除

在三维临界最近邻格上，每枚实际法向面键分别以概率 $\pi_z$ 完全删除，各半空间的其余键保持原样。原面方形、两层正源 $F=S_0+S_1$、面尺度 $s_R=u_R/R$ 和缺口 $d$ 使用[真实无限缝](physical-plane-coupling-window.md)的增长记录。记 $D_c=-\kappa_{4,c}(F)$、$V_c=\operatorname{Var}_c F$，故 $d=D_c/V_c^2\asymp d_\Sigma$。若 $\pi_z\le T/s_R$、$T$ 固定，则按每个真实随机图各自的零场态，
$$
        \mathbb E_\pi(1-V_J/V_c)=o(1).                             \tag{3}
$$
同一结论适用于原体窗及在宏观跨缝磁腿下盖内的一对单自旋。因各样本的差为非负，亦给概率收敛。证明时 (1) 的下界对应每键的确定减量 $\tfrac12\log[1+\pi_z(e^{2\beta_c}-1)]\le C_{\beta_c}\pi_z$，可直接用[无穷面温窗与跨面单自旋](physical-plane-coupling-window.md#两枚单自旋在缺陷面同侧或异侧)。这也适用于 $\pi_z$ 在任一确定孔带内取零。

对同一类双侧记录，若先固定其未来增长指数 $b>3-p_*$，取 $\theta\ge(b-1)/(2(3-b))$。也可以预先给任意 $\theta>(2-p_*)/(2p_*)$，再取足够接近 $3-p_*$ 的 $b$。若 $d\to0$ 且 $\sup_z\pi_z\,s_R=o(d^\theta)$，则
$$
       \mathbb E_\pi(1-T_{4,J}(F^4)/D_c)=o(1).                     \tag{4}
$$
用 (1) 的 $m=2$ 下盖和[均匀减弱后的原四点相对精度](intermediate-seam-response.md)即可。各实际随机图又都由原图增键得到上盖。故真实四点在**其原来可能很小的幅度**上依概率保持，并且按新图自身方差作单位也保持同一比例。在 $p_*>4/3$ 的新四点记录上，$\sup_z\pi_z=o(1/s_\Sigma)$ 即保住未归一的 $D_c$，新图自身 Binder 至少为 $(1-o_{\Pr}(1))d$。这后一列是按四点及磁腿共同选择的记录。[该列的范围，式 (4a)](intermediate-seam-response.md)

对确定的缺边，另有不依赖位置的计数界。任意删去 $m_R$ 条原最近邻键，图 $G$ 中的 $F$ 仍为相同面磁窗。沿原双侧记录有
$$
 0\le 1-\frac{T_{4,G}(F^4)}{D_c}\le C m_R s_R/R^2,\qquad
 0\le 1-\frac{V_G}{V_c}\le C m_R s_R/R^2 .                         \tag{4a}
$$
为证第一式，对每条键 $xy$ 用铁磁六阶符号，将其增键热导数上盖为四个外槽传播项，量级至多 $C G_c(F,x)T_{4,c}(F^3,\sigma_y)$ 加反向项。各项取原图作上盖使用了 CJN 和 GKS。任意 $y$ 处 $T_{4,c}(F^3,\sigma_y)\le C D_c/R^2$。事实上将源与该站在面内共同平移一个边长 $R$ 的方形，对前三槽用覆盖全部平移的固定倍数大窗上盖。末槽平均变成另一格层的方形磁源除以面积。由有限个平移块覆盖及四槽 Hölder 得所称逐站界。另有全格任何 $x$ 处 $G_c(F,x)\le C s_R$。积分每条真实格键的有限强度得到第一式。第二式以 Lebowitz 的两个磁腿支付。在 $m_R=o(R^2/s_R)$ 时即使缺边确定且集中，也保住原有四点相对幅度；这些键可在格层内外任意放置。

## 隐去端口位置时的方差费用

进一步让有限面板中每枚键以相同概率 $\tau$ **保留**。对每份环境按其真空求 $V_J$。令 $\Delta_e V$ 为给定其余键时从不含 $e$ 到含 $e$ 的两点增量，由 GKS 非负。Efron–Stein 与独立包含参数的乘积求导给
$$
 \frac{\operatorname{Var}_{\tau} V_J}{\tau(1-\tau)}
        \le \sum_e\mathbb E_\tau(\Delta_e V)^2
        \le (\sup_{e,J}\Delta_e V)\,\partial_\tau\mathbb E_\tau V_J .
                                                                        \tag{5}
$$
在原物理面磁源上，$\Delta_e V\le2\tanh(\beta_c)G_c(F,e^-)G_c(F,e^+)\le C s_R^2$ 对任意范围及任意其余键的取值一致。因 $V_c\asymp R^2s_R$，积分得
$$
 \int_0^1
    \frac{\operatorname{Var}_{\tau}(V_J/V_c)}{\tau(1-\tau)}\,d\tau
                  \le C\,s_R/R^2=o(d).                              \tag{6}
$$
末步在原两侧增长记录上用 $s_R/R^2=R^{-p_*+o(1)}$、$d\ge R^{-(3-2p_*)-o(1)}$ 及 $p_*>1$。常数与板宽无关。先在真镜面自由盒实施，再固定源于各个 $R$ 作无限自由耗尽，可用 Fatou 得相同上盖。无限独立图的自由态可从同一图的自由子盒获得，环境方差亦由有界的磁源矩与支配收敛传递。

因此即使跨越全部保留密度，(2) 中**纯粹由端口抽样导致的方差差异**，按 $d\tau/[\tau(1-\tau)]$ 积分后只占原四点的 $o(1)$ 比例。对于每个固定 $\eta>0$，使方差校正超过 $\eta d$ 的密度集在这份权下的测度趋零。这个积分界不强迫预置的任意单一密度都满足相同的相对精度。原问题尚需控制的是在给定真实几何后的四点，以及许多端口在同一磁源上的共同作用。

在 (3) 的双侧增长记录上，还可对每个给定的小删边率逐点支付这一费用，允许独立边的删率不等。(5) 的独立坐标估计及确定上盖 $\Delta_e V\le C G_c(F,e^-)G_c(F,e^+)$ 给
$$
        \operatorname{Var}_\pi(V_J/V_c)
                  \le C(\sup_z\pi_z)\,s_R^2/R^2.                    \tag{7}
$$
这里对一对磁腿取一致上盖 $Cs_R^2$，另一对在整个无限面求和至多为 $C R^2s_R^2$，来自[真实无限面磁势的可和尾，式 (3)](physical-plane-coupling-window.md)。因此在任意 $\sup_z\pi_z\le T/s_R$ 的整个二点窗口内，环境方差已是 $o(d)$。特别在 (4) 的四点窗口内，即使不记下删键位置，混合自旋律的归一四点也为 $(1+o(1))d$。
