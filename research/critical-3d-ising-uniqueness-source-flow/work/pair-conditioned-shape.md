# 由同一批二点尺度比较四端接通与未接通

取原三维临界自由态，$g(x)=e^{-|x|^2/2}$，$V_R=E(\sum_xg(x/R)\sigma_x)^2\asymp R^3\chi_R$，$P=\limsup\log\chi_R/\log R\in[3/2,2]$。以下先按两对真实二点抽半径与端点，再查看两份有源电流并图中的接通事件。这样得到的接通与未接通两类，在同一套单位下有相同的内禀半径律。可以进一步估计两对端点分别收缩时，接通在全部配对中所占的比例。

## 格上的抽样

在有序格端点 $\boldsymbol x=(x_1,\ldots,x_4)$ 上定义三个计数测度，其权分别是
$$
 D_{12|34}=G(x_1-x_2)G(x_3-x_4),\qquad
 C=-\tfrac12\kappa_4(\sigma_{x_1},\ldots,\sigma_{x_4}),\qquad
 N=D_{12|34}-C .
$$
四点换源给 $C/D_{12|34}$ 恰为按 $12,34$ 给定源的独立两电流并图中四端相连的概率。相同标签按对称差取流源，事件保留标签所在点。特别地，对三个配对中的每一个均有 $0\le C\le D_{ij|kl}$。以下记 $D=D_{12|34}$，$\Phi(\boldsymbol y)=e^{-|\boldsymbol y|^2/2}$。在固定实半径 $R$，$\Phi(\boldsymbol x/R)D(\boldsymbol x)/V_R^2$ 是概率，接通的边际概率为
$$
 p_R=\frac{\sum_{\boldsymbol x}\Phi(\boldsymbol x/R)C(\boldsymbol x)}{V_R^2}
     =\frac{3-EY_R^4}{2},\qquad Y_R=V_R^{-1/2}\sum_xg(x/R)\sigma_x .
$$
$p_R\asymp d_R$，其中 $d_R$ 采用题面的固定紧窗。为比较四阶，紧窗可被常数倍高斯支配，高斯可被带可和系数的参考窗平移之和支配，再用逐元非负与四槽 Hölder。方差同理。[原格四端及窗比较](connected-endpoint-record.md)

置 $b=6+2P$。取 $\epsilon_i\downarrow0$ 和 $T_i\to\infty$ 使 $\epsilon_i T_i\to\infty$、$V_{e^{T_i}}^2e^{-bT_i}\ge e^{-\epsilon_i T_i/10}$。抽 $R=e^t$ 的概率为
$$
 W_i(dt)=Z_i^{-1}w_i(t)e^{-bt}V_{e^t}^2\,dt,\qquad
 w_i(t)=e^{-\epsilon_i|t-T_i|},\quad t\ge0 .                         \tag{1}
$$
由 $V_R$ 的上增长指数，各 $Z_i$ 有限；在 $[T_i,T_i+1]$ 用单调性下盖可见每一固定初段的概率趋零。式 (1) 在读取任何连通四点之前即可确定。它与[按接通质量选半径](connected-endpoint-record.md)所用的权重一般不同。

## 带接通标记的共同半径律

对 $L=D,C,N$ 令 $L_R(E)=L(RE)/V_R^2$，并在 (1) 下共同取均值测度的模糊收敛子列，记作 $\bar L$。也可把真实单尺度场律、$p_R$ 和三测度一起取分布极限。任一固定倍数盒中，$C_R,N_R\le D_R$，而 $D_R$ 的质量至多 $C(1+s)^{12}$，这里盒半径为 $s\ge1$。用 $O((1+s)^3)$ 个边长 $R$ 的盒覆盖，任意两盒配对用方差的 Cauchy–Schwarz 即得。故高斯权下的质量及矩一致紧，$\int\Phi\,d\bar D=1$。同样在任意固定 $a>0$，
$$
 \bar L(aE)=a^b\bar L(E).                                            \tag{2}
$$
在紧支连续测试上将 (1) 中 $t$ 换为 $t+\log a$，$V^2$ 恰消去，余下权比在 $e^{\pm\epsilon_i|\log a|}$ 之间，固定起点的边界项趋零。三份测度所用子列和齐次指数均相同。

在已除以 $R$ 的坐标中做正交变换
$$
 c=(y_1+y_2+y_3+y_4)/2,\quad u=(y_1-y_2)/\sqrt2,\quad
 v=(y_3-y_4)/\sqrt2,\quad w=(y_1+y_2-y_3-y_4)/2 .
$$
任一 $\bar L$ 在 $c$ 方向平移不变。事实上在每个实半径把共同平移向量舍入到最近格点，再用紧测试的一致连续性和盒质量上盖。故 $\bar L=dc\,\eta_L(du\,dv\,dw)$，其中 $\eta_L$ 的齐次指数为 $b-3$。$\bar D$ 对每一对的共同平移亦不变，故另有 $\bar D=dc\,dw\,\xi(du\,dv)$，$\xi$ 的指数为 $b-6=2P$。这些正指数排除了相应原点的质量。正齐次测度按极坐标分解成 $r^{h-1}dr$ 乘球面有限测度，其中 $h$ 为其指数。

以 $\Phi$ 加权后，$c$ 是独立的三维标准高斯。令 $J$ 为接通标记、$\Omega=(u,v,w)/|(u,v,w)|$、$E=(|u|^2+|v|^2+|w|^2)/2$。从 (2) 对两种标记分别分解，有
$$
 E\sim\operatorname{Gamma}(P+3/2,1),\qquad E\ \text{与 }(\Omega,J)\text{ 独立}.   \tag{3}
$$
因此在有正概率的每一类上都得到同一 Gamma 律，接通的条件概率在这份尺度平均中只依赖形状方向。按原配对、在揭开标记之前，$w$ 独立于 $(u,v)$ 且为标准高斯，$(|u|^2+|v|^2)/2$ 另服从 $\operatorname{Gamma}(P,1)$。所以
$$
 H=\frac{|u|^2+|v|^2}{|u|^2+|v|^2+|w|^2}
       \sim \operatorname{Beta}(P,3/2).
                                                                    \tag{4}
$$
这些都是对真实半径取平均后的联合律；单枚切线并未因此获得齐次性。

## 两个指定短对附近的接通比例

对 $0<\delta<1/4$，考察两对同时靠近的方向事件 $A_\delta=\{(|u|^2+|v|^2)^{1/2}\le\delta |w|\}$。在上述任意抽样极限中，
$$
 \Pr(A_\delta)\asymp_P\delta^{2P},\qquad
 \Pr(J=1,A_\delta)\le C\delta^6,\qquad
 \Pr(J=1\mid A_\delta)\le C\delta^{6-2P}.                            \tag{5}
$$
第一式由 (4) 积分。第二式用 (3) 只须在 $1\le E\le2,\ |c|\le1$ 上估计；这两个限制给与 $(J,\Omega)$ 无关的固定因子。在该区域且 $A_\delta$ 成立时，所有跨对距离包括 $|y_1-y_3|,|y_2-y_4|$ 夹在两个正的绝对常数之间。MMS 及定倍易感率比较给 $G(x_i-x_j)\le C\chi_R/R^3$ 于此紧环带。故每个格四元组的 $C_R$ 权由交叉配对 $D_{13|24}/V_R^2\le C R^{-12}$ 控制。传至极限得到该区域的 Lebesgue 密度上界（在稍大跨对环带上先对连续非负测试证明）。$c,w$ 的允许体积有界，$(u,v)$ 的六维体积是 $O(\delta^6)$，即得。$6-2P\ge2$。同理可换任一配对。特别地，未接通类在所有这些抽样极限都有一致正的质量，即使原缺口还未选定。这个上界把成对收缩的角区与所有六个距离同阶的角区区分开来。


还可把两短对限制在固定位置和半径带内，取得对**每个**晚实半径有效的版本。记 $B_\delta=\{|c|\le1,\ 1\le |w|\le2,\ |u|,|v|\le\delta\}$，这里沿用除以 $R$ 的坐标。存在固定 $\delta_0>0$，对 $R^{-1}\le\delta\le\delta_0$ 有
$
 \Pr_R(B_\delta)\asymp(\chi_{\delta R}/\chi_R)^2,\qquad
 \Pr_R(J=1\mid B_\delta)\le
 C\delta^6(\chi_R/\chi_{\delta R})^2\le C'\delta^2.                  \tag{6}
$
上盖计数时先定两对各自的第一端，再对两个短差分别求和。下盖将两枚第一端放入以 $\pm(3/4)Re_1$ 为中心的两个小宏观球，短差各限制在半径 $c_0\delta R$；两个中心条件即自动满足，高斯权一致有下界。固定倍率的易感率可比，包括最后的格层。接通分子用交叉配对，与 (5) 一样每个四元组至多 $CR^{-12}$，相应元组数至多 $CR^6(1+\delta R)^6$。末项用原轴 Stieltjes 界 $\chi_R/\chi_r\le C(R/r)^2$。[原两尺度的磁化率比](relative-momentum-profile.md)

取固定小 $\delta$ 即在所有晚半径给 $1-p_R\ge c>0$。更细地，令 $\delta=\alpha\sqrt{p_R}$，其中 $\alpha$ 为足够小的模型常数，使 (6) 至多为 $p_R/2$。单自旋下界 $p_R\gtrsim R^{-5/3}$ 保证 $\delta R\ge1$。揭开接通标记前，$B_\delta$ 的概率至少 $c\delta^4\ge c' p_R^2$；接通条件下该事件的概率至多减半。故接通端点与原配对端点两种四窗几何律的总变差在每个晚实半径至少为 $c p_R^2$。同时，此二元事件给出方向为接通律相对于配对律的相对熵下盖 $c p_R^2$：若 $B_\delta$ 在两律下的概率为 $b'\le b/2$ 和 $b$，则由 Bernoulli 相对熵或 Hellinger 界，散度至少 $(\sqrt b-\sqrt{b'})^2$。这个差异通过两个真实的短自旋对测得，无需知道 $P$ 或反泡估计。

## 接通条件下的尺度偏重

在 $P>3/2$ 的分支，若采用仓内尚待独立复核的反泡估计
$$
 d_R\ge c\chi_R^2/(R^3\mathfrak B_R),\qquad
 \mathfrak B_R=\sum_{x\in Q_R}G(x)^2 ,
$$
则 (1) 还满足 $\limsup_i E_{W_i}(1/p_R)<\infty$。[反泡输入及状态](susceptibility-power-bound.md)

具体地，记 $s=2P-3>0$、$\ell(t)=e^{-2Pt}\chi_{e^t}^2$，则 $Z_i\asymp\int_0^\infty w_i\ell$。MMS 逐二幂壳给 $\mathfrak B_{e^t}\le C[1+\int_0^t e^{-3v}\chi_{e^v}^2\,dv]$（半径的固定倍率由倍增吸收）。故 $Z_i E(1/p_R)\le C\int_0^\infty w_i(t)e^{-st}\mathfrak B_{e^t}\,dt$。用 $w_i(t)\le w_i(v)e^{\epsilon_i(t-v)}$ 并交换非负积分，右侧至多
$$
 \frac C{s-\epsilon_i}
 \left[w_i(0)+\int_0^\infty w_i(v)\ell(v)\,dv\right].
$$
且 $w_i(0)/Z_i\to0$。于是沿任何联合极限，所抽实际切线的 $p$ 几乎必然为正，由 Fatou 和固定窗矩收敛即得。若 $W_i^+$ 为先按 (1) 抽取再以接通为条件的尺度律，$dW_i^+/dW_i=p_R/Ep_R$。对任何尺度事件 $A$，在所有充分大的 $i$ 上同时有
$$
 W_i^+(A)\le K W_i(A),\qquad W_i(A)\le K\sqrt{W_i^+(A)} .
$$
第二式来自 $E[1_A]\le (E[1/p_R]\,E[p_R1_A])^{1/2}$。因此在该分支接通抽样与二点抽样的渐近零概率事件相同。已有[质量谱抽样](weighted-mass-spectrum.md)从二点增长选非高斯场；此处把一个给定配对、两份有源电流、原场及其接通概率置于同一次抽样，还给出 (5) 的形状限制。$P=3/2$ 时核 $e^{-s(t-v)}$ 失去可积性，(2)–(5) 仍成立；若接通平均质量为零，(3) 只在未接通类上给出条件律。比较两个任意晚半径在四端分离角区的接通权，仍是原场唯一性所缺的一步。
