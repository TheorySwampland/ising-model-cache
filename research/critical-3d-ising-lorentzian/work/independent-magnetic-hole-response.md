# 多枚真实四端孔的联合删除与一枚固定软磁源

沿用[单枚四端孔的高动量读数](high-momentum-hole-response.md)的 $H,h,\delta_R,r=R\epsilon_R$、$\epsilon_R=\delta_R^\zeta$、磁协方差 $\mathcal V_J$ 及软输入 $b^f$。仍假设正则 $1<p<3/2$、所有磁化切向高斯，并按所给向后记录取尺度。以下的孔来自各自独立的原四端已接通记录。只删每枚原分量在一枚有正质量的固定端窗内的部分，再把这部分按独立平滑的格点平移放进同一工作区。由此得到一张共同的真正最近邻余图 $D_m$。

设 $0<\gamma<3-2p,\ 0<\zeta<1/6$。给定失败概率 $0<\eta<1$，可取 $m=\lfloor c_\eta/\sqrt{\delta_R}\rfloor$，较小的 $c_\eta>0$ 固定。则
$$
 P\left\{\mathcal E_{R,r}(D_m;f)\ge
           c'_{\eta,\gamma}\delta_R^{-1/2-\zeta\gamma}\right\}\ge1-\eta .
                                                                        \tag{1}
$$
$\mathcal E$ 的高动量区、全图方差成本及同一固定软磁源均见前稿 (1)。对任一预先固定、充分缓慢增长的 $J_R\to\infty$，改用 $m=\lfloor1/(J_R\sqrt{\delta_R})\rfloor$，则每一对固定平滑紧磁源的余图协方差依概率恢复到全图，(1) 右侧门槛仅多除以 $J_R$。任意有限组软源可同时使用。这里的联合删除通过多个独立抽样的几何集合实现，每枚采样的真实四端条件权均已规定。

## 合并原孔的费用

按单孔稿取窗内质量 $\mu$，只保留 $\mu(1)\ge c_0$ 的记录，$c_0>0$ 预定得使概率至少 $1/2$。令 $\nu=\mu/\mu(1)$。条件化仅使前稿 (3) 的能量费用和原裸磁腿命中上盖至多增加固定因子。对封闭包住 $\operatorname{supp}\mu$ 的格窗取 $S=K\cap RB$。对任何两个宏观平滑非负紧磁源，一份在全图取出的有序单色骨架 $\Gamma$ 命中独立 $S$ 的概率（乘自己的二点）至多 $C\sqrt{\delta_R}$，因为 $S\subset K$ 且[独立裸磁腿的双向估计 (1)](connected-current-bare-probe.md)适用。对固定紧集内的平移也统一：将移动转到两枚外端的格权，再以一个较大的固定正体源支配其未归一权即可。

令 $\tau_i$ 独立按 $R^{-3}\varphi(u/R)$ 的归一格点质量取值，其中 $\varphi$ 为固定的紧光滑概率密度。在全图独立抽上述成对的 $(S_i,\nu_i)$，随后共同平移 $\tau_i$，仍用同一符号表示。置 $D_m=H-\bigcup_i S_i$、$\bar\nu=m^{-1}\sum_i\nu_i$、$b_R=E\nu_i$。$b_R$ 是在固定工作窗内逐点至多 $C R^{-3}$ 的确定概率荷。对任意确定删点集 $A$，磁二点损失至多为原二点乘有序骨架命中 $A$ 的概率，因为避障的同一骨架在删图中的未归一权只增。对 $\bigcup_i S_i$ 逐骨架取并集，便有
$$
 E[(\mathcal V_H-\mathcal V_{D_m})(b^{g_1},b^{g_2})]
                      \le C_{g_1,g_2}m\sqrt{\delta_R}.                \tag{2}
$$
可直接在格点上取 $g_i\ge0$ 紧光滑包络，也可用 $b_R$ 替一槽。全图未归一骨架权对两端非负线性，故不要求每对格点有统一的非零四点率。对有符号光滑源将逐项损失按正包络支付。[真实避孔骨架权](first-backbone-meeting.md) · [四端条件律中的磁损失](connected-current-response.md)

## 把高动量电荷的能量按真实独立样本平均

取前稿的低通 $P_r$，令 $a=(I-P_r)\bar\nu$。独立性与全图磁协方差的正定性给
$$
 E\mathcal V_H(a,a)\le
      \frac C m\,\epsilon_R^\gamma+
      \mathcal V_H((I-P_r)b_R,(I-P_r)b_R)
      \le \frac {C'}m\,\epsilon_R^\gamma .                            \tag{3}
$$
第一项由前稿的近对角能量和 (5)–(6) 得，平移不改全图成本。说明第二项可略。$b_R$ 是固定光滑平移律与一份在 $RB$ 内的概率荷的卷积。对每个固定整数 $N$，$|(I-P_r)b_R|$ 的一范数至多 $C_N\epsilon_R^N$，且逐点以 $C_N R^{-3}\epsilon_R^N(1+\operatorname{dist}(x,RB')/R)^{-N}$ 上盖，$B'$ 稍大而固定。可先在连续宏观坐标对 $\varphi$ 的平移卷积作任意阶 Taylor 展开。$P_r$ 的格核总质量为一、各正整数阶矩为零，源于其 Fourier 乘子在原点邻域恒为一；绝对第 $N$ 阶矩为 $O_N(r^N)$。在固定窗外以更高 Schwartz 尾阶数估计同一余项。求格胞和即得所称界。再按 $G/h$ 的局部行和控制磁能。取 $N$ 充分大，$\epsilon_R=\delta_R^\zeta$，$m\le \delta_R^{-1/2}$，即得 (3)。

在宏观上，$P_r\bar\nu$ 与光滑的 $b_R$ 有下述一范数误差：
$$
                E\|P_r\bar\nu-b_R\|_1
                  \le C(m\epsilon_R^3)^{-1/2}+C_N\epsilon_R^N.       \tag{4}
$$
事实上每枚 $\nu_i$ 是单位质量，$\|P_r\nu_i\|_{\ell^2}\le C r^{-3/2}$。由独立性，中心化均值的期望平方二范数至多 $C/(m r^3)$；在大小 $O(R^3)$ 的工作窗中用 Cauchy–Schwarz。稍大窗外的绝对尾质量由 $\|P_r\|_{\ell^1}$ 的 Schwartz 尾控制。中心项再用 (3) 附近的一范数估计即可。对上述两个 $m$，$m\epsilon_R^3\to\infty$，后一版本可取 $J_R=\delta_R^{-o(1)}$。

## 在同一余图读取固定软输入

$\bar\nu$ 的全部格点都已被删除。全格 $h^{-1}G|b^f|$ 有一致上盖，故 (4) 使
$$
             \mathcal V_{D_m}(a,b^f)
                        =-\mathcal V_{D_m}(b_R,b^f)+o_P(1).         \tag{5}
$$
$f$ 是单孔稿中非负的固定低通函数。先在它的正区取非零紧光滑 $0\le g\le f$。工作窗内 $b_R$ 的总质量为一，穿孔紧集上的磁二点下盖使 $\mathcal V_H(b_R,b^g)\ge c>0$。式 (2) 及磁核的逐点正性给 $\mathcal V_{D_m}(b_R,b^f)\ge c/2$，在 $m=c_\eta/\sqrt{\delta_R}$ 时概率至少 $1-\eta/3$，只需先缩小 $c_\eta$。在 $m\sqrt{\delta_R}\to0$ 时该概率趋一。结合 (3) 的 Markov 界与 (5) 即得 (1)。全图中同一高通电荷和 $b^f$ 严格正交。此结果给出真实多孔图响应的定量放大，尚需从这样的图依赖高动量读数返回未删图的固定磁读数。

## 将响应限制到两端都可控的格动量带

给每枚已抽出的窗内四端孔再加宽 $s=\lfloor\delta_R^{-\tau}\rfloor$ 格，$0<\tau$、$2\tau+3\zeta<1/2$。从全图删除这些邻域的并，记为 $D_{m,s}$。有常数 $C_0$，使 (1) 中的上确界可改为只取 Fourier 支撑满足
$$
          \frac{\delta_R^{-\zeta}}R < |k|_\infty
                                  \le C_0\delta_R^\tau                \tag{6}
$$
的实磁电荷。具体地，对一枚加宽孔以概率至少 $1-\eta$ 得到的下盖为 $c_\eta\delta_R^{-\zeta\gamma}$。取 $m=\lfloor c_\eta\delta_R^{-1/2+2\tau}\rfloor$，同一成功概率下的下盖为 $c'_\eta\delta_R^{-1/2+2\tau-\zeta\gamma}$。这些试探的微观动量上限趋零，宏观动量下限趋于无穷。

真实连通性在这里省去一整个格距因子。在保留的记录上 $|K\cap RB|\ge c_\eta R^3h$，所以 $K$ 的格直径远大于 $s=\delta_R^{-\tau}=R^{o(1)}$。若原有序骨架 $\Gamma$ 含 $z$ 且 $\operatorname{dist}_\infty(z,S)\le s$，取最近的 $x\in S$。从 $x$ 沿真实分量 $K$ 走到 $Q_s(x)$ 外，可在其中选出至少 $s$ 枚不同格点 $x_j$。对每个不同的位移 $u_j=z-x_j$，$\Gamma$ 均实际命中 $K+u_j$，且 $|u_j|_\infty\le2s$。于是逐记录有
$$
 {\bf1}_{\Gamma\cap N_s(S)\ne\varnothing}
     \le s^{-1}\sum_{|u|_\infty\le2s}
                        {\bf1}_{\Gamma\cap(K+u)\ne\varnothing}.       \tag{7}
$$
右边允许在完整分量中继续到窗外，所用裸磁腿命中上盖本来即针对整个 $K$。每个平移对固定光滑非负试验的未归一命中仍至多 $C\sqrt{\delta_R}$，常数对这批 $o(R)$ 平移一致。对 $m$ 枚孔使用 (7)，故 (2) 的 $m$ 只改作 $C m s^2$。

令 $\ell_*=\lfloor c_* s\rfloor$，$c_*>0$ 为足够小的固定常数。取
$$
                           a'=(P_{\ell_*}-P_r)\bar\nu .
$$
$r=R\delta_R^\zeta$ 且 $\delta_R=R^{-o(1)}$，故 $2\ell_*<r$。两个乘子之差只有 (6) 频带，且在每个 $k$ 处绝对值至多 $|1-\widehat P_r(k)|$。因此 (3) 对 $a'$ 的全图成本仍成立。$P_{\ell_*}\bar\nu$ 在全部加宽孔之外剩余的绝对总质量至多 $C_N(\ell_*/s)^N$，对每枚原格记录求格卷积尾即可。缩小 $c_*$ 后，其在 $D_{m,s}$ 对 $b^f$ 的磁配对至多是 (5) 的主项下界的八分之一。另一槽 $P_r\bar\nu$ 仍由 (4) 还原 $b_R$，因为 $m\epsilon_R^3\to\infty$。用 $m s^2\sqrt{\delta_R}\le C c_\eta$ 代入上述 (2)，即可重复 (5) 及 Markov 抽选，得到多孔结论。若希望同时让每组固定光滑源的损失依概率趋零，仍可把 $m$ 再除以一个充分慢的发散因子。

单枚加宽孔的原质量与能量直接使用前稿 (3) 与 (6)。此时 $P_r\nu$ 同删图损失配对的紧窗费用为 $C_M\epsilon_R^{-3}s^2\sqrt{\delta_R}=o(1)$，远尾仍由全图行和支付。再将被删的 $\nu$ 换成 $P_{\ell_*}\nu$ 只花同样的卷积尾。这证明单孔式。频带 (6) 的余图包括明确规定的 $s$ 格邻域；在仅删除原分量的余图，已有的结论是 (1) 的单侧动量限制。
