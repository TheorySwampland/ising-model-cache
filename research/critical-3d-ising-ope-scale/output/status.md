# 状态

**BT27 仍未证明，精确临界点的非高斯标度子列仍未闭合。** 本轮从 [a71ecac](https://github.com/TheorySwampland/ising-model-cache/commit/a71ecac5247649f3bcd071c878efb8f96f98dd41) 继续，固定同一远源、正近远比、原生出口律和倾斜参数，使用已有的加权截尾，直接估计保留 FK 配置中的共同质量。

最小待证命题仍是：存在先固定的 \(\rho>0\)、\(0<\lambda\le1/4\)、\(\epsilon_0>0\)，使
\[
\boxed{\quad
\overline{(\mathcal T_{\lambda,\tau}(\rho R,R))_+}\ge\epsilon_0
\quad\text{在无穷多个临界 SQ 尺度上。}\quad}
\]

本轮没有再数几何出口。实际得到的是：保留共同总质量的正权重、一个只达到 \(h_R\) 量级的集中下界，以及把集中质量代回完整响应后的定量失败检验。即使额外给出常数阶的集中，近源的共同质量涨落与重加权仍可能把它补偿掉；正文算出了这种补偿必须达到的精度，没有断言它在真实临界模型中实际发生。

完整推导在 [shared-mass-concentration](../work/shared-mass-concentration.md) 与 [shared-mass-cancellation](../work/shared-mass-cancellation.md)。

## 截尾后保留的是实际共同质量

沿用 \(s=\lambda/v\)、\(v=\langle M_R^2\rangle_0\) 和
\[
d\mu_u\propto e^{uM_R^2/2}d\mu_0,\qquad 0\le u\le s.
\]
\(U\) 是冻结的近源，\(W\) 是冻结的原生出口源；初始交叉增益均为一。\(\phi_u\) 包含所有实际远端耦合 \(u w_aw_b\)。

记每个 FK 簇的共同质量及其平方和为
\[
z_C=U_Cm_C,\qquad Z=\sum_Cz_C,\qquad K_{UU}=\sum_Cz_C^2.
\]
本轮直接使用上一轮的事件
\[
\mathcal G_{L,\tau}
=\left\{\frac{vA_{UU}}{K'_\tau}\le L,\qquad
          \frac{S}{gv}\le L\right\},
\quad
g=(1-\lambda)^{-1},\quad S=\sum_Cm_C^2.
\]
临界 SQ 窗口给出统一上界 \(K'_\tau\le K_*\le C\rho^{-3}\)。取
\[
\delta_L=8\sqrt2[gK_*+5g^2]e^{-L/4},
\qquad B_*=gK_*+2g^2.
\]
对每个实际倾斜法则，正文证明
\[
E_{\phi_u}[Z^2\mathbf1_{\mathcal G_L^c}]\le\delta_L,\qquad
E_{\phi_u}[Z\mathbf1_{\mathcal G_L}]\ge1-\sqrt{\delta_L}.
\]
在固定 \(L\) 使 \(\delta_L\le1/16\) 后，
\[
\boxed{\quad
\phi_u(\mathcal G_L\cap\{Z\ge1/2\})
\ge\frac1{16B_*}.
\quad}
\]
这是原 FK 法则的概率，均匀覆盖整个倾斜区间。它付清了“共同总质量是否仍然存在”的问题，但尚未证明这份质量集中在少数簇上。

## 不数出口的集中估计与其量级缺口

冻结近源的系数总质量为
\[
b_\tau=\sum_{x\in\tau}\frac{\mu_x}{F_x}\asymp h_R^{-1}.
\]
由 \(\sum_CU_C=b_\tau\)、\(\sum_Cm_C=1\)，Cauchy–Schwarz 和 Hölder 直接给出
\[
\sum_C\sqrt{z_C}\le\sqrt{b_\tau},
\qquad
\boxed{\quad K_{UU}\ge Z^3/b_\tau.\quad}
\]
在保留的真实法则下，因此有
\[
E_{\phi_u}[K_{UU}\mathbf1_{\mathcal G_L}]
\ge\frac{(1-\sqrt{\delta_L})^3}{b_\tau}.
\]
若以原始 \(Z^2\) 权重读取集中比例
\[
\theta_{L,\tau}(u)
=\frac{E[K_{UU}\mathbf1_{\mathcal G_L}]}
       {E[Z^2\mathbf1_{\mathcal G_L}]},
\]
则
\[
\boxed{\quad
\theta_{L,\tau}(u)\ge
\frac{1-\sqrt{\delta_L}}{b_\tau}\asymp h_R.
\quad}
\]
分母已有常数下界。这个加权比只用于解释原模型的质量分布；完整响应仍按原 \(\phi_u\) 积分，未把它换成另一个采样律或物理 Wick 归一化。

在上面的正概率事件上，一个簇至少承载 \(1/(4b_\tau)\) 的共同质量，但这仍只有 \(h_R\) 量级。[正文](../work/shared-mass-concentration.md) 引用的已证红外上界给 \(h_R\le C/R\to0\)，无需假设临界指数。这是**本次方法保证的下界随尺度消失**，不是实际集中率的上界，更不是已经证明共同质量分散。

## 将集中估计代回完整响应

令
\[
q_{XY}(u)=-\frac12\kappa_{4,u}(X,Y,M_R,M_R).
\]
真实加权簇恒等式与 Lebowitz 正性给出联合预算
\[
\boxed{\quad
\operatorname{Var}_{\phi_u}Z
+\frac12\operatorname{Cov}_{\phi_u}(A_{UU},S)
\le E_{\phi_u}K_{UU},
\quad}
\]
并且
\[
q_{UU}
=E K_{UU}-\operatorname{Var}Z
-\frac12\operatorname{Cov}(A_{UU},S)\ge0.
\]
本轮把这两个减项一起估计，没有再分别付一个粗的常数预算。

定义每个 cell 的实际倾斜平均
\[
Q_\tau=\frac1s\int_0^s q_{UU}(u)\,du,\qquad
A_\tau=\frac1s\int_0^s E_{\phi_u}K_{UU}\,du.
\]
利用瞬时第四缺额矩阵的 PSD 性与完整增益方程，正文完成 Duhamel 积分，得到
\[
\boxed{\quad
(\mathcal T_{\lambda,\tau})_+
\le Q_\tau+c_\lambda\sqrt{Q_\tau}
\le A_\tau+c_\lambda\sqrt{A_\tau},
\quad}
\]
其中
\[
c_\lambda^2=g^2-2g\ell_\lambda+g,\qquad
\ell_\lambda=-\frac{\log(1-\lambda)}{\lambda}.
\]
这里没有删去原生出口响应后假称得到下界；这是对完整响应的上界，已实际用于检验质量分散能否支持 BT27。

若正部平均要达到固定 \(\epsilon>0\)，则必须有
\[
\overline A\ge
a_\epsilon=
\left(\frac{\sqrt{c_\lambda^2+4\epsilon}-c_\lambda}{2}\right)^2>0.
\]
选择固定截尾使 \(\delta_L\le a_\epsilon/2\) 后，保留平方质量的联合平均必须至少为 \(a_\epsilon/2\)。正文还恢复了原联合概率：一个簇承载固定共同质量份额的事件，必须有不随 \(R\) 缩小的实际权重。

与此相比，已证的 Hölder 下界只供 \(h_R\) 份额，尚差 \(h_R^{-1}\) 量级的因子。若保留平方质量在每个充分大的固定截尾下都趋零，完整正部平均也必然趋零；这一检验先取尺度极限，再使已付清的截尾误差变小，不使用随尺度偷移的近对窗口。

## 即使质量集中，哪一项仍能抵消它

为把截尾真正用于联合扣减，保留完整法则的中心
\[
f_U(u)=E_{\phi_u}Z,\qquad v_u=E_{\phi_u}S,
\]
并设
\[
b(u,\omega)=(Z-f_U(u))^2
+\frac12A_{UU}(S-v_u).
\]
令 \(\mathcal K_{\tau,L}\) 和 \(\mathcal C_{\tau,L}\) 分别为
\(K_{UU}\mathbf1_{\mathcal G_L}\) 与 \(b\mathbf1_{\mathcal G_L}\)
在原 \(\phi_u\) 下的实际倾斜平均。第二项在单个配置上有符号；没有假设截尾后的条件法则仍满足 FKG。

新付清的残差尾界为
\[
E_{\phi_u}\!\left[
|K_{UU}-b|\mathbf1_{\mathcal G_L^c}\right]
\le\Delta_{\tau,L},
\qquad
\Delta_{\tau,L}
=4\sqrt2[3gK'_\tau+16g^2]e^{-L/4}.
\]
它与上一节的 \(\delta_L\) 控制不同的量，均可统一压至指定小误差。

从已有对角有限倾斜引理直接推导，而非倒用 BT22，得到
\[
0\le Q_\tau\le d_\tau:=E_s(U,U)/s,\qquad
\overline d\le C\rho^{-9/2}B_R,
\]
其中 \(B_R\) 是原固定光滑外包络的方差归一化 Binder 量。结合残差尾界，本轮证明
\[
\boxed{\quad
\overline{|\mathcal K_{\tau,L}-\mathcal C_{\tau,L}|}
\le C\rho^{-9/2}B_R+\Delta_{\rho,L}.
\quad}
\]
这也控制相同残差的正部平均，因此不能靠 cell 之间的有符号抵消隐藏目标量。

完整响应的账本为
\[
\mathcal T_{\lambda,\tau}
=\mathcal A_\tau+\mathcal K_{\tau,L}
-\mathcal C_{\tau,L}-\mathcal Q_{WU}+r_{\tau,L},
\qquad |r_{\tau,L}|\le\Delta_{\tau,L},
\]
其中
\[
\mathcal A_\tau=\frac1s\int_0^sf_U(f_W-f_U)\,du,\qquad
\mathcal Q_{WU}=\frac1s\int_0^sq_{WU}(u)\,du.
\]
原生交叉项没有遗漏，且
\[
\overline{\mathcal Q_{WU}}
\le g\sqrt{\overline Q}
\le C\rho^{-9/4}\sqrt{B_R}.
\]
增益漂移的完整预算亦在正文中付清。

**失败检验：**即使另外证明保留平方质量有常数下界 \(\overline{\mathcal K_{\tau,L}}\ge\kappa>0\)，仍未排除的 \(B_R\to0\) 分支会迫使
\[
\overline{\mathcal C_{\tau,L}}
\ge\kappa-C\rho^{-9/2}B_R-\Delta_{\rho,L}.
\]
固定截尾使 \(\Delta_{\rho,L}\le\kappa/4\) 后，这个补偿量最终至少为 \(\kappa/2\)。也就是说，**共同总质量的涨落与远端平方质量重加权之和**必须消费掉假设的常数集中增益，误差只有 \(O(B_R)+\Delta_{\rho,L}\)；在这个分支里，原生交叉缺额反而只有 \(O(\sqrt{B_R})\) 预算。

这没有证明真实 Binder 趋零，也没有证明实际补偿必然饱和。它算清了质量集中仍需战胜的量级：必须在完整联合比较中留下固定常数余量，单独提高集中下界不足。当前无条件的正部平均下界仍为零，BT27 不变。

## 原权重的完整倾斜核验

[verify_shared_mass.py](../script/verify_shared_mass.py) 已运行通过。它在 \(\tanh\beta=1/5\) 的原有八自旋填充立方体上作代数核验，重新枚举全部 16384 个 FK 边态，保留四自旋远源的全部六个远端配对。所有 1237 个簇分割均核对了集体 Hölder 不等式；没有调用几何出口计数。

令 \(x=e^{u/8}-1\in[0,1/100]\)。实际 FK 权重是 \(x\) 的多项式，导数的精确有理符号证书控制**整个倾斜区间**及其实际 \(u\)-平均。部分包络为：

| 原模型的加权量 | 整段倾斜的精确包络 |
|---|---:|
| \(E K_{UU}/E Z^2\) | \([0.907,0.911]\) |
| \(E K_{UU}\) | \([2.489,2.582]\) |
| \(\operatorname{Var}Z\) | \([1.744,1.805]\) |
| \(\tfrac12\operatorname{Cov}(A_{UU},S)\) | \([0.120,0.125]\) |
| \(q_{UU}\) | \([0.625,0.653]\) |
| \(q_{WU}\) | \([0.484,0.511]\) |
| 完整瞬时响应 \(R_{DU}\) | \([0.140,0.143]\) |

共同质量的加权集中率约为 \(91\%\)，但其平方质量大部分已被实际涨落和重加权消费；再扣除原生交叉亏损，完整有限倾斜响应只有
\[
0.141<\mathcal T<0.142.
\]
最后一个界使用 \(u=8\log(101/100)\) 的严格上下界，没有把对数当作有理数。

非平凡 \(L=2\) 截尾另行显示：带保留概率的条件协方差半项在 \([0.0365,0.0368]\)，完整法则中心化所需的均值变化项却在 \([-0.331,-0.301]\)。删掉它会改变响应账本。脚本保留并核对了这一项，也算出了删除部分的实际贡献。

这个有限图只核验原权重代数与抵消，远源和出口在图中重叠；它不代表精确临界厚块，不是 BT27 的反例。\(L=2\) 也没有被称作已支付到小误差的截尾。真实三维厚块上的证明与失败量级是前两份推导中的解析估计。

在本 unit 执行：

    uv run python script/verify_shared_mass.py

## 边界与范围

热力学极限先在固定格点源和倾斜下完成；随后固定正 \(\rho,\lambda\) 和误差预算，选定不随 \(R\) 改变的 \(L\)，再沿临界 SQ 尺度取极限。精确 \(\beta_c\) 用在无限多 SQ 窗口的统一增益、方差、易感率和物理权重比较。固定 \(\beta<\beta_c\)、\(R\gg\xi(\beta)\) 时，这个逆增益预算不再统一，原始分离构形的物理 Wick 权重仍被指数截断；允许 \(r,R\ll\xi(\beta)\) 的近临界行为。

同一个远源和原生出口律在比较中不变，未把同比放大当作已证迭代。近对恒等项已扣除，没有使用 CFT、数值共形谱、假设的临界指数或有序混合态。原有正 Binder 下界到固定分离、正归一化权重 Wick 缺口及非高斯子列的传递保持有效。

两份新推导已独立复核。本轮只改当前 unit 的两份新推导、一份新验证程序和本状态页。backend 仍固定于 **963928ab8445ebc76d2e48413411afc271d107d8**；更早主仓给定 ref 无法访问的限制不变，未从其导入新结论，也未读取并行会话的新 backend 内容。
