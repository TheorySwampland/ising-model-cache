# 一条共线融合路径的曲率

采用[融合 Gram 核](fused-gram.md)的同一原候选与记号。$b=2(1-\lambda)A^2$，$D(v,\theta)=J_v(\cos\theta)-b$，其中 $v=\log(r/s)$，$0\le\theta\le\pi$。$D$ 是归一混合三点偏离其共形值的非负量。下文给出一条全部点共线的原场融合路径上的准确阈值，并将它与真正分离的四点联系起来。

## 二次商的存在与纯径向判据

取穿过固定方向 $n$ 的大圆，记 $R_\theta$ 为沿这条圆移动 $n$ 的旋转。设 $e=T(0,n)$，$U_v$ 为对数半径平移，$R_\theta$ 也表示其在同一实 Hilbert 空间的作用。由融合 Gram 公式
$$
 D(v,\theta)=\tfrac12\|e-U_vR_\theta e\|^2.
$$
在复化空间中，$U$ 的谱投影与紧群 $R$ 的每个整数频率投影对易。它们给 $e$ 一份有限的联合谱测度 $\mu(d\xi,dm)$，$m\in\mathbb Z$，总质量 $2\lambda A^2$。固定 $n$ 并反转此大圆的空间等距变换保持 $e$、对易于 $U$ 且把 $R_\theta$ 变为 $R_{-\theta}$，故 $\mu(d\xi,dm)=\mu(d\xi,d(-m))$。从而
$$
 D(v,\theta)=\int[1-\cos(v\xi+\theta m)]\,d\mu .
$$
令 $K_r=\tfrac12\int\xi^2d\mu$、$K_\theta=\tfrac12\int m^2d\mu$，允许取 $+\infty$。对任意实 $\alpha,\gamma$，下式在扩充非负实数中为普通极限：
$$
 \lim_{h\to0}\frac{J_{\alpha h}(\cos(\gamma h))-b}{h^2}
 =\alpha^2K_r+\gamma^2 K_\theta .                                     \tag{1}
$$
系数为零的项直接略去，包括相应二阶矩无穷的情形。实际上用 $m$ 的对称性以 $[(\alpha\xi+\gamma m)^2+(\alpha\xi-\gamma m)^2]/2$ 计算谱二阶矩。有限时由 $1-\cos u\le u^2/2$ 支配收敛；无穷时由非负性和 Fatou 即得比值趋于无穷。这里不先假设融合边界可微或有幂级数。对 $(\alpha,\gamma)=(1,1)$，取 $r=e^{h/2},s=e^{-h/2}$，两磁端点距为 $\sqrt{2(\cosh h-\cos h)}$，中点到融合中心的距离为 $\sqrt{(\cosh h+\cos h)/2}=1+O(h^4)$。

实际上仅需 (1) 的径向项。取固定射线、$r=e^{h/2},s=e^{-h/2}$，先融合中心的两点，再令 $h\to0$。如果这条**共线**路径沿任何一列非零 $h\to0$ 有 $J_h(1)-b=o(h^2)$，就有 $K_r=0$，即 $e$ 的全部径向谱质量位于零频。于是 $U_v e=e$ 对所有 $v$ 成立；与旋转对易给 $J_v(t)=J_0(t)$。原模型的[角振幅界](fused-gram.md)又使 $\operatorname{osc}_tJ_v(t)\to0$ 当 $v\to+\infty$，故 $J_0$ 为常数，其融合值为 $b$。反向显然成立。因此任一真实混合三点缺陷都迫使**同一条共线双融合路径**在所有充分小的 $|h|$ 上满足 $J_h(1)-b\ge c h^2$，$c>0$ 依赖候选。该结论并不规定 $K_r$ 有限。

有限 $K_r$ 还能单独控制其余形状。谱式给 $D(v,0)\le K_r v^2$。对 $L\ge1$ 置
$$
 B(L)=2\lambda A^2\big[1-\tanh(L/2)^{4\Delta}\big]=O(e^{-L}).
$$
角振幅界给 $D(L,\theta)\le K_r L^2+B(L)$。从 $(0,n)$ 经 $(L,R_\theta n)$ 走到 $(v,R_\theta n)$，距离三角不等式给
$$
 \sqrt{D(v,\theta)}\le \sqrt{K_r L^2+B(L)}+|L-v|\sqrt{K_r}.            \tag{2}
$$
在紧半径比区间，(2) 使共线曲率的小上界转化为对任意夹角一致的小误差；可先选 $L$ 使 $B(L)$ 小，再使用 $K_r$ 的上界。

## 分离四点的缺口传播

在分离四点 $x,y,z,w$ 处记
$$
 k=\frac{U(x,y,z,w)}{\sqrt{g_{xz}g_{yz}g_{xw}g_{yw}}},\qquad
 D_z=J_{\log(|x-z|/|y-z|)}(\cos\angle xzy)-b
$$
并同样定义 $D_w$。实际标记对 $x,y$ 的两点 Gram 主子式给
$$
 0\le k\le\sqrt{(2\lambda-D_z/A^2)(2\lambda-D_w/A^2)}
 \le 2\lambda-\frac{D_z+D_w}{2A^2}.                                \tag{3}
$$
即一个正的三点超额使任意第四个端点都必须支付相同量级的分离四点亏损。若某个四面体有 $k=2\lambda$，则两处 $D$ 都为零。若 $\angle xzy$ 严格介于零和 $\pi$，一次这样的等号使所有半径上的角向量相同：以 $z$ 为观测中心，把具有固定夹角的两向量在共同旋转下移动。与两条足够接近的单位向量都成此角的中间方向存在（在两方向的平分方向加垂直分量即可），故等号经中间方向推出同半径上邻近向量相同，再用球面连通性。两个对数半径比均成为周期；若它们之比为无理数，则整个混合三点公式成立。这里分离测量达到上界是充分条件，混合公式本身不预设分离测量饱和。

还可把[径向平均极限](fused-gram.md) $c_\infty$ 直接用在有三个固定端点的原四点上。固定互异 $x,y,z$，在远端取 $w=e^u\omega(u)$，$\omega$ 可沿任意可测方向移动。取下限 $u_0$ 使远端与有限点组隔开，记
$$
 F_T=\frac1T\int_{u_0}^{u_0+T}\frac{U(x,y,z,e^u\omega(u))}{g(e^u)}\,du,
 \qquad B_\infty=(2A^2-c_\infty)/A^2 .
$$
每次让 $x,w$ 为标记。以 $1/g(e^u)>0$ 加权后积分，仍是在自由点 $y,z$ 上的正半定矩阵。其 $yy$ 项的被积量等于
$$
 \frac{g_{xy}}{A^2}\left(\frac{e^u}{|e^u\omega(u)-y|}\right)^{2\Delta}
 [2A^2-J_{v_u}(t_u)],\qquad
 v_u=\log\big(|e^u\omega(u)-y|/|x-y|\big),
$$
其中已用 $J$ 对半径交换的对称性。前因子的括号趋于 1，$v_u=u-\log|x-y|+O(e^{-u})$ 对方向一致。可将这个趋零偏移移掉，因为对所有 $v,\theta$，$|J_{v+h}(\cos\theta)-J_v(\cos\theta)|\le\|e\|\|(U_h-1)e\|$。故对数平均的对角元趋于 $B_\infty g_{xy}$，$zz$ 项同理。对平均矩阵再作 Cauchy–Schwarz，并轮换三个有限端点，得
$$
 0\le\limsup_{T\to\infty} F_T
 \le B_\infty\min\big(\sqrt{g_{xy}g_{xz}},\sqrt{g_{xy}g_{yz}},\sqrt{g_{xz}g_{yz}}\big).     \tag{4}
$$
若 $c_\infty=2A^2$，任意这样的远端平均都趋于零。系数相反的端点 $c_\infty=b$ 已由融合 Gram 论证给出整个混合三点协变。一般 $c_\infty$ 下 (4) 控制实际四点的平均上极限，未主张其普通逐点极限存在。
