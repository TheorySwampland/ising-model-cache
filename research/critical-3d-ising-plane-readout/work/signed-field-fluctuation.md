# 带号实磁场下的逐点协方差与中心涨落

设 $(V,E)$ 是有限自由铁磁 Ising 图，$h=(h_i)$ 是任意实场，$|h|$ 逐点取绝对值；写 $\Gamma_h(x,y)=\operatorname{Cov}_h(\sigma_x,\sigma_y)$、$G=\Gamma_0$ 及 $F=\sum_i|h_i|\sigma_i$。在所有场强、所有 $x,y$（允许相等）有
\[
 \Gamma_{|h|}(x,y)\le \Gamma_h(x,y)\le G(x,y),\qquad
 0\le G(x,y)-\Gamma_h(x,y)
                 \le -\tfrac12\kappa_{4,0}(\sigma_x,\sigma_y,F,F).
                                                                    \tag{1}
\]
这项逐点比较也由[任意符号源的极值定理](../../critical-3d-ising-uniqueness-source-flow/work/signed-source-extremum.md)给出。这里用删分支公式推导，以处理下文反射对称的带场分隔面。整个估计逐点有效，故任意带号目标只需对其线性系数取绝对值再求和。右边是实际零场四磁端的接通量。

## 删去一个完整电流分支的实场配分比

用归一化自旋计数测度定义 $Z_D(h)$，只保留 $D$ 内部键且限制原场至 $D$。原格的带号分支恒等式为
\[
 \Gamma_h(x,y)=\sum_{C\supset\{x,y\}} W_{xy}(C)
                         \left[Z_{V\setminus C}(h)/Z_V(h)\right]^2 ,
\]
其中 $W_{xy}(C)\ge0$ 与场无关。其证明在引鬼点后使用换源，只在两端分支未接鬼时计入；分支内只剩正的原键，外部两份配分之积仍为实场配分平方。[带号分支公式 (6)，含重合端点](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/current-hit-prediction.md)

对任一 $D\subset V$，先将不在 $D$ 内部的键全部置零。此时 $Z_V(h)/Z_D(h)=\prod_{i\notin D}\cosh h_i$，与绝对场的值相等。随后将这些键从零逐步恢复至原值。任一键强度的对数配分比导数是对应的 $\langle\sigma_i\sigma_j\rangle_h$，其值不超过 $\langle\sigma_i\sigma_j\rangle_{|h|}$。为见这个比较，用独立双份自旋 $\sigma,\tau$ 分别处于 $|h|,h$ 下，置 $s_i=(\sigma_i+\tau_i)/2$、$t_i=(\sigma_i-\tau_i)/2$。双份对数权中键系数为 $2J_{ij}$ 乘 $s_is_j+t_it_j$，场系数分别为 $|h_i|+h_i,|h_i|-h_i$，全部非负。$\sigma_i\sigma_j-\tau_i\tau_j=2(s_it_j+t_is_j)$；展开指数后每个单项在均匀双自旋测度下非负，因为同站 $s_it_i=0$，未成对奇幂的平均为零。积分恢复的键给
\[
       Z_V(h)/Z_D(h)\le Z_V(|h|)/Z_D(|h|).
\]
将倒数用于每份正的分支权即得 (1) 的第一条下界。上界是 [Ding–Song–Sun，推论 1.3](https://arxiv.org/abs/2107.09243)。对绝对场用[同号场的原两源损失估计 (1)](../../critical-3d-ising-yang-mills-transfer/work/positive-field-magnetic-connection.md)得余下的不等式。自由盒耗尽即可传给无限自由态及任意有限支撑场。

这还界住半空间任意面钉值的条件协方差。先将有限盒中的中心面固定，各未固定站的诱导场是邻接面自旋的带号和，其绝对值逐站不超过全正面钉产生的场。由 (1) 第一条及非负场 GHS 单调性，对正半盒中任意 $x,y$ 均有 $\Gamma_{\Pi,+}(x,y)\le\Gamma_{\Pi,\eta}(x,y)\le G_{\rm half,free}(x,y)$。这里两端点的参考律是在相同正半盒中保留或去掉面诱导场。将原边界边际用于 $\eta$ 平均，最近邻屏蔽及反射给出两界之间的准确数 $G(x,y)-G(x,\theta y)$，先在反射对称自由盒计算再耗尽。对于坐标格面，每个邻面点仅有一根到面的键，带号场取绝对值已是全正面场。

## 发散的带号体磁源仍可保持高斯涨落

在单元的原格归一中，取有限组可带号体窗向量 $Z_R$，另设带号场剖面 $H_R$ 的格点系数绝对值受一枚固定正磁窗包络（或其有限个平移之和）上盖。$\Sigma_R=E_0[Z_R Z_R^{\mathsf T}]$，$d_R$ 为入口的第四阶缺口。用 $e^{tH_R}$ 倾斜，$m_{R,t}=E_{tH_R}Z_R$。由 (1) 对每一对目标取绝对源系数，再以[原四端正性、平移与四槽 Hölder](regression-band.md)控制，得
\[
 \|\operatorname{Cov}_{tH_R}(Z_R)-\Sigma_R\|\le C d_R t^2 .           \tag{2}
\]
即使格点符号排列随 $R$ 变化，固定包络仍给同一常数。更一般，背景 $tH_R+s\,u\cdot Z_R$ 的协方差矩阵与 $\Sigma_R$ 之差至多 $C d_R(|t|+|u|)^2$，$0\le s\le1$。沿此线段积分两次，得到
\[
 \left|\log E_{tH_R}\exp[u\cdot(Z_R-m_{R,t})]
          -\tfrac12u^{\mathsf T}\Sigma_Ru\right|
       \le C d_R |u|^2(|t|+|u|)^2 .                                  \tag{3}
\]
若 $d_R\to0,\ \Sigma_R\to\Sigma$ 且 $t_R=o(d_R^{-1/2})$，则这些带场的中心涨落向量在原方差单位趋于 $N(0,\Sigma)$，具有全部固定混合矩收敛。(3) 在每个实紧动量集给 Laplace 收敛，稍大实参数的上盖给矩的一致可积性。允许 $\Sigma$ 奇异，也允许随宽度在同一个正包络内改变施场位置及符号。对于体测试的固定有限列表，此结论确定了每一方向的中心化波动。

沿源线只积分一次，(1) 也给 $|E_{tH_R}Z_R-tE_0[Z_R H_R]|\le C d_R|t|^3$。故 $t_R=o(d_R^{-1/3})$ 时可用零场线性响应代替实际均值来中心化。在更宽的 $o(d_R^{-1/2})$ 区间，(3) 直接使用实际均值。在零背景取 $|u|\asymp t_R$ 亦给带号窗口的二次中偏差压力；两族不同簇的实场检验进一步保留原图的质量和概率。

## 反射对称的大磁场下给定整面

现在取一列零场体协方差趋于 $b(-\Delta+m^2)^{-1}$ 的宽度，其中 $m,b>0$，并设 $d_R\to0$。令上述格场 $H_R$ 关于中心面反射对称，符号仍可随格点和宽度而变。取任意确定的 $t_R=o(d_R^{-1/2})$，在真正的磁场 $t_R H_R$ 下同时抽面和两侧自旋。令 $X_R$ 是离面正距离的固定有限列正侧实窗、$Y_R$ 为镜像，$M_{R,t}=E_t[X_R\mid\mathcal P_R]$，$V$ 是极限半空间 Dirichlet 协方差。则对每个有限 $p\ge1$，
\[
 E_t W_p^p\big(\mathcal L_t(X_R-M_{R,t}\mid\mathcal P_R),N(0,V)\big)\to0.
                                                                         \tag{4}
\]
给定整面的条件均值向量减去无条件带场均值后，趋于极限自由场的面调和延拓对这些窗的配对；与任何固定体窗的中心化带场读数亦联合收敛。给仪器加独立 $N(0,\eta^2 I)$ 噪声后，读数与整面之间的互信息仍趋于 $\tfrac12\log[\det(\Sigma+\eta^2 I)/\det(V+\eta^2 I)]$，这里 $\Sigma$ 是零场全空间协方差。

证明直接使用带场的分隔面。在任意有限宽，这个反射对称背景使两侧给定同一面后独立同律。于是设 $\widetilde X=X_R-E_tX_R$，镜像作同样中心化，取任意中心化负侧线性磁窗 $T$，有
\[
 E_t|M_{R,t}-E_tX_R-T|^2
   =E_t[\widetilde X\cdot\widetilde Y]-2E_t[\widetilde X\cdot T]+E_t|T|^2 .
\]
并且 $\operatorname{Cov}_t(M_{R,t})=\operatorname{Cov}_t(X_R,Y_R)$，平均条件协方差等于 $\operatorname{Cov}_t(X_R)-\operatorname{Cov}_t(X_R,Y_R)$，各自与零场值相差至多 $C d_Rt_R^2$。由 (3)，中心化后每个固定窗表在这批倾斜律中有与零场相同的联合高斯极限和全部联合矩。取 $T$ 为对面薄层，将其沿这批律中心化；先固定薄层再取上述极限，最后令薄层均方逼近极限面调和均值，等式右侧趋零。对每个有界 Lipschitz 函数 $g$，条件期望平方的均值为 $E_t[g(\widetilde X)g(\widetilde Y)]$，它与薄层函数的乘积又可将条件期望换回 $g(\widetilde X)$。由此照[零场条件律的薄层证明及加噪熵估计](halfspace-readout.md)得到 (4) 及互信息式。较高的中心化矩以及条件 Jensen 保证各 $W_p^p$ 的一致可积性。这里的误差是在场本身诱导的面边际上取平均，即使该边际因剂量发散而集中到零场中很少见的面构型，论证仍成立。

[任意符号格场的精确极值与 Lee–Yang 剂量判据](../../critical-3d-ising-uniqueness-source-flow/work/signed-source-extremum.md)还以双副本分歧集给出 (1) 第一条比较的证明，并确定所有符号同时保留零场高斯涨落的最优剂量条件。上面的删分支论证给出同一比较的另一证明；式 (4) 用到的是分隔面反射的条件同律。上述最优剂量判据若对含所有所用有限窗的正包络成立，也可在薄层的每个固定逼近步骤使用。
