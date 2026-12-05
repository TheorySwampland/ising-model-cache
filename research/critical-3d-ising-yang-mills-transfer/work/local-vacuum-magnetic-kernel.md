# 局部清除一枚真空根后的磁平方与两枚长根

取三维最近邻、精确临界、零场无限自由态。令 $\vartheta$ 为坐标站镜，$x$ 与 $\vartheta x$ 的深度为 $b$，$h_b=u_b/b^3$。在**同一份**普通双无源电流中记 $C_x$ 为 $x$ 所在的完整分量，$A_{x,s}=\{\operatorname{rad}_x C_x>s\}$。设所有原磁场切向高斯。沿任一原列使 $G(0,2be_1)/h_b\to c_*>0$，固定 $0<\epsilon<1$，有
$$
 \liminf_{b\to\infty}
 \frac{\Pr_{00}(A_{x,s},A_{\vartheta x,s},C_x\ne C_{\vartheta x})
             -\Pr_{00}(A_{x,s})^2}{h_b^2}\ge0,\qquad
 s=\lfloor\epsilon b\rfloor .                                       \tag{1}
$$
等价地，两个普通半径指示量的协方差至少为 $G(x,\vartheta x)^2-o(h_b^2)$。这一整项正是同根概率。因而在 $h_b^2$ 的精度上，两枚**不同**长根的联合概率也须保住独立试验的乘积。用[原真空根的壳二矩 (5)](critical-vacuum-root-radius.md)或在 $x$ 周围 $\epsilon b$ 外的一张窄壳用同一二矩，在这列有 $\Pr_{00}(A_{x,s})\asymp_\epsilon h_b$；其下盖只需所用壳上 $q(C s)\gtrsim h_b$，也可由非零穿孔切核给出。若独立的几何上盖沿一列对真不同根扣掉 $c h_b^2$，就已有非高斯子列。下面还给出空间平移及不同深度同时成立的有号检验。

## 真单副本上的局部偶观测

先在有限零场自由图证明。对有限站集 $K$，记 $r_K$ 为切断一切触到 $K$ 的键、保留 $K$ 上独立公平自旋的 Gibbs 律相对原律的密度。以独立公平自旋作配分基准，$\mathcal Z_{-K}$ 是删去 $K$ 后的自由配分，
$$
 r_K(\sigma)=\frac{\mathcal Z}{\mathcal Z_{-K}}
       \exp\!\left[-\sum_{e:\, e\cap K\ne\varnothing}J_e\sigma_e\right],
 \qquad E r_K=1 .
$$
令 $p_x(K)=P_{00}(C_x=K)$ 且
$$
 B_{x,s}=\sum_{K\subset Q_s(x)}p_x(K)(1-r_K).
$$
它在一枚真自旋副本的 $Q_{s+1}(x)$ 内可读，均值为零。$r_K$ 可以很大；以下只用相隔的观测，未取这项密度的无权二矩。在盒外的任意两非负磁窗 $f,g$ 上，$\langle B_{x,s}\sigma(f)\sigma(g)\rangle$ 恰等于普通双无源根删域两点损 $\Delta_KG(f,g)$ 在小根上的未归一均值。完整根的均值由两源换色恒等于 $G(x,f)G(x,g)$。这并未假定删域的磁作用局限于该盒。

对空间相距固定倍 $b$ 的单位质量光滑体窗，另选有限个同尺度窗都能一起使用，误差依赖其形状、$\epsilon$。设 $f,g$ 的站权均由 $Cb^{-3}$ 上盖，且在该根盒外。以 $Y=\sigma(f+g)$ 支付漏下的大根。逐锚有 $F_x=G(x,Y)\le Ch_b$ 及 $D_x=-\kappa_4(\sigma_x,Y,Y,Y)\le C d_{C'b}^{\square} h_b^2$。后一式将全部端点平移 $v\in Q_b$，逐项负四阶非负，使这 $|Q_b|$ 份 $D_x$ 的总和受同一固定倍盒窗负四阶乘 $C b^{-9}$ 上盖。根平方损的[有限图恒等式 (2)](critical-vacuum-root-radius.md)给 $E_{00}(\Delta_K V(Y))^2\le (2/3)F_x D_x$。再用 $\Pr_{00}(A_{x,s})\le C_\epsilon h_b$ 及 $\Delta_KG(f,g)\le\Delta_K V(Y)$，得到
$$
 \left|\langle B_{x,s}\sigma(f)\sigma(g)\rangle-
                G(x,f)G(x,g)\right|
       \le C_{\epsilon,f,g}\sqrt{d_{C'b}^{\square}}\,h_b^2 .          \tag{2}
$$
因此同一局部观测对不同远窗的磁响应由同一条秩一核决定。有限体积先随固定 $b,s$ 耗尽，各 $K$ 的事件及配分比只使用有限多真键。

## 两枚普通半径位的反射核

取 $K,L$ 分别在正半空间内的两个测试盒，二盒反射到对侧后和原侧间隔至少两格。令
$$
 T(K,L)=\frac{\mathcal Z_{-K-\vartheta L}\mathcal Z}
              {\mathcal Z_{-K}\mathcal Z_{-\vartheta L}}-1
       =E[(1-r_K)\,\vartheta(1-r_L)] .
$$
反射正性给整个 $T$ 矩阵半正定。一次冻结完整根整数并在补域求和给 $p_x(K)=w_x(K)(\mathcal Z_{-K}/\mathcal Z)^2$，$w_x(K)$ 为仅在 $K$ 内且并图连通的双无源整数权。因此同一普通双无源图恰有 $C_x=K,C_{\vartheta y}=\vartheta L$ 的概率为 $p_x(K)p_y(L)(1+T(K,L))^2$。取小半径事件（其协方差与两个大半径事件相同），在所有 $x,y$ 和各自的半径 $s_x,s_y$ 上，矩阵意义有
$$
 [\operatorname{Cov}_{00}({\bf1}_{A_{x,s_x}},
                   {\bf1}_{A_{\vartheta y,s_y}})]_{xy}
       \ \succeq\ 2[\langle B_{x,s_x}\,\vartheta B_{y,s_y}\rangle]_{xy}.
                                                                         \tag{3}
$$
扣下右边的余项为 $T(K,L)^2$ 经两端根权求和；它是半正定矩阵的 Schur 平方再作压缩。因此可以用有号的空间平移及不同深度检验 (3)。

选有限个正半空间的不同宏观点 $\xi_i$、实数 $a_i$；格站 $x_i/b\to\xi_i$，各 $s_i/b$ 趋严格正数，小于相应深度。取同一列穿孔协方差切核 $C$，沿该列在离开对角的紧集有 $G(x_i,\vartheta x_j)/h_b\to C(\xi_i-\vartheta\xi_j)$；只需这些点附近的穿孔收敛。写 $T_C=\sum_{ij}a_i a_j C(\xi_i-\vartheta\xi_j)^2\ge0$。在 $\xi_i$ 周围半径 $\delta$ 取一个事先固定的单位质量光滑非负磁窗 $f_i$，令
$$
 B=h_b^{-1}\sum_i a_iB_{x_i,s_i},\qquad
 O=h_b^{-1}\sum_i a_i\{\sigma(f_i)^2-E\sigma(f_i)^2\}.
$$
先取 $b\to\infty$ 再送 $\delta\downarrow0$。(2) 给 $\langle B\,\vartheta O\rangle\to T_C$（依此次序）。四阶 Wick 误差由原宽窗负四阶支付，对每个固定 $\delta$ 都趋零，故 $\langle O\,\vartheta O\rangle\to2T_C$。原单副本反射正性给 $\langle B\,\vartheta B\rangle\ge\langle B\,\vartheta O\rangle^2/\langle O\,\vartheta O\rangle$，从而 (3) 推出
$$
 \liminf_b\left\{\frac1{h_b^2}\sum_{ij}a_i a_j
    \operatorname{Cov}_{00}({\bf1}_{A_{x_i,s_i}},
                     {\bf1}_{A_{\vartheta x_j,s_j}})
       -\sum_{ij}a_i a_j C(\xi_i-\vartheta\xi_j)^2\right\}\ge0.       \tag{4}
$$
$T_C=0$ 时直接用 (3)。取单个点得到 (1)，因为 $P_{00}(x\leftrightarrow\vartheta x)=G(x,\vartheta x)^2$，共根必使两个半径都超出阈值。一般各门槛不同时同样能在 (4) 中逐项扣去共根概率。整个结论也允许 $s_i/b$ 充分慢地趋零，通过对有限窗、深度和逼点误差作对角取得；未断言任给的次线性半径均可。

(4) 直接区分两点谱。单一正质量 $C(r)=A e^{-mr}/r$ 要求普通半径位的反射二次型支配 $A^2e^{-2mr}/r^2$；多质量 $C(r)=r^{-1}\int e^{-mr}\rho(dm)$ 时右侧为 $r^{-2}\int e^{-ur}(\rho*\rho)(du)$。体白接触在这些分离测量中消失。这里的结论是有号反射二次型下盖；若普通半径位的归一转移核没有有限切向，尚不能把下盖称为一个有限极限谱的分解。两种磁谱本身均与 (4) 相容，需要真实双真空不同长根的联合概率或谱上盖来判别。

## 两枚不同的真空根各自触及同一张格面

取一张预定坐标站面 $\Pi$ 为上述反射面，把 $A_{x,s}$ 改为 $A_x=\{C_x\cap\Pi\ne\varnothing\}$。用所有完全在 $x$ 一岸内的 $K$ 定义 $B_x$；每个 $r_K$ 只依这一岸及壁号。两岸的 $K,\vartheta L$ 可以各自邻接同一壁站，但其触边集仍不相交。(3) 逐项照用。(2) 所丢掉的概率现在至多为 $4G(x,\vartheta x)$，由[原双无源根的镜面命中上盖 (2)](microscopic-plane-cluster.md)给出。于是在同一份普通双真空里，把 (1)、(4) 中各大半径事件换成**各自的根触及同一张指定面**，结论仍成立。

这个读数有完全在真实壁号上的表达。记 $\eta$ 为单副本平衡壁，$m_x(\eta)=E[\sigma_x\mid\eta]$，$\ell_K(\eta)=E[r_K\mid\eta]$，$p_K=p_x(K)$，仅对完全在开半空间内的根求和。对每种壁号逐一有
$$
 \sum_K p_K\ell_K(\eta)^2=1-m_x(\eta)^2,\qquad
 p_x:=P_{00}(A_x)=G(x,\vartheta x)+\sum_Kp_K\operatorname{Var}\ell_K .
                                                                         \tag{5}
$$
事实上记半图给壁号的配分为 $\mathcal Z^\eta$，则
$\ell_K=(\mathcal Z/\mathcal Z_{-K})(\mathcal Z^\eta_{-K}/\mathcal Z^\eta)$，
由平面 Markov 性积分另一岸即得。因此第一式的每项为 $w_x(K)(\mathcal Z_{-K}^\eta/\mathcal Z^\eta)^2$。在这个真实半图将固定壁看成同一鬼点产生的有号外场；在两份无源与两份 $x$ 至鬼点的源流之间换色。两色使用同一组有号键，换色保留总整数的符号。差 $1-m_x(\eta)^2$ 只留 $x$ 根避开鬼点的报告，按其内部双无源整数和补图两份相同的配分求和，就是第一式。对壁号平均，$E\ell_K=1$ 且 $E m_x^2=G(x,\vartheta x)$，给第二式。特别在所有深度均有 $G(x,\vartheta x)\le p_x\le4G(x,\vartheta x)$；在 (1) 的磁腿有正质量的列，两枚不同根各自触同一格面的概率至少为 $(1-o(1))p_x^2$。

取独立的两份真实平衡壁号 $\eta,\zeta$。以下同一实变量在 $[0,1]$ 中：
$$
 \begin{aligned}
 T_x(\eta,\zeta)
   &=1-\sum_K p_K\ell_K(\eta)\ell_K(\zeta)\\
   &=\tfrac12\{m_x(\eta)^2+m_x(\zeta)^2\}
       +\tfrac12\sum_Kp_K[\ell_K(\eta)-\ell_K(\zeta)]^2,\\
 E T_x&=p_x,\qquad
 E[T_xT_y]=P_{00}(A_x,A_{\vartheta y}).                              \tag{6}
 \end{aligned}
$$
平方分解用 (5)，上界用 $\ell_K\ge0$。最后一式来自同时冻结 $K,\vartheta L$ 及两岸在给定平衡壁后的条件独立。具体地，$E_\eta[\ell_K\ell_L]=E[r_K\,\vartheta r_L]=1+T(K,L)$，两份独立壁产生所需平方。式 (6) 给一侧一枚锚的精确联合读数。它容许用两份真实平衡壁上的二次磁预测及删根造成的壁边际似然差，测量两枚完全不同的真空根。(5)–(6) 先是每个反射对称有限盒的严格恒等式；$g\le p_x\le4g$ 对普通根直接由固定尺度耗尽传到无限体积，这一均值比较也是[既有镜面似然差 (1)–(3)](../../critical-3d-ising-lorentzian/work/folded-brownian-barrier.md)的同址情形。为在本文的全高斯反设下把**逐壁号的平方和**也传入，先固定 $x$。每个固定 $K$ 的 $\ell_K$、以及 $m_x$，可用固定宽的半图局部函数一致逼近。确实 Ding–Song–Sun 的任意背景场比较将遥远边界的正负单点分歧上盖为在零壁场时的同一分歧；再由正键单调性用完整立方的临界正界磁化上盖。单调耦合控制任一固定支撑的有界观测。固定 $K$ 的 $r_K$ 有界且配分常数收敛。

还须防止 (5) 左边的平方质量逃向无穷。在有限盒对单份原无源整数沿 $\Pi$ 折叠，$p_K E\ell_K^2=w_x(K)\mathcal Z_{-K-\vartheta K}/\mathcal Z$ 正是 $x$ 折叠分量不触壁且为 $K$ 的权。先揭尽全部触壁分量，余域 $L$ 中两色是两份独立自由真空。故这批权在 $\operatorname{rad}_xK>l$ 上之和至多 $\sum_{|z-x|_\infty=l}G(x,z)^2=l^{-1+o(1)}$，用删域两点单调性和原全高斯分支的 $q(r)=r^{-3/2+o(1)}$。上盖与耗尽盒无关。先截到固定 $l$ 再送 $l\to\infty$，得无限平衡壁上 (5)–(6) 几乎处处成立。在 (6) 对侧混合项的非负和还可直接按独立壁号取期望，尾部只付普通根的尾率。[一份真空的折叠及余域内的双无源律](../../critical-3d-ising-lorentzian/work/folded-vacuum-dirichlet.md)

还可在每个对称有限图直接计误差。任取正岸非负磁窗 $f$，置 $g=G(x,\vartheta x)$、$F=G(x,\vartheta f)$、$D_x=-\kappa_4(\sigma_x,\sigma(\vartheta f),\sigma(\vartheta f),\sigma(\vartheta f))$、$H=G(f,\vartheta f)>0$。单副本反射不等式对 $B_x$ 和 $\sigma(f)^2-E\sigma(f)^2$ 给
$$
 P_{00}(A_x,A_{\vartheta x},C_x\ne C_{\vartheta x})
 \ \ge\ p_x^2-g^2+
        \frac{[F^2-\sqrt{(2/3)p_x F D_x}]_+^2}{H^2}.                \tag{7}
$$
分子用 (2) 的根平方损与真正命中率；反射的磁平方方差至多 $2H^2$，由零场 Lebowitz 四阶符号所得。(3) 的因子二抵消这个二。取宏观磁窗缩向 $x$ 须先在每个固定窗宽取极限。(7) 在有限尺度也可直接用同一原图的四个实磁量估算。
