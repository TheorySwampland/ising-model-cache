# 四态钟热桥的方向损失与局部谱响应

取有限连通自由横截面 $\Gamma$ 上的原临界最近邻 Ising。归一化单副本转移为 $T_1=e^{-H_1}$，真空 $\Omega$ 范数一。两个独立副本的转移 $T=T_1\otimes T_1$，每点使用 $\phi=(\sigma+i\tau)/(1+i)$ 的 $\mathbb Z_4$ 字符正交基。副本交换 $C$ 在此基作用为 $k\mapsto-k$。对非负横向权 $f,g$，以 $\phi_f\phi_g$ 乘双真空得到 $a$，置 $b=Ca,\ s=a+b,\ j=a-b$。两份热振幅 $a_t=T^ta,b_t=T^tb$ 在整数时间逐项非负；乘正磁腿在字符基是正移位的和，真空可由对常数函数的整数热迭代得到。所有振幅位于总字符 $2\bmod4$。设
$$
 Z=\|s_N\|^2,\qquad U=\langle a_N,b_N\rangle,\qquad
       \ell=\frac{4U}{Z}=1-\frac{\|j_N\|^2}{Z},\qquad s_t=T^ts,\ j_t=T^tj.
 \tag{1}
$$
$U$ 是以 $f,g$ 作两个磁端、初末时间互为镜像的原磁四阶累积量乘 $-1/2$，$Z$ 是两种跨层配对的正和乘二。这个规范从 [四钟字符与磁累积量](four-clock-directed-current.md) 的式 (1) 得到。以下始终使用同一个 $2N$ 桥的 $U$。

## 一条无向字符记录保留多少方向

对 $T^{2N}$ 的任何非负、逐项 $C$ 等变的核分解 $K_n\cdots K_1$，取 $s$ 为两端的概率桥。只观察逐时轨道 $[k_i]=\{k_i,Ck_i\}$；每轨道选一代表 $x_i$。对于相邻非固定轨道，令
$$
 \lambda_i=\frac{K_i(x_i,x_{i-1})-K_i(x_i,Cx_{i-1})}
                 {K_i(x_i,x_{i-1})+K_i(x_i,Cx_{i-1})},\qquad r(x)=j(x)/s(x).
$$
只在正权记录求值；接触固定轨道的步置 $\lambda_i=0$。条件于轨道记录，相邻两端的相对方向是独立的取值 $\pm1$ 的变量，其均值为 $\lambda_i$。确实，每步的权重只依赖两个方向的乘积，$s$ 在两端均为偶，初始方向均匀。经过固定轨道时其左右的绝对方向可分别翻转；端点固定时 $r=0$。因此有精确式
$$
 1-\ell=\mathbb E_{\rm orb}\!\left[r(x_0)r(x_n)\prod_i\lambda_i\right],
 \qquad
 \mathbb P_{\rm orb}\!\left\{\sum_i(1-|\lambda_i|)\ge v\right\}
            \le\frac{\ell}{1-e^{-v}}\quad (v>0).
 \tag{2}
$$
改变代表只同时翻转相邻方向因子。若端点带来的两个方向与整段符号积相反，则其绝对乘积对此损失另贡献两倍；(2) 也允许直接计算这种错误符号的权重。

## 反向核的 Ising 下界

任取一张铁磁图 $D$，边权为 $\exp(2\beta_e\cos(\theta_u-\theta_v))$ 的四钟图的字符系数记 $K_D(q)$，$G_D$ 为同图同耦合的单份 Ising 二点。对任意顶点集 $B$ 及单位偶极 $\delta=\mathbf e_u-\mathbf e_v$，
$$
 \begin{split}
 K_D(q+2\mathbf1_B)&\ge\langle\sigma_B\rangle_D^2 K_D(q),\\
 K_D(q\pm\delta)&\ge h(G_D(u,v)) K_D(q),\qquad
                         h(g)=\frac{2g^3}{1+g^2}.
 \end{split} \tag{3}
$$
第一式在 $q=0$ 取等。证明取四钟上 $\cos(q\cdot\theta),\cos(d\cdot\theta)$ 的 Ginibre 协方差非负性。可先在连续圆上加 $H\sum_x\cos4\theta_x$，令 $H\to\infty$。两份圆变量写成 $\theta=u+v,\ \theta'=u-v$，环面上乘积 Haar 在此映射下保持。余弦差的乘积生出 $4\sin(q\cdot u)\sin(d\cdot u)\sin(q\cdot v)\sin(d\cdot v)$。两份权的指数是正系数的 $\cos(\alpha\cdot u)\cos(\alpha\cdot v)$ 之和；展开后每个积分为实数平方。取 $d=2\mathbf1_B$ 时正负移位相同，$\phi_x^2=\sigma_x\tau_x$。取 $d=\delta$ 时两个单移位的平均至少是 $G_D(u,v)K_D(q)$；由第一式，它们的较小者至少是较大者的 $G_D(u,v)^2$ 倍。这证明 (3)。

使用对称的原转移，即每个时间键层两侧各放一个空间半层。完整 $M$ 步核 $K=T^M$ 的矩阵元等于自由图 $D=\Gamma\times[0,M]$ 的 $K_D((-x,y))$ 乘同一正常数，两端面的空间耦合减半；单独空间卷积则直接取相应的一层图。记 $O(x)=\{z:x_z\text{ 为奇}\}$，
$$
 g_i=\max\{\langle\sigma_{O(x_i)}\rangle_{D,\rm end}^2,
                  \langle\sigma_{O(x_{i-1})}\rangle_{D,\rm start}^2\}.
$$
翻转任一端点的代表，恰在该面的 $O(x)$ 上增加二。因此 (3) 给
$$
 |\lambda_i|\le(1-g_i)/(1+g_i)\le e^{-2g_i}.
 \qquad
 \ell\ge\mathbb E_{\rm orb}\!\left[1-\exp(-2\sum_{i\in I}g_i)\right].
 \tag{4}
$$
$I$ 可取分解中任意一族上述类型的核，其余步只用 $|\lambda|\le1$。这给同一条正桥的方向消失率；各段无须相互独立。

例如把全部相邻空间半层合并，$2N-1$ 个内层均有完整空间耦合。在具有 Hamilton 圈的 $A$ 点横截面，有 $g_i\ge(\tanh\beta)^A$。任意偶点集 $O(x)$ 在圈上有互补的两份给定边界边集，较短者至多 $A/2$ 条边，GKS 逐边给 $\langle\sigma_{O(x)}\rangle\ge(\tanh\beta)^{A/2}$。一般连通截面用生成树得到 $g_i\ge(\tanh\beta)^{2(A-1)}$。故在 $N(\tanh\beta)^A\to\infty$ 的第一类针状截面上，所有正探针统一有 $U/Z\to1/4$。此项给有限时间的磁源结论；整个偶扇区已有仅用图直径的[能量下界](parity-gap-order.md)。

对单一全时间层，令 $P$ 为完整空间卷积，$D_0$ 为严格正的时间对角。$P^{1/2}D_0P^{1/2}$ 与 $D_0^{1/2}P D_0^{1/2}$ 分扇区相似，且两者均可取相同归一化。若在完整空间层 $g_i\ge g$，在 $C$ 轨道的正、负单位基中后者满足 $|(T_-)_{xy}|\le\rho(T_+)_{xy}$，$\rho=(1-g)/(1+g)$；负扇区只用非固定轨道。将不等式沿闭路相乘求和，得到所有正整数 $n$ 的热迹比较
$$
 (\operatorname{tr}T_{1,e}^n)^2-\operatorname{tr}T_{1,e}^{2n}
 \ \le\ \rho^n\big[(\operatorname{tr}T_{1,o}^n)^2+\operatorname{tr}T_{1,o}^{2n}\big].
 \tag{5}
$$
下标 $e,o$ 是原单副本自旋翻转偶、奇。确实，副本交换 $C$ 的正、负总字符二空间分别是 $\operatorname{Sym}^2\mathcal H_o,\bigwedge^2\mathcal H_e$。可由 $\phi\mapsto i\phi$ 在原变量中作带一次翻转的副本交换直接验证。这把轨道方向损失和原全部能级的热加权计数相联。

## 固定外部字符时允许任意局部相干测量

取一层的 $m$ 个格点 $B$ 和一份贴该层的 $M$ 步热缓冲。置 $g_B=\min_{u,v\in B}G_{\Gamma\times[0,M],\rm end}(u,v)>0$，
$$
       d_B=4^m,\qquad h_B=h(g_B)^{2(m-1)} .
$$
对单点规定 $h_B=1$。在固定外部字符 $e$ 和固定总荷的局部配置之间，选 $B$ 内一锚点，用至多 $2(m-1)$ 次单位偶极把一个配置移到另一个。由 (3)，同一列 $T^M$ 在此纤维上最小值至少是最大值的 $h_B$ 倍。正输入经过该热缓冲亦满足此不等式。

在 $M\le N$ 时对 $a_N,b_N$ 分别使用此结论，把各外部 $e$ 的局部向量记为 $a_e,b_e$。同一纤维上的比值 $a_e/b_e$ 最大与最小之比至多 $h_B^{-2}$，故
$$
 \langle a_e,b_e\rangle\ge\frac{2h_B}{1+h_B^2}\|a_e\|\,\|b_e\|.
$$
零向量时直接成立，其余情形用 $b_e^2/\|b_e\|^2$ 为概率权，将比值 $w=a_e/b_e\in[c,d]$ 代入 $(w-c)(d-w)\ge0$，再取算术几何平均。若 $\mathcal D_{B^c}$ 只抹掉不同外部字符之间的相位，则
$$
 \left\|\mathcal D_{B^c}(|s_N\rangle\langle s_N|-|j_N\rangle\langle j_N|)\right\|_1
 =4\sum_e\|a_e\|\,\|b_e\|
 \le\frac{1+h_B^2}{2h_B}\,4U .
 \tag{6}
$$
每个块的两个可能非零本征值为 $2(\langle a_e,b_e\rangle\pm\|a_e\|\|b_e\|)$。因而最优的本地量子测量即使事先读出全部外部字符也受 (6) 控制。两个态分别归一时，右边除 $Z$ 后再加 $\ell$ 即可。虽有 $\langle s_N,j_N\rangle=0$，在小 $U/Z$ 时要将它们区分，探针须使用受控区域以外的量子相干性。

真实热桥的两个态在原自旋中尤其简单。设
$$
 v_f=T_1^N\sigma_f\Omega,\quad v_g=T_1^N\sigma_g\Omega,\quad
 Y=T_1^N(\sigma_f\sigma_g-\langle\Omega,\sigma_f\sigma_g\Omega\rangle)\Omega .
$$
直接展开 $\phi_f\phi_g$ 得
$$
  s_N=v_f\otimes v_g+v_g\otimes v_f,\qquad i j_N=Y\otimes\Omega-\Omega\otimes Y .
 \tag{7}
$$
例如对任意偶点集 $B$，$V_B=\sigma_B\otimes\sigma_B$ 在固定外部 $e$ 的字符上正移位 $2\mathbf1_B$。第一条 (3) 直接给
$$
  0\le\langle s_N,V_Bs_N\rangle-\langle j_N,V_Bj_N\rangle
       \le \frac{4U}{\langle\sigma_B\rangle^2_{\Gamma\times[0,M],\rm end}} .
 \tag{8}
$$
若 $B$ 是最近邻一条键，所有这些常数在 $\Gamma,N$ 上统一。对分离的读数，(3) 中可使用真实三维缓冲层的二点，见[自由面与针状探针](clock-slab-surface.md)。两个独立紧实时间窗内的真实交换子由[局部能量时间响应](clock-local-real-time-response.md)控制。

## 同一个损失控制逐字符能量矩

置 $H=H_1\otimes1+1\otimes H_1,\ X=NH,\ \mathcal M=2\|s_{\lfloor N/2\rfloor}\|^2/Z$。对整张截面上任意字符对角 $0\le D\le1$，任意整数 $0<h<N$，有精确的单侧界
$$
 \|D^{1/2}\sinh(hH)j_N\|^2-\|D^{1/2}\sinh(hH)s_N\|^2\le 2U .
 \tag{9}
$$
确实，记 $F_D(k,l)=\langle s_k,Ds_l\rangle-\langle j_k,Dj_l\rangle$。其实数展开为 $2\langle a_k,Db_l\rangle+2\langle b_k,Da_l\rangle$，对所有非负整数 $k,l$ 非负；当 $k+l=2N$ 时，以 $D\le1$ 逐项支付还得 $F_D(k,l)\le4U$。在 $s_{N-h}-s_{N+h}=2\sinh(hH)s_N$ 和 $j$ 的相应式中，两个同臂项非负，两个异臂项各至多 $4U$，即得 (9)。$D$ 可依完整的外部字符记录选择，(9) 对真正的宏观能量滤波 $h\asymp N$ 仍成立。

还有一阶、二阶的尺度化结论
$$
 \begin{split}
 \frac1Z\left|\langle s_N,\{X,D\}s_N\rangle-\langle j_N,\{X,D\}j_N\rangle\right|
       &\le C\big(\sqrt{\mathcal M\ell}+\mathcal M/N\big),\\
 \frac1Z\left[\|D^{1/2}Xj_N\|^2-\|D^{1/2}Xs_N\|^2\right]_+
       &\le C\big(\sqrt{\mathcal M\ell}+\mathcal M/N^2\big).
 \end{split} \tag{10}
$$
为证第一行，取 $f_D(t)=F_D(N(1+t),N(1+t))/Z$，在实时间参量 $t$ 使用热振幅的自伴谱插值。其全纯延拓在复参量的两侧使用相同的时间幂（作为矩阵乘积），在 $|\Re t|\le1/4$ 有界于 $\mathcal M$。在 $t=0$ 有 $0\le f_D(0)\le\ell$，且 $t=\pm h/N$ 为整数网点时 $f_D(t)\ge0$。Taylor 的一致二阶界在 $u=h/N\le1/8$ 给 $|f_D'(0)|\le\ell/u+C\mathcal M u$，用 $u$ 约为 $\sqrt{\ell/\mathcal M}+1/N$ 即得。若此值过大或 $N$ 有界，直接用 Cauchy 导数界调整常数。

第二行对 $v=s_N,j_N$ 使用谱定理
$$
 \|Xv\|+\|u^{-1}\sinh(uX)v\|\le C\sqrt{\mathcal M Z},
 \qquad
 \|u^{-1}\sinh(uX)v-Xv\|\le C u^2\sqrt{\mathcal M Z}\quad(0<u\le1/8).
$$
其中 $v$ 均留有从 $\lfloor N/2\rfloor$ 到 $N$ 的正热缓冲。以 (9) 除 $Z u^2$，得第二行左边至多 $\ell/(2u^2)+C\mathcal M u^2$。在整数网格上取 $u$ 约为 $(\ell/\mathcal M)^{1/4}+1/N$。所有误差均对 $D$ 一致，也就控制全部字符上同号能量差的总和。

特别地，沿 $N\to\infty$、$\mathcal M=O(1)$ 的序列，若 $\ell\to0$，取 $D=1$ 并分别归一两个态，则它们的平均缩放能量之差趋零，$j_N$ 的缩放能量方差至多是 $s_N$ 的方差加 $o(1)$。$j_N$ 的能量分布是单副本 $Y$ 的能量分布，$s_N$ 的分布由两枚真正奇磁态的对称张量给出。这允许在没有偶谱空窗时，用能量均值的双向差额或方差的单向差额迫使原磁镜像累积量为正；已有的[有限热间距阈值准则，式 (5)](cylinder-pair-threshold.md)使用偶谱下端和两点热迹。
