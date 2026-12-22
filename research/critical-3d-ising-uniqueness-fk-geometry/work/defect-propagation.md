# 小窗四阶缺口怎样传到较大窗

在原三维最近邻临界自由态上记 $R=1/a$，$b_R=V(1/R)^{-1/2}$，$D_R=3-\mathbb E X_{1/R}(\psi)^4$。对每个固定 $K>1$，存在只依赖 $K,\psi$ 的 $C<\infty$ 和 $0<\alpha<1$，使全部充分大的实 $R$ 满足
\[
 \sup_{1\le s\le K}D_{sR}\le C D_R^\alpha . \tag{1}
\]
证明直接比较两个观测窗的原格点四阶连通质量。所给指数很小，以下只取决于一个固定平面域的调和测度。由紧性与解析唯一延拓也能推得某个趋零模数；这里得到的是取极限之前的幂估计。

## 先控制窗内构型

记 $u_R(x_1,\ldots,x_4)=-(b_RR^3)^4 U_4(x_1,\ldots,x_4)\ge0$，位置 $x_i\in\mathbb Z^3$。每个坐标方向各自排列四个标记，在排列固定时，用每个轴上三个相邻的非负整数间距 $g_1,\ldots,g_9$ 表示平移等价类。设每个轴的最小坐标为零，再按九个间距重建四个点。全空间平移不变，$u_R$ 是这九个量的函数，不同轴的次序可以不同。

以下只对所有坐标间距都至少 $c\varepsilon R$ 的构型作逐点估计，$0<\varepsilon\le1$，$\varepsilon R$ 充分大，固定常数 $c>0$。已有的 MMS 及滑动红外界给 $(b_RR^3)^2G(x-y)\le C_c\varepsilon^{-3}$，只要 $|x-y|\ge c\varepsilon R$。四点矩因 Wick 界至多 $C_c\varepsilon^{-6}$。

**一个间距的复延拓。** 固定其余八个间距，把当前间距 $g$ 看作隔开左右点群的轴向切口。若实整数 $g$ 将从 $[\lambda g_*,g_*]$ 选取，$g_*\ge\varepsilon R$，$0<\lambda<1/8$ 固定，其他间距均至少 $c\varepsilon R$，则这些 $u_R$ 值是同一个全纯函数 $F(g/g_*)$ 的取值。可取定义域 $\Re z>3\lambda/4$，界 $|F|\le C_{c,\lambda}\varepsilon^{-6}$。实际用到的各实值都在 $\Re z\ge\lambda$ 处。

为此先取整数基准间距 $g_0=\lfloor\lambda g_*/2\rfloor$，把反射平面取在其中央附近。两侧在基准构型已经分开。左右观测的反射内积在右群再平移 $n\ge0$ 步时形如 $H_{12}(n)=\int_{[0,1]}t^n\,dQ_{12}(t)$；正半定矩阵测度的总变差界为两个反射对角范数的几何平均。这正是[格点双反射与矩阵 Hausdorff 表示 (7)–(12)](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/lattice-higher-point-convergence.md)。在这里反射对角范数的同侧点彼此分开，跨平面的距离至少为 $c'\lambda\varepsilon R$。Wick 界和上述二点上界使变差至多 $C_{c,\lambda}\varepsilon^{-6}$（四个标记的总次数）。取复指数 $n=zg_*-g_0$，其正实部区间内丢去 $t=0$ 的原子，得到所需全纯矩。每个 Wick 配对中，跨切口的两点函数同法延拓，同侧的两点函数保持常数；所以负连通函数也满足此界。Cauchy 估计还给 $|F'(z)|\le C_{c,\lambda}\varepsilon^{-6}$ 于实区间 $[\lambda,1]$。特别地，只要间距均在 $[c\varepsilon R,O(R)]$ 内且向上平移一个间距，单位格步的变化至多 $C_c\varepsilon^{-7}/R$，可用基准间距为起始间距一半的同一推导。

取 $b>0$ 足够小，使所有九个间距至多 $2bR$ 时，按至少 $c_0R^3$ 个共同平移均可把四点放在 $R[0,1]^3$，其中 $\psi=1$。因 $u_R\ge0$，对每个排列均有
\[
 R^{-9}\sum_{0\le g_i\le2bR}u_R(g)\le C D_R .\tag{2}
\]
重合点取固定标签次序，或只在正间距上求和。固定一个各间距在 $[c\varepsilon R,bR]$ 的格点。将其间距各自向上增加 $0$ 到 $\lfloor RD_R^{1/10}\rfloor$ 步。$D_R$ 充分小时这些点仍在 (2) 的盒内；$D_R\ge c'R^{-5/3}$ 由[原模型删源界](thermal-bubble.md)给出，故此平均至少覆盖 $c R^9D_R^{9/10}$ 个格点。将 (2) 的平均和逐步变化界合用，得
\[
 u_R(g)\le C_c\varepsilon^{-7}D_R^{1/10}. \tag{3}
\]
$D_R$ 有统一上界，故只需处理充分小的情形。

## 把九个切口分别放宽

给定 $K$，令 $B$ 包住直径不超过 $K R\,\operatorname{diam}(\operatorname{supp}\psi)$ 的坐标间距与 $R$ 的比。取 $\lambda<\min(1/8,b/(3B))$。固定大窗内一个各目标间距 $g^*_i\in[\varepsilon R,BR]$ 的构型。开始时令每个间距独立地在 $[\lambda g^*_i,2\lambda g^*_i]$ 的整数间取值，(3) 一致成立。每次恢复一个间距到目标 $g^*_i$，同时保留对其余未恢复间距的全体整数选择的一致界。

具体地，若恢复前的界为 $a$，固定其余八个间距。上节的延拓在割线 $[5\lambda/4,7\lambda/4]$ 上满足 $|F|\le a+C_\lambda\varepsilon^{-7}/R$，因为能取到距离至多 $1/g_i^*$ 的已控整数样点，且有相应的导数界。取一固定矩形，包含该割线和目标 $z=1$ 于内部，其闭包在 $\Re z>3\lambda/4$ 内。删去割线后，从 $1$ 看到割线的调和测度 $\omega=\omega(\lambda)\in(0,1)$。对 $\log|F|$ 用最大值原理（二常数定理），给出
\[
 |F(1)|\le (C_\lambda\varepsilon^{-6})^{1-\omega}
             (a+C_\lambda\varepsilon^{-7}/R)^\omega .\tag{4}
\]
零点可用次调和正则化处理。该调和测度只与固定的尺度比和窗有关，不随 $\varepsilon$ 缩小。这是使用每个切口自身的间距作为复变量单位的原因。由 $R^{-1}\le C D_R^{1/10}$，九次 (4) 和 (3) 给所有上述目标构型
\[
 u_R(g^*)\le C_K\varepsilon^{-7}D_R^{\omega^9/10}.\tag{5}
\]

还要计入投影很近的标记。对任一指定标记对，[交叉配对界 (2)–(3)](separated-scale-response.md)给出该对位移等于每个指定 $z$ 时的归一化绝对质量至多 $C_K R^{-3}$；包络可取为包住全部 $s\operatorname{supp}\psi$ 的同一紧支窗。在有界宏观窗内，若一个坐标差至多 $\varepsilon R$，这样的位移只有 $O_K((\varepsilon+R^{-1})R^3)$ 个。对六对标记和三个坐标求和，这部分至多 $C_K(\varepsilon+R^{-1})$。其他构型用 (5)，乘回格点体积因子 $R^{-12}$，对 $O_K(R^{12})$ 个位置求和。$s\in[1,K]$ 时径向单调的窗使 $b_{sR}\le b_R$。取 $\varepsilon=D_R^{\omega^9/80}$ 即得 (1)，且 $\varepsilon R\to\infty$。

## 同一原格距缺口的适用范围

给定固定有界空间窗及有界测试函数族，取[整段格距的特征函数估计 (4)](stationary-fourth.md)中覆盖此窗的固定放大尺度，再应用 (1)。则任意 $s\in[1,K]$ 上，所有这些有界源的特征函数与各自同协方差高斯特征函数的误差至多 $C D_R^\alpha$。测试可以随格距变化。对位于同一固定包络内的任意固定阶混合矩，同一结论针对与 Wick 值的差，由正源偶矩缺口的 Lee–Yang 上界与极化得到。有限源的高斯形状由当前格距的单个标量定量控制，仍需另行选择协方差。

取 $K=2$，迭代 (1)，有 $D_{2^j sR}\le C' D_R^{\alpha^{j+1}}$ 对 $1\le s\le2$ 成立。若 $D_{R_i}\to0$，则对此后 $j\le c\log\log(1/D_{R_i})$ 个 dyadic 层上全部实相位，只要 $0<c<1/|\log\alpha|$，缺口就一致趋零。向较小尺度的方向，由未标准化负四阶质量单调、固定倍数窗方差比较，同样有 $D_r\le (V_R/V_r)^2D_R$ 对 $r\le R$ 成立，其中 $V_R=V(1/R)$。这些结论选择高斯形状能在多大一段真实格距持续；允许出现长期漂移，也允许不同子列的协方差不同。
