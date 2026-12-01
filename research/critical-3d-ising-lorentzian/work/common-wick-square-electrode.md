# 两个相反振幅框架可分别恢复同一 Wick 平方和

取 $q(R)=R^{-p}\ell(R)$、$1\le p<3/2$ 的原临界 Gaussian 切向，记四份真实磁化的独立极限为 $\Phi_i$，协方差核为 $C(x,y)=c|x-y|^{-p}$。写 $P_x=\prod_i\sigma^i_x$，$\eta_{ij}=\sigma^i\sigma^j$。每个跨副本软重叠按 $(R^3q(R))^{-1}$ 的格和规范，方差约定使其极限为对应的 $\Phi_i\Phi_j$。若原磁场另带共同的固定规范因子，各二次读数同乘该因子的平方。真实跨副本重叠在这一范围可通过软磁点分裂作均方逼近。[原欧氏跨副本点分裂](overlap-square-contraction.md)

对 $j=2,3,4$，以 $\{k,l\}=\{2,3,4\}\setminus\{j\}$ 定义

$$
         A_j^+=(\eta_{1j}+\eta_{kl})/2,\qquad
         A_j^-=(\eta_{1j}-\eta_{kl})/2 .
$$

正侧的三份 $A_j^+$ 都是同一个 Ellis–Monroe 框架的旧顶点振幅函数。它们在 $P=-$ 时为零，在 $P=+$ 时由轴标判号。将一个原副本全局翻号后的相反框架可逐一读取 $A_j^-$，所需的固定符号改向由翻的是哪一色决定。在同一组原自旋上分别考虑这两份实际记录。

## 一种重叠的平方读出四份磁 Wick 平方之和

以下只需固定 $j=2$。取非负的单位质量紧光滑核 $\rho$，$\rho_\epsilon(x)=\epsilon^{-3}\rho(x/\epsilon)$，记

$$
 c_\epsilon=\iint\rho_\epsilon(u)\rho_\epsilon(v)C(u,v)\,du\,dv
             =c_1\epsilon^{-p}.
$$

在每个格尺度把 $A^\pm_{2,R}$ 当作上述规范的原重叠测度，令 $A^\pm_{R,\epsilon}(x)=(\rho_\epsilon*A_{2,R}^\pm)(x)$。对紧光滑实权 $f$，定义两份真正分别可见的读数

$$
 Z_{R,\epsilon}^\pm(f)=\frac4{c_\epsilon}
    \int f(x)\big[A^\pm_{R,\epsilon}(x)^2-
                          E A^\pm_{R,\epsilon}(x)^2\big]dx.           \tag{1}
$$

先取 $R\to\infty$、后取 $\epsilon\downarrow0$，两者分别重建同一个二次磁场

$$
                        T(f)=\sum_{i=1}^4:\!\Phi_i^2\!:(f).          \tag{2}
$$

这里重建有均方意义。可先把 (2) 换成原软场在固定分辨率 $\delta$ 的中心化平方和，比较此原变量与 (1) 的真实均方差，再令 $\epsilon,\delta\downarrow0$。特别地，

$$
       \lim_{\epsilon\downarrow0}\limsup_R
                 E|Z_{R,\epsilon}^+(f)-Z_{R,\epsilon}^-(f)|^2=0.     \tag{3}
$$

固定平滑宽度后，原重叠的点分裂、原软磁联合 Wick 极限以及各固定阶矩的一致界，把上述所有联合二阶矩传到四份同一 Gaussian 场上。对中心积分可先用有限 Riemann 和，平滑核的平移连续性及其导数的统一磁矩上盖支付逼近误差。

在极限中，$A_2^\pm=(\Phi_1\Phi_2\pm\Phi_3\Phi_4)/2$。Wick 展开其平滑平方，除常项外只有二阶和四阶混沌。式 (1) 的二阶分量对两种符号都精确为

$$
 \sum_i\int f(x)\iint
  \frac{\rho_\epsilon(x-u)\rho_\epsilon(x-v)C(u,v)}{c_\epsilon}
                  :\!\Phi_i(u)\Phi_i(v)\!:\,du\,dv\,dx.             \tag{4}
$$

内层对 $(u-x,v-x)$ 是一份支撑在 $O(\epsilon)$ 球内的概率核。点分裂的 Wick 二次协方差是两种 $C$ 乘积之和。在两个中心距离为正时它们趋于各自的同点极限。距离小于 $d$ 的中心对，给定两份独立概率核抽到的四个相对位移后，先对两中心积分。Cauchy–Schwarz 和 $\int_{|z|<d}C(z+a)^2dz\le C'd^{3-2p}$（对 $a$ 一致）给近对角的统一可积性。相同估计可与 (2) 的常规点分裂比较，故 (4) 均方趋于 (2)。

式 (1) 的四阶分量在两个中心距大于 $C_0\epsilon$ 时，其协方差绝对值至多 $C c_\epsilon^{-2}|x-y|^{-4p}$，每条配对线均跨过两中心。距较小时，平滑重叠的方差为 $O(\epsilon^{-2p})$，由二阶 Gaussian 混沌的四阶矩上盖和 Cauchy–Schwarz 得协方差至多 $C c_\epsilon^{-2}\epsilon^{-4p}$。在有界体窗内分区积分，四阶分量的方差为 $O_f(\epsilon^{3-2p})$，这里 $4p>3$。于是 (1)–(3) 成立。非负 $f$ 的 $\operatorname{Var}T(f)=8\iint f(x)f(y)C(x,y)^2dx\,dy$，非零 $f$ 时严格为正。

在正框架 $Y=H\Phi$ 中，$4A_j^+$ 各为四份 $:\!Y_i^2\!:$ 的一个正负各两项之和。例如 $4A_2^+=:\!Y_1^2\!:+:\!Y_2^2\!:-:\!Y_3^2\!:-:\!Y_4^2\!:$。其余两行分别按同一 Hadamard 列配对设置符号。三个差与 (2) 的总和构成一个可逆的四乘四 Hadamard 线性系统。故只从这一个框架全部旧顶点的振幅即可分别恢复四份沿 $Y_i$ 方向的 Wick 平方场。翻转后的框架同理，可以恢复相反旋量轴的四份平方。原各色的软磁号仍受该框架具有的真实偶号对称性约束。

取非零 $f\ge0$ 紧支撑在开过去半空间。小的固定 $\epsilon$ 下，(1) 只使用过去的旧顶点振幅；三个线性重叠差也只在那里读取。沿上述两限，每一份恢复的 $:\!Y_i^2\!:(f)$ 具有有界的实际欧氏二次预算，并在 OS 范数中制备自己的两粒子态。确实 OS 范数由欧氏均方范数上盖，可先作固定分辨率的点分裂比较，再由磁 Wick 极限传过反射。每色目标的反射平方范数恰为 $2\iint f(x)f(y)C(\vartheta x,y)^2dx\,dy>0$，$\vartheta$ 关于零时面反射。对固定精度也可先选光滑宽度，再作一个固定幅度的截断，得到只读该过去振幅的有界制备。这里用振幅读取的空间局部性；后文的全图电极条件投影需要另外处理时间支撑。

## 中性等色边可从共同平方的重建中积分

采用原乘积记录的[真空电极图](parity-electrode-posterior.md)，记带电键为 $F$，包括所有同域及跨域的带电键。全真空图 $\mathcal G$ 还含各同域的中性等色边，归入其可见的原 $P$。在此图的公平调和电压表示下，一枚真实 $\eta_{12}$ 的正、负两侧限制条件独立，$\eta_{34}=P\eta_{12}$。可在 $(P,\eta_{12})$ 后按原条件律再填充四份原自旋；因此同时比较原软磁与两份 $(1)$ 有合法联合律。[单重叠的调和电压与两侧直和](parity-harmonic-class.md#同一侧的三个真空电极)

对 $f\ge0$，设 $U^\pm=E[Z_{R,\epsilon}^\pm(f)\mid\mathcal G]$。实际两侧的独立给

$$
 \begin{split}
 E[(Z^+-Z^-)^2]
   &=E\operatorname{Var}(Z^+\mid\mathcal G)
     +E\operatorname{Var}(Z^-\mid\mathcal G)+E[(U^+-U^-)^2],\\
 U^\pm&=\frac4{c_\epsilon}\int f(x)
       \left[\sum_{a:\,P(a)=\pm} m_a(\rho_{\epsilon,x})^2
                      -EA^\pm_{R,\epsilon}(x)^2\right]dx .
 \end{split}                                                        \tag{5}
$$

这里 $m_a$ 是实际电极同类在软核内的格质量，归一化与 $A_{2,R}$ 相同；公平调和电压的字符平均使不同类的交叉期望为零。给定 $(P,F)$ 后，以正域中性开边和负域中性闭边为递增方向，余下的中性边满足 FKG。每次增加一个这样的变量，只能扩大正侧的同类关系、缩小负侧的同类关系。因 $f,\rho\ge0$，$U^+$ 递增、$U^-$ 递减，于是

$$
  E\operatorname{Var}(U^+\mid P,F)+E\operatorname{Var}(U^-\mid P,F)
                  \le E[(U^+-U^-)^2].                              \tag{6}
$$

由 (3)、(5)、(6)，在同样的先后极限下

$$
 \big\| Z_{R,\epsilon}^\pm(f)-E[Z_{R,\epsilon}^\pm(f)\mid P,F]\big\|_2
                      \longrightarrow0 .                           \tag{7}
$$

对实符号 $f$ 分为两份非负形状即可。因此两个相反振幅框架共有的非平凡磁 Wick 平方和，可以在真空电极图中只按 $(P,F)$ 读取；带电键的中性等色补全及公平电极电压都可随后积分。这使用的是同一组旧自旋的共同二次磁场。$F$ 的闭圈约束和带电边权仍在 (6) 的条件中，单条铁磁链的无色跳数另有自己的单键条件律。[给定带电键后的中性边 FKG](parity-harmonic-class.md#同一真实记录上相反符号的三窗电荷) · [铁磁串联的可见等式](series-amplitude-wire.md)
