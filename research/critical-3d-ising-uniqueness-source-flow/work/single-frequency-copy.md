# 单频读数恢复固定磁窗的各阶响应

在同一份实际临界自旋上做空间平移。用 $Y_R=X_{1/R}$，$v_R(f)=\mathbb E Y_R(f)^2$，$\psi$ 仍为单位方差参考窗。对任一固定非负非零紧支光滑 $f$，选 $0<\vartheta<1$，例如 $\vartheta=1/2$。下列两个有限尺度估计恢复 $Y_R(f)$ 的标准化各阶累积量和它在共同规范中的方差。它们适用于高斯与非高斯子列。全部单频实验使用**所测源在零场下自身的标准差**作分母。

令同一测试的 $m$ 份副本沿一个轴按宏观间距 $L$ 放置，$L$ 大于固定支撑直径的四倍。取原格整数平移（例如平移第 $i$ 份 $i\lceil LR\rceil$ 个格点），各副本的边际精确相同。两个副本按 $Y_R$ 归一的零场协方差满足 $0\le C_{ij}\le C_f/(L|i-j|)$。事实上相距 $dR$ 时，上盖为 $C R^6q(c dR)/(R^3u_R)$，$q(s)\le C u_s/s^3$，滑动红外 $u_{dR}/u_R\le C d^2$。参考窗与目标窗的交叉协方差同样成立，且 $v_R(f)$ 在足够大 $R$ 上有固定正的上下界。[窗方差与滑动红外比较](relative-momentum-profile.md)

## 零场读余弦

取每份 $f$ 的单位方差磁化 $X_i$，令 $T_m=\sum_i X_i/\sqrt{\operatorname{Var}(\sum_i X_i)}$，$Q_m=\log\mathbb E\cos(\vartheta T_m)$。若 $\phi_R(s)=\mathbb E\exp(isX_1)$，则
$$
 Q_m=m\log\phi_R(\vartheta/\sqrt m)+O_f\big(\log(2m)/L\big).        \tag{1}
$$
总方差为 $m[1+O_f(\log(2m)/L)]$。在固定频率上换回 $\sqrt m$ 归一只付同阶误差（也可用 $|\sqrt{\operatorname{Var}/m}-1|$）。再依次分开首 $i$ 窗与下一窗。FKG 给两者正关联，用协方差的尾概率积分表示，有 $|\operatorname{Cov}(e^{isA},e^{itB})|\le |st|\operatorname{Cov}(A,B)$ 对这些正源和成立。加总便得乘积误差。取 $L\ge C_f\log(2m)$ 即可。原 $\mathbb E\cos(\vartheta T_m)\ge1-\vartheta^2/2$，独立乘积也有统一正下界，可取实对数。

正源 Lee–Yang 乘积在单位方差规范下有共同的无零盘 $|z|<\sqrt2$。以匹配的单窗累积量 $\kappa_{2j,R}=\kappa_{2j}(X_1)$ 展开，对 $k\ge2$，
$$
 Q_m=-\frac{\vartheta^2}{2}
     +\sum_{j=2}^k\frac{(-1)^j\vartheta^{2j}\kappa_{2j,R}}{(2j)!\,m^{j-1}}
     +O_{f,k}(m^{-k}+\log(2m)/L).
$$
余项对尺度统一，因为根权之和至多 $1/2$。取 $m,2m,\ldots,km$ 的读数，以节点 $1,1/2,\ldots,1/k$ 的 Lagrange 插值取次数 $k-1$ 的系数，再乘已知常数与 $m^{k-1}$。所得 $\widehat\kappa_{2k,R}$ 满足
$$
 |\widehat\kappa_{2k,R}-\kappa_{2k,R}|
 \le C_{f,k}\left(m^{-1}+m^{k-1}\log(2m)/L\right).                 \tag{2}
$$
固定宏观形状后可任取精度。单用首项 $m\to\infty$ 会使所有形状都给同一读数。

## 一枚固定磁场插入标定相对方差

固定 $h>0$。放置 $m$ 份参考窗，第一份记为 $U$，在原零场律上按 $e^{hU}/\mathbb E e^{hU}$ 倾斜一次。取这些参考窗的和，除以零场真实标准差，在频率 $\vartheta$ 读其特征函数的主相位，记为 $A_m$。在下一站再放置一份 $f$（使用题面的 $Y_R$ 系数），以新总和的零场标准差重做相同读数，记为 $B_m$。则充分大 $m$ 及 $L\ge m^3$ 时
$$
 \left|2m(1-B_m/A_m)-v_R(f)\right|
 \le C_{h,f}\big(m^{-1}+m^{3/2}\log(2m)/L\big).                   \tag{3}
$$

具体地设 $\varphi_R(s)=\arg\mathbb E_{hU}e^{isU}$，在零附近取连续支。真实 $\mathbb E_{hU}U=a_R\ge h e^{-h^2/2}$，由零场对称、$\operatorname{Var}U=1$ 及次高斯矩界可知。倾斜后的固定各阶绝对矩统一有界，故 $\varphi_R(s)=a_Rs+O_h(s^3)$，$\varphi_R'(s)=a_R+O_h(s^2)$。若所有窗相互独立，上述两读数恰为 $\varphi_R(s),\varphi_R(s')$，其中 $s=\vartheta/\sqrt m$，$s'=\vartheta/\sqrt{m+v_R(f)}$。其它未倾斜因子均为实正。由 $s'-s=O_f(m^{-3/2})$ 和导数展开，有
$$
 \frac{\varphi_R(s')}{\varphi_R(s)}
 =1-\frac{v_R(f)}{2m}+O_{h,f}(m^{-2}).
$$

为在实际倾斜原态中支付误差，用 $V$ 临时表示其余所有窗磁化之和。将 $\mathbb E_{hU}e^{is(U+V)}$ 拆成两个边际，FKG 与任意外场的二点协方差上盖给代价 $\le s^2\operatorname{Cov}_0(U,V)$。沿磁强从零积分到 $h$，有 $|\mathbb E_{hU}e^{isV}-\mathbb E_0e^{isV}|\le h|s|\operatorname{Cov}_0(U,V)$。两式都可从上一节的正关联协方差积分公式得到，后一式对 $U$ 取线性函数。剩余零场和照 (1) 拆开。改用真实零场方差时的参数误差为 $O(s\log(2m)/L)$，倾斜和的期望绝对值至多 $C_h\sqrt m$（协方差上盖和对 $U$ 的积分控制其方差、均值）。两套比较的复特征函数误差均为 $O_{h,f}(\log(2m)/L)$。独立乘积模有正下界，主相位有同一误差。$A_m\asymp_h m^{-1/2}$，故形成比值并乘以 $2m$ 后正得 (3)。[Ding–Song–Sun，推论 1.3](https://arxiv.org/html/2107.09243v3#S1)

由此可把全律选择限制为同一频率、同一紧参考窗的平移组合。对每个有理平移的正整数和 $f$ 应用 (2)、(3)，例如固定 $k$ 后取 $L\ge m^{k+2}$。若这些固定实验读数在任意两个晚尺度间趋同，先在尺度间过极限再送 $m\to\infty$，则所有这类 $f$ 的方差和全矩都已选定。按正整数系数作多项式极化恢复联合矩。$\widehat\psi$ 为非零实解析函数，实零集体积为零，故其有理平移在切线共同协方差上盖的 $L^2$ 范数中张成稠密子空间，证明见[单窗的完备性](separated-source-pressure.md#单个空间窗的完备性)。另一方面唯一场律当然决定每个固定实验。格平移取整与对应固定宏观平移的差在固定实验的 $L^2$ 中为 $O_{m,L,f}(R^{-1})$，由测试的光滑性和共同方差界得到。论证始终允许所有实格距；实际仍须选择这些固定实验的晚尺度响应。
