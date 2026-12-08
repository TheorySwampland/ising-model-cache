# 双融合轨道的极点方差与单融合曲率

在[共形比较函数](conformal-comparison.md)的标准球面代表上，记 $p(q)=p_{13|24}(X_q)$ 为跨簇配对两份原电流的接通概率，$M=\int p\,dm$、$V=\int(p-M)^2dm$，球面体积归一。采用同一实际候选的相似协变、Riesz 二点 $A|x-y|^{-2\Delta}$ 及镜面比较。以下把 $V$ 的一部分直接识别为此前可读的[融合 Gram 核](fused-gram.md)，并给整个轨道方差的可求和上界。

## 收缩球帽给出的正能量

令 $N$ 为单位向量，$e,f$ 为 $N^\perp$ 内的两单位向量。取四个标记
$$
 u_{1,2}=\sqrt{1-\epsilon^2}\,N\pm\epsilon e,\qquad
 u_{3,4}=-\sqrt{1-\epsilon^2}\,N\pm\epsilon f .
$$
这是内对边弦长为 $2\epsilon$ 的标准对边等长代表；$e,f$ 的相对方向可随 $\epsilon$ 变化。记相应方差为 $V_\epsilon$。令 $\lambda$ 为[双融合](double-fusion.md)的跨簇接通概率极限，$b=2(1-\lambda)A^2$，$J_v(t)$ 为一对融合后中心化四点乘以 $(rs)^{2\Delta}$ 的量，$v=\log(r/s)$，$t$ 为从融合中心看两端点的夹角余弦。则
$$
 \boxed{\quad
 \liminf_{\epsilon\downarrow0}\frac{V_\epsilon}{\epsilon^3}
 \ \ge\ \frac{1}{2\pi A^4}\int_{\mathbb R}\int_{-1}^1
 \frac{[J_v(t)-b]^2}{(\cosh v-t)^3}\,dt\,dv .\quad} \tag{1}
$$
右端允许无穷大。特别地，若某列上 $V_\epsilon=o(\epsilon^3)$，则完整融合三点满足共形公式。凡有一个分离三点的 $J_v(t)>b$，这些轨道在充分小的每个 $\epsilon$ 上都有 $V_\epsilon\ge c\epsilon^3$。

证明时，先由球面上几乎每个固定极点下两对都融合、$0\le p\le1$，得 $M\to\lambda$。放大 $N$ 附近的极点，写 $q=\sqrt{1-\epsilon^2|h|^2}\,N+\epsilon h$，其中 $h\in N^\perp\simeq\mathbb R^3$。取有界 $h\ne\pm e$，把 $q^\perp$ 以趋于恒等的旋转识别为 $N^\perp$。在立体投影后共同比例缩放 $\epsilon/2$，前两点趋于
$$
 z_\pm=(\pm e-h)/|\pm e-h|^2,
$$
后两点同时趋于零。这来自 $1-u_\pm\cdot q=\epsilon^2|\pm e-h|^2/2+O_h(\epsilon^4)$ 以及投影分子的切向一阶项。于是单对融合及切换恒等式给
$$
 p(q)-M\ \longrightarrow\
 -\frac{J_v(t)-b}{2A^2},\qquad
 v=\log\frac{|h+e|}{|h-e|},\quad t=\frac{|h|^2-1}{|h-e||h+e|}.
$$
此处缩放后各中心也是收敛的；单融合的极限对分裂方向一致，其他分离位置的小移动由交叉边斜率界控制。归一球面体积在该图等于 $\epsilon^3(1-\epsilon^2|h|^2)^{-1/2}d^3h/(2\pi^2)$。因此固定 $|h|\le L$ 的帽内积分除以 $\epsilon^3$ 有上述极限的平方积分。另一帽同理，二维端点方向可分别旋转固定，帽积分不依赖 $e,f$ 的相对方向。两帽外的方差贡献非负。令 $L\to\infty$；在以 $\pm e$ 为焦点的双极坐标中，积掉方位角后，$d^3h=\pi r_+r_-\,dr_+dr_-=2\pi(\cosh v-t)^{-3}dv\,dt$，其中 $r_\pm=|h\mp e|$、$r_+r_-=2/(\cosh v-t)$。这证明 (1)。另一跨簇配对有同一极限。

**一个同壳标量下界。** 令 $a(v)=\frac12\int_{-1}^1 J_v(t)dt$。融合 Gram 正性给 $a(v)\ge a(0)\ge b$：球面平均的 Gram 相关 $2A^2-a(v)$ 是酉膨胀的矩阵元，其实部至多为 $2A^2-a(0)$。带权 Cauchy–Schwarz 及 $\int_{-1}^1(\cosh v-t)^3 dt=2(\cosh^3 v+\cosh v)$ 给出
$$
 \liminf_{\epsilon\downarrow0}\frac{V_\epsilon}{\epsilon^3}
 \ \ge\ \left(1-\frac1{\sqrt2}\right)\frac{[a(0)-b]^2}{A^4}. \tag{2}
$$
积分常数来自 $\int dv/(\cosh^3 v+\cosh v)=\int ds/[(1+s^2)(2+s^2)]$，$s=\sinh v$。这一估计只需原模型的等半径球面平均及双融合常数。

式 (1) 还约束近对角曲率。写 $B=\liminf V_\epsilon/\epsilon^3<\infty$。融合 Gram 恒等式给 $2(J_v(t)-b)=\|T(0,\omega)-T(v,\nu)\|^2$，$\omega\cdot\nu=t$。置 $d=(v^2+\arccos^2t)^{1/2}\le1$。在圆柱 $\mathbb R\times S^2$ 上取距首点不超过 $d$ 的中间点。其到两个端点的距离都至多 $2d$，每一端对应的 (1) 核 $(\cosh v'-t')^{-3}$ 都至少为 $c d^{-6}$。圆柱平移与球面旋转保持这些 Hilbert 距离。把第四次方三角不等式对中间点积分，球体积可比 $d^3$，遂得
$$
 0\le J_v(t)-b\le C A^2\sqrt B\,d^{3/2}. \tag{3}
$$
这不预设 $B$ 有限；若原读数违反这种点态模量，归一帽方差必须发散。

## 整个轨道的逐尺度上界

反向控制只需既有的单调双融合剖面。令 $u_l$ 为中心距一、两个互相垂直且同垂直于中心连线的长度 $2^{-l}$ 点对的 $U/(2A^2)$，$U=H-S_4$；$u_l\uparrow\lambda$。对 $\epsilon_k=2^{-k}$（或固定常数倍）及任意变化的 $e,f$，有
$$
 \sum_{k\ge K}\sqrt{V_{\epsilon_k}}
 \le C\,[\,\lambda-u_{\lfloor K/2\rfloor-C_0}+2^{-K/2}\,] \tag{4}
$$
对充分大的 $K$ 成立。

将极点按距近簇中心 $N$ 或 $-N$ 的弦距分带，带 $j\ge0$ 的距离可比 $2^{-j}$，最外带取 $j=0$。其体积至多 $C2^{-3j}$。在 $0\le j\le k-C_0$，立体投影的弦长公式给近簇内距可比 $\epsilon_k2^{2j}$、远簇内距可比 $\epsilon_k$、各交叉距离可比 $2^j$。取 $C_0$ 足够大，则中点距亦可比 $2^j$。以该中点距重标为一，两内距都在 $[c2^{-k-j},C2^{-k+j}]$，最大内距至多 $C2^{j-k}$。依[双融合的原方向比较](double-fusion.md)，保持内距并改为正交分裂时，$U/(2A^2)$ 的差至多 $C2^{j-k}$；横跨分母由 $2A^2$ 换回 $2g_{13}g_{24}$ 同样只付这个误差。正交剖面对两内距分别单调，所以
$$
 |p(q)-u_k|\le u_{k+j+C_1}-u_{k-j-C_1}+C2^{j-k}.
$$
可加大截断常数以保持下指标为正。余帽总体积 $O(2^{-3k})$，其中用有界性即可。由于标准差至多 $\|p-u_k\|_2$，按带对右端乘 $C2^{-3j/2}$ 后求和，并加上 $O(2^{-3k/2})$，得到 $\sqrt{V_{\epsilon_k}}$ 的上界。再对 $k\ge K$ 求和：对每个 $j$，各单调窗口之和至多 $(2j+2C_1)$ 倍相应尾变差。$j\le K/2$ 时尾变差至多 $\lambda-u_{\lfloor K/2\rfloor-C_1}$；其余带用 $u_l\in[0,1]$ 并求和指数权，即得 (4)。

式 (4) 支付所有极点的均方根偏差，包含随融合尺度缩小的两个球帽。式 (1) 说明这些球帽虽不影响 $M\to\lambda$，仍保留原模型完整单对融合缺陷；目前没有取得 $o(\epsilon^3)$ 或一般分离轨道的零方差。
