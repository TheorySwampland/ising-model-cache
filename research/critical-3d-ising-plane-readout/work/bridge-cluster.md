# 普通 FK 跨窗簇与一次重新着色

沿用[镜像回归](mirror-regression.md)的正磁窗 $X,Y=\theta X$、单位方差、跨面协方差 $c$、负混合四阶累积量 $D$。以下每个 FK 期望都从三维原零场无限自由态的 Edwards–Sokal 耦合取得。已知在端点的曲率见证宽上 $c\ge\delta>0$。这里把一个足够的读出条件降到同一张普通 FK 图的两次着色。

## 自由连接质量和补偿项

给定无色图 $\omega$，令 $a_C,b_C$ 分别为簇 $C$ 在两窗内的质量，含各窗原有的归一因子。各簇的条件符号是独立公平号。记
\[
 B=\sum_C a_C b_C,\qquad Q=\sum_C b_C^2,\qquad
 T=\sum_C a_C b_C^3,\qquad
 J=\sum_{C:b_C>0}a_C .
\]
于是 $EB=c$、$EQ=1$，而 $EJ$ 恰为正侧窗中按原窗权平均、经普通开路到达负侧窗支撑的归一质量。$B$ 与 $Q$ 均随开边增加而单调。对四个磁符号直接配对得
\[
 E[XY^3\mid\omega]=3 BQ-2T,\qquad
 D+3L=2ET,\qquad L=\operatorname{Cov}_{\rm FK}(B,Q)\ge0.              \tag{1}
\]
这一补偿项有实际的磁读数。对同一张 $\omega$ 独立着色两次得 $\sigma,\sigma'$，则 $L=\operatorname{Cov}(X(\sigma)Y(\sigma),Y(\sigma')^2)$。这也是平衡态一次 Swendsen–Wang 更新的两时协方差。

逐图 Hölder 给 $B\le J^{2/3}T^{1/3}$。再对原图平均即得
\[
 D\ \ge\ \frac{2c^3}{(EJ)^2}-3L.                                    \tag{2}
\]
因此只要右边在见证宽的一列上有正常数下界，[两档固定精度回归 (1)](mirror-regression.md)便推出一档仪器在同一子列上有正常数增益。例如 $EJ$ 有界且 $L\to0$ 已经足够。这里用的是**自由态到另一枚固定体窗的质量**。既有[混合源响应 MR2–MR4](../../critical-3d-ising-conformal-limit-phase-2-session-4/work/mixed-source-response.md)以外边界全正时的内部均值 $K$ 为确定上盖，给 $D\ge3c^3/(2K^2)$。换用自由连接质量后，(2) 明确保留了需支付的 $L$。

还可用跨窗簇个数 $N_\times=\#\{C:a_C b_C>0\}$ 定位这笔补偿，不要求 $EJ$ 有界。$B^2\le Q_X Q$，其中 $Q_X=\sum a_C^2$，而 $E Q_X^2,E Q^2\le3$，来自条件 Jensen 和四阶 Wick 界。于是 $E[B;N_\times>K]\le\sqrt{3\Pr(N_\times>K)}$。在 $N_\times\le K$ 时 $\sum_{a_C b_C>0} a_C\le\sqrt{K Q_X}$，对这部分用前述两次 Hölder 即得
\[
 D+3L\ \ge\ \frac2K
 \big[c-\sqrt{3\Pr(N_\times>K)}\big]_+^3,\qquad K\ge1.               \tag{3}
\]
若两档增益都趋零、$c\ge\delta$ 且跨窗簇数紧，则一次重新着色后的 $L$ 在这列尺度上有正下界。反之，若 $L\to0$ 且两档增益都趋零，则对每个固定 $K$ 都有 $\liminf\Pr(N_\times>K)\ge\delta^2/3$。式 (3) 计入所有实际跨窗簇，允许非常细小的簇提高计数；(2) 提供按其原始质量加权的另一种检验。

## 在原图上只改动一枚跨窗簇的颜色

在 $(\omega,C)$ 上用 $a_C b_C/c$ 对原图及簇的求和取权，构成概率律。给定图与所选簇，其余簇按原法独立着色，仅把所选簇的符号换成独立的 $U\sim\mathrm{Unif}[-1,1]$。记所得负侧读数为 $Y^\times$；另按 $b_C^2$ 取权作相同操作，得到 $Y^\circ$（$EQ=1$）。对有界光滑 $F$ 及有界导数，
\[
 E[X F(Y)]=c E F'(Y^\times),\qquad
 E[Y F(Y)]=E F'(Y^\circ).
\]
固定其余颜色，$E_{\epsilon_C}[\epsilon_C F(S+b_C\epsilon_C)]$ 是 $F(S+b_C)$ 与 $F(S-b_C)$ 之差的一半，沿这段积分即得。各具有限支撑的磁窗只涉及有限多个有权簇。这是对真实 FK 图的两种质量加权，无须改变温度或接线。

令 $\phi_W(u)=E\cos(uW)$。以 $\sin(uZ_\eta)$ 测回归误差，对独立噪声作一次高斯分部积分，得对每个 $u\ne0$
\[
 \sqrt{G_\eta}\ \ge\ c |u| e^{-\eta^2u^2/2}
 \left|\phi_{Y^\times}(u)
  -\frac{\phi_{Y^\circ}(u)+\eta^2\phi_Y(u)}{1+\eta^2}\right| .       \tag{4}
\]
故在一档固定频率上发现三者中任何一对相差正常数，即可在两档不同固定噪声中选出一档（使用 $c\ge\delta$）。所有期望均可从普通图及其质量加权计算。若两档增益都趋零，三个特征函数的差在每个固定频率必趋零。由单窗 $d\to0$，三者在这些尺度上都趋于标准高斯的特征函数。

在原端点见证宽上，尚缺 (2) 中自由连接质量与重新着色协方差的联合估计，或 (4) 中一个固定频率的分离。仅知 $EB=c$ 与整面残差的方差下界，尚不能决定 (1) 中两项的差。
