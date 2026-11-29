# 任意固定正宽度比上的磁化权重

上一条[镜像方差界](free-cylinder-variance.md)在大宽度比上使圆柱方差接近全格值。为传递一个常数下界，只需保住正的份额。这对较窄的固定形状同样成立，常数依赖形状。

## 从内部一小块支付方差

取满耦合临界自由圆柱 $\Gamma_R\times\mathbb Z$，归一化的非负光滑 bump $\varphi$ 在其宏观内部某个开立方体上有正下界。具体要求是各大 $R$ 上，以相应格点为心、半宽 $\delta R$ 的三维盒完全包含于圆柱，该盒中心的固定比例邻域也在 $\varphi$ 的正下界区；$\delta>0$ 固定。可允许中心相差有界格数。则

$$
c_{\delta,\varphi}\le
\frac{\operatorname{Var}_{\Gamma_R,\beta_c} M_R(\varphi)}
     {\operatorname{Var}_{\infty,\beta_c} M_R(\varphi)}\le1.
\tag{1}
$$

取一枚固定的非负单位小 bump，在较小尺度 $r=\lfloor\epsilon R\rfloor$ 平移进上述正下界区。先固定足够大的镜像倍数 $M_0$，再令 $\epsilon>0$ 足够小，使半宽 $M_0r$ 的自由立方体在内盒中、小 bump 被 $\varphi$ 的固定倍数支配。对这个较小探针应用镜像方差界，至少保住其全格方差的一半，即至少 $c r^3\chi_r$。GKS、源非负性及滑动红外界 $\chi_r\ge c(r/R)^2\chi_R$ 给大探针的圆柱方差以 $c\epsilon^5R^3\chi_R$ 的下界。全格大探针方差由支撑的体积和滑动红外界至多 $C_\varphi R^3\chi_R$。得 (1)，在所有大尺度成立。给定 $\epsilon$ 后其份额可以很小，但不随 $R$ 再损失。[镜像估计及所用二点界](free-cylinder-variance.md)

## 较窄截面上的奇谱供应

设非负切片源 $B=b_RR\sum_x b(x/R)Z_x$ 在截面内部一块开集上系数有正下界。仍用原 $b_R$。沿 SQ 尺度，$C_B(0)=\|B\Omega\|^2\le C$ 由全格平面方差支配。用上一段在 $b$ 的内部及时间长度 $O(\epsilon R)$ 内放一个三维正探针，得到其原归一化方差至少是 $c_\epsilon>0$。写为切片协方差的时间双和，放宽空间系数到 $b$ 的固定倍数，得

$$
c_\epsilon\le \frac C{R^2}
\sum_{|k|,|l|\le\epsilon R} C_B(|k-l|/R).
$$

此处 $C_B(t)=\langle B\Omega,e^{-tRH_\Gamma}B\Omega\rangle$，为正谱的 Laplace 变换。时间差不足 $sR$ 的项合计至多 $C'\epsilon(s+1/R)$，其余至多 $C'\epsilon^2 C_B(s)$。取固定小 $s>0$，得 $C_B(s)\ge c'_\epsilon$。对每个固定 $t>s$，在以 $C_B(0)$ 归一化的正谱上用 Jensen，有 $C_B(t)\ge C_B(0)[C_B(s)/C_B(0)]^{t/s}\ge c_{\epsilon,t}>0$。因而即使截面相对较窄，任何固定宏观时间的自相关仍有下界。同时全格滑动红外界给 $C_B(T)\le C/T$ 于大 $T$。截去极低与极高能量，便在某个固定 $0<\alpha<K<\infty$ 上得到正的奇谱质量。最低奇能量也满足 $R m_o\le C_\epsilon$。

对镜面对称的两枚内块，上述论证也支付圆柱匹配高斯的[实时间符号间隔](ordered-energy-sign.md)。它只给一个有磁化权重的能区，未将其中的质量全部压到最低奇能级。[严格偶谱空缺](cylinder-pair-threshold.md)所需的最低磁矩阵元仍须另行估计。自由长方形 $R\times\lfloor R/2\rfloor$ 及其内块满足这里的几何条件。
