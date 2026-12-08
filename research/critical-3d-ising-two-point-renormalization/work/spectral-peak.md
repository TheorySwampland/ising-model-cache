# 孤立质量峰与原磁窗的四阶缺口

[上批的正谱](endpoint-density.md)在每个质量峰附近都接近一个自由有质量场。原 Ising 相互作用给这种接近加上一项限制。写
$$
 q(n)=G(ne_1),\quad \chi_R=\sum_{Q_R}G(x),\quad
 B_R=\sum_{Q_R}G(x)^2,\quad Q_R=[-R,R]^3\cap\mathbb Z^3 .
$$
固定非负光滑紧支撑体窗，在一枚固定立方上有正下界。其磁化方差归一的四阶缺口记为 $d_R$。

本稿接用两项原模型研究结果。[原窗反泡界 (2)](../../critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md)给
$$
 d_R\ge c\,\chi_R^2/(R^3 B_R).
 \tag{1}
$$
[单质量刚性](../../critical-3d-ising-stress-scale-path/work/single-mass.md)适用于原零场临界最近邻磁场的实际矩子列。若该子列协方差是 $cY_M+\gamma\delta_0$，其中 $Y_M(x)=e^{-M|x|}/(4\pi|x|)$、$c>0$、$M,\gamma\ge0$，则其四阶累积量为零。原证明使用九个晶格方向的反射正性及原四点配对上界。也可用[有限质量族的刚性](../../critical-3d-ising-stress-reconstruction/work/finite-spectrum-rigidity.md)。沿协方差收敛的尺度先用原场紧性抽取全矩子列，故若每个这样的子列均被同一刚性判定，整列的 $d_R$ 都趋零。这里沿用上述原稿的证明状态。

## 峰尺度的检验

取 $1<a\le2$，令
$$
 r_j=e^{j^a},\qquad h_j=\log(r_{j+1}/r_j),\qquad
 w_j=j(r_j r_{j+1})^{-1/4},\qquad
 L(r)=\sum_{j\ge1}w_j e^{-r/r_{j+1}},\qquad H_j=w_j^2r_{j+1}=j^2e^{h_j/2}.
$$
检验这份径向谱能否描述原格的大距离二点。若 $G(x)=L(|x|)/(4\pi |x|)+O(|x|^{-2})$ 各方向一致，则在峰尺度 $R_j=\lfloor r_{j+1}\rfloor$ 上，三维窗方差归一的协方差趋于单位质量 Yukawa 核乘以同一窗选定的正常数。

事实上，远离原点时 $L(tR_j)/w_j\to e^{-t}$，对紧 $t\in(0,\infty)$ 区间一致。更早的峰在此指数衰减，更晚的权重和为 $o(w_j)$。为控制可能的体接触，用三维球壳求和，单个核在半宽 $s$ 的方块内贡献至多 $C w_i\min(s^2,r_{i+1}^2)$。全部旧峰的贡献至多 $C w_{j-1} r_j^2=o(w_j R_j^2)$，因为 $w_i r_{i+1}^2$ 的相邻比趋于无穷。在 $Q_{\epsilon R_j}$ 内，当前峰及未来各峰至多贡献 $Cw_j\epsilon^2R_j^2$。原格绝对余项的和为 $O(R_j)=o(w_jR_j^2)$。用 $t\sim1$ 的正壳作下界，便有 $\chi_{R_j}\asymp w_jR_j^2$，且先取尺度极限再取 $\epsilon\downarrow0$ 时没有原点质量。卷上任意固定平滑源后即可按实际窗方差定标。

峰的平方泡满足
$$
 B_{R_j}\asymp 1+\sum_{i\le j}H_i.                                  \tag{2}
$$
下界在不交壳 $r_{i+1}/2<|x|<r_{i+1}$ 上保留第 $i$ 峰。上界在每段 $[r_i,r_{i+1}]$ 分成三部分。当前及将来部分的 $L^2(dr)$ 积分至多 $Cw_i^2r_{i+1}$，前一峰的平方积分至多 $Cw_{i-1}^2 r_i$，更早峰总和的绝对值至多 $C\exp[-r/r_{i-1}]$，在该段的平方积分至多 $C r_{i-1}\exp[-2r_i/r_{i-1}]$。对于 $a>1$ 后项按 $i$ 可和。按单位格壳计数得到同一上界；夹在球与方块之间只会多出末端固定倍宽的壳，费用 $O(H_j)$。原格 $O(|x|^{-2})$ 余项有有限总平方和，平方根三角不等式将它吸收在 (2) 内。下界在固定略缩小的壳取得，可忽略有限个早峰。

当 $a=2$，$H_j/H_{j-1}\to e$。于是 (2) 为 $B_{R_j}\asymp H_j$，(1) 在这些半径给 $d_{R_j}\ge c'>0$。同一批半径的单位质量 Yukawa 协方差由原 Ising 刚性给 $d_{R_j}\to0$。这排除了上一批的具体正谱作为原模型径向谱的可能，且容许上述方向一致的格点余项。

## 改慢峰高后，两条定性估计所付的费用

若 $1<a<2$，则 $h_j\to\infty$、$h_j-h_{j-1}\to0$，$H_j/H_{j-1}\to1$。因此 $(H_{j-1}+H_j)/(1+\sum_{i<j}H_i)\to0$：保留任意固定数目的末项作下界，再令所保留的数目趋于无穷。在 $r_j\le R\le r_{j+1}$ 上用前述体壳上盖和已完成各峰的泡下盖，
$$
 \frac{\chi_R^2}{R^3 B_R}\le
 C\frac{(w_{j-1} r_j^2)^2/R^3 +w_j^2R+1}{1+\sum_{i<j}H_i}
 \le C'\frac{H_{j-1}+H_j+1}{1+\sum_{i<j}H_i}\longrightarrow0 .       \tag{3}
$$
这对整段半径一致。在峰尺度上，反泡能保证的缺口容许与刚性要求的零极限同时成立。

这个慢峰谱仍有 $p_*=3/2$ 且端点高振幅集合的对数密度恰为 $1/2$。在每段去掉起始 $3\log j=o(h_j)$ 的对数宽度后 $L(r)\asymp w_j$，分界在对数中点减 $2\log j+O_K(1)$；其余验证与[端点密度证明](endpoint-density.md)相同。在峰尺度上同时比较两侧的速率，[有限格上的四阶上界](quantitative-single-mass.md)排除了这整族慢峰。
