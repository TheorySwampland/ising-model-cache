# 白噪声端点中的正则力与一对分离磁窗

在一条实际、已按 $\mathbb E X(\psi)^2=1$ 归一的磁子列上，设完整协方差为 $c\delta_0+K_0$，其中 $c>0$、$K_0(x)=C_\sigma |x|^{-2}$、$C_\sigma>0$。对分离四磁点取[磁维数一的径向谱条件](endpoint-force-flow.md)：正、局部有限、收敛的幺正磁对 OPE，维三自旋二权重 $B>0$，维二及维三两处标量权均为零。所得结论涉及这条磁律在原单窗尺度流下的整条轨道。严格分离的两磁点为另一只完全可测的归一窗，能从总磁场的小尺度白噪声中读出正则平移误差。

## 两种归一化

写 $X=Y+W_c$，采用[原方格预测和创新](contact-lift.md)。记 $v_0=K_0(\psi,\psi)>0$、$v_w=c\int\psi^2>0$，有 $v_0+v_w=1$。对 $f_\lambda(x)=f(x/\lambda)$，取
$$
 V_\lambda=v_w\lambda^3+v_0\lambda^4,\qquad
 p_\lambda=\frac{v_0\lambda^4}{V_\lambda},\qquad
 Y^\lambda(f)=\frac{Y(f_\lambda)}{\sqrt{v_0}\,\lambda^2}.
$$
$Y^\lambda$ 始终使用正则单窗方差。以 $G$ 表示独立、满足 $\mathbb E G(\psi)^2=1$ 的白噪声，[实际全实格距尺度流](../input/foundation.md)在这些律上准确给出
$$
    X^\lambda\ \stackrel{\rm law}=          \sqrt{p_\lambda}\,Y^\lambda+\sqrt{1-p_\lambda}\,G .          \tag{1}
$$
$Y^\lambda$ 的二、四点均不随 $\lambda$ 变，高阶可随之变化。其全部固定阶矩由同一个 $K_0/v_0$ 的 Wick 和支配，故各固定 Schwartz 半范数和指数矩在尺度轨道上一致。弱极限紧性、矩确定性与所有混合矩收敛可按[单窗紧性原稿](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/compactness-route.md)的特征泛函证明直接应用于该正则场族。

## 在原磁场上测一项比值

对未另外归一的 $Y$，写其单根平移误差为 $E_{Y,i}=Q^t_{P_i}Y+\partial_iY$，横向轴核为 $f_Y(r)$，置 $v(r)=r^4 f_Y(r)$。这里的应力按正则磁对在维三自旋二层的三点系数标定。[去接触后的 FK 偶幂估计](off-diagonal-fk-moment.md)使膨胀荷与共球切性的论证在 $Y$ 上成立，[端点力和规则](endpoint-force-flow.md)因而给
$$
  v\downarrow,\qquad b_-=v(0+),\quad b_+=v(\infty),\qquad
  b_--b_+=\tfrac13\int_0^\infty r^5
        \langle(\partial\cdot E_Y)(re_3)(\partial\cdot E_Y)(0)\rangle\,dr.
                                                                    \tag{2}
$$
同文的单根奇流荷计算也仅需去均值的两跨腿估计，它在全部标号互异处直接取原格极限，所得正则密度再积分即可。

在 $X^\lambda$ 的单位尺度上测横向力的反射两点 $d_\lambda(r)$，镜距为 $r>0$，取分离的球壳及导数校准。应力用**该尺度实测的分离磁二、四点**标定。在严格分离阶段，各磁腿均避开其余腿，分裂方向和球面可平滑。因此普通原格二、四、六磁窗已能测到这项；白噪声只在外根碰撞时的补项见[原格应力的提升](contact-lift.md)。乘磁场以常数时，校准应力的两磁系数随磁对一同乘其平方，物理单位的 $t$ 保持原校准；一磁根力则线性变化。在坐标 $x$ 处，格距变换将磁密度乘 $\lambda^3/\sqrt{V_\lambda}$，应力的三维密度与面积合计给力再乘 $\lambda$。故
$$
        d_\lambda(r)=\frac{\lambda^8}{V_\lambda} f_Y(\lambda r)
                 = \frac{p_\lambda}{v_0}\frac{v(\lambda r)}{r^4}.     \tag{3}
$$
固定任意一对非负非零、紧支分离的 $f,g$，则 $K_0(f,g)>0$。同一原格总磁窗的二点为 $(p_\lambda/v_0)K_0(f,g)$。所以可以不经白项方差相减，直接测量
$$
    \frac{r^4d_\lambda(r)}
       {\mathbb E X^\lambda(f)X^\lambda(g)}
           =\frac{v(\lambda r)}{K_0(f,g)} .                          \tag{4}
$$
它对 $\lambda$ 非增。两端之差为 (2) 右端除以 $K_0(f,g)$。若 $b_->0$，即使 $r=1$ 的未除分母的范数也必按 $\lambda b_-/v_w$ 趋零。式 (4) 留下其有限非零的极限。若 (4) 在小尺度趋零，则 $v\equiv0$；正则场获得全阶 Ward，[白噪声标量补项](contact-lift.md)遂给同一条总磁子列上所有重叠磁窗的 Ward。$b_-=0$ 与这一个候选的平移成功等价；另一局部候选可有不同电荷。

## 尺度轨道的两个端点

对 $\lambda_j\to\infty$，(1) 的 $p_{\lambda_j}\to1$；因此 $Y^{\lambda_j}$ 的每一个积聚律与同列总磁律具有相同极限，均为真的磁切线。对 $\lambda_j\downarrow0$，$p_{\lambda_j}\to0$，总磁律始终趋向单位白噪声，正则磁律仍可有各自积聚点。对两端的正则律都能使用共同四点预算：直接在各尺度的六磁范数、四磁标定和二磁项上应用固定分裂、正缓冲的同一测试再取极限。各级相邻壳的逼近只用同一个二、四点及全阶 Wick 包络，尺度一致，见[端点力的分离近似](endpoint-force-flow.md)。因此小尺度正则积聚律的余量二点为 $(b_-/v_0)I_{ij}(x)/|x|^4$；大尺度正则积聚律则为 $(b_+/v_0)I_{ij}(x)/|x|^4$。两个端点的奇流都在分离点守恒，且绕单磁根的球面积分为零。若 $b_->b_+$，正则磁轨道的两个端点集合不相交，因为 (4) 在它们上取不同的值。若 $b_+=0$，大尺度所有积聚律都给出完整非局域磁场的 Ward。即使如此，原混合律上仍须测小尺度端才能决定 $b_-$。

小尺度端的正则磁高矩仍能由同一格点自旋重建。取 Gibbs 原稿的方格预测 $Y_m$，在固定 $\lambda_j$ 先用 $Y_m(f_{\lambda_j})/(\sqrt{v_0}\lambda_j^2)$ 测磁多项式，按联合矩收敛选择足够细的格距；要求格网物理直径 $o(\lambda_j)$，并使 $\lambda_jN_m\to\infty$。同一慢对角将缓冲壳误差控制在相对于正则磁窗自身单位的精度。相对于总单窗归一，预测场的放大倍数为 $p_{\lambda_j}^{-1/2}\asymp\lambda_j^{-1/2}$。也可逐个有限磁阶在总磁矩中反演 (1) 的独立 Gaussian 配对，再除以 $p_{\lambda_j}^{n/2}$；在固定 $\lambda_j$ 的阶段先保证相应精度。这给出了同一原模型上局部可测的正则端点，未将它自动识别为小尺度总单窗原磁切线。两种归一化的区别由 (3) 及真分离窗 (4) 直接显示。
