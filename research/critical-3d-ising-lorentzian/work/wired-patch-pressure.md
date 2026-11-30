# 接线边界簇的面磁量与相反边界压强

在三维最近邻精确临界零场无限自由态，设 $q(R)=R^{-p}\ell(R)$、$1<p<3/2$，考察一个 Riesz 二点切向。取半宽为 $R$ 固定倍数的立方体 $H_R$，边界格点接为一个 $g$。在内部固定比例的中央面片上取 $0\le f_x\le1$，例如非零光滑形状的格点离散，令 $S=\sum_x f_x\sigma_x$、$\sigma^2=\operatorname{Var}_{\infty,0}S\asymp R^4q(R)$。记 $\Phi$ 为零场接线 FK 律，$K$ 为其边界簇。置
$$
          N=\sum_{x\in K}f_x,\qquad m=E_\Phi N,\qquad \mu=m/\sigma .
$$
符号 $+$ 或 $-$ 单独置于 $g$ 时，$\Phi$ 的边际相同。正符号下 $m=\langle S\rangle_+$。此前由自由横截面热迹得到，高斯 Riesz 切向迫使每个固定小面片以趋于一的概率触及 $K$。以下给出这份真实面质量的下尾、用极弱磁场读取它的压强及原有开边的总变差。[有限圆柱热迹与单个接线盒](finite-magnetic-entropy.md#一枚固定接线盒的后果)

## 原混合四点给出边界簇质量的下尾

在盒外预定一枚非负磁源 $Y$，按同一无限自由态的方差归一。令 $X=S/\sigma$、$\rho_R=\langle XY\rangle_{\infty,0}$ 及 $d_R=-\kappa_{\infty,0}(X,Y,Y,Y)$。取与 $f$ 留固定宏观余量的尖层或体源，可由 Riesz 二点给 $\rho_R\ge c>0$。已有有限内部源、外部控制磁源的真实磁不等式给
$$
                        d_R\ge\frac{3\rho_R^3}{2\mu^2}.             \tag{1}
$$
这里的 $+$ 取与实际接线盒相同的固定边界。若原切向高斯，则 $d_R\to0$，尖层用方差近似传递。[边界磁矩不等式 AV16](../../critical-3d-ising-conformal-limit-phase-2-session-4/work/annular-variance.md#5-transfer-to-a-fixed-bulk-fourth-cumulant) · [尖锐时间层的传递](sharp-time-trace.md)

在固定 $+$ 的 Ising 律中，任意 $t\in\mathbb R$ 有
$$
 E_+\exp[t(S-m)/\sigma]\le e^{t^2/2},\qquad
 E_\Phi\exp[t(N-m)/\sigma]\le e^{t^2/2}.                            \tag{2}
$$
固定边界后在内部图留下邻接正场。再施 $tf/\sigma$ 时，Ding–Song–Sun 的任意外场上界使对数矩生成函数二阶导数至多为一。比较图是去掉边界固定点后的零场自由图，再用 GKS 上盖为无限自由态。第二式在普通 Edwards–Sokal 着色中对开边条件化，恰有 $E_+[S\mid\omega]=N$。因此
$$
 \Phi(N\le b\sigma)\le e^{-(\mu-b)^2/2}\quad(0\le b\le\mu),\qquad
 \Phi\!\left(N\le \sigma\sqrt{3\rho_R^3/(8d_R)}\right)
                         \le \exp[-3\rho_R^3/(16d_R)].              \tag{3}
$$
特别有 $\Phi(N=0)\le\exp[-3\rho_R^3/(4d_R)]$。各片保留实际磁权，在同一盒可对任意有限组片联合使用。[任意外场的原磁二点比较](https://arxiv.org/html/2107.09243v3#S1)

释放 $g$ 的符号，则 $S/m$ 在高斯切向上趋于一个公平正负号。任意固定多个内片各以自己的 $m_i$ 归一时，极限共同等于边界的同一枚公平符号，由 (2) 及 $\mu_i\to\infty$ 即得。对单片，$E\exp(zS/m)\to\cosh z$ 在复紧集一致，由 (2) 的指数包络及均方收敛可见。在第一枚正零点附近取实特征函数的符号变化，并用之前区间的一致正性，第一枚正虚磁场零点的位置 $y_R$ 满足 $m y_R\to\pi/2$，此处 $i y_R f$ 耦合未归一自旋。这一有限尺寸两峰发生在所有边界符号已经接在一起的图上。

## 原来面片未接线时的两种压强

对 $g=+$，在面片施磁场 $\pm t f/\sigma$，记
$$
 \Delta(t)=\log Z_{g+,\,tf/\sigma}-\log Z_{g+,\, -tf/\sigma},
 \qquad B(t)=E_\Phi e^{-tN/\sigma},\qquad t\ge0.
$$
$B(t)$ 是按独立强度 $t f_x/\sigma$ 投入 Poisson 标记后 $K$ 避开全部标记的概率。由 (2) 及 Jensen，逐有限图有
$$
 \left|\frac{\Delta(t)}2-t\mu\right|\le\frac{t^2}{4},\qquad
            t\mu-\frac{t^2}{2}\le-\log B(t)\le t\mu .               \tag{4}
$$
确实，$\log E_+e^{\pm tS/\sigma}\mp t\mu$ 分别在 $[0,t^2/2]$ 中。固定 $t>0$ 后沿高斯切向，$\Delta(t)/2$ 以相对误差 $o(1)$ 测中原 Poisson 避让压强。在 $t=u/\mu$、$u>0$ 固定时，这两者以 $o(1)$ 的绝对误差趋于 $u$。

中性分量亦可逐记录读取。揭示 $K$ 及其邻边后，余图为 $H_R-K$ 的普通自由 FK。置 $W_t(K)=Z_{H_R-K}(tf/\sigma)/Z_{H_R-K}(0)$，则 $1\le W_t(K)\le e^{t^2/2}$，且 $\exp\Delta(t)=E_\Phi[e^{tN/\sigma}W_t(K)]/E_\Phi[e^{-tN/\sigma}W_t(K)]$。这份共同余图读数在固定场强下不能从比值中逐记录直接删去。

若将 $A=\{x:f_x>0\}$ 钉成同一真实自旋，以 $Z_{++},Z_{+-}$ 表 $g=+$ 且 $A$ 全正或全负的配分函数。逐有限图先令 $t\to\infty$，有 $\Delta(t)\to\log(Z_{++}/Z_{+-})$。同一函数亦是 $g=+$ 与 $g=-$ 时均加 $tf/\sigma$ 的对数配分比，故其导数由边界单调性非负。在 (4) 代入 $t=2\mu$ 得
$$
               \log(Z_{++}/Z_{+-})\ge2\mu^2
                                     \ge 3\rho_R^3/d_R .            \tag{5}
$$
硬场还有准确的簇熵补偿。令 $k_A$ 为碰 $A$ 而不属 $K$ 的不同内在 FK 分量数，$b=\Phi(K\cap A=\varnothing)$，$\Phi_{++},\Phi_{+-}$ 为上述两种钉扎下的开边边际。在计算 $k_A$ 和是否触及 $K$ 时，$A$ 内因指定相同符号所作的额外接线均不作为物理开边。则
$$
 b=\frac{Z_{+-}}{Z_{++}}\,
              \frac{E_{\Phi_{+-}}2^{k_A}}{E_{\Phi_{++}}2^{k_A}},
 \qquad \frac{Z_{+-}}{Z_{++}}\le b .                               \tag{6}
$$
在固定 $g=+$ 的原 $\Phi$ 上，两个钉扎事件的条件概率分别为 $2^{-k_A}$ 与 $\mathbf1_{K\cap A=\varnothing}2^{-k_A}$，由此得等式。又 $\Phi_{+-}$ 是 $\Phi_{++}$ 条件于该避免事件的律。$2^{k_A}$ 与避免事件均随开边减少而增，$\Phi_{++}$ 是带接线的正关联 FK，给最后的比较。

## 极弱的真实电极在同一边界簇上形成星形

在同一盒内取固定有限个非负内片 $f_i$，记 $N_i,m_i,\sigma_i,\mu_i$ 为相应量，假设 $\mu_i\to\infty$。沿本处高斯切向 (1) 已提供此输入。对每片添一枚真正的辅助 Ising 自旋 $g_i$，从 $g_i$ 至 $x$ 以正耦合 $h_i f_i(x)$ 接边，其中 $u_i\ge0$ 固定、$h_i=u_i/m_i$。令 $\tau=\sum_i h_i\sigma_i=\sum_i u_i/\mu_i\to0$。各电极及原边界自旋可先固定为任意一组符号 $s_i,s_g$。

在这些钉扎下，所有**原有开边**的联合边际同原 $\Phi$ 的总变差为 $O_{\boldsymbol u}(\tau)$。事实上对原图的一份开边记录，把 $N_i(C)=\sum_{x\in C}f_i(x)$ 记在每个分量上。积分原中性分量的公平符号后，未归一密度准确为
$$
 e^{\,s_g\sum_i s_i h_i N_i(K)}
       \prod_{C\ne K}\cosh\!\left(\sum_i s_i h_i N_i(C)\right).    \tag{7}
$$
对边界因子，用 (2) 的带符号多源版本，包括中心化的任意线性组合，由绝对系数及全格协方差 Cauchy–Schwarz，其方差代理至多是 $\tau^2$。这个因子以 $O_{\boldsymbol u}(\tau)$ 的 $L^2$ 误差趋于 $e^{s_g\sum_i s_i u_i}$。中性乘积至少为一，其条件二矩由 $\cosh^2 v\le\cosh(2v)$ 及余图的零场磁矩生成函数上盖于 $e^{2\tau^2}$，对每个 $K$ 一致。于是 (7) 与上述常数的 $L^1$ 差是 $O_{\boldsymbol u}(\tau)$；归一化给总变差界。这也表明放开各号后，其边际趋于真正的星形 Ising 权 $\exp(\sum_i u_i s_gs_i)$。

在同一固定符号试验中，若 $s_i=s_g$，电极 $i$ 至 $K$ 实际新开的边数联合趋于相互独立、均值各 $2u_i$ 的 Poisson 变量；若两号相反，则该数恒为零。给定原开边及符号后，$K$ 上的这些边独立，开率 $1-e^{-2h_i f_i(x)}$。$\max_x h_i f_i(x)\to0$，而 $h_iN_i(K)\to u_i$ 依概率，后者由 (2) 及总变差得到。条件概率生成函数的乘积即给结论。一个中性分量用新边同时连两枚不同电极的概率趋零。逐原图可用
$\min\{1,4h_i h_j\sum_{C\ne K}N_i(C)N_j(C)\}$ 上盖。它在原 $\Phi$ 中的期望至多 $4h_ih_j\sigma_i\sigma_j$，因为给定 $K$ 后两个标记在同一中性簇的概率是自由余图二点；改回 (7) 只付上述总变差。因此释放全部号后，辅助顶点的实际连通划分收敛到以 $g$ 为中心的 FK 星形，各条星边独立，开率 $\tanh u_i$。这个试验保留了同一个真实边界簇和各自的原落点。

相同强度 $h_i$ 若放在普通自由盒或无限自由态，则整个自旋边际的总变差为 $O(\tau)$，由 GHS 或 (2) 的零场磁矩估计得到。透过同一普通 FK 簇连接两个电极的概率至多 $O(\tau)+4h_ih_j\sigma_i\sigma_j$。这里所有簇都属中性，(7) 的中性估计可直接用于全部簇。因此同一批越来越弱的磁场在自由图上不能建立上述星形通路。接线盒的趋一接触和时间周期薄膜的绕圈都不单独提供自由三维盒的超临界穿越与各相邻盒的接通。

## 只标确定的稀疏格点

上述几何也可完全用原有格点实现。取两枚或有限多枚互有正宏观间距的内片。令 $u_R\to\infty$ 且 $u_R/\min_i\mu_i\to0$，在每片以概率 $1-e^{-u_R f_i(x)/m_i}$ 独立保留 $x$。由于 (4)，标记和原边界簇的联合律下，第 $i$ 片没有标中 $K$ 的概率至多 $\exp[-u_R+u_R^2/(2\mu_i^2)]$。每片的期望标记数至多 $C u_R/(\mu_i\sqrt{q(R)})=o(q(R)^{-1/2})$。任给 $0<\delta<1-p/2$，同一片有两枚标记的格距小于 $R^\delta$ 的概率至多 $C R^{2\delta-2}q(R)^{-1}(u_R/\mu_i)^2=o(1)$。这是在二维片上的全部近点对求和，使用 $f_i\le1$、$m_i\asymp\mu_i R^2\sqrt{q(R)}$。

因而可在抽取物理图前就固定有限组疏集 $T_{i,R}$。每组的大小为 $o(q(R)^{-1/2})$，内部任两格点至少相距 $R^\delta$，而同一接线盒的 $K$ 以趋于一的概率分别命中所有组。用 Markov 对大小及给定标记后的未命中概率作选择即可。这里命中是各自至真实外边界的一条物理开路，它们可经不同外边界点而汇入 $g$。

把两组这样选出的点放回普通全格或有限自由图，即使每一组内部单独先接为一个电极，两个电极仍以趋于一的概率不相通。更一般地，任意不交有限集 $A,B$ 在普通有界度零场原图中分别钉扎时有
$$
 0\le \log\frac{Z(\sigma_A=+,\sigma_B=+)}
                  {Z(\sigma_A=-,\sigma_B=+)}
       \le C_{\beta_c}\sum_{x\in A,y\in B} G(x,y).                 \tag{8}
$$
左右先各固定 $A$ 整组，因翻转对称二者配分函数相等。再依次钉 $B$ 每一枚为正。在其它已钉符号任意固定时，将 $x\in A$ 的号由负改正，对一枚仍待查询的 $y\in B$ 的均值改变等于 $2\operatorname{Cov}(\sigma_x,\sigma_y)/(1-\langle\sigma_x\rangle^2)$，协方差在暂松开 $x$ 的图上计算。有限能使分母有一致正下界，DSS 使分子至多为原零场二点。$y$ 被钉正的概率也有一致正下界，故其概率对数的差至多 $C G(x,y)$。对 $x,y$ 依次求和即证。对应两个自由号电极的 FK 接通率是该对数比一半的双曲正切。因 $|T_i|\,|T_j|q(R)=o(1)$，比较成立于两个电极各自完全接线后的真实图。类似地，在未预先接线的外边界上仅钉 $b_R'$ 枚普通格点为正，中央 $S_i$ 的均值至多 $C b_R' R^2q(R)$；逐次增加正钉点时，用条件二点除以 $1+\langle\sigma_x\rangle\ge1$ 即得。因此要重建接线盒中 $m_i$ 的固定份额，至少要 $c\mu_i/\sqrt{q(R)}$ 枚这样的外钉点。

## 冷却内部原键后的穿透范围

设 $W$ 为相距外边界至少 $cR$ 的内立方体中的全部键，每个目标片点周围半宽 $c'R$ 的立方体都完全落在这个内区。令 $V(W)$ 为其键端点，$m_+(x)$ 为未冷却的当前接线盒中固定 $g=+$ 后的原磁化，$B_r=\sum_{Q_r}G(z)^2$、$\chi_r=\sum_{Q_r}G(z)$ 是全格临界量。定义
$$
 \mathcal V_W=|W| B_{CR}+\chi_{CR}\sum_{x\in V(W)}m_+(x)^2 .
$$
原盒保持相同边界，把 $W$ 内耦合改成 $\beta_c-t$，其余均为 $\beta_c$，记 FK 律 $\Phi_t$。对全部充分小的 $t\ge0$，有
$$
             \Phi_t(N<m/2)\le
                  \exp[Ct^2\mathcal V_W-\mu^2/16].                 \tag{9}
$$
这是对同一格点面片的真实下尾。边界共号只负责选取 FK 接线条件，未向内区另加补偿场。

先说明 (9) 的磁能预算。在有限铁磁图、任意非负场 $\mathbf H$ 下，令 $C_{ij}=\langle\sigma_i;\sigma_j\rangle_{\mathbf H}$、$m_i=\langle\sigma_i\rangle_{\mathbf H}$。两份独立自旋配上 $\tau_i=\sigma_i\sigma_i'$、$U_i=\sigma_i\mathbf1_{\tau_i=+}$、$V_i=\sigma_i\mathbf1_{\tau_i=-}$。给定 $\tau$，正、负域的两个符号场独立，正域耦合及外场分别是 $2J,2\mathbf H$，负域只有 $2J$。重叠的边际有 FKG 格条件，因为它的权为 $Z_{D_+}(2J,2\mathbf H)Z_{D_-}(2J,0)$；两个配分函数去掉独立自旋数后，GKS 给键、正单点场的对数超模性及单调性，诱导图并集只多正耦合。对正域取两点未截断磁矩是 $\tau$ 的增函数，对负域相应的两点是减函数。对 $e=\{i,j\}$、$f=\{k,l\}$，由
$\sigma_i\sigma_j-\sigma_i'\sigma_j'=2(U_iV_j+V_iU_j)$ 得
$$
 0\le\operatorname{Cov}_{\mathbf H}(\sigma_i\sigma_j,\sigma_k\sigma_l)
 \le\frac12\sum_{\substack{(a,a')=(i,j),(j,i)\\
                             (b,b')=(k,l),(l,k)}}
                 [C_{ab}+2m_am_b]\,C_{a'b'}.                      \tag{10}
$$
右端用 $EU_aU_b=(C_{ab}+2m_am_b)/2$、$EV_aV_b=C_{ab}/2$，并用重叠的正负单调性把两个条件期望的乘积上盖为期望之积。该式也允许两键共享一个顶点。[原重叠域的正关联](disagreement-slice-deficit.md)

应用到上述内部所有原键同幅降温时，固定正边界在内部图上留下非负场。DSS 给 $C_{ab}\le G(a,b)$，GKS 给 $m_a\le m_+(a)$。对 (10) 全部求和。两条 $G$ 之积按有界度及 Cauchy–Schwarz 至多 $C|W|B_{CR}$。$m_am_b G(a',b')$ 的和至多 $C\chi_{CR}\sum_{V(W)}m_+(a)^2$，因为 $a,a'$ 与 $b,b'$ 各是近邻，Schur 行和仍由一个固定倍范围的 $\chi$ 上盖。给定一份正边界自旋，$W$ 中的实际开边为满足键上独立的 Bernoulli，条件均值是开放参数乘 $\sum_{e\in W}(1+\sigma_e)/2$，条件方差至多 $|W|$。所以所有这批 FK 律下，开边计数的方差统一至多 $C\mathcal V_W$。

在 $W$ 上取 FK 自然参数 $\theta=\log(e^{2\beta}-1)$。其对数配分函数 $\Psi(\theta)$ 的二阶导数就是上述开边数方差。由 $\theta_c$ 降到 $\theta_c-s$ 的似然二阶矩对数是 $\Psi(\theta_c-2s)-2\Psi(\theta_c-s)+\Psi(\theta_c)$，至多 $C s^2\mathcal V_W$。小温差下 $s\le C t$，中间的更冷参数仍由同一估计控制。与 (3) 的 $b=\mu/2$ 合用 Cauchy–Schwarz 即得 (9)。

令 $L(\beta)$ 为原自由图阈值 $1/4$ 的 Simon–Lieb 锐长度。若 $t^2\mathcal V_W\le c_0\mu^2$ 且 $\mu$ 足够大，(9) 给 $E_{\Phi_t}N\ge c m$。对每个片点 $x$，揭示其周围半宽 $c'R$ 纯冷盒的外部，点 $x$ 的正边界磁化至多是该冷盒的全加磁化。只要停止集合仍在冷盒中，零场自由二点的 Simon–Lieb 边界和至多 $1/4$，反复作至多 $CL(\beta_c-t)$ 格的一步，支付 $\exp[-cR/L(\beta_c-t)]$。$L$ 过大时扩大常数即可。因此在此温度范围有
$$
           L(\beta_c-t)\ \ge\
             \frac{cR}{\log(C\sum_x f_x/m)} .                       \tag{11}
$$
这是从接线饱和得到的纯冷原模型长度下界。它没有给三维自由无限 FK 一条无限开路。时间周期的 $\mathbb Z^2\times(\mathbb Z/n\mathbb Z)$ 在每个固定 $n$ 只有两个无限方向；即使某点附近出现奇时间圈，其横向跨度也可以有限。三维自由盒、该薄膜及外边界统一的立方体，仍需分别核算近临界穿越。[锐长度的有限域停止与加号边界比较](critical-field-alternative.md#支付冷却所需的有限距离)

## 普通自由图中独立稀疏硬钉的相互作用

现在把外边界完全释放。在临界全格自由态内取互距固定正倍 $R$ 的有限枚二维面片，令 $X_i=\sum_x f_{i,x}\sigma_x/\sigma_i$ 为各自方差归一的磁化，$\rho_{ij,R}=\langle X_i X_j\rangle_0$。可先取有限自由盒，送盒到无穷后作尺度极限；亦可每个 $R$ 先选一枚足够大的有限自由盒逼近下述有限源磁矩。设各 $s_i\ge0$ 固定。在第 $i$ 片的每个 $x$ 以概率 $a_x=\tanh h_x$ **独立**保留格点，其中 $h_x=s_i f_{i,x}/\sigma_i$。记各稀疏集为 $T_i$，其并为 $T$。对任一组指定符号 $\epsilon_i$，令
$$
 Q_T(\boldsymbol\epsilon)=2^{|T|}
        P_0(\sigma_x=\epsilon_i,\ x\in T_i,\ \forall i).
$$
每种符号的相对二阶矩都有精确的自平均极限
$$
 \frac{Q_T(\boldsymbol\epsilon)}{E_T Q_T(\boldsymbol\epsilon)}
                       \longrightarrow 1 \quad\text{于 }L^2(dP_T),
 \qquad E_T Q_T(\boldsymbol\epsilon)=
 \frac{\langle \exp(\sum_i\epsilon_i s_i X_i)\rangle_0}
      {\prod_x\cosh h_x}.                                         \tag{12}
$$
此处只用二点条件，未用高斯磁场。给定一份或两份独立原零场自旋，分别积掉选点。首矩因子为 $1+a_x\epsilon_i\sigma_x$。二矩因子为 $1+a_x[\epsilon_i(\sigma_x+\sigma'_x)+\sigma_x\sigma'_x]$。令 $O_R=\sum_x a_x\sigma_x\sigma'_x$。二维片上 $\sum_yG(x,y)^2$ 有一致上盖，因为 $p>1$；有限个面片的和有同样上盖。因此
$$
 E_0^{\otimes2}O_R^2
  =\sum_{x,y}a_xa_yG(x,y)^2
  \le C\sum_xa_x^2\le C_{\boldsymbol s}/[R^2 q(R)]\to0 .
$$
条件化第一份自旋，由 DSS 比较绝对系数，另一份的带号磁矩生成函数给 $E_0^{\otimes2}e^{uO_R}\le\exp[u^2(\sum_i s_i)^2/2]$，任意实数 $u$ 可用。故 $e^{O_R}\to1$ 于 $L^2$。令 $H=\sum_i\epsilon_i s_i X_i$，二矩因子乘积是 $\exp[H(\sigma)+H(\sigma')+O_R+O(\sum h_x^2)]$，末项逐记录一致。$E_0 e^{2H}$ 有同一磁上盖。Cauchy–Schwarz 给 $E_T Q_T^2=(E_0e^H)^2+o(1)$，且 $E_0 e^H\ge1$，$\prod\cosh h_x\to1$，即得 (12)。

取两片、强度 $s,t>0$。在每个 $T_i$ 内部将点接作同一自由号，整个三维图其余地方仍是原来的自由图。令 $P_{\mathrm{conn}}(T_1,T_2)$ 为这两枚电极在所得 FK 律的实际连通率。给定稀疏点集，此率严格等于 $\tanh\{\tfrac12\log[Q_T(+,+)/Q_T(-,+)]\}$。沿高斯 Riesz 切向若 $\rho_{12,R}\to\rho$，则以对外选点的概率有
$$
 P_{\mathrm{conn}}(T_1,T_2)\longrightarrow\tanh(\rho s t).         \tag{13}
$$
因为原零场联合磁矩生成函数收敛到协方差为 $\rho$ 的高斯值，(12) 可同时应用于两种号。实际电极间连接总有一条全由原键组成的 $T_1$ 至 $T_2$ 路径：只保留第一次碰 $T_2$ 前最后一次碰 $T_1$ 以后的部分。每片的期望点数为 $(1+o(1))s_i\sum_x f_{i,x}/\sigma_i\asymp s_i/\sqrt{q(R)}$，相对涨落趋零。这给出了普通自由图上两枚内部稀疏电极的有限临界强度窗。

还可以只给一片硬钉。令外片为 $Y=X_2$、普通未钉内片为 $X=X_1$，保留 $\rho_R\ge c$、$d_R=-\kappa(X,Y,Y,Y)\to0$。以任意足够慢的 $s_R\to\infty$ 使 $s_R^2d_R\to0$，并使单外片的 (12) 延伸至该强度。真实远磁场 $s_R Y$ 下，已有混合响应给
$$
 \frac{\rho_R s_R}{1+d_R s_R^2/(6\rho_R)}
       \le E_{s_RY}X\le\rho_Rs_R .                                 \tag{14}
$$
给外片添一个 $+$ 电极，实际耦合为 $s_R f_{2,y}/\sigma_2$。设 $K$ 是其 FK 簇，$N_X=\sum_{x\in K}f_{1,x}$。与 (2) 完全相同的 DSS 及条件化证明给 $P_{s_RY}(N_X<c_1s_R\sigma_1)\le e^{-c_2s_R^2}$。在这张图仅揭示新电极的开放落点 $T_2$。给定 $T_2$ 后，剩余原有边严格服从只将 $T_2$ 全钉正的普通原图 FK 律。确实，在每个外片点，关闭电极边给自旋权 $e^{-h_y}$，不依符号；开放给 $e^{-h_y}(e^{2h_y}-1)\mathbf1_{\sigma_y=+}$。故 $T_2$ 的物理边际相对 (12) 的独立选点律，密度恰为 $Q_{T_2}(+)/E_{T_2}Q_{T_2}(+)$。其总变差趋零。[原混合磁响应 MR2](../../critical-3d-ising-conformal-limit-phase-2-session-4/work/mixed-source-response.md#1-result-and-original-model-scope)

由 Markov 转回独立选点，以趋于一的概率，对抽得的 $T_2$，只钉这些点便有
$$
 P_{T_2,+}\bigl(N_X<c_1s_R\sigma_1\bigr)
                                      \le e^{-c_2s_R^2/2}.            \tag{15}
$$
其中的 $N_X$ 是由原键到达某个 $T_2$ 点的中央面磁权。可再独立以强度 $u_R f_{1,x}/(s_R\sigma_1)$ 的 Poisson 标记抽中央格点，$1\ll u_R\ll s_R$。在 (15) 的大质量事件上，漏掉所有格点的条件概率至多 $e^{-c_1u_R}$。故典型的中央测试集只有 $O(u_R/[s_R\sqrt{q(R)}])=o(q(R)^{-1/2})$ 枚，仍在只钉 $T_2$ 的物理律下以趋一概率触达远钉点。任意 $\delta<1-p/2$ 时，所有同片格点间距还可同时大于 $R^\delta$，只需令 $s_R$ 充分慢，用 (8) 前的近对计数。

若将两个完整面片分别设作同一号，在原图内也有真压强下界 $\log[Z_{++}/Z_{+-}]\ge 3\rho_R^3/d_R$。为证，先让外场 $sY$ 保持有限。对内磁场 $\pm tX$ 用 (4) 的自旋证明，再优化 $t=2E_{sY}X$，给相反与相同的压强差至少 $2(E_{sY}X)^2$。同号与异号的压强差随两个非负场强各自单调，由 FKG 逐坐标比较相反场即得。取 $s=(6\rho_R/d_R)^{1/2}$ 后再将两磁场送到无限即可。(13)–(15) 把外边界释放后的源、真实原键路径及两组各自支付的格点数分开确定；把远片的硬钉也撤掉，原零场盒穿越还需另证。
