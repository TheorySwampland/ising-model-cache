# 穿过严格记录间隙的两个磁模和原偶态热谱

记 $h_r$ 为格立方平均自旋的方差，$d_r$ 为同一平均的负四阶累积量除以 $h_r^2$。取相邻的两枚严格记录 $r=2^t,\ R=2^s$，记录参数为 $\delta>0$。写 $D=R/r$、$b=3/2-\delta$。在此间每个二幂 $r\le l\le R$ 都有

$$
                h_l/h_r\le C(l/r)^{-b},\qquad h_R/h_r\asymp D^{-b}.
$$

第一式只用中间各时标从未超过 $x_t-\delta t$ 的前缀最大值，终点的固定加项由单步界支付。小端有 $\Xi_r=r^3\sum_{Q_r}G^2/\chi_r^2\le C_\delta$。两端都沿同一临界无限自由态，先按固定格距耗尽横截面。[真实记录对及所需跌落 (3)、(5a)–(5b)](strict-record-gap-drift.md)

## 小端亏损占哪一段原能谱

考虑全 Gaussian 反设，或只考虑 $d_r\to0$ 的严格小锚。取非负、总质量一的光滑小体源 $f_r$，放在反射面正侧一个 $r$ 量级的固定形状窗口内，且距反射面至少 $c r$。令 $X_r=\sum f_r(x)\sigma_x$。以 $\xi_r=[X_r]$ 和 $\zeta_r=[X_r^2-\langle X_r^2\rangle]$ 表示原正时间转移的 OS 向量，反射已包含在内积中。它们的真实对角谱分别记为 $\mu_r,\rho_r$。两份独立的同形磁模在乘积转移中的谱为 $\pi_r=2\mu_r*\mu_r$，因子二数两种 Wick 配对。三个谱都用格点能量 $u\ge0$。置 $\Delta_r=\pi_r-\rho_r$，则

$$
 \Delta_r(1)=-\kappa_4(X_r^\vartheta,X_r^\vartheta,X_r,X_r)
                    \ge c_\delta h_r^2d_r.                           \tag{1}
$$

这里 $\Delta_r(1)$ 表对常函数一积分。固定形状下的下盖直接用严格锚的四点首阶在任意固定非零正体源上有正质量。若没有一致常数，取亏损比趋零的严格锚子列及其联立聚点就与该正性矛盾。热制备的两组都由原线性体源组成。[严格小盒定理后的空间支撑结论](traceless-small-box-recursion.md#原四点的全尺度比较与空间支撑)

对每个 $r\le l\le R$ 和 $B\ge1$，真谱满足

$$
 (\pi_r+\rho_r)([0,1/l])\le C h_l^2,\qquad
 (\pi_r+\rho_r)([B/r,\infty))\le C h_r^2 e^{-c B}.                \tag{2}
$$

第一式用 $e^{-2lH}$ 上盖低窗投影，连同一个固定倍数。单磁热矩至多为 $C h_l$，因为两组格点的时间差至少为 $l$，MMS 与格盒方差上盖这条腿。偶向量的对角热矩由 Lebowitz 上盖为两条相同跨组磁腿的积。第二式在原反射面和体源之间使用一半既有热间隔，撤掉这部分后，两侧二点、中心化偶对角热矩仍分别至多 $C h_r,C h_r^2$。以上都无需 $l$ 有平方可积历史。

小端的两份磁谱在大端确有低能粒子可抽。对大端严格记录和上述固定位置，由内区长磁腿下盖，$\int e^{-Ru}d\mu_r(u)\asymp h_R$，半热时间有相同上盖。滑动红外给 $\mu_r([0,a/R])\le C a h_R$ 于 $0<a<1$。因此对某个固定 $0<a<A$ 有 $\pi_r(\{a\le Ru\le A\})\asymp h_R^2$。两份独立磁能同时降到这一量级，在各自归一的原磁谱中所占质量为 $\asymp(h_R/h_r)^2$。[远腿的固定几何预算](interior-point-correlation.md) · [低能长热步的估计](separated-retarded-bound.md)

若 $D\ge C_\delta d_r^{-1/(2b)}$，在间隙内取 $l\asymp C_\delta r d_r^{-1/(2b)}$，按二幂取整并在常数中保留余量。由 (1)、(2) 有

$$
 \Delta_r\!\left\{c_\delta d_r^{\,1/(2b)}
                      \le ru\le C_\delta\log(C/d_r)\right\}
                        \ge c'_\delta h_r^2d_r .                     \tag{3}
$$

这是中间带的**净两谱之差**。小于下端的总变差至多为 $C h_l^2$，大于上端的总变差由原 $r$ 热间隔支付，两者各可取至小于 (1) 的四分之一。正项可以用两份独立原磁化各自的能量之和读取，负项用一份原偶态的能量读取。

在大端 $0\le Ru\le K$，固定 $K$ 的同一个总变差至多 $C_K h_R^2$。这由在格距 $R$ 留一个热步并付 $e^K$ 即得。若要在此窗用乘子单独保住 (1) 的固定份额，乘子范数至少为 $c_{\delta,K}d_r(h_r/h_R)^2$。也可按 $\Delta_r^+/\Delta_r^+(1)$ 抽小端真正的正差谱。对它重取样，使 $Ru\le K$ 的概率达到 $v>0$，其相对熵至少为

$$
 v\log\frac{d_r h_r^2}{C_{\delta,K}h_R^2}-\log2.                   \tag{4}
$$

这是二值投影的相对熵下界。特别在 $-\log d_r=o(\log D)$ 的长间隔，固定 $v$ 需要至少 $(2bv-o(1))\log D$ 的信息。这一条件在记录漂移稿的反例中确实发生，不能预设它对所有真实记录对都成立。

## 局部热端对宽磁端的实际返回

在 $R$ 量级的早区放置 $N\asymp D^3$ 枚有界重叠、按 $r$ 格平移的小体盒，以 $X_i$ 表其中概率形状 $f_{r,i}$ 的真实磁化。另取固定正体源 $g_R$，$Y=\sum g_R(x)\sigma_x$，其支撑在晚区，与全部小盒的时间差介于 $cR,C R$。形状取在大端有统一长腿下盖的区域，$m_i=\langle X_iY\rangle\asymp h_R$。定义

$$
 b_{r,R}=\frac1N\sum_i
  \left[1-\frac{\operatorname{Cov}(X_i^2,Y^2)}{2m_i^2}\right].
$$

每项在 $[0,1]$，等于按两条跨组磁腿取样的真实四端接通率。这个局部热端给

$$
                 d_R\ge c\frac{h_R}{h_r\sqrt{\Xi_r}}\,b_{r,R}.
                                                                        \tag{5}
$$

具体只需已有小盒递推中从一根到两根的一步。写 $e=r/R$，$A_i$ 为按 $R$ 格胞计、质量 $e^3$ 的小盒形状，故其未归一磁化是 $e^3X_i$。在原 $h_R^2d_R$ 规范中，$\sum_i U_R(A_iF^3)\le C$ 由有界重叠给出，$F$ 取能盖住早晚窗的宽包络。于是 $\sum_i U_R(A_i^2 g^2)\le C e^3 h_r\sqrt{\Xi_r}/h_R$。恢复格胞因子及 $N$ 得到 $N^{-1}\sum_i[-\kappa_4(X_i,X_i,Y,Y)]\le C h_Rh_r\sqrt{\Xi_r}\,d_R$，即 (5)。$b_{r,R}$ 有正余量时，(5) 将原两端比较的 $d_r$ 因子提升为常数。即使 $b_{r,R}=1$，这一路付款仍含 $h_R/h_r$。[原递推 (1)–(2) 及所比较的 (8)](traceless-small-box-recursion.md)

这里还有一个可用**真空实时间**区分的另一种结果。对第 $i$ 个早端和宽晚端，在二者中间作 OS 切割，保留至少 $cR$ 的总热缓冲。在两份独立磁转移上取两种 Wick 配对的交叉谱，在一份原转移上减去两枚中心化平方的偶交叉谱。按 $i$ 平均、按 $h_R^2$ 除，记所得实有符号测度为 $\Lambda_{r,R}(dE)$，$E=Ru$。它的第 $n$ 个格点热矩恰为上述平均四点在晚端再后移 $n$ 格后的值除以 $h_R^2$。切割面可对所有 $i$ 共用，或将两侧共同的热缓冲明确写在两份交叉谱中。各 $i$ 的两个交叉谱并非各自必为正，以下对其总变差用谱 Cauchy–Schwarz。

置 $\epsilon_{r,R}=d_R(h_r/h_R)\sqrt{\Xi_r}$。对每个固定 $T>0$，有 $c_T>0$ 使

$$
 \sup_{|\tau|\le T}\left|\int e^{-i\tau E}\,d\Lambda_{r,R}(E)\right|
       \le C_T \min\{1,(\epsilon_{r,R}+1/R)^{c_T}\}.               \tag{6}
$$

为证，先把 (5) 使用的未归一上盖应用到 $0\le n\le R$ 的每个整数后移。扩大一次固定宽包络便能包含全部晚端，得到 $0\le\int e^{-nE/R}d\Lambda_{r,R}\le C\epsilon_{r,R}$。同时存在 $c>0$ 使两个归一交叉谱各自的 $\int e^{cE}d|\cdot|$ 都有统一上界。撤去这一小部分热缓冲后，留给各反射的单磁对角矩仍为 $O(h_R)$，中心化热对角矩为 $O(h_R^2)$，因为每条跨反射面的磁腿长 $\asymp R$。所以 $L(z)=\int e^{-zE}d\Lambda_{r,R}$ 在 $\Re z>-c$ 的稍小半平面内一致有界，在 $[0,1]$ 的导数也有界。整数网格给整个实段 $|L|\le C(\epsilon_{r,R}+1/R)$。在半平面 $\Re z>-c/2$ 割开 $[1/4,3/4]$，该段对 $i[-T,T]$ 的调和测度有只依 $c,T$ 的正下界。对 $\log|L|$ 用两常数原理即得 (6)。因此若某个固定实时间窗的实际偶热返回与两独立磁模有固定的归一余量，便有 $d_R\ge c_T h_R/(h_r\sqrt{\Xi_r})$ 于这些记录上。

反过来，若沿一串记录对有 $\epsilon_{r,R}\to0$，(6) 迫使整段固定实时间的真实热返回与两独立磁模相合。在这个情形，**一份原模型的偶谱本身**必须从局部平方传到宽平方。确实，两跨磁腿在零附加时间的质量为 $2N^{-1}\sum_i m_i^2\asymp h_R^2$，(5) 的未归一上盖使实际偶热返回也至少为 $c h_R^2$。对这份偶交叉谱，高于固定 $A$ 的 $E$ 尾由所留热缓冲给 $Ce^{-cA}h_R^2$。低于 $a$ 的部分留 $R/a$ 热步，用滑动红外的两条长腿及谱 Cauchy–Schwarz 给 $C a^2 h_R^2$。取固定 $0<a<A$，余下 $a\le RH\le A$ 中的有符号偶交叉质量至少为 $c'h_R^2$。每个 $i$ 在这段上的积分绝对值至多 $Ch_R^2$，所以实际有正比例的局部端口支付这一返回。

## 一段失去平方控制的中间尺度

(5)、(6) 的小盒论证只须用其实际 $\Xi$。在严格终点 $R$，对任一中间二幂 $r\le l\le R/C_0$ 都有 $\sum_{Q_l}G^2\le\sum_{Q_R}G^2\le C_\delta R^3h_R^2$。因此

$$
       b_{l,R}\le C\epsilon_{l,R}
             \le C_\delta\,d_R(R/l)^{3/2}.                           \tag{7}
$$

即使 $l$ 自身的磁平方历史很大，它的磁高度也从此上盖中消去。特别在实际下降 $d_R\le C D^{-\gamma}$ 的长返上，对任意 $0<\theta<\min(1,2\gamma/3)$，末段**全部** $R D^{-\theta}\le l\le R/C_0$ 满足

$$
 \sup_{|\tau|\le T}\left|\int e^{-i\tau E}\,d\Lambda_{l,R}(E)\right|
    \le C_{T,\delta}\big[D^{-(\gamma-3\theta/2)}+R^{-1}\big]^{c_T}. \tag{8}
$$

常数对这一段中 $l$ 的选择一致。于是这些局部热端都在上述固定 $a\le RH\le A$ 中有真实偶态返回。按 $h_R^2$ 归一后，整段有界实时间的实际返回与两独立磁模的差趋零。全 Gaussian 假设下，凡记录跌落定理 (5b) 右侧严格大于 $\gamma>0$，都有一串相邻记录实现这里的前提，因为 $d_r$ 一致有界。式 (8) 只需这一串，无须对所有大半径假设下降。[真实记录对的必要下降率](strict-record-gap-drift.md#使其余严格指数也闭合的一项真尺度输入)

反方向，定义长间隔的实测增益 $g_{t,s}=[\log_2(b_{r,R}/d_r)]_+$，$b_{r,R}=0$ 时记零。以既有两端比较和 (5) 中较强者给 $d_R$ 付款，则

$$
 z_s-z_t\le(3/2+\delta)(s-t)+C_\delta-g_{t,s}.
$$

这里 $z_j=2x_j-\log_2 d_j$。沿任一达到 $\alpha=3/2-p_*$ 的严格记录前缀，先按原文取共同子列，再令长间隔截止趋无穷。若 $N^{-1}\sum g_{t,s}$ 在这些长间隔的极限为 $g_\delta$，旧计数的第一式改成 $2\alpha+g_\delta\le(3/2+\delta)b_\infty$，第二式仍给 $b_\infty\le(1/2-\alpha)/(1/2-\delta)$。若对 $\delta\downarrow0$ 有同一正下界 $g$，则全 Gaussian 必有 $p_*\ge6/5+g/5$。这个增益尚无原模型的正下界。在 $-\log d_r=o(s-t)$ 的单个长间隔，即便 $b_{r,R}=1$，它在该时段的平均增益仍趋零。

## 两个移动的局部热端成为同一个原态向量

取固定非负光滑中心密度 $a$，总质量一，支撑紧含于 Euclidean 正时间，距反射面至少 $cR$（按格距计）。中心用同一概率 $a_R(z)\propto a(z/R)$ 在**全部格点**取，不随局部分辨率改变。两侧分别使用反射中心与正侧中心。在转移 Hilbert 空间及其二份原副本的张量积，定义

$$
 Y_l(a)=h_R^{-1}\sum_z a_R(z)
       [X_{l,z}^2-\langle X_{l,z}^2\rangle],\qquad
 W_l(a)=\sqrt2\,h_R^{-1}\sum_z a_R(z)[X_{l,z}]\otimes[X_{l,z}] .
$$

局部概率形状支撑在 $z$ 的 $Cl$ 邻域，取 $l\le R/C_0$ 使热缓冲始终保留。此处方括号是 OS 向量。以 $\mathcal T_{l,l'}=\langle W_l,W_{l'}\rangle-\langle Y_l,Y_{l'}\rangle$ 记两个可不同分辨率的归一接触。在整个原模型中，

$$
 0\le\mathcal T_{l,l'}
 \le C d_R\,\frac{h_l\sqrt{\Xi_l}}{h_R}
             \frac{h_{l'}\sqrt{\Xi_{l'}}}{h_R}
 \le C_\delta d_R(R^2/(ll'))^{3/2}.                                \tag{9}
$$

正号逐对出自原负四阶。对上界，先固定两种网格各自的平移剩余类。对各盒指标 $A_i,B_j$，已有四槽 Cauchy 给

$$
 \sum_{i,j}U_R(A_i^2B_j^2)
 \le \left[\sum_{i,j}U_R(A_i^3B_j)
                 \sum_{i,j}U_R(A_i B_j^3)\right]^{1/2}
 \le C M_l M_{l'} .
$$

这里 $M_l=(l/R)^3 h_l\sqrt{\Xi_l}/h_R$ 可作小盒费用的上界，一份分区的总密度受宽包络支配。对两个网格的全部平移类独立平均，恢复所选中心权及格胞因子，即得 (9)。最后一式只使用大端的平方历史，允许任一小端在失控中段。[原小盒双管 Cauchy 估计及 (8)](traceless-small-box-recursion.md)

在张量积中令 $W_0(a)=\sqrt2\,h_R^{-1}\sum_z a_R(z)[\sigma_z]\otimes[\sigma_z]$。有 $\|W_l-W_0\|\le C l/R$。事实上，$\|[\sigma_z]\|\le C\sqrt{h_R}$ 是留出正热缓冲后的反射二点。对 $|v|\le Cl$，$\|[\sigma_{z+v}]-[\sigma_z]\|\le C (|v|/R)\sqrt{h_R}$。时间位移由 $|e^{v_3 H}-1|$ 及尚存的 $cR$ 热步支付，横向格差用原硬锥 $|e^{ik_i}-1|\le2\sinh(H/2)$，再把一半热缓冲留给原二点。把这些界代入两份真正独立的磁向量并求中心平均即可。[原转移硬锥](local-transfer-cone.md)

因此在**一份原模型**的物理 Hilbert 空间内，

$$
 \|Y_l-Y_{l'}\|^2
    \le C((l+l')/R)^2+C_\delta d_R(R^2/(ll'))^{3/2}.                \tag{10}
$$

因为展开平方时，两个同分辨率接触 $\mathcal T_{l,l},\mathcal T_{l',l'}$ 都被减去，它们可直接舍掉，只付两次不同分辨率的接触。设 $x_0\le l/R\le x_1$，$x_1\to0$，且 $v_R=d_Rx_0^{-3/2}\to0$。取共同参照分辨率 $l'/R\asymp v_R^{2/7}$，按格距或二幂取整。也可取 $l'/R\asymp\max(R^{-1},v_R^{2/7})$，右端另付 $O(R^{-1})$。于是

$$
      \sup_{x_0\le l/R\le x_1}\|Y_l-Y_{l'}\|
                     \le C_\delta(x_1+v_R^{2/7}+R^{-1}).             \tag{11}
$$

特别在 (8) 的同一坏间隔，取 $x_0=D^{-\theta}$、$\theta<2\gamma/3$，式 (11) 使整段 $R D^{-\theta}\le l\le x_1R$ 的原居中热荷成为同一近似向量。它们之间对任意范数至多一的原谱乘子、以及任意实时间平移的矩阵元误差均受 (11) 上盖，因为 $\|Y_l\|\le\|W_l\|\le C$。

共同参照向量确有非零宏观质量。由 (9)，$\mathcal T_{l',l'}\le C d_R (R/l')^3\le C d_R^{1/7}x_0^{9/7}$。同一界适用于在两个相隔的反射窗口间多移 $0\le n\le R$ 步的接触。使用 (6) 的有热缓冲解析估计，其固定实时间的偶自谱收敛到双独立磁模的读数。沿终点 $R$ 给磁核取联立切向 $C$，正 Euclidean 附加时间 $s$ 的参照读数趋于

$$
             2\iint a(x)a(y)C(\vartheta x,y+s e_3)^2\,dx\,dy .
$$

对格点磁核可先在保持正距的两窗间使用离对角收敛，(11) 及 $W_{l'}-W_0$ 的范数界允许任一上述移动分辨率。这个式子的热缓冲延拓给固定紧实时间的相同极限。取 $s=0$ 呈严格正值，又有统一的二次低能尾和指数高能尾，故一枚固定 $0<a_0<A_0$ 的 $a_0\le RH\le A_0$ 窗有正常数的原偶态谱质量。在 Gaussian 磁切向中，上式正是磁场 Wick 平方的两点。这个两点识别和原态范数比较没有给局部热荷的全部高阶矩或源磁化的四阶余量。

## 两个窄热端只付一次磁高度

令 $f$ 为 (9) 中每个中心的 $r$ 尺度正概率形状。两侧的中心独立按 $a_R$ 加权。写 $w_r=h_r\sqrt{\Xi_r}/h_R$、$v=d_Rw_r$、$\ell(q)=\log(e+q^{-1})$。记 $\mathcal T_{ff}=\mathcal T_{r,r}$。在真实严格终点 $R$，每个 $1\le r\le R/C_0$ 都满足

$$
 d_R\ \ge\ c_\delta\frac{h_R}{h_r\sqrt{\Xi_r}}\,
        \frac{\mathcal T_{r,r}}{\ell(\mathcal T_{r,r})^{24}} .
                                                                      \tag{12}
$$

零余量时右侧取零。直接的双管界 (9) 会付 $w_r^2$，(12) 对两侧都局部的同一个正余量只付 $w_r$ 和其余量的对数。$r$ 可位于平方历史失控的中段。若 $r$ 本身也是严格记录，原两端比较与 (12) 共同给

$$
 d_R\ge c_\delta\frac{h_R}{h_r}
         \max\left\{d_r,\frac{\mathcal T_{r,r}}
                        {\ell(\mathcal T_{r,r})^{24}}\right\}.        \tag{13}
$$

为证，另在每个中心取同一实形状 $g$，仍在原反射面的正侧。按前节定义 $Y_g,W_g$ 和 $\mathcal T_{fg},\mathcal T_{gg}$。一份原转移的 $\|Y_f-Y_g\|^2\ge0$ 恰给

$$
          \mathcal T_{ff}\le
                2\mathcal T_{fg}-\mathcal T_{gg}
                         +\|W_f-W_g\|^2.                             \tag{14}
$$

其中只在两个独立原磁模的张量积内需要比较平滑误差。若限用正磁形状，可将 $f$ 在中心附近再卷一枚半径 $L$、关于格点原点反演对称的正概率核，取 $y=L/R\ll1$。原硬锥在 $k_i\in[-\pi,\pi]$ 上给 $|k_i|\le C u$，因为 $u\le1$ 时可用锥与正弦下界，$u\ge1$ 时动量有界。对称性消去平移乘子 $e^{-v_3u+ik\cdot v_\perp}$ 的一次项，留在正侧的固定 $cR$ 热缓冲给 $\|W_f-W_g\|\le C y^2$。卷后密度至多 $C\max(r,L)^{-3}$，固定倍支撑也在这个尺度。故 (9) 给 $|\mathcal T_{fg}|\le C_\delta v y^{-3/2}$，而 $\mathcal T_{gg}\ge0$。在 (14) 取 $y\asymp v^{2/11}$ 得 $\mathcal T_{ff}\le C_\delta v^{8/11}$。若这份 $L$ 小于一，直接用 (9) 的 $\mathcal T_{ff}\le C_\delta vR^{3/2}$ 即得同界。这里和下面都用 $w_r\ge c$，它来自格块方差平铺及 $\Xi_r\ge c$。$v$ 有固定下界时各式由 $\mathcal T_{ff}\le\|W_f\|^2\le C$ 得到。

为得到 (12)，只在参照 $g$ 允许有符号磁源，实际两端 $f$ 保持正性。固定充分小的 $\lambda>0$，令 $L=\lfloor\lambda R\rfloor$。对 $m\ge1$、$L\ge C m^2$，在格区间 $[-L,L]$ 取权 $k_{m,L}(v)$，使

$$
 \sum_{|v|\le L} k_{m,L}(v)P(v)=P(0)\quad(\deg P\le m),\qquad
                  |k_{m,L}(v)|\le C m^2/(2L+1).
$$

具体以区间上的均匀格概率为内积，在次数至多 $m$ 的多项式空间取原点评价的 Riesz 代表。实区间上的 Markov 导数界说明，任何这类多项式在其最大模的一侧距 $cL/m^2$ 内仍至少为半高。因此其连续上确界由 $Cm$ 倍归一格二范数上盖。该 Riesz 代表的格二范数于是至多 $Cm$，其上确界至多 $Cm^2$，再除格点数便是所需权。可取实偶的代表。三坐标取乘积得有符号格核 $K$，总质量一，上确界 $Cm^6 R^{-3}$，匹配所有总次数至多 $m$ 的平移多项式。实际用于参照的形状是 $g=f*K$，所以逼近的是原来的 $r$ 磁模本身。

在共同磁谱 $(u,k)$ 上，对于 $|v|_\infty\le L$，$|-v_3u+ik\cdot v_\perp|\le C L u$。平移乘子的 $m$ 次 Taylor 多项式经 $K$ 求和恰为一。向反射面撤回 $\tau R$ 热步后，原磁向量的范数仍至多 $C\sqrt{h_R}$，其中 $\tau>0$ 由窗口余量固定。乘上 $e^{-\tau R u}$ 后，Taylor 余项一致至多 $C(C'\lambda/\tau)^{m+1}$，这可由指数余项以及 $x^{m+1}/(m+1)!\le e^x$ 直接得到。先取 $\lambda$ 使括号小于 $1/2$，再用 $\|K\|_1\le Cm^6$ 得每个中心的单磁向量误差 $Ce^{-cm}\sqrt{h_R}$。在张量积中求差及中心平均，得

$$
        \|W_f-W_g\|\le C e^{-cm},\quad
        |\mathcal T_{fg}|\le C_\delta m^{12}v,\quad
        |\mathcal T_{gg}|\le C_\delta m^{24}d_R.                    \tag{15}
$$

后两式只需原负四点逐格的正性。对每条参照腿以 $|g|\le C m^6 R^{-3}$ 的固定宽包络支付，混合项留一次窄盒估计 (5)，全参照项用宽源首阶规范。因此并未给有符号参照的四点假设任何符号。

对于小 $v$，取 $m=\lceil A\ell(v)\rceil$ 使指数误差平方至多为 $v$。(14)、(15) 给 $\mathcal T_{ff}\le C_\delta v\ell(v)^{24}$。若 $L<Cm^2$，直接由 (9) 与 $w_r\le C_\delta R^{3/2}$ 有 $\mathcal T_{ff}\le C_\delta vR^{3/2}\le C_\delta vm^3$，故同界覆盖最小格距。对小 $v$，上述对数上盖还给 $\mathcal T_{ff}\le v^{1/2}$，从而 $\ell(v)\le C\ell(\mathcal T_{ff})$。这就反解出 (12)。

(3) 的小端谱余量不直接控制 (12) 的宏观反射。若实际相邻记录对上后者明显大于 $d_r\,\ell(\mathcal T_{r,r})^{24}$，(13) 比原两端比较更强。若在一串终点有 $d_Rw_r\to0$，则两份独立 $r$ 磁模的宏观传递和同一份原模型的热响应必须以 $O_\delta(d_Rw_r\ell(d_Rw_r)^{24})$ 的误差相等。尚未证明某串所需的正余量，或足以违反记录跌落预算的净增益。
