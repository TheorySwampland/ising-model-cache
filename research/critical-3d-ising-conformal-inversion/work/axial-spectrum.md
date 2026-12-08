# 原模型点对的角谱及时间比较

取[四点 OS 表述](os-pair.md)的同一实际候选和[镜面比较](hinge-comparison.md)的六边斜率。使用分离点 Euclidean 与尺度协变和二点 $g(d)=A d^{-2\Delta}$。下列估计不以四点反演为前提。

## 不同时间间距的比较

在相距 $T>0$ 的两个平行平面内各放一个固定点对，整体改变 $T$，横向位置和点对方向保持固定。设 $C(T)=S_4-g_{12}g_{34}$，$b_e$ 是四条交叉边的横向长度，$B=\max_e b_e^2$。则
$$
 (T^2+B)^{2\Delta} C(T)\quad\text{随 }T\text{ 非增}. \tag{1}
$$
证明时先取非共面点组。对内部边，$\partial_{g_e} C\le0$；对交叉边，$0\le\partial_{g_e} C\le g_{\bar e}$，其中 $\bar e$ 是对边。把所有六个 $g_e$ 同时放大时 $C$ 为二次齐次，故 $2C\le\sum_{e\ {\rm cross}}g_e\partial_{g_e}C$。沿指定轨道 $g_e=A(T^2+b_e^2)^{-\Delta}$，于是
$$
 -C'(T)=2\Delta T\sum_{e\ {\rm cross}}\frac{g_e\partial_{g_e}C}{T^2+b_e^2}
 \ \ge\frac{4\Delta T}{T^2+B}C(T).
$$
取两个正时间的积分形式，借分离点连续性涵盖共面及平行点对。由[双融合定理](double-fusion.md)，$T^{4\Delta}C(T)\to2(1-\lambda)A^2$。式 (1) 给有限 $T$ 的单侧夹逼，尤其 $C(T)\ge 2(1-\lambda)A^2(T^2+B)^{-2\Delta}$。

## 原生角谱多出两次衰减幂

令两点对均长一、横向中点重合、相对转角为 $\theta$，均以实际 $T$ 为时间间距。写
$$
 C_\theta(T)=D_0(T)+\sum_{n\ge1} D_n(T)\cos(n\theta),\qquad D_n(T)\ge0 .
$$
这里 $D_n(T)=\|P_n w_{T/2}\|^2$ 是中心化 OS 点对态在横向 $SO(2)$ 第 $n$ 个实角频率上的范数平方；参见[点对态构造](os-pair.md)。奇数频率因端点交换而消失。特别地 $C_0$ 取角度零，区别于角平均 $D_0$。则
$$
 \boxed{\ \sum_{n\ge1}n^2 D_n(T)\le\Delta A^2 T^{-4\Delta-2}.\ } \tag{2}
$$
为证此式，记三个配对积为
$$
 U=A^2,\quad V=A^2(T^2+\sin^2(\theta/2))^{-2\Delta},\quad
 W=A^2(T^2+\cos^2(\theta/2))^{-2\Delta}.
$$
在对边等长的非共面四面体上，写 $S=F(U,V,W)$。一对相对的二点值同为 $\sqrt V$，同时沿两边微分，镜面上界给 $0\le F_V\le1$；另两坐标同理。固定 $T$，由 $0<\theta<\pi$ 向内积分，$V$ 递减，$W$ 递增，故
$$
 0\le C_0(T)-C_\theta(T)\le V(0)-V(\theta).
$$
左端来自各 $D_n\ge0$，边界值由连续性取得。除以 $\theta^2/2$ 并令 $\theta\to0$，对各非负 $D_n[1-\cos(n\theta)]$ 用 Fatou，就得 (2)。也可先对有限频率求和。该估计只比较真实自旋矩与 Riesz 对边斜率。

在任一非零角扇区，若 $\mu_{n,u}$ 为固定正高度 $u$ 的实际 OS 态的时间能量谱测度，则 $D_n(2u+h)=\int e^{-hE}d\mu_{n,u}(E)$。取 $h=1/\epsilon$ 得
$$
 \sum_{n\ge1} n^2\mu_{n,u}([0,\epsilon])\le e\Delta A^2\epsilon^{4\Delta+2}.
$$
若另有[四点 OS 表述](os-pair.md)的共形径向 Hankel 条件，则 $D_n(\sinh y)$ 的正 Laplace 测度在 $n>0$ 时支撑于 $[4\Delta+2,\infty)$：其变换由 (2) 按 $e^{-(4\Delta+2)y}$ 衰减。这里区分真实时间能量及条件性的径向谱参数，两者不互换。

在该稿的固定交比轴向形变中，等长基点正高度为 $v$，变形后的分拆高度为 $u>0$。角系数 $k_n(s)$ 为同一 $P_n w_u$ 的酉膨胀矩阵元，故 $|k_n(s)|\le D_n(2u)$。因此实际形状误差的高频尾满足
$$
\sup_\theta\left|\sum_{n>N}\big[k_n(s)-k_n(0)\big]\cos(n\theta)\right|
 \le \frac{\Delta A^2}{(N+1)^2}
 \left[(2u)^{-4\Delta-2}+(2v)^{-4\Delta-2}\right]. \tag{3}
$$
在可比尺度上，式 (3) 给出有限角频率的截断误差。在大时间间距上，它把整个非零角部分的绝对误差压到双融合主尺度 $T^{-4\Delta}$ 以下两个幂。

固定 OS 高度 $h>0$，把未乘长度权重的真实二自旋点对改为长度 $\epsilon$。由膨胀的酉性，其非零角频质量满足
$$
 \sum_{n\ge1}n^2\|P_n V_{\epsilon,h}\|^2
 =\epsilon^{-4\Delta}\sum_{n\ge1}n^2D_n(2h/\epsilon)
 \le \Delta A^2\epsilon^2(2h)^{-4\Delta-2}.
$$
因此旋转此小点对产生的 OS 态之差至多为 $\sqrt\Delta A\,\epsilon (2h)^{-2\Delta-1}|\theta|$。任何非零角投影上的 $\epsilon^{-\alpha}$ 点分裂提取，若 $\alpha<1$，范数都趋零。若某个非零局部角算符以这种非零 OS 态极限构造，其齐次维数 $2\Delta+\alpha$ 至少为 $2\Delta+1$。特别在 $\Delta>1/2$ 时，该提取通道排除了维数二；其他复合算符的探针须另作估计。

## 矩形读数的加强

对 $\theta=0$ 有
$$
 (1+2T^2)^{2\Delta} C_0(T)\quad\text{随 }T>0\text{ 非增}. \tag{4}
$$
为得到所需的边界斜率，在角度零的矩形附近以两个半径、中心间距和相对角的余弦表示对边等长构型。等价地，可取对边等长坐标 $(a,\pm b,\pm c)$ 的四种偶符号顶点。在矩形处一个坐标为零，另两个非零；沿消失坐标的共同符号翻转由空间反射实现，故 $S$ 在该坐标上为偶解析函数。因而 $F$ 对三个对边平方长度（它们是 $a^2,b^2,c^2$ 的可逆线性组合）、继而对正的 $U,V,W$ 解析至此边界；内部斜率界保持成立。

置 $k=T/\sqrt{1+T^2}$，在矩形处 $X=V F_V,\ Y=W F_W$。$C_\theta$ 在 $\theta=0$ 取最大值，其角二阶导数为 $-\Delta X/T^2+\Delta Y/(1+T^2)$，故 $X\ge k^2Y$。$F$ 一次齐次、$F_U\le1$ 给出 $C_0\le X+Y$。沿 $T$ 求导有
$$
 -\frac{T C_0'(T)}{4\Delta}=X+k^2Y
 \ge \frac{2k^2}{1+k^2}(X+Y)
 \ge \frac{2T^2}{1+2T^2}C_0(T),
$$
即式 (4)。若 $C_0>0$，其实际双曲时间对数斜率至少为 $4\Delta\cdot 2k/(1+k^2)$，距共形必要下界 $4\Delta$ 的相对损失至多 $(1-k)^2/(1+k^2)=O(T^{-4})$。正方形 $T=1$ 处还可直接检验：交换矩形两边并缩放给 $A^2+C_0(T)=T^{-4\Delta}[A^2+C_0(1/T)]$，故 $-C_0'(1)=2\Delta[A^2+C_0(1)]$。Wick 配对上界 $C_0(1)\le A^2(1+2^{-2\Delta})<2A^2$ 使实际对数斜率在此严格大于 $4\Delta$（当 $C_0(1)>0$）。这些结论没有判定一般固定交比处低角频的带符号膨胀响应。
