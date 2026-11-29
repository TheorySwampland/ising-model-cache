# 删去一条完整磁腿后的精确四点读数

在同一有限自由图 $H$ 取四枚正磁化源。独立抽 $C,D$ 的端点、其带源电流和一份真空，$K$ 为两色并图的完整源分量。记 $C_{AB}(D')$ 为自由子图 $D'$ 的原 $A,B$ 磁腿，删掉的端点系数取零。设 $p$ 是原 $AB,CD$ 两份有源电流在完整并图中四端接通的概率。有限图的分量展开直接给

$$
p=\frac{-\kappa_H(M_A,M_B,M_C,M_D)}{2 C_{AB}(H) C_{CD}(H)}
= E_K\!\left[1-\frac{C_{AB}(H\setminus K)}{C_{AB}(H)}\right]. \tag{1}
$$

确实，在原两色有源电流分离的记录上，先暴露含 $C,D$ 的整个分量，保留它内部的两色整数。在该分量两色分别无源和带 $c,d$ 源，接向余图的边全空。若其顶点集为 $T$，未归一化的内部权重记为 $W_{cd}(T)$。余图两份配分权重的乘积是 $Z_{H\setminus T}^2 G_{H\setminus T}(a,b)$。除以 $Z_H^2$ 后，前因子 $W_{cd}(T)(Z_{H\setminus T}/Z_H)^2$ 正好是单独抽 $cd$ 电流加真空时该分量的未归一化质量。按原端点求和，再除以两条磁腿，所得即 $1-p$。这是[两条分离电流的分量展开](thermal-current-survival.md)在宏观蓝磁源上的直接应用。

若 $A,B$ 互不相交，保留所有顶点、把接于 $K$ 的任一键耦合乘 $1-s$，所得图记为 $H_s(K)$。当 $s=1$，$K$ 内的孤立自旋在 $AB$ 磁腿上贡献零。于是 $p$ 也等于以下非负积分

$$
\int_0^1 E_K\!\left[
 \frac{C_{AB}(H_s(K))}{C_{AB}(H)}
 \sum_{e:\,e\cap K\ne\varnothing}
 \frac{J_e\,\mathbb P^{AB,0}_{H_s(K)}(e\in P_s)}
      {\sinh((1-s)J_e)\cosh((1-s)J_e)}
\right]\,ds. \tag{2}
$$

只对 $J_e>0$ 的键求和，在 $s<1$ 用[单桥对数导数](magnetic-current-bridge.md)，端点按积分极限取值。在初始齐次耦合 $J_e=\beta$ 时，设 $j$ 是[按端点计的桥接触次数期望](pivotal-blue-contact.md)，则被积函数的初值介于 $\beta j/(2\sinh\beta\cosh\beta)$ 和 $\beta j/(\sinh\beta\cosh\beta)$。整段积分只抽一次蓝分量，受弱化的红磁腿及红桥随 $s$ 重新取原律。如果 $p$ 沿 $j$ 有正下界的原 SQ 子列趋零，则被积函数至少为其初值固定比例的 $s$ 集合长度为 $O(p/j)$，这一判断不要求导数随 $s$ 单调。

## 两色各自留在平面的一侧

取半宽 $H_0=3R/4$ 的自由立方盒，层距 $R$，红色两枚圆盘的横坐标中心都在 $R/4$，蓝色两枚都在 $-R/4$，圆盘半径 $R/10$。对于任何固定 $0<\beta<\beta_c$，该**固定跨层配对本身**满足

$$
 p\le C_\beta e^{-c_\beta R},\qquad
 \mathbb P(Z>0)+\mathbb P(X>0)\le C_\beta e^{-c_\beta R}. \tag{3}
$$

这里 $Z$ 为红桥对蓝增广分量的端点命中数，$X$ 为两份记录共用的真实桥数。两条分母磁腿均跨越整个层距。证明从 (1) 开始。取红半盒 $L=H\cap\{x\ge1\}$。蓝 $K$ 没有到达 $x=0$ 时，$L\subset H\setminus K$。故

$$
p\le \mathbb P(K\cap\{x=0\}\ne\varnothing)
      +1-\frac{C_{AB}(L)}{C_{AB}(H)}. \tag{4}
$$

对固定蓝端点 $c,d$，蓝项至多 $2G_H(c,\theta d)/G_H(c,d)$，$\theta$ 是 $x=0$ 反射。对红端点 $a,b$，$G_L(a,b)$ 从下由无限自由二点减半盒各个面的像点费用控制，$G_H(a,b)\le G(a,b)$。蓝分母亦可从下用原盒六面像估计。半盒面的位置在格点或半格处的差别只改 $O(1)$ 距离。所有端点均有固定比例面余量，各像位移至少将一个绝对坐标增加 $cR$，其余不变。亚临界逆关联长度是坐标反射对称的严格凸范数，所得超额在这些紧的比例几何上至少 $c_\beta R$。因此两个右端项都以指数趋零。最后 $X>0$ 蕴涵原生接通，$\mathbb P(Z>0)\le 2p$ 由原单侧比较，得到 (3)。因 $0\le X,Z\le C R^3$，两项一阶矩也以指数消失。[平面命中与六面比较](tetrahedron-contact.md) · [Campanino–Ioffe–Velenik 的亚临界二点渐近](https://arxiv.org/abs/math/0111274)
