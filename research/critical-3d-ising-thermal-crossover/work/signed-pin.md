# 有正负两种符号的稀疏钉扎

在平方边际分支，沿用[稀疏钉扎](sparse-pin.md)的壳 $E$、$B=1+\sum_xG(x)^2$、$v=\sum_{x\in E}G(0,x)$。每个壳中点独立地以概率 $p$ 成为硬钉，再独立地以 $(1+\theta)/2$ 的概率把该钉标正，否则标负。记点集为 $P$、标号为 $s$，设
$$
 h=\operatorname{arctanh}(p\theta),\qquad
 S(P,s)=\sum_{x\in E\setminus P}
       [C^0_{0x}(P)-C^s_{0x}(P)] .
$$
这里两项分别是穿孔图的自由零场协方差，以及在同一图上给邻点施加 $\beta\sum_{j\in P:j\sim x}s_j$ 后的截断协方差。以下的期望是对独立抽钉与标号取的。

固定 $0\le\gamma<3/4$，设 $p\le C h_0 r^\gamma$，$|h|\le h_0 r^{o(1)}$。令 $\kappa=(3/4-\gamma)/4$。在实际的硬钉模型中有
$$
 \frac1\chi\,\mathbb E\big|S(P,s)-[\chi-m'_\beta(h)]\big|
       \le r^{-\kappa+o(1)}.                                       \tag{1}
$$
例如取 $p=r^\gamma h_0$、$0<\gamma<3/4$。在**同一个点集**上，公平标号给出 $S=o_{L^1}(\chi A)$；只须把正号概率改为 $(1+\tanh(\lambda h_0)/p)/2$，就有 $S=\chi-m'_\beta(\lambda h_0)+o_{L^1}(\chi A)$。任意固定 $\lambda>0$ 时后者以趋一概率介于 $c_\lambda\chi A$ 与 $C_\lambda\chi A$ 之间。两种标号可共用每点的同一个均匀数。在钉密度提高 $r^\gamma$ 倍的同时，产生匹配场强所需的符号偏置降到 $O(r^{-\gamma})$。这里允许 $A\to0$。

## 逐点揭示硬钉

先在包含 $E,0$ 的自由有限图上论证，估计中用全格零场 $G$ 作上盖。Ding–Song–Sun 推论 1.3 对任意实场及硬边界适用。在穿孔图上用该推论，再用 GKS 加回边，有
$$
 0\le C^s_{ij}(P)\le C^0_{ij}(P)\le G(i,j).
$$
左端用 FKG。给未钉点再加有界探针场时仍有上盖 $G$。在场强绝对值至多 $1$ 的未钉点，单点条件均值的绝对值至多 $\tanh(6\beta+1)<1$，与邻点标号无关。以下常数可在趋近 $\beta_c$ 时统一。[Ding–Song–Sun，式 (1.4)](https://arxiv.org/pdf/2107.09243#page=2)

记各点标记 $a_j\in\{0,+1,-1\}$ 的独立律为 $\nu$，其中零表示没有钉。给定标记，在 $E$ 上另加真实场 $t$，记中心磁化为 $b_a(t)$；已钉自旋上的场只贡献常数。下面把 $|t|\le h_0$ 作为探针。以场 $t1_E$ 的纯模型和标记乘积律为基准，引入归一化的联合权
$$
             \prod_{j\in E}(1+a_j\sigma_j).
$$
给定全部标记即得原来的硬钉态，先积分标记则在 $E$ 得到真实场 $t+h$。记联合律的标记边缘为 $\widehat\nu_t$，场 $(t+h)1_E$ 的中心磁化为 $m_{0,E}(t+h)$。

依次揭示各标记。给定历史，过去的钉已固定，过去的空点带 $t$，未来的点带 $t+h$。考虑揭示点 $j$ 前后某点 $i$ 的条件自旋均值。若 $a_j=\pm1$，均值变化的绝对值至多 $C G(i,j)$，这是单点条件化公式 $\pm C_{ij}/(1\pm m_j)$ 和有限能的结果。若 $a_j=0$，只撤去 $j$ 上的场 $h$，插值损失至多 $|h|G(i,j)$。取 $r$ 充分大即可使全文中用到的软场绝对值小于 $1$。若 $u_j$ 是揭示前在 $j$ 先撤去 $h$ 的点磁化，则下一标记的条件概率为
$$
 \pi_j(a)=\nu_j(a)\frac{1+a u_j}{1+p\theta u_j}.
$$
故非零标记的总条件概率至多 $Cp$。由 $|h|\le 2p$，自旋条件均值鞅的每步条件二阶增量至多 $CpG(i,j)^2$。于是
$$
 \operatorname{Var}_{\widehat\nu_t} b_a(t)\le CpB,\qquad
 \mathbb E_{\widehat\nu_t} b_a(t)=m_{0,E}(t+h).                     \tag{2}
$$

对任一待揭示点 $j$，揭示其前驱时同一鞅的初值绝对值至多 $|t+h|\chi$，撤去自身的 $h$ 最多改变均值 $|h|$，故
$\mathbb E u_j^2\le C[(|t+h|\chi)^2+h^2+pB]$。由上式条件概率，$D_{\rm KL}(\pi_j\Vert\nu_j)\le\sum_a\nu_j(a)(\pi_j(a)/\nu_j(a)-1)^2\le Cp u_j^2$，只需在 $\nu_j$ 的支撑上计算。相对熵的链式公式和 Pinsker 不等式给
$$
 \|\widehat\nu_t-\nu\|_{\rm TV}
 \le C\sqrt{|E|p\,[ (|t+h|\chi)^2+p B ]}=o(1).                    \tag{3}
$$
确实 $|E|\le r^{3+o(1)}$、$\chi=r^{3/2+o(1)}$、$h_0=r^{-9/4+o(1)}$、$B=r^{o(1)}$，根号里的两项分别至多 $r^{-3/4+\gamma+o(1)}$ 和 $r^{-3/2+2\gamma+o(1)}$。

在独立律 $\nu$ 下重抽一个标记，只有至少一次取非零时才会改变磁化。插入或移除该钉的变化至多 $C G(0,j)$，换号可分两次进行。Efron–Stein 故给 $\operatorname{Var}_{\nu} b_a(t)\le CpB$。两律的均值相距至多 $C\sqrt{pB}$：以各自均值为中心取四个标准差上界作半径，由切比雪夫及 (3)，两个区间必须相交。结合 (2)，并沿被遗漏的场插值，有
$$
 \mathbb E_\nu |b_a(t)-m_\beta(t+h)|
       \le C\sqrt{pB}+ |t+h|(\chi-v).                              \tag{4}
$$
最后一步使用任意场协方差上盖 $G$，故对两种场符号均有效。有限体积的式子可先与同一体积的均匀场磁化比较，再耗尽。

## 在单个混合标号态中测量响应

为从 (4) 取导数，需要在混合标号态中控制短探针区间的曲率。置 $T=\sum_{x\in E}\sigma_x$、$V=|E|\chi$。在任一固定标记下再固定 $\sigma_0=\pm1$，任意实探针场下仍有 $\operatorname{Var}(T)\le V$。对对数矩母函数积分两次，两种条件律中 $T$ 围绕各自均值均有方差参数 $V$ 的次高斯尾。两均值之差为
$$
 \Delta=2\operatorname{Cov}(\sigma_0,T)/(1-b_a(t)^2)\le C\chi .
$$
在 FKG 随机序耦合下有 $T_+\ge T_-$，故每个 $L$-Lipschitz 函数的两侧期望之差至多 $L\Delta$。令 $u=\mathbb E T$，先将 $(T-u)^2$ 截断于 $R^2$，其中 $R=C\chi+C\sqrt{V\log r}$。截断函数是 $2R$-Lipschitz。取第二个常数充分大，次高斯尾积分给两个截断误差各至多 $CV r^{-10}$。由于 $b_a''(t)=\operatorname{Cov}(\sigma_0,(T-u)^2)$ 是两条件期望之差乘以 $(1-b_a(t)^2)/2$，遂有
$$
 |b_a''(t)|\le C\chi(\chi+\sqrt{V\log r})+CV r^{-10}.              \tag{5}
$$
均匀场真实磁化还满足 $|m''_\beta(w)|\le C\sqrt{\chi D}$。由 Lee–Yang 表示 $m_\beta(w)/\chi$ 是 $w/(1+a w^2)$ 的平均，核的二阶导数在全实轴上至多 $C\sqrt a$，而 $\mathbb E a=D/(6\chi)$。[均匀场的零点矩](first-turn.md)

取 $\epsilon=r^{-\kappa}$。用 (4) 于 $t=\pm\epsilon h_0$，估计 $b_a$ 的对称差商。由 (5)，将其换成 $b'_a(0)$ 的误差除以 $\chi$ 后至多 $\epsilon r^{o(1)}$，因为 $h_0\sqrt V=r^{o(1)}$。真实磁化差商换为 $m'_\beta(h)$ 的同单位误差至多 $C\epsilon\sqrt A$。由 $\sqrt{pB}/(h_0\chi)\le r^{-2\kappa+o(1)}$ 及 $(\chi-v)/\chi\le r^{-3/8+o(1)}$，式 (4) 的差商费用至多 $\chi r^{-\kappa+o(1)}$。这里即使 $h=0$ 或 $|h|/h_0$ 缓慢发散也适用。因此以同样的 $L^1$ 精度，
$$
 b'_a(0)=\sum_{x\in E\setminus P}C^s_{0x}(P),\qquad \mathbb E_\nu|b'_a(0)-m'_\beta(h)|\le\chi r^{-\kappa+o(1)}.
$$
剩余的自由穿孔项由[纯删点估计，式 (4)](sparse-pin.md)与 $\chi-v$ 控制，除以 $\chi$ 后的期望损失至多 $C(p\chi + (\chi-v)/\chi)$。代回定义即为 (1)。端点上 $A\ge r^{-o(1)}$，故 (1) 的误差也相对于 $\chi A$ 消失。

## 在首次转折处读出三场强

同一端点有 $H_1/h_0=r^{o(1)}$。上界来自[式 (2)](first-turn.md)，其中 $(B/\chi)^{3/2}/h_0=r^{o(1)}$；下界来自 $H_1\ge c\sqrt{20D/D_6}$ 和原六点界 $h_0^2D_6/D\le C$。因此对任何固定 $0<\gamma<3/4$，可取 $p=r^\gamma h_0$，在同一云上以三个阈值分别产生 $w_j=2^j H_1$ 对应的标号，$j=0,1,2$。记各自直接测得的中心磁化为 $b_j$。式 (4) 在 $t=0$ 给
$$
 \mathbb E\left|b_j/w_j-f(w_j)\right|\le \chi r^{-2\kappa+o(1)} .
$$
于是 $(b_1/w_1-b_2/w_2)/(b_0/w_0-b_1/w_1)$ 趋于 $1$（概率收敛）。分母的真实值 $D_f(H_1)\ge c\chi/M$，而 $M=3\chi D_6/(10D^2)\le C/A=r^{o(1)}$，故差商对上述误差稳定。[首次转折的差分下界](finite-volume-zero.md) 此读数可检验给定场的转折；将首次转折压到固定倍数的匹配场，仍需同温振幅的新下界。

## 同一标号下的块磁化分布

取任意有限支撑实权 $w$，置 $T_w=\sum_iw_i\sigma_i$、$V_w=\sum_{i,j}|w_iw_j|G(i,j)>0$。对任意实轴上的 $1$-Lipschitz 观测 $F$，记 $Y=F(T_w/\sqrt{V_w})$。在 (1) 的条件下还有
$$
  \mathbb E_\nu\big|\langle Y\rangle_{P,s}-\langle Y\rangle_{h1_E}\big|
       \le C\sqrt{p\chi}.                                             \tag{6}
$$
误差与 $w$ 的支撑大小无关。式 (6) 针对每个指定的观测，因而也可同时使用有限组指定观测。

事实上，给定揭示历史，把下一点 $j$ 固定为正或负。对两侧实施 FKG 随机序耦合，$Y$ 的条件期望之差的绝对值至多
$C (G*|w|)(j)/\sqrt{V_w}$：逐点相减后，每个自旋的均值差恰为 $2C_{ij}/(1-m_j^2)$。未固定 $j$ 的条件期望是这两值的凸组合，撤去 $j$ 上的场 $h$ 只使混合概率变化 $O(|h|)$。故在联合律下揭示 $j$ 的条件二阶增量至多 $Cp (G*|w|)(j)^2/V_w$；在独立律下重抽标记时也以概率至多 $2p$ 改动。零场协方差算子 $G$ 半正定且在 $\ell^2$ 上的范数至多 $\chi$，故 $\|G*|w|\|_2^2\le\chi V_w$。鞅正交性与 Efron–Stein 分别把两侧方差上盖为 $Cp\chi$。在 (3) 下对两个均值再作交叠区间比较，得到 (6)。

特别取 $w=1_{Q_{\lceil Kr\rceil}}$，固定充分大的 $K$，则 $V_w\asymp r^3\chi$。把 (6) 右侧的场从壳补到全格时，单调耦合给该观测的额外误差至多 $|h|\sum_{i\in Q_{\lceil Kr\rceil},j\notin E}G(i,j)/\sqrt{V_w}$。内孔按其体积计算，外部用指数加权磁化率，合计至多 $r^{-3/4+o(1)}$。因此在一个相关长度大小的块上，公平标号与有偏标号的典型硬钉态，分别重现零场与匹配实场的归一化块磁化观测。[块方差和磁腿的指数尾](finite-volume-zero.md)
