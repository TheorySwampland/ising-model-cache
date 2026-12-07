# 磁四点的标量间隙消去原膨胀荷的简并

沿[带根球壳](shell-force-extension.md)的同一实际子列，设四磁点有正的局部有限径向谱，$1/2<\Delta\le1$，$B>0$。在 $\Phi\Phi$ 径向展开中，设真空以外的最低维数 $\delta$ 严格大于 $2\Delta$。由[磁四点分支](conformal-four-point-charge.md)中配对上界、幺正界和谱局部有限性，这相当于最低门槛的标量原级总权 $A=0$。则实际原格膨胀通量满足
$$
          Q^t_{D,y}\Phi(y)=-\Delta\Phi(y),\qquad g_D=0.              \tag{1}
$$
这项原六磁点范数的结论只用四点谱、真格反射及 Ising 的正相关。条件中没有六点的 Möbius 协变。以下所有概率比较先在有限自由格盒作出，后取原格及分离点极限。

## 四个奇磁单项式的行列式

$A,B,C,D$ 表示格点多重集合，集合运算以模二重数计，$\sigma_A=\prod_{i\in A}\sigma_i$。随机流开关引理给
$$
 \big|\langle\sigma_A\sigma_C\rangle\langle\sigma_B\sigma_D\rangle
       -\langle\sigma_A\sigma_D\rangle\langle\sigma_B\sigma_C\rangle\big|
 \le \operatorname{Cov}(\sigma_A\sigma_B,\sigma_C\sigma_D).            \tag{2}
$$
在所需的情形每个标号组为奇。令 $S=A\triangle B\triangle C\triangle D$。以一股源 $S$、另一股空源的流联合律计，记 $F_I$ 为 $I$ 在每一并图分量中均有偶数点。左端两项各除以 $\langle\sigma_S\rangle$，正是 $\mathbb P(F_{B\triangle D})$ 及 $\mathbb P(F_{B\triangle C})$。在 $F_{C\triangle D}$ 上两指示相等，而右端等于 $\langle\sigma_S\rangle\mathbb P(F_{C\triangle D}^{c})$。零相关情形用未归一流和。重复源、同一格点重复取标号均不影响此式。检验右端只用真正的正 Ising 磁矩。

## 两个局域偶幂的协方差

在相距固定的两个小球，取半径 $r$ 下的光滑正磁平均 $X,Y$，测试质量 $O(1)$、密度 $O(r^{-3})$，内含原磁归一化。记各 FK 簇在两窗的非负质量为 $u_C,v_C$。给定 FK 边图后，$X=\sum_Cu_C\xi_C,Y=\sum_Cv_C\xi_C$，条件符号独立。写 $V_x=\sum u_C^2,V_y=\sum v_C^2$，以及 $T=\sum_{C<D}u_Cv_Cu_Dv_D$。精确恒等式为
$$
  \operatorname{Cov}(X^2,Y^2)=\operatorname{Cov}_{\rm FK}(V_x,V_y)+4\mathbb E T .       \tag{3}
$$
两项都非负，前一项用 FK 正相关。对定比分离紧集，实际四点的真空扣除及谱间隙给
$$
 \limsup_{\rm lattice}\operatorname{Cov}(X^2,Y^2)\le C r^{2(\delta-2\Delta)}.          \tag{4}
$$
两球各容一对磁点，真空块仅贡献相应内部二点乘积。固定缓冲球面上的径向 Schwarz 及两对内距均 $O(r)$，使双边真空正交余项至多 $C|a-b|^{\delta-2\Delta}|c-d|^{\delta-2\Delta}$；可直接积分。内腿合并的零测集和原格对角邻域可先按固定 $r$ 用原配对界去掉。

对 $a,b\in\{1,2\}$、任意 $\epsilon,L>0$，有
$$
 \limsup_{\rm lattice}\operatorname{Cov}(X^{2a},Y^{2b})
 \le C r^{-2\Delta(a+b-2)-\epsilon(a+b-2)} r^{2(\delta-2\Delta)}
                 +C_{\epsilon,L}r^L .                                \tag{5}
$$
其中 $(a,b)=(1,1)$ 可直接用 (4)。为证此式，写 $W_x=\mathbb E_\xi X^4=3V_x^2-2\sum u_C^4$。$V_x^2\le W_x\le3V_x^2$。合并两簇质量 $u,v$，每项磁符号期望只增不减，故 $W_x$ 增加；同时 $\Delta W_x\le 3\Delta(V_x^2)$，且 $\Delta V_x=2uv\le V_x$。置 $M=r^{-2\Delta-\epsilon}$，以 $F_x=\min(W_x,M^2)$ 截断。若合并前未达上限，$V_x\le M$，合并后 $V_x\le2M$。于是 $0\le\Delta F_x\le9M\Delta V_x$ 在所有边翻转均成立。$9MV_x-F_x$ 为增函数；两次应用 FK 正相关即得 $\operatorname{Cov}_{\rm FK}(F_x,F_y)\le81M^2\operatorname{Cov}_{\rm FK}(V_x,V_y)$。若一端只含二幂，在那一端保留 $V$，不付 $M$。

每个 $r^{2\Delta}V_x$ 的任意固定正整数矩在格极限上有界：由条件 Jensen，$\mathbb E V_x^k\le\langle X^{2k}\rangle$，原磁配对界至多 $(2k-1)!!\langle X^2\rangle^k$，而二点积分 $O(r^{-2\Delta})$。所以 $\{W_x>M^2\}$ 或 $\{V_x>M\}$ 上任一所用固定次数乘积的期望都可由 Hölder 和足够高的矩压到 $O_{\epsilon,L}(r^L)$。不要求与 $r$ 同时取得所有格距上的一致上界，可在每个固定 $r$ 先取极限上确界。

还需控制给定 FK 的符号协方差。$X^2$ 的二次互异符号系数为 $2u_Cu_D$；$X^4$ 的二次系数至多 $12u_Cu_DV_x$，四次系数为 $24u_Cu_Du_Eu_F$。符号独立使条件协方差仅配对两端同一非空集合。四次项的和用 $e_C=u_Cv_C$，有 $\sum_{C<D<E<F} e_Ce_De_Ee_F\le T(\sum_Ce_C)^2\le T V_xV_y$。故条件协方差至多 $C T V_x^{a-1}V_y^{b-1}$，在两端 $V\le M$ 时至多 $C M^{a+b-2}T$；尾部由同一矩界处理。这与 (3)、截断协方差比较给出 (5)。

## 原膨胀通量的秩一检验

取两个互异位置 $x,y$。在各自 $O(r)$ 小球内另取一个单位质量正磁窗 $X_r,Y_r$。将
$$
 H_r(x)=-Q^{(s,N)}_{D,x}\Phi(x)/\Delta-\Phi(x)
$$
的根也用半径 $O(r)$ 的单位质量光滑窗平均。膨胀壳的球半径在 $[r,2r]$ 光滑平均，分裂长在固定 $N$ 依赖的 $[c_Ns,C_Ns]$；$s/r=\lambda=r^\eta$。选择大固定 $N$，则 $H_r$ 的分离二点与单磁交叉配对均趋向原带根膨胀荷的相应核。单应力用[球壳差估计 (2)](shell-force-extension.md)，两个带根块用同一尺度团延拓，将另一应力块按粗界付 $s^{-3}$；这正是[两簇壳估计](rooted-fk-charge.md)中详述的选阶。球面守恒使真正通量可分别改回固定半径；其分离核解析，根的 $O(r)$ 平均不改变极限。

格点先把两个 $H_r$ 各展开为带符号的三磁及一磁项。固定坐标配置，对 $A=H_r(x)$ 的一个单项式，$B=X_r$ 的一个磁源，$C=H_r(y)$ 的一个单项式，$D=Y_r$ 的一个磁源应用 (2)。按各自权重积分后，两项之差正为两个交叉 Gram 乘积之差。取绝对值时，用 (2) 右端及 GKS 的逐单项式非负协方差，故各端可用独立正磁窗的乘积逐点支配其绝对权。具体地，在三磁项把根、壳中心、相对分裂向量改为三条端点独立的 $r$ 尺度坐标。根和壳径向都已平滑；分裂向量的变元密度至多 $C_N\lambda^{-3}$。端点都在半径 $C_Nr$ 的小球，可由一个光滑固定剖面的正窗 $\widetilde X_r$ 在该球内以 $c_Nr^{-3}$ 作下界。格上若取对称端点，中心奇偶子格的有限指标只影响常数，或直接在固定 $r,s$ 的连续磁矩极限作测度支配。三磁项的整个系数含 $r^3s^{2\Delta-3}$，于是三磁与额外一磁的绝对权被
$$
  C_N r^{2\Delta}\lambda^{-(6-2\Delta)}\,(\widetilde X_r)^4
$$
的正积权支配。内对均值至多 $C s^{-2\Delta}$，故一磁项连同额外磁源被 $C_N\lambda^{-3}(\widetilde X_r)^2$ 支配。此处“支配”指单项式积分的系数测度，适用于非负协方差核，并非随机变量逐样本大小的比较。另一端作同样处理。

因此每端 $2a$ 条磁腿的总有效系数至多 $C_Nr^{2\Delta(a-1)}\lambda^{-(6-2\Delta)}$。取 $\epsilon,\eta>0$ 使 $2\epsilon+2(6-2\Delta)\eta<2(\delta-2\Delta)$。在 (5) 内选足够大的 $L$，代入上述正积权，得
$$
 |\langle H_r(x)H_r(y)\rangle\langle X_rY_r\rangle
       -\langle H_r(x)Y_r\rangle\langle X_rH_r(y)\rangle|=o(1).       \tag{6}
$$
真正四磁点三点系数已标定 $Q_D^t\Phi$ 与一个远磁点的响应为 $-\Delta K$。所以第二项两因子趋零，而 $\langle X_rY_r\rangle\to K(x-y)>0$。由 (6)，$H$ 的分离二点核为零；特别在一条真镜面两侧的原固定根，$g_D=0$。其在任意分离磁源上的作用，由同一原格 OS Schwarz 及解析延拓给出 (1)。无需知道八点的 OPE；(5) 只用原磁高矩的 Wick 上界与正性。对于只有平移力的带根块，球面积少一个 $r$，若将本办法原样应用，两端损失 $r^{-2}$；$\delta>2\Delta$ 本身不能抵消该损失。

## 只对原六磁点加几何协变时的平移荷

现再设 $1/2<\Delta<1$，且同一子列的**分离六磁点函数**在同时施行 Möbius 变换时服从每腿 $\Delta$ 的标量变换律。本节不需 $A=0$ 来识别余量，也不需六点径向离散谱或与辅助 CFT 相容。写 $S(y)=-Q_{D,y}^t\Phi(y)/\Delta$，$H=S-\Phi$。则在互异磁根的原六点 Gram 核及原平面态中，
$$
        Q^t_{P_j}\Phi=-\partial_j S,\qquad
        Q^t_{P_j}\Phi+\partial_j\Phi=-\partial_jH .                 \tag{7}
$$
所以四点间隙 (1) 加上该原六点几何律即给 $g_{P_j}=0$，从而有[同一原模型全部磁阶的对称 Ward](shell-force-extension.md)。

说明几何律在此处能作用于带根荷。以 $\Omega_g$ 表示局部长度因子，$R_g=Dg/\Omega_g$。四点径向展开中构造的 $t$ 是磁对在维三自旋二初级空间上的已标定投影，变换律是 $\Omega_g^3 R_g^{\otimes2}$。对固定光滑 $g$，将两腿连同各腿 $\Omega_g^\Delta$ 送至像空间后取 $t$，与将已构造的 $t$ 按此真空四点变换律送过去，给同一局部应力块。针对此处使用的混合核，具体可先把两点簇独自隔在一个真格镜面，变换后的磁对逼近 $t$ 的误差由**四点**真空态范数控制。其几何像为变形的光滑分裂点对，局部径向 OPE 在分离缓冲中一致；原滤波的高阶误差也保持，因为将原四点强逼近施行固定共形变换本身就是四点径向态的有界内区插入。等价地，真平面误差范数可用变换前在一只严格缓冲球上的球反射范数控制，其中球反射四点等于已给的四点 CFT。与对侧的全部其它固定阶段磁腿作真平面 Schwarz，再在互异块延拓。若有两块，先对固定的另一个分裂作此替换，或对邻壳差另付固定幂的粗界再选高阶。由原六点协变逐阶段变换这两对和两磁根；夹在分离小球内的面可光滑变形，除其根外区域用守恒无迹和共形 Killing 场作 Gauss 变形。所有这些核只涉及二、四、六磁点；校验带根范数的正性只需真格平面。所得几何规则是将共形 Killing 场 $k$ 推前为 $g_*k$，根另乘 $\Omega_g(y)^\Delta$。以下只在分离点应用它。

以根为原点。平移记 $P_v=v$，$D(x)=x$，$K_b(x)=2(b\cdot x)x-|x|^2b$。由[两个真镜](shell-force-extension.md)，作用在此根上的中心转动荷及中心特殊共形荷早已为零。固定原点、导数为恒等的特殊共形变换 $g_b(x)=(x-b|x|^2)/(1-2b\cdot x+|b|^2|x|^2)$ 将 $D$ 送为 $D$ 加一个中心特殊共形场。故 $S$ 为维数 $\Delta$ 的标量初级。$g_{b*}P_v$ 的常数项是 $v$，一次项是 $2(b\cdot v)D$ 加中心转动，其余是中心特殊共形。于是 $A_v=Q^t_{P_v}\Phi$ 变换为 $A_v+2(b\cdot v)Q_D^t\Phi=A_v-2\Delta(b\cdot v)S$。另一方面，$\partial_v S$ 因 $\partial_v\log\Omega_g(0)=2(b\cdot v)$ 变换为 $\partial_v S+2\Delta(b\cdot v)S$。普通旋转及膨胀给 $A_v+\partial_vS$ 的极矢量型及维数 $h=\Delta+1$。因此其分离二点被固定为 $c(\delta_{ij}-2x_ix_j/|x|^2)|x|^{-2h}$。该推理只陈述从实际混合核的协变获得的二点律，不引入完整六点态空间的共形群表示。

在一个真镜的横分量取两点关于镜面对称，得 $c\ge0$。向量散度在镜面取正号；对该二点核两端各作散度可直接求得 $2c(h-2)(2h-1)|x|^{-2h-2}$。导数为正半空间内光滑差分的强极限，或直接对正核配导数测试，所以这个系数也必须非负。由于 $3/2<h<2$，两条件迫使 $c=0$。互异点核消失，在真格 OS 空间中即给 (7)。$H$ 已由原四点标定与 $\Phi$ 正交。若 $\langle H(x)H(0)\rangle=c_H|x|^{-2\Delta}$，则横分量、镜距六的原平移差额为 $2\Delta c_H6^{-2\Delta-2}$；比对原归一化磁二点，在 $H$ 采用未除 $\sqrt{C_\sigma}$ 的场单位时 $c_H$ 已含该归一。特别地，在 (1) 的分支 $c_H=0$。当 $\Delta=1$ 时散度系数恰为零，此处不排除维二守恒矢量。

## 任意固定偶幂及局域奇磁场

(5) 对任意固定正整数 $a,b$ 成立，常数可依次数。令 $W_{x,a}=\mathbb E_\xi X^{2a}$。由 Jensen 及符号配对，$V_x^a\le W_{x,a}\le C_aV_x^a$。合并簇质量 $u,v$ 时，仅原来两者都取奇次数的项会增加；抽出一个 $uv$，剩余次幂的符号平均按配对或多项式展开至多 $C_a V_x^{a-1}$。因此 $0\le\Delta W_{x,a}\le C_aV_x^{a-1}\Delta V_x$。由于 $\Delta V_x\le V_x$，截断 $F_{x,a}=\min(W_{x,a},M^a)$ 的边增量至多 $C_a M^{a-1}\Delta V_x$。对一个 $2k$ 元非空簇标号集 $I$，$X^{2a}$ 的相应符号系数至多 $C_a(\prod_{C\in I}u_C)V_x^{a-k}$：逐个抽出 $I$ 内一个质量，剩余各簇均有偶次幂，配对其余 $2a-2k$ 项即可。两边共同 $I$ 的质量总和至多 $T(\sum_Cu_Cv_C)^{2k-2}\le T(V_xV_y)^{k-1}$。所以条件符号协方差仍受 $C_{a,b}T V_x^{a-1}V_y^{b-1}$ 控制；同一截断及矩尾证明 (5)。

具体地，若一族实的局域奇磁多项式 $U_r(x)$ 的次数统一有界，每一项 $2a-1$ 个磁源的绝对系数测度都被 $C r^{2\Delta(a-1)-\kappa}$ 乘所在 $C r$ 球的 $2a-1$ 个独立正磁窗积权支配，其中 $0\le\kappa<\delta-2\Delta$，则在两端套用 (2)、(5)，有 (6) 对应的行列式趋零。可将远端换成满足同一预算的另一族。若 $U_r$ 具有分离二点极限且已标定 $\langle U_r(x)\Phi(z)\rangle\to c K(x-z)$ 于分离紧集一致，则 $U_r-c\Phi$ 的分离自核及真平面范数均为零。此处次数、绝对系数在紧支小球的支配和已标定响应都属于适用条件；未证明所有可能的原模型奇标量均可用此类多项式逼近。

只用 (1) 时，在四条互异磁腿上写 $E_a(Y)=\langle (Q^t_P\Phi+\nabla\Phi)(y_a)\prod_{l\ne a}\Phi(y_l)\rangle$。中心转动、特殊共形与膨胀误差全为零，四点标量的几何律及球外通量于是给 $\sum_a k(y_a)\cdot E_a(Y)=0$ 对所有十个共形 Killing 场成立。一般四点有两个独立交比，这些约束仅使四根误差作为一形式位于 $d\log u,d\log v$ 的张成空间；它们的系数仍是实际六磁点通量。真平面正性容许正的横向力范数，粗界 $|y-z|^{-2\Delta-2}$ 超出三维局部可积范围。上述绝对协方差法对两端平移壳另损失 $r^{-2}$，仅当 $\delta>2\Delta+1$ 时可直接据此消去二者。[原四源行列式在标量投影上的下界](radial-gap-ward-test.md)反而要求 $\delta\le2\Delta+1$。因此在这条实际分支，单靠上述绝对值预算没有可用的严格余幂；要恢复单根平移，必须测出带符号的角向响应或另取几何输入。

只检验几何前提时，可用关于单位球的 Kelvin 反演。平移已从原格继承，反演与平移共轭给特殊共形变换；这些变换生成连通的 Möbius 群，已有的真镜反射给离散分量。要求该实际六磁点在所有分离构形上服从一次反演的六腿变换律即已足够。
